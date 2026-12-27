import type { FastifyPluginAsync } from "fastify";
export interface StatusOptions { service: string }
declare const statusPlugin: FastifyPluginAsync<StatusOptions>;
export default statusPlugin;
