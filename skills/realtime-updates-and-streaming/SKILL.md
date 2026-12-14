---
name: realtime-updates-and-streaming
description: "Use when designing or implementing real-time application updates with WebSocket or Server-Sent Events. Use ao planejar, implementar ou revisar fluxos em tempo real com WebSocket ou SSE."
---

# Real-time updates with WebSocket and SSE

## Part 1 — Reading and planning

1. Review application flows, event sources, permissions, and deployment topology. Identify one-way updates suitable for SSE and bidirectional interactions that require WebSocket.
2. Define the event contract, ordering key, scope of each channel, and retention policy. Identify which events require resumption and which can be recovered by fetching current state.
3. Map authentication, session renewal, and access revocation. Size connection capacity, message sizes, and buffers, and define behavior for slow clients. Confirm persistent connection support in the runtime, load balancer, and proxy.
4. Deliver the assessment, acceptance criteria, and rollout plan. For audit requests, stop after the report.

## Part 2 — Implementation and testing

1. For SSE, send events in an HTTP response using the protocol format and configure the environment for incremental delivery. Use stable event IDs and accept the last received ID as a cursor when retention is available. Verify that the proxy streams the response without buffering it.
2. For WebSocket, authenticate the handshake, validate the origin for browser clients, and authorize each subscription or operation on the server. Validate message format and size. Define how to retry operations without applying the same effect twice.
3. For both transports, limit each connection to authorized resources. Revalidate access during the session or invalidate connections after revocation. Use heartbeats to detect dropped connections and configure closure and reconnection with backoff and jitter.
4. When resuming, coordinate the cursor with the initial state to avoid gaps between reading and subscribing. Deduplicate events by ID and fetch the full state when the cursor expires. Distribute events across instances for deployments with multiple replicas.
5. Bound buffers and define how slow clients recover state after events are dropped or connections close. Test normal delivery, disconnects, resumption, duplicate or out-of-order events, expired cursors, instance changes, and access revocation.
6. Deliver changes, test evidence, and metrics for active connections, reconnections, delivery lag, and dropped events.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For real-time notifications, choose SSE when updates flow only from the server. Reconnect using the last event ID, limit connections per user, and test network loss.

## Related skills

- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) for rate limits and overload control.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for retries and state recovery.
- [game-development](../game-development/SKILL.md) for multiplayer games and real-time interactions.
- [real-time-collaborative-editing](../real-time-collaborative-editing/SKILL.md) for concurrent editing semantics over this transport.
- [webrtc-and-video-calls](../webrtc-and-video-calls/SKILL.md) for audio and video calls between participants.

In a partial installation, apply the equivalent minimum checks and record any pending work.
