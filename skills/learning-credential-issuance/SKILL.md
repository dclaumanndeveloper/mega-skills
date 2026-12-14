---
name: learning-credential-issuance
description: "Use when a course needs certificates or verifiable learning credentials, including LMS issuance, QR verification, corrections, reissuance, or revocation. Use ao emitir ou verificar credenciais de aprendizagem."
---

# Digital certificates and verifiable credentials

## Part 1 — Reading and planning

1. Identify the issuer, correction approver, and authoritative source for enrollment, completion, and passing status. Define eligibility by course offering and edition, including attendance or grade requirements, exemptions, retakes, and later corrections.
2. Choose native LMS issuance or integration. For verifiable PDFs, define the official page that reports the record, issuer, course, date, and status. If portability or cryptographic verification is required, confirm the recipient's accepted standard, such as Open Badges 3.0, and document verification of proof, issuer, and status. Point the QR code at official verification and establish provenance through that verification.
3. Define certificate and public fields, permissions, and retention. Use an opaque, hard-to-guess URL identifier. Exclude CPF, email, enrollment identifiers, and grades from public URLs and lookups. Show only authorized fields needed for verification. Use controlled access or holder-authorized sharing for restricted identity checks.
4. Define lifecycle states and audit history. Cover pending, active, replaced, revoked, and expired when applicable. Specify how spelling corrections are handled and who approves reissue after revocation.

## Part 2 — Implementation and validation

1. Configure the template, verification link or QR, and LMS trigger. Confirm eligibility at the authoritative source. Use a stable initial issuance key per learner, offering, and credential type with a uniqueness constraint. Use a distinct, retry-stable operation ID for replacement and retain the link to the original.
2. After a provider timeout, look up the operation before resubmitting. Keep uncertain issuance pending reconciliation and route unverifiable outcomes to manual resolution. Check current state on duplicate or out-of-order events and preserve revocation until an authorized reissue. Audit issuance, corrections, and revocations with actor, time, and reference while minimizing personal data.
3. Verify corrected names against an authorized source. Activate the new certificate and retire the old one in one registry transition without disclosing the former name publicly. Verify that revocation reaches public lookups and caches. If verification is unavailable, report status as unconfirmed.
4. Test synthetic enrollments for eligibility, duplicates, ordering, timeout after successful issuance, corrections, reissue, and revocation. Scan a generated QR and check altered, replaced, and revoked links. For signed credentials, verify integrity and key rotation according to the standard.

Deliver eligibility rules, issuance configuration, certificate template, verification workflow, and test results. Mark checks requiring unavailable LMS or provider access as pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For completion certificates, issue a verifiable ID and QR code, provide authenticity checks, and document correction, reissuance, and revocation.
