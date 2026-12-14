---
name: webrtc-and-video-calls
description: "Use when building or reviewing real-time audio and video calls with WebRTC, including signaling, STUN and TURN, media topology (mesh, SFU, MCU), quality adaptation, and security. Use para construir ou revisar chamadas de áudio e vídeo em tempo real com WebRTC: sinalização, STUN e TURN, topologia de mídia (malha, SFU, MCU), adaptação de qualidade e segurança."
---

# WebRTC and video calls

This skill covers **media transport between participants**. See [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) for application events over WebSocket or SSE, [live-streaming-production](../live-streaming-production/SKILL.md) for audience broadcasts with encoding, RTMP, and moderation, and [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md) for simultaneous document editing.

## Part 1 — Reading and planning

1. Define the use case, such as a one-on-one call, group meeting, stage and audience, support session, or telehealth consultation. Record participant count, target browsers, apps and devices, screen sharing and recording needs, and latency requirements.
2. Choose a topology based on room size. Use peer-to-peer for two people, an SFU to forward streams for groups, and an MCU to mix streams only when clients cannot receive multiple streams. Evaluate managed or open source servers before building media infrastructure.
3. Define application-level signaling for offers, answers, and ICE candidates, along with room control, reconnection, and closure. Authenticate and authorize participants on the server and restrict room membership.
4. Plan network traversal. Use STUN to discover public addresses and TURN to relay media on restrictive networks. Use short-lived TURN credentials and choose ports and protocols compatible with corporate firewalls. Estimate bandwidth for calls that require TURN.
5. Define codecs and resolutions by device, bandwidth adaptation with simulcast or scalable layers, echo and noise cancellation, and behavior when connectivity degrades, such as prioritizing audio.

In **read-only mode**, deliver the assessment and findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and validation

1. Implement signaling with validated, idempotent messages. Handle ICE candidates arriving before the answer and reconnect without tearing down the room. Use the smallest set of STUN and TURN servers that serves the user regions.
2. Request camera and microphone access after a user action and explain why. Handle denied permissions, unavailable devices, and device changes. Release media tracks on exit so the browser indicator clears.
3. Secure calls with WebRTC media encryption in transit, server-side room authorization, expiring TURN credentials, relay restrictions that prevent use as an open proxy, and origin validation. When recording, inform participants, protect storage, and handle consent using [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md).
4. Monitor connection statistics such as packet loss, jitter, latency, bitrate, and candidate type, including direct versus relayed connections. Record metrics per call without media content and alert on degradation.
5. Test simulated packet loss, delay, low bandwidth, and Wi-Fi to cellular handover. Cover restrictive NAT and firewalls, different browsers and devices, maximum room size, repeated joins and leaves, and media server failure. Measure CPU and bandwidth per participant.

## Deliverables

Deliver the topology and rationale, signaling design, STUN and TURN configuration, tested participant limits, quality metrics, security and privacy decisions, and browser or device limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an online consultation with up to four people, use a managed SFU, issue short-lived TURN credentials for the room, prioritize audio as bandwidth drops, and test the call on a mobile network with 10% packet loss before release.

## Related skills

- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) for application events and WebSocket signaling.
- [live-streaming-production](../live-streaming-production/SKILL.md) for broadcasts to large audiences.
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) for protecting signaling from abuse.
- [realtime-voice-agents](../realtime-voice-agents/SKILL.md) for speech-to-text, text-to-speech, and voice agents on top of the audio stream.

In a partial installation, apply the equivalent minimum checks and record any pending work.
