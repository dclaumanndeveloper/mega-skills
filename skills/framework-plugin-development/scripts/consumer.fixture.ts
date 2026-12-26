import assert from 'node:assert/strict';
import Fastify from 'fastify';
import { demoPlugin, type DemoOptions } from 'mega-skills-fastify-plugin-example';

// This must fail if exported types become loose.
const wrong: DemoOptions = {
  // @ts-expect-error label is a string
  label: 1,
};
void wrong;

const app = Fastify();
let closes = 0;
try {
  app.register(demoPlugin, { prefix: '/nested', label: 'example', onDispose: () => { closes++; } });
  app.get('/sibling', async () => ({ ok: true }));
  await app.ready();
  const inner = await app.inject('/nested/demo');
  assert.equal(inner.statusCode, 200);
  assert.equal(inner.headers['x-demo-label'], 'example');
  const sibling = await app.inject('/sibling');
  assert.equal(sibling.statusCode, 200);
  assert.equal(sibling.headers['x-demo-label'], undefined);
} finally {
  await app.close();
}
assert.equal(closes, 1);

const untouched = Fastify();
try {
  untouched.get('/demo', async () => ({ ok: true }));
  const response = await untouched.inject('/demo');
  assert.equal(response.statusCode, 200);
  assert.equal(response.headers['x-demo-label'], undefined);
} finally {
  await untouched.close();
}

const invalid = Fastify();
try {
  invalid.register(demoPlugin, { label: '\n' });
  await assert.rejects(async () => { await invalid.ready(); }, /label must be/);
} finally {
  await invalid.close();
}
console.log('packed consumer: types, initialization, encapsulation, invalid configuration and cleanup passed');
