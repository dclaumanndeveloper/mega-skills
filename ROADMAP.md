# Roadmap

Goal: the most complete and reliable collection of global skills for AI agents. / Objetivo: a coleção de skills globais mais completa e confiável para agentes de IA.

Quality and discoverability come before volume. Phases are ordered by what most increases real use.

## 1. Foundation (done in this change)

- [x] MIT license, contributing guide, issue and PR templates
- [x] Bilingual README entry point
- [ ] Repository description and topics (owner action: settings writes are blocked for the assistant)
- [ ] Make the repository public (owner action)

## 2. Proven quality

- [ ] Retrieval test: for every skill, sample realistic requests and check that its description is the best match among all skills (catches overlaps and weak triggers)
- [ ] Similarity and description checks in CI (fail on near-duplicate descriptions)
- [ ] Review of the oldest skills against the current format, with worked examples that are specific rather than generic
- [ ] Consolidate overlapping pairs found by the audit

## 3. Discovery and installation

- [ ] Showcase README: categories, search, "start here" paths by role
- [ ] Thematic bundles (security, data, delivery, content) installable on their own
- [ ] Plugin manifests for agents that support them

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
