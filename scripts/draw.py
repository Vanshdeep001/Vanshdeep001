"""Draws the fixed panels. Edit the words here, then run: python scripts/draw.py"""
from comic import *


def rect(x, y, w, h, fill, sw=7, rx=0):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def path(d, fill="none", sw=8, stroke=INK):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def rot(inner, a, x, y):
    return f'<g transform="rotate({a} {x} {y})">{inner}</g>'


def spring(x0, y0, x1, y1, n=9, amp=20):
    """Jack-in-the-box coil."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    p = [(x0, y0)]
    for i in range(1, n * 2):
        k, a = L * i / (n * 2), amp if i % 2 else -amp
        p.append((x0 + ux * k - uy * a, y0 + uy * k + ux * a))
    d = "M" + "L".join(f"{a:.0f} {b:.0f}" for a, b in p + [(x1, y1)])
    return path(d, sw=15) + path(d, sw=5, stroke=CYAN)


def hero():
    W, H = 1200, 500
    cx, rim = 895, 372
    b = f'<rect width="{W}" height="{H}" fill="{BLUE}"/>' + spin(rays(cx, rim, 1300, 18, "#5B3BFF"), cx, rim, 60)
    b += dots("d", 0, 300, W, 210, PINK, 20)
    b += wob(burst(cx, 330, 330, 250, 17, PINK, 10, .74, 4), cx, 330, 4, 3) + burst(cx, 335, 220, 175, 15, YEL, 8, .74, 9)
    back = f'<ellipse cx="{cx}" cy="{rim}" rx="122" ry="32" fill="{INK}"/><ellipse cx="{cx}" cy="{rim + 5}" rx="105" ry="21" fill="{PINK}"/>'
    minis = ""
    for i, (x, y, s, col, a, sec) in enumerate([(738, 222, "Lucknow, India", CYAN, 4, 1.7), (1048, 222, "Samyukt intern", ORG, 4, 1.4), (895, 130, "CSE at UPES, 2028", WHITE, 3, 1.1)]):
        w = width(s, 27) + 56
        m = spring(cx + (x - cx) * .22, rim + 6, x, y + 40)
        m += head(x, y - 50, .5, (-6, 6, 0)[i])
        if i == 2:  # wears the lid as a hat
            m += (f'<g transform="translate({x} {y - 74}) rotate(-8) scale(.66)"><path d="M-101 0C-98 -58 -62 -76 0 -78C62 -76 98 -52 102 0Z" fill="{LILAC}" stroke="{INK}" stroke-width="17" stroke-linejoin="round"/>'
                  f'<path d="M-90 -6C-86 -48 -52 -68 0 -69C30 -68 50 -40 44 -6Z" fill="{WHITE}"/></g>')
        m += rect(x - w / 2, y - 6, w, 52, col, 7, 5) + text(x, y + 30, s, 27, anchor="middle")
        m += hand(x - w / 2, y + 20, .5) + hand(x + w / 2, y + 20, .5, 180)
        minis += wob(m, cx, rim, a, sec, -i * .4)
    b += back + minis
    b += body(cx, 462, 1.35)
    b += (f'<g transform="translate({cx} {rim}) scale(1.2)"><path d="M-101 0L-90 46Q-50 86 0 88Q50 86 90 46L102 0Q80 26 0 27Q-80 26 -101 0Z" fill="{LILAC}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
          f'<path d="M-90 16L-82 42Q-40 82 14 72Q54 58 60 30Q-30 40 -90 16Z" fill="{WHITE}"/></g>')
    b += rot(extruded(50, 212, "Vansh", 158, YEL, 24, outline=14) + extruded(70, 344, "Deep", 158, WHITE, 24, outline=14), -6, 300, 300)
    b += rot(rect(62, 402, 500, 58, WHITE, 8) + text(312, 440, "Full stack, cloud, real-time systems", 27, anchor="middle"), -3, 300, 430)
    b += caption(46, 42, "11:58 PM. One bug left.", 28)
    save("hero.svg", panel("Vansh Deep Srivastava, full stack developer", W, H, b))


def links():
    for i, (n, s, col, fg) in enumerate([("linkedin", "LinkedIn", CYAN, INK), ("leetcode", "LeetCode", ORG, INK), ("email", "Email me", PINK, WHITE)]):
        W, H = 440, 150
        sh = lambda dx, dy, c, sw: burst(216 + dx, 71 + dy, 186, 52, 15, c, sw, .82, i + 3)
        b = f'<g stroke="{WHITE}" stroke-width="22" stroke-linejoin="round" paint-order="stroke">{sh(4, 4, WHITE, 0)}</g>' + sh(8, 8, INK, 8) + sh(0, 0, col, 7)
        b += rot(text(216, 90, s, 54, fg, "big", "middle", INK if fg == WHITE else None, 8), [-3, 2, -2][i], 216, 71)
        save(f"link-{n}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><title>{s}</title><style>{CSS}</style>{wob(b, 220, 75, 1, 1.6, -i)}</svg>')


# ---------------------------------------------------------------- projects: tall panels, one joke each
PW, PH = 400, 500


def card(file, title, name, size, col, blurb, art, frame):
    y = PH - 24 - len(blurb) * 31
    b = art + rect(28, y - 32, PW - 56, len(blurb) * 31 + 22, WHITE, 6) + lines(44, y, blurb, 24, 1.29)
    n = len(name)
    for i, s in enumerate(name):
        b += rot(extruded(PW / 2 - 6, y - 56 - (n - 1 - i) * size * .84, s, size, col[i], 12, outline=9, anchor="middle"), -4, PW / 2, y - 60)
    save(file, panel(title, PW, PH, b, frame))


def causify():
    a = f'<rect width="{PW}" height="{PH}" fill="{PINK}"/>' + spin(rays(200, 140, 600, 16, "#FF5AA3"), 200, 140, 40) + dots("d", 0, 300, PW, 200, BLUE, 16)
    a += (f'<g class="a" style="--r:9deg;transform-origin:200px 140px;animation:wob .28s linear infinite">{burst(200, 140, 96, 88, 13, ORG, 9, .7, 6)}'
          + text(200, 160, "bug", 56, INK, "big", "middle") + "</g>")
    for i, (x, y, c, t, r) in enumerate([(62, 62, CYAN, "you", 0), (290, 52, YEL, "me", 80), (300, 178, WHITE, "AI", 170), (70, 180, BLUE, "prod", 265)]):
        dx, dy = (200 - x) * .32, (140 - y) * .32
        cur = rot(f'<path transform="translate({x} {y}) scale(1.05)" d="M40 40L12 -16L2 6L-20 8Z" fill="{c}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>', r, x + 10, y + 10)
        w = width(t, 24) + 22
        tag = rect(x - w / 2 + (-8 if x < 200 else 26), y - 42 if y < 140 else y + 38, w, 36, c, 5, 7) + text(x + (-8 if x < 200 else 26), (y - 42 if y < 140 else y + 38) + 27, t, 24, WHITE if c == BLUE else INK, anchor="middle")
        a += f'<g>{cur}{tag}<animateTransform attributeName="transform" type="translate" values="0 0;{dx:.0f} {dy:.0f};0 0" keyTimes="0;.3;1" dur=".9s" begin="{i * .22}s" repeatCount="indefinite"/></g>'
    card("p-causify.svg", "Causify", ["Causify"], 86, [YEL], ["Debug prod together, live.", "AI finds the root cause.", "React, Spring Boot"], a, [(12, 22), (386, 12), (388, 478), (18, 488)])


def algobench():
    a = f'<rect width="{PW}" height="{PH}" fill="{YEL}"/>' + dots("d", 0, 0, PW, 260, ORG, 18, False)
    for i, h in enumerate([44, 78, 60, 100, 30, 128, 150]):
        a += rect(34 + i * 48, 268 - h, 38, h + 90, PINK if i == 4 else CYAN, 6)
    a += guy(92, 178, .56, 4, [], 5)
    ham = path("M150 190L236 96", sw=20) + path("M150 190L236 96", sw=7, stroke=WHITE) + rot(rect(188, 48, 104, 60, BLUE, 8, 9), 42, 240, 78) + hand(152, 186, .72, 20)
    a += (f'<g>{ham}<animateTransform attributeName="transform" type="rotate" values="-30 150 190;-38 150 190;52 150 190;44 150 190;-30 150 190" keyTimes="0;.35;.45;.62;1" dur="1.8s" repeatCount="indefinite"/></g>')
    a += (f'<g>{burst(292, 172, 92, 62, 13, PINK, 8, .74, 3)}{rot(text(292, 188, "NOPE", 46, WHITE, "big", "middle", INK, 8), -8, 292, 172)}'
          f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.44;.45;.85;1" dur="1.8s" repeatCount="indefinite"/></g>')
    card("p-algobench.svg", "AlgoBench", ["AlgoBench"], 59, [CYAN], ["A code judge that shows", "the exact step you died.", "Node, Judge0, Redis"], a, [(16, 12), (384, 22), (390, 488), (12, 478)])


def coreconcepts():
    a = f'<rect width="{PW}" height="{PH}" fill="{CYAN}"/>' + spin(rays(200, 150, 600, 16, "#0FB9C9"), 200, 150, 40) + dots("d", 0, 300, PW, 200, BLUE, 16)
    for i, (x, y, c) in enumerate([(146, 140, PINK), (254, 140, YEL), (58, 178, ORG), (342, 178, WHITE)]):
        a += guy(x, y, .36, 0, [], 9, -i * .3, c)
    a += f'<ellipse cx="200" cy="184" rx="158" ry="64" fill="{INK}"/><ellipse cx="200" cy="172" rx="158" ry="64" fill="{WHITE}" stroke="{INK}" stroke-width="8"/>'
    a += text(200, 187, "deadlock", 40, INK, "big", "middle")
    for i, (x, y) in enumerate([(200, 132), (82, 172), (318, 172), (142, 214), (258, 214)]):
        a += wob(path(f"M{x} {y + 18}V{y}M{x - 9} {y - 16}V{y - 7}Q{x} {y + 3} {x + 9} {y - 7}V{y - 16}M{x} {y - 16}V{y - 4}", sw=5, stroke=PINK), x, y, 22, .45, -i * .13)
    a += bubble(26, 28, 122, 44, ["After you"], 22, (126, 92), sw=5) + bubble(252, 28, 122, 44, ["No, you"], 22, (274, 92), sw=5)
    card("p-coreconcepts.svg", "CoreConceptsStudio", ["CoreConcepts", "Studio"], 46, [YEL, PINK], ["OS, DBMS and networks,", "animated. AI grills you.", "React, Node, Express"], a, [(12, 14), (388, 20), (382, 488), (20, 480)])


for f in (hero, links, causify, algobench, coreconcepts):
    f()
