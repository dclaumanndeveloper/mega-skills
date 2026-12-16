---
name: video-shooting-and-cinematography
description: "Use when planning video shoots, directing cinematography, setting up smartphone or camera framing, lighting and microphones, or evaluating test footage before recording. Use para preparar filmagens, orientar direção de fotografia, configurar câmera ou celular, iluminação e microfones e avaliar gravações de teste."
---

# Video shooting and cinematography

For panoramic 180° or 360° shoots and virtual reality playback, use [immersive-video-and-vr-production](../immersive-video-and-vr-production/SKILL.md).

To animate physical objects and assemble stop motion photo sequences, use [stop-motion-animation-production](../stop-motion-animation-production/SKILL.md).

To compress real events into a time-lapse or hyperlapse, use [timelapse-and-hyperlapse-production](../timelapse-and-hyperlapse-production/SKILL.md).

For slow motion and impact-synchronized speed ramps, use [slow-motion-and-speed-ramping](../slow-motion-and-speed-ramping/SKILL.md).

For shooting schedules, call sheets and scene-level production budgets, use [audiovisual-production-planning-and-budgeting](../audiovisual-production-planning-and-budgeting/SKILL.md).

To log takes and check script continuity across shooting days, use [script-supervision-and-continuity](../script-supervision-and-continuity/SKILL.md).

For verified card offloads, editorial proxies and review dailies, use [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md).

For planning and monitoring multichannel location sound capture, use [production-sound-and-location-recording](../production-sound-and-location-recording/SKILL.md).

## Part 1 — Review and planning

1. Identify the goal, script, duration, channels, delivery aspect ratios, crew and available time. Inventory camera or smartphone, app, lenses, supports, lights, microphones, power and storage. Prioritize available equipment and verify controls supported by the device and app.
2. Review authorized room photos, plans and samples. Locate windows, reflections, light sources, hard surfaces, background, walkways and potential noise sources. Separate observations from hypotheses. An unscaled photo cannot establish distances, audio levels or reverberation. Request measurements or a test only when needed.
3. Define each scene's visual intent, main shot, inserts, eyeline, action axis and motivated movement. Consult [brand identity](../brand-identity-and-content-design/SKILL.md) and apply the brand's `formats.video` from `brand-profile.json` to set design and palette when available.
4. Build a shot list with ID, purpose, framing, position, movement, sound, duration and priority. Group by setup and mark continuity references for props, wardrobe, light and presenter position.

In **read-only mode**, deliver the assessment and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Preserve originals and leave settings unchanged.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Setup and assisted shooting

1. Draw a labeled overhead plan showing camera, subject, background, lights and microphone positions and directions. Mark heights and distances as measured or estimated. Stabilize stands, clear walkways and check framing for each destination in the viewfinder.
2. Select resolution and FPS for motion, delivery, storage and heat limits. For natural motion start near 1/(2 × FPS) seconds. Under 50 Hz lighting test 25 fps at 1/50 s. At 60 Hz test 30 fps at 1/60 s. Check banding and flicker at actual LED brightness. If manual controls are unavailable, use supported modes and verify playback.
3. Place the key light to one side slightly above eye level. Adjust diffusion, fill and background separation for the face and reflections. Balance color temperatures and lock white balance using a neutral reference when possible. Adjust light, available aperture and ISO to retain highlight detail. Check eye focus throughout movement.
4. Position the microphone close to the voice without rubbing or obstruction. Monitor with headphones, test the loudest speech with headroom before clipping and record room tone. For separate audio record a visible clap and check sync at both ends.
5. Direct a short test with silence, speech, a gesture and planned movement. If footage is accessible, check metadata, examine enlarged frames and play picture and sound at normal speed. Record timecoded findings on focus, exposure, flicker, noise, echo, sync and continuity across takes.
6. Prioritize fixes requiring another take. Change one variable at a time, repeat the segment and compare under matching conditions. Without access to the device or clip, label settings as recommendations and identify outstanding checks.

## Delivery

Deliver a technical guide in Markdown and PDF with the diagram, equipment, shot list, per-camera settings, before-and-after evidence and recording checklist. Reopen the files, check labels and tables and report export failures. Hand off preserved files and selects to [editing](../professional-video-editing/SKILL.md).

### Example

For a vertical video shoot with a smartphone, tripod and one LED, start with the camera at eye level. Check glare on glasses as you move the light. If the phone microphone sounds distant, move the tripod closer and reframe. Illustrative overhead plan, not to scale:

```text
            Background
            Subject ↓
LED ↗                  Light wall
             Phone ↑
         (built-in mic)
```

In a partial installation, apply the equivalent minimum checks and record what is pending.
