"""Draws the live panel: every building is a week, every lit window is a day with a contribution.
Runs in GitHub Actions. Needs only the Python standard library."""
import json, os, random, sys, urllib.request
from comic import *

USER, LEET = "Vanshdeep001", "vanshdeep__"


def post(url, query, variables, headers):
    req = urllib.request.Request(url, json.dumps({"query": query, "variables": variables}).encode(),
                                 {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0", **headers})
    return json.load(urllib.request.urlopen(req, timeout=30))["data"]


def github():
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}"
    c = post("https://api.github.com/graphql", q, {"u": USER}, {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    c = c["user"]["contributionsCollection"]["contributionCalendar"]
    return c["totalContributions"], [[d["contributionCount"] for d in w["contributionDays"]] for w in c["weeks"]]


def leetcode():
    q = "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}}}"
    try:
        d = post("https://leetcode.com/graphql", q, {"u": LEET}, {"Referer": "https://leetcode.com"})
        return next(x["count"] for x in d["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"] if x["difficulty"] == "All")
    except Exception as e:  # LeetCode sometimes blocks servers; the sign is then left out
        print("LeetCode skipped:", e)


def best_streak(weeks):
    best = run = 0
    for n in (n for w in weeks for n in w):
        run = run + 1 if n else 0
        best = max(best, run)
    return best


STACK = [(CYAN, ["Git", "Linux", "Grafana"]), (ORG, ["Postgres", "MongoDB", "Redis"]), (PINK, ["C++", "Python", "Java", "JS", "TS"]),
         (YEL, ["AWS", "Docker", "Kubernetes", "Terraform"]), (LILAC, ["Node", "Express", "Socket.IO", "Kafka"]), (CYAN, ["React", "Next.js", "Tailwind"])]


def brain(cx, top):
    """His head, cut open: one floor for each part of the stack."""
    w, fh = 640, 62
    h = fh * len(STACK)
    x0, x1, y1 = cx - w / 2, cx + w / 2, top + h
    shape = lambda m: (f"M{x0 + 150} {top - m}C{cx - 90} {top - 18 - m} {cx + 90} {top - 18 - m} {x1 - 150} {top - m}C{x1 - 30 + m} {top + 8 - m} {x1 + m} {top + 90} {x1 + m} {top + h / 2}"
                       f"C{x1 + m} {y1 - 80} {x1 - 40 + m} {y1 + m} {x1 - 170} {y1 + m}C{cx + 90} {y1 + 14 + m} {cx - 90} {y1 + 14 + m} {x0 + 170} {y1 + m}"
                       f"C{x0 + 40 - m} {y1 + m} {x0 - m} {y1 - 80} {x0 - m} {top + h / 2}C{x0 - m} {top + 90} {x0 + 30 - m} {top + 8 - m} {x0 + 150} {top - m}Z")
    o = f'<path d="{shape(20)}" fill="{WHITE}" stroke="{INK}" stroke-width="15"/><clipPath id="h"><path d="{shape(0)}"/></clipPath><g clip-path="url(#h)">'
    for i, (c, tech) in enumerate(STACK):
        y = top + i * fh
        o += f'<rect x="{x0 - 5}" y="{y - (30 if i == 0 else 0)}" width="{w + 10}" height="{fh + 40}" fill="{c}" stroke="{INK}" stroke-width="8"/>'
        ws = [width(t, 27) + 28 for t in tech]
        x = cx - (sum(ws) + 10 * (len(ws) - 1)) / 2
        for j, t in enumerate(tech):
            dark = (i + j) % 2
            o += wob(f'<rect x="{x:.0f}" y="{y + 9}" width="{ws[j]:.0f}" height="44" rx="6" fill="{INK if dark else WHITE}" stroke="{INK}" stroke-width="5"/>'
                     + text(x + ws[j] / 2, y + 41, t, 27, WHITE if dark else INK, anchor="middle"), round(x + ws[j] / 2), y + 31, 3, 1.3, -(i * .3 + j * .2))
            x += ws[j] + 10
    return o + f'</g><path d="{shape(0)}" fill="none" stroke="{INK}" stroke-width="9"/>'


def draw(total, weeks, solved):
    W, H, base = 1200, 640, 640
    cx = 820
    b = f'<rect width="{W}" height="{H}" fill="{BLUE}"/>' + spin(rays(cx, 280, 1300, 20, "#5B3BFF"), cx, 280, 70) + dots("d", 0, 330, W, 320, PINK, 20)
    giant = f'<g transform="translate({cx} 470) scale(2.5 1.5)">{body(0, 0, 1, sw=7)}</g>' + brain(cx, 62)
    b += bob(giant, -9, 1.8) + bob(hand(446, 500, 1.7, 0) + hand(1140, 500, 1.6, 180), -16, .9)
    r, top = random.Random(7), max([sum(w) for w in weeks] + [1])
    bw = 1168 / len(weeks)
    cols = [PINK, CYAN, YEL, ORG]
    for i, w in enumerate(weeks):
        x, h = 16 + i * bw, 72 + 92 * (sum(w) / top) ** .6
        if not total:
            h = 80 + r.random() * 80
        c = cols[(i * 3 + i // 4) % 4] if sum(w) else "#7C6BE8"
        b += f'<rect x="{x:.1f}" y="{base - h:.0f}" width="{bw:.1f}" height="{h + 20:.0f}" fill="{c}" stroke="{INK}" stroke-width="5"/>'
        for d, v in enumerate(w):
            wx, wy = x + 4.6 + (d % 2) * (bw / 2 - 2.6), base - h + 8 + (d // 2) * 13
            fl = f' class="a" style="animation:blink {r.uniform(2, 5):.1f}s steps(1) -{r.uniform(0, 5):.1f}s infinite"' if v and r.random() < .2 else ""
            b += f'<rect x="{wx:.1f}" y="{wy:.0f}" width="{bw / 2 - 5:.1f}" height="9" fill="{WHITE if v else INK}"{fl}/>'
    b += caption(46, 44, "5:20 AM. Systems before sleep.", 26)
    if total:
        b += f'<g transform="rotate(-4 60 240)">{extruded(54, 236, f"{total:,}", 128, YEL, 18, outline=12)}</g>'
        rows = [("contributions this year", WHITE), (f"best streak: {best_streak(weeks)} days", CYAN)] + ([(f"{solved} LeetCodes solved", ORG)] if solved else [])
        for i, (s, c) in enumerate(rows):
            b += caption(56, 268 + i * 58, s, 26, c, -4)
    else:
        b += f'<g transform="rotate(-4 60 240)">{extruded(54, 226, "Power cut!", 72, YEL, 14, outline=10)}</g>'
        b += caption(56, 262, "Lights return in a minute", 25, WHITE, -4)
    name = f"{total:,} contributions in the last year" if total else "Contribution city, waiting for its first update"
    save("city.svg", panel(name, W, H, b, [(24, 14), (W - 14, 24), (W - 24, H - 12), (12, H - 26)]))


if __name__ == "__main__":
    if "--empty" in sys.argv:
        draw(0, [[0] * 7] * 53, None)
    else:
        total, weeks = github()
        draw(total, weeks, leetcode())
