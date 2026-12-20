#!/usr/bin/env python3
"""Generate dark-native neon/cyberpunk SVG assets for iamnotmamad's profile.

All facts are REAL, fetched 2026-12-16 from:
  - api.github.com/users/iamnotmamad
  - api.github.com/users/iamnotmamad/repos?per_page=100
  - api.github.com/repos/iamnotmamad/<repo>/languages
  - github-readme-stats / streak-stats (rank C+, 28 stars, 60 commits/y, 68 contributions)
  - api.github.com/users/iamnotmamad/events/public (current activity)

Run `python3 generate_assets.py` after editing DATA / PROJECTS to rebuild the art.
The dark canvas is baked into every SVG, so it looks the same in GitHub light or dark mode.
"""

from pathlib import Path
import base64
import html
import json
import json

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
ASSETS.mkdir(exist_ok=True)

# --- real data snapshot -------------------------------------------------------
DATA = {
    "login": "iamnotmamad",
    "bio": "Deep learning developer - persia bot team manager",
    "company": "persia bot",
    "location": "Tehran, Iran",
    "joined": "Feb 2025",
    "stars": 28,
    "repos": 8,
    "followers": 3,
    "commits_year": 60,
    "contributions": 68,
    "rank": "C+",
    "streak_longest": 2,
    "languages": [
        ("Kotlin", 47.8, "#00F0FF"),
        ("HTML", 43.0, "#FF2BD6"),
        ("Python", 8.2, "#39FF14"),
        ("Other", 1.0, "#8E9CC4"),
    ],
}

PROJECTS = [
    dict(key="simorgh", title="simorgh", lang="Kotlin", stars="NEW // Dec 2026",
         accent="#00F0FF",
         desc=["Persian-first on-device AI for Android. LiteRT-LM,",
               "Jetpack Compose, agent chat, skills and MCP tools."]),
    dict(key="persian-prompts", title="persian-ai-prompts", lang="Research", stars="★ 13",
         accent="#FF2BD6",
         desc=["Technical exposé of Persian \"AI\" wrappers",
               "and the system prompts behind them."]),
    dict(key="ultra-cipher", title="ultra_Cipher_studio", lang="Python", stars="★ 9",
         accent="#39FF14",
         desc=["AES-256-GCM encryption suite with project vaults,",
               "recovery, logs and a CustomTkinter desktop UI."]),
    dict(key="begard", title="begard-search-engine", lang="Python", stars="★ 5",
         accent="#B14AFF",
         desc=["Lightweight Persian search engine: crawler,",
               "SQLite index, Flask UI and Vazir font support."]),
    dict(key="lfs-fa", title="lfs-fa", lang="HTML", stars="★ 1",
         accent="#FF7B3D",
         desc=["Complete, hand-translated Persian edition",
               "of Linux From Scratch 12.4."]),
    dict(key="keepmount", title="keepmount", lang="Python", stars="NEW // Dec 2026",
         accent="#00F0FF",
         desc=["Auto-mount disks at boot under stable UUID-based",
               "names. Zero dependencies, MIT licensed."]),
]

# If fetch_data.py has run, use the freshest numbers instead of the snapshot above.
DATA_FILE = HERE / "profile_data.json"
if DATA_FILE.exists():
    saved = json.loads(DATA_FILE.read_text())
    DATA.update({k: v for k, v in saved.items() if k != "projects"})
    for p in PROJECTS:
        if p["key"] in saved.get("projects", {}):
            p["stars"] = saved["projects"][p["key"]]

CYAN, MAGENTA, GREEN, VIOLET, ORANGE = "#00F0FF", "#FF2BD6", "#39FF14", "#B14AFF", "#FF7B3D"
INK, DIM, PANEL = "#E8EEFF", "#8E9CC4", "#0D0B1C"
FONT = "'JetBrains Mono','Courier New',monospace"
ANIMATE = False  # set to True to restore float / pulse / flicker / scan / text-cycle effects
AVATAR_FILE = ASSETS / "avatar.png"
AVATAR_B64 = base64.b64encode(AVATAR_FILE.read_bytes()).decode() if AVATAR_FILE.exists() else ""


def defs(extra="", tagline=False):
    tag_css = ""
    if ANIMATE and tagline:
        tag_css = """
      .t2,.t3,.t4 { opacity: 0; }
      .t1 { opacity: 1; animation: c1 12s infinite; }
      .t2 { animation: c2 12s infinite; }
      .t3 { animation: c3 12s infinite; }
      .t4 { animation: c4 12s infinite; }
      @keyframes c1 { 0%,22%{opacity:1} 26%,96%{opacity:0} 100%{opacity:1} }
      @keyframes c2 { 0%,25%{opacity:0} 28%,48%{opacity:1} 52%,100%{opacity:0} }
      @keyframes c3 { 0%,50%{opacity:0} 53%,73%{opacity:1} 77%,100%{opacity:0} }
      @keyframes c4 { 0%,75%{opacity:0} 78%,98%{opacity:1} 100%{opacity:0} }
"""
    style_block = ""
    if ANIMATE:
        style_block = """<style>
      .f1 { animation: f1 10s ease-in-out infinite; }
      .f2 { animation: f2 12s ease-in-out infinite; }
      .f3 { animation: f3 9s ease-in-out infinite; }
      @keyframes f1 { 0%,100% { transform: translate(0,0); } 50% { transform: translate(24px,-18px); } }
      @keyframes f2 { 0%,100% { transform: translate(0,0); } 50% { transform: translate(-20px,22px); } }
      @keyframes f3 { 0%,100% { transform: translate(0,0); } 50% { transform: translate(16px,14px); } }
      .pulse { animation: pulse 1.8s ease-in-out infinite; }
      @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: .3; } }
      .flicker { animation: flick 7s infinite; }
      @keyframes flick { 0%,17%,21%,24%,52%,56%,100% { opacity: 1; } 19%,23%,54% { opacity: .45; } }
      .scan { animation: scanmove 5s linear infinite; }
      @keyframes scanmove { from { transform: translateY(-80px); } to { transform: translateY(520px); } }
      .part { animation: rise 8s ease-in-out infinite; }
      .part2 { animation-delay: 2.1s; }
      .part3 { animation-delay: 4.3s; }
      @keyframes rise { 0% { transform: translateY(24px); opacity: 0; } 25% { opacity: .9; } 75% { opacity: .6; } 100% { transform: translateY(-140px); opacity: 0; } }
""" + tag_css + "    </style>\n"
    return f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#05040D"/><stop offset="0.55" stop-color="#0A0618"/><stop offset="1" stop-color="#03060E"/>
    </linearGradient>
    <linearGradient id="neon" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CYAN}"/><stop offset="0.48" stop-color="{VIOLET}"/><stop offset="1" stop-color="{MAGENTA}"/>
    </linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFF36B"/><stop offset="0.45" stop-color="#FF7B3D"/><stop offset="1" stop-color="{MAGENTA}"/>
    </linearGradient>
    <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{CYAN}" stop-opacity="0.14"/>
      <stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{CYAN}" opacity="0.12"/>
    </pattern>
    <pattern id="scanlines" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect x="0" y="0" width="4" height="1" fill="{CYAN}" opacity="0.05"/>
    </pattern>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="bigGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="11" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="42"/>
    </filter>
    <filter id="shadow" x="-25%" y="-35%" width="150%" height="180%">
      <feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#000000" flood-opacity="0.7"/>
    </filter>
    {style_block}
    {extra}
  </defs>"""


def canvas(w, h, particles=True):
    out = f"""<rect width="{w}" height="{h}" fill="url(#bg)"/>
  <circle class="f1" cx="120" cy="90" r="180" fill="{MAGENTA}" opacity="0.13" filter="url(#soft)"/>
  <circle class="f2" cx="{w-90}" cy="60" r="190" fill="{CYAN}" opacity="0.10" filter="url(#soft)"/>
  <circle class="f3" cx="{w-140}" cy="{h-20}" r="170" fill="{VIOLET}" opacity="0.13" filter="url(#soft)"/>
  <rect width="{w}" height="{h}" fill="url(#dots)" opacity="0.5"/>
  <rect width="{w}" height="{h}" fill="url(#scanlines)"/>"""
    if ANIMATE:
        out += f'<rect class="scan" x="0" y="0" width="{w}" height="80" fill="url(#scan)"/>'
    if ANIMATE and particles:
        for i, (cx, cy, r) in enumerate([(90, h-25, 1.6), (280, h-15, 1.2), (w-200, h-20, 1.8), (w-70, h-30, 1.3)]):
            out += f'<circle class="part part{i%3+1}" cx="{cx}" cy="{cy}" r="{r}" fill="{CYAN}"/>'
    return out


def panel(x, y, w, h, accent=CYAN, r=16, op=0.82, shadow=True, brackets=True):
    filt = ' filter="url(#shadow)"' if shadow else ""
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{PANEL}" '
           f'fill-opacity="{op}" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.4"{filt}/>')
    out += (f'<rect x="{x+r}" y="{y+1.5}" width="{w-2*r}" height="2" rx="1" '
            f'fill="{accent}" fill-opacity="0.8" filter="url(#glow)"/>')
    if brackets:
        b = 12
        out += (f'<path d="M {x+b} {y+b} h 16 M {x+b} {y+b} v 16 '
                f'M {x+w-b} {y+b} h -16 M {x+w-b} {y+b} v 16 '
                f'M {x+b} {y+h-b} h 16 M {x+b} {y+h-b} v -16 '
                f'M {x+w-b} {y+h-b} h -16 M {x+w-b} {y+h-b} v -16" '
                f'fill="none" stroke="{accent}" stroke-opacity="0.65" stroke-width="1.5"/>')
    return out


def text(x, y, s, size=15, weight=500, fill=INK, anchor="start", cls="", spacing="0", glow=False, gradient=False):
    f = 'url(#neon)' if gradient else fill
    g = ' filter="url(#glow)"' if glow else ""
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{f}" text-anchor="{anchor}" '
            f'letter-spacing="{spacing}" class="{cls}"{g}>{html.escape(str(s))}</text>')


def wrap(w, h, body, extra_defs="", tagline=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">\n'
            f'  {defs(extra_defs, tagline)}\n  {canvas(w, h)}\n{body}\n</svg>\n')


# --- hero --------------------------------------------------------------------
hero_extra = f"""<clipPath id="avatar"><circle cx="140" cy="140" r="56"/></clipPath>
    <clipPath id="sunClip"><circle cx="880" cy="150" r="72"/></clipPath>"""
hero_grid = """<g stroke="%s" stroke-opacity="0.18" stroke-width="1">
    <line x1="900" y1="212" x2="640" y2="434"/><line x1="900" y1="212" x2="770" y2="434"/>
    <line x1="900" y1="212" x2="900" y2="434"/><line x1="900" y1="212" x2="1030" y2="434"/>
    <line x1="900" y1="212" x2="1160" y2="434"/>
    <line x1="660" y1="224" x2="1140" y2="224"/><line x1="660" y1="234" x2="1140" y2="234"/>
    <line x1="660" y1="248" x2="1140" y2="248"/><line x1="660" y1="268" x2="1140" y2="268"/>
    <line x1="660" y1="296" x2="1140" y2="296"/><line x1="660" y1="332" x2="1140" y2="332"/>
    <line x1="660" y1="380" x2="1140" y2="380"/>
  </g>""" % MAGENTA
hero_sun = f"""<g class="f1" clip-path="url(#sunClip)">
    <circle cx="880" cy="150" r="72" fill="url(#sun)"/>
    <g fill="#080614">
      <rect x="800" y="158" width="160" height="4"/><rect x="800" y="170" width="160" height="5"/>
      <rect x="800" y="184" width="160" height="7"/><rect x="800" y="202" width="160" height="10"/>
    </g>
  </g>
  <circle cx="880" cy="150" r="72" fill="none" stroke="{MAGENTA}" stroke-opacity="0.5" filter="url(#glow)"/>"""
lines = ["Software developer", "Building Persian-first AI", "Tehran, Iran // persia bot", "Open source, every day"]
if ANIMATE:
    tagline_text = "".join(text(248, 219, line, 16, 600, CYAN, cls=f"t{i+1}", glow=True) for i, line in enumerate(lines))
else:
    tagline_text = text(248, 219, "Software developer // persia bot", 16, 600, CYAN, glow=True)
hero_body = f"""
  {panel(36, 34, 1128, 400, CYAN, 22, 0.86)}
  {hero_grid}
  {hero_sun}
  <g clip-path="url(#avatar)">
    <image x="84" y="84" width="112" height="112" preserveAspectRatio="xMidYMid slice"
           href="data:image/png;base64,{AVATAR_B64}" xlink:href="data:image/png;base64,{AVATAR_B64}"/>
  </g>
  <circle cx="140" cy="140" r="58" fill="none" stroke="{MAGENTA}" stroke-opacity="0.9" stroke-width="3" filter="url(#glow)"/>
  {text(228, 132, DATA["login"], 48, 800, cls="flicker", spacing="1", glow=True, gradient=True)}
  {text(230, 164, "@iamnotmamad", 17, 500, DIM)}
  {panel(222, 188, 446, 48, CYAN, 12, 0.8, brackets=False)}
  {tagline_text}
  {panel(222, 252, 196, 40, VIOLET, 10, 0.8, brackets=False)}
  {text(244, 278, "Tehran, Iran", 13, 600, CYAN)}
  {panel(430, 252, 184, 40, MAGENTA, 10, 0.8, brackets=False)}
  {text(452, 278, "persia bot", 13, 600, MAGENTA)}
  {text(226, 328, "Building since " + DATA["joined"] + "  //  Apache-2.0 & MIT projects", 12, 500, DIM)}

  {panel(700, 70, 134, 118, CYAN, 12, 0.85, brackets=False)}
  {text(767, 126, str(DATA["stars"]), 40, 800, CYAN, "middle", glow=True)}
  {text(767, 158, "stars", 12, 600, DIM, "middle")}
  {panel(850, 70, 134, 118, VIOLET, 12, 0.85, brackets=False)}
  {text(917, 126, str(DATA["repos"]), 40, 800, VIOLET, "middle", glow=True)}
  {text(917, 158, "public repos", 12, 600, DIM, "middle")}
  {panel(1000, 70, 134, 118, GREEN, 12, 0.85, brackets=False)}
  {text(1067, 126, str(DATA["commits_year"]), 40, 800, GREEN, "middle", glow=True)}
  {text(1067, 158, "commits / yr", 12, 600, DIM, "middle")}

  {panel(700, 206, 434, 112, MAGENTA, 14, 0.85)}
  {text(730, 258, DATA["rank"], 46, 800, MAGENTA, glow=True)}
  {text(800, 254, "GITHUB RANK", 15, 700, INK)}
  {text(800, 282, str(DATA["contributions"]) + " contributions  //  " + str(DATA["followers"]) + " followers", 12, 500, DIM)}

  {panel(700, 334, 434, 56, GREEN, 14, 0.85, brackets=False)}
  <circle class="pulse" cx="734" cy="362" r="7" fill="{GREEN}" filter="url(#glow)"/>
  {text(754, 368, "OPEN TO COLLABORATE", 15, 700, INK)}
  {text(1116, 368, "→", 19, 700, CYAN, "end")}
"""
(ASSETS / "hero.svg").write_text(wrap(1200, 470, hero_body, hero_extra, tagline=True))

# --- stats -------------------------------------------------------------------
stat_items = [
    ("28", "Stars earned", CYAN), ("8", "Public repos", VIOLET), ("3", "Followers", MAGENTA),
    ("60", "Commits / year", GREEN), ("68", "Contributions", ORANGE), ("2 days", "Longest streak", CYAN),
]
stat_body = ""
for i, (value, label, color) in enumerate(stat_items):
    x, y = 30 + (i % 3) * 320, 26 + (i // 3) * 132
    stat_body += panel(x, y, 300, 112, color, 14, 0.85)
    stat_body += f'<circle cx="{x+34}" cy="{y+36}" r="6" fill="{color}" filter="url(#glow)"/>'
    stat_body += text(x + 54, y + 42, label, 13, 700, DIM)
    stat_body += text(x + 30, y + 88, value, 34, 800, color, glow=True)
(ASSETS / "stats.svg").write_text(wrap(990, 290, stat_body))

# --- languages ---------------------------------------------------------------
lang_body = panel(26, 22, 938, 236, CYAN, 18, 0.85)
lang_body += text(60, 70, "LANGUAGES // BYTES OF CODE", 17, 700, CYAN, glow=True)
lang_body += text(930, 70, "top 4 of 7", 12, 500, DIM, "end")
for i, (name, pct, color) in enumerate(DATA["languages"]):
    y = 96 + i * 40
    lang_body += text(60, y + 19, name.upper(), 13, 600, INK)
    lang_body += f'<rect x="190" y="{y+7}" width="660" height="14" rx="3" fill="#1B1830"/>'
    lang_body += f'<rect x="190" y="{y+7}" width="{660*pct/100:.1f}" height="14" rx="3" fill="{color}" filter="url(#glow)"/>'
    lang_body += text(928, y + 19, f"{pct:.0f}%", 13, 700, color, "end")
(ASSETS / "languages.svg").write_text(wrap(990, 284, lang_body))

# --- project cards -----------------------------------------------------------
for p in PROJECTS:
    body = panel(14, 14, 512, 172, p["accent"], 12, 0.85)
    body += f'<rect x="42" y="42" width="8" height="8" fill="{p["accent"]}" filter="url(#glow)"/>'
    body += text(60, 52, p["lang"].upper(), 12, 700, p["accent"])
    body += text(486, 52, p["stars"], 12, 700, DIM, "end")
    body += text(42, 96, p["title"], 22, 700, INK, glow=True)
    body += text(42, 126, p["desc"][0], 13, 500, DIM)
    body += text(42, 148, p["desc"][1], 13, 500, DIM)
    body += text(42, 172, "VIEW REPOSITORY →", 11, 700, p["accent"])
    (ASSETS / f"project-{p['key']}.svg").write_text(wrap(540, 200, body))

# --- headings ----------------------------------------------------------------
headings = [
    ("about", "01", "ABOUT", CYAN), ("projects", "02", "SELECTED WORK", VIOLET),
    ("numbers", "03", "BY THE NUMBERS", MAGENTA), ("now", "04", "RIGHT NOW", GREEN),
    ("connect", "05", "FIND ME", ORANGE),
]
for slug, num, label, color in headings:
    body = panel(8, 8, 444, 46, color, 10, 0.85, brackets=False)
    body += f'<rect x="30" y="26" width="8" height="8" fill="{color}" filter="url(#glow)"/>'
    body += text(50, 37, num, 13, 700, color)
    body += text(86, 37, label, 21, 700, INK, glow=True, spacing="1")
    (ASSETS / f"heading-{slug}.svg").write_text(wrap(460, 62, body))

# --- divider -----------------------------------------------------------------
div_body = f"""<line class="pulse" x1="20" y1="18" x2="780" y2="18" stroke="{CYAN}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="9 9"/>
  <g transform="translate(400,18) rotate(45)">
    <rect x="-8" y="-8" width="16" height="16" rx="2" fill="#0D0B1C" stroke="{MAGENTA}" stroke-width="1.5" filter="url(#glow)"/>
    <rect x="-3" y="-3" width="6" height="6" fill="{MAGENTA}"/>
  </g>"""
(ASSETS / "divider.svg").write_text(wrap(800, 36, div_body))

# --- now ---------------------------------------------------------------------
now_lines = [
    ("SIMORGH", "Shipping a Persian-first on-device AI app for Android (Dec 2026)", CYAN),
    ("KEEPMOUNT", "Building a zero-dependency auto-mount utility for Linux (Dec 2026)", VIOLET),
    ("OSS", "Helping out with issues in arman-vpn-client", MAGENTA),
    ("LEARNING", "LiteRT-LM, MCP tools and small local models", GREEN),
]
now_body = panel(24, 20, 942, 220, CYAN, 16, 0.85)
now_body += text(58, 66, "CURRENTLY IN MOTION", 18, 700, INK, glow=True)
for i, (tag, line, color) in enumerate(now_lines):
    y = 98 + i * 34
    now_body += panel(58, y-17, 118, 24, color, 6, 0.9, shadow=False, brackets=False)
    now_body += text(117, y+1, tag, 11, 700, color, "middle")
    now_body += text(192, y+2, line, 13, 500, INK)
(ASSETS / "now.svg").write_text(wrap(990, 264, now_body))

# --- buttons -----------------------------------------------------------------
buttons = [
    ("github", "github.com/iamnotmamad", CYAN),
    ("bazaar", "Simorgh on Cafe Bazaar", GREEN),
    ("myket", "Simorgh on Myket", VIOLET),
    ("issues", "Start a discussion", MAGENTA),
]
for key, label, color in buttons:
    body = panel(8, 8, 364, 52, color, 12, 0.85, brackets=False)
    body += f'<circle cx="34" cy="34" r="6" fill="{color}" filter="url(#glow)"/>'
    body += text(54, 40, label, 14, 700, INK)
    body += text(356, 40, "→", 17, 700, color, "end")
    (ASSETS / f"button-{key}.svg").write_text(wrap(380, 68, body))

# --- footer ------------------------------------------------------------------
footer_body = panel(96, 16, 608, 76, MAGENTA, 16, 0.85, brackets=False)
footer_body += text(400, 52, "THANKS FOR STOPPING BY", 18, 700, gradient=True, anchor="middle", glow=True, spacing="2")
footer_body += text(400, 74, "made with care in Tehran  //  iamnotmamad  //  2025-2026", 11, 500, DIM, "middle")
(ASSETS / "footer.svg").write_text(wrap(800, 110, footer_body))

print("Generated", len(list(ASSETS.glob('*.svg'))), "cyberpunk SVGs in", ASSETS)
