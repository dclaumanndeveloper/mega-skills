const fs = require("node:fs");
const assert = require("node:assert/strict");
const test = require("node:test");
const tm = require("vscode-textmate");
const oni = require("vscode-oniguruma");

test("Sprig scopes, escaped quotes, incomplete edits and throughput", async () => {
  await oni.loadWASM(fs.readFileSync(require.resolve("vscode-oniguruma/release/onig.wasm")));
  const registry = new tm.Registry({
    onigLib: Promise.resolve(oni),
    loadGrammar: async () => require("./sprig.tmLanguage.json"),
  });
  const grammar = await registry.loadGrammar("source.sprig");
  let state = tm.INITIAL;
  function tokens(line) {
    const result = grammar.tokenizeLine(line, state);
    state = result.ruleStack;
    return result.tokens.map(t => [line.slice(t.startIndex, t.endIndex), t.scopes.at(-1)]);
  }
  const lines = fs.readFileSync("sample.sprig", "utf8").trim().split(/\r?\n/);
  const all = lines.flatMap(tokens);
  for (const [fragment, scope] of [
    ["let", "keyword.declaration"], ["label", "variable.other"],
    ["olá # ", "string.quoted.double"], ['\\"', "constant.character.escape"],
    ["# note", "comment.line.number-sign"], ["42", "constant.numeric"],
  ]) {
    assert.ok(all.some(([text, name]) => text === fragment && name === scope + ".sprig"), fragment);
  }
  tokens('let unfinished = "');
  assert.equal(tokens("let letter = 1;")[2][1], "variable.other.sprig");
  const start = performance.now();
  for (let i = 0; i < 10000; i++) tokens(lines[i % lines.length]);
  console.log("10000 lines (ms)", performance.now() - start);
  registry.dispose();
});
