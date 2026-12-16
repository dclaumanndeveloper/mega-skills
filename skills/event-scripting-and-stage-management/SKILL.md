---
name: event-scripting-and-stage-management
description: "Use when writing master of ceremonies or emcee scripts, preparing a minute-by-minute run of show and coordinating stage cues for live or hybrid events. Use para criar roteiros de mestre de cerimônias, planejar cerimonial, cronogramas minuto a minuto e coordenar entradas de palco, luz, áudio e vídeo."
---

# Event scripting and stage management

To direct concert cameras using musical and choreographic cues, use [multicamera-concert-and-show-production](../multicamera-concert-and-show-production/SKILL.md).

## Part 1 — Analysis and planning

1. Gather the agenda, purpose, audience, format, venue, time zone, hard stop, stage layout and accessibility needs.
2. Confirm participants, pronunciations, titles, approved bios and substitutes. Verify precedence against local protocol with the ceremony lead. Flag unknowns instead of inferring order from titles.
3. Build a versioned minute-by-minute run of show with stable IDs, planned and actual starts, durations, dependencies, owners and buffers. Include stage moves, breaks and remote latency. Distinguish parallel work from resource conflicts.
4. Mark mandatory blocks and approved cuts. For absences, delays and technical failures, define triggers, alternatives, decision owners and reentry points.

In **read-only mode**, preserve originals and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Write the opening, housekeeping, guest introductions, transitions, acknowledgments and closing. Tie each passage to its schedule ID and time it aloud.
2. Generate short teleprompter lines with pauses and pronunciations. Keep internal commands and contact details out of spoken copy.
3. In the technical sheet tie each cue to a word or gesture, operator, stage action, microphone, lighting, video and remote return feed. The caller issues standby, waits for acknowledgment and calls go. Without acknowledgment, hold or use the approved fallback.
4. Rehearse entrances, exits, captions, interpretation, return feeds and connection loss. Log actual times, recalculate downstream blocks and flag overruns without cutting mandatory items.
5. Regenerate all views at the same revision. Verify IDs, order, end time and ownership of every cue. Do not trigger equipment or distribute files without authorization.

## Delivery

Export the schedule as XLSX, editable script as DOCX, teleprompter as Markdown and stage sheets as PDF. Reopen files and check timing, page breaks and legibility. Report unresolved items and unavailable formats.
For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations.

### Example

If the remote guest runs two minutes late, move the approved Q&A forward, wait for return feed confirmation and update the next cue on both sheets.

## Related skills

- [speechwriting-and-public-speaking](../speechwriting-and-public-speaking/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [workshop-and-live-training-facilitation](../workshop-and-live-training-facilitation/SKILL.md)
- [presentation-and-slide-deck-design](../presentation-and-slide-deck-design/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
