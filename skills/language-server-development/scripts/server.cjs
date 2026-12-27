// Document-local language: one "let name" or "use name" per line.
const { createConnection, TextDocuments, TextDocumentSyncKind, ResponseError } =
  require("vscode-languageserver/node");
const { TextDocument } = require("vscode-languageserver-textdocument");
const rpc = createConnection(process.stdin, process.stdout);
const docs = new TextDocuments(TextDocument);
const index = new Map();

rpc.onInitialize(() => ({ capabilities: {
  textDocumentSync: TextDocumentSyncKind.Incremental,
  completionProvider: {}, hoverProvider: true, definitionProvider: true,
  referencesProvider: true, renameProvider: true, codeActionProvider: true
} }));

docs.onDidChangeContent(({document}) => {
  const {uri, version} = document;
  const defs = new Map(), tokens = [], diagnostics = [];
  const range = (line, start, end) => ({
    start: {line, character: start}, end: {line, character: end}
  });
  for (const [line, raw] of document.getText().split(/\r\n|\r|\n/).entries()) {
    if (!raw.trim()) continue;
    const match = /^\s*(let|use)\s+([a-zA-Z_]\w*)\s*$/.exec(raw);
    if (!match) {
      diagnostics.push({range: range(line, 0, raw.length), severity: 1,
        message: "Expected let NAME or use NAME"});
      continue;
    }
    const [, op, name] = match;
    const token = {name, op, range: range(line, raw.trimEnd().length - name.length,
      raw.trimEnd().length)};
    tokens.push(token);
    if (op === "let") {
      if (defs.has(name)) diagnostics.push({range: token.range, severity: 1,
        message: "Duplicate declaration"});
      else defs.set(name, token);
    }
  }
  for (const token of tokens) {
    if (!defs.has(token.name)) diagnostics.push({range: token.range, severity: 1,
      code: "undefined", message: "Undefined: " + token.name});
  }
  index.set(uri, {defs, tokens, version});
  rpc.sendDiagnostics({uri, version, diagnostics});
});
docs.onDidClose(({document}) => {
  index.delete(document.uri);
  rpc.sendDiagnostics({uri: document.uri, diagnostics: []});
});

function symbol({textDocument: {uri}, position: pos}) {
  const doc = index.get(uri);
  const token = doc?.tokens.find(({range: r}) => r.start.line === pos.line &&
    r.start.character <= pos.character && pos.character < r.end.character);
  if (!token || !doc.defs.has(token.name)) return null;
  const matches = doc.tokens.filter(t => t.name === token.name);
  if (matches.filter(t => t.op === "let").length !== 1) return null;
  return {uri, doc, matches, name: token.name, definition: doc.defs.get(token.name)};
}

rpc.onCompletion(({textDocument: {uri}}) =>
  Array.from(index.get(uri)?.defs.keys() ?? [], label => ({label, kind: 6})));
rpc.onHover(p => {
  const s = symbol(p);
  return s && {contents: {kind: "plaintext", value: "let " + s.name}};
});
rpc.onDefinition(p => {
  const s = symbol(p);
  return s && {uri: s.uri, range: s.definition.range};
});
rpc.onReferences(p => {
  const s = symbol(p);
  return s ? s.matches.filter(t => p.context.includeDeclaration || t.op !== "let")
    .map(t => ({uri: s.uri, range: t.range})) : [];
});
rpc.onRenameRequest(p => {
  const s = symbol(p);
  if (!s || typeof p.newName !== "string" || !/^[a-zA-Z_]\w*$/.test(p.newName)
      || s.doc.defs.has(p.newName) || s.doc.tokens.some(t => t.name === p.newName)) {
    throw new ResponseError(-32602, "Invalid, ambiguous or conflicting rename");
  }
  return {changes: {[s.uri]: s.matches.map(t => ({range: t.range, newText: p.newName}))}};
});
rpc.onCodeAction(({textDocument: {uri}, range, context}) => {
  const doc = index.get(uri);
  if (!doc || (context.only && !context.only.includes("quickfix"))) return [];
  const names = new Set(doc.tokens.filter(t => !doc.defs.has(t.name) &&
    t.range.start.line >= range.start.line && t.range.start.line <= range.end.line)
    .map(t => t.name));
  const zero = {line: 0, character: 0};
  return Array.from(names, name => ({
    title: "Declare " + name, kind: "quickfix",
    edit: {changes: {[uri]: [{range: {start: zero, end: zero}, newText: "let " + name + "\n"}]}}
  }));
});
docs.listen(rpc);
rpc.listen();
