---
name: docker-compose-performance
description: "Use when measuring, monitoring, or improving Docker containers, Dockerfiles, or Docker Compose workloads in development or production (e.g. slow or memory-hungry containers, huge Docker images, Dockerfile optimization, multi-stage builds, slow image builds and build cache, Compose on WSL, multi-platform BuildKit cache invalidation). Use também para auditar, medir e otimizar desempenho de Docker, Dockerfiles e Docker Compose (p. ex.: contêineres lentos ou que estouram a memória, imagem Docker enorme, otimizar Dockerfile, build multi-stage, build de imagem lento e cache de build, Compose no WSL, invalidação de cache do BuildKit por arquitetura)."
---

# Docker and Docker Compose performance

Diagnose bottlenecks under representative load, make the smallest change supported by evidence, and measure its effect. Cover on-demand inspection and continuous monitoring as appropriate.

**Execution mode.** For reviews and audits, stay in read-only mode and deliver an assessment and prioritized plan. Change files, CI, deployments, or the environment only when implementation is explicitly authorized.

## 1. Confirm the environment and measure

- Confirm the Docker context, project, services, profiles, overrides, Engine and Compose versions, and host or VM limits. Verify effective configuration with the deployment's actual files and profiles. Use `docker compose config --quiet` for validation and targeted queries to inspect values. Protect sensitive variables, credentials, and logs.
- Inspect `docker compose ps --all`, `docker compose stats`, logs, and available events. Use targeted inspection and available cgroup and host metrics to verify effective limits, restarts, and OOM state. Exit code 137 alone is insufficient to establish an OOM.
- Record workload, duration, concurrency, data volume, and cache state. Compare latency percentiles, throughput, and errors against CPU, throttling, memory, OOM, I/O, networking, and dependency usage. In production use existing telemetry or authorized load tests. Document differences between development, WSL, and production.

## 2. Apply and validate improvements

| Evidence | Action |
| --- | --- |
| CPU throttling or saturation | Adjust concurrency, the application bottleneck, or limits based on host capacity. |
| Memory pressure or OOM | Investigate process memory, cache, effective limits, and host pressure before resizing. |
| Slow I/O or bind mount | Verify filesystem, latency, and I/O volume. On WSL, test moving code used by Linux tools to the Linux filesystem. Preserve persistent data when changing mounts. |
| Slow build or large image | Measure cold and warm builds. Review context and `.dockerignore`, order steps to reuse cache, and use build stages as appropriate. Verify final image size and behavior. |

- Change the Dockerfile, Compose files, or application configuration based on the findings. Use settings supported by the deployment mode and version and verify them in the running container. Preserve volumes, permissions, health checks, and service contracts. Plan staged rollout and rollback for changes that recreate production containers.
- Repeat under comparable conditions. Check latency, throughput, errors, and effects on dependencies. Record the result and roll back a regression when safe.

### Image build: multi-stage, cache, and size

- Measure first: record cold and warm build times, final size, and layer sizes (`docker history` or an image analysis tool) and the build context size. Keep the baseline to compare.
- Build in stages: compile, install build tools, and run tests in a builder stage, then copy only the artifacts into a minimal runtime stage. Choose the base image by need (a slim or distroless image where the application allows it) and pin it by version or digest.
- Order instructions from least to most frequently changed: copy dependency manifests and install dependencies before copying the source, so edits to code do not invalidate the dependency layer. Use BuildKit cache mounts for package managers and combine related commands to clean caches in the same layer that created them.
- Keep the context small with `.dockerignore` (version control data, dependencies installed on the host, build output, local secrets). Never put secrets in build arguments, environment variables, or layers; use BuildKit secret mounts.
- In CI, reuse the cache across runs with a registry or CI cache backend, and build for the target platform. Run the container as a non-root user in the runtime stage, following [container-runtime-hardening](../container-runtime-hardening/SKILL.md).
- Verify the image still starts, passes its health check, and contains what the application needs (certificates, timezone data, shared libraries). Record before-and-after size and build time.

### Container image optimization by platform

- **Review.** Inventory build targets, Dockerfile stages, base digests, lockfiles, BuildKit version, cache sources and required platforms. Use existing build logs in read-only mode. Distinguish native from emulated runs and compressed layer sizes in each platform manifest from unpacked local size. Count shared blobs once when estimating transfer for a given registry or client.
- **Trace cache invalidation.** In a disposable builder, compare a cold build, an unchanged rebuild, a source-only edit and a dependency change. Use BuildKit plain progress logs to locate the first unexpected miss. A fresh builder without imported caches also isolates cache mounts. Preserve shared builders and caches. Check that source edits reuse dependency installation and lockfile changes refresh it.
- **Tune and verify.** Restrict each stage's inputs to the files it consumes. Scope external cache writes by target, platform and trust level. Keep untrusted jobs from replacing release caches. Check the output manifest and runtime dependencies for each target, especially native modules and shared libraries. Run the packaged image without development bind mounts and exercise a representative request and graceful shutdown.
- **Prevent regressions.** Record the revision, platform, builder, cache state, transferred bytes, build duration and smoke-test outcome before and after. Compare repeated trials under equivalent conditions. Use agreed per-platform budgets in CI, report unavailable platforms explicitly and revert changes that break runtime behavior.

## 3. Monitor continuously

- Reuse project observability. Collect service availability, latency, errors, and throughput, plus infrastructure saturation, throttling, OOM events, restarts, and disk space. Correlate database or queue metrics when relevant.
- Define dashboard and alert windows, severity, and routing under existing policy. Base thresholds on service objectives or the measured baseline. Verify alert delivery through authorized test routes. Restrict access to metrics and the Docker daemon.
- Deliver changes, before-and-after comparison, alert criteria, rollback procedure, and pending checks by environment. Report findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a slow API with past OOM events, correlate errors and latency with memory events, throttling, and host capacity before changing limits. If a Windows bind mount raises WSL latency, measure the local change and verify production storage separately. For a 1.4 GB image that rebuilds from scratch on every commit, move build tools into a builder stage, copy dependency manifests before the source, and compare size and build time before and after.

## Related skills

- [container-runtime-hardening](../container-runtime-hardening/SKILL.md) for runtime permissions, mounts, and non-root execution.
- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) for provenance and inventory of built images.

In a partial installation, apply the equivalent minimum checks and record any pending work.
