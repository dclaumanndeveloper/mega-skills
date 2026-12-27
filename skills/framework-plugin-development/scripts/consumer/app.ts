import Fastify from "fastify";
import statusPlugin from "mega-skills-fastify-status-example";

export function buildApp(service: string) {
  const app = Fastify();
  app.register(statusPlugin, { prefix: "/api", service });
  app.get("/", async () => ({ home: true }));
  return app;
}
