// Client-owned policy for one explicitly trusted synthetic stdio server.
// Never accept the subprocess command, arguments or policy from model output.
import { isDeepStrictEqual } from 'node:util';
import { fileURLToPath } from 'node:url';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
import { doubleInput, emptyInput, objectWithKeys, validDouble, validEmpty } from './contracts.mjs';

const policy = new Map([
  ['double', {
    input: doubleInput, validate: validDouble,
    result: (value, args) => objectWithKeys(value, ['value']) && value.value === args.value * 2,
  }],
  ['read_counts', {
    input: emptyInput, validate: validEmpty,
    result: (value) => objectWithKeys(value, ['calls', 'mutations']) &&
      [value.calls, value.mutations].every((n) => Number.isSafeInteger(n) && n >= 0),
  }],
]);

async function collectPages(load, key) {
  const items = [];
  const cursors = new Set();
  let cursor;
  for (let page = 0; page < 10; page++) {
    const result = await load(cursor === undefined ? {} : { cursor }, { timeout: 5000 });
    items.push(...result[key]);
    if (items.length > 100) throw new Error('discovery item limit exceeded');
    if (result.nextCursor === undefined) return items;
    cursor = result.nextCursor;
    if (cursors.has(cursor)) throw new Error('repeated cursor');
    cursors.add(cursor);
  }
  throw new Error('discovery page limit exceeded');
}

export async function connectFixture(mode = 'normal') {
  if (!['normal', 'drift', 'cursor-loop', 'bad-result', 'protocol-error'].includes(mode)) {
    throw new Error('invalid fixture mode');
  }
  const client = new Client({ name: 'policy-client-fixture', version: '1.0.0' });
  const transport = new StdioClientTransport({
    command: process.execPath,
    args: [fileURLToPath(new URL('./fixture-server.mjs', import.meta.url)), mode],
  });
  const allowed = new Set();
  let closed = false;
  let discovering = false;
  client.onclose = () => { closed = true; allowed.clear(); };
  try {
    await client.connect(transport, { timeout: 10000 });
    const server = client.getServerVersion();
    const caps = client.getServerCapabilities() ?? {};
    if (!caps.tools) throw new Error('tool capability missing');
    // Server metadata is descriptive, not a cryptographic identity check.
    return {
      server,
      get pid() { return transport.pid; },
      async discover() {
        if (closed) throw new Error('session closed');
        if (discovering) throw new Error('discovery already in progress');
        discovering = true;
        allowed.clear();
        try {
          const tools = await collectPages((params, options) => client.listTools(params, options), 'tools');
          const resources = caps.resources
            ? await collectPages((params, options) => client.listResources(params, options), 'resources') : [];
          const prompts = caps.prompts
            ? await collectPages((params, options) => client.listPrompts(params, options), 'prompts') : [];
          const seen = new Set();
          const visible = [];
          for (const remote of tools) {
            if (seen.has(remote.name)) throw new Error('duplicate tool name');
            seen.add(remote.name);
            const local = policy.get(remote.name);
            if (!local) continue;
            if (!isDeepStrictEqual(remote.inputSchema, local.input)) throw new Error('tool contract changed');
            // Expose only locally reviewed fields, not untrusted server descriptions.
            visible.push({ name: remote.name, inputSchema: structuredClone(local.input) });
          }
          if (closed) throw new Error('session closed');
          for (const item of visible) allowed.add(item.name);
          return { tools: visible, resources, prompts, totalTools: tools.length };
        } finally { discovering = false; }
      },
      async call(name, args, { timeout = 5000, signal } = {}) {
        if (closed) throw new Error('session closed');
        const local = policy.get(name);
        if (!local || !allowed.has(name)) throw new Error('tool not allowed');
        if (!local.validate(args)) throw new Error('invalid arguments');
        if (!Number.isFinite(timeout) || timeout <= 0 || timeout > 10000) throw new Error('invalid timeout');
        const result = await client.callTool({ name, arguments: args }, undefined, { timeout, signal });
        if (result.isError) throw new Error('tool error');
        if (!local.result(result.structuredContent, args)) throw new Error('invalid result');
        return result.structuredContent;
      },
      async close() {
        closed = true;
        allowed.clear();
        await client.close();
      },
    };
  } catch (error) {
    try { await client.close(); } catch (cleanup) {
      throw new AggregateError([error, cleanup], 'connection and cleanup failed');
    }
    throw error;
  }
}
