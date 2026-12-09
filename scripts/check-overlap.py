#!/usr/bin/env python3
"""Fails when two skill descriptions are nearly identical (stdlib only).

Descriptions are what an agent reads to choose a skill. Two skills whose
descriptions are almost the same text cannot be told apart, which usually means
the scope should be merged or the descriptions sharpened. Sibling skills that
legitimately share vocabulary (validation and remediation, web and mobile) stay
well below the threshold.

Usage:
  python3 scripts/check-overlap.py             # fail at 0.70
  python3 scripts/check-overlap.py --top 10    # also list the closest pairs
  python3 scripts/check-overlap.py --threshold 0.65
"""
import itertools, math, re, sys, unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
THRESHOLD = 0.70
STOP = set("""a o as os um uma de do da dos das em no na nos nas por para com sem e ou que se ao aos
 the of to and or in on for with an is are be by as at from this that it its use when using
 uso usar quando também tambem como seu sua seus suas entre sobre pelo pela mais menos""".split())


def tokens(text):
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return [w for w in re.findall(r"[a-z0-9]+", text) if len(w) > 2 and w not in STOP]


def main():
    threshold = THRESHOLD
    top = 0
    if "--threshold" in sys.argv:
        threshold = float(sys.argv[sys.argv.index("--threshold") + 1])
    if "--top" in sys.argv:
        top = int(sys.argv[sys.argv.index("--top") + 1])
    docs = {}
    for d in sorted(ROOT.iterdir()):
        f = d / "SKILL.md"
        if not f.is_file():
            continue
        m = re.search(r'^description:\s*"?(.*?)"?\s*$', f.read_text(encoding="utf8"), re.M)
        if m:
            docs[d.name] = Counter(tokens(m.group(1)))
    n = len(docs)
    df = Counter(t for c in docs.values() for t in c)
    vec = {}
    for k, c in docs.items():
        v = {t: (1 + math.log(f)) * math.log(n / df[t]) for t, f in c.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        vec[k] = {t: x / norm for t, x in v.items()}
    pairs = sorted(
        ((sum(vec[a][t] * vec[b].get(t, 0.0) for t in vec[a]), a, b) for a, b in itertools.combinations(vec, 2)),
        reverse=True,
    )
    for s, a, b in pairs[:top]:
        print(f"{s:.2f} {a} x {b}")
    bad = [p for p in pairs if p[0] >= threshold]
    for s, a, b in bad:
        print(f"descrições quase idênticas ({s:.2f}): {a} x {b}")
    if bad:
        sys.exit(1)
    print(f"ok: {n} descrições, maior semelhança {pairs[0][0]:.2f} (limite {threshold:.2f})")


if __name__ == "__main__":
    main()
