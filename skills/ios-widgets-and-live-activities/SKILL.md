---
name: ios-widgets-and-live-activities
description: Design, implement and test native Home and Lock Screen widgets and Live Activities, including public WidgetKit timelines, contextual appearances, interactive App Intents, shared mascot art and physical-device verification.
license: MIT
---

# Widgets and Live Activities

A widget is a system-managed glanceable surface, not an always-running copy of the app. Design for fresh, meaningful information and brief reactions even when the host app is closed.

## Choose the right surface

- **Home Screen widget:** a static snapshot with scheduled state changes, public time-based views, deep links and supported interactive buttons/toggles. For a character habitat, use a stable composition with distinct poses, expressions and backgrounds at meaningful times; let each state read without motion.
- **Lock Screen widget:** a concise glance with little space and possible monochrome treatment. Preserve the critical information and contrast without relying on a full-color character background.
- **Live Activity:** a currently relevant, finite event or session, with ActivityKit state updates and lifecycle. Plan the Lock Screen and Dynamic Island compact/minimal/expanded presentations where available. End it when the event completes; do not use it as a permanent animated decoration.
- **Host app:** use ios-character-motion for actually continuous motion, sensor-driven geometry, Canvas and Metal. Do not promise the same frame cadence in a system widget.

## Implement a public, bounded update model

1. Add the proper WidgetKit extension and configure supported families. Reuse a canonical small shared presentation model and character art source; the extension is a separate process. Use an explicitly configured App Group only for minimal shared state the feature needs. Keep private data, credentials, account identifiers and unrestricted file access out of the widget snapshot.
2. Provide useful placeholder, snapshot, and timeline paths. Generate sorted future entries for changes that can be predicted; choose an appropriate reload policy (.atEnd, .after, or .never). Apple's typical daily budget for a frequently viewed widget is roughly 40–70 **refreshes of its timeline**, not the number of entries already provided. Entry dates are requested, not deadlines; the system may defer display and reload. Space entries at least about five minutes apart per current guidance; do not manufacture high-frequency entries or reloads for animation.
3. Use a stable SwiftUI view hierarchy and supported data-change animation on the OS versions that support it (for example, scoped `.animation(_:value:)`, `.transition`, or `.contentTransition`), subject to a two-second maximum. Older systems can ignore animation modifiers or choose system timing. Change only the element whose state changes; keep background and camera stable. This is not a persistent loop.
4. Use documented `Text` date/timer styles, `Text(timerInterval:…)`, or `ProgressView(timerInterval:…)` for real elapsed/countdown/progress information. The system can update these without rerunning the extension. Never hide fake time just to advertise a continuously animating widget.
5. On supported OS versions, use AppIntent-backed `Button`/`Toggle` for genuine small actions. Validate the intent and save its authoritative result before returning; handle repeated taps, failed writes, stale state and optimistic toggle reconciliation. `.invalidatableContent()` may indicate waiting for refreshed content, not guarantee instantaneous execution. Use `Link`/`widgetURL` to open a real task in the app. Request reload only after a relevant state change; the system controls timing. Keep actions understandable with VoiceOver.

## Verify visual behavior and release readiness

Test full-color, light/dark, accented/tinted and vibrant rendering where supported; removable background, compact layouts, larger text, Reduce Motion, reduced luminance/Always On and Low Power Mode. Respect native widget margins and system backgrounds and keep the meaning readable even if animation or updates stop. Do not expose sensitive Lock Screen content.

Use actual installed widget/Home Screen captures, not app previews positioned on a fake Home Screen. Compare the entire selectable character cast across real app and widget surfaces with fixed camera, scale and phase. Check exact app/widget target membership and the compiled branding gate in ios-app-store-submission; a successful widget build must not silently change the approved app icon.

Prove final behavior using the signed device candidate, installed Home Screen widget, actual interactions and system lifecycle without relying solely on Simulator or a connected debugger. Tests on physical iPhone should cover force-quit, sleep/wake, page switching, elapsed time, battery/accessibility and supported surfaces. See [widget state and physical QA](references/widget-state-and-verification.md).

**Do not ship a private-API/undocumented widget animation mechanism**, including internal clock-hand effects, archive injection, or runtime hooks into system processes. Do not use bogus background audio/location to keep the process alive. Public timer/font frame tricks are research only until physical verification and review suitability have been established; no dependency or recipe is bundled. Prefer the genuine state transition and an honest static fallback.

References: [WidgetKit strategy](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy), [Widget HIG](https://developer.apple.com/design/human-interface-guidelines/widgets), [Live Activities HIG](https://developer.apple.com/design/human-interface-guidelines/live-activities), [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/).
