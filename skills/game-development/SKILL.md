---
name: game-development
description: "Use when designing, building, or reviewing games with engines such as Unity, Unreal, or Godot: game loop, architecture, assets, performance, input, save data, multiplayer, and playtesting. Use para projetar, construir ou revisar jogos com motores como Unity, Unreal ou Godot: game loop, arquitetura, assets, desempenho, entrada, dados salvos, multiplayer e playtests."
---

# Game development

This skill covers **games built with engines such as Unity, Unreal, and Godot**. See `../application-profiling/SKILL.md` for server profiling, `../realtime-updates-and-streaming/SKILL.md` for web real-time updates, `../business-flow-abuse-prevention/SKILL.md` for preventing abuse of rules, `../payment-checkout-integration/SKILL.md` for payments, and `../mobile-release-and-distribution/SKILL.md` for mobile builds and distribution.

## Part 1 — Reading and assessment

1. Define the genre, platforms (PC, console, mobile, or web), engine and version, team size, target frame rate, and what the first playable version must demonstrate.
2. Review separation of game logic, presentation, and data. Check whether components and events reduce direct dependencies, balancing values are configurable outside code, and scenes and assets are organized.
3. Review the game loop and timing. Use a fixed timestep for physics and variable timing for rendering. Check frame-rate independence, determinism where needed, and behavior when paused or unfocused.
4. Review per-frame allocations and garbage collection, object instantiation and pooling, draw calls, texture and audio sizes, and asynchronous loading. Measure bottlenecks on target devices as well as in the editor.
5. Review device input and remapping, save format versioning and migration, corrupt save recovery, and accessibility features such as captions, contrast, color-vision support, and alternative controls.
6. For multiplayer or in-game economies, review server authority, latency tolerance, cheat prevention, and protection for purchases and virtual currency.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and validation

1. Build a small playable vertical slice and prove the core loop is enjoyable before expanding content. Use version control with large-file support and a defined merge workflow for scenes and assets.
2. Use configurable data and injectable time and random number generation. Automate tests for pure logic and add play mode tests where the engine supports them.
3. Profile on target devices and address measured bottlenecks using pooling, fewer allocations, texture atlases, levels of detail, or background loading as appropriate. Set per-frame budgets.
4. In multiplayer, keep authoritative state on the server, validate every client input, and test latency, packet loss, and disconnects.
5. Playtest regularly with people outside the team. Record difficulties and abandonment, verify saves across versions, and test the declared hardware and resolution combinations.

## Deliverables

Deliver the architecture, playable slice or fixes, device performance measurements, test results, playtest findings, and outstanding platform checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a mobile game drops to 30 frames per second in a battle, profile on an entry-level device, identify allocations on each shot, introduce a projectile pool, and verify stable frame rates without garbage collection spikes.

## Related skills

- [web-canvas-and-3d-graphics](../web-canvas-and-3d-graphics/SKILL.md) for interactive web graphics outside a game engine.

In a partial installation, apply the equivalent minimum checks and record any pending work.
