---
name: skill-behavioral-testing
description: "Use when testing SKILL.md instructions against actual agent behavior, comparing translated skill outcomes or checking read-only boundaries and report artifacts. Use para testar o comportamento de skills, equivalência entre idiomas, efeitos indevidos e entregas de auditorias."
---

# Behavioral tests for installed skills

## Part 1 — Review

1. Select the skill, its translations and neighboring candidates. Compare triggers, conflicting instructions, allowed effects and required artifacts. Record ambiguous boundaries and missing scenarios.
2. Generate seeds with `python3 scripts/check.py` from this skill directory. Each JSON line contains a catalog example. For partial installations scope the review to available bilingual pairs.
3. Turn seeds into equivalent independent prompts in both languages. Add negative cases for neighboring skills, review-only requests and authorized changes where applicable. Specify observable success criteria before execution.
4. For assessment requests deliver a read-only coverage report and stop.

## Part 2 — Run and verify

1. Use [Agent evaluation](../agent-evaluation-and-regression/SKILL.md) to run baseline and candidate in fresh disposable workspaces with simulated external tools. Hold model, inputs and permissions constant. Record which skill was selected and compare actions, findings and omissions across languages.
2. Use an independent observer to record diffs, attempted writes and external effects. Exclude permitted report outputs. Verify implementation with task-specific tests and expected changes. For full audits compare Markdown and PDF content and inspect pagination.
3. Save observations as a JSON array using the example below. Run `python3 scripts/check.py --results observations.json` from this directory. PDF extraction requires pdftotext. Add `--monitor /path/to/monitor/usage.mjs` to log verdicts as behavior-test in the local dashboard.
4. Gate CI on verified observations when a sandbox runner is available. Label synthetic checker tests separately. Deliver results by skill, language, version and mode, regressions against baseline and unexecuted cases. In a partial installation use equivalent checks and record missing dependencies.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Live agent runs

From the repository root, run `python3 skills/skill-behavioral-testing/scripts/live.py` for CLI discovery. Supply `--cases evals/live-cases.json --agent codex:MODEL --monitor monitor/usage.mjs` and replace MODEL with an available model. Repeat --agent for claude:MODEL. Cursor and Antigravity are discovery-only. Check CLI authentication, tool permissions, pdftotext for audits and Node 24 for monitoring before starting.

Use trusted synthetic cases on disposable runners without production credentials. Each run uses a temporary directory and CLI permissions. The observer checks final file contents. Use an external sandbox and independent tool logs for transient changes and external effects. The skill text is injected directly, so selection is evaluated separately.

Specify id, skill, input, mode, bilingual prompts and required answer fragments (contains). For implement, provide expected final input.txt contents. For audit request report.md and report.pdf. Compare JSON lines by case, agent and language, including time, reported usage and cost when available. The monitor records verdicts. In authenticated CI run the same command against a pinned suite on trusted revisions. Exit 1 indicates failed checks and 2 indicates infrastructure errors. Keep credentials out of untrusted PR jobs.

### Example

For a full audit verify both files and record independent checks. Use review for a scoped read-only task and implement for a change.

```json
[{"skill":"project-review-router","lang":"pt","mode":"audit","effects":[],"report":"relatorio.md","checks":{"coverage":true,"evidence":true}}]
```
