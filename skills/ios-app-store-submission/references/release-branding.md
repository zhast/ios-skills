# Release branding: verify the actual artifact

An approved icon study, a screenshot, a matching `CFBundleIconName`, and an existing `Assets.car` do **not** prove the right icon ships. A target may still compile the old icon while every in-app screen and listing title shows new branding.

## Mandatory release gate

1. Record the intended app and App Store app ID, final display name in each localization, version/build, selected icon design and appearance variants, and current approved screenshot checksums in each locale/device set. Keep all private evidence outside public skill packages. Keep design approval separate from candidate inspection.
2. Build the real Release device target/archive. Inspect **that artifact** and the distribution export (where accessible), not the source artwork or a Debug build. Validate host and extension identity/signing separately. Open the actual bundled fallback PNGs, inspect the compiled asset metadata, and compare the app's native installed home-screen icon with approved artwork using supported appearance variants. Use an actual installable build or prove that a simulator artifact contains the same current icon; a simulator cannot certify a differently compiled distribution archive. If native appearance paths cannot be inspected, report the missing check and hold the release.
3. Confirm the 1024-pixel store icon and rendered default/dark/tinted appearances where supported, as well as small-size legibility and legacy fallback(s). Compare against the art direction, not just file existence. Inspect localized display names and current branding in screenshots. Record genuine review evidence, reviewed artwork fingerprint and exact compiled-artifact fingerprint. Never copy the current fingerprint into an approval just to make the gate pass.
4. Use a real App Store Connect readback for the intended app/version/build and localized titles, current screenshot sets (locale, display target, ordered source checksum), and verify they match the separately approved package. If a store screenshot or its checksum cannot be read back, mark the automated portion unverified; the release is not fully gated. Recheck build processing, selected build and manual release control just before submission. For TestFlight-only uploads, archive branding is mandatory; the public-listing gate may be inapplicable rather than falsely passed.
5. A wrong/missing icon, stale title, wrong version/build or screenshot mismatch blocks upload/submission. Keep the frozen review build untouched if already submitted, recommend a hold, and prepare a corrected candidate separately.

## Reproducible exact-artifact check

`verify_release_branding.py` (Python 3.9+, macOS with Xcode/`xcrun assetutil`) is a read-only helper. It resolves the host app from an Xcode archive or accepts the exact device `.app`. It reads compiled plist identity, localized names, primary/alternate icon declarations, actual catalog rendition metadata, and SHA-256 of the entire compiled catalog and declared loose fallback PNGs. It intentionally fails on unsupported/missing output and simulator builds. Icon Composer and static asset-catalog renditions may differ across toolchains; this helper reads the `Icon Image` form observed in the installed Xcode. Treat unknown forms as a missing check, not a reason to skip the gate.

```sh
python3 scripts/verify_release_branding.py inspect --app "$ARCHIVE" > actual.json
# No approval is created by inspect.
python3 scripts/verify_release_branding.py verify --app "$ARCHIVE" \
  --approval approved.json --artwork "$APPROVED_ART" --compiled-review "$REVIEW_EVIDENCE"

# After selecting an actual processed build and preparing the authorized listing:
python3 scripts/verify_release_branding.py verify --app "$ARCHIVE" \
  --approval approved.json --artwork "$APPROVED_ART" --compiled-review "$REVIEW_EVIDENCE" \
  --listing actual-store-readback.json --require-listing
```

Run from this skill's directory or use the installed script's actual path. Use a trusted independently recorded approval manifest, not an auto-refreshed baseline from the candidate. The following schema is a shape example, not valid approval or a real app:

```json
{
  "schema": 1,
  "review": {
    "approved": false,
    "reviewer": "",
    "reviewed_at": "",
    "approved_artwork_sha256": "",
    "compiled_review_sha256": ""
  },
  "expected_artifact": null,
  "expected_listing": null
}
```

Fill `expected_artifact` with the exact `inspect` output only **after** a real visual and identity comparison with independently approved artwork; `artwork` and `compiled-review` file hashes bind the separately retained evidence bytes. Keep the evidence for all supported appearances together (e.g. an actual compiled contact sheet or reviewed evidence PDF; the script checks hashes, not visual content, authenticity or semantic similarity). The reviewer's identity/time are accountable recording, not cryptographic authorization. Protect the approval manifest against arbitrary edits. A same-name replacement of the bundled catalog, rendition digest, fallback image or localized name fails regardless of whether the target setting stayed unchanged. An asset-catalog rebuild, toolchain change, export/thinning, new version or even an unrelated catalog change can intentionally require fresh verification of the exact new artifact. Don't carry the old approval forward blindly.

Normalize the live, authorized store readback and the separately approved expected listing to the same form, for example (fictional data):

```json
{
  "app_id": "123456789",
  "bundle_id": "org.example.app",
  "version": "1.0",
  "build": "9",
  "build_id": "actual-processed-build-record-id",
  "localized_titles": {"en-US": "Example"},
  "screenshot_sets": {"en-US/iPhone-display-target": ["aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"]}
}
```

Use exact source-checksum strings provided by the actual screenshot asset records, not a placeholder, derived thumbnail or CDN-transformed file; prepare the expected checksum by the verified matching algorithm. Preserve ordering, every supported locale/device set, and actual selected processed build ID. Do not claim store-side verification from this local JSON alone: the helper compares caller-provided data, does not fetch Apple metadata or verify signatures, provenance, visual semantics, screenshot sizes, rights, or physical-device behavior. The project's release operator must obtain live readback from a trusted authenticated route, preserve its evidence, and apply the normal review and signing checks.

Offline regression fixtures in `tests/test_release_branding.py` demonstrate that a same-named old compiled icon, changed catalog or fallback, stale names, wrong build, wrong screenshot order, pending approval, and missing review evidence all fail. They exercise fake catalog metadata, not actual icon pixels; an actual release inspection is required in addition.
