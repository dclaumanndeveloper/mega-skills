---
name: audio-cleanup-and-mixing
description: "Use when restoring recorded speech or mixing and mastering audio for video. Use ao limpar voz gravada e finalizar diálogo, música e efeitos para vídeo."
---

# Audio cleanup and mixing for videos

For original music, ambience or Foley, use [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md).

For planning and monitoring multichannel location sound capture, use [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md).

For studio replacement of damaged dialogue in the original language, use [automated-dialogue-replacement](../automated-dialogue-replacement/SKILL.md).

To prepare an international music and effects mix for dubbing, use [music-and-effects-international-mixing](../music-and-effects-international-mixing/SKILL.md).

## Part 1 — Reading and diagnosis

1. Identify the sources, tracks, sample rate and destinations. Preserve the originals and map dialogue, narration, music, effects and alternate tracks.
2. Listen to representative passages on headphones and speakers when available. Mark noise, reverb, clicks, distortion, sibilance and level differences. Record the integrated loudness and true peak reference when measurement exists.
3. Define the intelligibility priority, the destination's audio specifications and the acceptance criteria. For audit requests, deliver the findings with timestamps and the proposed treatment.

## Part 2 — Production and validation

1. To restore voice, work on a copy or with reversible processing. Treat only the observed problems with gradual adjustments. Compare with the original at matched volume and check that the treatment preserves consonants, pauses and timbre.
2. To mix, level dialogue and narration, control peaks and set music and effects around the speech. Use volume automation when a change is needed only in certain passages. Preserve relevant sound events and check transitions, phase and mono compatibility where relevant.
3. Adjust integrated loudness and true peaks to the destination's requirements, leaving headroom for encoding. Export in the requested format and channel configuration. When there are alternate tracks, document their order and purpose.
4. Play the export with the picture. Check sync at the start, middle and end, intelligibility, distortion, abrupt level changes and possible processing artifacts. Deliver the final file, the separate tracks when requested and the measurements and limitations observed.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a recording with background noise, reduce the noise carefully so as not to distort the voice, level the dialogue, mix the music below the speech and check the final loudness against the destination platform's standards.

## Reference and related skills

- [Adobe Podcast — Enhance Speech](https://podcast.adobe.com/enhance) for treating recorded voice.
- [professional-video-editing](../professional-video-editing/SKILL.md) for assembly and sync.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) to check the exported video.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
