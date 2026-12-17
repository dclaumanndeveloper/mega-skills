---
name: live-translation-and-simultaneous-interpretation
description: "Use when providing live translation or simultaneous interpretation for multilingual events with selectable language channels, real-time translated captions and human interpreter handoffs. Use para tradução ao vivo e interpretação simultânea em eventos multilíngues com canais de idioma, legendas traduzidas em tempo real e revezamento de intérpretes."
---

# Live translation and simultaneous interpretation

For sign language videos and live signing windows, use [sign-language-video-production](../sign-language-video-production/SKILL.md).

## Part 1 — Analysis and planning

1. Identify languages and variants by translation direction, audience, platforms, devices, duration, concurrent channels and accessibility needs. Map audience questions and onstage language changes.
2. Prepare a glossary per language with interpreters covering names, pronunciation, acronyms, technical terms, units and approved translations. Assign owners, shifts, a coordination channel and human coverage for critical passages.
3. Verify permission separately for voice processing, external providers, synthesis and transcript storage. Disclose automation to participants. Minimize retention and restrict access. Without external processing permission, use permitted local processing or interpreters.
4. Record `source | target | original audio | interpreter or AI | captions | output | backup`. Size bandwidth, compute, quotas and redundancy with all channels active. Agree on latency limits, critical errors and intervention triggers per language.

In **read-only mode**, preserve feeds, accounts and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. In a private rehearsal, isolate floor audio and exclude translated returns from recognition inputs. Feed interpreters the original without their own voice. Monitor each output from a participant device.
2. Run streaming speech recognition. Tag segments by speaker, ID, revision and time. Update partial hypotheses in the same caption. Translate with context and glossary. Synthesize stable segments only, once per ID, using a licensed voice or specifically authorized clone.
3. Align translated captions with received video. Preserve numbers, negations and names. Flag inaudible passages. Bound queues, discard stale speech and route already aired errors to the interpreter for explicit correction.
4. In Zoom or Microsoft Teams, check licensing, policies, session type and client before enabling interpretation or captions. Confirm supported input methods. In OBS Studio, separate sources and tracks and verify downstream delivery. If the player lacks language selection, provide separate labeled outputs.
5. Test selection, return to original and reconnection as a participant. Measure median and 95th percentile delay per language from source segment end to stable caption or corresponding speech delivery, separately. Compare samples against a bilingual reference and report omissions, reversals and terminology errors per total segments reviewed.
6. Simulate overlapping speech, language changes, provider loss and excess delay. Confirm interpreter readiness, mute synthesis, flush the queue and hand over the channel. Without backup, keep original audio with a notice. Resume automation at an agreed pause after verifying output.

## Delivery

Deliver the glossary, channel matrix, sanitized configuration, fallback procedure and results by language and device. Distinguish rehearsals, measurements and pending checks. Do not broadcast or record without authorization.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

If only the Spanish channel falls behind, hand it to the interpreter and confirm that all other channels continue uninterrupted.

## Related skills

- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [accessible-media-production](../accessible-media-production/SKILL.md)
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
