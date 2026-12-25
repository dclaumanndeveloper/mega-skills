// Only static ESM sources. File scope is set by the consuming flat config.
function sources(check) {
  function visit(node) {
    if (typeof node.source?.value === "string") check(node.source);
  }
  return { ImportDeclaration: visit, ExportNamedDeclaration: visit, ExportAllDeclaration: visit };
}

const boundary = {
  meta: {
    type: "problem", schema: [],
    messages: { blocked: "Controllers must access @app/db through a service." },
  },
  create(context) {
    return sources(node => {
      if (node.value === "@app/db" || node.value.startsWith("@app/db/")) {
        context.report({ node, messageId: "blocked" });
      }
    });
  },
};

const readablePath = {
  meta: {
    type: "suggestion", schema: [], fixable: "code",
    messages: { escaped: "Spell internal module paths without escape sequences." },
  },
  create(context) {
    return sources(node => {
      // Limit rewrites to ASCII paths with no quotes, control characters or backslashes.
      if (!/^@app\/[a-zA-Z0-9_./-]+$/.test(node.value)) return;
      const raw = context.sourceCode.getText(node);
      const quote = raw[0];
      if (!["'", '"'].includes(quote) || raw.includes("\n") || raw.includes("\r")) return;
      const replacement = quote + node.value + quote;
      if (raw !== replacement) {
        context.report({
          node, messageId: "escaped",
          fix: fixer => fixer.replaceText(node, replacement),
        });
      }
    });
  },
};

export default {
  rules: { "no-controller-db": boundary, "readable-app-path": readablePath },
};
