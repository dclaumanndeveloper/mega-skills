---
name: date-time-and-timezone-handling
description: "Use when code stores, converts, displays or schedules dates and times: time zones, daylight saving transitions, recurring events, calendar arithmetic, durations and date-only values (e.g. wrong time for users abroad, off by one hour after DST, recurring meeting drifts, midnight cutoff). Use para código que armazena, converte, exibe ou agenda datas e horários: fusos, horário de verão, eventos recorrentes, aritmética de calendário, durações e datas sem hora (p. ex.: horário errado para usuários no exterior, diferença de uma hora após mudança de horário, reunião recorrente que desliza, corte à meia-noite)."
---

# Dates, times, and time zones

## Part 1 — Reading and assessment

1. Review where APIs, databases, jobs, reports, emails, frontends, and integrations accept, store, calculate, or display dates and times. Classify each value as an exact instant, local wall-clock time (such as a 9 a.m. meeting in São Paulo), a date without a time (such as a birthday or due date), or a duration.
2. Identify the time zone at each source and destination, including the server, database, browser, user, and organization. Look for implicit conversions, reliance on the server's local clock, timestamps stored as text without time zones, and comparisons between different types.
3. Map edge cases such as nonexistent and repeated times during daylight saving transitions, month and year boundaries, leap years, fractional UTC offsets, changes to national time zone rules, and recurring events that cross those transitions.
4. Deliver the value classifications, conversion points, defects reproduced with a specific date and zone, and acceptance criteria. For audits, stop after the report.

## Part 2 — Implementation and testing

1. Store instants in UTC using a time-zone-aware timestamp type. For future wall-clock events such as recurring meetings, store the local time and an IANA time zone identifier such as `America/Sao_Paulo`. For date-only values, use a date type without time zone conversion.
2. Convert at system boundaries. Accept and return standardized formats such as ISO 8601 with an offset, convert for display in the user's or organization's time zone, and specify which time zone governs each business rule, including daily cutoffs and monthly billing.
3. Use the stack's date library for calendar arithmetic. Define how to handle nonexistent and repeated times and how recurring events behave across transitions. Define durations and interval boundaries unambiguously, such as an inclusive start and exclusive end.
4. Keep the time zone database current and inject a clock in tests. Cover different zones, both daylight saving transitions, month and year boundaries, leap years, fractional offsets, and legacy data stored without a time zone.
5. Deliver the changes, edge-case tests, rules for each value type, and a plan to correct existing records.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a weekly 9 a.m. meeting in São Paulo viewed by someone in Lisbon, store 09:00 with `America/Sao_Paulo`. Generate each occurrence in the source time zone and convert to Lisbon time for display. Test that the display follows the applicable daylight saving rules in both locations.

## Related skills

- [temporal-data-modeling](../temporal-data-modeling/SKILL.md) for validity periods and bitemporal history.
- [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md) for scheduling jobs.
- [data-quality-validation](../data-quality-validation/SKILL.md) for validating dates during data loads.
- [internationalization-and-localization](../internationalization-and-localization/SKILL.md) for locale-specific date and time formats.

In a partial installation, apply the equivalent minimum checks and record any pending work.

See [appointment-booking-and-availability](../appointment-booking-and-availability/SKILL.md).
