import test from "node:test";
import assert from "node:assert/strict";
import { buildApp } from "./app.ts";
import Fastify from "fastify";
import plugin from "mega-skills-fastify-status-example";

test("registered hook affects only the plugin scope", async t => {
  const app = buildApp("store");
  t.after(() => app.close());
  const response = await app.inject("/api/status");
  assert.equal(response.statusCode, 200);
  assert.deepEqual(response.json(), { service: "store", status: "ok" });
  assert.equal(response.headers["cache-control"], "no-store");
  assert.equal((await app.inject("/")).headers["cache-control"], undefined);
  assert.equal((await app.inject("/status")).statusCode, 404);
});

test("invalid configuration fails startup", async t => {
  const app = buildApp("bad name");
  t.after(() => app.close());
  await assert.rejects(app.ready(), /Invalid service name/);
});

test("multiple registrations stay isolated by prefix", async t => {
  const app = buildApp("first");
  t.after(() => app.close());
  app.register(plugin, { prefix: "/other", service: "second" });

  assert.equal((await app.inject("/api/status")).json().service, "first");
  assert.equal((await app.inject("/other/status")).json().service, "second");
});

test("duplicate routes are rejected", async t => {
  const app = buildApp("one");
  t.after(() => app.close());
  app.register(plugin, { prefix: "/api", service: "two" });
  await assert.rejects(app.ready(), { code: "FST_ERR_DUPLICATED_ROUTE" });
});
