export default async function statusPlugin(app, options) {
  if (!app.version.startsWith("5.")) throw new Error("Fastify 5 required");
  const { service } = options;
  if (typeof service !== "string" || !/^[a-zA-Z0-9_-]{1,40}$/.test(service)) {
    throw new TypeError("Invalid service name");
  }
  // Fastify encapsulation keeps this hook local to the plugin's routes.
  app.addHook("onRequest", async (_request, reply) => {
    reply.header("Cache-Control", "no-store");
  });
  app.get("/status", async () => ({ service, status: "ok" }));
}
