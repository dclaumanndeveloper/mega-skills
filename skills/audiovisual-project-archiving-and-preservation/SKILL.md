---
name: audiovisual-project-archiving-and-preservation
description: "Use when archiving editable audiovisual projects, consolidating linked footage and dependencies or verifying offline reopening on another workstation. Use para preservar projetos audiovisuais editáveis, consolidar mídias vinculadas e dependências e testar a reabertura em outra estação sem acesso às fontes originais."
---

# Audiovisual project archiving and preservation

## Part 1 — Analysis and planning

1. Identify the native project, approved versions, sequences or scenes to preserve and reference master. Confirm whether to include all takes or only used footage with handles for recutting. Record operating system, applications, versions and compatibility requirements.
2. Traverse nested sequences, compositions, linked libraries and external references. Inventory video, audio, captions, images, textures, simulations, fonts, plugins and LUTs as `ID | source | usage | version | license | destination | status`. Distinguish originals, proxies and rebuildable caches.
3. Locate missing files, filename collisions and gaps in numbered sequences. Test readability and decoding and compare against prior hashes when available. A new hash records current bytes, including any preexisting corruption.
4. Estimate space for unique media, project files, interchange exports, replicas and temporary restoration. Compare local and cloud costs including retention, retrieval and egress. Define owners, verification intervals and migration triggers.

In **read-only mode**, write only reports outside the project. Do not collect, relink or convert files. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Consolidation and validation

1. Work on a versioned copy. Automate collection using available native features such as Premiere Pro Project Manager, After Effects Collect Files, DaVinci Resolve Export Project Archive or Blender Pack Resources. Check external references omitted by the tool separately.
2. Preserve camera card and sequence structures. Relink the copy using relative paths where possible. Verify identity by hash or by ID, timecode and duration before resolving duplicate names. Record path mappings and leave originals untouched.
3. Include redistributable dependencies and instructions to reinstall restricted items without exposing keys. Preserve the native project, master and supported XML, AAF or EDL exports. Reimport interchange files and document losses in effects, automation, speed and color.
4. Finalize the package and generate a manifest listing relative path, size and SHA-256 for every file except the manifest itself. Keep a trusted manifest copy separately. Copy to authorized local or cloud destinations, restrict access and verify hashes after transfer.
5. Restore into an empty directory on another workstation or isolated environment without access to source volumes, external proxies or previous caches. Verify the manifest before opening a duplicate of the restored project. Test upgrades on a copy if the application version changes.
6. Make and undo a test edit. Render excerpts with titles, effects, transitions and mixing and compare duration, sync, color and fonts against the master. Trace discrepancies to dependencies, correct in a new version and repeat validation.
7. Report integrity, reopening and audiovisual fidelity separately. Mark tests pending when software or licenses are missing. Schedule checks under the agreed policy and before retiring tools or storage media.

## Delivery

Deliver the archive, manifest, dependency map and restoration guide. Generate the technical report in both `.md` and `.pdf` outside the archive, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, costs, evidence, severity, actions and limits. Verify both files and report generation failures.

### Example

Two camera cards contain C001.mov. Preserve separate folders, verify each take by hash and test relinking with both cards disconnected. Compare both edits against the master.

## Related skills

- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [backup-and-recovery](../backup-and-recovery/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
