#!/usr/bin/env python3
"""Measures how well skill descriptions retrieve the right skill for realistic
requests (stdlib only).

The requests live in evals/retrieval-queries.tsv (skill, language, split,
query). They are written the way people ask, in English and Portuguese, not
copied from the skill text. Each request is ranked against every skill using
only its name and description, which is what an agent sees when it chooses.

Splits: "dev" requests guide edits to descriptions; "test" requests are kept
aside so improvements can be checked on wording the edits never saw.

Usage:
  python3 scripts/retrieval-eval.py              # all splits
  python3 scripts/retrieval-eval.py --split test # held-out requests only
  python3 scripts/retrieval-eval.py --misses     # list requests ranked below 3
  python3 scripts/retrieval-eval.py --min-top3 0.90 --split test --per-language --require-coverage
"""
import csv, math, re, sys, unicodedata
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
STOP = set("""a o as os um uma de do da dos das em no na nos nas por para com sem e ou que se ao aos
 the of to and or in on for with an is are be by as at from this that it its use when using we our my
 uso usar quando também tambem como seu sua seus suas entre sobre pelo pela mais menos how do i""".split())
KEEP = {"3d", "2d", "ci", "cd", "ai", "ia", "ml", "db", "ui", "ux", "qa", "sso", "api", "sql", "pdf", "dns",
        "tls", "ssh", "vpn", "cdn", "waf", "seo", "rag", "llm", "mcp", "iot", "ocr", "nlp", "ram", "ssd", "cpu", "etl", "dag"}


def tokens(text):
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    out = []
    for w in re.findall(r"[a-z0-9]+", text):
        if (len(w) > 2 or w in KEEP) and w not in STOP:
            for suf in ("coes", "cao", "mente", "ing", "ed", "es", "s"):
                if w.endswith(suf) and len(w) - len(suf) >= 4:
                    w = w[: -len(suf)]
                    break
            out.append(w)
    return out


def load_docs():
    docs = {}
    for d in sorted((REPO / "skills").iterdir()):
        f = d / "SKILL.md"
        if f.is_file():
            m = re.search(r'^description:\s*"?(.*?)"?\s*$', f.read_text(encoding="utf8"), re.M)
            if m:
                docs[d.name] = Counter(tokens(d.name.replace("-", " ") + " " + m.group(1)))
    return docs



def validate_coverage(docs, rows):
    """Require one nonempty test row per canonical skill and supported language.

    Coverage is presence, not a rank/accuracy metric. Validate the entire
    corpus before filtering by split. A dev-only or blank test cannot count.
    """
    expected = {(name, lang) for name in docs for lang in ("en", "pt")}
    covered = set()
    seen = set()
    errors = []
    if not docs:
        errors.append("nenhuma skill canônica encontrada")
    for line, row in enumerate(rows, start=2):
        skill, lang, split, query = (row.get(k) for k in ("skill", "lang", "split", "query"))
        if None in row or None in (skill, lang, split, query):
            errors.append(f"linha {line}: campos TSV inválidos")
            continue
        if skill not in docs or lang not in ("en", "pt") or split not in ("dev", "test") or not tokens(query):
            errors.append(f"linha {line}: skill, idioma, divisão ou pedido inválido")
            continue
        key = (skill, lang, " ".join(query.casefold().split()))
        if key in seen:
            errors.append(f"linha {line}: pedido repetido para {skill}/{lang}")
            continue
        seen.add(key)
        if split == "test":
            covered.add((skill, lang))
    missing = expected - covered
    if missing:
        errors.extend(f"sem caso test: {skill}/{lang}" for skill, lang in sorted(missing))
    bilingual = sum((name, "en") in covered and (name, "pt") in covered for name in docs)
    return bilingual, errors


def main():
    split = sys.argv[sys.argv.index("--split") + 1] if "--split" in sys.argv else None
    min_top3 = float(sys.argv[sys.argv.index("--min-top3") + 1]) if "--min-top3" in sys.argv else None
    docs = load_docs()
    n = len(docs)
    if not n:
        raise SystemExit("FALHA: nenhuma descrição de skill encontrada")
    df = Counter(t for c in docs.values() for t in c)
    avg = sum(sum(c.values()) for c in docs.values()) / n
    k1, b = 1.5, 0.75

    def score(q, d):
        dl, s = sum(d.values()), 0.0
        for t in set(q):
            if t in d:
                idf = math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
                s += idf * d[t] * (k1 + 1) / (d[t] + k1 * (1 - b + b * dl / avg))
        return s

    with open(REPO / "evals" / "retrieval-queries.tsv", encoding="utf8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        if reader.fieldnames != ["skill", "lang", "split", "query"]:
            raise SystemExit("FALHA: cabeçalho TSV deve ser skill, lang, split, query")
        all_rows = list(reader)
    if "--require-coverage" in sys.argv:
        canonical = {p.parent.name for p in (REPO / "skills").glob("*/SKILL.md")}
        if canonical != set(docs):
            raise SystemExit("FALHA: descrições ausentes em skills canônicas")
        covered, errors = validate_coverage(docs, all_rows)
        nskills = len(docs)
        print(f"cobertura bilíngue (test): {covered}/{nskills} skills ({covered/nskills:.1%})" if nskills else "cobertura bilíngue: 0 skills")
        if errors:
            print("\n".join("FALHA: " + e for e in errors))
            raise SystemExit(1)
    rows = [r for r in all_rows if split in (None, r["split"])]
    if not rows:
        raise SystemExit("FALHA: nenhum pedido selecionado")
    stats = {}
    misses = []
    for r in rows:
        if r["skill"] not in docs:
            print("skill inexistente:", r["skill"]); sys.exit(1)
        q = tokens(r["query"])
        ranked = sorted(docs, key=lambda k: -score(q, docs[k]))
        pos = ranked.index(r["skill"]) + 1
        for key in ("all", r["lang"]):
            s = stats.setdefault(key, [0, 0, 0, 0.0])
            s[0] += 1; s[1] += pos == 1; s[2] += pos <= 3; s[3] += 1 / pos
        if pos > 3:
            misses.append((pos, r["skill"], r["lang"], r["query"], ranked[0]))
    label = split or "todas as divisões"
    print(f"pedidos ({label}): {stats['all'][0]}")
    for key in ("all", "en", "pt"):
        if key in stats:
            c, t1, t3, mrr = stats[key]
            print(f"  {key:<3} top-1 {t1/c:6.1%}  top-3 {t3/c:6.1%}  MRR {mrr/c:.3f}  (n={c})")
    if "--misses" in sys.argv:
        for pos, sk, lang, q, best in sorted(misses, reverse=True):
            print(f"  #{pos:<3} [{lang}] {sk}  <- {best}\n        {q}")
    if min_top3 is not None and "--per-language" in sys.argv:
        for language in ("pt", "en"):
            if language not in stats or stats[language][2] / stats[language][0] < min_top3:
                raise SystemExit(f"FALHA: top-3 em {language} abaixo de {min_top3:.0%}")
    if min_top3 is not None and stats["all"][2] / stats["all"][0] < min_top3:
        print(f"FALHA: top-3 abaixo de {min_top3:.0%}"); sys.exit(1)


if __name__ == "__main__":
    main()
