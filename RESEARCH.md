# Research maintenance and implementation choices

The Skillbook distills actual project workflows and curated outside research, including independent agent-assisted reviews of SwiftUI, native graphics, motion, icon craft, performance and delivery. We independently check consequential API details against official documentation and the installed SDK. The goal is practical, reusable skills rather than an exhaustive index of tools.

## Modern iOS follow-up

An independent audit of the eleven-skill collection identified concrete places where naming current native APIs and providing verification recipes would improve usability. We kept the eleven skill boundaries and expanded the relevant entries and references instead of duplicating whole external workflows.

| Adopt | Important qualification |
|---|---|
| Liquid Glass, native controls, adaptive Geometry/traits, Dynamic Type | Glass belongs chiefly in the navigation/control layer, not on every content surface. Guard new SDKs; don't erase the existing app's visual identity. |
| Semantic labels, unavailable content, native Button hit areas, XCTest audits and storefront accessibility criteria | Use a missing-state view only when appropriate. Accessibility input labels are alternate action names; value text expresses actual metric state. An automated audit isn't physical assistive-tech testing. |
| Phase/keyframe motion, signal-locked clocks, numeric transitions, haptics, shader diagnostics | One-shot transitions may use keyframes, while changing-frequency data must derive from continuous phase. Haptics should be intentional, not an endless beat. |
| XCTest hitch measurement, SwiftUI and Metal Instruments, aggregate MetricKit metrics | The actual iOS 27.2 SDK requires `XCTHitchMetric(application: app)`, on iOS 26+. Older devices need supported measurements. No new analytics or always-on expensive CI by default. |
| Real Icon Composer rendering and native archive/auth workflows | Discover the actual tool version; Icon Composer's own `ictool` is distinct from asset compiler tooling. Authentication is not permission to modify provisioning or upload. |
| Privacy manifests, Required Reason APIs, encryption, accessibility and exact release metadata | Verify the actual built candidate, every applicable target/SDK, official current criteria, and authorization. No reason-code guessing, false declaration or automatic approval. |
| Screenshot profile and optional metadata checks | Report a warning rather than claiming every metadata-bearing image is rejected; never print EXIF contents or modify a source screenshot. |

References: [Apple Liquid Glass](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views), [UIKit screen context](https://developer.apple.com/documentation/uikit/uiscreen/main), [SwiftUI performance Instruments](https://developer.apple.com/videos/play/wwdc2025/306/), [Metal profiling](https://developer.apple.com/videos/play/wwdc2026/388/), [XCTest accessibility audits](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit%28for%3A_%3A%29), [privacy manifests](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files), [Accessibility Nutrition Labels](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels/), [Icon Composer](https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer).

## Native widgets and continuous vector motion follow-up (January 2027)

A distinct system-surface skill is justified because WidgetKit and ActivityKit update, interaction, rendering and lifetime rules are different from the host app's motion renderer. Added [widgets and Live Activities](skills/ios-widgets-and-live-activities/SKILL.md) without copying an outside skill; expanded the existing [character motion](skills/ios-character-motion/SKILL.md) decision tree and shared-cast art verification.

Primary Apple documentation supports data-change transitions of at most two seconds, App Intent interactions and timeline-aware date/progress views. Typical daily provider refresh estimates are different from scheduled entry counts, and exact presentation timing is system managed. A public font/timer animation experiment is not proven on physical current OS hardware; a failed simulator timer control is inconclusive and must not be sold as proof. Keep experimental private/internal animation paths and unsupported background behavior out of production. See the [physical QA and optional reference/license map](skills/ios-widgets-and-live-activities/references/widget-state-and-verification.md).

The key WidgetKit/AppIntent/timer/progress/Canvas API shapes also type-checked with iOS 17 deployment guards against the installed Xcode 27.2 SDK. That is compile-time confirmation only, not physical widget animation or shipping proof.

The implementation guidance also incorporates real native art review lessons: isolated body/limb space, one layer owner per component, no facial-detail spill or unwanted environment rotation, fixed-camera whole-cast comparison, actual widget captures, canonical art shared across surfaces, and an independently verified compiled app icon. No private code or screenshots from those experiments are included.

## Complementary reading, not dependencies

- [Paul Hudson's SwiftUI Agent Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) and [Antoine van der Lee's SwiftUI Expert](https://github.com/AvdLee/SwiftUI-Agent-Skill): native design, accessibility, animation and performance practice. Prefer reading the specific current sections over blanket adoption.
- [FloWritesCode/fwc-swiftui-skills](https://github.com/FloWritesCode/fwc-swiftui-skills): modern SwiftUI and adaptive-display reference workflows.
- [PasqualeVittoriosi/swift-accessibility-skill](https://github.com/PasqualeVittoriosi/swift-accessibility-skill): complementary focused accessibility review.
- [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything): broader critique prompts; a project's established art direction and actual tests remain the specification.
- [RudrankRiyam/App-Store-Connect-CLI](https://github.com/RudrankRiyam/App-Store-Connect-CLI): optional workflow if existing authorized Xcode/API tooling is insufficient. Pin/review before use, don't install or send credentials unnecessarily.
- [Shader and native rendering shortlist](skills/ios-character-motion/references/research.md) and [logo/tool shortlist](skills/ios-app-icon-design/references/research.md) retain earlier research, including less suitable alternatives and licensing caveats.

These repositories declared MIT when checked on December 31, 2026, but licenses and availability can change. Verify specific assets or code separately, and review exact revisions before use. We have not redistributed their files as our own skills. A candidate evaluation-layout repository, [dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills), has no declared license verified; study only, do not reproduce code or assets. Native examples and focused behavioral trials are more important than adding many external plugins.

## Verification scope

The concrete SwiftUI layout/glass/semantic control API and XCTest audit/hitch call signatures were checked against installed Xcode 27.2 SDK with older deployment-target availability guards. The `ictool` invocation shape was verified against the actual Icon Composer binary's help, and Xcode authentication flag names against local help. These are documentation checks, not runtime device, signing, full accessibility, or third-party integration guarantees. The screenshot validator uses synthetic PNG/JPEG regression tests, including optional metadata warnings.
