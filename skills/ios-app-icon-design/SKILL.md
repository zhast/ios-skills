---
name: ios-app-icon-design
description: Explore distinctive original logo and iOS app-icon concepts, refine vector silhouettes, verify small-size optical quality, and produce native Apple icon assets.
license: MIT
---

# Original app icon craft

Work on the mark before polishing materials and platform exports. Follow the project's identity, not a generic logo-generator look.

1. Write a compact brief: what the mark must communicate, distinctive features, tone, exclusions and required appearances. Explore materially different silhouettes and compositions, not a grid of near-identical gradients. In a broad exploration, sketch roughly 8–12 concepts, pick the strongest 3–5, and explain the actual geometric idea. If the user already chose a direction, refine it rather than restarting.
2. First draw original simple black/white vectors. Explore negative space, optical balance, useful shape relationships, curve overshoot, consistent gaps and small icon recognition. Prefer clean paths with few purposeful anchor points and a single recognizable idea. Optional image generation is for rough exploration only when requested/appropriate; don't automatically trace third-party work or treat a generated raster as the final mark.
3. Test silhouettes at 16, 24, 32 and 64 px, reversed, monochrome, small thumbnail and blurred “squint” views. Look for unwanted alternate readings, tiny holes, disconnected accents or muddy silhouettes. Choose a small-size winner, then refine the actual hue, spacing and surface treatment. Keep a simple mark recognizable regardless of color.
4. Use Apple's current app-icon templates and packaging rules. If using a 1024 square master, don't bake the rounded system mask into it; center and optically size the mark with adequate safe space, typically start around 60–70% of canvas and adjust to the geometry. Keep genuinely separable foreground and background layers for Icon Composer; adopt system effects deliberately. Verify applicable default/dark/tinted/mono/clear appearances in Apple's renderer for the target SDK and actual icon pipeline, including a device or simulator home-screen preview. Do not assume every platform version exposes the same options.
5. Return editable source, concept comparison, verified final exports and honest evidence of appearance variants. After integration, inspect the actual compiled device archive/export and compare native appearances and fallback artwork to the approved design; an unchanged target icon name is not evidence that the new artwork shipped. Run the `ios-app-store-submission` exact-artifact branding gate before distribution. Ensure all design elements are original or appropriately licensed. Search for obvious trademark and brand confusion before publication; an automated search is not legal clearance. Never include other companies' protected artwork, private captures, credentials or undocumented assets in a public repo.

For layered `.icon` package authoring and a version-checked real `ictool` render command, see [native export recipe](references/icon-composer.md). For the underlying tool and source research, see [research and workflow](references/research.md). Optional external skills are references, not requirements: review them before use and do not run unreviewed installers or grant extra access.

Primary reference: [Apple app icons and Icon Composer guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons).
