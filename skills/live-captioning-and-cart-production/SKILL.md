---
name: live-captioning-and-cart-production
description: "Use when producing same-language live captions, closed captions or CART for events and streams, correcting captions in real time and monitoring delay. Use para legendagem acessível ao vivo no idioma original, closed caption e CART em eventos e transmissões, com correção em tempo real e controle de atraso."
---

# Accessible live captioning and CART

## Part 1 — Analysis and planning

1. Confirm language, audience, duration, devices and the needs of Deaf and hard-of-hearing participants. Distinguish selectable captions, burned-in text and CART (Communication Access Realtime Translation) delivered by a qualified provider. Confirm which service meets the request.
2. Gather the agenda, slides, approved names, acronyms, pronunciations and technical terms. Prepare the captioner's dictionary or automatic speech recognition vocabulary. Agree on conventions for overlapping speech, meaningful sounds and inaudible passages.
3. Map `audio source | operator | method | destination | format | backup`. Include audience microphones and remote participants. Exclude crew talkback. Check permissions for external processing, recording and transcript retention.
4. Set delay, accuracy, readability and continuity targets per output. Agree on shifts and intervention triggers with the captioner. When human CART is required, maintain professional backup coverage.

In **read-only mode**, preserve settings and feeds. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. In a private rehearsal, route clean audio to the CART provider or supervised AI speech recognizer. Test remote questions, noise and overlapping speech. Monitor output on a viewer device.
2. Assign an ID, timestamp and revision to each segment. Replace partial hypotheses under the same ID before committing. Avoid duplicate sentences and discard stale revisions. Issue explicit corrections for critical errors already displayed when the destination cannot edit them.
3. Identify speakers when necessary and confirmed. Use neutral labels when uncertain. Describe essential sounds in brackets. Preserve numbers, negations and technical terms. Break lines by meaning and avoid obscuring faces, slides and sign language windows.
4. For OBS Studio and YouTube Live, verify supported input methods for the version, account and protocol. Test delivery through a compatible integration. Use segmented WebVTT where supported or CEA-608/708 with compatible encoding and distribution. Check language, selection and accented characters at the receiver. For separate CART displays, also test access to the restricted URL.
5. At the player, measure median and 95th percentile delay from speech segment end to the corresponding stable caption. On a human-referenced sample, calculate word error rate as the sum of substitutions, deletions and insertions divided by reference word count. Separately assess speaker labels, sounds, critical errors and comprehension with audio muted.
6. Simulate connection loss and excessive delay. Confirm backup readiness, stop the previous input and switch without duplicating text. Announce interruptions. After the event, review the authorized copy against the recording, retime to the final edit and reopen the exported WebVTT or SRT.

## Delivery

Deliver the glossary, signal map, access instructions, backup plan, metrics and authorized revised captions. Record unavailable formats and pending tests. Do not broadcast, record or disclose without authorization.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limits. Check both files.

### Example

If a displayed caption says fifty instead of fifteen, verify the speech and send “Correction — fifteen places” to the affected channel. Fix the final file too.

## Related skills

- [accessible-media-production](../accessible-media-production/SKILL.md)
- [live-streaming-production](../live-streaming-production/SKILL.md)
- [live-translation-and-simultaneous-interpretation](../live-translation-and-simultaneous-interpretation/SKILL.md)
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
