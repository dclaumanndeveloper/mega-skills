#!/usr/bin/env python3
"""Valida bundles/bundles.json e imprime o comando de instalação de um pacote.

  python3 scripts/bundles.py            # valida (usado no CI)
  python3 scripts/bundles.py --list     # lista os pacotes
  python3 scripts/bundles.py --write-marketplace  # regenera .claude-plugin/marketplace.json
  python3 scripts/bundles.py security   # imprime o comando de instalação
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = 'dclaumanndeveloper/mega-skills'
data = json.loads((ROOT / 'bundles' / 'bundles.json').read_text(encoding='utf8'))['bundles']
existing = {p.name for p in (ROOT / 'skills').iterdir() if (p / 'SKILL.md').is_file()}

def validate():
    errs, seen = [], set()
    for b in data:
        n = b['name']
        if n in seen: errs.append(f'{n}: pacote duplicado')
        seen.add(n)
        for k in ('title', 'description'):
            if not all(b.get(k, {}).get(l) for l in ('en', 'pt')): errs.append(f'{n}: {k} precisa de en e pt')
        sk = b['skills']
        if len(sk) != len(set(sk)): errs.append(f'{n}: skill repetida')
        if not 5 <= len(sk) <= 15: errs.append(f'{n}: use de 5 a 15 skills (tem {len(sk)})')
        errs += [f'{n}: skill inexistente "{s}"' for s in sk if s not in existing]
    return errs

def marketplace():
    """Um plugin com todas as skills e um plugin por pacote, todos com source na raiz."""
    plugins = [{'name': 'mega-skills', 'source': './', 'description': 'All skills from the mega-skills catalog'}]
    for b in data:
        plugins.append({
            'name': f'mega-skills-{b["name"]}',
            'source': './',
            'description': f'{b["title"]["en"]}: {b["description"]["en"]}',
            'skills': [f'./skills/{s}' for s in b['skills']],
        })
    return {
        'name': 'mega-skills',
        'owner': {'name': 'dclaumanndeveloper'},
        'metadata': {'description': 'Catalog of 300+ skills for AI coding agents (EN/PT)'},
        'plugins': plugins,
    }


def marketplace_text():
    return json.dumps(marketplace(), indent=2, ensure_ascii=False) + '\n'


MARKETPLACE = ROOT / '.claude-plugin' / 'marketplace.json'


def command(b):
    flags = ' '.join(f'--skill "{s}"' for s in b['skills'])
    return f'npx --yes skills add {REPO} {flags} -g -y'

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        errs = validate()
        if MARKETPLACE.read_text(encoding='utf8') != marketplace_text():
            errs.append('.claude-plugin/marketplace.json fora de sincronia; rode: python3 scripts/bundles.py --write-marketplace')
        for e in errs: print('ERRO', e)
        if errs: sys.exit(1)
        print(f'ok: {len(data)} pacotes, {sum(len(b["skills"]) for b in data)} skills referenciadas')
    elif args[0] == '--write-marketplace':
        MARKETPLACE.write_text(marketplace_text(), encoding='utf8')
        print('escrito', MARKETPLACE.relative_to(ROOT))
    elif args[0] == '--list':
        for b in data: print(f'{b["name"]:18} {len(b["skills"]):2} skills  {b["description"]["en"]}')
    else:
        m = [b for b in data if b['name'] == args[0]]
        if not m: sys.exit(f'pacote desconhecido: {args[0]}')
        print(command(m[0]))
