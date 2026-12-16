---
name: sports-broadcast-and-commentary-production
description: "Use when producing live sports broadcasts with play-by-play commentary, sports data APIs, scoreboards, game clocks, instant replays and highlights. Use para produzir transmissões esportivas com narração ao vivo, APIs de dados esportivos, placar, cronômetro, replays e melhores momentos."
---

# Sports broadcast and commentary production

## Part 1 — Analysis and planning

1. Confirm the sport, competition rules, stages, scoring, tiebreakers, stoppages and authority certifying results. Identify the official clock or progress source for laps, sets or maps.
2. Research teams, athletes, lineups, pronunciations and statistics with dated sources. Separate predictions from confirmed facts. Check rights by channel, territory and window for footage, data, voice, replays and clips.
3. Map cameras, ambient sound and crew communications. Assign direction, play-by-play, analysis, scoreboard and replay roles. Prepare pregame, break and postgame rundowns with placeholders for confirmed results.
4. Set a common time reference, maximum skew across video, audio and graphics, data expiry and manual correction ownership. Plan for API or automatic commentary outages.

In **read-only mode**, preserve recordings, services and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Integrate the authorized API in staging. Normalize match, event ID, revision, sequence, source time, stage, participant, value and status. Ignore duplicates and stale revisions. Reconcile sequence gaps against official records before advancing.
2. Drive scoreboard, clock and graphics from the same data revision. Honor clock stops and restarts. Measure the offset between play time and incoming video. Hold updates until the matching frame to avoid revealing plays early.
3. Generate AI commentary from verified events using a licensed voice or specifically authorized clone. Check pronunciations, flag plays under review and drop stale or canceled lines. Give the human announcer immediate override.
4. On data loss, show the last update time, stop extrapolation and offer manual controls. On reconnect, reconcile official state with local edits before resuming automation.
5. Automatically mark intervals around plays in a continuous recording. Select the angle, label the replay and return live before play resumes. Generate contextual highlights with source timecodes. Reassess clips after reversals.
6. Test duplicates, out-of-order delivery, pauses, disconnections and overturned calls. Verify each play counts once and corrections reach graphics, speech queues and clips. Correct previously aired errors on air. Check output synchronization and reconcile final results with the official record.

## Delivery

Deliver rundowns, camera map, configured integration and graphics, event and correction logs, permitted replays and clips. Document measured offsets, simulated tests and pending checks. Do not broadcast or publish without authorization.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify the files.

### Example

If officials disallow a goal, reverse the score once, cancel the queued call and label the reversal in the replay.

## Related skills

- [live-streaming-production](../live-streaming-production/SKILL.md)
- [radio-and-web-radio-production](../radio-and-web-radio-production/SKILL.md)
- [long-video-to-short-clips](../long-video-to-short-clips/SKILL.md)
- [motion-graphics-and-animated-infographics](../motion-graphics-and-animated-infographics/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
