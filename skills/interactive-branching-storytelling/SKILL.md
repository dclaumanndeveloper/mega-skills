---
name: interactive-branching-storytelling
description: "Use when writing interactive fiction or building browser-based branching stories with persistent choices, conditional scenes and multiple endings. Use para criar narrativas interativas ramificadas em texto, áudio ou vídeo com escolhas do público, memória, retomada de progresso e finais alternativos."
---

# Interactive branching storytelling

## Part 1 — Analysis and planning

1. Start from a theme or authorized material. Given only a theme, propose an original setting, audience, conflict, characters, runtime per route and media. State assumptions and define what the audience can decide.
2. Map the opening, branches, merges and endings. Record `scene | choice | condition | effect | target | perceived consequence`. Describe which decisions enable each ending. Distinguish expressive choices from those that change the outcome.
3. Define typed variables with initial values and bounded domains for discoveries, relationships and resources. Separate audience knowledge from each character's knowledge. Check dialogue at merged scenes against prior routes.
4. Script each scene with stable IDs, dialogue, actions, clues and distinguishable options. Plan decision points, transitions, captions and text alternatives for media. Flag contradictions, impossible conditions and loops without exits.

In **read-only mode**, write only reports. Do not edit the project, generate media or change progress. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Generate versioned JSON with `start`, `initialState` and `scenes`. Each scene contains an ID, text, media references, ending flag and choices with ID, label, conditions, effects and target. Validate unique IDs, references, types and bounds. Allow only declarative operations and never execute code from content.
2. Implement a transition function shared by the interface and tests. Recheck choice eligibility against current state, apply effects exactly once and advance atomically. Include every fact influencing future decisions in state.
3. Build responsive HTML with keyboard-accessible buttons, focus on the new scene and pause and replay controls. Produce requested audio and video segments with authorized voices and original animation. Stop previous media on scene changes. If an asset is missing, keep choices accessible in text and report the gap.
4. Save story ID and version, scene, state and history locally after each choice. Validate saves on resume. Offer explicit restart and fall back to in-memory play with a warning if storage fails. Preserve incompatible saves until migration or authorized removal.
5. Automate traversal from the start using scene and relevant state pairs, excluding unbounded history from the key. Record one route per ending. Detect never-enabled choices, missing targets, unreachable scenes and nonterminal states with no options. Traverse backward from endings to find states with no exit route.
6. Test true and false conditions, effects after merges, double clicks, reload, resume, restart and missing media. Compare resumed play with uninterrupted execution. If traversal hits a state limit, report partial coverage and distinguish unexplored paths from proven unreachable ones.

## Delivery

Deliver HTML with assets and run instructions, editable JSON, tests and a decision map. Generate the script and validation report in both `.md` and `.pdf`, including for a full review or audit. Follow project-review-router when available. In standalone installations render Markdown to PDF with summary, coverage, evidence, severity, actions and limits. Check references, files and readability. Report generation failures and pending tests.

### Example

Two paths reach the library, but only someone who found the diary can recognize a signature. Test both arrivals and confirm that resuming the story preserves the difference through the ending.

## Related skills

- [audio-drama-and-fiction-production](../audio-drama-and-fiction-production/SKILL.md)
- [interactive-stories-production](../interactive-stories-production/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
