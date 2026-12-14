---
name: react-native-expo-performance
description: "Use when diagnosing or improving performance in Expo or React Native projects with maintained native configuration (e.g. slow Expo or React Native app, janky list scrolling, startup time, battery and bundle size). Use ao medir e corrigir gargalos de desempenho em Expo e React Native (p. ex.: app Expo ou React Native lento, lista que trava ao rolar, tempo de inicialização, bateria e tamanho do bundle)."
---

# React Native and Expo performance

## Part 1 — Reading and assessment

1. Identify the React Native and Expo SDK versions where applicable, architecture, JavaScript engine, native modules, and supported operating systems. Review build profiles and establish whether the project generates or maintains native configuration.
2. Pick critical journeys such as first launch, navigation, long lists, and animations. Record the device, OS version, build, data, network, and cache state. Measure in a release or comparable profiling build and report differences.
3. Measure time to first useful content, smoothness, interaction latency, and memory as relevant. Use compatible tools such as React Native DevTools, Perfetto, or Instruments. Tie each finding to JavaScript, native rendering, networking, or storage with evidence.
4. Deliver the baseline, prioritized bottlenecks, and acceptance criteria. For audit requests, stop after the report.

## Part 2 — Implementation and testing

1. In Expo, reuse the existing build workflow. When native configuration is generated, apply durable changes through app configuration or config plugins. Verify the appropriate build on a device, including native dependencies where used.
2. In projects that maintain native configuration, review Android and iOS profiles and use native tools when evidence points to costs outside JavaScript. Verify Gradle, Xcode, or native dependency changes on affected platforms.
3. Correct the measured bottleneck. For lists, review virtualization, keys, and per-item cost. For images, review size, decoding, and caching. For animations and startup, defer optional work while preserving interaction and expected initial content.
4. Compare the previous and candidate builds on the same devices under the same conditions, including cold and warm startup where relevant. Repeat measurements, report variability, and test scrolling, gestures, navigation, and error states in affected journeys.
5. Deliver changes, results per device and platform, reproduction steps, and outstanding checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If scrolling a list stutters, profile it, switch to a virtualized list with memoized items, avoid unnecessary renders, and compare frame rates before and after on an entry-level device.

## Reference and related skills

- [Vercel Agent Skills — React Native Skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-native-skills) for mobile performance and composition. This skill adds reproducible device comparisons and guidance for Expo and maintained native configuration.
- [react-component-composition](../react-component-composition/SKILL.md) for refactoring component APIs.

In a partial installation, apply the equivalent minimum checks and record any pending work.
