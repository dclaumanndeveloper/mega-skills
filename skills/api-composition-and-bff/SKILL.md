---
name: api-composition-and-bff
description: "Use when web or mobile needs a Backend for Frontend or request-time API composition from several services. Use quando uma jornada exige composição de APIs por canal e respostas parciais sob falha."
---

# API composition per channel

## Part 1 — Reading and diagnosis

1. Choose a journey and map the current calls per channel, who supplies each field and which dependencies can run in parallel. Identify repeated calls, sequential chains and differences between web and mobile. Measure latency, volume and error rate on the reference flow.
2. Define the response contract. Classify fields as required, optional or conditioned on authorization. Document how to tell missing, unavailable, stale or not-permitted data apart, avoiding revealing the existence of protected resources. Agree with the client how each state will be displayed.
3. Define the end-to-end time budget and the per-dependency limits. Record the behavior on failure and when to use authorized cache. Delimit what belongs to channel adaptation and what stays in the domain services. Use `read-models-and-projections` if the journey needs a materialized view. In read-only mode, deliver the diagnosis and the proposal.

## Part 2 — Implementation and validation

1. Implement the BFF or composition endpoint using the existing clients. Query only the data needed. Run independent calls with bounded concurrency and propagate the remaining deadline and cancellation. When calls are retried, restrict it to safe operations within the budget. For global overload limits, use `rate-limiting-and-backpressure`.
2. Preserve identity and scope with the application's trusted mechanisms. Propagate credentials with minimal scope and keep resource authorization in the responsible service. If you use a private cache, include account, organization and permission context in the key and validate access on reuse. Keep private data out of the shared cache.
3. For an optional dependency, return the available part and signal the absence per the contract. When a required dependency fails, return the error defined for the journey. For example, the product page can open without recommendations, but a checkout requires a valid price. Avoid using empty or stale values in a way that makes them look like valid responses.
4. Test the real path on web and mobile where applicable. Cover a complete response, an optional timeout, a required failure, cancellation, cross-account access and permission changes during the cache's validity. Verify call count, tail latency, partial success and load on the origin service. Use `api-contract-compatibility` to validate existing clients.

Deliver the call map, the per-channel contract, the failure matrix, the implementation or proposal and the results compared with the baseline.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For the app's home screen, which today makes five sequential calls, create a BFF that calls profile, orders and recommendations in parallel with an 800 ms budget, returns the screen without the recommendations if that service fails and marks the field as unavailable instead of omitting it.
