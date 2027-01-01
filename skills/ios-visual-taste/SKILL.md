---
name: ios-visual-taste
description: Art-direct and visually refine existing native iOS interfaces with a coherent type system, hierarchy, composition, and intentional character across screens.
license: MIT
---

# Native iOS visual taste

Make the app feel like one product, not a collection of individually polished screens. This is a design pass: preserve behavior and the existing brand unless the user asks for a different direction.

## Start with a visual audit

- Capture the actual app with deterministic fictional data. Review a contact sheet of the main flow, dense secondary screens, sheets, empty/error/paused states, light and dark, and compact layouts. Identify a strong existing screen as the reference for its siblings.
- Name the visual problem in concrete terms: mismatched numeral design or weight, text that has no hierarchy, two competing heroes, orphaned action, an oversized blank area, nested cards, incorrect safe-area alignment, or inconsistent icon scale. Do not fix problems that are not visible or reproducible.
- Define the visual intent in one sentence (e.g., “a friendly instrument that can be read in one glance”). Derive the type, accent, surface, radius, spacing and motion treatments from that intent.

## Make a small, coherent system

- Establish semantic type roles: display metric, section heading, body/control, supporting label. Use the existing native font design consistently within each role. If a product uses SF Rounded, use the rounded design for recurring duration, balance, and count numerals in all custom states and screens; don't inadvertently fall back to a different design in a recap. Monospaced digits help live counters align without switching typeface. Check the actual rendering, including punctuation and units. Prefer Dynamic Type-scaled roles to hardcoded point sizes.
- Give each screen one principal visual: a metric, map, character, or action. Use whitespace to group related elements, not to disconnect actions from their context. A short choice or explanation usually belongs in a contextual popover or content-height sheet, with the underlying task still recognizable. Expand to a scrollable or full-height presentation only when content, accessibility size or task complexity warrants it. Keep a clear dismissal and a visually primary action in every variant.
- Choose either a clear primary alignment or an intentionally balanced center. Match horizontal margins and optical icon baselines. Use selective dividers or background changes before adding another rounded container. Avoid identical card weight for unrelated priorities.
- Use a restrained semantic palette and a consistent material family. Important state must also be distinguishable without color. Keep appearance variants equally legible; do not simply invert colors. Native controls and platform conventions are useful, not visual failures.
- Prefer semantic SwiftUI styles and controls: `.foregroundStyle(.secondary)` rather than manually lowering opacity to unreadable levels; use `Label`, `Button`, `LabeledContent` and native control styles where they express the actual role. Select font role and weight intentionally instead of scattering point sizes. Aim for at least 44 × 44 pt touch regions, even for a smaller icon.
- On iOS 26+, let standard navigation and toolbar controls adopt Liquid Glass naturally. Use `.buttonStyle(.glass)` or `.glassProminent` for appropriate custom actions; use `.glassEffect()` and `GlassEffectContainer` only for genuinely floating groups of controls, with meaningful shapes. Avoid stacked imitation glass (blur + decorative outlines + unrelated shadows), or coating content cards in translucent material. `ConcentricRectangle()` helps nested controls align with a container; don't replace the app's intentional content styling or animated art. Gate new SDK APIs and preserve a native fallback on earlier deployment targets. [Apple material guidance](https://developer.apple.com/design/human-interface-guidelines/materials) and [custom Liquid Glass](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views).
- Keep expressive illustration purposeful and subordinate to the user's task. Do not add random gradients, decorative circles, sparkle fields, arbitrary excessive blur or extra cards just to look “premium.” Preserve delight in a few specific moments instead.
- If the edit changes a reusable style, find and update all affected uses (including recordings, recaps, settings and accessibility variants) while respecting distinct native system controls. Review [cross-screen examples](references/review-examples.md).

## Verify the design, not just compilation

Render same-fixture before/after at actual layout sizes. At thumbnail scale, check if the eye immediately finds the main metric/action; at full size, check typography, optical alignment, safe areas, contrast and real interactions. Test Dynamic Type, long values, missing readings and permission/error states. If a behavior or accessibility fix makes the design visibly worse (blank space, detached controls, lost context or extra navigation), revise the presentation and retest the original bug. Neither a prettier screenshot nor a functional test pass alone establishes an improvement.

Deliver a short visual critique, a comparison of the changed screens, the actual design changes, and remaining limitations. Use native UI verification for the broader checks; use the minimal UI skill when reducing copy and secondary information, and character motion for expressive moving elements.

References: [Apple typography](https://developer.apple.com/design/human-interface-guidelines/typography), [layout](https://developer.apple.com/design/human-interface-guidelines/layout), [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).
