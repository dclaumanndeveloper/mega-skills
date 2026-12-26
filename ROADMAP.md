# Roadmap

Goal: the most complete and reliable collection of global skills for AI agents. / Objetivo: a coleção de skills globais mais completa e confiável para agentes de IA.

Quality and discoverability come before volume. Phases are ordered by what most increases real use.

## 1. Foundation (done in this change)

- [x] MIT license, contributing guide, issue and PR templates
- [x] Bilingual README entry point
- [x] Repository description and topics (set; confirmed through the GitHub API)
- [x] Repository is public (confirmed: `visibility: public`, and the raw README opens without login)

## 2. Proven quality

- [x] Description similarity check in CI (`scripts/check-overlap.py`, fails at 0.70; today, across 365 skills, the closest pair is 0.50 and they are intentional siblings)
- [x] Every skill has a `### Exemplo` section, enforced in CI (44 older skills had none and now have specific examples)
- [x] Retrieval diagnostic (`scripts/retrieval-test.py`). Finding: as a lexical proxy it is weak (top-1 about 45%, top-3 about 62%) because real requests use everyday words while descriptions use technical terms. Use it to compare descriptions, not as a target.
- [x] Gold set of realistic requests (`evals/retrieval-queries.tsv`, `scripts/retrieval-eval.py`): 4 requests for each of the 36 weakest skills, 2 English and 2 Portuguese, split into `dev` (guided the edits) and `test` (kept aside). CI fails if top-3 drops below 90%.
- [x] Everyday-language trigger phrases added to those 36 descriptions. Held-out `test` split: top-3 61% to 90%, top-1 40% to 81%; Portuguese top-3 39% to about 83%. Caveats: the requests were written by the same author as the edits, so the test split is not fully independent; and the other 329 skills lost about 2 points of top-3 on the lexical example proxy, because added vocabulary shifts rankings. That cost should fade as more descriptions are enriched.
- Historical baseline (365 skills, 144 requests over 36 skills): top-1 88.2%, top-3 95.1%, MRR 0.917; English top-3 97.2%, Portuguese top-3 93.1% (`scripts/retrieval-eval.py`).
- [x] Extend the lexical evaluation corpus to every canonical skill in both languages. Snapshot 2026-12-26: 507/507 bilingual test coverage, 1,026 test queries and 1,131 total; top-3 test ranking 94.8% overall (EN 95.7%, PT 94.0%). New prompts are authored synthetic scenarios, not external user feedback. CI rejects missing bilingual test coverage separately from its ranking threshold.
- [ ] Improve the remaining ranking misses with development queries and new independently worded test cases; collect human-authored prompts without replacing the existing difficult cases.
- [ ] Have requests written by people other than the author of the descriptions
- [ ] Consolidate overlapping pairs found by the audit

## 3. Discovery and installation

- [x] "Start here" bundles by role in the README
- [ ] Showcase README: search and per-category landing pages
- [x] Thematic bundles installable on their own: 8 bundles in `bundles/bundles.json`, validated in CI by `scripts/bundles.py`
- [x] Claude Code plugin manifest and marketplace (`.claude-plugin/`). Passes `claude plugin validate`. One plugin per bundle plus the full plugin, generated from `bundles/bundles.json` and checked for drift in CI. Installing a bundle plugin was run locally, but the exact set of skills it loads was not inspected.

## 4. Bilingual content

Decision: English becomes the canonical `SKILL.md` that installers read, and the Portuguese version stays next to it as `SKILL.pt-BR.md`. The convention check will require both. Translation is done in batches, most-used skills first.

- [x] Update `scripts/check-conventions.py` for the paired layout
- [x] Translate every skill: all 365 skills have an English `SKILL.md` and a `SKILL.pt-BR.md` (checked by `scripts/check-conventions.py`). The batches ran by area: the eight bundles first, then video and media, API and integration, infrastructure security, and the remaining skills.
- [ ] English README catalog

## 5. Coverage

- [ ] Fill thin areas (Product, Delivery and CI/CD, Education) based on real requests
- [ ] Each new skill follows the compare-before-create rule in `AGENTS.md`

## 6. Community

- [ ] Triage labels and a review rhythm for proposals
- [ ] Real-world examples per skill, contributed from usage
