"""Draws every fixed panel of the comic. Edit the words here, then run: python scripts/draw.py"""
from comic import *


def rect(x, y, w, h, fill, sw=7, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def path(d, fill="none", sw=8, stroke=INK, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def circ(x, y, r, fill, sw=7):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def rot(inner, a, x, y):
    return f'<g transform="rotate({a} {x} {y})">{inner}</g>'


# ---------------------------------------------------------------- cover
def cover():
    W, H = 1200, 760
    cx, cy = 890, 420
    b = f'<rect width="{W}" height="{H}" fill="{BLUE}"/>' + spin(rays(cx, cy, 1300, 18, "#5B3BFF"), cx, cy, 90)
    b += dots("d", 0, 470, W, 300, PINK, 20)
    b += wob(burst(cx, 400, 330, 330, 17, PINK, 10, .74, 4), cx, 400, 3, 5)
    b += burst(cx, 400, 235, 240, 15, YEL, 8, .74, 9)
    # everything he knows leaving through the top of his skull
    sy = [("π", 700, 122, 92, YEL), ("√", 800, 190, 96, WHITE), ("{", 800, 92, 92, CYAN), ("λ", 900, 118, 112, YEL), ("}", 985, 92, 92, CYAN),
          ("Σ", 1060, 150, 96, WHITE), ("∫", 895, 232, 92, CYAN), ("≠", 1125, 300, 84, YEL), ("∞", 1140, 92, 76, PINK), (";", 800, 290, 90, PINK)]
    for i, (c, x, y, z, col) in enumerate(sy):
        a = (i * 37) % 50 - 25
        b += (f'<g class="a" style="--fx:{cx - x}px;--fy:{370 - y}px;transform-box:fill-box;transform-origin:center;animation:pop 5s cubic-bezier(.2,.8,.3,1) -{i * .5 + .2:.1f}s infinite">'
              + rot(text(x, y, c, z, col, "sym", "middle", INK, 13), a, x, y) + "</g>")
    # skull with the lid off
    b += body(cx, 575, 1.5)
    b += (f'<g transform="translate({cx} 450) scale(1.22)"><path d="M-101 -22L-92 54L-54 90Q0 112 54 92L92 56L102 -22Z" fill="{LILAC}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
          f'<path d="M-94 -20L-86 48Q-40 96 24 62Q70 30 72 -20Z" fill="{WHITE}"/><ellipse cx="0" cy="-22" rx="102" ry="27" fill="{INK}" stroke="{INK}" stroke-width="13"/>'
          f'<ellipse cx="0" cy="-17" rx="86" ry="17" fill="{PINK}"/></g>')
    lid = (f'<g transform="translate({cx + 128} 318) rotate(38) scale(1.22)"><path d="M-101 0C-98 -58 -62 -84 0 -86C62 -84 98 -52 102 0Z" fill="{WHITE}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
           f'<path d="M58 -66C80 -46 88 -24 90 -6L50 -6C66 -28 66 -48 58 -66Z" fill="{LILAC}"/><ellipse cx="0" cy="0" rx="101" ry="20" fill="{LILAC}" stroke="{INK}" stroke-width="13"/></g>')
    b += wob(lid, cx + 120, 400, 5, 1.6)
    b += bob(hand(cx - 222, 600, 1.7, -20), -16, 1.8) + bob(hand(cx + 232, 600, 1.7, 30), -16, 1.8, -.9)
    # title
    t = extruded(62, 318, "Vansh", 212, YEL, 26, outline=15) + extruded(86, 484, "Deep", 212, WHITE, 26, outline=15)
    b += rot(t, -6, 300, 400)
    b += rot(extruded(112, 602, "Srivastava", 92, PINK, 14, outline=10), -6, 300, 400)
    b += rot(rect(90, 650, 560, 62, WHITE, 8) + text(370, 692, "Full stack, cloud and real-time systems", 28.5, anchor="middle"), -3, 300, 680)
    b += caption(58, 66, "11:58 PM. Lucknow. One bug left.", 32)
    save("cover.svg", panel("Vansh Deep Srivastava, full stack developer", W, H, b))


# ---------------------------------------------------------------- buttons
def buttons():
    for i, (n, s, col, fg) in enumerate([("linkedin", "LinkedIn", CYAN, INK), ("leetcode", "LeetCode", ORG, INK), ("email", "Email me", PINK, WHITE)]):
        W, H = 390, 170
        b = burst(200, 90, 180, 74, 15, INK, 8, .8, i + 3) + burst(193, 82, 180, 74, 15, col, 7, .8, i + 3)
        b += rot(text(193, 101, s, 58, fg, "big", "middle", INK if fg == WHITE else None, 8), [-4, 3, -3][i], 193, 82)
        save(f"btn-{n}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><title>{s}</title><style>{CSS}</style>'
             f'<g stroke="{WHITE}" stroke-width="20" stroke-linejoin="round">{burst(200, 90, 180, 74, 15, WHITE, 0, .8, i + 3)}</g>{wob(b, 195, 85, 1.5, 2.2, -i)}</svg>')


# ---------------------------------------------------------------- origin story
def origin():
    W, H = 1200, 980
    fr = [[(14, 24), (640, 14), (560, 476), (18, 490)], [(672, 14), (1186, 20), (1182, 500), (592, 476)],
          [(18, 522), (556, 508), (640, 962), (26, 966)], [(588, 508), (1182, 532), (1186, 956), (672, 962)]]
    # 1 Lucknow: arches and kites
    a = f'<rect width="700" height="520" fill="{ORG}"/>' + rays(300, 420, 800, 14, "#FF8A2B") + circ(300, 330, 105, YEL)
    arch = lambda x, w, h: f"M{x} 500V{500 - h}Q{x + w * .1} {500 - h - w * .35} {x + w / 2} {500 - h - w * .62}Q{x + w * .9} {500 - h - w * .35} {x + w} {500 - h}V500Z"
    a += path("M0 500V400H60V350Q90 300 120 350V400H190V300H410V400H470V350Q500 300 530 350V400H700V500Z", PINK)
    a += path("M182 304Q200 214 300 190Q400 214 418 304Z", PINK) + path(arch(228, 144, 90), INK) + path(arch(256, 88, 60), YEL, 6)
    for i, (x, y, c, r) in enumerate([(120, 190, CYAN, -14), (470, 160, WHITE, 16), (560, 260, YEL, -8)]):
        a += wob(path(f"M{x} {y + 50}Q{x - 30} {y + 140} {x + 30} 420", sw=4) + rot(poly([(x, y - 52), (x + 46, y), (x, y + 52), (x - 46, y)], c, 7) + path(f"M{x} {y - 52}V{y + 52}M{x - 46} {y}Q{x} {y - 36} {x + 46} {y}", sw=4), r, x, y), x, 420, 5, 3, -i)
    a += caption(44, 52, "Made in Lucknow, India", 34)
    # 2 UPES
    c = f'<g transform="translate(580 0)"><rect width="640" height="520" fill="{CYAN}"/>' + dots("e", 0, 300, 640, 220, BLUE, 18)
    c += poly([(40, 520), (190, 250), (290, 380), (420, 220), (640, 480), (640, 520)], BLUE, 8) 
    for i, (w, col) in enumerate([(300, PINK), (270, YEL), (310, WHITE), (250, ORG)]):
        c += rect(330 - w / 2 + i * 6 - 6, 452 - i * 36, w, 36, col, 7, 5)
    c += guy(332, 318, .78, -4, [(-150, 60, 1, 0), (150, 52, 1, 90)], 3)
    c += poly([(332, 118), (440, 152), (332, 186), (224, 152)], INK, 6) + wob(path("M430 154V222", sw=6) + circ(430, 228, 10, YEL, 5), 430, 154, 14, 1.8)
    c += "</g>" + caption(700, 52, "B.Tech CSE at UPES, 2024 to 2028", 25.5, rot=1)
    # 3 intern
    d = f'<rect y="500" width="680" height="480" fill="{PINK}"/>' + rays(290, 740, 700, 16, "#FF5AA3")
    d += dots("f", 0, 800, 680, 180, BLUE, 18)
    d += guy(300, 806, .82, 3, [], 4)
    for i, (x, y, s, col) in enumerate([(84, 760, "API", YEL), (152, 676, "UI", CYAN), (450, 676, "CI", WHITE), (520, 760, "DB", ORG)]):
        d += bob(circ(x, y, 46, col) + text(x, y + 12, s, 34, anchor="middle"), -34, 1.1, -i * .28)
    d += rect(180, 806, 240, 150, INK, 8, 12) + circ(300, 878, 18, YEL, 5) + rect(0, 936, 700, 60, BLUE, 8)
    d += hand(118, 836, 1.1, 0) + hand(486, 836, 1.1, 60) + caption(46, 548, "Full stack dev intern at Samyukt", 30, rot=-1)
    # 4 motto
    e = f'<g transform="translate(580 500)"><rect width="640" height="480" fill="{YEL}"/>' + spin(rays(360, 260, 800, 16, "#FFC400"), 360, 260, 70)
    cape = path("M300 250Q200 250 96 330Q150 340 130 400Q230 370 330 400Z", PINK, 10)
    e += bob(cape + f'<g transform="rotate(24 340 300)">{guy(345, 296, .82, 0, [(150, -70, 1.15, 40), (-150, 70, 1, 0)])}</g>', -18, 2.2)
    for y in (180, 236, 420):
        e += path(f"M{60 + y % 50} {y}h90", sw=8)
    e += "</g>" + caption(704, 556, "Goal: secure, scalable, impactful.", 26, WHITE, 1)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><title>Origin story</title><style>{CSS}</style>'
    for i, (p, art) in enumerate(zip(fr, [a, c, d, e])):
        s += (f'<clipPath id="c{i}"><polygon points="{pts(p)}"/></clipPath><polygon points="{pts(p)}" fill="{WHITE}" stroke="{WHITE}" stroke-width="22" stroke-linejoin="round"/>'
              f'<g clip-path="url(#c{i})">{art}</g><polygon points="{pts(p)}" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    save("origin.svg", s + "</svg>")


# ---------------------------------------------------------------- projects
def blurb(x, y, name, rows, size=104, fill=YEL, w=520):
    b = rot(extruded(x, y, name, size, fill, 16, outline=11), -3, x, y)
    h = len(rows) * 40 + 34
    return b + rect(x, y + 38, w, h, WHITE, 7) + lines(x + 24, y + 84, rows, 30, 1.33)


def cursor(x, y, col, name):
    return (f'<path transform="translate({x} {y})" d="M0 0L14 58L28 40L50 40Z" fill="{col}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            + rect(x + 34, y + 46, width(name, 27) + 28, 42, col, 6, 8) + text(x + 48, y + 77, name, 27, WHITE if col in (PINK, BLUE) else INK))


def causify():
    W, H = 1200, 600
    b = f'<rect width="{W}" height="{H}" fill="{PINK}"/>' + rays(860, 300, 1200, 20, "#FF5AA3") + dots("d", 0, 380, W, 230, BLUE, 18)
    b += rot(rect(612, 92, 540, 372, WHITE, 11, 10), 2, 880, 280)
    # the fishbone every root-cause analysis turns into
    b += '<g transform="rotate(2 880 280)">' + path("M650 285H1010", sw=9)
    for x in (720, 820, 920):
        b += path(f"M{x - 46} 180L{x + 26} 285L{x - 46} 390", stroke=BLUE, sw=8)
    b += (f'<g class="a" style="transform-box:fill-box;transform-origin:center;--r:6deg;animation:wob .5s linear infinite">{burst(1066, 285, 82, 82, 12, ORG, 8, .72, 6)}{text(1066, 306, "bug", 46, INK, "big", "middle")}</g></g>')
    pth = ["M0 0C60 60 -40 120 -90 70S-60 -40 0 0", "M0 0C-80 -40 -120 60 -40 80S70 40 0 0", "M0 0C50 -70 130 -30 90 40S-30 60 0 0", "M0 0C-60 -60 60 -110 70 -30S30 40 0 0"]
    for i, (x, y, c, n) in enumerate([(740, 150, CYAN, "you"), (960, 140, YEL, "me"), (680, 330, PINK, "tired me"), (900, 340, ORG, "the AI")]):
        b += f'<g>{cursor(x, y, c, n)}<animateMotion dur="{5 + i}s" repeatCount="indefinite" path="{pth[i]}"/></g>'
    b += guy(1090, 545, .62, -8, [(-150, 10, 1.1, 20)], 6) + guy(690, 560, .55, 8, [(140, 0, 1.1, 80)], 6, -1)
    b += bubble(770, 480, 230, 76, ["WHO PUSHED?"], 29, (1000, 500))
    b += caption(46, 48, "12:40 AM. Prod is on fire.", 32)
    b += blurb(58, 236, "Causify", ["Live cursors, WebRTC voice, a", "synced whiteboard, and an AI that", "finds the root cause in 4 steps.", "React, Spring Boot, WebSockets"], 124)
    save("causify.svg", panel("Causify", W, H, b))


def algobench():
    W, H = 1200, 600
    b = f'<rect width="{W}" height="{H}" fill="{YEL}"/>' + dots("d", 0, 0, W, 330, ORG, 20, False)
    hs = [70, 120, 96, 170, 146, 220, 60, 250, 290]
    for i, h in enumerate(hs):
        x = 70 + i * 60
        bad = i == 6
        b += rect(x, 520 - h, 48, h, PINK if bad else CYAN, 7)
        if not bad:
            b += f'<rect x="{x}" y="{520 - h}" width="48" height="{h}" fill="{BLUE}" opacity="0"><animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.04;.1;1" dur="5s" begin="{i * .22:.2f}s" repeatCount="indefinite"/></rect>'
    b += path("M40 524H640", sw=11)
    b += (f'<g class="a" style="transform-origin:456px 390px;animation:slam 5s linear infinite">{burst(456, 380, 118, 88, 13, PINK, 8, .74, 3)}'
          + rot(text(456, 398, "NOPE", 58, WHITE, "big", "middle", INK, 9), -8, 456, 380) + "</g>")
    b += guy(168, 330, .68, 0, [], 5)
    gavel = path("M250 300L330 190", sw=22) + path("M250 300L330 190", ORG if 0 else WHITE, 8, WHITE) + rot(rect(280, 140, 120, 66, BLUE, 9, 10), 36, 340, 172)
    b += wob(gavel + hand(256, 296, .85, 20), 250, 300, 12, 1.2) + hand(74, 372, .75, 0)
    b += caption(46, 48, "2:47 AM. Wrong answer on test 7.", 32, WHITE)
    b += blurb(668, 244, "AlgoBench", ["Runs your code on a self-hosted", "Judge0, then steps through it to", "show the line where logic died.", "React, Node, Redis, MongoDB"], 82, CYAN, 484)
    save("algobench.svg", panel("AlgoBench", W, H, b, [(24, 14), (W - 14, 24), (W - 24, H - 12), (12, H - 26)]))


def coreconcepts():
    W, H = 1200, 640
    cx, cy = 880, 372
    b = f'<rect width="{W}" height="{H}" fill="#0FB9C9"/>' + rays(cx, cy, 1200, 20, CYAN) + dots("d", 0, 440, W, 210, BLUE, 18)
    # dining philosophers: five threads, five forks, nobody eats
    seats = [(-90, -178, .5), (90, -178, .5), (-228, -40, .55), (228, -40, .55)]
    for i, (dx, dy, s) in enumerate(seats):
        b += guy(cx + dx, cy + dy + 62, s, dx / 30, [], 5, -i * .5, [PINK, YEL, ORG, WHITE][i])
    b += f'<ellipse cx="{cx}" cy="{cy + 46}" rx="250" ry="112" fill="{INK}"/><ellipse cx="{cx}" cy="{cy + 24}" rx="250" ry="112" fill="{WHITE}" stroke="{INK}" stroke-width="10"/>'
    for i in range(5):
        a = math.radians(-90 + 36 + i * 72)
        x, y = cx + 165 * math.cos(a), cy + 24 + 66 * math.sin(a)
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="42" ry="21" fill="{YEL}" stroke="{INK}" stroke-width="6"/>' + path(f"M{x - 16:.0f} {y:.0f}q8 -12 16 0t16 0", sw=5, stroke=ORG)
        a += math.radians(36)
        x, y = cx + 178 * math.cos(a), cy + 24 + 74 * math.sin(a)
        fork = path(f"M{x:.0f} {y + 24:.0f}V{y - 6:.0f}M{x - 11:.0f} {y - 26:.0f}V{y - 12:.0f}Q{x:.0f} {y:.0f} {x + 11:.0f} {y - 12:.0f}V{y - 26:.0f}M{x:.0f} {y - 26:.0f}V{y - 8:.0f}", stroke=PINK, sw=7)
        b += wob(fork, round(x), round(y), 16, .7, -i * .2)
    b += text(cx, cy + 40, "deadlock", 46, INK, "big", "middle")
    b += guy(cx, 616, .8, 0, [(-160, -20, 1, 0), (160, -20, 1, 90)], 4, -1)
    b += bubble(590, 70, 190, 66, ["After you."], 29, (735, 180)) + bubble(1000, 74, 170, 66, ["No, you."], 29, (1030, 180))
    b += caption(46, 48, "4:05 AM. Revision.", 32)
    b += rot(extruded(56, 190, "CoreConcepts", 71, YEL, 14, outline=10), -3, 58, 226) + blurb(58, 282, "Studio", ["DBMS, OS and networks,", "animated until they make", "sense. Then an AI interviews", "you, and adapts.", "React, Node, Express, AI"], 92, PINK, 440)
    save("coreconcepts.svg", panel("CoreConceptsStudio", W, H, b))


# ---------------------------------------------------------------- stack
def skull():
    W, H = 1200, 1160
    b = f'<rect width="{W}" height="{H}" fill="{BLUE}"/>' + spin(rays(600, 560, 1300, 24, "#5B3BFF"), 600, 560, 120) + dots("d", 0, 900, W, 260, PINK, 20)
    b += f'<g transform="translate(600 1080) scale(3.4 1.5)">{body(0, 0, 1, sw=6)}</g>'
    hd = "M250 150C360 66 840 60 960 150C1110 260 1140 460 1120 640C1110 840 1040 960 900 1020C760 1066 440 1066 300 1020C160 960 92 840 82 640C62 460 100 260 250 150Z"
    b += f'<path d="{hd}" fill="{WHITE}" stroke="{INK}" stroke-width="16"/>'
    b += f'<clipPath id="h"><path d="{hd}" transform="translate(600 560) scale(.945) translate(-600 -560)"/></clipPath>'
    fl = [("Cloud", CYAN, ["AWS", "Docker", "Kubernetes", "Terraform"]), ("Frontend", PINK, ["React", "Next.js", "Tailwind"]),
          ("Backend", YEL, ["Node", "Express", "Socket.IO", "Kafka"]), ("Data", ORG, ["Postgres", "MongoDB", "Redis"]),
          ("Languages", LILAC, ["C++", "Python", "Java", "JS", "TS"]), ("Tools", CYAN, ["Git", "Linux", "Grafana"])]
    y0, fh = 112, 154
    xl = [296, 168, 140, 140, 182, 372]
    r = ""
    for i, (n, col, tech) in enumerate(fl):
        y = y0 + i * fh
        r += f'<rect x="60" y="{y}" width="1080" height="{fh}" fill="{col}"/>'
        fg = WHITE if col == PINK else INK
        x = xl[i]
        r += text(x + (70 if i == 0 else 0), y + 58, n, 46, fg, "big")
        # signs hang from the ceiling
        size = 31
        gap = 13
        ws = [width(t, size) + 36 for t in tech]
        sx = x + (0 if i not in (1, 3) else 0)
        for j, t in enumerate(tech):
            bx = sx
            sgn = rect(bx, y + 76, round(ws[j]), 52, WHITE if (i + j) % 2 else INK, 6, 6) + text(bx + ws[j] / 2, y + 113, t, size, INK if (i + j) % 2 else WHITE, anchor="middle")
            r += wob(sgn, round(bx + ws[j] / 2), y + 70, 2.2, 2.6, -j * .6)
            sx += ws[j] + gap
    # the staff who live there
    fy = lambda i: y0 + (i + 1) * fh

    def staff(x, i, *a, **k):
        return guy(x, fy(i) - 58, .36, *a, **k)

    r += bob(f'<path d="M690 182q-34 -2 -28 -28q8 -24 36 -16q18 -30 52 -10q40 -6 36 26q18 24 -12 28z" fill="{WHITE}" stroke="{INK}" stroke-width="7"/>', -7, 3)
    r += wob(path(f"M850 {fy(1) - 40}V{fy(1) - 112}", sw=9) + rect(806, fy(1) - 138, 88, 34, YEL, 7, 8), 850, fy(1) - 40, 9, 1.5) + staff(930, 1, 0, [(-190, 30, 1.1, 0)], 5)
    for k, c in enumerate((PINK, BLUE)):
        y = fy(2) - 92 + k * 46
        r += f'<path d="M850 {y}H1110" stroke="{INK}" stroke-width="30"/><path class="a" d="M850 {y}H1110" stroke="{c}" stroke-width="16" stroke-dasharray="24 16" style="animation:flow {1.6 + k * .7}s linear infinite"/>'
    for k in (0, 1):
        x = 740 + k * 84
        r += rect(x, fy(3) - 96, 68, 90, WHITE, 7) + f'<ellipse cx="{x + 34}" cy="{fy(3) - 96}" rx="34" ry="13" fill="{YEL}" stroke="{INK}" stroke-width="7"/>' + path(f"M{x} {fy(3) - 56}q34 16 68 0", sw=6)
    r += staff(990, 3, 4, [(-190, 20, 1.1, 0)], 6)
    for k, (h, c) in enumerate([(96, PINK), (76, YEL), (104, BLUE), (84, CYAN), (92, ORG)]):
        r += rect(752 + k * 30, fy(4) - 6 - h, 30, h, c, 6)
    r += staff(972, 4, -6, [], 6)
    r += circ(830, fy(5) - 104, 34, WHITE) + wob(path(f"M830 {fy(5) - 104}V{fy(5) - 126}", sw=7, stroke=PINK), 830, fy(5) - 104, 50, 1.3)
    for i in range(1, 6):
        r += path(f"M40 {y0 + i * fh}H1160", sw=11)
    b += f'<g clip-path="url(#h)">{r}</g><path d="{hd}" transform="translate(600 560) scale(.945) translate(-600 -560)" fill="none" stroke="{INK}" stroke-width="11"/>'
    b += caption(40, 44, "Meanwhile, inside his head", 33)
    save("skull.svg", panel("Tech stack, drawn as six floors inside his head", W, H, b))


# ---------------------------------------------------------------- the end
def end():
    W, H = 1200, 560
    b = f'<rect width="{W}" height="{H}" fill="{ORG}"/>' + spin(rays(840, 420, 1300, 22, YEL), 840, 420, 100)
    b += dots("d", 0, 330, W, 230, PINK, 18)
    b += circ(840, 420, 200, WHITE, 0) + circ(840, 420, 180, YEL, 9)
    b += rect(-20, 446, 1240, 140, BLUE, 10)
    b += path("M905 446L960 300H1130L1080 446Z", INK, 9) + rect(850, 436, 236, 20, WHITE, 7, 6)
    b += f'<g transform="translate(610 352) rotate(-6)">{body(0, -10, .95)}</g>'
    b += bob(head(772, 372, .95, 74), -5, 4) + hand(690, 452, 1, 10) + hand(872, 444, .95, 60)
    b += rect(486, 384, 62, 66, PINK, 8, 6) + path("M548 398q32 14 0 34", sw=8)
    for i, (x, y, z) in enumerate([(850, 250, 60), (910, 180, 84), (990, 110, 112)]):
        b += bob(rot(text(x, y, "Z", z, WHITE, "txt", "middle", INK, 11), 12, x, y), -16, 2.4, -i * .5)
    b += caption(46, 48, "6:12 AM. All tests green.", 32, WHITE)
    b += rot(extruded(56, 250, "Systems", 124, WHITE, 18, outline=11) + extruded(56, 372, "before sleep.", 84, YEL, 15, outline=10), -4, 60, 300)
    save("end.svg", panel("Systems before sleep", W, H, b))


for f in (cover, buttons, origin, causify, algobench, coreconcepts, skull, end):
    f()
