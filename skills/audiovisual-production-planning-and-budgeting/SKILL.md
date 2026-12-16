---
name: audiovisual-production-planning-and-budgeting
description: "Use when breaking down scripts into production budgets, shooting schedules and call sheets, tracking actuals or estimating AI animation and post-production costs. Use para decupar roteiros, orçar produções audiovisuais, planejar diárias, gerar ordens do dia e comparar despesas realizadas com o orçamento aprovado."
---

# Audiovisual production planning and budgeting

To log takes and check script continuity across shooting days, use [script-supervision-and-continuity](../script-supervision-and-continuity/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm script revision, deliverables, deadline, spending cap, currency, region and available resources. Identify who approves costs and changes. Record source, date and validity for each quote. Mark unknown rates pending and identify incomplete totals.
2. Break down the script into `scene ID | screen duration | estimated effort | location | cast and crew | equipment | art | post-production | dependencies`. Keep IDs stable across revisions. Distinguish screen minutes, labor hours and billable days.
3. Estimate preparation, shooting, travel, licensing, editing, sound, review and delivery costs. For AI, estimate billable units per attempt and attempts per approved shot. For rendering and storage, estimate GPU hours and GB-months. Deduct included allowances only once.
4. Compare economical, intermediate and professional scenarios against the same reference deliverables. Explain changes in scope, quality, timing and risk. Separate taxes, exchange rates and contingency with their calculation bases.
5. Group scenes by location and availability. Account for daylight, setup, transport, breaks, teardown and applicable working hours. Record risks, owners, alternatives and buffers for weather, unavailability and rerenders.

In **read-only mode**, preserve workbooks and calendars and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Generate an XLSX workbook with assumptions, scenes, costs, schedule, expenses and summary sheets. Link records by ID. Calculate each item as quantity × unit rate. Record shared costs once and verify allocations total 100%. Separate editable inputs from formulas.
2. Schedule tasks with start, end, owner and predecessors. Check crew and equipment conflicts. Generate a call sheet per shooting day with call times, scenes, location, resources, breaks, travel and contingency plan. For animation, organize shot batches and render queues.
3. Preserve the approved budget baseline. Link actuals to supporting records and reduce outstanding commitments as expenses are recognized. Forecast final cost as actuals plus open commitments plus remaining uncommitted work. Variance = forecast − approved budget. Flag overruns and explain their causes.
4. Compare added, changed and removed scenes at each revision. Recalculate days, costs and dependent tasks while retaining actuals and cancellation fees. Quantify potential savings from grouping locations or reusing resources. Present the impact before changing the approved baseline.
5. Recalculate and reopen the workbook. Check references, subtotals, currency, duplicates, scene coverage and agreement between call sheets and schedule. Change one quantity in a copy and verify its effect on the total. Record unavailable checks. Do not hire, book, pay or send calls without specific authorization.

## Delivery

Deliver the XLSX workbook, schedule, applicable call sheets and technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, scenarios, assumptions, evidence, severity, actions and limits. Check table readability and reconcile totals across formats. Report generation failures.

### Example

Two scenes share one studio day. When removing one scene, retain the day if the other still needs the booking. Recalculate only avoidable items and record net savings.

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [documentary-production](../documentary-production/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [audiovisual-review-and-approval](../audiovisual-review-and-approval/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
