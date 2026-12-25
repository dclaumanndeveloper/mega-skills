import plugin from "./rules.mjs";

export default [
  {
    files: ["**/*.{js,mjs}"],
    plugins: { project: plugin },
    rules: { "project/readable-app-path": "warn" },
  },
  {
    files: ["**/controllers/**/*.{js,mjs}"],
    rules: { "project/no-controller-db": "error" },
  },
];
