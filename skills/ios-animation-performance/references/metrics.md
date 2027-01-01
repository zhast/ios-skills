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

## Find the reason for the hitch

1. Use the [SwiftUI instrument (WWDC25)](https://developer.apple.com/videos/play/wwdc2025/306/) to correlate updates with mutations, long body evaluations and interactive timing. Inspect view identity, expensive calculations in body, repeated grouping, broad observation and eager list/layout work. Localize `@Observable` dependencies to the properties a view actually reads. During a narrowly scoped debug investigation, the underscored `Self._logChanges()` helper may expose why a view invalidates if supported by the toolchain; never depend on it in shipping code.
2. Use Animation Hitches/Core Animation and Time Profiler to separate main-thread, commit and render bottlenecks. Use [Metal system trace / Game Performance](https://developer.apple.com/documentation/xcode/analyzing-the-performance-of-your-metal-app) when GPU work is implicated; for newer toolchains see [WWDC26 Metal game profiling](https://developer.apple.com/videos/play/wwdc2026/388/). Record representative device/rate/thermal conditions, then rerun to measure the same interaction after the change.
3. If already configured for authorized on-device metrics, use [MetricKit MXAnimationMetric and hitchTimeRatio](https://developer.apple.com/documentation/metrickit/mxanimationmetric) or SDK-supported [HitchTimeMetric](https://developer.apple.com/documentation/metrickit/hitchtimemetric) as an aggregate health signal. It is not a synchronous replacement for a controlled A/B trace, and adding remote telemetry requires a separate privacy/consent decision.

Do not force the maximum refresh rate, animate when offscreen, or remove legitimate accessibility settings to score well. Reserve expensive profiling for an affected interaction or release gate. Record evidence and limits rather than promising “0 hitches” or a particular FPS on untested phones.

Primary references: [XCTHitchMetric](https://developer.apple.com/documentation/xctest/xcthitchmetric), [measure performance](https://developer.apple.com/documentation/xcode/writing-and-running-performance-tests), [SwiftUI performance with Instruments](https://developer.apple.com/videos/play/wwdc2025/306/).
