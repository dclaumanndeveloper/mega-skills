---
name: package-registry-development
description: "Use when building public or private package registry servers with immutable releases, signed publication and organization access controls. Use para criar servidores de registro de pacotes públicos e privados com publicação assinada, busca e isolamento por organização."
---

# Package registry development

## Part 1 — Analysis and planning

1. Identify client protocols, package format, namespace ownership, expected traffic and limits. Specify metadata, download, search, publication and withdrawal contracts.
2. Model organizations, publishers, readers, immutable versions and audit events. Map tokens and trusted signing keys to each tenant. Define rotation, revocation and historical verification.
3. Choose local or S3 storage. Plan content digests, metadata transactions, orphan cleanup and recovery from interrupted uploads.
4. Set availability, replication lag and recovery targets. Define cache keys by tenant, visibility and version. Protect private metadata from shared caches.

In **read-only mode**, preserve registries and credentials and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Enforce TLS, least privilege, request limits and domain separation. Authorize every route before metadata lookup. Keep credentials out of URLs, logs and error messages.
2. Validate names, versions, dependencies, digest and publisher signature. Store immutable content, enforce a unique tenant/name/version key and commit publication and audit together.
3. Implement indexed search and downloads scoped to authorized tenants. Verify stored data before serving it. Publish cache invalidations after commit and replicate only complete releases.
4. Test concurrent publication, duplicates, tampering, cross-tenant access and denied writes. Use the target client for install, upgrade and offline restore. Exercise failover and backup restoration where available.
5. Deliver a deployment plan with separate production credentials, monitoring and rollback. Do not expose the local demo publicly.

## Executable reference

Install the sibling package manager, incremental compilation and compiler skills. In `scripts/` with Python 3.12 and OpenSSL 3 run `python -m pip install -r requirements.txt` and `python -B test_registry.py`. The test creates temporary TLS material, keys, policies and a SQLite database.
Run `python registry.py db.sqlite policies.json cert.pem key.pem` on 127.0.0.1:8443. Map each organization to public (boolean), reader and writer (SHA-256 hex digests of distinct random bearer tokens), and key (raw Ed25519 public key in hex).
POST /ORG/packages with a writer bearer token and X-Signature containing the hex Ed25519 signature of canonical(doc). The JSON document contains org, name, version, source and deps. GET /ORG/index returns the manager index including sources. GET /ORG/search/PREFIX filters names.
This single-node example limits uploads to 16 KiB and indexes to 1 MiB. It uses one signing key per organization, disables HTTP caching and has no replication or S3 adapter.

## Delivery

Deliver the API contract, storage and access policies, audit evidence, integration tests and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the three dependencies or adapt the client interface. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Publish base 1.0.0 and answer 1.0.0 in a private organization. Install answer, publish base 1.1.0 and update. Confirm the value changes from 40 to 42 and a duplicate publication returns HTTP 409.

## Related skills

- [package-manager-development](../package-manager-development/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
