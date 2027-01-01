---
name: ios-character-motion
description: Design and implement purposeful native iOS character animation, live data-synchronized poses, expressive state transitions, and restrained SwiftUI or Metal effects.
license: MIT
---

# Character motion and native graphics

Give a character a consistent identity and physically coherent movement while protecting the readability and battery life of the rest of the app.

## Create a motion language

For original cartoon or dimensional mascot art, first use the [mascot design recipe](references/mascot-design.md): silhouette, facial identity, consistent geometry and a state/expression board. For an expressive action or a character that still feels mechanical, use the [acting and native review workflow](references/acting-and-review.md): one intention, decisive poses, eye/gaze lead, physical contacts, timing/spacing, asymmetric follow-through and quiet holds before adding effects.

- Define the silhouette, facial expression, material and camera before adding effects. Storyboard idle, active, transition, pause/recovery and missing-data states. Different actions need genuinely different poses, contact timing and cadence, not only different speeds. Check arms, legs, body, wheels and shadows in the **same** camera/perspective. Attach limbs to stable body-space anchors; layer them correctly rather than letting them clip through the body.
- Make emotion readable at small scale. A tired character can bend forward, hands braced, breathe visibly, and retain a friendly open expression; do not confuse sleep or sadness with exertion. Keep nonessential props optional. Use stretch, anticipation, follow-through and one restrained overshoot; honor the existing art style.
- Use effects to tell the user's state, not to fill the background. Prefer a soft contact shadow on light backgrounds and localized reflected light on dark ones. Let glowing elements share a coherent color, use a soft edge instead of a hard neon outline when appropriate, and preserve non-emissive facial features for expression. A trail should emerge from a real moving contact, recede on pause and obey the viewpoint. Avoid random sparkles, wallpaper-like swirls or strobing.

## Choose the smallest adequate renderer

- Start with the [SwiftUI motion decision tree and time-driven vector hierarchy](references/native-rendering.md): ordinary SwiftUI state transitions, scoped value animation or springs for simple responsive motion, `PhaseAnimator` for discrete expressive phases, `KeyframeAnimator` for authored multitrack transitions (iOS 17+), and `TimelineView(.animation)` + Canvas for continuous time/signal-driven vector poses. With a suitable compiler, `@Animatable` can synthesize animation data; use explicit `Animatable` when interpolation must clamp or derive values. Check availability in the actual SDK, not deployment assumptions. Use `.symbolEffect` for meaningful SF Symbol state changes and `.contentTransition(.numericText())` for purposeful, readable numeric changes; never animate every high-frequency sample if it impairs legibility. A matched `.navigationTransition(.zoom(sourceID: id, in: namespace))` (with a matching `.matchedTransitionSource(id: id, in: namespace)`) may suit a genuine originating element (iOS 18+), not unrelated navigation. Use `.sensoryFeedback(_:trigger:)` (iOS 17+) or Core Haptics for distinct user actions or meaningful zone transitions, not indiscriminate continuous pulses; preferences/mute and hardware matter. [Apple phase/keyframe guidance](https://developer.apple.com/documentation/swiftui/controlling-the-timing-and-movements-of-your-animations). For live signal-locked movement, derive pose from a shared continuous clock rather than a fixed-duration repeating keyframe.
- Use a compact SwiftUI Metal shader (e.g. `colorEffect`) for a standalone procedural shaded hero where the visual fits a localized pass. A signed distance field (SDF) can produce real rounded volume, perspective and lighting without an asset rig.
- Consider an isolated MetalKit `MTKView` only when you need multipass postprocessing, depth-correct geometry, batching or rendering control the simpler approach cannot deliver. Keep the UI in SwiftUI, compare the same scene against the simpler renderer, and use a measured benefit as the promotion gate.
- Consider RealityKit for mesh/rig/asset-driven scenes or spatial content. Check actual SDK and deployment availability; heavier scene architecture is not an automatic improvement. Avoid dependencies unless they solve a real unmet need.

Read [signal-locked movement and rendering](references/native-rendering.md) for continuous phase, perspective, depth, bloom, world-space trails and shader troubleshooting. For system-managed Home Screen or Lock Screen widgets and Live Activities, use ios-widgets-and-live-activities; an in-app frame-driven renderer is not a continuously executing WidgetKit view. Read [research and source map](references/research.md) when starting a new graphics experiment instead of repeating the research.

## Verify motion, energy and accessibility

- Render fixed phase and transition progress samples, a real native screen recording, and a matched before/after sequence. For a selectable cast, review every character and meaningful pose with identical camera and scale, not just the default hero. Reject duplicate static/animated limb overlays, escaped facial/belly detail, and an animated habitat or camera that should stay fixed. Compare actual installed app/widget surfaces when both ship and keep the compiled icon independently approved. Use the acting workflow’s same-time frame board, unedited 1× native clips, deterministic pose/anchor graph and separate aesthetic A/B assessment; a technically correct animation is not automatically more appealing. Screenshots alone cannot prove timing. Test sample-rate changes, pause/resume, stale data, rapid transitions and resume after navigation. Keep demo data visibly distinct.
- Establish a workload-specific frame and GPU budget (e.g. 60 Hz with a 4 ms hero GPU target as a **hypothesis**, 30 Hz degraded mode). Track frame pacing/animation hitches, not just mean FPS. Limit rendered area, effects and history buffers, lower quality for Low Power Mode or serious thermal state, and pause rendering offscreen or when the app is inactive.
- Respect Reduce Motion and Dim Flashing Lights: preserve important state while replacing spins/travel with gentle color or opacity, eliminate strobing and keep controls legible. Never promise that a visual effect is safe simply because it follows a heartbeat.
- Prove physical-device GPU time, energy, thermal state and idle behavior with Instruments and Metal capture on representative supported hardware at release; simulator and desktop measures are exploratory. Use focused tests during iteration, not expensive always-on CI.

Deliver actual native recordings/contact sheets and a clear statement of what was measured versus what remains unverified.
