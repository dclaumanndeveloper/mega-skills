---
name: accessible-media-production
description: "Use when auditing or producing descriptive captions or audio description for accessible media. Use ao revisar ou produzir legendas descritivas e audiodescrição."
---

# Accessibility in video and audio

For audio guides with stop-specific narration and route navigation, use [interactive-audio-guide-production](../interactive-audio-guide-production/SKILL.md).

For sign language videos and live signing windows, use [sign-language-video-production](../sign-language-video-production/SKILL.md).

For live audio description with real-time cues and listener monitoring, use [live-audio-description-production](../live-audio-description-production/SKILL.md).

For same-language live captions and CART services, use [live-captioning-and-cart-production](../live-captioning-and-cart-production/SKILL.md).

## Part 1 — Reading and diagnosis

1. Identify the audience, the language and the destination player. Review the video, the transcript and the tracks and locate speech, relevant sounds, essential visual information and available pauses.
2. For descriptive captions, mark speaker changes and sounds needed for understanding. For audio description, identify actions, on-screen text and visual changes that the original audio leaves implicit.
3. Define delivery formats, sync requirements and review criteria. For audit requests, deliver the gaps with timestamps and the recommended action.

## Part 2 — Production and validation

1. Produce synchronized captions that preserve the meaning of the speech and identify speakers when necessary. Describe relevant sounds in objective language and flag inaudible passages. Adjust duration, line breaks and placement to preserve reading.
2. Write the audio description in time order, in clear language with enough information to follow the content. Use the available pauses and preserve essential speech and sounds. If pauses are missing, consider an extended version according to the delivery format.
3. Record or synthesize the narration with an authorized voice and review pronunciation, duration and mix. Export captions and audio tracks in formats the destination supports and identify language and purpose.
4. Validate the captions with the audio muted and check the audio description by listening without relying on the picture. In the destination player, verify selection, sync and legibility. Record passages and conditions still pending review.
5. Deliver the files, the audio description script and the validation evidence according to scope.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a demo video where information appears only on screen, write the audio description for the passages without speech, sync the descriptive captions and check that a viewer without the picture understands the content.

## Reference and related skills

- [W3C WAI — Making Audio and Video Media Accessible](https://www.w3.org/WAI/media/av/) for captions, audio description and player accessibility.
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) for transcription and timestamps.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) to review the final files.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
