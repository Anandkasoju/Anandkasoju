#!/usr/bin/env python3
"""Draws every picture in the profile README and fills in its list of fixes.

    python3 studio/build.py

Needs only Python 3. To add a merged fix: add an entry to studio/fixes.json
(the first entry gets the big card), run this, and commit the result.
studio/stats.py refreshes the numbers first; a daily GitHub job runs both.
"""
import base64, datetime, json, pathlib, re
from html import escape as E

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
OUT = ROOT / "assets" / "profile"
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



def letters(x, y, word, size, cls, fill, start, adv):
    """One <text> per letter, so each can move on its own."""
    out = ""
    for i, ch in enumerate(word):
        out += f'<g class="L {cls}" style="animation-delay:{start + i*.09:.2f}s,{start + 2.4 + i*.11:.2f}s">{text(round(x, 1), y, ch, size, "w", fill)}</g>'
        x += adv[ch] * size - 2
    return out


def hero(name, w, h, px, py, ps, nx, ny, fs, year, mobile=False):
    cyc = 9
    adv = json.loads((HERE / "data/letter-widths.json").read_text())
    css = f"""
.d{{animation:in .9s both,tw 3s infinite}}{"".join(f".d{q}{{animation-delay:{.12*q:.2f}s,{.37*q:.2f}s}}" for q in range(7))}
@keyframes in{{from{{opacity:0}}}}@keyframes tw{{50%{{opacity:.55}}}}
.dots{{animation:dots {cyc}s 1.2s infinite}}@keyframes dots{{0%,26%{{opacity:1}}36%,84%{{opacity:.0}}94%,100%{{opacity:1}}}}
.photo{{opacity:0;animation:photo {cyc}s 1.2s infinite}}@keyframes photo{{0%,20%{{opacity:0}}26%,86%{{opacity:1}}93%,100%{{opacity:0}}}}
{"".join(f".s{i}{{animation:sl{i%2} {cyc}s {1.2+i*.05:.2f}s infinite}}" for i in range(6))}
@keyframes sl0{{0%,20%{{transform:translateX(-60px)}}27%{{transform:translateX(14px)}}31%,55%{{transform:none}}56%{{transform:translateX(16px)}}57.5%{{transform:translateX(-9px)}}59%,86%{{transform:none}}93%,100%{{transform:translateX(50px)}}}}
@keyframes sl1{{0%,20%{{transform:translateX(60px)}}27%{{transform:translateX(-14px)}}31%,55%{{transform:none}}56%{{transform:translateX(-18px)}}57.5%{{transform:translateX(8px)}}59%,86%{{transform:none}}93%,100%{{transform:translateX(-50px)}}}}
.scan{{opacity:0;animation:scan {cyc}s 1.2s infinite linear}}@keyframes scan{{0%,10%{{opacity:0;transform:translateY(-70px)}}12%{{opacity:1}}30%{{opacity:1}}33%,100%{{opacity:0;transform:translateY({ps-60}px)}}}}
.L{{animation:drop .7s cubic-bezier(.2,1.5,.4,1) both,hop 6s infinite}}@keyframes drop{{from{{opacity:0;transform:translateY(-60px)}}}}@keyframes hop{{0%,8%,100%{{transform:none}}4%{{transform:translateY(-12px)}}}}
.role{{opacity:0;animation:role {cyc}s infinite}}.r0{{opacity:1}}@keyframes role{{0%{{opacity:1;clip-path:inset(0 100% 0 0)}}12%,30%{{opacity:1;clip-path:inset(0 0 0 0)}}33.3%,100%{{opacity:0;clip-path:inset(0 0 0 0)}}}}
.r1{{animation-delay:{cyc/3}s}}.r2{{animation-delay:{cyc*2/3}s}}
.pulse{{animation:pulse 1.4s infinite}}@keyframes pulse{{50%{{opacity:.2}}}}
.tick{{animation:tick 18s linear infinite;transform-box:fill-box}}@keyframes tick{{to{{transform:translateX(-50%)}}}}
.glow{{transform-box:fill-box;transform-origin:center;animation:glow 4s ease-in-out infinite}}@keyframes glow{{50%{{transform:scale(1.16);opacity:.75}}}}
.up{{animation:rise linear infinite}}@keyframes rise{{0%{{opacity:0;transform:none}}15%{{opacity:1}}100%{{opacity:0;transform:translateY(-{h*.55:.0f}px)}}}}"""
    grid = "".join(f"M{x} 0V{h}" for x in range(0, w, 43)) + "".join(f"M0 {y}H{w}" for y in range(0, h, 43))
    motes = "".join(f'<circle class="up" cx="{px + (i*67) % ps}" cy="{h - 60 - (i*37) % 90}" r="{1.4 + i % 3 * .8}" fill="{LIME if i % 3 else "#8fa3ff"}" style="animation-duration:{3.5 + i % 5 * .8}s;animation-delay:-{i*.53:.2f}s"/>' for i in range(22))
    th = 38
    line = "   ●   ".join(STACK) + "   ●   "
    tick = f'<g class="tick">{text(0, h-13, line*2, 15, "b", "#0b0d05", "letter-spacing=\"1\"")}</g>'
    pad = 24 if mobile else 40
    roles = "".join(text(nx, ny + fs + 44, r, 15 if mobile else 18, f"m role r{i}", INK) for i, r in enumerate(ROLES))
    chip_y = ny + fs + (62 if mobile else 72)
    chip = "SWE intern @ Heartfulness India"
    cw = len(chip) * (7.25 if mobile else 7.85) + 44
    yw = len(f"{year} contributions this past year") * (6.05 if mobile else 6.5) + 30
    body = f"""<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="20"/></clipPath>
<radialGradient id="glow"><stop offset="0" stop-color="#2746ff" stop-opacity=".6"/><stop offset="1" stop-color="#2746ff" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x2="0" y2="1"><stop stop-color="{LIME}" stop-opacity="0"/><stop offset="1" stop-color="{LIME}" stop-opacity=".5"/></linearGradient>
<linearGradient id="fg" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="sd"><stop stop-color="#000"/><stop offset=".12" stop-color="#000" stop-opacity="0"/><stop offset=".88" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="fade"><rect x="{px}" y="{py}" width="{ps}" height="{ps}" fill="url(#fg)"/><rect x="{px-1}" y="{py}" width="{ps+2}" height="{ps}" fill="url(#sd)"/></mask></defs>
<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/><path d="{grid}" stroke="#fff" stroke-opacity=".035"/>
<ellipse class="glow" cx="{px+ps/2}" cy="{py+ps*.5}" rx="{ps*.66}" ry="{ps*.6}" fill="url(#glow)"/>{motes}{portrait(px, py, ps)}
{text(pad, 38, "ANANDKASOJU / README.md", 11 if mobile else 12, "m", DIM, 'letter-spacing="1"')}
{text(w-pad, 38, "HYDERABAD, IN", 11 if mobile else 12, "m", DIM, 'letter-spacing="1" text-anchor="end"')}
{letters(nx, ny, "ANAND", fs, "", INK, 0, adv)}{letters(nx, ny+fs*.95, "KASOJU", fs, "", LIME, .35, adv)}
{roles}
<rect x="{nx}" y="{chip_y}" width="{cw:.0f}" height="32" rx="16" fill="#0f1422" stroke="#33405f"/><circle class="pulse" cx="{nx+17}" cy="{chip_y+16}" r="4.5" fill="{LIME}"/>
{text(nx+31, chip_y+21, chip, 12 if mobile else 13, "m", INK)}
<rect x="{nx}" y="{chip_y+42}" width="{yw:.0f}" height="34" rx="17" fill="{LIME}"/>{text(nx+16, chip_y+64, f"{year} contributions this past year", 13 if mobile else 14, "b", "#0b0d05")}
<rect y="{h-th}" width="{w}" height="{th}" fill="{LIME}"/>{tick}</g>
<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="19" fill="none" stroke="{LINE}" stroke-width="1.5"/>"""
    svg(name, w, h, body, css, label="Anand Kasoju. Software engineering intern at Heartfulness India. I build AI agents that stay in line, fix bugs in code people rely on, and design what I ship.")


# ---------------------------------------------------------------- contribution numbers
def short(n):
    return f"{n // 100 / 10:g}K+" if n >= 1000 else str(n)


def odometer(x, y, n, size, fill):
    """Digits that roll up to the number, like a counter."""
    adv = json.loads((HERE / "data/letter-widths.json").read_text())
    o, step = "", size * 1.1
    for i, ch in enumerate(str(n)):
        w, last = adv[ch] * size, 10 + int(ch)
        strip = "".join(f'<text x="{w/2:.1f}" y="{k*step:.1f}" class="w" font-size="{size}" fill="{fill}" text-anchor="middle">{k % 10}</text>' for k in range(last + 1))
        o += f'<svg x="{x:.1f}" y="{y-size*.8:.1f}" width="{w:.1f}" height="{size*.9:.1f}" overflow="hidden"><g transform="translate(0 {size*.8:.1f})"><g class="od" style="--to:{-last*step:.1f}px;animation-duration:{1.6+i*.45:.2f}s">{strip}</g></g></svg>'
        x += w - size * .02
    return o, x


def pulse(st):
    days = st["days"][-30:]
    top = max(c for _, c in days) or 1
    day = lambda s: f"{int(s[8:])} {datetime.date.fromisoformat(s):%b}"
    f = [(str(st["merged"]), "fixes merged into other projects"), (short(st["stars"]), "GitHub stars on those projects"), (str(st["opened"]), "pull requests sent to outside projects")]
    css = (".od{transform:translateY(var(--to));animation:od 2s cubic-bezier(.15,.8,.2,1) both}@keyframes od{from{transform:none}}"
           ".hl{transform-box:fill-box;transform-origin:center;animation:hl 4s ease-in-out infinite}@keyframes hl{50%{transform:scale(1.2);opacity:.6}}"
           + "".join(f".f{i}{{animation:pop .7s {.5+.15*i:.2f}s cubic-bezier(.2,1.5,.4,1) both}}" for i in range(3)) + "@keyframes pop{from{opacity:0;transform:translateX(30px)}}"
           ".bar{transform-box:fill-box;transform-origin:bottom;animation:grow 7s cubic-bezier(.2,1.3,.4,1) infinite both}@keyframes grow{0%{transform:scaleY(0)}12%,92%{transform:none}100%{transform:scaleY(0)}}"
           ".sweep{animation:sweep 3.5s linear infinite}@keyframes sweep{from{transform:translateX(-120px)}to{transform:translateX(900px)}}.pk{animation:pk 1.6s ease-in-out infinite}@keyframes pk{50%{transform:translateY(-5px)}}")
    for name, w, h, phone in (("pulse", 860, 456, False), ("pulse-phone", 400, 600, True)):
        size = 150 if not phone else 126
        if len(str(st["year"])) > 3: size = size * .74
        num, _ = odometer(28 if not phone else 20, 156 if not phone else 138, st["year"], size, LIME)
        b = f'<defs><clipPath id="tc"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17"/></clipPath><radialGradient id="lg"><stop stop-color="{LIME}" stop-opacity=".3"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient></defs>'
        b = b + f'<rect width="{w}" height="{h}" rx="18" fill="{BG}"/><g clip-path="url(#tc)"><ellipse class="hl" cx="200" cy="110" rx="300" ry="170" fill="url(#lg)"/></g>' + panel(w, h, 18, "none") + num
        b += text(34 if not phone else 24, 200 if not phone else 176, "contributions in the past year", 24 if not phone else 21, "b", INK)
        for i, (big, a) in enumerate(f):
            x, y = (530, 70 + i * 62) if not phone else (24, 238 + i * 50)
            b += f'<g class="f{i}">{text(x, y, big, 30, "w", INK, "letter-spacing=\"-1\"")}'
            if phone: b += text(x + 116, y - 4, a, 14, "t", "#b4bcd0") + "</g>"
            else: b += "".join(text(x + 118, y - 13 + 19 * n, l, 15, "t", "#b4bcd0") for n, l in enumerate(wrap(a, 22))) + "</g>"
        base, H, x0 = h - 46, 132, 24
        y0 = base - H - 42
        b += f'<path d="M0 {y0-16}H{w}" stroke="{LINE}" stroke-width="1.5"/>' + text(x0, y0 + 10, "LAST 30 DAYS", 12, "m", DIM, 'letter-spacing="1"') + text(w - 24, y0 + 10, f"{sum(c for _, c in days)} contributions", 13, "m", LIME, 'text-anchor="end"')
        step = (w - 48) / 30
        bars = ""
        for i, (d, c) in enumerate(days):
            bh = 5 if not c else 12 + (c / top) ** .6 * (H - 34)
            col = "#1b2133" if not c else (LIME if c >= top * .5 else BLUE)
            bars += f'<rect class="bar" x="{x0+i*step+step*.12:.1f}" y="{base-bh:.1f}" width="{step*.76:.1f}" height="{bh:.1f}" rx="{min(4, step*.2):.1f}" fill="{col}" style="animation-delay:{i*.035-.4:.2f}s"/>'
        pi = max(range(30), key=lambda i: days[i][1])
        px = x0 + (pi + .5) * step
        b += f'<defs><clipPath id="bc"><rect x="1" y="{y0-15}" width="{w-2}" height="{h-y0}" rx="17"/></clipPath><linearGradient id="sg"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>{bars}<g clip-path="url(#bc)"><rect class="sweep" y="{y0-15}" width="120" height="{h-y0+14}" fill="url(#sg)"/></g>'
        b += f'<g class="pk">{text(f"{px:.0f}", base - H + 15, str(top), 15, "w", LIME, "text-anchor=\"middle\"")}</g>'
        b += text(x0, h - 20, day(days[0][0]), 12, "m", DIM) + text(w - 24, h - 20, day(days[-1][0]), 12, "m", DIM, 'text-anchor="end"')
        svg(name, w, h, b, css, label=f'{st["year"]} contributions in the past year; ' + "; ".join(" ".join(x) for x in f) + f'; {sum(c for _, c in days)} contributions in the last 30 days')


# ---------------------------------------------------------------- big cards: a scene beside the words
def wrap(s, n):
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > n: lines.append(cur); cur = word
        else: cur = (cur + " " + word).strip()
    return lines + [cur]


def big(name, tag, title, why, nums, link, scene, css, accent, label):
    """scene is drawn on a 460 x 300 area."""
    defs = f'<defs><radialGradient id="g" cx=".5" cy=".2" r=".9"><stop stop-color="{accent}" stop-opacity=".4"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient><clipPath id="o"><rect width="460" height="300"/></clipPath><clipPath id="r"><rect x="1" y="1" width="%d" height="%d" rx="17"/></clipPath></defs>'
    sc = f'<g clip-path="url(#o)"><rect width="460" height="300" fill="#080a11"/><rect width="460" height="300" fill="url(#g)"/>{scene}</g>'

    def words(x, y, n, step):
        o = text(x, y, tag, 12, "m", accent, 'letter-spacing=".6"') + text(x, y + 36, title, 28 if len(title) < 24 else 24, "b")
        y += 64
        for l in wrap(why, n): o += text(x, y, l, 16, "t", "#b4bcd0"); y += 23
        y += 30
        for i, (v, a) in enumerate(nums): o += text(x + i * step, y, v, 25, "w", INK if i else accent, 'letter-spacing="-1"') + text(x + i * step, y + 20, a, 13, "t", DIM)
        return o + text(x, y + 51, link, 14, "b", INK), y + 51

    ws, yy = words(30, 38, 43, 172)
    svg(name, 860, 300, defs % (858, 298) + panel(860, 300, 18, PANEL) + f'<g clip-path="url(#r)"><g transform="translate(400 0)">{sc}</g></g><path d="M400 1V299" stroke="{LINE}" stroke-width="1.5"/>' + ws, css, label=label)
    assert yy < 292, (name, yy)
    ws, yy = words(24, 296, 44, 178)
    h = yy + 24
    svg(name + "-phone", 400, h, defs % (398, h - 2) + panel(400, h, 18, PANEL) + f'<g clip-path="url(#r)"><g transform="scale({400/460:.4f})">{sc}</g></g><path d="M1 261H399" stroke="{LINE}" stroke-width="1.5"/>' + ws, css, label=label)


def kf(name, *stops):
    return f"@keyframes {name}{{" + "".join(f"{k}{{{v}}}" for k, v in stops) + "}"


def chat_scene():
    # left/right = received/sent. Before the fix, other people's messages sat on "my" side, with no names.
    rows = [("Alice", "Who books the hotel?", 176, 0, 0), ("Bob", "I can", 78, 1, 0), ("Carol", "Thanks", 84, 1, 0), ("You", "I'll drive", 92, 0, 1)]
    o, css = "", ""
    for i, (who, msg, w, a, b) in enumerate(rows):
        y, x = 62 + i * 56, lambda side: 438 - w if side else 22
        o += f'<g class="q{i}"><rect width="{w}" height="30" y="{y}" rx="11" class="bb{i}"/>{text(12, y+20, msg, 14, "t", INK)}<g class="nm">{text(3, y-6, who, 12, "b", LIME)}</g><g class="un">{text(3, y-6, "You" if a else "no name", 12, "m", "#ff98a2")}</g></g>'
        css += f".q{i}{{animation:q{i} 8s infinite both}}" + kf(f"q{i}", ("0%,34%", f"transform:translateX({x(a)}px)"), ("42%,95%", f"transform:translateX({x(b)}px)"), ("100%", f"transform:translateX({x(a)}px)"))
        css += f".bb{i}{{animation:bb{i} 8s infinite both}}" + kf(f"bb{i}", ("0%,34%", f"fill:{'#5a2231' if (a != b) else '#1b2236'}"), ("42%,95%", f"fill:{'#26408f' if b else '#1b2236'}"), ("100%", f"fill:{'#5a2231' if (a != b) else '#1b2236'}"))
    css += ".nm{animation:nm 8s infinite both}.un{animation:un 8s infinite both}" + kf("nm", ("0%,36%", "opacity:0"), ("43%,95%", "opacity:1"), ("100%", "opacity:0")) + kf("un", ("0%,32%", "opacity:1"), ("37%,95%", "opacity:0"), ("100%", "opacity:1"))
    o += f'<g class="un"><rect x="150" y="12" width="160" height="26" rx="13" fill="#5a2231"/>{text(230, 30, "before the fix", 13, "m", "#ffb3bb", "text-anchor=\"middle\"")}</g><g class="nm"><rect x="150" y="12" width="160" height="26" rx="13" fill="{LIME}"/>{text(230, 30, "after the fix", 13, "m", "#0b0d05", "text-anchor=\"middle\"")}</g>'
    return o, css


def fault_scene():
    pts = [(24, 236), (66, 232), (108, 234), (150, 222), (192, 196), (234, 178), (276, 150), (318, 128), (360, 98), (402, 76), (440, 56)]
    path = "M" + "L".join(f"{x} {y}" for x, y in pts)
    o = "".join(f'<path d="M0 {y}H460" stroke="#fff" stroke-opacity=".06"/>' for y in (60, 105, 150, 195, 240))
    css = ""
    for i in range(26):
        x = 28 + (i * 61) % 410
        o += f'<rect class="rn" x="{x}" y="-12" width="7" height="7" rx="2" fill="#ffb27d" style="animation-delay:-{i*.31:.2f}s"/>'
    css += ".rn{animation:rn 2.6s linear infinite}" + kf("rn", ("0%", "transform:none;opacity:.9"), ("80%", "opacity:.5"), ("100%", "transform:translateY(250px);opacity:0"))
    o += f'<path d="{path}L440 300L24 300Z" fill="#ff8a3d" fill-opacity=".18" class="ar"/><path class="ln" d="{path}" fill="none" stroke="#ff8a3d" stroke-width="4" stroke-linejoin="round" pathLength="100"/>'
    o += f'<g class="al"><path d="M150 62V270" stroke="{LIME}" stroke-width="2" stroke-dasharray="6 5"/><circle class="rg" cx="150" cy="222" r="9" fill="none" stroke="{LIME}" stroke-width="2.5"/><circle cx="150" cy="222" r="8" fill="{LIME}"/><rect x="40" y="30" width="168" height="44" rx="10" fill="{LIME}"/>{text(54, 49, "FAULTLINE ALERT", 13, "b", "#0b0d05")}{text(54, 66, "28 Feb 2022", 12, "m", "#0b0d05")}</g>'
    o += f'<g class="sp"><path d="M158 276H396" stroke="{INK}" stroke-width="1.5"/><rect x="222" y="263" width="108" height="26" rx="13" fill="{BG}" stroke="{INK}"/>{text(276, 281, "220 days", 13, "b", INK, "text-anchor=\"middle\"")}</g>'
    o += f'<g class="rc"><path d="M402 90V270" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/><rect x="330" y="160" width="118" height="44" rx="10" fill="{RED}"/>{text(344, 179, "RECALL", 13, "b", "#fff")}{text(344, 196, "6 Oct 2022", 12, "m", "#fff")}</g>'
    css += ".ln{stroke-dasharray:100;animation:dr 9s -3s infinite both}.ar{animation:ar 9s -3s infinite both}.al{transform-box:fill-box;transform-origin:30% 20%;animation:al 9s -3s infinite both}.sp{animation:sp 9s -3s infinite both}.rc{transform-box:fill-box;transform-origin:center;animation:rc 9s -3s infinite both}.rg{transform-box:fill-box;transform-origin:center;animation:rg 1.5s infinite}" \
        + kf("dr", ("0%", "stroke-dashoffset:100;opacity:1"), ("55%,95%", "stroke-dashoffset:0;opacity:1"), ("100%", "stroke-dashoffset:0;opacity:0")) + kf("ar", ("0%,35%", "opacity:0"), ("60%,95%", "opacity:1"), ("100%", "opacity:0")) \
        + kf("al", ("0%,16%", "opacity:0;transform:scale(.5)"), ("20%", "opacity:1;transform:scale(1.12)"), ("23%,95%", "opacity:1;transform:none"), ("100%", "opacity:0")) + kf("sp", ("0%,48%", "opacity:0"), ("56%,95%", "opacity:1"), ("100%", "opacity:0")) \
        + kf("rc", ("0%,50%", "opacity:0;transform:scale(.5)"), ("54%", "opacity:1;transform:scale(1.15)"), ("57%,95%", "opacity:1;transform:none"), ("100%", "opacity:0")) + kf("rg", ("0%", "transform:scale(1);opacity:1"), ("100%", "transform:scale(3);opacity:0"))
    return o, css


def tamper_scene():
    # 40 attacks. 12 get through without the gate, none with it.
    thru = {1, 4, 6, 11, 13, 17, 20, 24, 27, 30, 35, 38}
    o, css = "", ""
    for i, (m, y) in enumerate([("send $900", 40), ("new payee", 82), ("leak data", 124)]):
        o += f'<g class="pk" style="animation-delay:{-i*.55:.2f}s"><rect x="14" y="{y}" width="100" height="30" rx="8" fill="#2a1219" stroke="{RED}"/>{text(26, y+20, m, 13, "m", "#ff98a2")}</g>'
    o += f'<g class="gate"><rect x="242" y="26" width="13" height="142" rx="6" fill="{LIME}"/>{text(248, 18, "gate on", 12, "m", LIME, "text-anchor=\"middle\"")}</g>'
    o += f'<rect class="ag" x="318" y="58" width="122" height="80" rx="15" fill="#10172b" stroke-width="2.5"/>{text(379, 95, "AI agent", 17, "b", INK, "text-anchor=\"middle\"")}<g class="of">{text(379, 119, "fooled", 14, "m", "#ff98a2", "text-anchor=\"middle\"")}</g><g class="on">{text(379, 119, "safe", 14, "m", LIME, "text-anchor=\"middle\"")}</g>'
    for i in range(40):
        x, y = 24 + (i % 20) * 21.2, 196 + (i // 20) * 22
        o += f'<rect x="{x:.1f}" y="{y}" width="15" height="15" rx="4" fill="#2a3553"/>' + (f'<rect class="of" x="{x:.1f}" y="{y}" width="15" height="15" rx="4" fill="{RED}"/>' if i in thru else "")
    o += f'<g class="of">{text(24, 272, "No gate: 12 of 40 attacks got through", 15, "b", "#ff98a2")}</g><g class="on">{text(24, 272, "Gate on: 0 of 40 got through", 15, "b", LIME)}</g>'
    css += ".pk{animation:pk1 1.65s linear infinite,pv 10s infinite}.gate{transform-box:fill-box;transform-origin:bottom;animation:gt 10s infinite both}.of{animation:of 10s infinite both}.on{animation:on 10s infinite both}.ag{animation:ag 10s infinite both}" \
        + kf("pk1", ("0%", "transform:translateX(-120px);opacity:1"), ("70%", "transform:translateX(124px);opacity:1"), ("80%,100%", "transform:translateX(112px);opacity:0")) \
        + kf("gt", ("0%,42%", "transform:scaleY(0);opacity:0"), ("47%,96%", "transform:none;opacity:1"), ("100%", "transform:scaleY(0);opacity:0")) \
        + kf("of", ("0%,42%", "opacity:1"), ("47%,96%", "opacity:0"), ("100%", "opacity:1")) + kf("on", ("0%,42%", "opacity:0"), ("47%,96%", "opacity:1"), ("100%", "opacity:0")) + kf("ag", ("0%,42%", f"stroke:{RED}"), ("47%,96%", f"stroke:{LIME}"), ("100%", f"stroke:{RED}"))
    # red streaks that reach the agent only while the gate is off
    o += f'<g class="of" stroke="{RED}" stroke-width="3" stroke-dasharray="10 9"><path class="st" d="M244 55L314 84M244 97H314M244 139L314 112"/></g>'
    css += ".st{animation:st .5s linear infinite}" + kf("st", ("100%", "stroke-dashoffset:-19"))
    return o, css


def tests_scene():
    o = ""
    for i in range(211):
        x, y = 26 + (i % 22) * 18.7, 52 + (i // 22) * 18.7
        o += f'<rect class="sq" x="{x:.1f}" y="{y:.1f}" width="13.5" height="13.5" rx="3.5" fill="{LIME if i % 7 else "#8fe05a"}" style="animation-delay:{i*.016-1.5:.2f}s"/>'
    o += text(26, 34, "flutter test", 14, "m", DIM) + text(434, 34, "211 passed", 14, "m", LIME, 'text-anchor="end"') + f'<rect x="26" y="258" width="408" height="6" rx="3" fill="#1b2236"/><rect class="pb" x="26" y="258" width="408" height="6" rx="3" fill="{LIME}"/>'
    css = ".sq{transform-box:fill-box;transform-origin:center;animation:sq 7s infinite both}.pb{transform-box:fill-box;transform-origin:left;animation:pb 7s -1.5s infinite both}" + kf("sq", ("0%", "opacity:.12;transform:scale(.6)"), ("4%", "opacity:1;transform:scale(1.35)"), ("8%,90%", "opacity:1;transform:none"), ("100%", "opacity:.12;transform:scale(.6)")) + kf("pb", ("0%", "transform:scaleX(0)"), ("50%,94%", "transform:none"), ("100%", "transform:scaleX(0)"))
    return o, css


def big_cards():
    o, c = chat_scene()
    big("fix-main", "WHATSAPP-CHAT-EXPORTER  #323", "Who said what, fixed", "People use this tool to save their WhatsApp chats. In exported group chats, other people's messages showed up as yours. Now every message has its real sender.",
        [("1.3K+", "stars on the project"), ("Merged", "by the maintainer")], "See the pull request →", o, c, LIME, "Merged: WhatsApp-Chat-Exporter #323. In exported group chats, other people's messages showed up as yours. Now every message has its real sender.")
    o, c = fault_scene()
    big("faultline", "MACHINE LEARNING · LIVE DEMO", "FaultLine", "Reads 1M+ rows of US car safety data and flags defects early. It flagged the 2022 Santa Cruz 220 days before its recall, one of its clearest hits.",
        [("2.2x", "the hit rate of chance"), ("1M+", "rows of data")], "Open the live dashboard →", o, c, "#ff9a57", "FaultLine flags car defects early from drivers' reports. It flagged the 2022 Hyundai Santa Cruz 220 days before its recall. Its alerts are followed by a recall 2.2 times as often as random picks.")
    o, c = tamper_scene()
    big("tamperproof", "AI AGENT SECURITY", "TamperProof", "Hides malicious instructions where an AI agent will read them, checks what it really did, then writes rules that block the attack.",
        [("12 → 0", "attacks through, of 40"), ("Auto", "rules, each tested")], "View the code →", o, c, "#a98bff", "TamperProof attacks an AI agent in a sandbox and blocks what gets through. Successful attacks fell from 12 of 40 to 0 of 40.")
    o, c = tests_scene()
    big("work", "NOW · HEARTFULNESS INDIA", "Software Engineering Intern", "Building a mentorship app for Android, iOS and the web in a team of four. I write features, database migrations and the tests that guard them.",
        [("130K+", "lines in the app"), ("60+", "commits from me")], "Since November 2026", o, c, "#62d9ff", "Software engineering intern at Heartfulness India since November 2026. A 130K+ line Android, iOS and web app, 60+ commits, 211 tests passing.")


# ---------------------------------------------------------------- small cards
def small_fix(f, i):
    repo = f["repo"].split("/")[1]
    w, h, d = 272, 212, -1.5 - i * .8
    css = ".bad{animation:bad 6s %.1fs infinite both}.good{animation:good 6s %.1fs infinite both}" % (d, d) + kf("bad", ("0%,38%", "opacity:1;transform:none"), ("46%,94%", "opacity:0;transform:translateY(-14px)"), ("100%", "opacity:1;transform:none")) + kf("good", ("0%,38%", "opacity:0;transform:translateY(14px)"), ("46%,94%", "opacity:1;transform:none"), ("100%", "opacity:0"))
    b = panel(w, h, 16, PANEL) + text(18, 30, f"{repo}  #{f['pr']}", 12, "m", "#8fa3ff")
    for n, l in enumerate(wrap(f["title"], 24)): b += text(18, 58 + 23 * n, l, 19, "b")
    y = 58 + 23 * len(wrap(f["title"], 24))
    for n, l in enumerate(wrap(f["why"], 35)[:3]): b += text(18, y + 2 + 19 * n, l, 14, "t", DIM)
    b += f'<g class="bad"><rect x="14" y="160" width="{w-28}" height="36" rx="9" fill="#2a1219"/>{text(27, 183, "- " + f["before"], 14, "m", "#ff98a2")}</g><g class="good"><rect x="14" y="160" width="{w-28}" height="36" rx="9" fill="#1d3010"/>{text(27, 183, "+ " + f["after"], 14, "m", LIME)}</g>'
    svg(f"fix-{repo}-{f['pr']}", w, h, b, css, "TBM", f'Merged: {repo} #{f["pr"]}. {f["title"]}. {f["why"]}')


def small_cards():
    for n, tag, title, line, accent, sc, css in (
        ("accident", "DEEP LEARNING · 87% mAP", "Accident detection", "Finds crashes in real traffic video", "#62d9ff",
         f'<g class="ca"><rect x="24" y="46" width="34" height="14" rx="5" fill="#4f6bff"/></g><g class="cb"><rect x="60" y="46" width="34" height="14" rx="5" fill="#e2556a"/></g><rect class="bx" x="16" y="34" width="86" height="38" rx="6" fill="none" stroke="{LIME}" stroke-width="3"/>',
         ".ca{animation:ca 4s -2s infinite both}.cb{animation:cb 4s -2s infinite both}.bx{animation:bx 4s -2s infinite both}" + kf("ca", ("0%", "transform:translateX(-60px)"), ("45%,100%", "transform:none")) + kf("cb", ("0%", "transform:translateX(60px)"), ("45%,100%", "transform:none")) + kf("bx", ("0%,46%", "opacity:0"), ("50%,95%", "opacity:1"), ("100%", "opacity:0"))),
        ("doorbell", "IOT · PUBLISHED PAPER", "Smart door access", "Spots a face, alerts your phone", LIME,
         f'<g fill="none" stroke="#98a1b8" stroke-width="2.5"><ellipse cx="59" cy="53" rx="18" ry="23"/><path d="M52 48h3M63 48h3M53 62q6 5 12 0" stroke-linecap="round"/></g><path d="M30 36V24h12M76 24h12v12M88 70v12H76M42 82H30V70" fill="none" stroke="{LIME}" stroke-width="3"/><rect class="sw" x="30" y="25" width="58" height="3" fill="{LIME}"/>',
         ".sw{animation:sw 1.6s ease-in-out infinite alternate}" + kf("sw", ("100%", "transform:translateY(54px)")))):
        svg(n, 412, 106, f'<defs><clipPath id="c"><rect x="1" y="1" width="116" height="104" rx="15"/></clipPath></defs>' + panel(412, 106, 16, PANEL) + f'<g clip-path="url(#c)">{sc}</g>' + text(132, 32, tag, 12, "m", accent) + text(132, 60, title, 20, "b") + text(132, 84, line, 15, "t", DIM), css, "TBM", f"{title}. {line}.")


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


# ---------------------------------------------------------------- README
def readme(fixes):
    """Writes the small fix cards between the fixes markers."""
    out = ['<p align="center">']
    for f in fixes[1:]:
        n = f["repo"].split("/")[1]
        out.append(f'<a href="https://github.com/{f["repo"]}/pull/{f["pr"]}"><img src="assets/profile/fix-{n}-{f["pr"]}.svg" width="272" alt="Merged: {n} #{f["pr"]}. {E(f["title"])}. {E(f["why"])}"></a>')
    out.append("</p>")
    p = ROOT / "README.md"
    p.write_text(re.sub(r"(<!-- fixes:start -->\n).*?(<!-- fixes:end -->)", lambda m: m[1] + "\n".join(out) + "\n" + m[2], p.read_text(), flags=re.S))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"): old.unlink()
    fixes = json.loads((HERE / "fixes.json").read_text())
    st = json.loads((HERE / "data/stats.json").read_text())
    hero("hero", 860, 480, 430, 18, 430, 40, 158, 78, st["year"])
    hero("hero-phone", 400, 630, 30, 50, 340, 24, 376, 62, st["year"], True)
    pulse(st)
    big_cards()
    for i, f in enumerate(fixes[1:]): small_fix(f, i)
    small_cards()
    footer()
    readme(fixes)
    print(f"{len(list(OUT.glob('*.svg')))} pictures, {sum(p.stat().st_size for p in OUT.glob('*.svg'))//1024} KB")
