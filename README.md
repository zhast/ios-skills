<div align="center">

# iOS Skillbook

**Eleven practical agent skills for designing, testing, and shipping native iOS apps.**

For Codex, Claude Code, and other coding agents that support the `SKILL.md` format.

[**Install**](#install) · [**See it work**](#see-it-work) · [**Browse skills**](#the-skills) · [**Real examples**](#real-project-examples) · [**MIT License**](LICENSE)

</div>

**Add the full skillbook to your Codex project** (GitHub CLI, preview):

```sh
gh skill install zhast/ios-skills --all --agent codex
```

**Or choose an agent and skills interactively** ([skills CLI](https://github.com/vercel-labs/skills)):

```sh
npx skills add zhast/ios-skills
```

Most agents can write SwiftUI. Getting the design right, proving the experience works, and shipping the exact build are harder. These are the workflows we use to do all three. The GitHub README and the skill folders are the maintained source; the former static site redirects here.

## See it work

> Use ios-visual-taste and ios-minimal-ui to refine our saved workout and missing-heart-rate screens. Keep the behavior and consent intact. Show matched before/after captures and test large text.

<img src="assets/readme/taste-before-after.png" alt="Original SwiftUI teaching fixture: cluttered walk recap versus aligned rounded duration, meaningful route visualization, and concise missing heart-rate and GPS-gap states" width="100%">

<sub>Original SwiftUI teaching fixture rendered on macOS with synthetic data, not an iPhone screenshot or a recorded agent run. [Reproduce the example](examples/visual-taste/README.md).</sub>

Same facts, clearer hierarchy: one rounded duration style, a prominent route, fewer repeated labels, and honest missing readings. The skills also require checking the real app at larger text sizes. See more [real project examples](#real-project-examples) below.

## The skills

| Skill | What it helps your agent do |
|---|---|
| ✦ [**Visual taste**](skills/ios-visual-taste/SKILL.md) | Refine hierarchy, consistent type, alignment, materials and visual coherence across an app. |
| ◇ [**Minimal UI**](skills/ios-minimal-ui/SKILL.md) | Make dense screens glanceable, simplify empty and error states, keep consent and actions clear. |
| 💫 [**Character motion & native graphics**](skills/ios-character-motion/SKILL.md) | Design expressive state-based motion, signal-locked animation, SwiftUI/Metal effects and measured performance. |
| ◉ [**App icon design**](skills/ios-app-icon-design/SKILL.md) | Explore original vector marks, test small-size silhouettes and validate native icon appearances. |
| 🎨 [**App Store screenshots**](skills/ios-app-store-screenshots/SKILL.md) | Capture real app screens, compose a coherent gallery, validate dimensions and visual fidelity. |
| 🔎 [**Native UI verification**](skills/ios-ui-verification/SKILL.md) | Test the actual interactions, states, typography, accessibility and screenshots. |
| 📱 [**Adaptive iPhone & iPad layouts**](skills/ios-adaptive-layout/SKILL.md) | Fix letterboxing, awkward controls, rotation, split windows and keyboard overlap. |
| ⚡ [**Animation & scroll QA**](skills/ios-animation-performance/SKILL.md) | Detect repeatable stutters; fix the affected UI and measure again. |
| 🛫 [**TestFlight & signing**](skills/ios-testflight-release/SKILL.md) | Archive, sign, upload and verify the exact beta candidate. |
| ✅ [**App Store submission**](skills/ios-app-store-submission/SKILL.md) | Prepare screenshots, metadata, privacy disclosures and review notes; verify release status. |
| 🔐 [**Privacy & physical-device QA**](skills/ios-privacy-and-device-qa/SKILL.md) | Test permissions, HealthKit, Screen Time, camera and BLE without exposing real user data. |

Each link opens the actual reusable instructions, not a prompt gallery. The skills include concrete checks, example commands where useful, and links to authoritative documentation. The motion and icon guides preserve our [curated graphics research](skills/ios-character-motion/references/research.md) and [logo workflow research](skills/ios-app-icon-design/references/research.md), so agents can make informed choices without rediscovering the same tools. [Read the independent modern-iOS follow-up and verification notes](RESEARCH.md).

## Install

Choose **one** installation method to avoid duplicate skill names. The GitHub CLI installs to a project by default; install a single skill instead of the full collection if you prefer.

**GitHub CLI** ([preview documentation](https://cli.github.com/manual/gh_skill_install)):

```sh
gh skill install zhast/ios-skills --all --agent codex
gh skill install zhast/ios-skills ios-visual-taste --agent claude-code
```

For a user-level installation, add `--scope user`. Pin a [published release](https://github.com/zhast/ios-skills/releases) with `--pin v1.0.1`, or review a skill first using `gh skill preview zhast/ios-skills ios-visual-taste`.

**Skills CLI** ([documentation](https://skills.sh/docs), requires Node.js 22.20 or newer):

```sh
npx skills add zhast/ios-skills
npx skills add zhast/ios-skills --skill ios-visual-taste -a codex
```

This third-party CLI supports interactive selection and collects anonymous install statistics by default; see its [telemetry documentation](https://github.com/vercel-labs/skills#telemetry) for opt-out.

**Codex plugin:** On versions with the `codex plugin` commands, add the repository as a marketplace and install the package:

```sh
codex plugin marketplace add zhast/ios-skills
codex plugin add ios-skillbook@ios-skillbook
```

Or select iOS Skillbook from the registered marketplace in the desktop Plugins Directory. [Codex plugin documentation](https://developers.openai.com/codex/plugins/build).

**Claude Code plugin:**

```text
/plugin marketplace add zhast/ios-skills
/plugin install ios-skillbook@ios-skillbook
```

Invoke a bundled skill as `/ios-skillbook:ios-visual-taste` or ask the agent to use `ios-skillbook:ios-visual-taste`. A manually installed skill uses its unprefixed name. [Claude Code plugin documentation](https://code.claude.com/docs/en/plugin-marketplaces).

Each method uses the same 11 skill folders. Verified from the public GitHub repository with GitHub CLI 2.96.0, Claude Code 2.1.321, and Codex CLI 0.180.0-alpha.5.1: all 11 skills and their resources downloaded, and both plugin hosts found all 11. The GitHub CLI test used a disposable project (system-wide lock-file recording was restricted). The plugin tests used disposable profiles. The skills CLI example follows its published documentation. The package adds no MCP servers or lifecycle hooks; normal agent permissions still apply.

<details>
<summary>Manual installation</summary>

Clone the repository and copy whichever skill your project needs. For example, install the App Store screenshots skill for Codex:

```sh
git clone https://github.com/zhast/ios-skills.git
SKILLS="$HOME/.agents/skills"
mkdir -p "$SKILLS"
DEST="$SKILLS/ios-app-store-screenshots"
test ! -e "$DEST" && cp -R ios-skills/skills/ios-app-store-screenshots "$DEST"
```

This is the current [Codex user-level skill directory](https://developers.openai.com/codex/skills). For a project-scoped installation instead, use that project's `.agents/skills` directory. Copy the entire chosen skill folder, including `references/` and `scripts/` when present. Restart the client if skill discovery doesn't refresh; look for the name in the skill selector or use `$ios-app-store-screenshots` explicitly.

For Claude Code use its [documented skill directories](https://code.claude.com/docs/en/skills): `~/.claude/skills` for your user, or `.claude/skills` inside the project. Other agents may use different paths; review their instructions. Install only the skills you need; the example above won't overwrite an existing skill.

</details>

### Try these tasks

> Use the ios-app-store-screenshots skill. Capture our actual release candidate with fictional demo data, return the composed gallery and validation results, and don't upload anything.

> Use ios-visual-taste and ios-minimal-ui. Compare the live, saved, missing-data and error screens using the actual app. Standardize its typography and layout; keep missing data and consent honest. Show the before/after screenshots.

> Use ios-animation-performance to investigate the laggy transaction sheet. Measure the same interaction before and after the fix, without changing its visual design.

## Real project examples

These real project captures use synthetic data. In-development apps are shown as prototypes, not as available or finished products.

### Big Numbers · Native spending UI

<table>
<tr>
<td width="48%" align="center"><img src="assets/readme/big-numbers-light.png" alt="Big Numbers spending preview in light mode" width="44%"> <img src="assets/readme/big-numbers-dark.png" alt="The same Big Numbers preview in dark mode" width="44%"><br><sub>Native iPhone preview · Light and dark</sub></td>
<td width="52%" align="center"><img src="assets/readme/big-numbers-wide.png" alt="Big Numbers display-adaptive landscape preview with spending totals across three columns" width="100%"><br><sub>Expanded simulator display · Intentional adaptive layout</sub></td>
</tr>
</table>

The UI verification and adaptive-layout skills check both appearance modes and multiple display sizes, not just a single hand-picked screenshot.

**Actual performance example:** a matched simulator test of the transaction sheet with 120 synthetic purchases found a repeatable interruption in central motion. Grouping transactions once and lazily rendering day groups reduced the measured work while retaining native sheet gestures.

| Before | After |
| :--- | :--- |
| 5.164 s mean XCTest time per expand/collapse pair | **3.493 s** |
| 102 ms largest observed central-motion update interval | **40 ms** |

These are local simulator observations, not physical-device frame-rate guarantees. XCTest time includes gesture synthesis and idle waits.

### Screen Time Roulette · early native gallery

<table>
<tr>
<td width="50%" align="center"><img src="assets/readme/roulette-limits.png" alt="The actual native screen-time limits dashboard in the simulator" width="72%"><br><sub>01 — Native capture, reproducible demo fixture</sub></td>
<td width="50%" align="center"><img src="assets/readme/roulette-store.png" alt="Illustrative App Store gallery panel assembled from the real native dashboard screenshot" width="72%"><br><sub>02 — Designed App Store gallery panel</sub></td>
</tr>
</table>

The screenshot workflow keeps the real product UI as the source, builds marketing compositions around it, and validates the resulting export sizes. This is a prepared gallery concept, not a claim of a submitted or live listing.

### Other projects in development

<table>
<tr>
<th width="50%">BeatMeter · workout zones</th>
<th width="50%">Car spotting · collectible garage</th>
</tr>
<tr>
<td align="center"><img src="assets/readme/beatmeter-workout.png" alt="BeatMeter synthetic run showing 136 beats per minute and Zone 2" width="43%"> <img src="assets/readme/beatmeter-summary.png" alt="Synthetic run summary with time in heart-rate zones" width="43%"><br><sub>Native demo workout and summary</sub></td>
<td align="center"><img src="assets/readme/car-garage.png" alt="Car-spotting prototype with a fictional garage and generated car illustration" width="43%"> <img src="assets/readme/car-album.png" alt="Prototype album of synthetic car pictures" width="43%"><br><sub>Demo collection and photo album</sub></td>
</tr>
<tr>
<td>A focused character and consistent zone/metric hierarchy; expressive motion should be synchronized to live data. SwiftUI versus Metal is a measured choice, not a style choice.</td>
<td>Consistent visual roles across collection and gallery, with reusable cards, empty-state behavior and photo-picker verification.</td>
</tr>
</table>

For a runnable open-source component example, see the [SwiftUI subscription calendar](https://github.com/zhast/subscription-calendar), which uses a deterministic fixture and public simulator captures.

## How we use the skills

1. **Design** a coherent hierarchy and state language, then remove distractions without hiding meaning.
2. **Capture** the actual UI with a deterministic fixture, not an approximation.
3. **Verify** gestures, visual states, accessibility and layout across relevant devices.
4. **Measure** animation and scrolling regressions after affected changes; reserve heavier profiling for release candidates.
5. **Ship** the exact tested build, keeping TestFlight, App Review and public release separate.

The skills are deliberately independent so you can add just one to an existing workflow. They generalize recurring production work; private app source, signing secrets, financial and health records, and customer data are not included.

## Contributing

Treat this as a living skill library, not a collection of prompts. After real usage, identify advice that was ignored, redundant, misleading or missing. If a recurring task exposed a gap, add the smallest useful decision rule, example or tested helper to the closest existing skill. Remove stale or duplicated guidance; keep specialized skills that still serve a distinct real task. A design or accessibility fix must improve the actual experience, not merely pass a test.

Open an issue or PR with reproducible evidence. Keep one canonical source for each rule, link optional references at their point of use, verify changing platform requirements against official sources, and test changed helpers/packaging. Never include live credentials, private app code, personal data or unapproved screenshots. Release updates as a versioned snapshot; avoid extra websites or duplicate documentation.

**If this saves you a release-night headache, give the repository a star.** Contributions and improvements are welcome.

[MIT License](LICENSE) · [Example image provenance](assets/readme/SOURCE.md)
