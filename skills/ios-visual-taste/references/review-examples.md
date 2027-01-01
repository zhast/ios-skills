# Cross-screen review

A repeatable visual critique is more helpful than “make it modern.”

| Observed issue | Correct the design decision | Prove the result |
|---|---|---|
| Live counter rounded, saved duration not | One semantic metric type role with the existing font design, size scaling and appropriate numeral alignment | Compare matching live, paused, recap and History values, including over-one-hour durations and largest Dynamic Type |
| Compact sheet looks fine, wide sheet has a black border or detached controls | Background belongs to the full scene; content width and actionable controls use the appropriate safe area | Same data on compact, expanded and landscape sizes |
| Every section is inside a separate card | Distinguish primary content with type and grouping; flat secondary rows and a single primary action | Thumbnail scan, full-size comparison and real navigation |
| Normal recap looks complete, no-reading recap is blank or generic | Preserve the shared hierarchy, use a neutral state, keep available metrics useful, omit nonexistent data | Missing-data with and without route, and real failure/retry |
| Decorative glow competes with legibility | Small local stage or rim, a restrained accent that encodes state | Light/dark and reduced-motion checks; enough contrast behind the HUD |

Do not prescribe a universal rounded font, monochrome palette, center alignment, or card ban. Apply the project's established visual vocabulary to meaningful changes.

For icon-specific craft, use a recognizable, visually distinct mark that works at small sizes before polishing materials; see the app icon design skill. For a tangible exercise, see the repository's [original native SwiftUI recap fixture](https://github.com/zhast/ios-skills/tree/main/examples/visual-taste) (not a production app or simulator claim).
