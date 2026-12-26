import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';

const root = fileURLToPath(new URL('.', import.meta.url));
const temp = mkdtempSync(join(tmpdir(), 'mega-plugin-consumer-'));
const npmCli = process.env.npm_execpath;
assert.ok(npmCli, 'run via npm test');
const npm = (args, cwd) => execFileSync(process.execPath, [npmCli, ...args], {
  cwd, encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit']
});

try {
  const [pack] = JSON.parse(npm(['pack', '--json', '--ignore-scripts', '--pack-destination', temp], root));
  assert.ok(pack.files.some(f => f.path === 'dist/plugin.js'));
  assert.ok(pack.files.some(f => f.path === 'dist/plugin.d.ts'));
  assert.ok(!pack.files.some(f => f.path === 'plugin.ts'));
  const consumerManifest = {
    name: 'separate-consumer', version: '1.0.0', private: true, type: 'module', dependencies: {
      'mega-skills-fastify-plugin-example': './' + pack.filename,
      fastify: '5.12.10'
    }, devDependencies: { '@types/node': '24.10.1' }
  };
  writeFileSync(join(temp, 'package.json'), JSON.stringify(consumerManifest));
  // Reuse the pinned host dependency graph instead of asking the offline npm
  // client for package metadata (npm ci only guarantees cached tarballs).
  const lock = JSON.parse(readFileSync(join(root, 'package-lock.json'), 'utf8'));
  lock.name = consumerManifest.name;
  lock.version = consumerManifest.version;
  lock.packages[''] = consumerManifest;
  delete lock.packages['node_modules/typescript'];
  for (const [key, dep] of Object.entries(lock.packages)) {
    if (key && !['node_modules/@types/node', 'node_modules/undici-types'].includes(key)) {
      delete dep.dev;
    }
  }
  lock.packages['node_modules/mega-skills-fastify-plugin-example'] = {
    version: pack.version,
    resolved: 'file:' + pack.filename,
    integrity: pack.integrity,
    engines: { node: '>=22' },
    peerDependencies: { fastify: '5.12.10' }
  };
  writeFileSync(join(temp, 'package-lock.json'), JSON.stringify(lock));
  writeFileSync(join(temp, 'tsconfig.json'), readFileSync(join(root, 'tsconfig.json'), 'utf8')
    .replace('"plugin.ts"', '"consumer.ts"'));
  npm(['ci', '--offline', '--ignore-scripts', '--no-audit', '--no-fund'], temp);
  const sample = readFileSync(join(root, 'consumer.fixture.ts'), 'utf8');
  writeFileSync(join(temp, 'consumer.ts'), sample);
  execFileSync(process.execPath, [resolve(root, 'node_modules/typescript/bin/tsc'), '--project', join(temp, 'tsconfig.json')], { cwd: temp, stdio: 'inherit' });
  execFileSync(process.execPath, [join(temp, 'dist/consumer.js')], { cwd: temp, stdio: 'inherit' });
} finally {
  rmSync(temp, { recursive: true, force: true });
}
