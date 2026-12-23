---
name: audio-transcription-and-validation
description: "Use when transcribing audio or video, validating searchable transcripts, or producing synchronized SRT and WebVTT captions. Use ao transcrever gravações e validar textos pesquisáveis ou legendas sincronizadas."
---

# Audio transcription and validation

To code accounts and analyze themes in interviews, focus groups or open-ended responses, use [qualitative-research-and-thematic-analysis](../qualitative-research-and-thematic-analysis/SKILL.md).

## Part 1 — Reading and planning

1. Identify formats, language, duration, sound quality and destination of the material. Define whether the delivery needs a transcript for reading and search, synchronized captions or both.
2. Agree rules for inaudible passages, overlapping voices, speaker labels and the handling of names, numbers and specialized vocabulary. Check processing and retention permissions before sending recordings to a provider.
3. Choose representative samples and acceptance criteria for textual accuracy, speaker attribution, timestamps and legibility. For diagnostic requests, deliver the findings and the plan.

## Part 2 — Implementation and validation

1. Preserve the original and prepare a working copy that keeps the reference to the timeline. If you split the recording, record the segment offsets and review overlaps to avoid gaps or duplicates.
2. Generate the transcript and review a sample against the audio. Check proper names, numbers, negations and speaker changes. Use stable labels when there is diarization and flag uncertain or inaudible passages.
3. For reading and search, organize the text in blocks with time and speaker references when available. Preserve the markers when normalizing the text and validate that each search result points to the right block.
4. For video, generate SRT or WebVTT according to the destination player. Check order, intervals, duration, line breaks and legibility. Play passages from the start, middle and end, including cuts and overlapping speech, to detect delay or drift.
5. Test with noisy samples, multiple speakers and language changes when they are in scope. Deliver the requested files, the review results and the intervals that need human checking.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When transcribing an interview, generate the text, fix names and technical terms from a glossary, export the captions as SRT and WebVTT and confirm the sync at the start, middle and end points.

## References and related skills

- [OpenAI Skills — Transcribe](https://github.com/openai/skills/tree/main/skills/.curated/transcribe) for transcription and diarization.
- [professional-video-editing](../professional-video-editing/SKILL.md) to review the captions in the final edit.
- [realtime-voice-agents](../realtime-voice-agents/SKILL.md) for live, streaming speech recognition and voice agents.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
