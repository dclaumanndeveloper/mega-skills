---
name: realtime-voice-agents
description: "Use when building or reviewing real-time speech features: streaming speech-to-text, text-to-speech, and voice agents or phone bots with turn-taking, barge-in, and a latency budget (e.g. voice assistant, talk to the agent by voice, IVR replacement, dictation, the bot talks over the user). Use para construir ou revisar voz em tempo real: fala para texto em streaming, texto para fala e agentes de voz ou robôs de telefone com troca de turnos, interrupção e orçamento de latência (p. ex.: assistente por voz, falar com o agente, substituir URA, ditado, o robô fala por cima do usuário)."
---

# Real-time voice agents

This skill covers **live speech**: audio in, text, a response, and audio out within a conversation. Use [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) for recorded files and captions, [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) for media transport between people, [conversational-assistant-design](../conversational-assistant-design/SKILL.md) for dialogue flows and escalation, and [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md) for custom voices.

## Part 1 — Reading and planning

1. Define the use case (assistant, dictation, phone bot, in-app commands), the languages and accents, the channel (browser, mobile, telephony), and the actions the agent may take. Record the target time from end of user speech to first audio of the reply.
2. Choose the pipeline: separate streaming speech-to-text, language model, and text-to-speech, or a provider's speech-to-speech model. Compare accuracy on your own audio, latency, cost per minute, language and domain-term support, data retention terms, and fallback options. Check each provider's current documentation.
3. Pick the transport: WebRTC or WebSocket for browser and app clients, SIP or a telephony provider for phone calls. Note the audio format and sample rate per hop (phone audio is usually 8 kHz) and plan resampling.
4. Plan turn-taking: voice activity detection, end-of-turn rules, barge-in (the user interrupts and playback stops), and what happens to the half-spoken reply in the conversation history.
5. Set a latency budget per stage (capture, network, transcription, model first token, synthesis first chunk, playback) and a policy for silence, background noise, and speakers talking over each other.

In **read-only mode**, deliver the assessment as `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the project untouched.

## Part 2 — Implementation and validation

1. Stream audio in small chunks and use partial transcripts for early actions only when they are safe to reverse. Commit to the final transcript before any action with side effects.
2. Stream the model output into synthesis sentence by sentence so playback starts early. Cancel synthesis and clear queued audio on barge-in, and record only what was actually played.
3. Add domain vocabulary, names, and number formats to the recognizer. Read back critical values (amounts, dates, identifiers, addresses) and require explicit confirmation before payments, deletions, or other irreversible actions. Offer keypad or text input as an alternative.
4. Handle failures: provider timeout, dropped connection, no speech, low confidence, and repeated misunderstanding. Reprompt once or twice, then transfer to a human or another channel.
5. Disclose that the caller is talking to an automated system, announce recording, and obtain consent where required. Apply retention limits to audio and transcripts, redact personal data in logs, and follow [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md).
6. Evaluate on recorded and live calls: word error rate on your own audio, task completion, end-of-turn errors, interruption handling, and p50 and p95 latency per stage. Test noise, accents, bad networks, and long calls. Track cost per minute.

## Deliverables

Deliver the pipeline and provider choice with rationale, the latency budget with measured results, turn-taking and barge-in rules, confirmation and fallback flows, consent and retention decisions, and the evaluation set with results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a clinic scheduling phone bot, stream 8 kHz audio to speech-to-text with a vocabulary of doctor names, start synthesis on the first sentence, stop playback when the caller interrupts, read back the date and time before booking, and transfer to reception after two failed attempts. Measure p95 time to first audio on real calls before launch.

## Related skills

- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) for recorded audio and captions.
- [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) for real-time media transport and network traversal.
- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) for dialogue design and handoff to a human.
- [llm-observability-and-cost-control](../llm-observability-and-cost-control/SKILL.md) for tracing latency and cost of model calls.

In a partial installation, apply the equivalent minimum checks and record any pending work.
