import { createReadStream, createWriteStream } from 'node:fs';
import { link, mkdtemp, rm } from 'node:fs/promises';
import { dirname, join, resolve } from 'node:path';
import { pipeline } from 'node:stream/promises';
import { createGzip } from 'node:zlib';

/**
 * Compress a stream into a new file without replacing an existing destination.
 * The factory is called only after staging exists and cancellation is checked.
 * It must return a fresh readable stream owned by this operation.
 * The destination directory/filesystem must support hard links.
 * No overwrite, no crash-durability guarantee; cancellation is cooperative.
 */
export async function gzipFrom(sourceFactory, outputPath, { signal } = {}) {
  signal?.throwIfAborted();
  const output = resolve(outputPath);
  // Stage on the same filesystem so publication can use a no-replace hard link.
  const staging = await mkdtemp(join(dirname(output), '.gzip-'));
  const temporary = join(staging, 'data.gz');
  let failure;
  let failed = false;
  let published = false;
  try {
    signal?.throwIfAborted();
    await pipeline(
      sourceFactory(),
      createGzip(),
      createWriteStream(temporary, { flags: 'wx' }),
      { signal },
    );
    signal?.throwIfAborted();
    // Commit boundary: cancellation after link starts does not roll back output.
    // link rejects EEXIST rather than replacing another writer's destination.
    await link(temporary, output);
    published = true;
  } catch (error) {
    failed = true;
    failure = error;
    throw error;
  } finally {
    try {
      await rm(staging, { recursive: true, force: true });
    } catch (cleanupError) {
      if (failed) {
        throw new AggregateError([failure, cleanupError], 'stream and staging cleanup failed');
      }
      if (published) {
        throw new Error('output was published but staging cleanup failed', { cause: cleanupError });
      }
      throw cleanupError;
    }
  }
}

export function gzipFile(inputPath, outputPath, options) {
  return gzipFrom(() => createReadStream(inputPath), outputPath, options);
}
