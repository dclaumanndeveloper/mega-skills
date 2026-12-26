import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { createReadStream, createWriteStream } from 'node:fs';
import { mkdtemp, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { Readable, Writable } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import { createGunzip } from 'node:zlib';
import { test } from 'node:test';
import { gzipFile, gzipFrom } from './gzip-file.mjs';

async function workspace(t) {
  const dir = await mkdtemp(join(tmpdir(), 'node-stream-fixture-'));
  t.after(() => rm(dir, { recursive: true, force: true }));
  return dir;
}

async function sha256(source) {
  const hash = createHash('sha256');
  for await (const chunk of source) hash.update(chunk);
  return hash.digest('hex');
}

test('large actual file is compressed and decoded incrementally', async (t) => {
  const dir = await workspace(t);
  const input = join(dir, 'input.bin');
  const output = join(dir, 'output.gz');
  const block = Buffer.alloc(64 * 1024, 0x5a);
  await pipeline(
    Readable.from((function* () {
      for (let i = 0; i < 256; i++) {
        block.writeUInt32LE(i, 0);
        yield Buffer.from(block);
      }
    })()),
    createWriteStream(input),
  );
  await gzipFile(input, output);
  const actual = createHash('sha256');
  await pipeline(
    createReadStream(output),
    createGunzip(),
    new Writable({
      write(chunk, _encoding, callback) {
        actual.update(chunk);
        callback();
      },
    }),
  );
  assert.equal(actual.digest('hex'), await sha256(createReadStream(input)));
  assert.deepEqual((await readdir(dir)).sort(), ['input.bin', 'output.gz']);
});

test('existing destination survives a failed no-replace commit', async (t) => {
  const dir = await workspace(t);
  const output = join(dir, 'output.gz');
  await writeFile(output, 'original');
  await assert.rejects(gzipFrom(() => Readable.from([Buffer.from('new')]), output), {
    code: 'EEXIST',
  });
  assert.equal(await readFile(output, 'utf8'), 'original');
  assert.deepEqual(await readdir(dir), ['output.gz']);
});

test('missing source fails and leaves no partial output', async (t) => {
  const dir = await workspace(t);
  await assert.rejects(gzipFile(join(dir, 'absent'), join(dir, 'output.gz')), {
    code: 'ENOENT',
  });
  assert.deepEqual(await readdir(dir), []);
});

test('source failure after yielding data destroys stream and removes staging', async (t) => {
  const dir = await workspace(t);
  const failure = new Error('source failed');
  const source = Readable.from((function* () {
    yield Buffer.alloc(64 * 1024);
    throw failure;
  })());
  await assert.rejects(gzipFrom(() => source, join(dir, 'output.gz')), failure);
  assert.equal(source.destroyed, true);
  assert.deepEqual(await readdir(dir), []);
});

test('pre-aborted request never opens source', async (t) => {
  const dir = await workspace(t);
  const controller = new AbortController();
  controller.abort();
  let opened = false;
  await assert.rejects(gzipFrom(() => {
    opened = true;
    return Readable.from([]);
  }, join(dir, 'output.gz'), { signal: controller.signal }), { name: 'AbortError' });
  assert.equal(opened, false);
  assert.deepEqual(await readdir(dir), []);
});

test('in-flight abort destroys source and removes partial output', { timeout: 5000 }, async (t) => {
  const dir = await workspace(t);
  const controller = new AbortController();
  let start;
  const started = new Promise((resolve) => { start = resolve; });
  let pushed = false;
  const source = new Readable({
    read() {
      if (pushed) return;
      pushed = true;
      this.push(Buffer.alloc(64 * 1024));
      start();
    },
  });
  const pending = gzipFrom(() => source, join(dir, 'output.gz'), { signal: controller.signal });
  const rejection = assert.rejects(pending, { name: 'AbortError' });
  await started;
  controller.abort();
  await rejection;
  assert.equal(source.destroyed, true);
  assert.equal(source.closed, true);
  assert.deepEqual(await readdir(dir), []);
});

test('same input and output is not overwritten', async (t) => {
  const dir = await workspace(t);
  const input = join(dir, 'original');
  await writeFile(input, 'keep');
  await assert.rejects(gzipFile(input, input), { code: 'EEXIST' });
  assert.equal(await readFile(input, 'utf8'), 'keep');
  assert.deepEqual(await readdir(dir), ['original']);
});

test('concurrent publishers yield exactly one new output', async (t) => {
  const dir = await workspace(t);
  const output = join(dir, 'output.gz');
  const values = ['first', 'second'];
  const attempts = await Promise.allSettled(values.map((value) =>
    gzipFrom(() => Readable.from([Buffer.from(value)]), output)));
  const succeeded = attempts.map((attempt, i) => attempt.status === 'fulfilled' ? i : -1)
    .filter((i) => i >= 0);
  assert.equal(succeeded.length, 1);
  const rejected = attempts.find((attempt) => attempt.status === 'rejected');
  assert.equal(rejected.reason.code, 'EEXIST');
  const decoded = [];
  await pipeline(createReadStream(output), createGunzip(), new Writable({
    write(chunk, _encoding, callback) {
      decoded.push(chunk); // Only the tiny race fixture is collected in memory.
      callback();
    },
  }));
  assert.equal(Buffer.concat(decoded).toString('utf8'), values[succeeded[0]]);
  assert.deepEqual(await readdir(dir), ['output.gz']);
});
