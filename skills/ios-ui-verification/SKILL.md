---
name: ios-ui-verification
description: Validate real gestures, typography, snapshots, accessibility and empty/error states after SwiftUI or UIKit edits.
license: MIT
---

# Native UI verification

A successful build does not prove that an interface looks right or behaves correctly. Verify the smallest relevant change before broadening the suite.

- Find the intended project, scheme, build configuration and changed UI. Preserve an already working design system unless redesign is requested. Keep baseline screenshots and capture configuration under version control where appropriate.
- Seed deterministic synthetic states without live backend calls: populated, empty, loading, error, permission-denied and relevant edge cases. Use Debug-only test hooks and verify that normal launch works without them. Use a disposable simulator with separate data/DerivedData; do not reset production or personal records.
- Run focused unit/snapshot tests and XCUITests that interact with the **real buttons, scroll views, gestures, sheets and navigation**. Assert the visible result after each action. For a choice sheet, test the real Cancel, scrolling without unintended selection, and deliberate activation of the primary action; a screenshot of one list position is insufficient. For business-critical data, verify underlying state as well.
- For a system picker round trip, change a distinctive **unsaved** parent selection first; test both the custom chooser and native picker Cancel. Verify the same parent, exact draft, unchanged consent, enabled actions, and ability to reopen. Check persisted synthetic state separately: a matching file hash cannot prove the unsaved draft survived. When comparing parent frames, wait for the initiating control to release and for the same state to settle; pressed tint and transition frames are not lost state. Verify the relevant labels, selection and enabled actions rather than requiring byte equality.
- Capture actual rendered screenshots in light/dark and at standard and large Dynamic Type. Include a compact device. Check target spacing, text wrapping, numeric alignment, overlays, tap targets and safe areas. For a matched before/after, pin the same data (reopen the same stored synthetic record when possible), clock, locale, viewport and appearance. Verify the saved fixture is unchanged for a presentation-only edit. Verify actual rendered appearance rather than trusting a simulator configuration flag: sample a known theme-dependent surface in the native capture against calibrated light/dark controls and associate each image with its exact test/state. Reject a deliberate label swap as a negative control; a valid screenshot hash alone cannot prove the intended theme. Explain material intended changes; distinguish pre-existing redesigns from the change being evaluated. Never regenerate unrelated golden baselines just to make a test pass.
- For recurring limits or timestamped history, exercise actual foreground rollover and a relaunch, ambiguous repeated local times (including non-hour offset changes), and distinct records in the same displayed minute. Scope the clock/time zone to the test process or disposable simulator; check the selected identity and duration, not only a formatted time.
- Inspect snapshots at full size and as thumbnails. A pixel diff is a lead, not proof of a bug. Separate intentional design changes from regressions. Keep unexpected diffs and investigate.
- Use `try app.performAccessibilityAudit()` on supported XCUITest environments (iOS 17+) after reaching each meaningful screen/state. See [audit recipe](references/accessibility.md) for a real flow and handling issues. Inspect flagged controls at the recorded viewport; check actual tab order, labels, reachability, color-independent states and reduced motion. Use native `Button`/labels, accessible value text for metrics, and meaningful touch regions. Automated audits do not prove VoiceOver or device behavior.

Example command (replace selectors after discovering the project):
```sh
xcodebuild test -project "$PROJECT" -scheme "$SCHEME" \
  -destination "id=$SIMULATOR_ID" -derivedDataPath "$DERIVED_DATA" \
  -parallel-testing-enabled NO -only-testing:"$TEST_IDENTIFIER" \
  -resultBundlePath "$RESULT_BUNDLE"
```
Record candidate SHA, baseline, Xcode/runtime, fixture, device, test counts, screenshots/diffs and unresolved findings. Run a wider suite at consolidation/release, not every unrelated edit. Keep UI checks scoped and avoid background CI workloads unless requested.

References: [XCTest](https://developer.apple.com/documentation/xctest/), [Accessibility](https://developer.apple.com/accessibility/).
