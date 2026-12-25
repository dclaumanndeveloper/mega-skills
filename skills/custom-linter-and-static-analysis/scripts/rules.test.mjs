import { test } from "node:test";
import assert from "node:assert/strict";
import { Linter } from "eslint";
import config from "./eslint.config.mjs";

const lint = new Linter();
const ctrl = { filename: "src/controllers/users.js" };
const check = code => lint.verifyAndFix(code, config, ctrl);
const blocked = "project/no-controller-db";

test("flags static database imports and re-exports without rewriting architecture", () => {
  for (const code of [
    'import db from "@app/db";', 'import "@app/db/client";',
    'export * from "@app/db";', 'export {query} from "@app/db";',
  ]) {
    const result = check(code);
    assert.deepEqual(result.messages.map(m => m.ruleId), [blocked]);
    assert.equal(result.fixed, false);
  }
});

test("allows services, similar names and text outside imports", () => {
  assert.deepEqual(lint.verify('import "@app/db";', config, {filename: "src/services/user.js"}), []);
  assert.deepEqual(check('import "@app/dbtools"; const s = "@app/db"; // @app/db').messages, []);
});

test("preserves binding, comments, quotes and module identity on repeat", () => {
  const input = String.raw`import {read as load} from /* keep */ '@app/\u0063ore';`;
  const result = check(input);
  assert.equal(result.output, "import {read as load} from /* keep */ '@app/core';");
  assert.deepEqual(result.messages, []);
  assert.equal(check(result.output).fixed, false);
});

test("escaped database import still fails after formatting", () => {
  const result = check(String.raw`import "@app/\x64b";`);
  assert.equal(result.output, 'import "@app/db";');
  assert.deepEqual(result.messages.map(m => m.ruleId), [blocked]);
});

test("leaves third party modules and unsafe literal rewrites alone", () => {
  const code = String.raw`import "lib/\x61"; import "@app/a\x27b";`;
  assert.equal(check(code).output, code);
  assert.deepEqual(check(code).messages, []);
});
