import type { FastifyPluginAsync } from 'fastify';

export interface DemoOptions {
  label: string;
  onDispose?: () => void;
}

export const demoPlugin: FastifyPluginAsync<DemoOptions> = async (app, options) => {
  if (typeof options.label !== 'string' || !/^[A-Za-z0-9_-]{1,32}$/.test(options.label)) {
    throw new Error('label must be 1-32 ASCII letters, digits, underscores or hyphens');
  }
  app.addHook('onRequest', async (_request, reply) => {
    reply.header('x-demo-label', options.label);
  });
  app.addHook('onClose', async () => {
    options.onDispose?.();
  });
  app.get('/demo', async () => ({ ok: true }));
};
