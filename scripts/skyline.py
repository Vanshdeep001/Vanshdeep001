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


def draw(total, weeks, solved):
    W, H, base = 1200, 700, 700
    b = f'<rect width="{W}" height="{H}" fill="{BLUE}"/>' + spin(rays(850, 420, 1300, 20, "#5B3BFF"), 850, 420, 110) + dots("d", 0, 330, W, 380, PINK, 20)
    b += bob(guy(850, 392, 1.5, 0, [(-190, 40, 1.4, -10), (190, 40, 1.4, 10)], 4), -14, 3.4)
    r, top = random.Random(7), max([sum(w) for w in weeks] + [1])
    n = len(weeks)
    bw = 1168 / n
    cols = [PINK, CYAN, YEL, ORG]
    for i, w in enumerate(weeks):
        x, h = 16 + i * bw, 92 + 200 * (sum(w) / top) ** .6
        if not total:
            h = 100 + r.random() * 150
        c = cols[(i * 3 + i // 4) % 4] if sum(w) else "#7C6BE8"
        b += f'<rect x="{x:.1f}" y="{base - h:.0f}" width="{bw:.1f}" height="{h + 20:.0f}" fill="{c}" stroke="{INK}" stroke-width="5"/>'
        for d, v in enumerate(w):
            wx, wy = x + 4.6 + (d % 2) * (bw / 2 - 2.6), base - h + 10 + (d // 2) * 17
            fl = f' class="a" style="animation:blink {r.uniform(4, 9):.1f}s steps(1) -{r.uniform(0, 9):.1f}s infinite"' if v and r.random() < .1 else ""
            b += f'<rect x="{wx:.1f}" y="{wy:.0f}" width="{bw / 2 - 5:.1f}" height="11" fill="{WHITE if v else INK}"{fl}/>'
    b += caption(46, 48, "5:20 AM. The city runs on commits.", 32)
    if total:
        b += f'<g transform="rotate(-4 60 260)">{extruded(58, 262, f"{total:,}", 150, YEL, 20, outline=12)}</g>'
        b += caption(62, 296, "contributions in a year", 31, WHITE, -4)
        b += caption(62, 362, f"best streak: {best_streak(weeks)} days", 31, CYAN, -4)
        if solved:
            b += wob(burst(1064, 140, 124, 104, 15, ORG, 8, .8, 5) + text(1064, 146, f"{solved}", 64, WHITE, "big", "middle", INK, 10)
                     + text(1064, 182, "LeetCodes", 27, INK, anchor="middle"), 1064, 140, 3, 2.4)
    else:
        b += f'<g transform="rotate(-4 60 260)">{extruded(58, 250, "Power cut!", 96, YEL, 16, outline=11)}</g>'
        b += caption(62, 290, "Lights return after the first update", 27, WHITE, -4)
    name = f"{total:,} contributions in the last year" if total else "Contribution skyline, waiting for its first update"
    save("skyline.svg", panel(name, W, H, b, [(24, 14), (W - 14, 24), (W - 24, H - 12), (12, H - 26)]))


if __name__ == "__main__":
    if "--empty" in sys.argv:
        draw(0, [[0] * 7] * 53, None)
    else:
        total, weeks = github()
        draw(total, weeks, leetcode())
