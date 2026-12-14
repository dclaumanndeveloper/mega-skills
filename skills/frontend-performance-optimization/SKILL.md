---
name: frontend-performance-optimization
description: "Use when auditing frontend performance and Core Web Vitals, fixing web performance bottlenecks, or configuring performance budgets in CI (e.g. slow website, Lighthouse and Core Web Vitals, LCP and layout shift, bundle size, performance budget). Use também para auditar Core Web Vitals e desempenho de frontend, corrigir gargalos e configurar orçamentos no CI (p. ex.: site lento, Lighthouse e Core Web Vitals, LCP e deslocamento de layout, tamanho do bundle, orçamento de desempenho)."
---

# Frontend performance and Core Web Vitals

Measure representative user journeys, fix confirmed bottlenecks, and configure regression checks. Use the project's diagnostic and monitoring tools.

**Execution mode.** For reviews and audits, work in read-only mode and deliver an assessment and prioritized plan. Change files, CI, deployments, or the environment only when the request explicitly authorizes implementation.

## 1. Audit

- Confirm the revision, environment, routes, relevant authenticated states, devices, and critical journeys. Record network and CPU conditions, cold or warm cache, and repetition count. Compare equivalent production builds.
- Use real user monitoring (RUM) or CrUX where available. Record the time window, coverage, page or origin granularity, and 75th percentile by device where possible. Report insufficient samples or missing measurements. Protect collected data.
- In the lab, use Lighthouse or browser traces and repeat controlled scenarios. Script interactions to investigate interaction latency. Use TBT to diagnose main-thread blocking and track field INP separately.

| Metric | Investigate |
| --- | --- |
| LCP | Server response, main resource discovery and priority, transfer time, and rendering delay. |
| INP | Input delay, handler processing, and delay before presenting the next frame. |
| CLS | Layout shifts during loading and interaction, including media without dimensions, fonts, and inserted content. |

## 2. Fix and verify

- Use traces, network waterfalls, and bundle analysis to tie each proposal to a bottleneck. Prioritize by impact on the journey. Apply changes through the normal entry point and preserve accessibility, functionality, and cache behavior.
- Follow the evidence to reduce JavaScript and long tasks, discover critical resources earlier, optimize media, or reserve space for dynamic content. For images, serve modern formats with a fallback. Set responsive sizes through `srcset` and `sizes`, declare dimensions, lazy-load below-the-fold images, prioritize the LCP image, and compress for its intended use while preserving necessary detail. Check effects on other routes and devices.
- Repeat the baseline measurements under comparable conditions. Report before-and-after metrics, sample size, and variability. After authorized deployment, monitor field metrics over a sufficient window before claiming a real-user improvement.

## 3. Configure CI budgets

- Reuse the [automated testing](../automated-regression-testing/SKILL.md) infrastructure. Version routes, conditions, tools, repetition counts, and thresholds. Use size budgets for bundles and resources and stable lab metrics. Choose limits based on the baseline and project goals.
- Report application failures, unavailable runners, and insufficient samples separately. Verify a passing scenario and a scenario expected to fail before requiring the check. Connect it to [release review](../release-readiness-review/SKILL.md) where the project calls for it.
- Deliver prioritized findings, changes, before-and-after results, and CI configuration. Use `Severity | Source | Evidence | Applicability/Status | Recommended action` for findings. Report tests run and pending field or CI checks. In a partial installation, apply the equivalent minimum check for unavailable related skills and record any pending or out-of-scope work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the main image is the LCP element and appears late in the network waterfall, check when the browser discovers it. Adjust image delivery and repeat measurements. Check CLS, transfer size, and narrow-screen rendering before enforcing a CI limit.

## Related skills

- [react-nextjs-performance](../react-nextjs-performance/SKILL.md) for optimizing React and Next.js applications.
- [react-native-expo-performance](../react-native-expo-performance/SKILL.md) for optimizing React Native and Expo applications.
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md) for crawling and indexing.
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) for compute-intensive work with WebAssembly.
- [cross-browser-and-device-compatibility](../cross-browser-and-device-compatibility/SKILL.md) for polyfill cost and compatibility by environment.
- [image-production-and-editing](../image-production-and-editing/SKILL.md) for preparing images loaded by the page.
- [sustainable-software-and-carbon-aware-computing](../sustainable-software-and-carbon-aware-computing/SKILL.md) for reducing client resource size and energy use.

In a partial installation, apply the equivalent minimum checks and record any pending work.
