---
name: ios-minimal-ui
description: Simplify copy and visual hierarchy in native iOS flows, including details, empty and error states, without hiding consequential information or breaking accessibility.
license: MIT
---

# Minimal UI that remains honest

Reduce what the user must read before acting, not their ability to understand the action. Preserve the same feature and state semantics.

## Audit each visible element

For every label, paragraph, chip, icon, card and action, decide:

- **Keep:** the information needed to orient, interpret the primary data, make a decision, give meaningful consent, recover from failure, or perform the primary action.
- **Compress:** merge redundant labels or show a short, accurate status with a meaningful visual and accessible text.
- **Disclose:** let a useful map, chart or metric lead; put methodology, exact counts, timestamps, advanced settings and secondary explanations behind a clearly labeled affordance or in details.
- **Remove:** duplicate headings, instruction paragraphs repeating a visible control, filler reassurance, generic category tags, decorative information buttons without useful information, and empty containers that preserve a nonexistent state.

Keep necessary context visible when moving secondary explanations into a sheet; fewer words should not mean an isolated screen with a floating label. Put a confirmation-specific consequence near the actual confirmation, not on an unrelated screen. Never hide subscription prices/trial terms, actual data sharing or recipients, non-obvious location/health consequences, irreversible actions, a limitation that affects a decision, or necessary safety and accessibility information just to achieve a word count.

## State is the design

Use one hierarchy across populated, incomplete, paused, unavailable, loading, denied, empty and error states. Keep real available metrics actionable. If no reading exists, never present zero or infer a target; state the absence briefly, hide meaningless charts, and retain the useful route/time or other real data. A demo or a partial result must be unmistakably different from a real complete result.

Distinguish pending local changes, verified saved data, export success, and actual failure. Never say “saved,” “sent,” “connected,” or “shared” until the corresponding operation succeeds. A short actionable recovery state (“Couldn't save. Retry”) is better than a reassuring falsehood. Destructive actions, consent and external sends should stay clear, deliberate and reversible where possible; cancellation/skip must remain available.

Use `ContentUnavailableView` (iOS 17+) for genuinely unavailable whole-screen content, with a useful recovery action when applicable. For a partially available recap, preserve the primary measured content and conditionally replace only the absent portion; a large system empty view is not necessarily appropriate. `LabeledContent` (iOS 16+) and `Label` communicate real label/value or icon/label relationships. Preserve native Button semantics instead of attaching `onTapGesture` to pretend controls.

Pair unfamiliar pictograms with short labels; common established controls may use a symbol with an accessibility label. Don't remove labels solely because they are accessible to VoiceOver: sighted users also need to know what an ambiguous icon does.

## Visual exercise

[Examples of compression with preserved meaning](references/state-and-copy-examples.md). Review the actual screens at normal and large text, not just the happy path; test the real disclosure, consent/revocation, save failure, retry, and dismissal. Record the text removed, any details relocated, and behavior preserved. Compare the normal state and missing/error variants together.

Prefer everyday action labels (“Share file,” “Try again,” “Done”) and make destinations clear. If the app can export a file but cannot directly post to a third-party service, label the real action and make any manual import instructions available on request.

References: [Apple writing](https://developer.apple.com/design/human-interface-guidelines/writing), [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [privacy](https://developer.apple.com/design/human-interface-guidelines/privacy).
