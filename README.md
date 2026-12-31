<div align="center">

# iOS Skillbook

**Seven practical agent skills for designing, testing, and shipping native iOS apps.**

For Codex, Claude Code, and other coding agents that support the `SKILL.md` format.

<img src="assets/readme/hero.png" alt="Actual native demo captures from Big Numbers, BeatMeter, Screen Time Roulette, and a car-spotting prototype" width="100%">

[**Browse skills**](#the-skills) · [**Quick start**](#quick-start) · [**Real examples**](#real-project-examples) · [**MIT License**](LICENSE)

</div>

Most agents can write SwiftUI. Getting the details right, proving the experience works and shipping the correct build is the harder part. These skills turn the recurring work behind real iOS projects into reproducible workflows.

## The skills

| Skill | What it helps your agent do |
|---|---|
| 🎨 [**App Store screenshots**](skills/ios-app-store-screenshots/SKILL.md) | Capture real app screens, compose a coherent gallery, validate dimensions and visual fidelity. |
| 🔎 [**Native UI verification**](skills/ios-ui-verification/SKILL.md) | Test the actual interactions, states, typography, accessibility and screenshots. |
| 📱 [**Adaptive iPhone & iPad layouts**](skills/ios-adaptive-layout/SKILL.md) | Fix letterboxing, awkward controls, rotation, split windows and keyboard overlap. |
| ⚡ [**Animation & scroll QA**](skills/ios-animation-performance/SKILL.md) | Detect repeatable stutters; fix the affected UI and measure again. |
| 🛫 [**TestFlight & signing**](skills/ios-testflight-release/SKILL.md) | Archive, sign, upload and verify the exact beta candidate. |
| ✅ [**App Store submission**](skills/ios-app-store-submission/SKILL.md) | Prepare screenshots, metadata, privacy disclosures and review notes; verify release status. |
| 🔐 [**Privacy & physical-device QA**](skills/ios-privacy-and-device-qa/SKILL.md) | Test permissions, HealthKit, Screen Time, camera and BLE without exposing real user data. |

Each link opens the actual reusable instructions, not a prompt gallery. The skills include concrete checks, example commands where useful, and links to authoritative documentation.

## Quick start

Clone the repository and copy whichever skill your project needs. For example, install the App Store screenshots skill for Codex:

```sh
git clone https://github.com/zhast/ios-skills.git
SKILLS="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$SKILLS"
DEST="$SKILLS/ios-app-store-screenshots"
test ! -e "$DEST" && cp -R ios-skills/skills/ios-app-store-screenshots "$DEST"
```

For another agent, review the chosen `SKILL.md` and place its directory in that agent's supported skills location. Install only the skills you need; the example above won't overwrite an existing skill.

Then give your agent a specific job:

> Use the ios-app-store-screenshots skill. Capture our actual release candidate with fictional demo data, return the composed gallery and validation results, and don't upload anything.

> Use ios-animation-performance to investigate the laggy transaction sheet. Measure the same interaction before and after the fix, without changing its visual design.

## Real project examples

These are actual project captures and release-workflow examples, with synthetic data. In-development apps are shown as prototypes, not as available or finished products.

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

### Screen Time Roulette · App Store creative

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
<td>Health permissions, readable live feedback, workout transitions and real-device verification.</td>
<td>Photo-picker state, reusable card layouts, persistence and empty-state testing.</td>
</tr>
</table>

For a runnable open-source component example, see the [SwiftUI subscription calendar](https://github.com/zhast/subscription-calendar), which uses a deterministic fixture and public simulator captures.

## How we use the skills

1. **Capture** the shipping UI with a deterministic fixture, not an approximation.
2. **Verify** gestures, visual states, accessibility and layout across relevant devices.
3. **Measure** animation and scrolling regressions after affected changes; reserve heavier profiling for release candidates.
4. **Ship** the exact tested build, keeping TestFlight, App Review and public release separate.

The skills are deliberately independent so you can add just one to an existing workflow. They generalize recurring production work; private app source, signing secrets, financial and health records, and customer data are not included.

## Contributing

Found a better way to capture shots, diagnose a SwiftUI hitch or avoid a painful release mistake? Open an issue or PR with a reproducible example. Keep instructions focused, verify changing platform requirements against official sources, and never include live credentials or personal data.

**If this saves you a release-night headache, give the repository a star.** Contributions and improvements are welcome.

[MIT License](LICENSE) · [Example image provenance](assets/readme/SOURCE.md)
