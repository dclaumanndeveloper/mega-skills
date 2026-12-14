---
name: differential-testing-and-migration-validation
description: "Use when comparing implementations during refactoring, library replacement, or service and stack migrations (e.g. behavior parity after a rewrite or library swap, old versus new output comparison, validate a migration). Use ao implementar testes diferenciais e validar migrações por comparação de comportamento (p. ex.: equivalência após reescrita ou troca de biblioteca, comparação entre saída antiga e nova, validar migração)."
---

# Differential testing and migration validation

## Part 1 — Review and planning

1. Review the contracts, tests, and entry points of both implementations. Identify the baseline, candidate, and intended differences. Use the project specification to decide which behavior should prevail when results disagree.
2. Select representative inputs, boundary cases, errors, and sequences of operations where relevant. Define equivalent initial states and the outputs, state changes, and observable effects to compare.
3. Document justified normalization for variable values such as generated identifiers and timestamps. Define tolerances for expected precision, formatting, and ordering differences. Preserve differences that affect meaning or contracts.
4. Plan isolated execution and acceptance criteria. For service migrations, include initial states, external dependencies, and conditions for proceeding or rolling back. For diagnostic requests, deliver the plan and available evidence.

## Part 2 — Implementation and testing

1. For refactoring and library replacements, run both versions with the same inputs through their normal interfaces. Use narrow adapters if call formats differ and retain original results for diagnosis.
2. For service or stack migrations, initialize equivalent datasets in separate environments. Use synthetic data or authorized, sanitized samples. Capture writes and events in isolated destinations to avoid duplicate effects in shared systems.
3. Compare outputs, errors, state, and side effects using the agreed rules. Control clocks and randomness where necessary. Record discrepancies with inputs, versions, raw and normalized results, and a reproduction command.
4. Classify each discrepancy as an intended change, baseline defect, candidate regression, or inconclusive. Turn relevant cases into regression tests and rerun comparisons after corrections.
5. Deliver the report with sample, coverage, discrepancies, and limitations. For migrations, state whether acceptance criteria were met and what evidence is still needed before promotion.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When replacing a date library, run both implementations on the same inputs, compare results, and investigate every discrepancy before removing the old library.

## Related skills

- [property-based-testing](../property-based-testing/SKILL.md) for generating inputs and operation sequences.
- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) for checking contract compatibility.

In a partial installation, apply equivalent minimum checks and record open items.
