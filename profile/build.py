"""Draws the pictures in README.md, in the look and with the text of self.hah-ouw.dev.

    python profile/build.py <portfolio folder> <JetBrains Mono .woff2>

Needs Python with playwright and Pillow, and Chrome. Every piece exists twice: wide, and narrow for phones.
The pieces have no space between them, so together they look like one page.
"""
import base64, html, io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright

PORTFOLIO, FONT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
OUT = pathlib.Path(__file__).parent

INTRO = "I study software development, but I like building my own apps more. My hobbies are cooking and working out."
PROJECTS = [
    ("kraftlab", "KraftLab", "Prompt-engineered to perfection",
     "A training app for hybrid athletes. Log gym and cardio, plan your week, sync runs from Strava and connect your own AI coach. In English, German and Dutch.",
     "React, Vite, Express, SQLite, Capacitor, Docker", "kraftlab.app"),
    ("koninghoek", "Landgasthof Koninghoek", "25% Human, 75% Autocomplete",
     "The website for the restaurant I work at. Digital menu, events and job openings, in German, English and Dutch. I tried to get the SEO as right as I could: structured data, hreflang tags and a sitemap.",
     "Astro, React, Tailwind, Docker", "koninghoek.de"),
    ("fort-fumble", "Fort Fumble", "Prompt-engineered to perfection",
     "A game where you build and run a military supply base. Trucks bring goods in, the base stores and makes things, and soldiers rest between missions. Still being built, so there's nothing to download yet.",
     "Godot, GDScript", None),
    ("bit-more-garlic", "Bit More Garlic", "Prompt-engineered to perfection",
     "A recipe box that imports recipes from websites, Instagram, TikTok and photos of cookbook pages. AI makes a draft, you check it before it's saved. Shopping list, cook mode and share links. Not open for sign-ups yet.",
     "React, Express, SQLite, Zod, Claude API, Docker", "bitmoregarlic.hah-ouw.dev"),
]
STACK = [
    ("Backend", "PHP, Laravel, Symfony, Python"),
    ("Frontend", "TypeScript, React, Astro, Tailwind"),
    ("Tools", "Docker, SQL, Git"),
    ("AI", "Claude Code, Claude API, MCP"),
]
LINKS = [
    ("portfolio", "Portfolio", "self.hah-ouw.dev"),
    ("email", "Email me", "on my website"),
    ("cv", "Download CV", "PDF"),
    ("linkedin", "LinkedIn", "Hugo Ouwerkerk"),
]

CSS = """
@font-face { font-family: JB; src: url(data:font/woff2;base64,%s); font-weight: 100 800; }
* { box-sizing: border-box; margin: 0; }
body { width: %dpx; background: #050505; color: #cbd5e1; font: 400 19px/1.6 JB; --x: 48px; }
.piece { padding: 0 var(--x); background: #050505; overflow: hidden; }
h1 { color: #fff; font-size: 128px; line-height: .98; font-weight: 800; letter-spacing: -.05em; }
.role { color: #E0115F; font-size: 27px; line-height: 1.2; font-weight: 700; margin: 30px 0 26px; }
.muted { color: #94a3b8; }
h2 { color: #fff; font-size: 44px; line-height: 1.1; font-weight: 700; }
h3 { color: #fff; font-size: 32px; line-height: 1.15; font-weight: 700; margin-bottom: 8px; }
.ai { color: #FF3D7F; font-size: 15px; margin-bottom: 12px; }
.bar { width: 80px; height: 4px; background: #E0115F; margin-bottom: 20px; }
.project img { display: block; width: 100%%; aspect-ratio: 16/9; object-fit: cover; object-position: top; border-radius: 14px; margin-bottom: 26px; }
.tech { color: #94a3b8; font-size: 16px; margin-top: 14px; }
.go { color: #fff; font-weight: 700; margin-top: 14px; text-decoration: underline; text-decoration-color: #E0115F; text-decoration-thickness: 3px; text-underline-offset: 7px; }
dl { display: grid; grid-template-columns: 150px 1fr; row-gap: 10px; margin-top: 30px; }
dd { color: #fff; }
.row { display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid #334155; padding: 17px 0 19px; }
.row b { color: #fff; font-size: 27px; line-height: 1.2; font-weight: 800; letter-spacing: -.02em; }
.phone { font-size: 17px; --x: 22px; }
.phone h1 { font-size: 58px; }
.phone .role { font-size: 18px; margin: 20px 0 18px; }
.phone h2 { font-size: 32px; }
.phone h3 { font-size: 26px; }
.phone .ai { font-size: 14px; }
.phone .tech { font-size: 14px; }
.phone .project img { border-radius: 9px; margin-bottom: 20px; }
.phone dl { grid-template-columns: 1fr; row-gap: 0; margin-top: 18px; }
.phone dt { margin-top: 12px; }
.phone .row { padding: 14px 0 16px; }
.phone .row b { font-size: 20px; }
.phone .row span { font-size: 13px; }
"""

e = html.escape


def data(path, kind):
    return f"data:{kind};base64," + base64.b64encode(path.read_bytes()).decode()


def pieces(phone):
    top = 40 if phone else 64
    yield "hero", (f'<div style="padding:{top}px 0"><h1>HUGO<br>OUWERKERK</h1><p class="role">Full-stack and backend developer</p>'
                   f'<p style="max-width:44ch">{e(INTRO)}</p><p class="muted" style="margin-top:14px">Based in Uelsen, Germany.</p></div>')
    for i, (key, name, ai, text, tech, link) in enumerate(PROJECTS):
        head = f'<h2 style="margin-bottom:{24 if phone else 34}px">My Projects</h2>' if i == 0 else ""
        go = f'<p class="go" style="display:inline-block">{e(link)}</p>' if link else ""
        yield key, (f'<div class="project" style="padding:{8 if i == 0 else 0}px 0 {44 if phone else 68}px">{head}'
                    f'<img src="{data(PORTFOLIO / "public" / (key + ".jpg"), "image/jpeg")}"><h3>{e(name)}</h3><p class="ai">{e(ai)}</p><div class="bar"></div>'
                    f'<p>{e(text)}</p><p class="tech">{e(tech)}</p>{go}</div>')
    rows = "".join(f'<dt class="muted">{e(a)}</dt><dd>{e(b)}</dd>' for a, b in STACK)
    yield "stack", f'<div style="padding:0 0 {40 if phone else 60}px"><h2>Tech stack</h2><dl>{rows}</dl></div>'
    for i, (key, name, value) in enumerate(LINKS):
        head = f'<h2 style="padding-bottom:{20 if phone else 28}px">Get in touch</h2>' if i == 0 else ""
        yield key, f'{head}<div class="row" style="margin-bottom:{30 if i == len(LINKS) - 1 else 0}px"><b>{e(name)}</b><span class="muted">{e(value)}</span></div>'


with sync_playwright() as p:
    chrome = p.chromium.launch(channel="chrome")
    for suffix, width in (("", 848), ("-phone", 390)):
        page = chrome.new_page(viewport={"width": width, "height": 900}, device_scale_factor=2)
        parts = list(pieces(bool(suffix)))
        body = "".join(f'<div class="piece" id="{k}">{h}</div>' for k, h in parts)
        page.set_content(f'<style>{CSS % (data(FONT, "font/woff2").split(",")[1], width)}</style><body class="{"phone" if suffix else ""}">{body}</body>')
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        for key, _ in parts:
            shot = Image.open(io.BytesIO(page.locator("#" + key).screenshot())).convert("RGB")
            photo = any(key == pr[0] for pr in PROJECTS)
            shot.save(OUT / f"{key}{suffix}.{'jpg' if photo else 'png'}", **({"quality": 90, "subsampling": 0} if photo else {"optimize": True}))
    chrome.close()
