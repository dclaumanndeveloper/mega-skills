#!/usr/bin/env python3
"""Retrieval self-test for skill descriptions (stdlib only).

For each skill, the worked example in each language’s example section is used as a
realistic request. Every skill is ranked against that request using only its
name and frontmatter description, the text an agent sees when choosing a
skill. A skill whose own example does not retrieve it in the top results has a
weak or overlapping description.

Usage:
  python3 scripts/retrieval-test.py            # summary and weakest skills
  python3 scripts/retrieval-test.py --all      # every skill
  python3 scripts/retrieval-test.py --min-top3 0.85   # exit 1 below the rate
"""
import math, re, sys, unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
STOP = set("""a o as os um uma de do da dos das em no na nos nas por para com sem e ou que se ao aos
 the of to and or in on for with a an is are be by as at from this that it its use when using
 uso usar quando ou também tambem como seu sua seus suas entre sobre pelo pela mais menos""".split())


KEEP = {"3d", "2d", "ci", "cd", "ai", "ia", "ml", "db", "ui", "ux", "qa", "sso", "api", "sql", "pdf", "dns", "tls", "ssh", "vpn", "cdn", "waf", "seo", "rag", "llm", "mcp", "iot", "ocr", "nlp", "xss", "csrf"}


def norm(text):
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return [w for w in re.findall(r"[a-z0-9]+", text) if (len(w) > 2 or w in KEEP) and w not in STOP]


def stem(w):
    for suf in ("coes", "cao", "mente", "ing", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


def tokens(text):
    return [stem(w) for w in norm(text)]


def load(filename, heading):
    skills = {}
    for d in sorted(ROOT.iterdir()):
        f = d / filename
        if not d.is_dir():
            continue
        text = f.read_text(encoding="utf8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
        if not m:
            raise SystemExit(f"Invalid frontmatter: {f}")
        desc = re.search(r'^description:\s*"?(.*?)"?\s*$', m.group(1), re.M)
        ex = re.search(rf"^### {heading}[^\n]*\n(.*?)(?=^## |\Z)", m.group(2), re.S | re.M)
        if not desc or not ex or not ex.group(1).strip():
            raise SystemExit(f"Missing description or example: {f}")
        skills[d.name] = {"doc": d.name.replace("-", " ") + " " + desc.group(1), "query": ex.group(1)}
    return skills


def evaluate(filename, heading):
    show_all = "--all" in sys.argv
    min_top3 = None
    if "--min-top3" in sys.argv:
        min_top3 = float(sys.argv[sys.argv.index("--min-top3") + 1])
    skills = load(filename, heading)
    if not skills:
        raise SystemExit("Empty catalog")
    print(filename)
    docs = {n: Counter(tokens(s["doc"])) for n, s in skills.items()}
    n_docs = len(docs)
    df = Counter(t for c in docs.values() for t in c)
    avg = sum(sum(c.values()) for c in docs.values()) / n_docs
    k1, b = 1.5, 0.75

    def score(q, d):
        dl = sum(d.values())
        s = 0.0
        for t in set(q):
            if t in d:
                idf = math.log(1 + (n_docs - df[t] + 0.5) / (df[t] + 0.5))
                f = d[t]
                s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * dl / avg))
        return s

    rows, top1, top3 = [], 0, 0
    for name, s in skills.items():
        q = tokens(s["query"])
        ranked = sorted(docs, key=lambda n: -score(q, docs[n]))
        pos = ranked.index(name) + 1
        top1 += pos == 1
        top3 += pos <= 3
        rows.append((pos, name, ranked[0]))
    n = len(rows)
    print(f"skills avaliadas: {n}")
    print(f"top-1: {top1/n:.1%}  top-3: {top3/n:.1%}")
    weak = sorted((r for r in rows if r[0] > 3), reverse=True)
    print(f"fora do top-3: {len(weak)}")
    for pos, name, best in (sorted(rows, reverse=True) if show_all else weak):
        print(f"  #{pos:<3} {name}  <- melhor: {best}")
    if min_top3 is not None and top3 / n < min_top3:
        print(f"FALHA: top-3 {top3/n:.1%} abaixo de {min_top3:.0%}")
        sys.exit(1)


if __name__ == "__main__":
    evaluate("SKILL.md", "Example")
    evaluate("SKILL.pt-BR.md", "Exemplo")
