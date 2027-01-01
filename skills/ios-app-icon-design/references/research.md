# Logo and app-icon workflow: researched references

This shortlist consolidates earlier agent-assisted X/GitHub research and a native icon exploration. Repository availability and declared licenses were checked against their GitHub records on December 31, 2026. Popularity is not proof of design quality; screenshots and asset rights vary. The skill itself is original, not a redistribution of external code, logos, or reference-library assets.

## Strongest pairing

| Resource | Use | Caveat |
|---|---|---|
| [Kaan Kızıltuğ — logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) (MIT) | Brief → concept families → monochrome SVG → optical testing; [concept sheet](https://github.com/kaankiziltug/logo-design-skill/blob/main/docs/images/pulsewave-concepts.png) and [size test](https://github.com/kaankiziltug/logo-design-skill/blob/main/docs/images/test-sheet.png). [Launch post](https://x.com/kaankiziltug/status/2104228209164509564). | Strong process reference; export helpers may generate rounded preview assets, not necessarily Apple production-ready masters. Existing logo library is a study resource, not ownership clearance. |
| [giginet — apple-icon-composer-skill](https://github.com/giginet/apple-icon-composer-skill) (Apache-2.0) | Layered `.icon` package, schema and asset validation, actual rendering through Apple `ictool`. | Requires appropriate Xcode/Icon Composer and dependency tooling; verify exact SDK options and actual renders rather than accepting a JSON/schema pass alone. |

In a previous icon exploration these two methods were the useful combination: generate multiple original geometric concepts, eliminate weak silhouettes in monochrome and at small sizes, then package and render the selected composition using Apple's actual renderer. More installed skills did not improve the result.

## Other options and when to skip

- [neonwatty/logo-designer-skill](https://github.com/neonwatty/logo-designer-skill) (MIT): original SVG concept parallelism and review sheets. Review instructions before use; never follow any advice to skip actual permission checks.
- [Code with Beto skills](https://github.com/Code-with-Beto/skills) (MIT) and [SnapAI](https://github.com/Code-with-Beto/snapai): useful for rough image exploration, not proof of vector craft or rights. User-chosen image provider/cost matters; not necessary for an original vector mark.
- [Jaksenc/icon-design](https://github.com/Jaksenc/icon-design) (MIT): small UI icon optical checks transfer to logo review; product icon-system guidelines are not a brand style mandate.
- [xzhih/app-icon-skill](https://github.com/xzhih/app-icon-skill): layered/rendered appearance and comparison ideas, no declared license confirmed, study only; do not copy code or distribute assets.
- Optional image-to-vector research can inform a concept, but use original geometry and keep editable SVG/paths. Hosted vectorizers or image API providers need separate authorization where relevant. Don't rely on engagement metrics or generic glossy results.

For build output, [Apple app-icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons) and [Icon Composer](https://developer.apple.com/icon-composer/) are the authoritative current references. Verify the actual renderer and device appearance at release. Perform independent trademark/confusion review; don't copy existing product marks, and do not treat reference galleries as licensed asset catalogs.

No external tool installation or script execution is required by this repository. If a particular tool is genuinely helpful, review and pin the exact revision and retain its required license/notices for any authorized reuse.
