---
name: data-visualization-and-dashboards
description: "Use when designing, reviewing, or building charts and dashboards: choosing chart types, encoding data honestly, layout, filters, performance, accessibility, and data correctness. Use para projetar, revisar ou construir gráficos e dashboards: escolha do tipo de gráfico, codificação honesta dos dados, layout, filtros, desempenho, acessibilidade e correção dos dados."
---

# Data visualization and dashboards

This skill covers **how data is presented and read**. Metric definition is in `../analytics-semantic-layer/SKILL.md`, product events and funnels in `../product-analytics-instrumentation/SKILL.md`, data access in `../analytics-data-access-governance/SKILL.md`, quality in `../data-quality-validation/SKILL.md`, general interface in `../frontend-design/SKILL.md` and web accessibility in `../accessibility-audit-and-remediation/SKILL.md`.

To represent values and time series through sound, use [data-sonification-and-auditory-graphs](../data-sonification-and-auditory-graphs/SKILL.md).

To simulate color vision deficiencies and repair color-dependent cues, use [color-vision-accessibility-remediation](../color-vision-accessibility-remediation/SKILL.md).

## Part 1 — Reading and diagnosis

1. Define the audience and the decisions the dashboard should support: the questions it must answer, who uses it, how often and on what device. A dashboard with no associated decision becomes noise.
2. Confirm the origin and meaning of each metric (definition, filter, period, timezone, refresh lag) with the semantic layer, instead of recomputing rules in each chart, and record divergences between dashboards.
3. Review the choice of charts by the question: comparison (bars), trend (lines), composition (stacked bars, with care), distribution (histogram) and relationship (scatter). Avoid pie charts with many slices, truncated axes that exaggerate differences, dual scales, 3D and colors with no meaning.
4. Review readability: a title that says what the chart shows, units, period and source visible, comparisons with a target or the previous period, emphasis on what matters and few elements per screen.
5. Review accessibility and performance: contrast and color-blind-safe palettes, information not conveyed by color alone, text or table alternatives, keyboard navigation, load time and heavy queries per filter.

In **read-only mode**, deliver the findings, in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing dashboards.

## Part 2 — Implementation and validation

1. Build from a versioned query or model, with the metric coming from the semantic layer, and record the default filters, period and timezone.
2. Apply the design: a clear hierarchy (summary on top, detail below), consistent colors and scales across charts, direct labels instead of distant legends and explicit empty and error states.
3. Validate correctness: compare numbers with an independent query or with the source, test combined filters, boundary periods and missing data, and confirm what happens with late data.
4. Optimize performance with precomputed aggregations, row limits, caching and on-demand loading, and measure the time per interaction.
5. Control access by profile (row and column, when there is sensitive data) and document the purpose, owners, refresh frequency and periodic review to retire unused dashboards.

## Delivery

Deliver the dashboard or the recommendations, the metric definitions, the evidence of checking the numbers, the accessibility and performance results and what remained unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a sales dashboard with a pie chart of ten regions and a truncated axis, replace it with sorted bars with an axis starting at zero, show the target as a reference line, add an alternative table and confirm that the total matches the source query.

## Related skills

- [web-canvas-and-3d-graphics](../web-canvas-and-3d-graphics/SKILL.md) for 3D visualizations or ones with many elements in Canvas and WebGL.
- [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md) to bring charts into a presentation.
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md) for the analysis behind the charts.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
