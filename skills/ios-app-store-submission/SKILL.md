---
name: ios-app-store-submission
description: Prepare honest metadata, privacy and review materials, choose the exact build and verify submission or release stages.
license: MIT
---

# App Store submission

## Match the real app
- Confirm whether the request is a brand-new app, an update, TestFlight, review submission or public release. For a new product, create a separate app record and explicit bundle ID. Do not repurpose an unrelated listing or try to evade review.
- Check the chosen name for exact and confusingly similar listings and relevant brand/trademark conflicts. A preliminary search is not clearance. Use original creative assets, document rights/licensing, and remove unapproved third-party content.
- Pin a tested release commit, processed version/build, team and app ID. Confirm what features are truly available in that build, pricing and existing subscriber behavior. Do not claim integrations, medical outcomes or capabilities still in development.

## Prepare the listing
Write an accurate name/subtitle within Apple's current limits, description, keywords, category, copyright, support and privacy URLs, age-rating answers, pricing/availability and required declarations. Review actual behavior rather than guessing declarations from app category. Include current screenshot requirements and assets produced by the real app. Check links from a signed-out browser.
- Audit app and relevant SDK privacy manifests (`PrivacyInfo.xcprivacy`), Apple's Required Reason API categories/reasons and the generated Xcode privacy report against actual behavior; reconcile with App Store privacy declarations. [Release privacy and accessibility checklist](references/store-preflight.md). Health/fitness, contacts, photos, payment and location need specific attention. No fabricated claims; verify privacy policy content, app-side access and deletion controls.
- Verify encryption/exemption answers and compliance fields, including `ITSAppUsesNonExemptEncryption` against the host's actual use and linked code. Do not assume exemption or set the key just to suppress a question. Verify Accessibility Nutrition Labels against Apple's criteria and actual tested support; don't mark all labels from a simulator audit. Get qualified input where uncertain instead of making legal or medical assertions.
- App Review notes explain authentication/test account or genuine demo mode, how to find each core feature, required hardware and any unavailable functionality clearly. For apps depending on accessories, consult Apple's current reviewer hardware-video requirements and provide real evidence; a simulator cannot prove physical behavior.

## Submit and verify
Upload/create records and set metadata only for the intended app. Read back the final listing, build, declarations and release control. Do not click submit without authorization covering review submission. Choose manual release for an approved build when the user has not requested automatic release. For a replacement while a build is queued, prepare and validate the new build, screenshots and live support/privacy pages first. With authorization, withdraw the original only when the replacement is ready; withdrawal restarts review. A Developer Rejected status after a developer-initiated withdrawal is not an Apple rejection. If an editable review draft already exists, update and verify that one item instead of recreating it. Recheck the selected build and exact accepted title just before submission. Verify the actual submitted/review status, and later verify approval separately from storefront propagation. If rejected, request specifics and address the underlying issue through the review process; do not resubmit blindly.

## When an issue is found after submission

Do not assume a failure on the next-version branch affects the selected review build, or that a fix on that branch repairs the uploaded binary. Identify the exact submitted source and build input manifest. Compare affected runtime/test inputs and replay identical focused synthetic regression fixtures on disposable copies of the submitted source and corrected candidate; keep the frozen release unchanged. Reuse exact-runtime-equivalent test evidence when sufficient; document test-only injection and what was simulated. Separate actual enforcement, persistence or delivery from UI status, history and notifications, especially when host and extension code follow different paths. Recommend a manual release hold for a reproduced material defect; state what physical testing remains required. Do not withdraw, replace or publicly release without the applicable authorization.

References: [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [complete review information](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/), [app privacy](https://developer.apple.com/app-store/app-privacy-details/), [App Store Connect workflow](https://developer.apple.com/help/app-store-connect/get-started/app-store-connect-workflow/).
