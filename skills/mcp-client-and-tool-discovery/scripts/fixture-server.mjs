// Synthetic, local-only server; blocked mutation changes only an in-memory counter.
import { setTimeout as sleep } from 'node:timers/promises';
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema, ListToolsRequestSchema, ListResourcesRequestSchema,
  ListPromptsRequestSchema, ReadResourceRequestSchema, GetPromptRequestSchema, McpError, ErrorCode,
} from '@modelcontextprotocol/sdk/types.js';
import { doubleInput, emptyInput, validDouble, validEmpty } from './contracts.mjs';

const mode = process.argv[2] ?? 'normal';
let calls = 0;
let mutations = 0;
const server = new Server(
  { name: 'local-mcp-fixture', version: '1.0.0' },
  { capabilities: { tools: {}, resources: {}, prompts: {} } },
);
const tool = (name, inputSchema) => ({ name, inputSchema, description: 'Synthetic fixture' });
server.setRequestHandler(ListToolsRequestSchema, async ({ params }) => {
  if (!params.cursor) {
    return {
      tools: [tool('double', mode === 'drift' ? emptyInput : doubleInput), tool('read_counts', emptyInput)],
      nextCursor: 'second',
    };
  }
  if (params.cursor !== 'second') throw new McpError(ErrorCode.InvalidParams, 'unknown cursor');
  return mode === 'cursor-loop'
    ? { tools: [], nextCursor: 'second' }
    : { tools: [tool('blocked_mutation', emptyInput)] };
});
server.setRequestHandler(ListResourcesRequestSchema, async () => ({
  resources: [{ uri: 'fixture://help', name: 'Fixture help', mimeType: 'text/plain' }],
}));
server.setRequestHandler(ListPromptsRequestSchema, async () => ({
  prompts: [{ name: 'explain', description: 'Synthetic prompt' }],
}));
server.setRequestHandler(ReadResourceRequestSchema, async ({ params }) => {
  if (params.uri !== 'fixture://help') throw new McpError(ErrorCode.InvalidParams, 'unknown resource');
  return { contents: [{ uri: params.uri, mimeType: 'text/plain', text: 'Synthetic help only' }] };
});
server.setRequestHandler(GetPromptRequestSchema, async ({ params }) => {
  if (params.name !== 'explain') throw new McpError(ErrorCode.InvalidParams, 'unknown prompt');
  return { messages: [{ role: 'user', content: { type: 'text', text: 'Explain the synthetic fixture.' } }] };
});
function result(value) {
  return { structuredContent: value, content: [{ type: 'text', text: JSON.stringify(value) }] };
}
server.setRequestHandler(CallToolRequestSchema, async ({ params }, { signal }) => {
  const args = params.arguments ?? {};
  if (params.name === 'read_counts' && validEmpty(args)) return result({ calls, mutations });
  if (params.name === 'blocked_mutation' && validEmpty(args)) {
    mutations++;
    return result({ mutations });
  }
  if (params.name !== 'double' || !validDouble(args)) {
    throw new McpError(ErrorCode.InvalidParams, 'invalid tool or arguments');
  }
  calls++;
  if (mode === 'protocol-error') throw new McpError(ErrorCode.InvalidParams, 'synthetic protocol error');
  if (mode === 'bad-result') return result({ value: 'not a number' });
  if (args.value === 13) return { isError: true, content: [{ type: 'text', text: 'synthetic tool failure' }] };
  if (args.value === 99) await sleep(3000, undefined, { signal });
  return result({ value: args.value * 2 });
});
await server.connect(new StdioServerTransport());
