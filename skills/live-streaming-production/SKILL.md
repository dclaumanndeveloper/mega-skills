---
name: live-streaming-production
description: "Use when planning, running, or reviewing live video streams, including encoder and network setup, stream health, moderation, redundancy, accessibility, and post-stream handling. Use para planejar, executar e revisar transmissões de vídeo ao vivo: codificação e rede, saúde da transmissão, moderação, redundância, acessibilidade e pós-transmissão."
---

# Live streaming production

This skill covers **real-time video**. Editing recordings lives in `../professional-video-editing/SKILL.md`, exporting and quality control of files in `../video-quality-control-and-export/SKILL.md` and publishing ready content in `../social-content-publishing/SKILL.md`.

For adaptive HLS or MPEG-DASH delivery of recorded video, use [adaptive-video-streaming-and-vod](../adaptive-video-streaming-and-vod/SKILL.md).

To coordinate ceremonies, event timing and stage cues, use [event-scripting-and-stage-management](../event-scripting-and-stage-management/SKILL.md).

For continuous radio station programming, use [radio-and-web-radio-production](../radio-and-web-radio-production/SKILL.md).

To synchronize sports commentary, scoreboards and replays, use [sports-broadcast-and-commentary-production](../sports-broadcast-and-commentary-production/SKILL.md).

For real-time translation with simultaneous interpretation channels, use [live-translation-and-simultaneous-interpretation](../live-translation-and-simultaneous-interpretation/SKILL.md).

For live audio description with real-time cues and listener monitoring, use [live-audio-description-production](../live-audio-description-production/SKILL.md).

For same-language live captions and CART services, use [live-captioning-and-cart-production](../live-captioning-and-cart-production/SKILL.md).

## Part 1 — Reading and diagnosis

1. Define the goal, the audience, the destination platform, the duration, the date and the event's requirements: interactivity, chat, sponsorship, content with third-party rights and the need for recording. Record who is responsible for production, technical, moderation and content.
2. Survey the technical chain: video and audio sources, mixer or mixing software, encoder, network connection, platform and delivery. Check the available upload bandwidth, with margin, the resolution, frame rate and bitrate settings the platform accepts and the hardware and power available.
3. Assess the risks: network drop, encoder failure, poor audio, music and image rights, personal data shown on screen, abusive comments, leaked stream keys and lack of accessibility. Identify the existing contingency plan.

In **read-only mode**, deliver the matrix `risk | impact | control | owner` and the technical checklist and record the findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Configure the encoder and delivery per the platform's recommendations and the measured network, with constant bitrate and a safety margin. Protect the stream key as a secret, rotate it after use and restrict who sees it, per `../secrets-and-credential-management/SKILL.md`.
2. Plan redundancy: a secondary network connection, a second encoder or alternate ingest, a power source and a plan for audio failure, which is what audiences tolerate least. Prepare standby and closing scenes and define who decides the switch to the contingency plan.
3. Take care of audio and picture: levels, noise and echo with a rehearsal, framing and lighting, and legibility of on-screen text. Ensure live or later captions, description and an accessible alternative when required, and flag when there is content with rights restrictions, per `../media-asset-and-rights-management/SKILL.md`.
4. Structure moderation: chat rules, moderators with tools and procedures for abuse, comment removal and handling of personal data. Avoid showing sensitive information on screen, in tabs and in notifications.
5. Run a full rehearsal in the same environment and on the same network, with the platform in test or private mode, and measure stability, latency, audio quality and encoder performance. During the stream, monitor health, dropped-frame rate and latency and record incidents. Afterwards, review the recording, publish the final version per `../video-quality-control-and-export/SKILL.md`, generate captions and document the lessons.

## Delivery

Deliver the production plan, the technical configuration, the contingency plan, the moderation rules, the rehearsal results and the post-broadcast report. Record scenarios and platforms not yet tested. Streaming on behalf of third parties or with people's data requires authorization.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a one-hour webinar, measure the upload bandwidth, configure the encoder with margin, rehearse in private mode, keep a second connection for contingency, define who moderates the chat and generate the captions from the recording after the event.

## Related skills

- [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) for two-way real-time interaction with a few participants.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
