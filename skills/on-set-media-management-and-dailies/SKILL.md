---
name: on-set-media-management-and-dailies
description: "Use for on-set DIT workflows, verified camera card offloads, production sound ingest, editorial proxies and synced dailies. Use para gestão de mídia no set, descarga verificada de cartões de câmera e gravadores, geração de proxies para montagem e preparação de diárias sincronizadas para revisão."
---

# On-set media management and dailies (DIT)

To rebuild an approved cut from camera originals before finishing, use [video-conforming-and-online-finishing](../video-conforming-and-online-finishing/SKILL.md).

For planning and monitoring multichannel location sound capture, use [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md).

## Part 1 — Analysis and planning

1. Reconcile incoming cards with camera and sound reports. Record shoot day, device, unique card ID, operator, time and receipt status. Confirm recording has stopped and access the source read-only.
2. Inspect samples with ffprobe or vendor tools. Record container, codec, resolution, capture and playback rates, timecode, color profile, sample rate and channels. Identify clips spanning files or cards and media still outstanding.
3. Plan at least two copies on independent physical devices. Check free capacity per destination including derivatives and temporary files. Estimate each stage by dividing volume by measured copy or readback throughput. Account for shared interfaces and the editorial deadline.
4. Define directories by project, shoot day, device and card. Preserve internal names, subdirectories and sidecars. Agree with editorial on proxy formats, channel mapping, sync criteria and the approved viewing LUT.

In **read-only mode**, write only reports without transferring media or generating derivatives. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Transfer and validation

1. Outside the source, create a per-card manifest with relative path, size and SHA-256 for every file. Automate full copies into new directories on authorized destinations. Log start, finish, errors and interruptions per destination. Never overwrite earlier batches, erase or format cards.
2. Read each destination back and reconcile paths, counts, bytes and hashes against the manifest. On mismatch mark the copy incomplete, preserve the source and retry affected items in a separate staging area. Revalidate the entire batch. Keep card status pending until redundancy is met and refer reuse decisions to the responsible operator.
3. Decode picture and sound from verified copies with FFmpeg or a compatible reader. Check durations, gaps, unreadable frames and missing channels. Record tested ranges and unsupported formats. Matching hashes verify the copy but the original recording may contain defects.
4. Match audio and picture by take and timecode after checking clocks, frame rates and drop-frame convention. Without reliable timecode, align slate closure to the audio transient. Record offsets and check drift at start, middle and end. Flag uncertainty and intentionally silent takes.
5. Generate editorial proxies in a separate directory with source identifiers, timecode, frame rate, duration and channels compatible with relinking. Test switching between proxy and original in the editor. Preserve isolated audio tracks.
6. Create synchronized review copies by scene and take. Apply the LUT only in the viewer or review derivative and check the input transform to prevent double conversion. Identify the LUT and verify playback, color and sync before handoff.

## Delivery

Deliver manifests, relink map, requested proxies and dailies. Generate an XLSX workbook with cards, copies, clips and open issues and a technical report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, evidence, severity, actions and limits. Reconcile totals across formats and report failures and pending checks.

### Example

Copy A matches but copy B lacks a sidecar. Keep the card pending, recover the file and recheck the complete manifest for B.

## Related skills

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [script-supervision-and-continuity](../script-supervision-and-continuity/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
