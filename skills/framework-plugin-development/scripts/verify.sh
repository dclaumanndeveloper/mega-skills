#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R plugin "$tmp/plugin"
cp consumer/{app.ts,app.test.mjs,package.json,package-lock.json} "$tmp/"
cd "$tmp"
export npm_config_ignore_scripts=true npm_config_audit=false npm_config_fund=false
(cd plugin && npm pack --pack-destination .. --silent)
npm ci
npm install --no-save --offline ./*.tgz
npm test
npm uninstall --no-save --offline mega-skills-fastify-status-example
node --input-type=module <<'JS'
import assert from "node:assert/strict";
import Fastify from "fastify";
assert.throws(() => import.meta.resolve("mega-skills-fastify-status-example"), {code:"ERR_MODULE_NOT_FOUND"});
const app = Fastify();
assert.equal((await app.inject("/api/status")).statusCode, 404);
await app.close();
JS
