# Generates the flat, poster-style project covers used in the Projects section.
# Usage: python3 scripts/generate-project-logos.py public
import math
import sys

OUT = sys.argv[1]
W, H = 1600, 900
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def cover(theme, art, centre, backdrop):
    """Text-free cover: brand background, a project-specific backdrop, centred illustration."""
    bg = theme[0]
    cx, cy = centre
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<rect width="{W}" height="{H}" fill="{bg}"/>
{backdrop(theme)}
<g transform="translate(800 450) scale(1.2) translate({-cx} {-cy})">
{art}
</g>
</svg>'''


# Backdrops (one per project)
def bg_blueprint(theme):
    """Architect's drawing sheet: fine grid, bold grid every 5th line, corner marks."""
    _bg, deep, light, _ink = theme
    fine, bold = [], []
    step = 40
    for i, x in enumerate(range(0, W + 1, step)):
        (bold if i % 5 == 0 else fine).append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
    for j, y in enumerate(range(0, H + 1, step)):
        (bold if j % 5 == 0 else fine).append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    marks = ''.join(
        f'<path d="M {x} {y + dy * 40} V {y} H {x + dx * 40}" fill="none" stroke="{light}" stroke-width="4" opacity="0.6"/>'
        for x, y, dx, dy in [(60, 60, 1, 1), (W - 60, 60, -1, 1), (60, H - 60, 1, -1), (W - 60, H - 60, -1, -1)]
    )
    return (f'<g stroke="{light}" stroke-width="1" opacity="0.10">{"".join(fine)}</g>'
            f'<g stroke="{light}" stroke-width="2" opacity="0.18">{"".join(bold)}</g>' + marks)


def bg_circuit(theme):
    """Circuit board: right-angled traces ending in solder pads."""
    _bg, deep, light, _ink = theme
    traces = [
        [(0, 150), (220, 150), (300, 230), (520, 230)],
        [(0, 760), (180, 760), (260, 680), (430, 680)],
        [(1600, 140), (1380, 140), (1300, 220), (1120, 220)],
        [(1600, 770), (1420, 770), (1340, 690), (1180, 690)],
        [(380, 0), (380, 90), (460, 170)],
        [(1240, 900), (1240, 820), (1160, 740)],
        [(0, 450), (120, 450)],
        [(1600, 450), (1480, 450)],
    ]
    paths = ''.join('<polyline points="' + ' '.join(f'{x},{y}' for x, y in t) + '"/>' for t in traces)
    pads = ''.join(f'<circle cx="{t[-1][0]}" cy="{t[-1][1]}" r="9"/>' for t in traces)
    return (f'<g fill="none" stroke="{light}" stroke-width="4" stroke-linejoin="round" opacity="0.28">{paths}</g>'
            f'<g fill="{light}" opacity="0.45">{pads}</g>')


def bg_rings(theme):
    """AI signal: concentric rings from the centre plus small sparkles."""
    _bg, deep, light, _ink = theme
    rings = ''.join(f'<circle cx="800" cy="450" r="{r}" fill="none" stroke="{light}" stroke-width="2" opacity="{op}"/>'
                    for r, op in [(300, 0.22), (420, 0.16), (540, 0.11), (660, 0.07), (780, 0.05)])

    def sparkle(x, y, r, op):
        return (f'<path d="M {x} {y - r} Q {x} {y} {x + r} {y} Q {x} {y} {x} {y + r} Q {x} {y} {x - r} {y} '
                f'Q {x} {y} {x} {y - r} Z" fill="{light}" opacity="{op}"/>')

    sparkles = ''.join(sparkle(x, y, r, o) for x, y, r, o in
                       [(170, 160, 26, 0.5), (1430, 180, 20, 0.45), (230, 720, 18, 0.35), (1390, 730, 28, 0.45),
                        (520, 120, 12, 0.3), (1120, 800, 14, 0.3)])
    return rings + sparkles


def bg_ruled(theme):
    """Reading page: ruled lines with a margin and a few scattered quote marks."""
    _bg, deep, light, _ink = theme
    rules = ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(60, H, 56))
    margin = f'<line x1="150" y1="0" x2="150" y2="{H}" stroke="{light}" stroke-width="3" opacity="0.3"/>'
    quotes = ''.join(
        f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-size="{sz}" font-weight="700" '
        f'fill="{light}" opacity="{o}">\u201c</text>'
        for x, y, sz, o in [(230, 260, 160, 0.22), (1360, 250, 120, 0.18), (1400, 790, 180, 0.2), (260, 800, 110, 0.15)])
    return f'<g stroke="{light}" stroke-width="2" opacity="0.12">{rules}</g>' + margin + quotes


# Image2BIM
def iso(x, y, z, s=46, cx=1140, cy=470):
    c, sn = math.cos(math.radians(30)), math.sin(math.radians(30))
    return (cx + (x - y) * c * s, cy + (x + y) * sn * s - z * s)


def poly(pts, fill, op=1, stroke=None, sw=0):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    return '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="{fill}" opacity="{op}"{st}/>'


def image2bim_art():
    X, Y, Hh = 7, 5, 3.4
    floor = poly([iso(0, 0, 0), iso(X, 0, 0), iso(X, Y, 0), iso(0, Y, 0)], '#dbece9')
    back = poly([iso(0, 0, 0), iso(X, 0, 0), iso(X, 0, Hh), iso(0, 0, Hh)], '#ffffff')
    left = poly([iso(0, 0, 0), iso(0, Y, 0), iso(0, Y, Hh), iso(0, 0, Hh)], '#e8f3f1')
    door = poly([iso(0, 1.6, 0), iso(0, 3.0, 0), iso(0, 3.0, 2.2), iso(0, 1.6, 2.2)], '#406d69')
    window = poly([iso(2.2, 0, 1.4), iso(4.6, 0, 1.4), iso(4.6, 0, 2.6), iso(2.2, 0, 2.6)], '#a1cfc7')
    part = poly([iso(4.2, 0, 0), iso(4.2, 2.6, 0), iso(4.2, 2.6, Hh), iso(4.2, 0, Hh)], '#f2f7f6', stroke='#b7dad4', sw=2)
    cam = iso(2.4, 3.4, 1.3)
    rays = ''.join(
        f'<line x1="{cam[0]:.0f}" y1="{cam[1]:.0f}" x2="{x:.0f}" y2="{y:.0f}"/>'
        for x, y in [iso(0, 0, Hh), iso(X, 0, Hh), iso(0, Y, 0), iso(X, Y, 0)]
    )
    shadow = f'<ellipse cx="1150" cy="745" rx="300" ry="34" fill="#182e2c" opacity="0.35"/>'
    return (shadow + floor + back + left + window + door + part
            + f'<g stroke="#beac82" stroke-width="3" stroke-dasharray="10 9" opacity="0.9">{rays}</g>'
            + f'<circle cx="{cam[0]:.0f}" cy="{cam[1]:.0f}" r="22" fill="#beac82"/>'
            + f'<circle cx="{cam[0]:.0f}" cy="{cam[1]:.0f}" r="9" fill="#ffffff"/>')


# Readium
def readium_art():
    px, py, pw, ph = 900, 170, 470, 560
    shadow = f'<rect x="{px + 18}" y="{py + 22}" width="{pw}" height="{ph}" rx="26" fill="#3f3524" opacity="0.45"/>'
    back = f'<rect x="{px + 40}" y="{py - 30}" width="{pw}" height="{ph}" rx="26" fill="#efe6d2"/>'
    page = f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="26" fill="#ffffff"/>'
    masthead = (f'<rect x="{px + 40}" y="{py + 44}" width="{pw - 80}" height="34" rx="10" fill="#6a5b3f"/>'
                f'<rect x="{px + 40}" y="{py + 96}" width="{pw - 80}" height="4" rx="2" fill="#d9c49a"/>')
    lines = []
    y = py + 140
    for i, w in enumerate([390, 360, 380, 300, 0, 0, 340, 370, 250]):
        if w:
            lines.append(f'<rect x="{px + 40}" y="{y}" width="{w}" height="14" rx="7" fill="#d8d0bf"/>')
        y += 40
    hl = (f'<rect x="{px + 30}" y="{py + 333}" width="380" height="34" rx="8" fill="#e8cf7a" opacity="0.85"/>'
          f'<rect x="{px + 40}" y="{py + 343}" width="360" height="14" rx="7" fill="#8a7650"/>')
    mark = (f'<path d="M {px + pw - 110} {py - 30} h 56 v 120 l -28 -24 l -28 24 z" fill="#b38f4d"/>')
    pen = (f'<g transform="translate({px + pw + 30} {py + 300}) rotate(35)">'
           f'<rect x="-18" y="-150" width="36" height="210" rx="10" fill="#d9c49a"/>'
           f'<rect x="-18" y="-150" width="36" height="46" rx="10" fill="#b38f4d"/>'
           f'<path d="M -18 60 L 0 104 L 18 60 Z" fill="#f3ecdc"/>'
           f'<path d="M -6 88 L 0 104 L 6 88 Z" fill="#e8cf7a"/></g>')
    # Scaled down so the whole page fits the 2.4:1 crop used by the project cards
    body = shadow + back + page + masthead + ''.join(lines) + hl + mark + pen
    return f'<g transform="translate(1186 446) scale(0.72) translate(-1186 -446)">{body}</g>'


# C Compiler (ARM64)
def compiler_art():
    chip_x, chip_y, s = 880, 290, 250
    pins = []
    for i in range(6):
        p = 30 + i * (s - 60) / 5
        pins += [f'<rect x="{chip_x + p - 8:.0f}" y="{chip_y - 30}" width="16" height="24" rx="4"/>',
                 f'<rect x="{chip_x + p - 8:.0f}" y="{chip_y + s + 6}" width="16" height="24" rx="4"/>',
                 f'<rect x="{chip_x - 30}" y="{chip_y + p - 8:.0f}" width="24" height="16" rx="4"/>',
                 f'<rect x="{chip_x + s + 6}" y="{chip_y + p - 8:.0f}" width="24" height="16" rx="4"/>']
    chip = (f'<g fill="#ccd7e5">{"".join(pins)}</g>'
            f'<rect x="{chip_x}" y="{chip_y}" width="{s}" height="{s}" rx="30" fill="#ffffff"/>'
            f'<text x="{chip_x + s / 2}" y="{chip_y + s / 2 + 55}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="170" font-weight="800" fill="#40536d">C</text>')
    arrow = ('<g fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">'
             f'<path d="M {chip_x + s + 50} {chip_y + s / 2} H {chip_x + s + 120}"/>'
             f'<path d="M {chip_x + s + 98} {chip_y + s / 2 - 22} L {chip_x + s + 122} {chip_y + s / 2} '
             f'L {chip_x + s + 98} {chip_y + s / 2 + 22}"/></g>')
    cx, cy = 1270, 250
    bars = [(0, 70, '#b0c1d7'), (1, 190, '#e0e6ef'), (1, 150, '#e0e6ef'), (1, 170, '#e0e6ef'),
            (1, 110, '#e0e6ef'), (0, 60, '#b0c1d7'), (1, 140, '#e0e6ef')]
    code = ''.join(
        f'<rect x="{cx + 30 + indent * 30}" y="{cy + 92 + i * 40}" width="{w}" height="14" rx="7" fill="{c}"/>'
        for i, (indent, w, c) in enumerate(bars)
    )
    card = (f'<rect x="{cx}" y="{cy}" width="300" height="400" rx="24" fill="#243045"/>'
            f'<rect x="{cx}" y="{cy}" width="300" height="60" rx="24" fill="#334157"/>'
            f'<rect x="{cx}" y="{cy + 36}" width="300" height="24" fill="#334157"/>'
            f'<circle cx="{cx + 34}" cy="{cy + 30}" r="8" fill="#b0c1d7"/>'
            f'<circle cx="{cx + 60}" cy="{cy + 30}" r="8" fill="#b0c1d7" opacity="0.6"/>'
            f'<circle cx="{cx + 86}" cy="{cy + 30}" r="8" fill="#b0c1d7" opacity="0.35"/>' + code)
    return chip + arrow + card


# JARVIS
def jarvis_art():
    hx, hy = 960, 300
    robot = (f'<rect x="{hx + 105}" y="{hy - 60}" width="10" height="50" rx="5" fill="#ebe9f3"/>'
             f'<circle cx="{hx + 110}" cy="{hy - 66}" r="16" fill="#beac82"/>'
             f'<rect x="{hx}" y="{hy}" width="220" height="190" rx="48" fill="#ffffff"/>'
             f'<rect x="{hx + 30}" y="{hy + 45}" width="160" height="80" rx="40" fill="#3e3464"/>'
             f'<circle cx="{hx + 78}" cy="{hy + 85}" r="15" fill="#c5bedd"/>'
             f'<circle cx="{hx + 142}" cy="{hy + 85}" r="15" fill="#c5bedd"/>'
             f'<rect x="{hx + 80}" y="{hy + 145}" width="60" height="10" rx="5" fill="#c5bedd"/>'
             f'<rect x="{hx - 22}" y="{hy + 70}" width="22" height="60" rx="11" fill="#ebe9f3"/>'
             f'<rect x="{hx + 220}" y="{hy + 70}" width="22" height="60" rx="11" fill="#ebe9f3"/>'
             f'<rect x="{hx + 40}" y="{hy + 205}" width="140" height="110" rx="30" fill="#ebe9f3"/>')

    def bubble(x, y, w, h, fill, line_fill, n, tail_left):
        tail = (f'<path d="M {x + 30} {y + h} l 0 28 l 34 -28 z" fill="{fill}"/>' if tail_left
                else f'<path d="M {x + w - 30} {y + h} l 0 28 l -34 -28 z" fill="{fill}"/>')
        ls = ''.join(f'<rect x="{x + 26}" y="{y + 26 + i * 26}" width="{w - 52 - (i % 2) * 40}" height="12" rx="6" fill="{line_fill}"/>'
                     for i in range(n))
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{fill}"/>' + tail + ls

    return (robot
            + bubble(1240, 200, 260, 110, '#ffffff', '#dad5ea', 3, True)
            + bubble(1270, 380, 240, 84, '#9b8fc5', '#ebe9f3', 2, False))


THEMES = {
    'Image2BIM': ('#406d69', '#335754', '#a1cfc7', '#dbece9'),
    'Readium': ('#6a5b3f', '#57492f', '#d9c49a', '#f3ecdc'),
    'CCompiler': ('#40536d', '#334157', '#b0c1d7', '#e6ebf2'),
    'JARVIS': ('#49416c', '#393357', '#c5bedd', '#ebe9f3'),
}

# name -> (illustration, visual centre of the illustration, backdrop)
COVERS = {
    'Image2BIM': (image2bim_art, (1150, 520), bg_blueprint),
    'Readium': (readium_art, (1186, 446), bg_ruled),
    'CCompiler': (compiler_art, (1225, 450), bg_circuit),
    'JARVIS': (jarvis_art, (1225, 440), bg_rings),
}

for name, (art, centre, backdrop) in COVERS.items():
    with open(f'{OUT}/{name}.svg', 'w') as f:
        f.write(cover(THEMES[name], art(), centre, backdrop))
print('ok')
