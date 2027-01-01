---
name: ios-testflight-release
description: Prepare, verify and upload a precise iOS candidate using the project's established signing and build-number workflow.
license: MIT
---

# TestFlight and signing

Treat a release as a specific app, commit, version, build and audience, not just a successful upload command.

## Before packaging
- Read the repo's existing release instructions and inspect actual project/workspace, schemes, team, bundle ID, app extensions and deployment target. Confirm intended commit/branch and dirty work; preserve other work. Resolve conflicts deliberately. Do not turn every project into one signing scheme.
- Inspect live App Store Connect build numbers for the exact app/version, including Xcode Cloud builds. Choose the next valid number and prefer the established automated path; avoid duplicate uploads or unnecessary build-number bumps.
- Run the targeted and release suites on the candidate. Build the device configuration and extension targets, compare Debug/Release behavior and entitlements, and verify test hooks/mock credentials cannot ship.
- Audit actual embedded privacy manifests and required reason API use (host and linked SDKs/extensions as applicable), not just the project copy. Confirm the release candidate's export-compliance declaration.
- Verify app registration and provisioning for the correct team, distribution identity and entitlements. Use authorized cloud-managed signing or existing local credentials. Never reset unknown keychains, expose keys, revoke signing certificates or alter unrelated apps to make one archive succeed.

## Package and verify
Example skeleton, **adapt to project settings and current Xcode**:
```sh
xcodebuild archive -project "$PROJECT" -scheme "$SCHEME" \
  -configuration Release -destination 'generic/platform=iOS' \
  -archivePath "$ARCHIVE_PATH"
xcodebuild -exportArchive -archivePath "$ARCHIVE_PATH" \
  -exportPath "$EXPORT_DIR" -exportOptionsPlist "$EXPORT_OPTIONS"
```
Use the workspace flag instead if applicable. Inspect the signed app, Info.plist version/bundle, each embedded extension, entitlement and provisioning profile. Require the `ios-app-store-submission` exact-artifact branding gate: compare compiled icon artwork, native appearances/fallbacks and localized display names to independent approval on the exact packaged candidate, not merely a source asset name. Confirm intended distribution method and no personal data, debug assets or test backdoors. Save artifact checksum and commit reference. Keep credentials outside repo and logs. Do not upload on an archive-only request.

## Upload and distribute
Use supported tooling (Xcode, Transporter, established CI, or authorized API workflow). For an established non-interactive workflow, [see authentication, readback and artifact checking](references/noninteractive-release.md). API keys and `-allowProvisioningUpdates` are separate, credentialed operations, not generic workarounds. Upload only the requested candidate and verify it reaches valid/processed status in the correct app record. Internal testing, external beta review, invitations, public TestFlight links and public App Store submissions are distinct actions. Choose the requested group, scope and exact build; keep unrelated groups unchanged. External invitations may wait for beta review. Confirm status and delivery, never infer success from a request being accepted.

Report commit, version/build, processed state, distribution group, tests and remaining real-device QA. For repeated reviews, do not create duplicate submissions or invites.

References: [upload builds](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/), [TestFlight overview](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/), [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi).
