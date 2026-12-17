---
name: data-sonification-and-auditory-graphs
description: "Use when converting data, charts or time series into sound, creating interactive auditory graphs or validating data sonification. Use para sonificação de dados, conversão de gráficos e planilhas em áudio e criação de gráficos sonoros acessíveis e interativos."
---

# Data sonification and auditory graphs

## Part 1 — Analysis and planning

1. Define the listening task with the audience, such as recognizing trends, comparing series or locating peaks. Confirm hearing needs, device, language, usage rights and data disclosure limits.
2. Preserve the source. Detect dates, numeric columns, categories and series in spreadsheets, CSV or chart data. Verify units, time zone, decimal separators and ordering. For image-only charts, calibrate axes and label estimated values and uncertainty.
3. Check duplicates, gaps, negative values, constant series and extremes. Calculate trends and flag possible anomalies using explicit criteria. Document aggregation and filtering. Distinguish zero from a missing measurement.
4. Record `variable | unit | domain | sound parameter | transformation | bounds | legend`. Plan timing, pitch, timbre, rhythm and intensity without relying solely on volume or stereo. Use a common scale for comparable series and define timing and frequency tolerances per format.

In **read-only mode**, preserve originals and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Build an event list in Python or JavaScript with observation ID, series, value, onset, duration, frequency and gain. Map elapsed intervals to proportional playback times. Disclose time compression. Mark gaps distinctly and document any interpolation rule.
2. For rising pitch over a linear domain, compute `u=(x-min)/(max-min)` and `f=fmin*(fmax/fmin)**u` with 0 < fmin < fmax and min < max. For a constant domain, use a fixed pitch and announce the value. Flag out-of-domain values before limiting output.
3. Synthesize in Python or schedule events with the Web Audio API or Tone.js. Start at low volume, smooth transitions and leave headroom to prevent clipping. Provide an audible scale legend and optional authorized narration separated from data events.
4. In interactive HTML, start audio on user action. Support pause, replay, speed and volume adjustment, series isolation and keyboard navigation by point. Expose date, value and unit to screen readers on demand. Provide an accessible table and text summary.
5. Export WAV, MP3, MIDI and HTML as requested. For MIDI, document tempo, instrument, note rounding and precision loss. Reopen outputs and compare timing and pitch against reference events. Check extremes, direction, gaps, irregular intervals and mono playback.
6. With consent, ask blind or low-vision listeners to identify trends, peaks and gaps without visual assistance. Compare answers against the source, record confusion without identifying participants, revise the legend and retest. Mark comprehension pending without participants.

## Delivery

Deliver generated files, reproducible code, mapping, legend, text alternative and results per format. List losses, limits and pending tests. Respect disclosure permissions when embedding data in HTML.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

For values from 0 to 100 and frequencies from 220 to 880 Hz, verify that 50 yields 440 Hz. A blank cell should trigger the missing-data marker instead of the 220 Hz tone.

## Related skills

- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [accessible-web-media-player](../accessible-web-media-player/SKILL.md)
- [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimal checks and record what remained pending.
