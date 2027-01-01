#!/usr/bin/env python3
"""Draws every picture in the profile README. Needs only Python 3.

    python3 studio/build.py

To add a merged fix: add an entry at the top of studio/fixes.json, run this,
then add its <a> block to README.md (copy the one above it).
"""
import base64, json, pathlib
from html import escape as E

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "assets" / "profile"
b64 = lambda p: base64.b64encode((HERE / p).read_bytes()).decode()

BG, PANEL, LINE, INK, DIM = "#07080d", "#0d1018", "#222838", "#f2f4fb", "#98a1b8"
BLUE, LIME, RED = "#5b78ff", "#c8f751", "#ff5d6c"

FONTS = {"W": "archivo-black-wide", "T": "archivo-text", "B": "archivo-bold", "M": "mono"}


def svg(name, w, h, body, css="", fonts="WTBM", label=""):
    faces = "".join(
        f"@font-face{{font-family:{f};src:url(data:font/woff2;base64,{b64(f'fonts/{FONTS[f]}.woff2')}) format('woff2');font-display:swap}}"
        for f in fonts)
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{E(label)}">'
        f"<title>{E(label)}</title><style>{faces}"
        ".w{font-family:W,Arial Black,sans-serif}.t{font-family:T,Arial,sans-serif}.b{font-family:B,Arial,sans-serif;font-weight:700}"
        ".m{font-family:M,Menlo,Consolas,monospace}text{white-space:pre}"
        f"{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>")


def text(x, y, s, size, cls="t", fill=INK, extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{E(s)}</text>'


def panel(w, h, r=18, fill=BG):
    return f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="{fill}" stroke="{LINE}" stroke-width="1.5"/>'


# ---------------------------------------------------------------- hero
STACK = ["PYTHON", "TYPESCRIPT", "REACT", "FASTAPI", "LANGGRAPH", "PYTORCH", "POSTGRESQL", "DOCKER", "FLUTTER", "UI/UX"]
ROLES = ["I build AI agents that stay in line", "I fix bugs in code people rely on", "I design the thing, then ship it"]


def portrait(x, y, size):
    d = json.loads((HERE / "data/portrait-dots.json").read_text())
    tone = ["#1c2550", "#2c3b86", "#4059d6", "#6f88ff", "#a5b5ff", "#d5dcff", "#ffffff"]
    paths = ""
    for q, pts in enumerate(d["levels"]):
        p = "".join(f"M{i} {j}h0" for i, j in pts)
        paths += f'<path d="{p}" stroke="{tone[q]}" stroke-width="{.34 + q * .085:.2f}" class="d d{q}"/>'
    k = size / d["n"]
    return f'''<g mask="url(#fade)"><g class="dots" transform="translate({x+k/2} {y+k/2}) scale({k:.4f})" stroke-linecap="round" fill="none">{paths}</g>
<image class="photo" x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/webp;base64,{b64("data/portrait.webp")}"/><g class="scan"><rect x="{x}" y="{y}" width="{size}" height="70" fill="url(#beam)"/><rect x="{x}" y="{y+69}" width="{size}" height="1.5" fill="{LIME}"/></g></g>'''


def hero(name, w, h, px, py, ps, nx, ny, fs, mobile=False):
    cyc = 12
    css = f'''
.d{{animation:in 1.4s both}}{"".join(f".d{q}{{animation-delay:{.15*q:.2f}s}}" for q in range(7))}
@keyframes in{{from{{opacity:0}}}}
.photo{{opacity:0;animation:photo {cyc}s 2s infinite}}@keyframes photo{{0%,30%{{opacity:0}}42%,80%{{opacity:1}}92%,100%{{opacity:0}}}}
.scan{{opacity:0;animation:scan {cyc}s 2s infinite linear}}@keyframes scan{{0%,24%{{opacity:0;transform:translateY(-70px)}}27%{{opacity:.9}}42%{{opacity:.9}}45%,100%{{opacity:0;transform:translateY({ps-60}px)}}}}
.fillin{{animation:wipe 1.6s .5s cubic-bezier(.7,0,.2,1) both}}@keyframes wipe{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.role{{opacity:0;animation:role {cyc}s infinite}}.r0{{opacity:1}}@keyframes role{{0%{{opacity:1;clip-path:inset(0 100% 0 0)}}10%,30%{{opacity:1;clip-path:inset(0 0 0 0)}}33.3%,100%{{opacity:0;clip-path:inset(0 0 0 0)}}}}
.r1{{animation-delay:{cyc/3}s}}.r2{{animation-delay:{cyc*2/3}s}}
.pulse{{animation:pulse 2s infinite}}@keyframes pulse{{50%{{opacity:.25}}}}
.tick{{animation:tick 26s linear infinite}}@keyframes tick{{to{{transform:translateX(-50%)}}}}.tick{{transform-box:fill-box}}'''
    grid = "".join(f"M{x} 0V{h}" for x in range(0, w, 43)) + "".join(f"M0 {y}H{w}" for y in range(0, h, 43))
    th = 38
    line = "   ✦   ".replace("✦", "●").join(STACK) + "   ●   "
    tick = f'<g class="tick">{text(0, h-13, line*2, 15, "b", "#0b0d05", "letter-spacing=\"1\"")}</g>'
    pad = 26 if mobile else 40
    roles = "".join(text(nx, ny + fs * 1.0 + 44, r, 15 if mobile else 18, f"m role r{i}", INK) for i, r in enumerate(ROLES))
    chip_y = ny + fs + (62 if mobile else 72)
    chip = "SWE intern @ Heartfulness India"
    cw = len(chip) * (7.25 if mobile else 7.85) + 44
    body = f'''<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="20"/></clipPath>
<radialGradient id="glow"><stop offset="0" stop-color="#2746ff" stop-opacity=".55"/><stop offset="1" stop-color="#2746ff" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x2="0" y2="1"><stop stop-color="{LIME}" stop-opacity="0"/><stop offset="1" stop-color="{LIME}" stop-opacity=".35"/></linearGradient>
<linearGradient id="fg" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="sd"><stop stop-color="#000"/><stop offset=".12" stop-color="#000" stop-opacity="0"/><stop offset=".88" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="fade"><rect x="{px}" y="{py}" width="{ps}" height="{ps}" fill="url(#fg)"/><rect x="{px-1}" y="{py}" width="{ps+2}" height="{ps}" fill="url(#sd)"/></mask></defs>
<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/><path d="{grid}" stroke="#fff" stroke-opacity=".035"/>
<ellipse cx="{px+ps/2}" cy="{py+ps*.5}" rx="{ps*.72}" ry="{ps*.66}" fill="url(#glow)"/>{portrait(px, py, ps)}
{text(pad, 38, "ANANDKASOJU / README.md", 11 if mobile else 12, "m", DIM, 'letter-spacing="1"')}
{text(w-pad, 38, "HYDERABAD, IN", 11 if mobile else 12, "m", DIM, 'letter-spacing="1" text-anchor="end"')}
{text(nx, ny, "ANAND", fs, "w", INK, 'letter-spacing="-2"')}
<text x="{nx}" y="{ny+fs*.95}" class="w" font-size="{fs}" letter-spacing="-2" fill="none" stroke="{LIME}" stroke-width="1.6">KASOJU</text>
<g class="fillin">{text(nx, ny+fs*.95, "KASOJU", fs, "w", LIME, 'letter-spacing="-2"')}</g>
{roles}
<rect x="{nx}" y="{chip_y}" width="{cw:.0f}" height="32" rx="16" fill="#0f1422" stroke="#33405f"/><circle class="pulse" cx="{nx+17}" cy="{chip_y+16}" r="4.5" fill="{LIME}"/>
{text(nx+31, chip_y+21, chip, 12 if mobile else 13, "m", INK)}
<rect y="{h-th}" width="{w}" height="{th}" fill="{LIME}"/>{tick}</g>
<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="19" fill="none" stroke="{LINE}" stroke-width="1.5"/>'''
    svg(name, w, h, body, css, label="Anand Kasoju. Software engineering intern at Heartfulness India. I build AI agents that stay in line, fix bugs in code people rely on, and design what I ship.")


# ---------------------------------------------------------------- numbers
FACTS = [("4", "fixes merged into", "other people's projects"), ("12 → 0", "attacks that got through,", "of 40, with TamperProof"),
         ("2.2x", "FaultLine's hit rate", "against random picks"), ("211", "tests passing on the app", "I work on as an intern")]


def facts(n_fixes):
    f = [(str(n_fixes),) + FACTS[0][1:]] + FACTS[1:]
    css = "".join(f".f{i}{{animation:up .8s {.15*i:.2f}s both}}" for i in range(4)) + "@keyframes up{from{opacity:0;transform:translateY(14px)}}"
    for name, w, h, cols in (("facts", 860, 138, 4), ("facts-phone", 400, 260, 2)):
        cw, body = w / cols, panel(w, h)
        for i, (big, a, b) in enumerate(f):
            x, y = (i % cols) * cw + 24, (i // cols) * 126 + 58
            if i % cols: body += f'<path d="M{x-24} {y-32}v88" stroke="{LINE}" stroke-width="1.5"/>'
            fa = 15 if cols == 4 else 14
            body += f'<g class="f{i}">{text(x, y, big, 36, "w", LIME if i == 0 else INK, "letter-spacing=\"-1\"")}{text(x, y+27, a, fa, "t", DIM)}{text(x, y+46, b, fa, "t", DIM)}</g>'
        svg(name, w, h, body, css, "WT", "; ".join(" ".join(x) for x in f))


# ---------------------------------------------------------------- merged fixes
def wrap(s, n):
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > n: lines.append(cur); cur = word
        else: cur = (cur + " " + word).strip()
    return lines + [cur]


def diff(x, y, w, f, i):
    return (f'<g class="bad"><rect x="{x}" y="{y}" width="{w}" height="28" rx="7" fill="#2a1219"/>{text(x+11, y+19, "- " + f["before"], 13, "m", "#ff98a2")}</g>'
            f'<g class="good"><rect x="{x}" y="{y+34}" width="{w}" height="28" rx="7" fill="#17240d"/>{text(x+11, y+53, "+ " + f["after"], 13, "m", LIME)}</g>')


def fix(f, i):
    repo, d = f["repo"].split("/")[1], -2 - 1.1 * i
    css = f'''.good{{animation:good 9s {d:.1f}s infinite both}}@keyframes good{{0%,8%{{opacity:0;transform:translateX(-16px)}}16%,94%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 3s {d:.1f}s infinite}}@keyframes ring{{from{{transform:scale(1);opacity:.8}}60%,to{{transform:scale(2.3);opacity:0}}}}'''
    label = f'Merged: {repo} #{f["pr"]}. {f["title"]}. {f["why"]}'
    node = lambda y: f'<path d="M34 0V116" stroke="{BLUE}" stroke-width="2.5" stroke-opacity=".55"/><circle class="ring" cx="34" cy="{y}" r="8" fill="none" stroke="{LIME}" stroke-width="2"/><circle cx="34" cy="{y}" r="8" fill="{LIME}"/><path d="M30.5 {y}l2.6 2.8 4.8-5.4" fill="none" stroke="#0b0d05" stroke-width="2"/>'
    svg(f"fix-{repo}-{f['pr']}", 860, 116, panel(860, 116, 14, PANEL) + node(58)
        + text(64, 34, f'{repo}  #{f["pr"]}', 13, "m", "#8fa3ff") + text(64, 63, f["title"], 21, "b") + text(64, 88, f["why"], 15, "t", DIM)
        + diff(622, 27, 214, f, i), css, "TBM", label)
    lines = wrap(f["why"], 44)
    h = 176 + 20 * len(lines)
    body = "".join(text(24, 92 + 20 * n, l, 15, "t", DIM) for n, l in enumerate(lines))
    svg(f"fix-{repo}-{f['pr']}-phone", 400, h, panel(400, h, 14, PANEL) + f'<circle class="ring" cx="32" cy="31" r="8" fill="none" stroke="{LIME}" stroke-width="2"/><circle cx="32" cy="31" r="8" fill="{LIME}"/>'
        + text(50, 36, f'{repo}  #{f["pr"]}', 13, "m", "#8fa3ff") + text(24, 67, f["title"], 20, "b") + body + diff(24, 88 + 20 * len(lines), 352, f, i), css, "TBM", label)


# ---------------------------------------------------------------- projects
def card(name, tag, title, lines, big, scene, css, accent, label, link):
    w, h = 412, 352
    body = (f'<defs><clipPath id="s"><rect x="1" y="1" width="{w-2}" height="196" rx="17"/></clipPath><radialGradient id="g" cx=".5" cy=".1" r=".9"><stop stop-color="{accent}" stop-opacity=".42"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs>'
            + panel(w, h, 18, PANEL) + f'<g clip-path="url(#s)"><rect width="{w}" height="220" fill="#080a11"/><rect width="{w}" height="200" fill="url(#g)"/>{scene}</g><path d="M1 197H{w-1}" stroke="{LINE}" stroke-width="1.5"/>'
            + text(22, 226, tag, 12, "m", accent, 'letter-spacing=".6"') + text(22, 260, title, 26, "b") + text(w - 22, 260, big, 24, "w", accent, 'text-anchor="end" letter-spacing="-1"')
            + "".join(text(22, 288 + 20 * i, l, 15, "t", DIM) for i, l in enumerate(lines)) + text(22, 335, link, 13, "m", INK if link else DIM))
    svg(name, w, h, body, css, label=label)


def projects():
    # TamperProof: planted instructions fly in and break on the gate
    msgs = [("send $900", 34), ("new payee", 84), ("leak data", 134)]
    sc = "".join(f'<g class="p p{i}"><rect x="20" y="{y}" width="104" height="30" rx="8" fill="#2a1219" stroke="{RED}"/>{text(33, y+20, m, 13, "m", "#ff98a2")}</g>'
                 f'<g class="x x{i}" stroke="{RED}" stroke-width="2.5" stroke-linecap="round"><path d="M226 {y+15}l-14-12M224 {y+15}h-18M226 {y+15}l-14 12"/></g>' for i, (m, y) in enumerate(msgs))
    sc += f'<rect class="gate" x="236" y="20" width="10" height="158" rx="5" fill="{LIME}"/><rect x="284" y="62" width="104" height="74" rx="14" fill="#10172b" stroke="#6f88ff" stroke-width="1.5"/>{text(336, 94, "AI agent", 15, "b", INK, "text-anchor=\"middle\"")}{text(336, 117, "safe", 13, "m", LIME, "text-anchor=\"middle\"")}<path d="M246 99h38" stroke="#6f88ff" stroke-width="1.5" stroke-dasharray="4 4"/>'
    css = "".join(f".p{i}{{animation:fly 4.5s {i*.9-2.2:.1f}s infinite both}}.x{i}{{opacity:0;animation:hit 4.5s {i*.9-2.2:.1f}s infinite both}}" for i in range(3)) + \
        "@keyframes fly{0%{transform:translateX(-130px);opacity:1}30%,38%{transform:none}52%{transform:translateX(100px);opacity:1}55%,100%{transform:translateX(88px);opacity:0}}@keyframes hit{0%,51%{opacity:0}54%,60%{opacity:1}72%,100%{opacity:0}}.gate{animation:gl 1.5s infinite}@keyframes gl{50%{opacity:.6}}"
    card("tamperproof", "AI AGENT SECURITY", "TamperProof", ["Attacks an AI agent in a sandbox, then", "blocks what got through: 12 of 40 down to 0."], "12 → 0", sc, css, "#a98bff", "TamperProof: attacks an AI agent in a sandbox, then blocks what got through. Successful attacks fell from 12 of 40 to 0 of 40.", "View code →")
    # FaultLine: complaints climb, the alert fires, then the recall
    pts = [(20, 168), (54, 165), (88, 167), (122, 158), (156, 160), (190, 146), (224, 132), (258, 112), (292, 88), (326, 62), (360, 46), (392, 30)]
    path = "M" + "L".join(f"{x} {y}" for x, y in pts)
    sc = "".join(f'<path d="M0 {y}H412" stroke="#fff" stroke-opacity=".06"/>' for y in (50, 90, 130, 170))
    sc += f'<path d="{path}L392 200L20 200Z" fill="#ff8a3d" fill-opacity=".14" class="area"/><path class="ln" d="{path}" fill="none" stroke="#ff8a3d" stroke-width="3" stroke-linejoin="round" pathLength="100"/>'
    sc += f'<g class="al"><path d="M224 36V190" stroke="{LIME}" stroke-width="1.5" stroke-dasharray="5 5"/><circle cx="224" cy="132" r="7" fill="{LIME}"/><rect x="118" y="30" width="96" height="30" rx="8" fill="{LIME}"/>{text(131, 50, "ALERT", 14, "b", "#0b0d05")}{text(190, 50, "→", 14, "b", "#0b0d05")}</g>'
    sc += f'<g class="rc"><path d="M360 78V190" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 5"/><rect x="320" y="92" width="78" height="28" rx="8" fill="{RED}"/>{text(332, 111, "RECALL", 13, "b", "#fff")}</g>'
    css = ".ln{stroke-dasharray:100;animation:dr 8s -4.4s infinite both}@keyframes dr{0%{stroke-dashoffset:100}45%,94%{stroke-dashoffset:0;opacity:1}100%{opacity:0;stroke-dashoffset:0}}.area{animation:ar 8s -4.4s infinite both}@keyframes ar{0%,30%{opacity:0}50%,94%{opacity:1}100%{opacity:0}}.al{animation:al 8s -4.4s infinite both}@keyframes al{0%,25%{opacity:0}28%,94%{opacity:1}100%{opacity:0}}.rc{animation:rc 8s -4.4s infinite both}@keyframes rc{0%,44%{opacity:0}48%,94%{opacity:1}100%{opacity:0}}"
    card("faultline", "MACHINE LEARNING · LIVE DEMO", "FaultLine", ["Spots car defects from drivers' reports. Recall", "within a year: 12.6% of alerts, 5.8% at random."], "12.6%", sc, css, "#ff9a57", "FaultLine: spots car defects early from drivers' reports. 12.6% of its alerts were followed by a recall within a year, against 5.8% for random picks.", "View code →")
    # Accident detection: a box locks on
    car = lambda x, y, c: f'<g transform="translate({x} {y})"><rect width="76" height="26" rx="8" fill="{c}"/><path d="M14 0l10-15h28l10 15z" fill="{c}"/><circle cx="18" cy="27" r="7" fill="#05060a" stroke="#98a1b8" stroke-width="2"/><circle cx="58" cy="27" r="7" fill="#05060a" stroke="#98a1b8" stroke-width="2"/></g>'
    sc = f'<path d="M0 150H412" stroke="#98a1b8" stroke-opacity=".5" stroke-width="1.5"/><path class="rd" d="M-60 176H470" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="26 22"/><g class="ca">{car(122, 116, "#4059d6")}</g><g class="cb">{car(206, 116, "#e2556a")}</g>'
    sc += f'<g class="bx" fill="none" stroke="{LIME}" stroke-width="3"><path d="M104 96V78h20M284 78h20v18M304 142v18h-20M124 160h-20v-18"/></g><g class="bx"><rect x="104" y="44" width="142" height="26" rx="6" fill="{LIME}"/>{text(115, 62, "collision found", 13, "m", "#0b0d05")}</g>'
    css = ".ca{animation:ca 6s -3.2s infinite both}.cb{animation:cb 6s -3.2s infinite both}@keyframes ca{0%{transform:translateX(-220px)}38%,92%{transform:none;opacity:1}100%{opacity:0}}@keyframes cb{0%{transform:translateX(230px)}38%,92%{transform:none;opacity:1}100%{opacity:0}}.bx{transform-box:fill-box;transform-origin:center;animation:bx 6s -3.2s infinite both}@keyframes bx{0%,40%{opacity:0;transform:scale(1.3)}47%,92%{opacity:1;transform:none}100%{opacity:0}}"
    card("accident", "DEEP LEARNING", "Accident detection", ["Finds crashes in real traffic footage and", "sends an alert. Django, OpenCV, MySQL."], "87%", sc, css, "#62d9ff", "Smart city accident detection: finds crashes in real traffic footage, 87% mAP.", "87% mAP on real footage")
    # Door security: a face scan
    sc = f'<g fill="none" stroke="#98a1b8" stroke-width="2"><path d="M206 40c-32 0-46 24-46 54 0 34 22 62 46 62s46-28 46-62c0-30-14-54-46-54z"/><path d="M178 92h14M220 92h14M206 96v18M192 130c9 7 19 7 28 0" stroke-linecap="round"/></g>'
    sc += f'<g fill="none" stroke="{LIME}" stroke-width="3"><path d="M138 54V30h24M250 30h24v24M274 142v24h-24M162 166h-24v-24"/></g><rect class="sw" x="138" y="32" width="136" height="3" rx="1.5" fill="{LIME}"/><g class="nt"><rect x="284" y="82" width="112" height="44" rx="10" fill="#10172b" stroke="#3a4a7a"/>{text(296, 101, "Front door", 13, "b")}{text(296, 118, "Visitor seen", 12, "t", DIM)}</g>'
    css = ".sw{animation:sw 3s ease-in-out infinite alternate}@keyframes sw{to{transform:translateY(130px)}}.nt{animation:nt 6s -3.2s infinite both}@keyframes nt{0%,40%{opacity:0;transform:translateX(14px)}48%,92%{opacity:1;transform:none}100%{opacity:0}}"
    card("doorbell", "IOT · PUBLISHED PAPER", "Smart door access", ["An ESP32 camera that spots a face at the", "door and alerts your phone."], "<3 s", sc, css, LIME, "Smart home door access: an ESP32 camera spots a face at the door and alerts your phone in under 3 seconds. Published paper.", "View code →")


# ---------------------------------------------------------------- footer
def footer():
    for name, w, h, fs, ls in (("footer", 860, 190, 50, ["LET'S BUILD", "SOMETHING REAL."]), ("footer-phone", 400, 170, 29, ["LET'S BUILD", "SOMETHING REAL."])):
        dots = "".join(f'<g class="c" style="animation-delay:{-c*.12:.2f}s">' + "".join(f'<circle cx="{c*16+8}" cy="{h-10-r*15}" r="{2.6-r*.35:.2f}"/>' for r in range(6)) + "</g>" for c in range(w // 16 + 1))
        body = f'<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="18"/></clipPath></defs><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/><g fill="{BLUE}" fill-opacity=".55">{dots}</g></g>' + panel(w, h, 18, "none")
        pad = 24 if w == 400 else 40
        body += text(pad, 34 + fs * .75, ls[0], fs, "w", INK, 'letter-spacing="-1"') + text(pad, 34 + fs * 1.75, ls[1], fs, "w", LIME, 'letter-spacing="-1"')
        svg(name, w, h, body, ".c{animation:wv 3.4s ease-in-out infinite}@keyframes wv{50%{transform:translateY(16px);opacity:.35}}", "W", "Let's build something real.")
    for n, t, fill, ink in (("email", "Email me", LIME, "#0b0d05"), ("linkedin", "LinkedIn", PANEL, INK), ("portfolio", "Portfolio", PANEL, INK)):
        svg(f"btn-{n}", 272, 56, f'<rect x=".75" y=".75" width="270.5" height="54.5" rx="14" fill="{fill}" stroke="{LINE}" stroke-width="1.5"/>' + text(22, 35, t, 18, "b", ink) + text(250, 35, "↗", 18, "b", ink, 'text-anchor="end"'), "", "B", t)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"): old.unlink()
    fixes = json.loads((HERE / "fixes.json").read_text())
    hero("hero", 860, 480, 430, 18, 430, 40, 168, 78)
    hero("hero-phone", 400, 590, 30, 50, 340, 24, 376, 62, True)
    facts(len(fixes))
    for i, f in enumerate(fixes): fix(f, i)
    projects()
    footer()
    print(f"{len(list(OUT.glob('*.svg')))} pictures, {sum(p.stat().st_size for p in OUT.glob('*.svg'))//1024} KB")
