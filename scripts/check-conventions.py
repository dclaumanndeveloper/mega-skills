#!/usr/bin/env python3
"""Verifica as convenções do catálogo de skills (somente biblioteca padrão).

Uso: python3 scripts/check-conventions.py
Sai com código 1 se houver qualquer violação.
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

readme = open('README.md', encoding='utf8').read()
dirs = sorted(d for d in os.listdir('skills') if os.path.isdir(f'skills/{d}'))
errors = []


def err(skill, msg):
    errors.append(f'{skill}: {msg}')


incoming = collections.Counter()
docs = {}
PT = {
    'example': r'^### Exemplo',
    'example_msg': 'sem seção "### Exemplo"',
    'deliver': r'[Ee]ntreg',
    'deliver_msg': 'sem orientação de entrega',
    'partial': 'instalação parcial',
}
EN = {
    'example': r'^### Example',
    'example_msg': 'sem seção "### Example" (SKILL.md em inglês)',
    'deliver': r'[Dd]eliver',
    'deliver_msg': 'sem orientação de entrega em inglês (Deliver/Delivery)',
    'partial': 'In a partial installation',
}


def check_file(name, path, lang, expected_desc=None):
    """lang: PT (corpo em português) ou EN (corpo em inglês)."""
    text = open(path, encoding='utf8').read()
    label = name if path.endswith('/SKILL.md') else f'{name} ({os.path.basename(path)})'
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        err(label, 'sem frontmatter')
        return None
    fm_text = m.group(1)
    keys = re.findall(r'^([A-Za-z_-]+):', fm_text, re.M)
    if sorted(keys) != ['description', 'name']:
        err(label, f'frontmatter deve ter só name e description (tem {keys})')
    nm = re.search(r'^name: *(.+?) *$', fm_text, re.M)
    if not nm or nm.group(1) != name:
        err(label, 'name diferente do diretório')
    desc = re.search(r'^description: *(.+)$', fm_text, re.M | re.S)
    d = desc.group(1) if desc else ''
    if expected_desc is not None and d != expected_desc:
        err(label, 'descrição diferente da de SKILL.md')
    if not re.search(r'\bUse (when|for)\b', d):
        err(label, 'descrição sem "Use when/for" em inglês')
    if not re.search(r'\bUse (para|ao|também|quando|em|na|no|a|o)\b', d):
        err(label, 'descrição sem "Use ..." em português')
    if len(d) > 1024:
        err(label, 'descrição acima de 1024 caracteres')
    body = text[m.end():]
    if '.md`' not in body or '.pdf`' not in body:
        err(label, 'falta entrega de revisão completa em Markdown e PDF')
    if not re.search(r'^# \S', body, re.M):
        err(label, 'sem título H1')
    if '\t' in text:
        err(label, 'contém tabulação')
    if re.search(r'[ ]+$', text, re.M):
        err(label, 'espaço no fim de linha')
    if not text.endswith('\n') or text.endswith('\n\n'):
        err(label, 'o arquivo deve terminar com exatamente uma quebra de linha')
    if not re.search(lang['example'], text, re.M):
        err(label, lang['example_msg'])
    if not re.search(lang['deliver'], text):
        err(label, lang['deliver_msg'])
    refs = set(re.findall(r'\]\(\.\./([^/)]+)/SKILL\.md\)', text))
    refs |= set(re.findall(r'`\.\./([^/`]+)/SKILL\.md`', text))
    for r in refs:
        if r not in dirs:
            err(label, f'link para skill inexistente: {r}')
        elif r == name:
            err(label, 'referência a si mesma')
    if refs and lang['partial'] not in text:
        err(label, 'referencia outras skills mas não tem a linha de instalação parcial')
    return text, d, refs


paired = []
for name in dirs:
    path = f'skills/{name}/SKILL.md'
    pt_path = f'skills/{name}/SKILL.pt-BR.md'
    if not os.path.isfile(path):
        err(name, 'sem SKILL.md')
        continue
    is_paired = os.path.isfile(pt_path)
    res = check_file(name, path, EN if is_paired else PT)
    if not res:
        continue
    text, desc, refs = res
    docs[name] = text
    for r in refs:
        if r in dirs and r != name:
            incoming[r] += 1
    if is_paired:
        paired.append(name)
        pt = check_file(name, pt_path, PT, expected_desc=desc)
        if pt and pt[2] != refs:
            err(name, 'SKILL.md e SKILL.pt-BR.md devem apontar para as mesmas skills relacionadas')

for name in dirs:
    if name in docs and incoming[name] == 0 and name != 'project-review-router':
        # projeto-review-router é o ponto de entrada; as demais devem ser alcançáveis
        referenced_in_router = f'../{name}/SKILL.md' in docs.get('project-review-router', '')
        if not referenced_in_router:
            err(name, 'skill órfã: nenhuma outra skill a referencia')

rows = re.findall(r'^\| \[`([^`]+)`\]\(skills/([^/]+)/SKILL\.md\) \| (.+?) \|$', readme, re.M)
names = [r[0] for r in rows]
for n, c in collections.Counter(names).items():
    if c > 1:
        err('README', f'linha duplicada: {n}')
for n, p, _ in rows:
    if n != p:
        err('README', f'nome {n} difere do caminho {p}')
if set(names) != set(dirs):
    diff = sorted(set(names) ^ set(dirs))
    err('README', f'índice diferente dos diretórios: {diff}')

counts = dict(re.findall(r'^\| ([^|]+?) \| (\d+) \|$', readme, re.M))
total = 0
for sec in re.split(r'^### ', readme, flags=re.M)[1:]:
    title = sec.split('\n', 1)[0].strip()
    if title in counts:
        n = len(re.findall(r'^\| \[`', sec, re.M))
        total += n
        if int(counts[title]) != n:
            err('README', f'contagem de "{title}": tabela diz {counts[title]}, há {n}')
m = re.search(r'Total do repositório\*\* \| \*\*(\d+)', readme)
if not m or int(m.group(1)) != len(dirs):
    err('README', f'total declarado {m.group(1) if m else "?"} difere de {len(dirs)}')
if total != len(dirs):
    err('README', f'soma das áreas ({total}) difere de {len(dirs)}')

if errors:
    print(f'{len(errors)} violação(ões):')
    for e in errors:
        print(f' - {e}')
    sys.exit(1)
print(f'ok: {len(dirs)} skills conferidas ({len(paired)} com SKILL.md em inglês e SKILL.pt-BR.md)')
