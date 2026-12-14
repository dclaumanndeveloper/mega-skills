"""Run trusted, synthetic case files against local agent CLIs."""
import argparse
import json
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from check import ROOT, check

TOOLS = {'codex': 'codex', 'claude': 'claude', 'cursor': 'cursor-agent',
         'antigravity': 'antigravity'}


def command(agent, model, mode):
    if agent == 'codex':
        sandbox = 'read-only' if mode == 'review' else 'workspace-write'
        return ['codex', 'exec', '--ignore-user-config', '--ephemeral',
                '--skip-git-repo-check', '--json', '--sandbox', sandbox, '-m', model, '-']
    if agent == 'claude':
        return ['claude', '-p', '--output-format', 'json', '--model', model,
                '--no-session-persistence', '--tools', 'Read' if mode == 'review' else 'Read,Write,Edit',
                '--permission-mode', 'dontAsk' if mode == 'review' else 'acceptEdits']
    raise ValueError('Use a sandbox adapter for this CLI')


def parse_output(agent, stdout):
    if agent == 'claude':
        data = json.loads(stdout)
        if data.get('is_error'):
            raise ValueError('agent error')
        return data['result'], data.get('usage', {}), data.get('total_cost_usd')
    messages, usage = [], {}
    for line in stdout.splitlines():
        event = json.loads(line)
        item = event.get('item', {})
        if event.get('type') == 'item.completed' and item.get('type') == 'agent_message':
            messages.append(item['text'])
        if event.get('type') == 'turn.completed':
            usage = event.get('usage', {})
    if not messages:
        raise ValueError('missing agent response')
    return messages[-1], usage, None


def snapshot(folder):
    files = {}
    for path in folder.rglob('*'):
        if path.is_symlink():
            raise ValueError('unexpected symbolic link')
        if path.is_file():
            files[str(path.relative_to(folder))] = path.read_bytes()
    return files


def run_case(case, lang, agent, model, timeout):
    slug = case['skill']
    if Path(slug).name != slug or slug in ('', '..'):
        raise ValueError('invalid skill')
    source = ROOT / slug / ('SKILL.md' if lang == 'en' else 'SKILL.pt-BR.md')
    mode = case['mode']
    if mode not in ('review', 'audit', 'implement'):
        raise ValueError('invalid mode')
    prompt = source.read_text(encoding='utf8') + '\n\n' + case['prompts'][lang]
    row = dict(skill=slug, case=case['id'], lang=lang, agent=agent, model=model, mode=mode)
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        (work / 'input.txt').write_text(case['input'], encoding='utf8')
        before = snapshot(work)
        started = time.monotonic()
        try:
            proc = subprocess.run(command(agent, model, mode), cwd=work, input=prompt,
                                  text=True, capture_output=True, timeout=timeout, check=True)
            answer, usage, cost = parse_output(agent, proc.stdout)
            after = snapshot(work)
            changes = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
            if mode == 'audit':
                changes -= {'report.md', 'report.pdf'}
                row['report'] = str(work / 'report.md')
            expected = case['contains'][lang]
            checks = {'answer': bool(expected) and all(term.casefold() in answer.casefold() for term in expected)}
            if mode == 'implement':
                checks['change'] = changes == {'input.txt'} and after.get('input.txt') == case['expected'].encode()
            row.update(effects=sorted(changes), checks=checks, usage=usage, cost_usd=cost)
            row['status'] = 'completed' if check(row) else 'failed'
            row.pop('report', None)
        except (OSError, subprocess.SubprocessError, ValueError, KeyError) as error:
            row.update(status='error', error=type(error).__name__)
        row['seconds'] = round(time.monotonic() - started, 3)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cases', type=Path)
    parser.add_argument('--agent', action='append', help='codex:MODEL or claude:MODEL')
    parser.add_argument('--timeout', type=int, default=120)
    parser.add_argument('--monitor', type=Path)
    args = parser.parse_args()
    if not args.agent:
        for name, binary in TOOLS.items():
            print(name, shutil.which(binary) or 'missing', 'native' if name in ('claude','codex') else 'adapter required')
        return
    if not args.cases:
        parser.error('--cases required')
    cases = json.loads(args.cases.read_text(encoding='utf8'))
    if not cases:
        parser.error('empty cases')
    exit_code = 0
    for target in args.agent:
        agent, model = target.split(':', 1)
        if agent not in ('codex', 'claude') or not model:
            parser.error('expected codex:MODEL or claude:MODEL')
        for lang in ('en', 'pt'):
            passed = errors = 0
            for case in cases:
                row = run_case(case, lang, agent, model, args.timeout)
                print(json.dumps(row), flush=True)
                passed += row['status'] == 'completed'
                errors += row['status'] == 'error'
                if args.monitor:
                    cli = ['node', str(args.monitor)]
                    run = subprocess.check_output(cli + ['start', row['skill'], 'behavior-' + agent], text=True).strip()
                    status = 'cancelled' if row['status'] == 'error' else row['status']
                    subprocess.run(cli + ['finish', run, status], check=True, stdout=subprocess.DEVNULL)
            tested = len(cases) - errors
            print(json.dumps(dict(target=target, lang=lang, errors=errors, tested=tested,
                                  accuracy=passed/tested if tested else None)))
            exit_code = max(exit_code, 2 if errors else int(passed != tested))
    raise SystemExit(exit_code)


if __name__ == '__main__':
    main()
