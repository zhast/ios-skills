# Native graphics research: source map

This curated map distills earlier agent-assisted X/GitHub research (December 2026) and subsequent native iOS experiments into an actionable starting point. It is not a dependency list, a claim that every demo was run, or a current benchmark. Repository availability and declared licenses were checked against their GitHub records on December 31, 2026; inspect the exact version and asset rights before use. Nothing from these external repositories is bundled here.

## Best starting points

| Resource | What to look at | Decision |
|---|---|---|
| [Burak Aydın — ios-shader-guide](https://github.com/burakaydins/ios-shader-guide) (MIT) | Local SwiftUI/Metal effect recipes, lit SDF example, matching Swift uniform types, `[[stitchable]]`, shader-no-output troubleshooting and reduced motion | Best for improving a localized SwiftUI shader. Read instead of installing indiscriminately. |
| [Antoine van der Lee — SwiftUI Expert](https://github.com/AvdLee/SwiftUI-Agent-Skill) (MIT) | SwiftUI state/render work, animation and performance review, Instruments workflow | Pair with native measurement and the app's actual motion brief. |
| [Ronuhz — tactile-app-skill](https://github.com/Ronuhz/tactile-app-skill) (MIT) | Procedural Metal objects, rendering and lighting, contact shadows, motion, staged design and frame-by-frame review | Useful craft reading for a one-object native graphic; the license covers the skill, not its referenced apps. |
| [Yauheni Kozich — Moonforge bloom](https://github.com/YauheniKozich/Moonforge/blob/main/Moonforge/MetalEngine/Shaders/PostProcess/Bloom.metal) (MIT) | The code thresholds bright samples before averaging into reduced resolution, then uses a mip down/up chain | Study for retaining thin bright lines in a true custom multipass renderer; no dependency required. |
| [Matt Pfeiffer — MetalPlayground](https://github.com/Matt54/MetalPlayground) and [procedural mesh example](https://gist.github.com/Matt54/0b4e35f8faf726bcdf7001c74381b1c5) | Host a Metal view in SwiftUI, world-space dynamic mesh / extrusion | Study architecture only; no explicit license confirmed. Independently implement ideas, do not copy unlicensed code or assets. |
| [Hi-Rez — Satin](https://github.com/Hi-Rez/Satin) (MIT, archived) | Shader lighting, postprocessing, physically based rendering | Historical technical reference, not a recommended new runtime dependency. |
| [FrostKiwi — Dual-Kawase exploration](https://github.com/FrostKiwi/treasurechest/tree/main/posts/dual-kawase/shader) | Low-resolution down/up blur approach | Study the math independently; no declared license confirmed. Do not reproduce code. |
| [Inigo Quilez — SDF distance functions](https://iquilezles.org/articles/distfunctions/) and [soft shadows](https://iquilezles.org/articles/rmshadows/) | Procedural volume, soft-shadow intuition | References for mathematical concepts; check licensing before reusing any source. |
| [elkraneo — PostProcessOutline](https://github.com/elkraneo/PostProcessOutline) (MIT) | RealityKit postprocess example on a recent SDK | Useful only if the project genuinely needs RealityKit; validate deployment availability first. |
| [Google Filament material reference](https://google.github.io/filament/Filament.md.html) | Linear-space lighting, PBR, tone mapping, specular antialiasing | Art/graphics background; do not add its engine for a small native hero. |

The January 2027 widget/in-app motion follow-up vetted additional SwiftUI and WidgetKit references, and corrected the distinction between system-managed widget updates and true in-app frame-driven animation. See ios-widgets-and-live-activities for the original decision and license/source map; do not install unrelated agent skills or import their copies.

Additional tooling: [Sentry MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP) (MIT) may help if the agent has no native build, test or screenshot workflow. If existing Xcode, XCUITest and simulator recording work, adding MCP is unnecessary.

## Ranked decision from the experiments

1. **Improve the existing SwiftUI + localized shader first:** key and rim light, consistent transforms, contact grounding, intentional pulse and silhouette. This preserves native controls, reduces scope, and may solve the actual visual problem.
2. **Prototype a compact MetalKit renderer in isolation** if the goal needs true multipass HDR bloom, actual depth-tested geometry, and control of draw scheduling. Compare the same scene, fixture, dimensions and user task. The reference research suggested this as the high-quality target, but the simpler version remains valid and should be the default until physical evidence and the art comparison support a switch.
3. **RealityKit** is a different architecture worth considering for mesh/rig/complex scenes. Do not recreate already successful procedural art as a mesh just because a new API exists.

Keep rendering simple before spending budget on secondary effects. One measured prototype is better than a list of optional dependencies. In a small iOS workout/interactive mascot application, the observed concerns were disconnected trail, incorrect relative limb perspective, a lit rectangular box under the character, overly sharp glowing limbs, and decorative effects competing with the primary data. The improvements came from attached geometry, localized floor treatment, controlled light, consistency and selective motion.

## What is verified vs what needs measurement

- Apple's documented MetalKit draw modes, frame-rate preference and paused state; SwiftUI timeline and accessibility settings; a readable upstream bloom implementation; the existence and declared licenses above. The original project-specific renderer and example reference clips are **not** public source here.
- A single shader can provide procedural depth cues, shadow and glow; a dedicated Metal view allows depth + post-pass composition. Exact step counts, reflection cost, internal resolution, GPU budget, physical energy, effect amplitudes, motion fidelity and OS fallback remain project/hardware-specific.
- Test performance with the [Apple Metal performance workflow](https://developer.apple.com/documentation/xcode/analyzing-the-performance-of-your-metal-app), [Metal debugger](https://developer.apple.com/documentation/xcode/metal-debugger), and [MTKView documentation](https://developer.apple.com/documentation/metalkit/mtkview). For alternative mesh-based work see [RealityKit interactive geometry](https://developer.apple.com/documentation/realitykit/generating-interactive-geometry-with-realitykit).

Research links are references, not recommendations to install external skills, run installers, or grant permissions. Check updates and provenance when choosing one, but reuse this mapping and the independent implementation guidance before searching again.
