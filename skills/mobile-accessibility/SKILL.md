---
name: mobile-accessibility
description: "Use when auditing or fixing accessibility in native or cross-platform mobile apps with VoiceOver, TalkBack, dynamic type, touch targets, and mobile accessibility testing. Use para auditar ou corrigir acessibilidade em apps móveis nativos ou multiplataforma com VoiceOver, TalkBack, texto dinâmico, alvos de toque e testes de acessibilidade móvel."
---

# Mobile app accessibility

This skill covers **accessibility on iOS and Android**. For web accessibility (WCAG), see `../accessibility-audit-and-remediation/SKILL.md`. For native development, see `../native-ios-android-development/SKILL.md`. For end-to-end tests, see `../mobile-end-to-end-testing/SKILL.md`. For React Native, see `../react-native-expo-performance/SKILL.md`. Conformance conclusions depend on human verification with assistive technology.

## Part 1 — Reading and assessment

1. Define the platforms, versions, screens, key flows such as registration, checkout, and payment, and the applicable standard, such as WCAG 2.2 as applied to mobile or Apple and Google guidance.
2. Verify with screen readers on physical devices using VoiceOver on iOS and TalkBack on Android. Check that interactive elements announce their name, role, and state, that reading order is logical, that dynamic changes are announced, and that grouping and headings aid navigation.
3. Check visual adaptation, including dynamic text and font scaling without clipping or overlap, contrast, dark mode, reduced motion, information conveyed beyond color alone, and orientation.
4. Check minimum touch target size and spacing, simple tap alternatives to gestures, focus with an external keyboard and Switch Control or Switch Access, sufficient time, and controls for autoplay media.
5. Record passed, failed, inapplicable, and unverified criteria by screen and platform. Capture evidence as screenshots, recordings, or announcement transcripts.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the app untouched.

## Part 2 — Implementation and validation

1. Apply native accessibility features, including labels, hints, roles, grouping, focus order, and announced states. Examples include `accessibilityLabel` and traits on iOS and `contentDescription`, `semantics`, and roles on Android and Compose. Use custom actions only where needed.
2. Prefer standard platform components with built-in accessible behavior. Preserve semantics when replacing controls with custom views.
3. Support dynamic text with flexible layouts, minimum touch target sizes, and alternatives to complex gestures.
4. Automate applicable UI accessibility checks, linting, and platform audits, and maintain regression tests. Use manual testing to cover issues outside the automated checks.
5. Repeat manual VoiceOver and TalkBack tests for critical flows, ideally with people who use assistive technology. Record outstanding checks.

## Deliverables

Deliver the screen and platform matrix, fixes, automated tests, manual evidence, and outstanding checks. Claim full conformance only after human verification.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an icon-only button, add a descriptive label, meet the minimum touch target size, and verify that TalkBack announces “Add to cart, button” and that VoiceOver gives the same information on iOS.

In a partial installation, apply the equivalent minimum checks and record any pending work.
