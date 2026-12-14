---
name: react-nextjs-performance
description: "Use when auditing or improving React and Next.js performance, including App Router and Pages Router. Use ao medir e corrigir gargalos de desempenho em React e Next.js."
---

# React and Next.js performance

## Part 1 — Reading and diagnosis

1. Identify versions, critical routes, rendering model, and build tools. Determine whether each Next.js route uses App Router or Pages Router. Review data fetching, caching, and component loading.
2. Establish a production-build baseline with recorded route, data, device, network, and cache state. Use browser profiling, React Profiler, bundle analysis, and available telemetry. Distinguish lab measurements from field data.
3. Investigate waterfalls, JavaScript bytes per route, hydration cost, repeated renders, and long tasks. Tie each finding to evidence and choose the target metric, such as LCP, observed interaction latency, or transferred bytes.
4. Deliver the baseline, prioritized bottlenecks, and acceptance criteria. For audits, stop after diagnosis.

## Part 2 — Implementation and testing

1. In React without Next.js, remove redundant fetches, parallelize independent requests, review subscriptions and contexts causing re-renders, and defer code outside the initial journey. Memoize only where measurements support it.
2. In App Router, review server/client boundaries, streaming, and supported fetching and revalidation strategies. Keep personalized data out of shared caches and preserve interactions that require client code.
3. In Pages Router, choose server rendering, static generation, or client fetching based on freshness and personalization needs. Measure serialized props, page JavaScript, and global dependencies.
4. Compare old and candidate builds under the same conditions with enough runs to observe variation. Verify initial load, navigation, interactions, errors, loading states, and data isolation after cache changes.
5. Deliver changes, route-level results, reproduction commands, and unverified conditions. Define regression checks when CI integration is requested.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a Next.js page loads slowly, measure LCP and JavaScript size, move suitable fetching to the server, lazy-load heavy components, and verify improvement.

## Reference and related skills

- [Vercel Agent Skills — React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) for rendering and data fetching patterns. This skill adds router-specific assessment and reproducible comparisons.
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for performance metrics and CI budgets.
- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md) for query caching and loading states.

In a partial installation, apply the equivalent minimum checks and record any pending work.
