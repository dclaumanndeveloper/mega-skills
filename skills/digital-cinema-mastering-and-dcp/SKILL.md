---
name: digital-cinema-mastering-and-dcp
description: "Use when mastering or verifying a Digital Cinema Package (DCP) for theatrical projection or festival delivery. Use para masterizar e validar pacotes DCP para salas de cinema e festivais, com imagem XYZ, áudio multicanal, legendas e verificação de integridade."
---

# Digital cinema mastering and DCP delivery

For IMF delivery of films and series to streaming distributors, use [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md).

## Part 1 — Analysis and planning

1. Obtain the venue or festival specifications. Record SMPTE or Interop profile, resolution, accepted edit rate, bitrate cap, languages, encryption and delivery medium. Flag unknown requirements before locking the version.
2. Inspect the master with ffprobe and decode samples with FFmpeg. Check duration, cadence, aspect ratio, levels, primaries, transfer function and channels against finishing notes. Resolve conflicts before changing color or speed.
3. Choose Flat (1998×1080 or 3996×2160) or Scope (2048×858 or 4096×1716) at 2K or 4K. Preserve framing with padding where needed. For cadence changes calculate duration impact and conform audio and subtitles together.
4. Map each composition by language, version, reels, stereo, 5.1 or 7.1 mix and subtitles. Choose a standalone original version (OV) or a supplemental version file (VF) reusing assets from an identified, available OV.

In **read-only mode**, record `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Write only reports outside the package. Preserve the master and incoming DCP.

## Part 2 — Mastering and validation

1. On a working copy, configure the source-to-digital-cinema XYZ transform exactly once in DaVinci Resolve or DCP-o-matic. Compare blacks, highlights and skin tones against the reference using a calibrated display and appropriate viewing transform.
2. Prepare 24-bit PCM at 48 or 96 kHz as specified. Verify routing with individual channel identification, including center, LFE and surrounds. Preserve the approved mix. Test fonts, accents, line breaks, margins and subtitle timing per language and reel.
3. In DCP-o-matic, select the agreed profile and bitrate cap, encode JPEG 2000 picture and wrap picture and sound in separate MXF track files. Generate profile-compatible subtitles, composition playlist (CPL), packing list (PKL), ASSETMAP and VOLINDEX.
4. If encrypted, confirm server certificate, time zone and screening window before issuing a KDM. Keep private keys out of the package and report. Without compatible authoring tools, deliver the plan and mark generation pending.
5. Run DCP-o-matic verification on the delivery copy. Check paths, UUIDs, sizes, PKL hashes, CPL references and reel durations. Verify a VF alongside its matching OV. Block delivery on missing assets, invalid hashes or profile errors. Regenerate and verify again.
6. Play each composition in a DCP player. Check sync at the start, reel changes and end, channel routing, color, framing and subtitles. Record venue ingest and projection tests separately, noting any tests not performed.

## Delivery

Deliver the requested package intact and the technical report in both `.md` and `.pdf` in a separate directory, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, requirements, CPL IDs, dependencies, evidence, severity, actions and limits. Verify both files and report generation failures.

### Example

A festival requests a subtitled version and lacks the OV. Build a standalone package with picture, sound and subtitles and verify playback without access to the source project.

## Related skills

- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
