# Build an original, expressive mascot system

A character is a reusable visual component, not a collection of loosely related illustrations. Pick the expression at the scale users actually see, then make the art support the task.

## Art direction before rendering

1. Design a few distinct original silhouettes in flat color. Prefer one dominant rounded form, two or three recognizable species/identity details, and a small stable face (eyes with a deliberate gaze, a readable mouth, optional cheeks). Check the silhouette and facial expression at 24–48 pt as well as at hero size. Do not imitate a distinctive existing mascot's shapes, face, palette, props, or costume.
2. Establish one visual language: proportions, outline weight or material, palette, highlights, crop, negative space and expressive exaggeration. Keep the facial features local to the head/body transform; stable eyes should not drift on a squash or camera turn. For dimensional characters, decide which features remain flat (e.g. luminous doodle limbs) versus true volumes, and resolve depth/attachment before adding bloom.
3. Draw a small state board. Neutral/ready, active/focused, success, gently concerned, and recovering are different jobs. For success, temporary confetti or a single celebratory prop can be enough; for recovery, bend the body and brace the hands, gently breathe with open friendly eyes. Avoid confusing exertion with sadness or sleep. Keep all states recognizable even in a static frame.
4. Make the character interact with the feature: grasp a native dial, mark progress, celebrate a completed goal, run or cycle during an activity. Align contact points to the control geometry and shared camera, not hard-coded screen percentages. Keep text, tap targets and VoiceOver semantics in real native controls. A mascot should not be an accessibility-only action or the only way a critical status is communicated.

## Implementation choices

- For vector-like cartoons, author normalized geometry with SwiftUI Shape/Path/Canvas or original SVG/PDF assets. Centralize pose and expression tokens (eye shape/gaze, mouth, body lean, accessory visibility) so a change in species or state does not silently fork the visual language. Layer back silhouette, body/details, face, front paws/props; inspect intersections during transitions.
- Prefer SwiftUI/Canvas for expressive 2D and simple state changes. A rendered bitmap can work for original authored art when vector geometry is insufficient; keep art rights and source provenance. Use Metal only where real lighting, depth, procedural geometry or postprocessing contributes meaningfully. Read [native-rendering.md](native-rendering.md) for the latter.
- Tie joy or energy to the domain's actual state. A pulse, stride/contact event, progress threshold or successful action can trigger a pose/motion. Do not imply a sensor is connected or a goal achieved when data is missing. Keep a neutral understandable reduced-motion mode.
- When multiple characters share a scene, keep a lightweight common rendering contract rather than copying every path and animation per character. A new character should differ in meaningful shape and expression, not merely hue; the same control and layout should still work with the widest/tallest character.

## Visual acceptance board

Use device-sized native captures from synthetic fixtures, with a constant camera and scale. Compare a bare silhouette, actual face, in-context hero, small badge and all meaningful state transitions. Compare running vs walking at a matched phase; check that cadence/contact and body lean communicate different activities; verify front/side/back when a model rotates. For a prop transition, sample start, midpoint, settled recovery and restart. For lighting, compare light and dark at the same pose with no extra effects, grounded character, and final emissive treatment. The best result may be the least decorated one.

Reject clipping, disconnected limbs, over-bright eyes, pupils that float on turns, decorative backgrounds that look like separate panels, duplicate text, or motion that obscures the action. Capture a real recording to review ease, continuity and pacing; use fixed frames for art and geometry review, never as proof of animation smoothness. Test largest supported text, compact screens and alternative appearance. Keep any screenshot shared outside the project free of real accounts and personal inputs.
