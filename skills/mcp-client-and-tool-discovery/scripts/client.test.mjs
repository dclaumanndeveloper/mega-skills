import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ErrorCode } from '@modelcontextprotocol/sdk/types.js';
import { connectFixture } from './client.mjs';

async function connected(t, mode) {
  const session = await connectFixture(mode);
  t.after(() => session.close());
  return session;
}

test('negotiates capabilities and discovers all pages, exposing only approved tools', async (t) => {
  const session = await connected(t);
  assert.equal(session.server.name, 'local-mcp-fixture');
  const discovery = await session.discover();
  assert.deepEqual(discovery.tools.map((tool) => tool.name), ['double', 'read_counts']);
  assert.deepEqual(discovery.resources.map((resource) => resource.uri), ['fixture://help']);
  assert.deepEqual(discovery.prompts.map((prompt) => prompt.name), ['explain']);
  assert.equal(discovery.totalTools, 3);
});

test('calls allowed tool and validates independent result', async (t) => {
  const session = await connected(t);
  await session.discover();
  assert.deepEqual(await session.call('double', { value: 12 }), { value: 24 });
});

test('rejects unapproved tool, unknown tool and malformed input before dispatch', async (t) => {
  const session = await connected(t);
  await session.discover();
  await assert.rejects(session.call('blocked_mutation', {}), /not allowed/);
  await assert.rejects(session.call('unknown', {}), /not allowed/);
  for (const bad of [{ value: '1' }, { value: 101 }, { value: 1, extra: true }, null]) {
    await assert.rejects(session.call('double', bad), /invalid arguments/);
  }
  assert.deepEqual(await session.call('read_counts', {}), { calls: 0, mutations: 0 });
});

test('rejects invocation before discovery and after disconnect', async (t) => {
  const session = await connected(t);
  await assert.rejects(session.call('double', { value: 3 }), /not allowed/);
  await session.discover();
  await session.close();
  assert.equal(session.pid, null);
  await assert.rejects(session.call('double', { value: 3 }), /closed/);
});

test('tool-level error is not success and is not retried', async (t) => {
  const session = await connected(t);
  await session.discover();
  await assert.rejects(session.call('double', { value: 13 }), /tool error/);
  assert.deepEqual(await session.call('read_counts', {}), { calls: 1, mutations: 0 });
});

test('client deadline rejects a slow tool call without retry', { timeout: 10000 }, async (t) => {
  const session = await connected(t);
  await session.discover();
  await assert.rejects(session.call('double', { value: 99 }, { timeout: 200 }), {
    code: ErrorCode.RequestTimeout,
  });
  assert.deepEqual(await session.call('read_counts', {}), { calls: 1, mutations: 0 });
});

test('schema drift fails closed', async (t) => {
  const session = await connected(t, 'drift');
  await assert.rejects(session.discover(), /contract changed/);
  await assert.rejects(session.call('double', { value: 4 }), /not allowed/);
});

test('cursor loop fails closed', async (t) => {
  const session = await connected(t, 'cursor-loop');
  await assert.rejects(session.discover(), /repeated cursor/);
  await assert.rejects(session.call('double', { value: 4 }), /not allowed/);
});

test('unexpected structured result does not enter agent context', async (t) => {
  const session = await connected(t, 'bad-result');
  await session.discover();
  await assert.rejects(session.call('double', { value: 5 }), /invalid result/);
});

test('protocol error is distinct from a tool-error response', async (t) => {
  const session = await connected(t, 'protocol-error');
  await session.discover();
  await assert.rejects(session.call('double', { value: 5 }), { code: ErrorCode.InvalidParams });
});

test('caller cancellation of live request does not replay it', { timeout: 10000 }, async (t) => {
  const session = await connected(t);
  await session.discover();
  const controller = new AbortController();
  const pending = session.call('double', { value: 99 }, { signal: controller.signal });
  const rejection = assert.rejects(pending);
  assert.deepEqual(await session.call('read_counts', {}), { calls: 1, mutations: 0 });
  controller.abort();
  await rejection;
  assert.deepEqual(await session.call('read_counts', {}), { calls: 1, mutations: 0 });
});

test('close rejects in-flight request and releases subprocess', { timeout: 10000 }, async (t) => {
  const session = await connected(t);
  await session.discover();
  const pending = session.call('double', { value: 99 });
  const rejection = assert.rejects(pending);
  assert.deepEqual(await session.call('read_counts', {}), { calls: 1, mutations: 0 });
  await session.close();
  await rejection;
  assert.equal(session.pid, null);
});
