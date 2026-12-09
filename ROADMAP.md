# Roadmap

Goal: the most complete and reliable collection of global skills for AI agents. / Objetivo: a coleção de skills globais mais completa e confiável para agentes de IA.

Quality and discoverability come before volume. Phases are ordered by what most increases real use.

## 1. Foundation (done in this change)

- [x] MIT license, contributing guide, issue and PR templates
- [x] Bilingual README entry point
- [ ] Repository description and topics (owner action: settings writes are blocked for the assistant)
- [ ] Make the repository public (owner action)

## 2. Proven quality

- [x] Description similarity check in CI (`scripts/check-overlap.py`, fails at 0.70; today the closest pair is 0.51 and they are intentional siblings)
- [x] Every skill has a `### Exemplo` section, enforced in CI (44 older skills had none and now have specific examples)
- [x] Retrieval diagnostic (`scripts/retrieval-test.py`). Finding: as a lexical proxy it is weak (top-1 about 45%, top-3 about 62%) because real requests use everyday words while descriptions use technical terms. Use it to compare descriptions, not as a target.
- [ ] A hand-written gold set of realistic requests per skill (in English and Portuguese), so retrieval can be measured against what people actually ask
- [ ] Add everyday-language trigger phrases to the weakest descriptions, guided by that gold set
- [ ] Consolidate overlapping pairs found by the audit

## 3. Discovery and installation

- [x] "Start here" bundles by role in the README
- [ ] Showcase README: search and per-category landing pages
- [x] Thematic bundles installable on their own: 8 bundles in `bundles/bundles.json`, validated in CI by `scripts/bundles.py`
- [x] Claude Code plugin manifest and marketplace (`.claude-plugin/`). Passes `claude plugin validate`; per-bundle plugins are still open.

## 4. Bilingual content

Decision: English becomes the canonical `SKILL.md` that installers read, and the Portuguese version stays next to it as `SKILL.pt-BR.md`. The convention check will require both. Translation is done in batches, most-used skills first.

- [ ] Update `scripts/check-conventions.py` for the paired layout
- [ ] Translate in batches by area
- [ ] English README catalog

## 5. Coverage

- [ ] Fill thin areas (Product, Delivery and CI/CD, Education) based on real requests
- [ ] Each new skill follows the compare-before-create rule in `AGENTS.md`

## 6. Community

- [ ] Triage labels and a review rhythm for proposals
- [ ] Real-world examples per skill, contributed from usage
