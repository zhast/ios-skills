---
name: ios-adaptive-layout
description: Diagnose cramped, letterboxed or misplaced controls across orientations, window sizes, compact phones and expanded displays.
license: MIT
---

# Adaptive iPhone and iPad layouts

Fix the layout's ownership of available space, not just the screenshot.

- Reproduce in actual supported sizes and rotations; inspect scene, size classes, safe-area insets, navigation/tab presentation and root background. Identify whether letterboxing comes from OS compatibility, root sizing, a constrained container or a fixed-width view before changing it.
- Test compact and large phones, landscape where supported, iPad/window resizing for universal apps, and current foldable/expanded layouts where available. Discover the installed simulator runtimes rather than inventing device names.
- Make root/background coverage consistent when content has a readable max width. Let useful content reflow or become a split layout on wide viewports; do not stretch text or phone forms merely to fill space. Prefer adaptive SwiftUI stacks, grids and `ViewThatFits` when appropriate.
- Do not use `UIScreen.main.bounds` as a view's viewport (deprecated on iOS 26, and already unsafe for multi-window and expanded displays). Use actual container geometry, adaptive layout, `containerRelativeFrame` (iOS 17+) where appropriate, or a view's own `windowScene.screen`/traits when screen information is necessary. Use `@Environment(\.displayScale)` for actual pixel metrics, not for guessing window width. `@ScaledMetric` and `dynamicTypeSize.isAccessibilitySize` let custom spacing and alternate stacks adapt; do not simply shrink text to fit.
- Anchor persistent navigation to the actual safe area and correct container. Keep settings and critical controls reachable after rotation/resize; preserve selection, scroll position and state. Avoid hardcoded screen widths, offsets from global screen bounds, and fixed bottom spacers.
- On iOS 26+, use the standard adaptive navigation and glass controls first; `ConcentricRectangle()` can align inner corners to nearby container geometry, with guarded older-target fallback. Resist hardcoded shape offsets or drawing custom tab bars with unrelated scene assumptions. Test actual available unfolded/folded or split-window simulator dimensions (where supported) rather than relying on device labels or global screen bounds.
- Preserve the intended compact layout, existing typography, native gestures and accessibility hierarchy. Validate large text, keyboard, long labels, modals, light/dark, empty and populated states.
- Take screenshots in every relevant orientation/size. Run a real UI flow after rotation or window resize, not just a static preview. Do not claim foldable hardware tested from a simulator.

References: [SwiftUI layout](https://developer.apple.com/documentation/swiftui/layout), [Human Interface Guidelines: layout](https://developer.apple.com/design/human-interface-guidelines/layout), [App Store screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/).
