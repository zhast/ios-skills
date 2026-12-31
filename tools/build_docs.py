#!/usr/bin/env python3
"""Build the static skill reference pages from the controlled SKILL.md subset."""
import html
import json
from pathlib import Path
import re
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml_escape

ROOT=Path(__file__).resolve().parents[1]
BASE="https://zhast.github.io/ios-skills/"
REPO="https://github.com/zhast/ios-skills"
BRAND="iOS Skillbook"
CATEGORIES={
    "ios-app-store-screenshots":("App Store screenshots for iOS coding agents","Capture, compose and validate real iOS App Store screenshots; a reproducible workflow for Xcode Simulator, Codex and Claude Code."),
    "ios-ui-verification":("SwiftUI native UI testing and screenshot QA","A practical SwiftUI and UIKit visual QA checklist for XCUITest, snapshots, gestures, accessibility and deterministic screenshots."),
    "ios-adaptive-layout":("Adaptive SwiftUI layouts for iPhone and iPad","Fix letterboxing, safe-area bugs, keyboard overlap, landscape and expanded device layouts using native SwiftUI layout techniques."),
    "ios-animation-performance":("iOS animation and scrolling performance testing","Measure and fix visual stutters, slow scrolls and gesture latency using calibrated simulator evidence and physical iPhone testing."),
    "ios-testflight-release":("TestFlight release and iOS code signing","A release checklist for Xcode archiving, signing, build numbers, App Store Connect uploads and TestFlight beta distribution."),
    "ios-app-store-submission":("App Store Connect submission checklist","Prepare App Store metadata, screenshots, privacy disclosures, App Review notes and release verification for native iOS apps."),
    "ios-privacy-and-device-qa":("iOS privacy, permissions and real-device QA","Test HealthKit, Screen Time, photo/camera, BLE and other permission-dependent iOS features without exposing personal data.")
}

def esc(s): return html.escape(s,quote=True)
def inline(s):
    # The checked-in skills use only these Markdown inline constructs.
    # Escape all literal HTML; allow only HTTP(S) links, never scripts.
    pieces=[]
    pattern=re.compile(r'(`([^`]+)`|\*\*([^*]+)\*\*|\[([^\]]+)\]\((https?://[^ )]+)\))')
    cursor=0
    for m in pattern.finditer(s):
        pieces.append(esc(s[cursor:m.start()]))
        if m.group(2): pieces.append("<code>"+esc(m.group(2))+"</code>")
        elif m.group(3): pieces.append("<strong>"+esc(m.group(3))+"</strong>")
        else: pieces.append('<a href="'+esc(m.group(5))+'">'+esc(m.group(4))+'</a>')
        cursor=m.end()
    pieces.append(esc(s[cursor:]))
    return "".join(pieces)

def render(md):
    out=[]; paragraph=[]; code=None; list_type=None
    def flush_p():
        if paragraph: out.append("<p>"+inline(" ".join(paragraph))+"</p>");paragraph.clear()
    def close_list():
        nonlocal list_type
        if list_type: out.append("</"+list_type+">");list_type=None
    for line in md.splitlines():
        if line.startswith("```"):
            if code is not None:
                out.append("<pre><code>"+esc("\n".join(code))+"</code></pre>");code=None
            else: flush_p();close_list();code=[]
            continue
        if code is not None:
            code.append(line);continue
        if not line.strip():
            flush_p();close_list();continue
        h=re.match(r"^(#{1,6})\s+(.*)",line)
        if h:
            flush_p();close_list()
            if len(h[1])==1: continue
            tag="h"+str(min(6,len(h[1])+1))
            out.append("<"+tag+">"+inline(h[2])+"</"+tag+">")
            continue
        item=re.match(r"^(?:([-*])|([0-9]+)\.)\s+(.*)",line)
        if item:
            flush_p();new="ul" if item[1] else "ol"
            if list_type!=new:
                close_list();out.append("<"+new+">");list_type=new
            out.append("<li>"+inline(item[3])+"</li>");continue
        close_list()
        paragraph.append(line)
    if code is not None: raise ValueError("unclosed code block")
    flush_p();close_list()
    return "\n".join(out)

def head(title,description,url,style,structured):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(url)}"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{esc(url)}"><meta property="og:image" content="{BASE}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="iOS Skillbook — open-source agent skills for native iOS development">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(description)}"><meta name="twitter:image" content="{BASE}og.png">
<link rel="stylesheet" href="{style}"><script type="application/ld+json">{json.dumps(structured,ensure_ascii=False).replace("</","<\\/")}</script></head>'''

def build():
    urls=[BASE]
    cards=[]
    for slug,(title,description) in CATEGORIES.items():
        source=ROOT/"skills"/slug/"SKILL.md"
        _,front,body=source.read_text().split("---",2)
        path=ROOT/"docs"/"skills"/slug;path.mkdir(parents=True,exist_ok=True)
        url=BASE+"skills/"+slug+"/";urls.append(url)
        github=REPO+"/blob/main/skills/"+slug+"/SKILL.md"
        schema={"@context":"https://schema.org","@type":"TechArticle","headline":title,"description":description,"url":url,"mainEntityOfPage":url,"inLanguage":"en","isPartOf":{"@type":"WebSite","name":BRAND,"url":BASE},"license":"https://opensource.org/license/mit","author":{"@type":"Organization","name":"iOS Skillbook contributors"}}
        doc=head(title+" | "+BRAND,description,url,"../../style.css",schema)
        doc+=f'''<body><main class="wrap"><header><a class="brand" href="../../"><span class="glyph" aria-hidden="true">▥</span> {BRAND}</a><a class="repo" href="{REPO}">GitHub ↗</a></header>
<section class="reference"><nav aria-label="Breadcrumb" class="breadcrumb"><a href="../../">All iOS agent skills</a> / Skill</nav><p class="kicker">OPEN SOURCE · MIT LICENSE</p><h1>{esc(title)}</h1><p class="intro">{esc(description)}</p><div class="actions"><a class="primary" href="{github}">View SKILL.md on GitHub ↗</a><a class="secondary" href="../../#skills">Explore more skills</a></div>
<article class="skill-content">{render(body.strip())}</article>
<footer><a href="../../">Back to iOS Skillbook</a><a href="{REPO}/blob/main/LICENSE">MIT License ↗</a></footer></section></main></body></html>'''
        (path/"index.html").write_text(doc,encoding="utf-8")
        cards.append({"@type":"ListItem","position":len(cards)+1,"url":url,"name":title})
    sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap+="\n".join("  <url><loc>"+xml_escape(u)+"</loc></url>" for u in urls)+"\n</urlset>\n"
    (ROOT/"docs"/"sitemap.xml").write_text(sitemap)
    home=ROOT/"docs"/"index.html"
    old=home.read_text()
    body=old[old.index("<body>"):]
    schema={"@context":"https://schema.org","@type":"CollectionPage","name":"iOS Skillbook — Open-source iOS agent skills","url":BASE,"description":"Open-source agent skills for SwiftUI, App Store screenshots, XCUITest, signing, and TestFlight.","isPartOf":{"@type":"WebSite","name":BRAND,"url":BASE},"mainEntity":{"@type":"ItemList","itemListElement":cards},"license":"https://opensource.org/license/mit"}
    for slug in CATEGORIES:
        prior=REPO+"/blob/main/skills/"+slug+"/SKILL.md"
        body=body.replace(f'href="{prior}">Read skill',f'href="skills/{slug}/">Read skill')
    body=body.replace("iOS Skills home","iOS Skillbook home").replace("> iOS skills</a>","> iOS Skillbook</a>")
    body=body.replace("<h1>Design. Verify.<br><span>Ship.</span></h1>","<h1>iOS Skillbook.<br><span>Design. Ship.</span></h1>")
    body=body.replace("Seven practical skills for iOS coding agents. From the first native screenshot to the final App Store review, make the work repeatable and the evidence real.","Seven open-source iOS agent skills for Codex, Claude Code and other coding agents. Build native SwiftUI experiences, capture App Store screenshots, test with XCUITest, and ship through TestFlight and App Store Connect.")
    body=body.replace("<h2>Skill collection</h2>","<h2>iOS development &amp; App Store skills</h2>")
    body=body.replace("iOS Skills / an independent open-source collection","iOS Skillbook / independent open-source iOS agent skills")
    body=body.replace('<a href="https://github.com/zhast/ios-skills/blob/main/LICENSE">MIT License ↗</a></footer>','<span><a href="sitemap.xml">Sitemap</a> · <a href="https://github.com/zhast/ios-skills/blob/main/LICENSE">MIT License ↗</a></span></footer>')
    title="iOS Skillbook — iOS Agent Skills for SwiftUI & App Store"
    desc="Open-source iOS agent skills for Codex and Claude Code: App Store screenshots, SwiftUI UI testing, adaptive layouts, performance, TestFlight and App Review."
    home.write_text(head(title,desc,BASE,"style.css",schema)+body,encoding="utf-8")
    print(f"Built {len(urls)} indexable pages and sitemap.")

if __name__=="__main__":
    build()
