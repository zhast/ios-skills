# Continuous motion and lightweight native 3D

## Choose motion by its cause

| Need | Start with |
|---|---|
| One state property changes | A narrowly scoped value animation (`animation(_:value:)`) or explicit `withAnimation` around the intended state mutation. Preserve other layout and interaction. |
| Responsive gesture / interruptible position | An appropriate spring with measured settling and velocity continuity; avoid chaining unrelated timers. |
| A few qualitative expression states | `PhaseAnimator` with deliberate phases and a trigger; decide whether to loop, interrupt or return to neutral. |
| Authored multi-part one-shot reaction | `KeyframeAnimator` with separate tracks for pose/scale/offset and intentional follow-through; avoid heavy operations in its per-frame content. |
| Continuous idle motion, live phase or signal-locked geometry | A pausable `TimelineView(.animation(minimumInterval:paused:))` around an isolated vector Canvas or localized shader; evaluate a pure pose from elapsed time/rate rather than repeatedly mutating app state. |
| Complex 2D simulation or 3D materials/rig | Consider SpriteKit, RealityKit or Metal only once the native vector/compact shader solution is demonstrably insufficient. A designer-owned interactive rig may justify an explicitly approved third-party dependency; fixed animation playback is a poor fit for constantly changing live input. |

See [Apple's animation model](https://developer.apple.com/documentation/swiftui/animations), [phase and keyframe guidance](https://developer.apple.com/documentation/swiftui/controlling-the-timing-and-movements-of-your-animations), [animation schedule](https://developer.apple.com/documentation/swiftui/timelineschedule/animation%28minimuminterval%3Apaused%3A%29), and [Canvas](https://developer.apple.com/documentation/swiftui/canvas).

## In-app time-driven vector rig

Use a stable view identity around the render surface. Drive the schedule only while visible and active; the minimum interval is an upper bound on requested frequency, not a guaranteed 60/120 Hz. The display schedule is separate from sensor signal semantics. On each draw sample an elapsed-time or signal phase anchor (monotonic for actual rate integration; a timeline date is a display scheduling input rather than a monotonic clock). Derive body pose, expression, contacts, limb positions and secondary motion from that sample. Do not write `@State` every frame or create a new view identity/timer to retrigger the scene. Store event anchors only when events actually occur, and use fixed-time overrides for regression evidence.

Use a monotonic elapsed-time anchor (e.g. `ContinuousClock` where appropriate) for actual rate integration and interruption; the `TimelineView.Context.date` is a scheduling input, not a monotonic clock. Keep fixed-time overrides pure and choose explicitly how pause/resume freezes phase or catches up; reject unintended negative/large phase jumps after a clock change.

In multitrack acting, distinguish a **passing** key (preserve intended incoming/outgoing slope through it) from a deliberately stopped key or hold. A contact may legitimately change velocity; do not zero every endpoint or smooth away impact. Delayed appendages/counter-motion may sample a bounded earlier parent pose, but planted feet and held props remain constrained to their world-space contact; check joints and arcs after the delay. Clip pupil motion within each local eye, keep lid/face details coherent through closed/open states, and lead with posture/ears on characters without eyes.

If a deformation is described as area-preserving, a positive local 2D affine scale requires `sx * sy = 1`; for `sy`, that means `sx = 1 / sy`. An idealized 3D affine volume preserves `sx * sy * sz = 1` (equal lateral scales would be `1 / sqrt(sy)`). Real art and rigged geometry may intentionally depart from these approximations; do not call a stylistic exponent exact volume preservation.

Draw normalized paths inside Canvas with a saved/copyable local graphics context for each transform group:

- Keep habitat, floor, camera and surrounding UI in world space. Translate to the character anchor, apply body lean and a modest volume-preserving squeeze/stretch in body space around a deliberate contact pivot, then draw the body.
- Each limb, ear, tail or face detail inherits the appropriate local body/head transform, then applies its own pivot and phase lag. Draw controlled back/body/front layers; each component has a single owner. Never draw the original static front limb underneath a replacement animated overlay.
- Facial detail and belly/tongue markings must stay inside the intended visible silhouette as deformation varies. Clip or mask only the detail that belongs inside the body, not intentionally external appendages. Use analytic overlap, breathing and damped impulse effects sparingly; avoid a full-card rotation that moves habitat, floor and shadows together.
- An immediate-mode Canvas may reduce view-tree overhead for complex decoration, but individual Canvas paths are not independently interactive/accessibility elements. Keep real controls, critical labels and semantics native outside it. Choose one localized distortion/layer shader only if actual art benefits; group/rasterize drawing only when measured benefit justifies added texture and memory cost.

Measure representative app motion before selecting frame caps, and let cadence slow on lower-power hardware. Stop drawing while inactive/offscreen or covered, without stopping real domain/session logic. Resume the correct phase or neutral pose instead of replaying stale events. Respect reduced motion and thermal/power gating. A continuously animated SwiftUI vector scene does not imply a WidgetKit surface will execute the same schedule.

## One clock, many effects

Model continuously evolving phase separate from display timing. Use a monotonic clock. With an evolving rate in cycles/second, store a phase and timestamp anchor; on new rates integrate the old rate up to the anchor, then re-anchor with the same phase and apply smoothing to rate. One animation tick derives the pose, secondary pulse, glow and effect progress; it does not create independent timers. Make state evaluation a pure function where possible. Do not fabricate data during a stale signal: freeze, transition to neutral or display missing data deliberately.

For a pulse-driven character, a starting envelope can be anticipation near 0–6% of a cycle, one main squash/expansion near 6–16%, damped settle, a smaller secondary motion and rest. Tune against actual art; cap amplitude at high rates. Keep the apparent volume roughly consistent and avoid a sudden phase jump. Bounded expanding rings may use a small ring buffer of birth times, with radius easing outward while opacity and stroke width decay. When changing state/tint, transition independently of continuous phase; queue or smoothly interrupt rather than restarting abruptly.

## A compact procedural hero

Begin by making the unanimated scene convincing. Rounded SDF volumes (or actual rounded geometry) should shade through a turn, with one clear key light, soft fill, small specular and a deliberate rim. Ground the model with a localized contact shadow, subtle ambient occlusion or cheap analytic approximations. Preserve dark facial features and readable silhouette; don't indiscriminately make every feature emissive. Match camera and transforms for body, appendages, prop, plane, trail and glow.

Prefer bounding the rendered rect and march cost. For one small hero, 48–64 maximum SDF steps with early exit and fewer steps for degraded quality are reasonable experimental starts, not portable FPS guarantees. Use antialiasing at silhouette edges. Test precision, color space and clipping on the actual pipeline; don't claim HDR or multipass bloom from an ordinary single `colorEffect`.

## When multipass is justified

A native Metal scene can render into a linear HDR color target (such as `rgba16Float`) plus depth when supported. Composite selectively:
1. Render the opaque character and environment. When combining raymarched and rasterized surfaces, derive ray-hit depth using the same projection as raster geometry; test depth conventions and overlap.
2. Draw a perspective-correct effect strip with appropriate depth testing and blending; consider disabling depth writes for translucent geometry and preserving occlusion. Do not fake a 3D trail with screen-space offsets.
3. Extract bright values with a soft knee before downsampling so thin bright accents survive. A small down/up mip chain or independently implemented Dual-Kawase-style bloom can be cheaper than large separable blurs. Composite in linear space, tone map, and keep saturation and whites controlled. Do not add EDR, reflection rays or volumetrics unless their actual value and energy cost justify them.

For a cycling or moving effect, store bounded world-space trail samples (position, age, height/width) and advect in a consistent direction if the hero is treadmill-centered. Weld the leading edge to the intended attachment on each frame; project with the shared camera. Let height, alpha and emissions taper by age. For a light wall, align the bright top filament to the desired rear-wheel height, with its base on the ground; it must not float or detach as the pose changes. Skip emissions at tiny spacing or zero motion; decay speed and age existing samples after a pause so the effect fades naturally. For footfalls, emit small localized ground ripples at actual contact timings rather than a continuous skid when walking.

## Art corrections from real renderer iteration

- Compare emissive limbs at fixed poses, first without bloom, then with a narrow pale core and color-matched soft falloff. Keep the limb length, body attachments and projected thickness coherent. If a thin accent disappears after downsampling, inspect the prefilter/bright mask before increasing all emission. Keep face detail opaque/non-emissive. Check against both actual UI background colors: reflected light on dark should be localized to contacts, while light backgrounds need a soft grounding shadow. The hero surface and glow must blend into the parent background without a rectangular lit stage.
- Give walking, running and cycling different contact models. Walk alternates planted feet with modest bob and heel-contact ripples; run has more lean, a flight interval and sparse fading footprints; cycle uses stable body-space hand/pedal anchors, phase-locked wheels and a perspective-correct trail. Do not equate heart-rate BPM with actual sensed cadence unless cadence is measured: derive a plausible *decorative* rhythm from the shared beat clock and label it as such.
- A pause is a real state transition: let the gait settle, remove the vehicle/trail progressively as the character lands, then use one friendly recovery pose across activities. A short landing around 400 ms was useful in one prototype, not a universal duration. Age existing particles and stop emitting until active again; do not trigger a new heartbeat/step by resetting a paused or stale clock.
- Review matched fixed frames of one variable at a time: same geometry with earlier echo vs soft bloom vs close echo; front, side and rear wheel attachment; light/dark floor treatment; and the full pause/restart sequence. Use the result to remove effects rather than accumulating more. Keep experimental renderer selection distinct from the ordinary release configuration, with tested SwiftUI fallback and a physical device promotion gate.

## Evidence and acceptance

- Unit-check phase continuity after rate changes; bounded event histories; transition interruption; trail minimum spacing, attachment, age and pause fade; deterministic scene inputs.
- Fixed-time preview frames at phase 0, anticipation, peak, settle, second pulse, rest, plus start/mid/end transition. Include front, side and back to reject fake card flips; compare all scene states and light/dark.
- Record the actual simulation at several representative rates with the same fixture, scene size and hardware, then inspect motion and frame gaps. Use Instruments Game Performance / Metal System Trace and frame capture on physical hardware. Profile a sustained representative session (e.g. 5-minute frame pacing and longer energy run when justified). Confirm no draw submissions while inactive, offscreen or without need. Reduce Motion, flashing controls and degraded quality must not destroy semantics.
- Measure, don't claim: 60 Hz, 4 ms hero GPU, 30 Hz fallback, ~48 points, 2–3 bloom levels and similar values are tuning starting points from a real prototype brief. Pick budgets for the app and oldest supported hardware; no guarantee comes from a simulator.

Primary references: [TimelineView](https://developer.apple.com/documentation/swiftui/timelineview), [MTKView](https://developer.apple.com/documentation/metalkit/mtkview), [tone mapping](https://developer.apple.com/documentation/metal/performing-your-own-tone-mapping), [Metal performance analysis](https://developer.apple.com/documentation/xcode/analyzing-the-performance-of-your-metal-app), [Reduce Motion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion), [Dim Flashing Lights](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilitydimflashinglights).

## A shader compiles but is visually black or unchanged

- Confirm actual deployed OS/toolchain supports the SwiftUI shader API (iOS 17+), the `.metal` file is in the correct target and the `ShaderLibrary` function name corresponds to its exact exported `[[ stitchable ]]` function.
- A color effect uses an MSL signature of the form `[[ stitchable ]] half4 function(float2 position, half4 color, ...)`. SwiftUI supplies user-space position and premultiplied source color. A distortion effect returns `float2`; a layer effect uses `SwiftUI::Layer` from the SwiftUI Metal header. Match the exact argument types and order for the chosen modifier; e.g. `.float2(size)` maps to `float2` and `.color(color)` to a premultiplied `half4` representation; verify the SwiftUI argument API and SDK. Do not pass a mismatched vector/uniform or reinterpret points as pixels.
- Reduce to a trivial visible color result, then restore one parameter/effect at a time. Preserve premultiplied alpha; debug finite range, clipping, coordinates, render rect and time. For layer/distortion effects, correctly bound `maxSampleOffset` if sampling away from the destination (a too-small value can cut off the effect; avoid an unnecessarily enormous value).
- Check if the view is actually SwiftUI-rendered: UIKit/AppKit-backed content may not be representable in the filtered layer. Confirm that test frame/time visibly changes; do not pass on a black/blank render. Use an original minimal fixture and Xcode Metal capture/validation where applicable, then record actual frames at the affected size and device.

References: [SwiftUI colorEffect signature](https://developer.apple.com/documentation/swiftui/view/coloreffect%28_%3Aisenabled%3A%29), [Shader](https://developer.apple.com/documentation/swiftui/shader), [layerShader and sampling](https://developer.apple.com/documentation/swiftui/graphicscontext/filter/layershader%28_%3Amaxsampleoffset%3A%29).
