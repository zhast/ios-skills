<div align="center">

# iOS Skillbook

**Twelve practical agent skills for designing, testing, and shipping native iOS apps.**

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

**Native graphics, real app screens, and usable release assets.** These are examples from actual projects, not generated mockups masquerading as shipping UI.

<img src="assets/readme/metal-zone-palette.png" alt="Five colorful dimensional heart characters in native Metal, with warm contact shadows in light mode and localized glowing limbs in dark mode" width="100%">

<sub>BeatMeter · Experimental native Metal renderer, five synthetic zone inputs in both appearances. [Character motion and graphics](skills/ios-character-motion/SKILL.md).</sub>

<table>
<tr>
<td width="33%" align="center"><img src="assets/readme/dirt-onboarding.png" alt="A mint axolotl peeks over a native interactive limit dial" width="84%"><br><sub>Interactive onboarding</sub></td>
<td width="33%" align="center"><img src="assets/readme/dirt-mascots.png" alt="Six illustrated characters in the actual native mascot picker" width="84%"><br><sub>Character system</sub></td>
<td width="33%" align="center"><img src="assets/readme/dirt-streak.png" alt="Native Dirt screen with a mascot celebration and fictional app limits" width="84%"><br><sub>Expressive progress</sub></td>
</tr>
</table>

Use the skills for [expressive characters](#native-characters-and-metal), [App Store assets](#app-store-screenshot-maker), or [real before-and-after UI](#real-project-examples). All project data shown here is synthetic; see [image provenance](assets/readme/SOURCE.md).

## The skills

| Skill | What it helps your agent do |
|---|---|
| ✦ [**Visual taste**](skills/ios-visual-taste/SKILL.md) | Refine hierarchy, consistent type, alignment, materials and visual coherence across an app. |
| ◇ [**Minimal UI**](skills/ios-minimal-ui/SKILL.md) | Make dense screens glanceable, simplify empty and error states, keep consent and actions clear. |
| 💫 [**Character motion & native graphics**](skills/ios-character-motion/SKILL.md) | Design expressive state-based motion, signal-locked animation, SwiftUI/Metal effects and measured performance. |
| ◫ [**Widgets & Live Activities**](skills/ios-widgets-and-live-activities/SKILL.md) | Build glanceable, interactive WidgetKit surfaces and verify real timeline behavior, appearance and lifecycle on devices. |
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

For a user-level installation, add `--scope user`. Pin a [published release](https://github.com/zhast/ios-skills/releases) with `--pin v1.1.1`, or review a skill first using `gh skill preview zhast/ios-skills ios-visual-taste`.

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

Each method uses the same 12 skill folders. The GitHub CLI and plugin layouts share a single source, and automated distribution tests check manifests, entrypoints and resource reachability. Earlier 11-skill releases were also tested from the public GitHub repository using GitHub CLI 2.96.0, Claude Code 2.1.321, and Codex CLI 0.180.0-alpha.5.1 with disposable project/profile installs. The skills CLI example follows its published documentation. The package adds no MCP servers or lifecycle hooks; normal agent permissions still apply. The screenshot composer runs locally with the macOS Swift toolchain; it does not require an external service.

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

> Use ios-widgets-and-live-activities and ios-character-motion to make a real interactive character widget. Reuse its art from the app, test the installed system surface and show what is verified on device versus still unproven.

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

### Native characters and Metal

The [character-motion skill](skills/ios-character-motion/SKILL.md) covers both simple hand-drawn characters and high-quality native graphics. The art brief comes first: recognizable silhouette, friendly expression, consistent perspective, distinct movement and a clear relationship to the UI.

<img src="assets/readme/metal-pulse-study.png" alt="Nine matched Metal frames comparing earlier heart-shaped echo, soft glow, and close echo for running, walking and cycling" width="100%">

<sub>Actual matched Metal render study at fixed phases and camera. Glow and trail alternatives change the feeling without changing the measured workout state.</sub>

<details>
<summary><b>Play the native motion study</b> · animation, fixed phases, recovery and light/dark comparison</summary>

<img src="assets/readme/metal-motion.webp" alt="Animated native Metal comparison: run, walk and cycle in separate lanes, with synthetic zone colors and a shared recovery pose" width="100%">

<sub>12-second silent animation from the native Metal study, compressed for the README (15 frames per second); not a performance benchmark.</sub>

<img src="assets/readme/metal-beat-phases.png" alt="Seven phase samples of the same synthetic 132 BPM beat, with timed expanding heart echoes" width="100%">

<img src="assets/readme/metal-recovery.png" alt="Eight transition samples for walking running and cycling, settling into the same friendly resting pose and returning to movement" width="100%">

<img src="assets/readme/metal-lighting-study.png" alt="Before and after comparison of lit-box background, localized shadow and restored glow-stick limbs in dark and light modes" width="100%">

The prototype advanced from a detached studio-like background to localized grounding, from bulky limbs to compact luminous strokes, and from indiscriminate decoration to contact-driven effects. A walking step emits a small ground ripple; a simplified cycle trail attaches to the rear wheel. Pause removes the prop through a transition rather than popping it off. Real-time Metal is an opt-in development study, not the default released renderer. These are simulator/native render studies, not a device energy benchmark.

</details>

**A lighter approach: original 2D mascots**

Dirt uses a shared illustrated character system: big rounded forms, simple recognizable faces, common outline weights, a small set of character-specific details, and expressions/props that change by state. The mascot participates in the task (holding the dial or celebrating progress), rather than sitting in an unrelated decorative frame. The UI remains usable when animation is disabled. The [mascot design recipe](skills/ios-character-motion/references/mascot-design.md) explains how to create and verify such characters without copying other apps' art.

### App Store screenshot maker

The [screenshot skill](skills/ios-app-store-screenshots/SKILL.md) starts with the real candidate, not a design mockup. Order a small set of distinct stories, capture each with reproducible demo data, and compose outside the UI. The native interface and numbers stay intact.

<img src="assets/readme/beatmeter-store-gallery.png" alt="Actual five-panel BeatMeter App Store gallery including demo heart rate, zone target, workout summary, history, and first-use Health setup" width="100%">

<sub>BeatMeter 1.0 · Five actual compositions from native iPhone captures, checked for two display slots. The sample readings and workout history are fictional.</sub>

**Try the bundled screenshot maker:** a real native screen on the left, a fresh composition produced by the included local tool on the right.

<table>
<tr>
<td align="center" width="50%"><img src="assets/readme/screenshot-native.png" alt="Unaltered native BeatMeter demo workout capture before composition" width="72%"><br><sub>01 · Actual native capture</sub></td>
<td align="center" width="50%"><img src="assets/readme/screenshot-composed.png" alt="Local screenshot maker composition with headline and subtitle outside the unchanged native UI" width="72%"><br><sub>02 · Generated panel, full UI preserved</sub></td>
</tr>
</table>

```sh
swift skills/ios-app-store-screenshots/scripts/compose_screenshot.swift \
  capture.png panel.png recipe.json > panel-receipt.json
```

[Recipe and validation workflow](skills/ios-app-store-screenshots/SKILL.md). The small dependency-free macOS compositor outputs a standard RGB PNG, exact UI rectangle and hashes. It does not capture or publish anything by itself. This simple example is a **new** tool demonstration, not the originally uploaded composition.

For simpler galleries, native captures alone can be the finished assets: the Dirt onboarding, progress and character-picker screens above are from its 1.0 review candidate. Its gallery was checked per device family rather than stretching the phone artwork onto iPad.

### Visual taste · matched teaching fixture

<img src="assets/readme/taste-before-after.png" alt="Original SwiftUI teaching fixture: cluttered walk recap versus aligned rounded duration, meaningful route visualization, and concise missing heart-rate and GPS-gap states" width="100%">

<sub>Original SwiftUI teaching fixture rendered on macOS with synthetic data, not a recorded iPhone or agent run. [Reproduce the fixture](examples/visual-taste/README.md).</sub>

Same facts, clearer hierarchy: one rounded duration style, a prominent route, fewer repeated labels, and honest missing readings.

### Car spotting · collectible garage

<table>
<tr>
<td width="50%" align="center"><img src="assets/readme/car-garage.png" alt="Car-spotting prototype with fictional garage and generated car illustration" width="70%"></td>
<td width="50%" align="center"><img src="assets/readme/car-album.png" alt="Prototype album of synthetic car pictures" width="70%"></td>
</tr>
</table>

Consistent visual roles across collection and gallery, with reusable cards, empty-state behavior and photo-picker verification.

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
