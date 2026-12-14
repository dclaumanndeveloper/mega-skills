---
name: cache-strategy-and-invalidation
description: Use when auditing, designing, implementing, or testing browser, CDN, or backend caching and invalidation. Use também para auditar, projetar ou implementar cache e invalidação no navegador, CDN ou backend.
---

# Cache strategy and invalidation

Audit the current behavior and implement the strategy within the requested scope. Preserve the correctness of responses and data isolation.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Audit and recommend

- Identify the data origin, cache layers, consumers, authorization rules and write operations. Record the keys, TTLs, headers and the behavior observed per layer.
- Measure latency on cold and warm caches, hit rate, errors, load on the origin and cost. Identify which responses can be shared and how much staleness is acceptable per operation.
- Propose the layer, key, expiry policy and invalidation mechanism. Record the expected impacts, the failure conditions and how to revert the configuration.

## 2. Implement

- Reuse the project's tools. In the browser and the CDN, configure the HTTP directives, validators and variation dimensions the provider actually honors. Use `private` to prevent storage in shared caches and `no-store` when the response must not be stored. Check proxy rules, authenticated responses and cookies.
- In the backend, include in the key all the dimensions that change the response, such as tenant, normalized parameters, language and version. Apply authorization in the read flow. If isolation cannot be demonstrated, keep the response out of the shared cache.
- Invalidate after the write is confirmed and handle redelivery, delays and concurrent reads that could repopulate an old value. Use versioned keys or equivalent protection when consistency requires it. Define the TTL as an additional bound on staleness. Test partial failures and resumption of the invalidation.
- Limit concurrent recomputation and protect the origin during cache failures. Serve stale content only for operations where that is acceptable. Plan the rollback while preserving capacity on the origin.

## 3. Test and deliver

- Verify miss, hit, expiry, a change at the origin and convergence in each layer. Test with different users or tenants, with the cache warmed by the first identity and subsequent requests from the others. Use test data and check the CDN's real state when there is access.
- Test concurrent writes, delay or loss of invalidation and cache unavailability. Compare the same load before and after, including p95, hit rate, load on the origin and the invalidation's propagation time.
- Deliver the diagnosis, strategy, changes, rollback procedure and pending items per environment, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Run production purges within the authorized scope and record the targets.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When updating a price, confirm the write and invalidate the product and the affected listings. Verify the displayed price with a warm cache and test the failure of an invalidation. When the price depends on the account, check isolation between accounts and validate the final value on the server before completing the order.

## Related skills

- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) to sync data for offline use.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
