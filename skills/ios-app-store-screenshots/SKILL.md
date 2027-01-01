---
name: ios-app-store-screenshots
description: Capture native screens with deterministic demo data, compose a coherent store gallery, and validate upload dimensions and image fidelity.
license: MIT
---

# App Store screenshots

Produce a gallery from the **actual build**, not an approximation of the app.

## 1. Select a truthful capture plan
- Identify the exact commit/build, target platforms, enabled features and localizations. Agree on the primary value proposition and order the screens from most compelling to supporting proof.
- Use 3–6 differentiated screens where helpful: hero, core interaction, important result, supporting feature and customization. One screenshot is valid when enough; do not fill slots with redundancy.
- Pick a deterministic **synthetic** fixture, consistent clock, locale, currency, appearance and scroll position. Capture real SwiftUI/UIKit views and their true typefaces, spacing and gestures. Never use customer data, personal photos or personal notification content.
- Check Apple's current [screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/) and the actual App Store Connect device slots before choosing dimensions. Do not assume a specific year's device families are permanently valid. For wide, folded and unfolded devices, capture the real supported viewport instead of stretching a phone screenshot.

## 2. Reproduce actual UI
Use a disposable simulator selected by ID; do not erase the owner's device or an unrelated simulator. Discover project/workspace and scheme with Xcode tools. Prefer seeded UI tests with screenshot attachments and assert the target state is visible before capturing. Pin the runtime and locale.

```sh
xcrun simctl list devices booted
# Set SIMULATOR_ID to the verified disposable simulator UDID.
xcrun simctl status_bar "$SIMULATOR_ID" override --time '9:41' --dataNetwork wifi --wifiMode active --wifiBars 3 --cellularMode active --cellularBars 4 --batteryState unplugged --batteryLevel 100
xcrun simctl io "$SIMULATOR_ID" screenshot capture.png
xcrun simctl status_bar "$SIMULATOR_ID" clear
```

For a gallery, drive each state through normal navigation or a test-only fixture. Record the exact command, screen/state, build, runtime, appearance, orientation and image path. Apply status-bar overrides only to the disposable simulator and clear after the capture. If a simulator cannot represent a hardware-dependent feature, use an explicitly labeled actual demo state; do not present fabricated readings as live.

## 3. Compose without altering app pixels
If a branded gallery is requested, add a short benefit-led headline and consistent margins outside the native UI. A device frame is optional, not a prerequisite. Use image generation only for original decorative assets or concept exploration, not to redraw UI or invent unavailable features. Use approved/licensed fonts, illustrations, and frames. Ensure every screenshot can be read at storefront thumbnail size. Preserve the exact screen image, including the current brand typography, text and numeric values. If the stored screenshot differs from the shipping UI, recapture instead of patching text into it.

### Optional: local screenshot maker

For a simple text-led composition, use the included macOS Swift [compositor](scripts/compose_screenshot.swift). It centers a proportional fit of the **entire** native capture, never upscales, and draws headlines outside the UI. It accepts opaque PNG/JPEG, outputs fresh sRGB PNG, removes optional EXIF/text chunks, rejects unreadably long headings, and prints a source/output SHA-256 plus the exact top-left pixel rectangle for readback. It makes no store changes and does not grab a screenshot itself.

Create `recipe.json` with the target size (verify the actual slot first) and brand colors. Use 1–3 explicit headline lines, an optional last-line accent color, and an optional short subtitle.

```json
{
  "width": 1320,
  "height": 2868,
  "background": "#100F13",
  "foreground": "#F8F8F4",
  "accent": "#D0FF45",
  "headline": ["Your heart rate.", "Your zone."],
  "subtitle": "See both with a compatible sensor."
}
```

```sh
swift scripts/compose_screenshot.swift capture.png panel.png recipe.json > panel-receipt.json
python3 scripts/validate_screenshots.py --size 1320x2868 panel.png
```

The default is intentionally plain and frame-free; choose a custom layout when a gallery requires more art direction. For a bespoke composer, retain the same source and output digests, record the crop rectangle/scale per shot, and verify the rendered UI rectangle by independently rendering the source's declared crop/fit with the same color space and resampling. A 1:1 placement of RGB pixels should compare exactly; a resized placement necessarily resamples. Reject altered numerals, unjustified aspect-ratio changes, fake status bars, clipped interactions, or invented controls. Keep the full native capture for provenance.

## 4. Validate and deliver
Inspect every final image at full size and thumbnail scale, including edges, type, contrast and order. Use the included read-only validator with sizes copied from the current official specification for the selected slot:
```sh
python3 scripts/validate_screenshots.py --size 1206x2622 --size 1179x2556 output/iphone/*.png
```
Run the validator from the skill directory. Sizes above are examples, not blanket support requirements. For each current required device-family or display slot, verify count (1–10), dimensions, supported formats and no alpha channel. Run validation separately against the sizes permitted for that specific slot; combining the dimensions of inner and outer displays in one allowlist can accept swapped assets. Keep display ID/pose, orientation, native pixel dimensions and capture SHA-256 in the receipt. A valid iPhone set does not cover a required iPad or different active-display set. Maintain an ordered per-slot checklist and verify processing/readback against the uploaded assets, not just local image dimensions. Inspect metadata and avoid embedding private images, device identifiers or personal locations. The bundled validator uses macOS `sips` for image properties; it also reports color space/profile and flags optional EXIF/text/APP metadata for manual review. Such warnings are not proof of personal data or App Store rejection, and lack of warnings is not a full metadata/privacy audit. Review or remove metadata on a **copy**, verify image equivalence, use an appropriate color profile, and don't edit the native UI pixels. Keep raw captures and decorated assets separate; deliver actual PNG/JPEG files, a contact sheet when useful, and a reproducible capture recipe. Upload only when requested and verify processing/readback.

Official resources: [App Store asset best practices](https://developer.apple.com/app-store/product-page/), [screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/), [upload screenshots](https://developer.apple.com/help/app-store-connect/manage-app-information/upload-app-previews-and-screenshots/).
