---
name: podcast-production-and-distribution
description: "Use when planning, producing, and distributing podcast episodes, including episode structure, show notes, chapters, RSS feed setup, hosting, and release checks. Use para planejar, produzir e distribuir episódios de podcast: estrutura, show notes, capítulos, feed RSS, hospedagem e verificações de publicação."
---

# Podcast production and distribution

This skill covers the **episode and feed lifecycle**. Audio treatment lives in `../audio-cleanup-and-mixing/SKILL.md`, transcription in `../audio-transcription-and-validation/SKILL.md` and the video flow in `../professional-video-editing/SKILL.md`.

For guest research and interview questions, use [interview-research-and-production](../interview-research-and-production/SKILL.md).

For original music, ambience or Foley, use [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md).

To dramatize a story with an ensemble cast and scenes conveyed through sound, use [audio-drama-and-fiction-production](../audio-drama-and-fiction-production/SKILL.md).

For continuous radio station programming, use [radio-and-web-radio-production](../radio-and-web-radio-production/SKILL.md).

For editorial distribution through RSS, Atom, JSON Feed and WebSub, use [content-syndication-and-feed-management](../content-syndication-and-feed-management/SKILL.md).

## Part 1 — Reading and diagnosis

1. Define the show's format, audience, cadence, duration and editorial voice. Record the episode structure (opening, blocks, calls and close), the use of guests, sponsorships and music, and who approves each stage.
2. Check rights and consents: guest authorization to record and publish, music and effects licenses, third-party quotes and personal data mentioned. Record the restrictions before editing, per `../media-asset-and-rights-management/SKILL.md`.
3. Survey the existing infrastructure: hosting, RSS feed, directories where the show appears, cover art, metadata, statistics and publishing process. Identify episodes with incomplete metadata, off-standard audio and a feed with errors.

In **read-only mode**, deliver the matrix `episode or feed | requirement | state | gap` and record the findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Script the episode with the key points, questions and calls, and record with a suitable microphone, a treated room and per-participant local files when recording remotely. Treat and mix the audio with `../audio-cleanup-and-mixing/SKILL.md` and check consistent loudness and volume across episodes.
2. Produce the episode materials: title, description and show notes with verified links, chapters with timestamps and the transcript reviewed with `../audio-transcription-and-validation/SKILL.md`, which improves accessibility and search. Avoid unsourced claims and check quotes with `../script-fact-checking-and-source-verification/SKILL.md`.
3. Export the audio in the recommended format and bitrate, with embedded metadata and cover art in the required dimensions. Host on a service that generates a valid RSS feed with a stable GUID per episode and correct date, duration, file type and categories, and never change the GUID of already published episodes.
4. Validate the feed before publishing: RSS format, playback in a few apps and directories, file size and type, art, chapters and captions. Submit the show to the required directories and confirm it appears. Protect the hosting credentials and use minimal access.
5. Publish on the calendar and measure performance: downloads, retention by segment and traffic source, respecting listener privacy. Use the results to adjust duration, structure and lineup, and keep a record of episodes, rights and approvals. For social promotion, use `../social-content-publishing/SKILL.md`.

## Delivery

Deliver the finished episode, the metadata and show notes, the transcript, the validated feed, the rights record and the initial metrics. Record directories and apps not yet verified. Publishing on behalf of third parties requires authorization.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an episode with a guest, confirm the publication authorization, treat the audio, generate chapters and the reviewed transcript, publish on the hosting service with a new GUID, validate the feed and check that it appears in the main directory.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
