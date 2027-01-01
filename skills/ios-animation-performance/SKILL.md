---
name: ios-animation-performance
description: Detect repeatable visual stutters after UI changes with calibrated frame evidence and small, change-triggered regression tests.
license: MIT
---

# Animation and scroll performance

Measure perceived motion and responsiveness, not just compilation or a single average.

1. Reproduce the reported gesture exactly with synthetic, representative state (small and realistic large dataset). Capture the released/last-known-good build and candidate on the same device/runtime/settings, host load and animation configuration. Warm both and repeat.
2. Instrument actual touch-to-state transitions: present/dismiss, drag, scroll, rapid tap and return. Assert the gesture causes real state/displacement changes before timing. Measure time to completion, frame pacing/gaps during visible motion, long holds and unexpected jumps; include median and worst repeatable results, not claims about hardware refresh from a simulator. Capture both directions.
3. On an isolated simulator, use a short recording for frame-by-frame inspection:
```sh
xcrun simctl io "$SIMULATOR_ID" recordVideo --codec=h264 "$OUTPUT_VIDEO"
# Exercise the interaction; stop the recording you started using Ctrl-C.
```
Use Instruments and available native signposts/metrics for CPU, main actor, layout and rendering causes. A video encoder or capture process can itself introduce drops; compare conditions and use a real device for hardware frame-rate conclusions. For full-transition native review, [preserve per-frame presentation timestamps](references/metrics.md#preserve-native-frame-timestamps) instead of resampling a variable-rate recording to a fixed FPS. Inspect intervening frames for a transient blank or geometry change even when the initial/final snapshots pass.
   Use `XCTHitchMetric(application: app)` on iOS 26+ in focused XCTest measurement of a repeatable real gesture; avoid mixing idle time with motion without labeling the workload. The SwiftUI instrument in recent Xcode visualizes view update causes, expensive bodies and their relationships; inspect invalidation and list/sheet identity before changing timing. Read [measurement recipe](references/metrics.md) for the actual test pattern, on-device/field metrics and what each measurement means.
4. Fix identified work (e.g. repeated grouping/filtering while resizing, unnecessary view invalidation, expensive effects, eager work offscreen), not random animation durations. Preserve UX, gesture behavior and visual design. Compare before/after evidence, then add a focused regression test. For a covered continuously animated hero, check settled frames of the same visible region before, during and after a modal; reserve layout space, suspend only visual work, and ensure actual session/recording state continues. Compare repeated app CPU samples under matched conditions; inspect the accessibility hierarchy for presenting controls behind the modal. Do not infer device battery or GPU performance from this simulator comparison.
5. Keep fast smoke checks on relevant changes; deeper profiling on affected UI or release candidates. Avoid a recurring expensive CI job by default. Block only on repeatable regressions with explicit thresholds calibrated on a known-good build; do not hide nondeterminism or claim simulator results prove real device performance.

For expressive character-motion changes, also use the ios-character-motion acting-and-review recipe. Preserve identical synthetic action seed, camera, scale, capture duration and native 1× playback; sample fixed times and actual pose/contact/continuity graphs separately from frame-pacing metrics. Add a normal-speed aesthetic comparison (blind/reversed order when practical), not just a faster rendering score. Include quiet settled, covered/hidden and Reduce Motion scenarios, and keep art preference distinct from device performance evidence.

Deliver a short report: commit, runtime/device, workload, repeated measurement, clips or frame evidence, root cause, fix, tests and remaining device checks.

References: [Xcode performance tools](https://developer.apple.com/documentation/xcode/improving-your-app-s-performance), [MetricKit](https://developer.apple.com/documentation/metrickit/).
