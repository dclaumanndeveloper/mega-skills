---
name: video-privacy-and-redaction
description: "Use when auditing or redacting sensitive information from video images, audio, captions, and metadata before sharing. Use ao revisar e proteger dados em vídeos."
---

# Anonymization and data protection in videos

## Part 1 — Reading and diagnosis

1. Identify the source version, the audience and the delivery formats. Confirm which information may be disclosed and which requires masking or removal.
2. Review picture, audio, captions, alternate tracks and metadata. Map faces, license plates, customer data, spoken names, notifications, reflections and brief texts. Record the intervals and categories without copying the sensitive data into the report.
3. Define the protection per occurrence and the export's acceptance criterion. For audit requests, deliver the list of occurrences with timestamps and the proposed fixes.

In **read-only mode**, deliver personal data in the video, audio, captions and metadata in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Editing and validation

1. Work on a copy with restricted access. In the picture, use cropping, replacement or an opaque cover for data that must become illegible. For moving objects, track the position and check entries, exits, occlusions and cuts frame by frame.
2. In the audio, mute or replace the intervals and check all channels and alternate tracks. Update captions and transcripts to reflect the treated version. Remove unneeded metadata, thumbnails and attachments according to the format.
3. Generate a delivery file with the protections baked into picture and audio. Inspect the exported tracks, metadata and auxiliary files. Play the final version and review the marked intervals and the adjacent frames to detect brief reappearances.
4. Check the per-channel versions separately, including crops and alternate captions. Deliver the treated files and the verification report without reproducing protected information. Record identification risks that persist through context.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before sharing a screen recording, locate customer data in the picture, audio, captions and metadata, blur or remove it and check the final file, including the per-channel versions.

## Related skills

- [professional-video-editing](../professional-video-editing/SKILL.md) for editing and assembly.
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) to check captions and transcripts.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) to inspect the final files.
- [computer-vision-pipelines](../computer-vision-pipelines/SKILL.md) for detecting people and objects in images.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
