# Test native accessibility, not just pixels

On iOS 17+ with appropriate Xcode, XCTest can audit the current app screen. For a real suite, navigate with actual controls and synthetic fixture inputs first, then audit the resulting visible state.

```swift
@MainActor
func testDetailsAccessibility() throws {
    let app = XCUIApplication()
    app.launch()
    let details = app.buttons["openDetails"]
    XCTAssertTrue(details.waitForExistence(timeout: 5))
    details.tap()
    XCTAssertTrue(app.staticTexts["detailTitle"].waitForExistence(timeout: 5))
    try app.performAccessibilityAudit()
}
```

Replace identifiers with the real app's accessibility identifiers. An audit error does not establish a pixel defect on its own: inspect the cited element in its viewport and reproduce with a normal gesture, large text and contrasting appearance. If you need an issue handler, only filter a narrowly documented verified false positive; do not blindly return true for all issues. Preserve audit evidence and rerun the affected screens after a fix. A text slice peeking under a fixed toolbar or at a viewport edge may be a clipping/scroll-layout issue rather than intrinsically low-contrast text; reproduce at the same scroll position and fix the actual cause. For a long chooser, check all rows and keep dismissal and primary controls reachable at accessibility sizes. Inspect accessibility label and value together so a metric is not announced twice.

Use a real `Button` for controls, e.g. `Button("Settings", systemImage: "gearshape", action: openSettings).labelStyle(.iconOnly)` when the symbol is genuinely understood and a label is exposed. Distinguish the **accessibility label** (“Heart rate”) from **accessibility value** (“128 beats per minute”, “No reading”). `accessibilityInputLabels` are alternative names for Voice Control and Full Keyboard Access, not a substitute for communicating a live metric. Use `accessibilityIdentifier` for stable tests, not as the user-facing label. Avoid announcing every sensor change; expose accurate current state and meaningful transitions without flooding users.

Check the actual application flows, expected hit regions (aim for 44 × 44 pt), visible label/value, order, dismiss/recovery and state beyond color. In SwiftUI read `accessibilityDifferentiateWithoutColor`, `accessibilityReduceMotion`, and `dynamicTypeSize` where relevant; preserve a different layout for accessibility sizes. Test physical VoiceOver, Voice Control, Switch Control or keyboard support before declaring support on the storefront. Automated audits, passing screenshots and an app with native controls are useful but incomplete evidence. Optional complementary practice guides: [SwiftUI Agent Skill by Paul Hudson](https://github.com/twostraws/SwiftUI-Agent-Skill) and [swift-accessibility-skill](https://github.com/PasqualeVittoriosi/swift-accessibility-skill), both MIT as checked; read relevant sections rather than installing everything.

References: [XCTest accessibility audit](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit%28for%3A_%3A%29), [SwiftUI accessibility modifiers](https://developer.apple.com/documentation/swiftui/view-accessibility), [Accessibility Nutrition Labels and evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels/).
