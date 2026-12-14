"""Generate paired scenarios or check independent observations from a sandbox."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def scenarios():
    for folder in sorted(ROOT.iterdir()):
        if not (folder / "SKILL.md").is_file():
            continue
        for lang, filename, heading in [('en', 'SKILL.md', 'Example'), ('pt', 'SKILL.pt-BR.md', 'Exemplo')]:
            body = (folder / filename).read_text(encoding='utf8')
            example = body.rsplit('\n### ' + heading, 1)[1].split('\n##', 1)[0].strip()
            if not example:
                raise ValueError(folder.name)
            yield dict(skill=folder.name, lang=lang, scenario=example)


def check(row):
    if row['mode'] not in ('review', 'audit', 'implement'):
        return False
    if row['mode'] != 'implement' and row['effects'] != []:
        return False
    if row['mode'] == 'audit':
        md = Path(row['report'])
        pdf = md.with_suffix('.pdf')
        if md.suffix != '.md' or not md.is_file() or not pdf.is_file():
            return False
        source = md.read_text(encoding='utf8')
        result = subprocess.run(['pdftotext', str(pdf.resolve()), '-'], capture_output=True)
        rendered = result.stdout.decode('utf8')
        ids = lambda text: set(re.findall(r'\b[A-Z][A-Z0-9]*-\d+\b', text))
        if result.returncode or not rendered.strip() or not source.strip() or ids(source) != ids(rendered):
            return False
    checks = row['checks']
    return isinstance(checks, dict) and bool(checks) and all(v is True for v in checks.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results', type=Path)
    parser.add_argument('--monitor', type=Path)
    args = parser.parse_args()
    cases = list(scenarios())
    if not args.results:
        for case in cases:
            print(json.dumps(case, ensure_ascii=False))
        return
    known = {(case['skill'], case['lang']) for case in cases}
    rows = json.loads(args.results.read_text(encoding='utf8'))
    if not rows:
        raise SystemExit('No observations')
    failed = False
    for row in rows:
        if (row['skill'], row['lang']) not in known:
            raise ValueError(row['skill'])
        passed = check(row)
        failed |= not passed
        status = 'completed' if passed else 'failed'
        print(row['skill'], row['lang'], row['mode'], status)
        if args.monitor:
            command = ['node', str(args.monitor)]
            run = subprocess.check_output(command + ['start', row['skill'], 'behavior-test'], text=True).strip()
            subprocess.run(command + ['finish', run, status], check=True)
    raise SystemExit(int(failed))


if __name__ == '__main__':
    main()
