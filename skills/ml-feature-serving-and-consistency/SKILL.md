---
name: ml-feature-serving-and-consistency
description: "Use when serving machine-learning features in batch or online with freshness, fallback, and training-serving consistency checks. Use para servir atributos de ML em lote ou tempo real e validar atualização, fallback e consistência entre treino e inferência."
---

# ML feature serving and consistency

## Part 1 — Review and planning

1. Inventory feature consumers, entity keys, transformation versions, sources, data types, event times, materialization times, and availability. Agree on freshness and latency targets per feature group and distinguish missing, stale, and explicit default values.
2. Map the online, batch, and training paths, and document differences in transformations and input availability. Define authorized access, fallbacks validated with the consuming model, and what to do when a feature is unusable. In read-only mode, deliver the feature contract and parity checks.

## Part 2 — Implementation and validation

1. Reuse versioned feature definitions or shared transformations where applicable. Materialize batch and online features with stable keys, version and time metadata, and idempotent updates. Prevent late records from overwriting newer feature values under the chosen ordering rules.
2. Resolve features for the model version and verify freshness at read time. Distinguish absent and stale data in telemetry. Use a model-compatible fallback or decline inference as agreed when critical features are missing.
3. Use [point-in-time-training-data](../point-in-time-training-data/SKILL.md) for temporal reconstruction. Compare served values against training transformations on matched keys, versions, and availability cutoffs. Record mismatches and tolerances, including sampling and missing observations.
4. Test late and duplicate updates, stale and absent values, online store outages, version coexistence, promotion, and rollback. Measure tail latency and freshness. Deliver the feature contracts, serving configuration, parity results, and operational limits.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Serve a recommendation model's seven-day activity count online and in batch. Compare values for the same user and cutoff, and confirm the online model uses its validated fallback when data exceeds its freshness limit.

In a partial installation, use equivalent temporal reconstruction checks and record pending items.
