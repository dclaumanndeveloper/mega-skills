---
name: mobile-end-to-end-testing
description: "Use when designing or running mobile end-to-end tests on Android and iOS locally or in CI. Use ao criar e executar testes de ponta a ponta móveis no ambiente local ou no CI."
---

# Mobile end-to-end testing

## Part 1 — Reading and planning

1. Review the stack, build profiles, test environment, and existing pipeline. Identify app identifiers, supported operating systems, and differences across local builds, simulators, and devices.
2. Choose critical journeys such as sign-in, navigation, permissions, deep links, and recovery after connectivity loss. Define fictional data, initial state, acceptance criteria, and scenarios that require physical devices.
3. Choose Maestro, Detox, or the existing tool based on the stack, the interaction under test, and available runners. Define the Android and iOS matrix, dependencies, availability of installable builds, and the CI time budget.
4. Deliver the plan, platform matrix, and coverage gaps. For audit requests, stop after the report.

## Part 2 — Implementation and testing

1. Prepare installable builds and isolated test environments. Use deterministic data, test credentials, and accessibility identifiers or stable selectors. Control app state, permissions, locale, and session where relevant.
2. Exercise flows through the app interface and assert observable behavior. Wait for the expected condition with a timeout. Cover success and failure paths, including opening a deep link, denied permissions, and reconnection where applicable.
3. For local runs, document how to create or select an Android emulator and iOS simulator, install the build, and invoke the test runner. Use physical devices for scenarios that depend on hardware or actual operating system behavior.
4. In CI, use compatible runners for each platform, including macOS with Xcode for iOS simulators. Pin tool and image versions, wait for the environments to boot, and isolate each job's state. Separate installation, test execution, and evidence collection.
5. Capture logs, reports, and screenshots on failure while protecting sensitive data. Record infrastructure failures separately. Verify at least one critical journey per platform in the available environments and record any outstanding validation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an app's sign-in and purchase flow, write an end-to-end test for Android and iOS, run it in CI on an emulator or simulator with controlled data, and capture screenshots on failure.

## Reference and related skills

- [Anthropic Skills — Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) for journey automation and evidence collection, adapted here for mobile builds, emulators, simulators, and Android and iOS CI.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) to investigate intermittent failures.
- [mobile-accessibility](../mobile-accessibility/SKILL.md) to test accessibility with VoiceOver and TalkBack.

In a partial installation, apply the equivalent minimum checks and record any pending work.
