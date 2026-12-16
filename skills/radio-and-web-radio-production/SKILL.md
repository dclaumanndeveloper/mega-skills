---
name: radio-and-web-radio-production
description: "Use when programming a radio station or automating 24/7 web radio with music rotation, live handoffs and silence detection using AzuraCast, Liquidsoap or Icecast. Use para produzir programas de rádio, montar grade de web rádio 24 horas, automatizar playlists, locução, entradas ao vivo e contingência contra silêncio."
---

# Radio and web radio production

To synchronize sports commentary, scoreboards and replays, use [sports-broadcast-and-commentary-production](../sports-broadcast-and-commentary-production/SKILL.md).

## Part 1 — Analysis and planning

1. Define station sound, audience, languages, territory, time zone and distribution channels. Inventory the library, studio, automation, server, versions and listening endpoints.
2. Verify performance and broadcast rights for music, recordings, ads and voices by channel, territory and validity period. Block unverified items even in backup rotations. Assign unresolved issues to an owner.
3. Build the weekly schedule and break each hour down by start, duration, category, source, priority and flexibility. Allocate music, news, station IDs, live shows and ad breaks. Subtract overlaps and allow for fillers before fixed starts.
4. Define artist and track separation, news expiry, ad frequency, silence thresholds and recovery targets. Identify the operator responsible for incidents.

In **read-only mode**, preserve schedules, services and files. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Produce scripts, promos, jingles and news bulletins with sources and expiry times. Schedule recorded or synthesized announcements. Before voice cloning, verify permission for the station, purpose and period. Review pronunciation, timing and context before release.
2. Measure integrated loudness and true peak. Match gains to station targets, mark cue points and automate transitions without clipping speech. Check encoded playback.
3. In staging, configure playlists and schedules in AzuraCast or implement selection in Liquidsoap. Use one scheduler. Configure output to an Icecast mount with compatible format, bitrate and metadata. Keep credentials out of deliverables.
4. Prioritize the authorized live studio, then scheduled automation, then a licensed local emergency loop. Alert and switch sources on sustained silence. Require stable input before returning to the current schedule without replaying expired ads.
5. Simulate 24 hours, midnight rollover and relevant time changes. Compare planned and as-run logs by ID and time. Test an empty queue, bad file, silence, studio disconnect and recovery. Separately verify alternate distribution for server outages.
6. Probe connectivity, decoded audio, silence and recovery time from outside the station. Track availability, concurrent listeners and aggregate listening hours. Distinguish reconnects from unique listeners. Test alerts and configuration rollback.

## Delivery

Deliver schedules, scripts, playlists, rights register, sanitized configuration, as-run log, metrics and recovery instructions. Separate simulations, measurements and pending tests. Do not go on air without authorization.
For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

If the host disconnects before the news, play a flexible filler and start the bulletin on time. Verify the transition at the listener endpoint.

## Related skills

- [podcast-production-and-distribution](../podcast-production-and-distribution/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
