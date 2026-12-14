---
name: grpc-and-protobuf-development
description: "Use when building gRPC services and clients with Protocol Buffers, generating stubs from .proto files, handling unary RPCs or bidirectional streams, deadlines and cancellation. Use para desenvolver microsserviços gRPC com Protobuf, gerar clientes e servidores, implementar streaming e propagar prazos e cancelamentos."
---

# gRPC and Protocol Buffers development

## Part 1 — Reading and planning

1. Inventory service definitions, packages, callers, generated bindings, runtime versions and build commands. Check HTTP/2 support and timeouts along the actual proxy and load balancer path.
2. For each operation choose unary, server streaming, client streaming or bidirectional streaming based on the direction and lifetime of messages. Define ordering within each direction, request and response limits, cancellation, retry safety and completion semantics.
3. Identify the trust boundary, required identity, method and resource permissions, and permitted metadata. In read-only mode deliver the RPC matrix and findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and stop before regeneration.

## Part 2 — Implementation and validation

1. Define messages in the project's versioned package. Use stable field numbers, explicit presence when absence differs from a default, and an unspecified zero value for new proto3 enums. Reserve retired names and numbers. For published contracts use [API contract compatibility](../api-contract-compatibility/SKILL.md).
2. Pin the compiler and language plugins, regenerate with the project build or Buf, and compile the generated clients and servers. Implement handlers behind the generated interfaces. Reuse channels and configure transport credentials, authentication interceptors and per-resource authorization.
3. Set client deadlines and propagate remaining time and cancellation downstream. Map domain errors to canonical gRPC status codes with sanitized details. Bound retries by time and attempts, and require idempotency or deduplication for replayable writes. Reconcile uncertain outcomes after a timeout.
4. Bound queues and message sizes. Respect flow control, allow independent reads and writes for duplex calls, and handle half-close, disconnect and graceful shutdown. Specify resumption and duplicate handling when streams reconnect.
5. Test generated clients against a real test server through the intended transport. Cover valid calls, invalid inputs, denied access, expired deadlines, cancellation, slow readers, interrupted streams and resource cleanup. Verify final status and trailers as well as message contents.

## Deliverables

Deliver definitions, generation commands, client and server changes, test evidence and pending checks by runtime. In a partial installation compare with the published descriptors and test mixed client and server versions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a server-streaming order tracker, authorize the order before subscribing. Send numbered events through a bounded queue. Cancel from a slow client and verify the subscription is released. Reconnect from the last acknowledged sequence and check that the client applies each update once.
