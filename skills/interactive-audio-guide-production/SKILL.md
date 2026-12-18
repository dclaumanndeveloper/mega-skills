---
name: interactive-audio-guide-production
description: "Use when producing interactive audio guides for museums, exhibitions or walking tours with location-based narration, QR codes and offline playback. Use para criar audioguias de museus, exposições e visitas guiadas com narração por parada, QR Code, geolocalização e reprodução offline."
---

# Interactive audio guide production

To plan accessible signage for a physical space and check route continuity, use [accessible-wayfinding-and-signage](../accessible-wayfinding-and-signage/SKILL.md).

To digitize and catalog cultural collections with IIIF viewing, use [digital-collections-and-iiif-publishing](../digital-collections-and-iiif-publishing/SKILL.md).

## Part 1 — Analysis and planning

1. Gather the current map, collection inventory, historical sources, audience, languages, devices, connectivity and accessibility requirements. Confirm recording and distribution rights.
2. Assign stable stop IDs. Record floor, visible or tactile landmark, printed code, coordinates where useful, next stops and accessible detours. Confirm barriers and restricted areas with venue staff.
3. Plan short and full routes. Budget listening, observation, breaks and walking without double-counting concurrent activities. Identify safe places to stop and listen.
4. Link historical claims to sources per stop. Distinguish facts, interpretations and oral traditions. Refer uncertainties to curators and verify names, pronunciations and translations.

In **read-only mode**, preserve originals and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Write an orientation cue, description, narrative and directions to the next stop. Include transcripts per language and alternatives to visual-only directions. Time each version.
2. Record narration or use licensed synthesis. Before processing voice samples for cloning, confirm authorization covering the work, languages and distribution. Mix music and spatial ambience under speech. Check headphones and mono playback.
3. Generate a versioned JSON manifest with route starts and stops containing IDs, destinations, codes, optional locations and audio and text files per language. Reject duplicate IDs, invalid destinations, unreachable stops and missing files.
4. Generate QR codes with stable links and human-readable codes. Resolve IDs inside the local player offline. Offer a list and manual entry without camera or GPS. Support pause, replay, speed control and screen reader navigation.
5. Request location permission, process on device and discard coordinates after use. Suggest stops after stable readings within a calibrated radius. Ask visitors to choose when ambiguous. Suppress repeated triggers and preserve ongoing playback.
6. Prefetch the player, manifest and selected language assets. Verify integrity before switching active versions. Save route, stop, language and playback position locally for resume. Allow progress deletion.
7. Reopen in airplane mode and test denied permissions, interrupted downloads, language changes and detours. Walk the route to check signage, QR codes, timing and accessibility. Distinguish simulations from pending on-site checks.

## Delivery

Deliver sourced scripts, audio, transcripts, map, QR signage, manifest, offline player and a test matrix by route, device and language. List missing files and limitations. Do not publish without authorization.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

For vertically stacked rooms with unreliable GPS, let visitors type the sign code and hear the correct floor's track offline.

## Related skills

- [audiobook-production-and-mastering](../audiobook-production-and-mastering/SKILL.md)
- [accessible-media-production](../accessible-media-production/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
