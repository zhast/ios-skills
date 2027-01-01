# Release automation with exact authorization

Prefer the existing signed/archive workflow. Use installed Xcode's help and the project's established export options; confirm app/team, version/build, target, distribution method and signed artifact before upload.

```sh
# Inspect only; no credential access or developer-account mutation.
xcodebuild -version
xcodebuild -help
# A built artifact, not an entire source tree:
plutil -p "$APP_PATH/Info.plist"
find "$APP_PATH" -name PrivacyInfo.xcprivacy -print
codesign -d --entitlements :- "$APP_PATH"
shasum -a 256 "$IPA_PATH"
```

Inspect matching embedded extension bundle IDs/versions, entitlements and signatures separately; inspect manifests for actual applicable targets/SDKs. A SHA proves identity, not validity or review acceptance.

## Authentication is not blanket signing permission

For an established API-key-authenticated Xcode workflow with specific authorization, the currently documented Xcode options are:

```sh
# Illustrative authorized archive command. Paths/IDs are placeholders, not secrets.
xcodebuild archive -project "$PROJECT" -scheme "$SCHEME" \
  -configuration Release -destination 'generic/platform=iOS' \
  -archivePath "$ARCHIVE_PATH" \
  -authenticationKeyPath "$AUTH_KEY_PATH" \
  -authenticationKeyID "$KEY_ID" -authenticationKeyIssuerID "$ISSUER_ID"
```

Check installed help for availability, and use a workspace instead of a project when appropriate. `-allowProvisioningUpdates` can create/update app IDs, profiles and certificates or download profiles depending on signing mode; add it **only** when that scope is authorized. Never guess credentials, disclose keys, reset a keychain, invalidate an unrelated certificate, or use an alternate authentication method to bypass a denied action. API keys are not signing private keys. An authorized App Store Connect API upload key can lack cloud-signing permission; verify whether an already authorized Xcode account for the correct team supports Apple’s cloud-managed export without API-key signing flags. Use the supported automatic export flow rather than forcing an inaccessible local distribution identity. Restore any temporarily scoped keychain lookup configuration and stop on genuine signing or authentication denial.

Use official App Store Connect API list/read operations for exact app/build/version/processing state when available. Xcode/Transporter and supported command-line upload tools such as `altool` vary with installed Xcode; consult Apple's current upload docs and the actual tool usage before issuing an authorized upload. Optional [App Store Connect CLI](https://github.com/RudrankRiyam/App-Store-Connect-CLI) is third-party: verify license, version and account-auth scope and do not install on the user's behalf without authorization. It is unnecessary if native or existing API workflows suffice.

Keep archive/export, upload, processing, external beta review, invitation, public link and App Review separate. Record built SHA/version and read back the remote build ID/status after upload, and verify audience/group if asked to distribute. A cloud export or validation can reserve an empty build-upload record. Before an authorized upload, reconcile the exact record ID, timestamp, file/transfer state and actual app build list; an empty reservation is not a completed upload, and an uncertain completed transfer must not be retried. Never rerun a possibly successful upload or submit an unrelated App Store release because a CLI supports it.

References: [Apple uploading builds](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/), [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi), [Xcode distribution](https://developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases/).
