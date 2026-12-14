---
name: accessible-web-media-player
description: "Use when building an accessible web audio or video player with keyboard controls, tracks, and playback recovery. Use para implementar players web acessíveis com teclado, faixas e recuperação de reprodução."
---

# Accessible web media players

## Part 1 — Review and planning

Inventory audio and video sources, supported browsers, caption, description and audio tracks, controls, and recovery expectations. Define meaningful states for loading, buffering, paused, ended, and error. In read-only mode, deliver the interaction and track plan.

## Part 2 — Implementation and validation

1. Prefer native controls when sufficient. For custom controls, label play and pause, seek, volume, speed, fullscreen, and track selectors. Support keyboard navigation, visible focus, and announcements for meaningful state changes. Avoid stealing page shortcuts.
2. Drive UI state from actual media events. Handle rejected playback, network interruptions, and unavailable tracks. Preserve playback position when changing compatible sources. Make captions and audio preferences discoverable and provide the project's transcript or description when available.
3. Test with keyboard, touch, and assistive technology. Cover blocked autoplay, switching tracks, seeking, entering and leaving fullscreen, buffering, and recovery after a failed request. Deliver the implementation, tested browser and track matrix, and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Play a video by keyboard, turn captions on, switch audio tracks, and verify that playback can recover after a network interruption.

- [accessible-media-production](../accessible-media-production/SKILL.md)

In a partial installation, apply equivalent checks and record pending items.
