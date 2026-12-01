"""Generate the futuristic SVG assets for the GitHub profile README.

Fonts (Orbitron, IBM Plex Mono — both SIL OFL) are embedded as base64 so the
SVGs render identically inside GitHub's sandboxed <img> context.
"""
import base64
import pathlib
import sys
import textwrap
from xml.sax.saxutils import escape

MEDIA = pathlib.Path("/Users/apple/projects/aw-portfolio/out/_next/static/media")
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def b64(name):
    return base64.b64encode((MEDIA / name).read_bytes()).decode()


ORB = b64("0acc7fdf55eb3220-s.p.3oprs0vbfre0x.woff2")
PLEX4 = b64("99e609270109b47d-s.p.40sczeszzbjw1.woff2")
PLEX5 = b64("effe91970fc4db64-s.p.0oace-s_gkfks.woff2")

VOID, PANEL = "#080706", "#0f0d09"
GOLD, FLARE, PLASMA, JADE = "#d4af37", "#e08a4f", "#c9a0dc", "#5ecf9c"
INK, MUTE = "#f4ead8", "#a39678"

ORB_F = "'Orb','Orbitron','Eurostile','Arial Black',sans-serif"
MONO_F = "'Plex','IBM Plex Mono',ui-monospace,Menlo,Consolas,monospace"
CH = 0.6  # Plex Mono advance width in em


def style(extra="", orb=True, plex5=True):
    faces = []
    if orb:
        faces.append(f"@font-face{{font-family:'Orb';src:url(data:font/woff2;base64,{ORB}) format('woff2');font-weight:400 900}}")
    faces.append(f"@font-face{{font-family:'Plex';src:url(data:font/woff2;base64,{PLEX4}) format('woff2');font-weight:400}}")
    if plex5:
        faces.append(f"@font-face{{font-family:'Plex';src:url(data:font/woff2;base64,{PLEX5}) format('woff2');font-weight:500}}")
    base = f"""
.orb{{font-family:{ORB_F}}}
.mono{{font-family:{MONO_F}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes pulse{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
@keyframes scan{{from{{transform:translateY(-40px)}}to{{transform:translateY(var(--h))}}}}
.blink{{animation:blink 1.1s steps(1) infinite}}
.pulse{{animation:pulse 2.4s ease-in-out infinite}}
"""
    return "<style>" + "".join(faces) + base + extra + "</style>"


def grid(id_, w, h, step=32, op=0.06):
    return f"""<pattern id="{id_}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
<path d="M{step} 0H0V{step}" fill="none" stroke="{GOLD}" stroke-opacity="{op}" stroke-width="1"/></pattern>"""


def brackets(x, y, w, h, s=18, color=GOLD, op=0.9, sw=2):
    p = [
        f"M{x} {y+s}V{y}H{x+s}",
        f"M{x+w-s} {y}H{x+w}V{y+s}",
        f"M{x} {y+h-s}V{y+h}H{x+s}",
        f"M{x+w-s} {y+h}H{x+w}V{y+h-s}",
    ]
    return "".join(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}"/>' for d in p)


def svg(w, h, body, label, extra_style="", orb=True):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
{style(extra_style, orb=orb)}
{body}
</svg>
"""


# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 400
    typed = "> AI-first engineer. Ships full-stack systems that hold under real load."
    n = len(typed)
    tx, ty, fs = 64, 270, 15
    tw = n * fs * CH
    extra = f"""
@keyframes type{{0%{{width:0}}55%{{width:{tw+2:.0f}px}}92%{{width:{tw+2:.0f}px}}100%{{width:0}}}}
@keyframes caret{{0%{{transform:translateX(0)}}55%{{transform:translateX({tw+2:.0f}px)}}92%{{transform:translateX({tw+2:.0f}px)}}100%{{transform:translateX(0)}}}}
@keyframes sweepline{{from{{transform:translateX(-260px)}}to{{transform:translateX(1200px)}}}}
@keyframes flick{{0%,100%{{opacity:1}}93%{{opacity:1}}94%{{opacity:.55}}95%{{opacity:1}}97%{{opacity:.7}}98%{{opacity:1}}}}
.typeclip{{animation:type 9s steps({n}) infinite}}
.caret{{animation:caret 9s steps({n}) infinite}}
.scanl{{--h:{H}px;animation:scan 7s linear infinite}}
.sweepl{{animation:sweepline 5s linear infinite}}
.flick{{animation:flick 6s linear infinite}}
"""
    stats = [("6+", "YEARS BUILDING"), ("3.92", "CGPA / 4.00"), ("02", "PYPI PACKAGES"), ("100+", "ALGORITHMS SOLVED")]
    cells = []
    for i, (v, l) in enumerate(stats):
        x = 64 + i * 200
        cells.append(
            f'<g transform="translate({x} 318)">'
            f'<rect x="0" y="0" width="3" height="44" fill="{GOLD}" class="pulse" style="animation-delay:{i*0.6}s"/>'
            f'<text x="16" y="24" class="orb" font-size="26" font-weight="700" fill="{GOLD}">{v}</text>'
            f'<text x="16" y="42" class="mono" font-size="11" letter-spacing="2" fill="{MUTE}">{l}</text></g>'
        )
    # radar
    cx, cy = 1040, 186
    rings = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GOLD}" stroke-opacity="{o}" stroke-width="1"/>'
        for r, o in ((38, .5), (76, .3), (114, .22))
    )
    ticks = "".join(
        f'<line x1="{cx}" y1="{cy-114}" x2="{cx}" y2="{cy-106 if a % 90 else cy-100}" stroke="{GOLD}" stroke-opacity=".6" transform="rotate({a} {cx} {cy})"/>'
        for a in range(0, 360, 15)
    )
    blips = [(-60, 76, "MCP", JADE, 0), (25, 100, "DJANGO", GOLD, .7), (135, 64, "REACT", PLASMA, 1.3),
             (205, 98, "SWIFT", FLARE, 1.9), (300, 52, "AWS", JADE, 2.5)]
    import math
    bl = []
    for ang, r, lab, col, d in blips:
        x = cx + r * math.cos(math.radians(ang))
        y = cy + r * math.sin(math.radians(ang))
        anchor = "start" if math.cos(math.radians(ang)) >= 0 else "end"
        dx = 9 if anchor == "start" else -9
        bl.append(
            f'<g class="pulse" style="animation-delay:{d}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{col}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="none" stroke="{col}" stroke-opacity=".5"/>'
            f'<text x="{x+dx:.1f}" y="{y+4:.1f}" text-anchor="{anchor}" class="mono" font-size="10" letter-spacing="1.5" fill="{col}">{lab}</text></g>'
        )
    body = f"""<defs>
{grid("g", W, H)}
<radialGradient id="glow" cx="18%" cy="35%" r="70%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".16"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow2" cx="87%" cy="47%" r="30%"><stop offset="0" stop-color="{JADE}" stop-opacity=".10"/><stop offset="1" stop-color="{JADE}" stop-opacity="0"/></radialGradient>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{INK}"/><stop offset=".55" stop-color="#f1d98a"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".10"/></linearGradient>
<linearGradient id="sweep" gradientUnits="userSpaceOnUse" x1="{cx}" y1="{cy}" x2="{cx+114}" y2="{cy-40}"><stop offset="0" stop-color="{JADE}" stop-opacity=".0"/><stop offset="1" stop-color="{JADE}" stop-opacity=".35"/></linearGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<clipPath id="typed"><rect class="typeclip" x="{tx}" y="{ty-16}" width="0" height="22"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{VOID}"/>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<rect width="{W}" height="{H}" fill="url(#glow2)"/>
<rect class="scanl" x="0" y="0" width="{W}" height="40" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{GOLD}" stroke-opacity=".28"/>
{brackets(20, 20, W-40, H-40)}

<!-- top telemetry bar -->
<g class="mono" font-size="12" letter-spacing="2">
<text x="64" y="62" fill="{GOLD}" font-weight="500">AW // PROFILE.SYS</text>
<rect x="232" y="50" width="248" height="17" rx="2" fill="none" stroke="{GOLD}" stroke-opacity=".55"/>
<path d="M244 58.5l4-4 4 4-4 4z" fill="{GOLD}"/>
<text x="258" y="62" fill="{INK}" font-size="11">CLAUDE CERTIFIED DEVELOPER</text>
<text x="{W-64}" y="62" text-anchor="end" fill="{JADE}">ONLINE</text>
<circle cx="{W-64-6*(12*CH+2)-12}" cy="58" r="4" fill="{JADE}" class="blink"/>
<text x="{W-64-6*(12*CH+2)-26}" y="62" text-anchor="end" fill="{MUTE}">LAHORE 31.52N 74.35E</text>
</g>
<line x1="64" y1="84" x2="{W-64}" y2="84" stroke="{GOLD}" stroke-opacity=".15"/>

<!-- identity -->
<text x="64" y="128" class="mono" font-size="12" letter-spacing="3" fill="{MUTE}">// IDENT</text>
<text x="60" y="196" class="orb flick" font-size="70" font-weight="900" letter-spacing="5" fill="url(#name)">ABDUL WAJID</text>
<text x="64" y="232" class="mono" font-size="17" font-weight="500" letter-spacing="3" fill="{GOLD}">PRINCIPAL SOFTWARE ENGINEER <tspan fill="{MUTE}">/</tspan> TECH LEAD <tspan fill="{MUTE}">@</tspan> ARBISOFT</text>
<g clip-path="url(#typed)"><text x="{tx}" y="{ty}" class="mono" font-size="{fs}" fill="{INK}">{escape(typed)}</text></g>
<rect class="caret blink" x="{tx+2}" y="{ty-13}" width="8" height="16" fill="{GOLD}"/>

<!-- telemetry row -->
{''.join(cells)}

<!-- radar -->
<g>
{rings}
{ticks}
<line x1="{cx-124}" y1="{cy}" x2="{cx+124}" y2="{cy}" stroke="{GOLD}" stroke-opacity=".18"/>
<line x1="{cx}" y1="{cy-124}" x2="{cx}" y2="{cy+124}" stroke="{GOLD}" stroke-opacity=".18"/>
<g><path d="M{cx} {cy}L{cx+114} {cy}A114 114 0 0 0 {cx+114*math.cos(math.radians(-40)):.1f} {cy+114*math.sin(math.radians(-40)):.1f}Z" fill="url(#sweep)"/>
<line x1="{cx}" y1="{cy}" x2="{cx+114}" y2="{cy}" stroke="{JADE}" stroke-opacity=".8" stroke-width="1.5"/>
<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="5s" repeatCount="indefinite"/></g>
<g><circle cx="{cx}" cy="{cy-128}" r="3" fill="{GOLD}"/>
<animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="14s" repeatCount="indefinite"/></g>
{''.join(bl)}
<circle cx="{cx}" cy="{cy}" r="24" fill="{VOID}" stroke="{GOLD}" stroke-opacity=".8"/>
<text x="{cx}" y="{cy+7}" text-anchor="middle" class="orb" font-size="18" font-weight="900" fill="{GOLD}">AW</text>
<text x="{cx}" y="{cy+146}" text-anchor="middle" class="mono" font-size="10" letter-spacing="2" fill="{MUTE}">SIGNAL LOCK  <tspan fill="{JADE}">98.2%</tspan></text>
</g>

<!-- bottom beam -->
<line x1="40" y1="{H-24}" x2="{W-40}" y2="{H-24}" stroke="{GOLD}" stroke-opacity=".12"/>
<rect class="sweepl" x="0" y="{H-25}" width="260" height="2" fill="url(#beam)"/>
"""
    return svg(W, H, body, "Abdul Wajid — Principal Software Engineer and Technical Lead at Arbisoft, Claude Certified Developer", extra)


# ---------------------------------------------------------------- cards
CARDS = [
    dict(slug="drf-pollable", code="OSS-01 // PYPI", status="LIVE ON PYPI", accent=JADE,
         desc="One declaration turns a Django REST endpoint into a polling status API: ETag/304, Retry-After pacing and throttles built in.",
         chips=["PYTHON", "DJANGO", "DRF", "MIT"]),
    dict(slug="inmailer", code="OSS-02 // PYPI", status="LIVE ON PYPI", accent=GOLD,
         desc="Inlines CSS for HTML email with a real specificity cascade, and keeps @media, :hover and @font-face intact.",
         chips=["PYTHON", "LXML", "CSS", "MIT"]),
    dict(slug="remon", code="APP-01 // MACOS", status="RELEASE 1.1", accent=PLASMA,
         desc="Native macOS network monitor: per-app bandwidth, live connections, a world map of destinations, history, alerts and system vitals.",
         chips=["SWIFT 6", "SWIFTUI", "MACOS"]),
    dict(slug="rvlc", code="APP-02 // MACOS", status="EARLY RELEASE", accent=FLARE,
         desc="Reimagined VLC: an open-source macOS media player whose Smart Subtitle Sync fixes offset and drift in seconds.",
         chips=["SWIFT", "APPKIT", "LIBMPV", "GPL-3.0"]),
]


def card(c, i):
    W, H = 600, 230
    a = c["accent"]
    lines = textwrap.wrap(c["desc"], 58)
    desc = "".join(
        f'<text x="40" y="{118 + k*21}" class="mono" font-size="14" fill="{INK}" fill-opacity=".82">{escape(l)}</text>'
        for k, l in enumerate(lines)
    )
    chips, x = [], 40
    for ch in c["chips"]:
        w = len(ch) * 11 * CH + len(ch) * 1.5 + 18
        chips.append(
            f'<rect x="{x}" y="{H-50}" width="{w:.1f}" height="24" rx="3" fill="{a}" fill-opacity=".08" stroke="{a}" stroke-opacity=".55"/>'
            f'<text x="{x+9}" y="{H-34}" class="mono" font-size="11" letter-spacing="1.5" fill="{a}">{ch}</text>'
        )
        x += w + 8
    st = c["status"]
    stw = len(st) * 10 * CH + len(st) * 1.5
    extra = """
@keyframes sheen{from{transform:translateX(-220px) skewX(-20deg)}to{transform:translateX(820px) skewX(-20deg)}}
.sheen{animation:sheen 6s ease-in-out infinite}
"""
    body = f"""<defs>
{grid("g", W, H, 24, .05)}
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{a}" stop-opacity="0"/><stop offset=".5" stop-color="{a}" stop-opacity=".09"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></linearGradient>
<radialGradient id="gl" cx="0%" cy="0%" r="80%"><stop offset="0" stop-color="{a}" stop-opacity=".14"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<rect width="{W}" height="{H}" fill="url(#gl)"/>
<rect class="sheen" style="animation-delay:{i*1.3}s" x="0" y="0" width="160" height="{H}" fill="url(#sh)"/>
<rect x="0" y="0" width="4" height="{H}" fill="{a}"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{a}" stroke-opacity=".35"/>
{brackets(14, 14, W-28, H-28, 12, a, .8, 1.5)}
<text x="40" y="48" class="mono" font-size="11" letter-spacing="2" fill="{MUTE}">{c["code"]}</text>
<circle cx="{W-44-stw}" cy="44" r="3.5" fill="{a}" class="pulse"/>
<text x="{W-36}" y="48" text-anchor="end" class="mono" font-size="10" letter-spacing="1.5" fill="{a}">{st}</text>
<text x="38" y="88" class="orb" font-size="28" font-weight="700" letter-spacing="1" fill="{INK}">{c["slug"]}</text>
<path d="M{W-52} 76l12-12M{W-49} 64h9v9" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/>
{desc}
{''.join(chips)}
"""
    # Transparent gutter so side-by-side and stacked cards get equal gaps.
    P = 8
    return svg(W + 2 * P, H + 2 * P, f'<g transform="translate({P} {P})">{body}</g>', f'{c["slug"]} — {c["desc"]}', extra)


# ---------------------------------------------------------------- stack
STACK = [
    ("AI-FIRST", JADE, ["CLAUDE", "CLAUDE CODE", "MCP", "FASTMCP", "CURSOR", "AGENTIC WORKFLOWS"]),
    ("BACKEND", GOLD, ["PYTHON", "DJANGO", "DRF", "WAGTAIL", "FLASK", "CELERY"]),
    ("FRONTEND", PLASMA, ["TYPESCRIPT", "REACT", "NEXT.JS", "TAILWIND CSS"]),
    ("NATIVE", FLARE, ["SWIFT", "SWIFTUI", "APPKIT", "REACT NATIVE"]),
    ("DATA", JADE, ["POSTGRESQL", "MYSQL", "MONGODB", "REDIS"]),
    ("DEVOPS", GOLD, ["AWS", "ECS FARGATE", "EC2", "RDS", "S3", "ELASTICACHE", "LOAD BALANCER",
                      "CLOUDWATCH", "DOCKER", "NGINX", "GITHUB ACTIONS", "CI/CD WORKFLOWS"]),
]


def stack():
    W = 1200
    top, rowh, lineh, x0 = 84, 52, 42, 254

    def chip_w(it):
        return len(it) * 14 * CH + len(it) * 1.2 + 26

    # Lay chips out first so long rows wrap onto extra lines.
    layout, y = [], top
    for lab, col, items in STACK:
        x, ly, chips = x0, y, []
        for it in items:
            w = chip_w(it)
            if x + w > W - 44:
                x, ly = x0, ly + lineh
            chips.append((x, ly, w, it))
            x += w + 12
        layout.append((y, lab, col, chips))
        y = ly + rowh
    H = y + 28
    rows = []
    for r, (y, lab, col, chips) in enumerate(layout):
        rows.append(
            f'<circle cx="54" cy="{y+15}" r="4" fill="{col}" class="pulse" style="animation-delay:{r*0.4}s"/>'
            f'<text x="70" y="{y+20}" class="mono" font-size="14" font-weight="500" letter-spacing="2.5" fill="{col}">{lab}</text>'
            f'<line x1="218" y1="{y+15}" x2="242" y2="{y+15}" stroke="{col}" stroke-opacity=".5"/>'
        )
        for x, cy, w, it in chips:
            rows.append(
                f'<rect x="{x:.1f}" y="{cy}" width="{w:.1f}" height="30" rx="3" fill="{col}" fill-opacity=".07" stroke="{col}" stroke-opacity=".45"/>'
                f'<text x="{x+13:.1f}" y="{cy+20}" class="mono" font-size="14" letter-spacing="1.2" fill="{INK}">{escape(it)}</text>'
            )
    extra = """
@keyframes vs{from{transform:translateX(0)}to{transform:translateX(1100px)}}
.vs{animation:vs 6s linear infinite}
"""
    body = f"""<defs>
{grid("g", W, H, 32, .05)}
<linearGradient id="v" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".12"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<rect class="vs" x="0" y="0" width="90" height="{H}" fill="url(#v)"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{GOLD}" stroke-opacity=".28"/>
{brackets(16, 16, W-32, H-32, 14)}
<text x="44" y="52" class="mono" font-size="12" letter-spacing="3" fill="{MUTE}">// STACK MATRIX</text>
<text x="{W-44}" y="52" text-anchor="end" class="mono" font-size="12" letter-spacing="3" fill="{MUTE}">{sum(len(s[2]) for s in STACK)} MODULES LOADED</text>
{''.join(rows)}
"""
    return svg(W, H, body, "Stack: " + "; ".join(f"{l.title()}: {', '.join(i)}" for l, _, i in STACK), extra)


# ---------------------------------------------------------------- certification
CREDLY = "https://www.credly.com/badges/03fca3a7-94cb-4b16-ac57-0ecb6baa90e4"


def cert():
    W, H = 1200, 220
    cx, cy = 122, 110
    import math
    hexagon = " ".join(
        f"{cx + 58*math.cos(math.radians(a)):.1f},{cy + 58*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 60)
    )
    ticks = "".join(
        f'<line x1="{cx}" y1="{cy-44}" x2="{cx}" y2="{cy-39}" stroke="{JADE}" stroke-opacity=".7" transform="rotate({a} {cx} {cy})"/>'
        for a in range(0, 360, 20)
    )
    extra = """
@keyframes draw{0%{stroke-dashoffset:64}22%{stroke-dashoffset:0}100%{stroke-dashoffset:0}}
@keyframes holo{from{transform:translateX(-500px) skewX(-25deg)}to{transform:translateX(1500px) skewX(-25deg)}}
@keyframes ring{0%,100%{stroke-opacity:.35}50%{stroke-opacity:1}}
.check{stroke-dasharray:64;animation:draw 6s ease-out infinite}
.holo{animation:holo 7s ease-in-out infinite}
.ring{animation:ring 2.6s ease-in-out infinite}
"""
    body = f"""<defs>
{grid("g", W, H, 28, .05)}
<radialGradient id="gl" cx="10%" cy="50%" r="45%"><stop offset="0" stop-color="{JADE}" stop-opacity=".22"/><stop offset="1" stop-color="{JADE}" stop-opacity="0"/></radialGradient>
<radialGradient id="gr" cx="90%" cy="50%" r="30%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".12"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
<linearGradient id="holo" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".35" stop-color="{GOLD}" stop-opacity=".10"/><stop offset=".55" stop-color="{PLASMA}" stop-opacity=".10"/><stop offset=".75" stop-color="{JADE}" stop-opacity=".10"/><stop offset="1" stop-color="{JADE}" stop-opacity="0"/></linearGradient>
<linearGradient id="title" x1="0" x2="1"><stop offset="0" stop-color="{INK}"/><stop offset=".5" stop-color="#f1d98a"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{VOID}"/>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<rect width="{W}" height="{H}" fill="url(#gl)"/>
<rect width="{W}" height="{H}" fill="url(#gr)"/>
<rect class="holo" x="0" y="0" width="420" height="{H}" fill="url(#holo)"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="{JADE}" stroke-opacity=".55" stroke-width="2"/>
{brackets(18, 18, W-36, H-36, 16, JADE, .9, 2)}

<!-- seal -->
<g><circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-dasharray="3 7"/>
<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="24s" repeatCount="indefinite"/></g>
<polygon points="{hexagon}" fill="{GOLD}" fill-opacity=".07" stroke="{GOLD}" stroke-width="2"/>
<g>{ticks}<animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="16s" repeatCount="indefinite"/></g>
<circle cx="{cx}" cy="{cy}" r="34" fill="{JADE}" fill-opacity=".12" stroke="{JADE}" stroke-width="1.5" class="ring"/>
<path class="check" d="M{cx-15} {cy+1}l10 11 21-24" fill="none" stroke="{JADE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>

<!-- credential -->
<circle cx="248" cy="58" r="4" fill="{JADE}" class="blink"/>
<text x="262" y="63" class="mono" font-size="13" font-weight="500" letter-spacing="3" fill="{JADE}">CREDENTIAL VERIFIED // ANTHROPIC</text>
<text x="244" y="110" class="orb" font-size="31" font-weight="900" letter-spacing="2" fill="url(#title)">CLAUDE CERTIFIED DEVELOPER</text>
<text x="246" y="142" class="mono" font-size="15" font-weight="500" letter-spacing="3" fill="{GOLD}">FOUNDATIONS <tspan fill="{MUTE}">/</tspan> ISSUED OCT 2026</text>
<text x="246" y="174" class="mono" font-size="14" fill="{INK}" fill-opacity=".82">Production apps and agents on Claude: API, Claude Code, tools, MCP.</text>

<!-- verify button -->
<rect x="946" y="74" width="204" height="72" rx="8" fill="{JADE}" fill-opacity=".08" stroke="{JADE}" stroke-width="1.5" class="ring"/>
<text x="970" y="101" class="mono" font-size="11" letter-spacing="3" fill="{MUTE}">VERIFY ON</text>
<text x="968" y="131" class="orb" font-size="24" font-weight="700" letter-spacing="2" fill="{JADE}">CREDLY</text>
<path d="M1114 122l14-14M1117 108h11v11" fill="none" stroke="{JADE}" stroke-width="2.5" stroke-linecap="round"/>
"""
    return svg(W, H, body, "Claude Certified Developer — Foundations, issued by Anthropic, October 2026. Verify on Credly.", extra)


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 90
    extra = """
@keyframes run{from{stroke-dashoffset:0}to{stroke-dashoffset:-48}}
.run{animation:run 1.6s linear infinite}
"""
    body = f"""<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="{VOID}" stroke="{GOLD}" stroke-opacity=".25"/>
<line class="run" x1="40" y1="45" x2="440" y2="45" stroke="{GOLD}" stroke-opacity=".6" stroke-dasharray="24 24"/>
<line class="run" x1="760" y1="45" x2="1160" y2="45" stroke="{GOLD}" stroke-opacity=".6" stroke-dasharray="24 24"/>
<path d="M466 45l6-6 6 6-6 6z" fill="{GOLD}" class="pulse"/>
<path d="M722 45l6-6 6 6-6 6z" fill="{GOLD}" class="pulse"/>
<text x="600" y="41" text-anchor="middle" class="orb" font-size="13" font-weight="700" letter-spacing="5" fill="{INK}">END OF TRANSMISSION</text>
<text x="600" y="62" text-anchor="middle" class="mono" font-size="11" letter-spacing="3" fill="{GOLD}">ABDULWAJID.DEV</text>
"""
    return svg(W, H, body, "End of transmission — abdulwajid.dev", extra)


(OUT / "header.svg").write_text(header())
for i, c in enumerate(CARDS):
    (OUT / f"card-{c['slug']}.svg").write_text(card(c, i))
(OUT / "stack.svg").write_text(stack())
(OUT / "cert.svg").write_text(cert())
(OUT / "footer.svg").write_text(footer())
for p in sorted(OUT.glob("*.svg")):
    print(p.name, p.stat().st_size)
