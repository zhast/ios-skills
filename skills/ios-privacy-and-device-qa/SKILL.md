---
name: ios-privacy-and-device-qa
description: Validate permission-dependent and hardware workflows carefully, without accessing personal data or confusing simulated behavior with real evidence.
license: MIT
---

# Privacy and physical-device QA

Use for apps involving HealthKit, Screen Time, camera/photos, contacts, BLE or other sensitive permissions and real-device integration.

- Map actual data sources, read/write permissions, local storage, network destinations, SDKs, sharing, retention and deletion. Request only needed permissions at a justified point, with truthful purpose text. Denial, partial authorization and revocation must have a usable recovery path.
- For the release build, inspect bundled `PrivacyInfo.xcprivacy` and Xcode's generated privacy report, including applicable embedded extensions, frameworks and third-party SDKs. Required Reason API reasons must correspond to actual use; distinguish the manifest, App Store privacy details, permission purpose strings/entitlements and runtime behavior. See [Apple privacy manifests](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files), [TN3183](https://developer.apple.com/documentation/technotes/tn3183-adding-required-reason-api-entries-to-your-privacy-manifest), and [TN3181](https://developer.apple.com/documentation/technotes/tn3181-debugging-invalid-privacy-manifest).
- Keep demo/test fixtures isolated; do not store them as real user records or send real user data to external services. Never copy tokens, device identifiers, personal images, health data or account details into test logs, screenshots or public repos. Add data protection and backup exclusion when appropriate; verify what reset/deletion clears and what it cannot clear (such as a previously shared copy).
- On an isolated simulator, exercise deterministic tests for cancellation, repeated callbacks, stale events, timeout, disconnect, retries, app relaunch and incorrect permission states; guard against duplicate side effects. Simulator APIs may simulate state without exercising actual sensor or enforcement behavior. For an update with persisted state, seed the available predecessor and install the candidate over it without uninstalling; cold-launch normally, verify retained preferences/records and no unsolicited side effects. A simulator upgrade using fallback storage does not prove signed app-group or physical-device migration.
- For the release candidate, plan a safe, consented physical test on the intended device/OS and required accessory. Verify independent real-world state, not just an optimistic UI label or successful write request. Do not alter existing pairings/accounts or record sensitive data unnecessarily. For each feature, verify happy path, denied access, recovery, background/lock, interruptions and correct save/discard outcomes.
- If real-device testing is blocked, mark it *unverified* and identify the minimal action needed. Do not report a hardware pass from mocks. Record hardware/OS and outcome without sensitive raw readings. If Apple needs evidence, use an authorized real-device video, not a fabricated reconstruction.

Audit actual shipping app privacy labels, policy and entitlements. No public upload, external sync or test data transmission without the relevant authorization. References: [HealthKit](https://developer.apple.com/documentation/healthkit/), [App privacy details](https://developer.apple.com/app-store/app-privacy-details/), [App Review complete review](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/).
