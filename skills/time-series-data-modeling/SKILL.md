---
name: time-series-data-modeling
description: "Use when storing timestamped measurements or rolling up time series across resolutions. Use ao modelar séries temporais, medições atrasadas e agregações por janela."
---

# Time-series modeling and aggregation

## Part 1 — Reading and assessment

1. Identify the series key, units, measurement frequency, and dimension cardinality. Distinguish event time from ingestion time. Define measurement identity and how to handle duplicates, corrections, missing values, and counter resets.
2. Define resolution, window alignment, and boundaries. Specify the time zone for local calendars and identify samples, counters, rates, and instantaneous levels. Document when a missing value means unknown and when zero is an observed value.
3. Define expected lateness, the correction deadline, minimum coverage, and retention by resolution. Verify that data needed to correct windows remains available through the agreed deadline. In read-only mode, deliver the model and validation plan.

## Part 2 — Implementation and validation

1. Implement a pilot series with partitioning and indexes suited to the database engine. Preserve source timestamps and validate units and keys. Manage cardinality while retaining dimensions needed for queries.
2. Define aggregates that can be combined correctly. For sample means, retain sums and counts so higher-level rollups use the correct weights. For duration-based calculations, specify time weighting and how to handle gaps. For percentiles, merge distributions or compatible summaries where available. Record coverage and resolution with each result.
3. Handle late arrivals by recomputing affected windows idempotently. If required data has expired, mark the window as non-recomputable or restore data from an authorized source. Substitute zero for missing series only under an explicit rule. Validate retention changes with `data-retention-lifecycle`.
4. Compare results with raw data over the same interval. Test uneven sample counts, interval boundaries, replay, late arrivals, gaps, observed zeros, and counter resets where applicable. Measure cost and performance by resolution and verify results after raw data expires in a test environment.

Deliver the schema, aggregation and lateness rules, retention by resolution, and evidence of accuracy and performance.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For sensor measurements, store both event and arrival timestamps, accept late data, aggregate by time window, and retain older history at a coarser resolution.

## Related skills

- [iot-and-embedded-systems](../iot-and-embedded-systems/SKILL.md) for data from sensors and IoT devices.
- [forecasting-and-anomaly-detection](../forecasting-and-anomaly-detection/SKILL.md) for forecasting and detecting anomalies in time series.

In a partial installation, apply the equivalent minimum checks and record any pending work.
