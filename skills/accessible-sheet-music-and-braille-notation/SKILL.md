---
name: accessible-sheet-music-and-braille-notation
description: "Use when recovering sheet music with optical music recognition (OMR), preparing large-print scores, MusicXML, MIDI practice tracks or braille music notation. Use para adaptar partituras acessíveis, reconhecer notas com OMR, produzir partituras ampliadas, áudio por instrumento e musicografia braille em BRF."
---

# Accessible sheet music and braille notation

## Part 1 — Analysis and planning

1. Confirm work, edition, adaptation and distribution rights, instruments, requested parts and musician reading needs. Preserve the source. Identify editable notation, MusicXML, MIDI, PDF, images or printed scores requiring scanning.
2. Inventory voices, clefs, key signatures, keys, meters, pickups, tempos, repeats, lyrics and rehearsal marks per part. Distinguish written and sounding pitch for transposing instruments.
3. Consult the applicable braille music manual and record edition, local conventions and preferred layout with the reader. Confirm page dimensions, cells per line and embosser or braille display profile. For low vision, agree on staff size, contrast, medium and reading distance.
4. Map `part | voice | measure | source page | target | uncertainty | review`. Identify critical passages, musical and tactile reviewers and delivery formats.

In **read-only mode**, preserve files and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Prefer editable notation. For printed pages, scan without clipping staves, deskew and use Audiveris or compatible OMR software. Export MusicXML and check each system against the original. Flag uncertain symbols for manual review.
2. Open the score in MuseScore or a compatible editor. For MIDI input, review quantization, voice separation and enharmonic spelling. Record missing information. Preserve the editable master and compare notes, rests, durations per voice, tuplets, ties, slurs, articulations and repeats measure by measure.
3. Create large print by adjusting staff size, spacing, lyrics, system breaks and page turns. Export PDF and check clipping and collisions at final size. Preserve measure numbers and rehearsal references across versions.
4. Transcribe the reviewed score with dedicated braille music software or a qualified transcriber. Check octave signs, rhythmic values, intervals, chords, simultaneous voices and hand signs. Handle lyrics using the applicable literary code. Export BRF with target encoding and prevent retranslation during embossing.
5. Export MusicXML and MIDI. Render reference audio per instrument and label part and tempo. Check entrances, tuning, sounding pitch and repeat traversal. Playback alone cannot establish notation fidelity.
6. Reopen outputs and ask musicians to compare critical passages with the original. Request review by a braille music specialist and a fluent musician reading the final medium. Record discrepancies by measure, correct the master and regenerate affected parts. Mark unperformed checks as pending.

## Delivery

Deliver available requested formats, editable master, measure map, tool versions and a record of losses and approvals. If music conversion or specialist review is unavailable, disclose the gap and withhold BRF validation claims.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

For B-flat clarinet, check that written C sounds as B-flat a whole step below. Preserve written pitch in the player's part and avoid double transposition in audio.

## Related skills

- [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
