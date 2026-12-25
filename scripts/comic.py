"""Tiny comic-drawing kit: lettering as outlines, the blank-headed guy, panels, bursts."""
import json, math, os, random

G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "glyphs.json"), encoding="utf-8"))
INK, WHITE = "#14082E", "#FFFFFF"
BLUE, PINK, YEL, ORG, CYAN, LILAC = "#3A22F2", "#FF2E88", "#FFE600", "#FF6A13", "#19E3D1", "#D9CFFF"


def width(s, size, font="txt", track=0):
    return sum(G[font][c][0] + track for c in s) * size / 1000


def text(x, y, s, size, fill=INK, font="txt", anchor="start", stroke=None, sw=0, track=0, extra=""):
    """Lettering drawn as shapes, so GitHub needs no fonts."""
    w = width(s, size, font, track)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    k = size / 1000
    out, cx = [], 0
    for c in s:
        adv, d = G[font][c]
        if d:
            out.append(f'<path transform="translate({cx:.0f})" d="{d}"/>')
        cx += adv + track
    st = f' stroke="{stroke}" stroke-width="{sw / k:.0f}" stroke-linejoin="round" paint-order="stroke"' if stroke else ""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{fill}"{st} {extra}>{"".join(out)}</g>'


def lines(x, y, rows, size, lead=1.28, **kw):
    return "".join(text(x, y + i * size * lead, r, size, **kw) for i, r in enumerate(rows))


def extruded(x, y, s, size, fill, depth=20, side=INK, dx=1, dy=1, outline=10, font="big", anchor="start", track=0):
    """Fat 3D sign-painter lettering."""
    b = ""
    for i in range(depth, 0, -4):
        b += text(x + i * dx, y + i * dy, s, size, side, font, anchor, side, outline, track)
    return b + text(x, y, s, size, fill, font, anchor, INK, outline, track)


def pts(p):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in p)


def poly(p, fill, sw=0, extra=""):
    st = f' stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ""
    return f'<polygon points="{pts(p)}" fill="{fill}"{st} {extra}/>'


def burst(cx, cy, rx, ry, n, fill, sw=8, inner=.72, seed=1, extra=""):
    r = random.Random(seed)
    p = []
    for i in range(n * 2):
        a = math.pi * i / n + r.uniform(-.05, .05)
        k = r.uniform(.9, 1.08) if i % 2 == 0 else inner * r.uniform(.93, 1.05)
        p.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    return poly(p, fill, sw, extra)


def rays(cx, cy, r, n, fill, op=1):
    d = ""
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .5) / n
        d += f"M{cx} {cy}L{cx + r * math.cos(a):.0f} {cy + r * math.sin(a):.0f}L{cx + r * math.cos(b):.0f} {cy + r * math.sin(b):.0f}Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'


def spin(inner, cx, cy, sec):
    return f'<g class="a" style="transform-origin:{cx}px {cy}px;animation:spin {sec}s linear infinite">{inner}</g>'


def bob(inner, dy=-10, sec=3, delay=0):
    return f'<g class="a" style="--dy:{dy}px;animation:bob {sec}s ease-in-out {delay}s infinite">{inner}</g>'


def wob(inner, cx, cy, deg=4, sec=2, delay=0):
    return f'<g class="a" style="--r:{deg}deg;transform-origin:{cx}px {cy}px;animation:wob {sec}s ease-in-out {delay}s infinite">{inner}</g>'


def dots(id, x, y, w, h, color, step=16, up=True, op=1):
    """Halftone that swells toward one edge."""
    o, rows = "", int(h / step)
    for j in range(rows):
        t = (j + 1) / rows
        rad = step * .62 * (t if up else 1 - t + 1 / rows)
        yy = y + j * step + step / 2
        o += (f'<line x1="{x + (j % 2) * step / 2:.0f}" y1="{yy:.0f}" x2="{x + w}" y2="{yy:.0f}" stroke="{color}" '
              f'stroke-width="{rad * 2:.1f}" stroke-linecap="round" stroke-dasharray="0 {step}"/>')
    return f'<g opacity="{op}">{o}</g>'


HEAD = [(-62, -84), (0, -104), (50, -98), (90, -62), (102, -4), (92, 56), (54, 92), (0, 102), (-54, 90), (-92, 54), (-102, 0), (-94, -50)]


def smooth(p):
    n, d = len(p), ""
    for i in range(n):
        p0, p1, p2, p3 = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        if i == 0:
            d = f"M{p1[0]:.1f} {p1[1]:.1f}"
        d += (f"C{p1[0] + (p2[0] - p0[0]) / 6:.1f} {p1[1] + (p2[1] - p0[1]) / 6:.1f} "
              f"{p2[0] - (p3[0] - p1[0]) / 6:.1f} {p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return d + "Z"


def head(x=0, y=0, s=1, rot=0, fill=WHITE, sw=13, shade=LILAC):
    d = smooth(HEAD)
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="{d}" fill="{shade}" stroke="{INK}" stroke-width="{sw}"/>'
            f'<path d="M-62 -84C-30 -108 30 -110 58 -90C80 -50 74 30 22 62C-20 88 -70 70 -88 40C-104 0 -96 -56 -62 -84Z" fill="{fill}"/></g>')


def body(x=0, y=0, s=1, fill=WHITE, sw=13, shade=LILAC):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-128 150C-132 40 -84 0 0 0C84 0 132 40 128 150Z" fill="{shade}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<path d="M-118 143C-122 46 -78 8 -6 8C50 8 84 40 82 143Z" fill="{fill}"/></g>')


def hand(x, y, s=1, rot=0, sw=12):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-32 4C-34 -26 -8 -34 12 -31C38 -26 40 14 20 28C0 38 -28 32 -32 4Z" fill="{WHITE}" stroke="{INK}" stroke-width="{sw}"/>'
            f'<path d="M4 -8H24M4 8H22" fill="none" stroke="{INK}" stroke-width="{sw * .55:.1f}" stroke-linecap="round"/></g>')


def guy(x, y, s=1, rot=0, hands=(), nod=0, delay=0, torso=WHITE):
    """x,y is the gap between head and shoulders, as in the profile picture."""
    h = head(0, -112, 1, rot)
    if nod:
        h = wob(h, 0, -10, nod, 2.4, delay)
    return (f'<g transform="translate({x} {y}) scale({s})">{body(0, 6, 1, torso, shade=LILAC if torso == WHITE else INK)}{h}'
            + "".join(hand(*a) for a in hands) + "</g>")


def bubble(x, y, w, h, rows, size, tail=None, fill=WHITE, color=INK, sw=7):
    """Speech bubble; tail is the point it leads to."""
    cx, cy = x + w / 2, y + h / 2
    t = ""
    if tail:
        a = math.atan2(tail[1] - cy, tail[0] - cx)
        bx, by = cx + math.cos(a) * w * .3, cy + math.sin(a) * h * .34
        nx, ny = -math.sin(a) * 20, math.cos(a) * 20
        tri = f"M{bx + nx:.0f} {by + ny:.0f}L{tail[0]} {tail[1]}L{bx - nx:.0f} {by - ny:.0f}Z"
        t = (f'<path d="{tri}" fill="{fill}" stroke="{INK}" stroke-width="{sw * 2}" stroke-linejoin="round"/>', f'<path d="{tri}" fill="{fill}"/>')
    r = min(h / 2, 46)
    rect = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw * 2}"/>'
    top = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
    y0 = cy - (len(rows) - 1) * size * 1.22 / 2 + size * .34
    return (t[0] if t else "") + rect + (t[1] if t else "") + top + lines(cx, y0, rows, size, 1.22, fill=color, anchor="middle")


def caption(x, y, s, size=32, fill=YEL, rot=-2):
    w = width(s, size) + 44
    h = size * 1.75
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x + 7}" y="{y + 7}" width="{w:.0f}" height="{h:.0f}" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            + text(x + 22, y + h * .67, s, size) + "</g>")


CSS = """@keyframes spin{to{transform:rotate(360deg)}}
@keyframes bob{50%{transform:translateY(var(--dy))}}
@keyframes wob{0%,100%{transform:rotate(calc(var(--r)*-1))}50%{transform:rotate(var(--r))}}
@keyframes pop{0%{transform:translate(var(--fx),var(--fy)) scale(.1);opacity:0}10%{opacity:1}30%,85%{transform:none;opacity:1}100%{transform:translateY(-30px) scale(1.1);opacity:0}}
@keyframes blink{0%,60%{opacity:1}61%,100%{opacity:.12}}
@keyframes flow{to{stroke-dashoffset:-120}}
@keyframes slam{0%,30%{transform:scale(2.6);opacity:0}38%{transform:scale(.92);opacity:1}43%,92%{transform:none;opacity:1}100%{opacity:0}}
@media(prefers-reduced-motion:reduce){.a{animation:none!important}}"""


def panel(title, w, h, inner, frame=None, css="", overlay=""):
    """Skewed comic panel: ink line inside, white line outside, so it sits on GitHub light and dark."""
    f = frame or [(14, 26), (w - 22, 12), (w - 12, h - 24), (24, h - 12)]
    p = pts(f)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{title}</title><style>{CSS}{css}</style>'
            f'<clipPath id="p"><polygon points="{p}"/></clipPath>'
            f'<polygon points="{p}" fill="{WHITE}" stroke="{WHITE}" stroke-width="22" stroke-linejoin="round"/>'
            f'<g clip-path="url(#p)">{inner}</g>'
            f'<polygon points="{p}" fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>{overlay}</svg>')


def save(name, svg):
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(svg)
    print(name, len(svg) // 1024, "KB")
