---
name: feature-flag-management
description: "Use when implementing and testing feature flags, managing authorized audience rollouts, or retiring flags and their old code paths (e.g. feature toggles, gradual rollout to a percentage of users, kill switch, clean up obsolete flags). Use também para implementar feature flags, gerenciar liberações por público e remover flags antigas (p. ex.: feature toggles, liberação gradual para parte dos usuários, chave de desligamento, limpar flags obsoletas). Use para ligar ou desligar recursos em produção sem novo deploy."
---

# Feature flags and audience rollout

Implement controls that turn features on by environment or audience. Test both paths and confirm the conditions for widening or halting a rollout.

## 1. Implement and test

- Detect the flag platform and SDK already in use. Confirm the environment, key, owner, expiry, initial state and the safe value if the configuration is unavailable. Protect credentials and use only the attributes needed for evaluation.
- Apply the flag at the entry point that controls the real behavior. For server actions, keep the evaluation and the effective authorization on the server. Preserve authentication, permissions and tenant isolation in both states.
- For percentage rollouts, use a stable key for the person or organization according to the chosen unit. Verify rule precedence and that the group stays stable across sessions and replicas. Keep tests separate from the production configuration.
- Test the flag on and off, eligibility, the default state, provider failure and configuration refresh or caching. Check flows with persisted data and events in both versions. Record where turning the flag off stops new effects and which already-written effects need their own handling.

## 2. Conduct authorized rollouts

- Define the account, environment, flag, groups or percentages, observation window, minimum sample, metrics and the criteria to advance, pause and revert. Confirm authorization for the production changes, including automation limits.
- Record the initial configuration. Release in stages, such as internal team, beta and general audience. Verify who received the feature and compare errors, latency or flow metrics per group. Pause if the effective configuration diverges from the intended one or if telemetry is missing.
- If the threshold is exceeded, turn the feature off as authorized and confirm propagation across replicas and recovery. Consider active sessions, jobs and persisted effects. If the problem requires changing the version being served, use [progressive-delivery](../progressive-delivery/SKILL.md).
- Serialize concurrent changes. Query the effective configuration after ambiguous responses before repeating a change. Record the owner, time, rule and result.

## 3. Retire the flag and deliver

- Once the decision to keep or retire the feature is confirmed, check for versions still running, consumers and dependencies. Remove the obsolete path and the flag usage with regression tests. Remove the configuration from the provider after confirming that active clients no longer query it.
- Deliver the changes, tests, state per environment, groups released, metrics, the turn-off procedure and the retirement deadline. Report the operations prepared or executed and the pending checks. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To release a new price calculation, enable it first for internal accounts and check the results of both paths. Before widening, verify errors and price divergences. If you need to disable it, confirm that new orders use the previous calculation and send orders already written to the reconciliation procedure.

## Related skills

- [distributed-service-configuration](../distributed-service-configuration/SKILL.md) to distribute configuration across services.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
