# iOS Skillbook — Open-source iOS agent skills

Practical skills for Codex, Claude Code and other coding agents to design, test and ship native iOS apps with SwiftUI. These are generalized workflows distilled from recurring product development and release work, not a dump of any app's private runbooks or source code.

[Browse iOS Skillbook](https://zhast.github.io/ios-skills/) · [MIT license](LICENSE)

| Skill | Use it for |
|---|---|
| [App Store screenshots](skills/ios-app-store-screenshots/SKILL.md) | Capture native screens with deterministic demo data, compose a coherent store gallery, and validate upload dimensions and image fidelity. |
| [Native UI verification](skills/ios-ui-verification/SKILL.md) | Validate real gestures, typography, snapshots, accessibility and empty/error states after SwiftUI or UIKit edits. |
| [Adaptive iPhone & iPad layouts](skills/ios-adaptive-layout/SKILL.md) | Diagnose cramped, letterboxed or misplaced controls across orientations, window sizes, compact phones and expanded displays. |
| [Animation & scroll QA](skills/ios-animation-performance/SKILL.md) | Detect repeatable visual stutters after UI changes with calibrated frame evidence and small, change-triggered regression tests. |
| [TestFlight & signing](skills/ios-testflight-release/SKILL.md) | Prepare, verify and upload a precise iOS candidate using the project's established signing and build-number workflow. |
| [App Store submission](skills/ios-app-store-submission/SKILL.md) | Prepare honest metadata, privacy and review materials, choose the exact build and verify submission or release stages. |
| [Privacy & physical-device QA](skills/ios-privacy-and-device-qa/SKILL.md) | Validate permission-dependent and hardware workflows carefully, without accessing personal data or confusing simulated behavior with real evidence. |

## Get started

Open any `SKILL.md` directly or clone this repository and review the skill before adding it to your agent's supported skills directory. For Codex on a Mac, for example:

```sh
git clone https://github.com/zhast/ios-skills.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
# Install only the skill you choose. Do not overwrite an existing folder.
DEST="${CODEX_HOME:-$HOME/.codex}/skills/ios-app-store-screenshots"
test ! -e "$DEST" && cp -R ios-skills/skills/ios-app-store-screenshots "$DEST"
```

Then ask your agent to use the skill, for example: “Use the ios-app-store-screenshots skill to capture our actual release candidate with synthetic data; return a gallery and validation results, without uploading anything.”

## Principles

- Capture the shipping UI, not approximations.
- Prove the actual user flow, not merely a successful build.
- Tune performance checks to affected changes; test devices at release gates.
- Keep testing, TestFlight, App Review and public release separate.
- Scope sensitive operations to explicit authorization; never publish secrets or personal data.

The documentation website includes indexable, illustrated guides for all seven skills, plus a case study using [actual native simulator captures](https://github.com/zhast/subscription-calendar/tree/9612e4a882137c05fb44337063a2bf69d1b05964/Docs) from the public calendar demo. Data in those images is fictional; the original captures are unchanged, and diagrams are labeled illustrative. Each skill contains focused instructions, example commands where useful and links to current official documentation. Platform requirements change, so verify live store requirements rather than relying on a fixed device matrix. The collection contains no production app source, private identifiers, keys, customer data or private screenshots. Scripts are local-only unless the operator deliberately invokes an external release workflow.

## Contributing

Contributions are welcome. Prefer practical, evidence-driven instructions and reproducible, synthetic examples. Explain how you verified a change and include links to official sources for platform-specific requirements. Keep the scopes distinct and avoid duplicating the agent's generic instructions.

## Build the documentation site

Run `python3 tools/build_docs.py` from the repository root after editing a skill. GitHub Pages serves the static `docs/` directory; no scheduled CI workflow is required.
