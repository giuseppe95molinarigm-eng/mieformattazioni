"""Case 17 — The Plow Route (TIMELINE, two stars). The car's tracks lie on the scraped surface of the plow's first
pass, and the car lies under the berm thrown by the second pass: it went into the ditch between the two passes.
Pushing it in took at least 5 minutes at the spot. For each suspect, check whether a gap between their confirmed
times lets them drive to the spot, spend 5 minutes there inside the window, and drive on."""
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
def t(x): return f"{x // 60}:{x % 60:02d}"

MIN_PER_MILE = 4
ROUTE = [("Main St", 2), ("Mill Rd", 3), ("Quarry Rd", 1.5), ("Ridge Rd", 2.5), ("back to depot", 1)]
CAR_AT = 0.5                                             # miles into Quarry Rd from the Mill Rd end
def pass_time(loop_start):
    miles = sum(l for r, l in ROUTE[:2]) + CAR_AT
    return loop_start + int(miles * MIN_PER_MILE)
loop_len = int(sum(l for _, l in ROUTE) * MIN_PER_MILE)
start1 = m("2:00"); refuel = 30
p1 = pass_time(start1)
p2 = pass_time(start1 + loop_len + refuel)
p2_naive = pass_time(start1 + loop_len)
print(f"loop = {loop_len} min; pass 1 over the spot {t(p1)}; pass 2 {t(p2)} (forgetting the refuel: {t(p2_naive)})")

# confirmed (time, minutes from the spot) — consecutive entries bound a free gap
SUSPECTS = {
    "Dale":   [("2:00", 15), ("3:10", 15), ("3:40", 20)],     # on the dispatch radio continuously 2:00-3:10, home 3:40
    "Bonnie": [("3:05", 10), ("3:40", 10)],                    # hospital sign-out 3:05, Sunoco receipt 3:40
    "Hal":    [("2:00", 8), ("2:24", 8)],                      # left the Grange poker game 2:00, home camera 2:24 on
    "Wanda":  [("2:50", 12), ("3:00", 6)],                     # phone 1:30-2:50 at home, at the Kettle from 3:00
}
CONTINUOUS = {"Dale": [("2:00", "3:10")], "Wanda": [("1:30", "2:50")]}
UNTIL = {"Hal": "2:00"}   # confirmed at the Grange all evening until 2:00; home all night from 2:24
FROM_ = {"Bonnie": "3:05"} # on shift in the hospital all night until 3:05; Sunoco 3:40 and home after

def possible(name, lo, hi):
    pts = [(m(a), d) for a, d in SUSPECTS[name]]
    for (a, da), (b, db) in zip(pts, pts[1:]):
        if any(m(x) <= a and b <= m(y) for x, y in CONTINUOUS.get(name, [])):
            continue
        earliest, latest = max(a + da, lo), min(b - db, hi + 5) - 5   # 5 minutes at the spot
        if earliest <= latest and earliest + 5 <= hi + 5 and earliest <= hi:
            return f"{t(earliest)}-{t(earliest + 5)}"
    return None

for label, lo, hi in [("true window", p1, p2), ("forgetting the refuel", p1, p2_naive), ("ignoring the scraped tracks", 0, p2)]:
    res = {s: possible(s, lo, hi) for s in SUSPECTS}
    print(f"{label:28s} {t(lo) if lo else 'any time'}-{t(hi)}:", {s: r for s, r in res.items() if r} or "nobody")
    if label == "true window":
        assert [s for s, r in res.items() if r] == ["Bonnie"]
