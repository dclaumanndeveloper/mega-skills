---
name: imf-mastering-and-streaming-delivery
description: "Use when authoring or validating Interoperable Master Format (IMF) packages, supplemental deliveries and episode versions for streaming distributors under SMPTE ST 2067. Use para masterizar e validar pacotes IMF completos ou suplementares de filmes e séries para plataformas de streaming, com versões por idioma e território."
---

# IMF mastering and streaming delivery

For adaptive HLS or MPEG-DASH delivery of recorded video, use [adaptive-video-streaming-and-vod](../adaptive-video-streaming-and-vod/SKILL.md).

## Part 1 — Analysis and planning

1. Obtain the recipient specification and record its revision, SMPTE ST 2067 application (such as App #2E), additional constraints and delivery method. Without a current specification, limit findings to known requirements and list unresolved decisions.
2. Build a matrix of `title | episode | cut | territory | language | picture | audio | subtitles | base composition`. Identify approved masters for each version. Compare start times, credits, durations and edit points before sharing tracks.
3. Check resolution, compression, bit depth, rational frame rate and colorimetry. For SDR, HDR10 and Dolby Vision, compare transfer functions and required metadata against approved versions. Verify dynamic metadata alignment after recuts.
4. Check language, role, channel layout, sample rate and loudness for each stereo, surround or Dolby Atmos mix. Identify dubs, audio description, full subtitles and forced narratives. Flag formats requiring unavailable specialist tools or licenses.
5. Choose a complete or supplemental package. For supplements, confirm the recipient holds the exact base and accepts external references. Inventory reusable files by UUID and hash. Plan a standalone delivery if the base is uncertain.

In **read-only mode**, preserve sources and write only reports outside the package. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Authoring and validation

1. In a separate directory, use an authoring tool supporting the selected application. Create profile-compliant MXF track files and associate correct descriptors and languages. Preserve unchanged files and assign new identifiers to modified assets.
2. Create a Composition Playlist (CPL) per composition. Assemble virtual tracks by segment and check entry points, durations and repeats at each resource edit rate. Convert to a common time base before comparing picture, audio and text.
3. Generate the Packing List (PKL) and ASSETMAP. Verify UUIDs, paths, sizes and hashes of delivered assets. Resolve all CPL references against the package and declared bases. Block delivery on missing assets or integrity mismatches.
4. Run a compatible IMF validator such as Photon for supported checks. Record version, rule coverage and errors per composition. Apply platform-specific checks as well. Regenerate affected documents after corrections and repeat validation.
5. Play each resolved composition in a compatible player. Check sync at the start, joins and end, along with color, languages, channels and subtitle alignment. Mark unsupported track checks as pending.
6. Record local validation, authorized transfer and recipient acceptance separately. Require portal evidence before claiming acceptance. Without authoring tools, deliver the plan and identify packages still awaiting generation.

## Delivery

Deliver the requested package and, outside it, the version matrix and technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, CPL IDs, dependencies, evidence, severity, actions and limits. Verify both files and report generation failures.

### Example

A distributor requests replacement dubbed audio for one episode. With the base confirmed, generate the new track and a new CPL referencing approved picture. Validate the supplement together with the base and check sync after the opening credits.

## Related skills

- [digital-cinema-mastering-and-dcp](../digital-cinema-mastering-and-dcp/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
