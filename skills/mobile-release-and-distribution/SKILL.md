---
name: mobile-release-and-distribution
description: "Use when planning, signing, building, or distributing Android and iOS test releases through Google Play testing tracks or TestFlight. Use ao preparar builds móveis assinados e distribuí-los para testadores."
---

# Mobile app builds, signing, and distribution

## Part 1 — Reading and planning

1. Review the build profiles and pipeline. Identify Android and iOS variants, application IDs, bundle identifiers, environments, and the sources of version and build numbers.
2. Inventory certificates, provisioning profiles, the Android upload key, and publishing credentials by secure reference. Confirm validity, ownership, scopes, and compatibility with the app and distribution channel. Record only necessary metadata.
3. Define tester groups and tracks, acceptance criteria, and applicable review steps. Plan how to resume partial submissions and check whether a build already reached its destination. For audit requests, deliver the plan and stop.

## Part 2 — Implementation and testing

1. Reuse the project's workflow, such as EAS, Fastlane, Gradle, or Xcode. Build from an identifiable revision and choose build numbers compatible with each store's history. Keep the commit, environment, version, and artifact traceable.
2. Inject credentials through the CI secret store. Verify signing, package identity, version, and environment settings before uploading. On Google Play, check the upload key and Play App Signing status when applicable. On iOS, check the team, provisioning profile, and entitlements.
3. Use a dry run or local validation where available. For authorized uploads, select the app and the TestFlight group or Google Play testing track explicitly. On retries, check remote status before repeating an upload or assigning a new build number.
4. Monitor store processing and confirm availability in the selected group or track. Record upload, processing, review, and distribution separately. Verify installation and a basic user journey with a test account when available.
5. Deliver configuration, commands, build identifiers, and evidence for each platform. Record pending checks and how to stop distribution of a test build if needed.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To deliver a release to testers, generate a signed build for each platform, distribute it through a Google Play testing track or TestFlight, and confirm installation on a physical device.

## Reference and related skills

- [Vercel Agent Skills — Deploy to Vercel](https://github.com/vercel-labs/agent-skills/tree/main/skills/deploy-to-vercel) for verifying delivery targets and outcomes, adapted here for TestFlight and Google Play.
- [mobile-end-to-end-testing](../mobile-end-to-end-testing/SKILL.md) to verify user journeys on an installable build.
- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) for managing signing and upload credentials.

In a partial installation, apply the equivalent minimum checks and record any pending work.
