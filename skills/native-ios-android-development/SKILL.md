---
name: native-ios-android-development
description: "Use when building or reviewing native mobile apps with Swift/SwiftUI on iOS or Kotlin/Jetpack Compose on Android: architecture, lifecycle, state, concurrency, permissions, background work, and quality. Use para construir ou revisar apps móveis nativos com Swift/SwiftUI no iOS ou Kotlin/Jetpack Compose no Android: arquitetura, ciclo de vida, estado, concorrência, permissões, trabalho em segundo plano e qualidade."
---

# Native mobile development for iOS and Android

This skill covers **native app code**. See `../mobile-app-security/SKILL.md` for app security, `../mobile-end-to-end-testing/SKILL.md` for end-to-end testing, `../mobile-release-and-distribution/SKILL.md` for builds and distribution, `../react-native-expo-performance/SKILL.md` for React Native and Expo, `../offline-first-and-data-sync/SKILL.md` for offline use, and `../mobile-accessibility/SKILL.md` for accessibility.

## Part 1 — Reading and assessment

1. Identify platforms and minimum versions, languages (Swift and Kotlin), UI frameworks (SwiftUI or UIKit, Jetpack Compose or Views), dependency manager, and existing architecture. For new projects, check whether a cross-platform framework better meets the requirements.
2. Review separation of UI, state, and data, such as MVVM or unidirectional data flow. Check dependency injection, modules, testability, and whether business logic stays outside screens.
3. Review lifecycle and state, including rotation, process death and state restoration, navigation, immutable and observable UI state, and leaks caused by screen references.
4. Review concurrency and networking, including Swift Concurrency and `async/await` or coroutines and Flow, cancellation, main-thread responsiveness, retries, caches, and behavior on weak or unavailable connections.
5. Review contextual permission requests, explanations, denial handling, system limits on background work (BGTaskScheduler and WorkManager), notifications, and battery and data use.
6. Review crash and ANR reports, startup and scrolling performance, app size, and platform guidelines such as Human Interface Guidelines and Material.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and validation

1. Follow official platform conventions and the project's architecture. Make small, testable changes. Keep business logic outside screens, use immutable state, and control side effects.
2. Write unit tests for logic and UI tests for components using tools such as XCTest and Swift Testing, JUnit, and Compose tests. Run on representative simulators and physical devices, including older OS versions.
3. Measure performance before and after with platform tools such as Instruments, Android Studio Profiler, or Macrobenchmark. Address crashes using production reports.
4. Verify rotation, system process termination, interruptions, power saving, permission denial, and unstable connectivity.
5. Document architecture, build steps, and platform-specific decisions. Record checks that depend on unavailable devices or store accounts.

## Deliverables

Deliver changes, tests, measurements, platform-specific findings, and any device or version combinations still unverified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If rotating an Android device clears a form, move its state into a `ViewModel` with saved state. Test rotation and process death, then verify on a physical device that the form data is restored.

In a partial installation, apply the equivalent minimum checks and record any pending work.
