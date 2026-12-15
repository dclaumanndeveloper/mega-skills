---
name: crowd-and-traffic-simulation
description: "Use when animating 3D crowds, pedestrians and urban traffic with agent navigation, group behavior, obstacle avoidance and traffic lights. Use para simular multidões, pedestres e tráfego urbano em cenas 3D com rotas, semáforos, comportamento coletivo e desvio de obstáculos."
---

# 3D crowd and urban traffic simulation

## Part 1 — Analysis and planning

1. Gather scene, scale, duration, frame rate, cameras, period and platform. Define flows by time of day, pedestrian density per area, vehicles per minute and visible groups. Separate artistic goals from observed data.
2. Extract a pedestrian navigation mesh and directed vehicle lane graph. Check sidewalks, ramps, crossings, cycle paths, stops, directions and turns. Distinguish bridges from at-grade intersections. Check reachability for each origin and destination pair.
3. Map `agent | origin | destination | dimensions | speed | group | priority | animation`. Plan signals, conflict zones, clearance time and responses to blockages. Reserve queue space to prevent overlapping spawns.
4. Choose a pilot with a crossing, signal change and obstacle. Fix seeds and simulation timestep. Set overlap, waiting and frame-time limits. Measure incremental cost per agent in growing batches before estimating maximum scale.

In **read-only mode**, deliver a plan and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not modify the scene or run the pilot.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Work on a copy. In Blender, test paths and instances with scripts. In Houdini Crowds, configure agents, states and transitions. In Unreal, check MassEntity, Mass Crowd and ZoneGraph against installed versions and plugins. Record the actual tool used.
2. Spawn agents with stable IDs and varied appearance, pace and stride phase. Route on the graph with A* or equivalent. Use spatial neighbors for local avoidance and reroute blocked paths. Combine group cohesion with individual separation. Leave room for opposing flows.
3. Switch between waiting, walking, running and interaction states. Match stride to displacement and verify foot contacts. For cars, buses, motorcycles and bicycles, model dimensions, turning, acceleration, braking, following distance and stops per category.
4. Coordinate signals and priorities by conflict zone. Release the next flow only after clearance. On delay, extend the hold and log the cause. Test a slow pedestrian, blocked exit queue and obstacle avoidance. Detect deadlocks without teleporting visible agents.
5. Use instancing, levels of detail (LOD) and less frequent updates for distant agents while retaining conflict logic. Increase population gradually. Record active agents, memory, frame time and throughput. Claim support for thousands only after measuring that load on target.
6. Check swept paths between steps for fast motion, collisions, restricted areas, signals, waiting time and arrivals. Inspect final camera previews for repetition, sliding and LOD popping. Rerun with the same seed and compare events.

## Delivery

Deliver editable scene, routes, agent and signal settings, seeds, preview and metrics per load. Report failed cases, missing tools and pending checks. Limit conclusions to virtual animation.

### Example

In Blender 4.3.2, run `scripts/crossing_pilot.py` in the text editor and select the Crossing pilot scene. Use material colors and play frames 1–288 at 24 fps. The pilot uses blocks and fixed routes for four pedestrians and two cars. It checks occupancy, per-frame overlap and arrival. It does not test autonomous avoidance.

## Related skills

- [procedural-city-and-urban-generation](../procedural-city-and-urban-generation/SKILL.md)
- [motion-capture-and-retargeting](../motion-capture-and-retargeting/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)
- [3d-rendering-and-render-farm-optimization](../3d-rendering-and-render-farm-optimization/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
