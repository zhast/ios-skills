"""Original HTML/CSS diagrams and public, unaltered simulator captures."""
from html import escape

SOURCE = "https://github.com/zhast/subscription-calendar/tree/9612e4a882137c05fb44337063a2bf69d1b05964/Docs"
SKILLS = {
    "ios-app-store-screenshots": ("App Store screenshots", "Capture native screens, compose a coherent store gallery, and verify upload dimensions and fidelity.", "Capture", "A real capture becomes a marketing layout. Keep the screen itself unchanged."),
    "ios-ui-verification": ("Native UI verification", "Check interactions, typography, snapshots, accessibility, empty and error states.", "Verify", "Compare real light and dark appearances, then exercise the native editor with a deterministic fixture."),
    "ios-adaptive-layout": ("Adaptive iPhone & iPad layouts", "Diagnose cramped, letterboxed or misplaced controls across window sizes and orientations.", "Verify", "A compact layout and a wide layout need intentional placement, rather than scaling a phone-sized interface into the middle."),
    "ios-animation-performance": ("Animation & scroll QA", "Detect repeatable visual stutters with calibrated frame evidence and change-triggered tests.", "Verify", "An illustrative sequence shows a long hold followed by a jump. Measure repeated motion at the target display cadence before drawing conclusions."),
    "ios-testflight-release": ("TestFlight & signing", "Prepare, verify and upload the exact signed candidate with a recorded build number.", "Ship", "These are distinct release states. Uploading an archive is not proof that testers can install it."),
    "ios-app-store-submission": ("App Store submission", "Prepare honest metadata, privacy and review materials, then verify review and release stages.", "Ship", "Make the submission checklist an explicit gate; confirm each requirement against the actual current build."),
    "ios-privacy-and-device-qa": ("Privacy & device QA", "Validate permission-dependent and hardware workflows without exposing personal data.", "Verify", "Separate the synthetic fixture from the opted-in physical-device test. A simulator pass is not evidence of sensor access."),
}

def photo(name, prefix, alt):
    return f'<img src="{prefix}assets/examples/calendar-{name}.png" width="1206" height="2622" loading="lazy" alt="{escape(alt, quote=True)}">'

def visual(slug, prefix=""):
    if slug == "ios-app-store-screenshots":
        return f'''<div class="visual gallery-visual"><span class="vis-label">REAL CAPTURE → COMPOSITION</span><div class="gallery-pair"><div class="gallery-original">{photo("light", prefix, "Unaltered native calendar screenshot")}</div><span class="gallery-arrow" aria-hidden="true">→</span><div class="marketing"><strong>See every<br>renewal.</strong>{photo("light", prefix, "Same native screenshot within an illustrative store gallery layout")}</div></div></div>'''
    if slug == "ios-ui-verification":
        return f'''<div class="visual compare-visual"><span class="vis-label">REAL CAPTURES</span><div class="compare-pair"><div>{photo("light", prefix, "Light appearance of actual calendar")}<span>LIGHT</span></div><div>{photo("dark", prefix, "Dark appearance of actual calendar")}<span>DARK</span></div><div>{photo("editor", prefix, "Actual edit subscription sheet")}<span>EDITOR</span></div></div></div>'''
    if slug == "ios-adaptive-layout":
        cells = '<div class="wire-calendar">' + '<i></i>'*21 + '</div>'
        return f'''<div class="visual layout-visual"><span class="vis-label">ILLUSTRATIVE LAYOUT</span><div class="layout-pair" aria-label="Compact vertical layout transitions to a wide two-column layout"><div class="wire compact"><b></b><strong></strong>{cells}<div class="wire-lines"><i></i><i></i></div><div class="wire-nav"><i></i><i></i><i></i></div></div><span aria-hidden="true">→</span><div class="wire wide"><b></b><div class="wire-columns">{cells}<div class="wire-lines"><i></i><i></i><i></i><i></i></div></div><div class="wire-nav"><i></i><i></i><i></i></div></div></div><div class="vis-foot">COMPACT <span>EXPANDED</span></div></div>'''
    if slug == "ios-animation-performance":
        bars = "".join(f'<i style="--height:{h}%"></i>' for h in (28,27,30,28,29,88,26,29,27,28,30,27,28,30,29))
        return f'''<div class="visual motion-visual"><span class="vis-label">ILLUSTRATIVE FRAME TIMING</span><div class="motion-bars" role="img" aria-label="Even frame intervals with one conspicuous long interval">{bars}</div><div class="motion-key"><span><i></i>Expected cadence</span><span><i></i>Long frame</span></div><div class="vis-foot">FRAME INTERVALS <span>NOT MEASURED DATA</span></div></div>'''
    if slug == "ios-testflight-release":
        return '''<div class="visual release-visual"><span class="vis-label">ILLUSTRATIVE RELEASE FLOW</span><div class="flow-list"><div><b>01</b><span>Archive + sign</span><small>Verify</small></div><div><b>02</b><span>Upload build</span><small>Process</small></div><div><b>03</b><span>Beta review</span><small>Approve</small></div><div><b>04</b><span>Tester install</span><small>Confirm</small></div></div></div>'''
    if slug == "ios-app-store-submission":
        return '''<div class="visual submit-visual"><span class="vis-label">ILLUSTRATIVE REVIEW GATES</span><div class="review-panel"><div class="review-title"><i></i><b>Release candidate</b><span>REVIEW</span></div><ul><li><i>✓</i>Exact build selected</li><li><i>✓</i>Current screenshots</li><li><i>✓</i>Privacy disclosures</li><li><i>✓</i>Review notes</li></ul></div></div>'''
    if slug == "ios-privacy-and-device-qa":
        return '''<div class="visual privacy-visual"><span class="vis-label">ILLUSTRATIVE TEST BOUNDARY</span><div class="boundary"><div class="boundary-card"><svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><path d="M5 12h22v15H5zM11 12V8a5 5 0 0 1 10 0v4" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="16" cy="19" r="2" fill="currentColor"/></svg><b>Synthetic fixture</b><span>Deterministic QA</span></div><div class="boundary-divider"><span>Separate</span></div><div class="boundary-card"><svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><rect x="8" y="3" width="16" height="26" rx="4" stroke="currentColor" stroke-width="2"/><path d="M12 8h8M14 25h4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><b>Physical device</b><span>Opt-in evidence</span></div></div></div>'''
    raise KeyError(slug)

def card(slug, position):
    title, description, stage, _ = SKILLS[slug]
    return f'''<article class="card">{visual(slug)}<div class="card-copy"><div class="eyebrow"><span>{position:02}</span>{escape(stage)}</div><h3>{escape(title)}</h3><p>{escape(description)}</p><a class="link" href="skills/{slug}/">Read skill <span aria-hidden="true">↗</span></a></div></article>'''

def guide_example(slug):
    _,_,_, caption = SKILLS[slug]
    source = f' <a href="{SOURCE}">Public source captures ↗</a>' if slug in ("ios-app-store-screenshots", "ios-ui-verification") else ""
    extra = ""
    if slug == "ios-app-store-screenshots":
        extra = f'<figure class="guide-detail">{photo("summary","../../","Actual month summary showing fictional recurring charges")}<figcaption><b>Another real screen to capture:</b> the month summary. Show the feature only if it exists in the release candidate, and use accurate, deterministic numbers. <a href="{SOURCE}">Source ↗</a></figcaption></figure>'
    return f'''<figure class="guide-example">{visual(slug,"../../")}<figcaption>{escape(caption)}{source}</figcaption></figure>{extra}'''
