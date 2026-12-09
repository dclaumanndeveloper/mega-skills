import { createServer } from 'node:http'
import { randomUUID } from 'node:crypto'
import { existsSync, mkdirSync, readdirSync, readFileSync } from 'node:fs'
import { homedir } from 'node:os'
import { join, resolve } from 'node:path'
import { DatabaseSync } from 'node:sqlite'

const [command, first, second, third, fourth, fifth, ...extra] = process.argv.slice(2)
const statuses = ['running', 'completed', 'failed', 'cancelled']
const slug = /^[a-z0-9][a-z0-9-]{0,79}$/
const validId = /^[0-9a-f-]{36}$/
const usage = 'Comandos: serve [porta] | start <skill> <agente> [total] | progress <id> <etapa> [concluídas] [total] | finish <id> <completed|failed|cancelled> | cancel-stale [minutos]'
const periods = { 7: 7, 30: 30, 90: 90, all: null }
const staleMinutes = 30
const success = value => console.log(value)
const now = () => new Date().toISOString()

try {
  const dir = resolve(process.env.MEGA_SKILLS_DATA_DIR || join(homedir(), '.mega-skills'))
  mkdirSync(dir, { recursive: true, mode: 0o700 })
  const db = new DatabaseSync(join(dir, 'usage.sqlite'))
  db.exec(`
    PRAGMA busy_timeout = 5000;
    PRAGMA journal_mode = WAL;
    CREATE TABLE IF NOT EXISTS runs (
      id TEXT PRIMARY KEY, skill TEXT NOT NULL, agent TEXT NOT NULL,
      status TEXT NOT NULL, started_at TEXT NOT NULL, updated_at TEXT NOT NULL,
      finished_at TEXT, done INTEGER, total INTEGER, step TEXT
    );
    CREATE TABLE IF NOT EXISTS steps (
      sequence INTEGER PRIMARY KEY, run_id TEXT NOT NULL REFERENCES runs(id),
      label TEXT NOT NULL, recorded_at TEXT NOT NULL, done INTEGER, total INTEGER
    );
    CREATE INDEX IF NOT EXISTS steps_run ON steps(run_id, sequence);
  `)

  if (command === 'serve' && !second) {
    const port = first === undefined ? 4317 : Number(first)
    if (!Number.isInteger(port) || port < 1 || port > 65535) throw Error('Porta inválida.')
    const html = readFileSync(new URL('./index.html', import.meta.url))
    const headers = {
      'Cache-Control': 'no-store',
      'X-Content-Type-Options': 'nosniff',
      'Content-Security-Policy': "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'"
    }
    const server = createServer((request, response) => {
      const expectedHost = '127.0.0.1:' + port
      if (request.headers.host !== expectedHost) {
        response.writeHead(403, headers).end()
        return
      }
      if (request.method !== 'GET') {
        response.writeHead(405, { ...headers, Allow: 'GET' }).end()
        return
      }
      const url = new URL(request.url ?? '/', 'http://' + expectedHost)
      if (url.pathname === '/') {
        response.writeHead(200, { ...headers, 'Content-Type': 'text/html; charset=utf-8' }).end(html)
        return
      }
      try {
        if (url.pathname === '/api/usage') {
          const period = url.searchParams.get('days') ?? 'all'
          if (!Object.hasOwn(periods, period)) {
            response.writeHead(400, headers).end()
            return
          }
          const days = periods[period]
          const since = days === null ? '' : new Date(Date.now() - days * 86400000).toISOString()
          const where = since ? 'WHERE started_at >= ?' : ''
          const args = since ? [since] : []
          const usage = db.prepare(`
            SELECT skill, count(*) AS total,
              sum(status = 'completed') AS completed,
              sum(status = 'failed') AS failed,
              sum(status = 'cancelled') AS cancelled,
              sum(status = 'running') AS running,
              round(avg(CASE WHEN finished_at IS NOT NULL THEN
                (julianday(finished_at) - julianday(started_at)) * 86400 END), 1) AS avg_seconds,
              max(started_at) AS last_used
            FROM runs ${where} GROUP BY skill ORDER BY total DESC, skill
          `).all(...args)
          const agents = db.prepare(`
            SELECT agent, count(*) AS total, sum(status = 'completed') AS completed,
              sum(status = 'failed') AS failed
            FROM runs ${where} GROUP BY agent ORDER BY total DESC, agent
          `).all(...args)
          const daily = db.prepare(`
            SELECT date(started_at, 'localtime') AS day, count(*) AS total,
              sum(status = 'completed') AS completed, sum(status = 'failed') AS failed
            FROM runs WHERE started_at >= ? GROUP BY day ORDER BY day
          `).all(new Date(Date.now() - 29 * 86400000).toISOString())
          const cutoff = Date.now() - staleMinutes * 60000
          const active = db.prepare("SELECT * FROM runs WHERE status = 'running' ORDER BY started_at DESC").all()
            .map(run => ({ ...run, stale: Date.parse(run.updated_at) < cutoff }))
          const recent = db.prepare("SELECT * FROM runs WHERE status != 'running' ORDER BY finished_at DESC LIMIT 50").all()
          response.writeHead(200, { ...headers, 'Content-Type': 'application/json; charset=utf-8' })
            .end(JSON.stringify({ period, usage, agents, daily, active, recent, catalog: catalog(db), staleMinutes }))
          return
        }
        const id = url.pathname.match(/^\/api\/runs\/([0-9a-f-]{36})$/)?.[1]
        if (id) {
          const run = db.prepare('SELECT id FROM runs WHERE id = ?').get(id)
          if (run) {
            const steps = db.prepare('SELECT label, recorded_at, done, total FROM steps WHERE run_id = ? ORDER BY sequence').all(id)
            response.writeHead(200, { ...headers, 'Content-Type': 'application/json; charset=utf-8' })
              .end(JSON.stringify(steps))
            return
          }
        }
        response.writeHead(404, headers).end()
      } catch {
        response.writeHead(503, headers).end()
      }
    })
    server.on('error', error => {
      console.error(error.message)
      process.exitCode = 1
    })
    server.listen(port, '127.0.0.1', () => success('http://127.0.0.1:' + port))
  } else if (command === 'start' && slug.test(first ?? '') && slug.test(second ?? '') && !fourth) {
    const total = third === undefined ? null : counter(third, 1)
    const id = randomUUID()
    const timestamp = now()
    db.prepare('INSERT INTO runs (id, skill, agent, status, started_at, updated_at, done, total) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
      .run(id, first, second, 'running', timestamp, timestamp, total === null ? null : 0, total)
    success(id)
  } else if (command === 'progress' && validId.test(first ?? '') && second?.trim() && second.length <= 120 && !fifth && !extra.length) {
    db.exec('BEGIN IMMEDIATE')
    try {
      const run = db.prepare('SELECT * FROM runs WHERE id = ?').get(first)
      if (!run || run.status !== 'running') throw Error('Execução ativa não encontrada.')
      const total = fourth === undefined ? run.total : counter(fourth, 1)
      const done = third === undefined ? run.done : counter(third, 0)
      if (done !== null && (total === null || done > total || done < (run.done ?? 0))) {
        throw Error('Progresso inválido. Informe um total e mantenha etapas concluídas entre o valor anterior e o total.')
      }
      const timestamp = now()
      const label = second.trim()
      db.prepare('UPDATE runs SET step = ?, done = ?, total = ?, updated_at = ? WHERE id = ?')
        .run(label, done, total, timestamp, first)
      db.prepare('INSERT INTO steps (run_id, label, recorded_at, done, total) VALUES (?, ?, ?, ?, ?)')
        .run(first, label, timestamp, done, total)
      db.exec('COMMIT')
    } catch (error) {
      db.exec('ROLLBACK')
      throw error
    }
  } else if (command === 'finish' && validId.test(first ?? '') && statuses.slice(1).includes(second) && !third) {
    const timestamp = now()
    const result = db.prepare(`
      UPDATE runs SET status = ?, updated_at = ?, finished_at = ?,
        done = CASE WHEN ? = 'completed' AND total IS NOT NULL THEN total ELSE done END
      WHERE id = ? AND status = 'running'
    `).run(second, timestamp, timestamp, second, first)
    if (!result.changes && db.prepare('SELECT status FROM runs WHERE id = ?').get(first)?.status !== second) {
      throw Error('Execução ativa não encontrada.')
    }
  } else if (command === 'cancel-stale' && !second) {
    const minutes = first === undefined ? 120 : counter(first, 1)
    const limit = new Date(Date.now() - minutes * 60000).toISOString()
    const timestamp = now()
    const result = db.prepare(`
      UPDATE runs SET status = 'cancelled', updated_at = ?, finished_at = ?
      WHERE status = 'running' AND updated_at < ?
    `).run(timestamp, timestamp, limit)
    success(String(result.changes))
  } else {
    throw Error(usage)
  }
} catch (error) {
  console.error(error.message)
  process.exitCode = 1
}

function counter(value, minimum) {
  const number = Number(value)
  if (!/^\d+$/.test(value) || !Number.isSafeInteger(number) || number < minimum) {
    throw Error('Quantidade de etapas inválida.')
  }
  return number
}

function catalog(db) {
  const root = new URL('../skills/', import.meta.url)
  if (!existsSync(root)) return null
  const names = readdirSync(root, { withFileTypes: true })
    .filter(entry => entry.isDirectory() && existsSync(new URL(entry.name + '/SKILL.md', root)))
    .map(entry => entry.name)
    .sort()
  const used = new Set(db.prepare('SELECT DISTINCT skill FROM runs').all().map(row => row.skill))
  // Estimativa: cerca de 4 caracteres por token no SKILL.md que o agente carrega.
  const tokens = Object.fromEntries(names.map(name =>
    [name, Math.ceil(readFileSync(new URL(name + '/SKILL.md', root), 'utf8').length / 4)]))
  return { total: names.length, used: names.filter(name => used.has(name)).length, unused: names.filter(name => !used.has(name)), tokens }
}
