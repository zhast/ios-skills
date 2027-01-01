# A practical animation measurement ladder

Use the cheapest measurement that addresses the report. Test source and target builds on matched simulator/device/OS, same synthetic state, UI geometry, rate, appearance and energy/thermal conditions. Use physical hardware for refresh, GPU, heat and battery conclusions.

## Measure observable frame hitches

```swift
@MainActor
func testDetailsSheetHitches() throws {
    guard #available(iOS 26.0, *) else {
        throw XCTSkip("XCTHitchMetric requires iOS 26 or later")
    }
    let app = XCUIApplication()
    app.launch()
    let open = app.buttons["openDetails"]
    let close = app.buttons["closeDetails"]
    XCTAssertTrue(open.waitForExistence(timeout: 5))
    measure(metrics: [XCTHitchMetric(application: app)]) {
        open.tap()
        XCTAssertTrue(close.waitForExistence(timeout: 5))
        close.tap()
        XCTAssertTrue(open.waitForExistence(timeout: 5))
    }
}
```

Use a supported Xcode/OS: the installed iOS 27.2 SDK declares this metric iOS 26+ and requires the application argument. On older runtimes measure comparable motion with supported metrics and recordings; do not silently count a skipped measurement as a pass. Adapt identifiers and fixture setup to the actual screen; ensure the loop returns to the same state, and exclude setup outside measured work. Verify this actually animates and changes the UI, not a no-op. XCTest time includes gesture synthesis and idle waits; hitch metrics plus matched video evidence help distinguish render interruptions from other waits. Calibrate thresholds to repeated known-good and known-bad runs, not a universal magic value. A canceled run, unsupported simulator metric or broken result bundle is not a product failure or a pass.

## Preserve native frame timestamps

For craft/continuity review, keep the original capture and record actual video presentation timestamps (PTS), not the advertised or average frame rate. Native clips may be variable frame rate or omit/repeat presented frames. Where FFmpeg is already available, the following exports each decoded frame without inventing a fixed capture cadence (tested with a synthetic variable-frame-rate clip).

```sh
# VIDEO is the unedited native recording; OUT is a fresh directory.
mkdir -p "$OUT"
ffprobe -v error -select_streams v:0 -show_frames \
  -show_entries frame=pts_time,best_effort_timestamp_time,duration_time \
  -of json "$VIDEO" > "$OUT/pts.json"
ffmpeg -hide_banner -loglevel error -i "$VIDEO" -map 0:v:0 \
  -fps_mode passthrough -start_number 0 "$OUT/frame-%06d.png"
# Example contact sheet from three already-extracted indices (not a frame-rate conversion).
ffmpeg -hide_banner -loglevel error -start_number 0 -i "$OUT/frame-%06d.png" \
  -vf "select='eq(n,0)+eq(n,4)+eq(n,10)',scale=240:-2,tile=3x1" \
  -frames:v 1 "$OUT/selected-sheet.png"
```

Use `pts.json` to match sequential extracted images to decoded timestamps; verify count, ordering and duration on the actual capture before making a claim. Record missing/best-effort timestamps as such; do not silently replace them with frame number ÷ assumed FPS. Compare the same elapsed time relative to the actual trigger across takes, preserving original PTS and offset. Choose indices from that record, label each tile with actual timestamp, and retain original-size frames and unedited 1× clips. The example sheet uses existing images only; its rescaled tiles are diagnostic. Inspect the full start/interrupt/pause/resume/settle windows, including adjacent encoded frames near any suspected discontinuity. A constant-rate `fps` filter or output `-r` may duplicate/drop images and cannot be presented as new captured frames, actual device refresh rate or proof of ProMotion. Confirm supported flags on the installed FFmpeg version or use native playback/frame inspection without installing new tools.

Watch for transient blank hero, flash, clipped/merged geometry or unexpected disappearance **between** apparently correct static/returned states. Fail the affected visual transition if an actual native capture shows it, even when final-state snapshots and pose math pass. If also present in known-good, distinguish inherited defect from candidate regression; compare duration/frequency only under matched captures, and do not promote an apparent worsening without resolving or explaining the evidence. Native video observations and geometry checks are distinct from Instruments/device frame pacing and energy proof.

References for extraction: [FFmpeg frame-rate modes](https://ffmpeg.org/ffmpeg.html) and [FFprobe frame/entry reporting](https://ffmpeg.org/ffprobe-all.html).

## Find the reason for the hitch

1. Use the [SwiftUI instrument (WWDC25)](https://developer.apple.com/videos/play/wwdc2025/306/) to correlate updates with mutations, long body evaluations and interactive timing. Inspect view identity, expensive calculations in body, repeated grouping, broad observation and eager list/layout work. Localize `@Observable` dependencies to the properties a view actually reads. During a narrowly scoped debug investigation, the underscored `Self._logChanges()` helper may expose why a view invalidates if supported by the toolchain; never depend on it in shipping code.
2. Use Animation Hitches/Core Animation and Time Profiler to separate main-thread, commit and render bottlenecks. Use [Metal system trace / Game Performance](https://developer.apple.com/documentation/xcode/analyzing-the-performance-of-your-metal-app) when GPU work is implicated; for newer toolchains see [WWDC26 Metal game profiling](https://developer.apple.com/videos/play/wwdc2026/388/). Record representative device/rate/thermal conditions, then rerun to measure the same interaction after the change.
3. If already configured for authorized on-device metrics, use [MetricKit MXAnimationMetric and hitchTimeRatio](https://developer.apple.com/documentation/metrickit/mxanimationmetric) or SDK-supported [HitchTimeMetric](https://developer.apple.com/documentation/metrickit/hitchtimemetric) as an aggregate health signal. It is not a synchronous replacement for a controlled A/B trace, and adding remote telemetry requires a separate privacy/consent decision.

Do not force the maximum refresh rate, animate when offscreen, or remove legitimate accessibility settings to score well. Reserve expensive profiling for an affected interaction or release gate. Record evidence and limits rather than promising “0 hitches” or a particular FPS on untested phones.

Primary references: [XCTHitchMetric](https://developer.apple.com/documentation/xctest/xcthitchmetric), [measure performance](https://developer.apple.com/documentation/xcode/writing-and-running-performance-tests), [SwiftUI performance with Instruments](https://developer.apple.com/videos/play/wwdc2025/306/).
