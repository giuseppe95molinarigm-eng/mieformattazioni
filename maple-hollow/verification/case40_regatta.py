"""Case 40 — The Regatta (MAP, four leaves). Course F -> A -> B -> C -> D -> F, straight lines, steady speed on each leg.
The old crib (6,8) lies on two legs: halfway along B->C, and one third of the way along D->F.
Dr. Ashby's birding log: 2:47, Kittiwake and another boat touching beside the crib. Which boat was at the crib at 2:47?"""
from fractions import Fraction as Fr
PT = {"F": (10, 2), "A": (2, 2), "B": (2, 8), "C": (10, 8), "D": (4, 11)}
CRIB = (6, 8)
ORDER = ["F", "A", "B", "C", "D", "F2"]
def m(t): h, mm = map(int, t.split(":")); return h * 60 + mm
LOG = {  # boat: rounding times at A, B, C, D, finish (start 2:00 for all)
    "Red Fox": ["2:16", "2:30", "2:36", "2:41", "2:50"],
    "Wren":    ["2:18", "2:31", "2:38", "2:44", "2:53"],
    "Loon":    ["2:14", "2:27", "2:33", "2:41", "2:53"],
    "Heron":   ["2:21", "2:40", "2:56", "3:04", "3:13"],
    "Petrel":  ["2:22", "2:43", "2:53", "3:02", "3:11"],
}
def pos(times, t):
    marks = ["F", "A", "B", "C", "D", "F"]
    ts = [m("2:00")] + [m(x) for x in times]
    for i in range(5):
        if ts[i] <= t <= ts[i + 1]:
            f = Fr(t - ts[i], ts[i + 1] - ts[i]); (x0, y0), (x1, y1) = PT[marks[i]], PT[marks[i + 1]]
            return (x0 + f * (x1 - x0), y0 + f * (y1 - y0)), f"{marks[i]}->{marks[i + 1]}"
# check the crib really lies on both legs at those fractions
assert (PT["B"][0] + Fr(1, 2) * 8, 8) == CRIB and (4 + Fr(1, 3) * 6, 11 - Fr(1, 3) * 9) == CRIB
T = m("2:47")
hits = []
for b, times in LOG.items():
    (x, y), leg = pos(times, T)
    d = ((x - 6) ** 2 + (y - 8) ** 2) ** 0.5 * 100
    print(f"  {b:8s} at 2:47 on {leg}: ({float(x):.2f},{float(y):.2f})  {d:5.0f} yd from the crib")
    if d == 0: hits.append(b)
    # naive: assume the crib is halfway along D->F as well
    ts = [m(x) for x in times]
    if (ts[3] + ts[4]) / 2 == T: print(f"           (naive 'halfway along D->F' puts {b} at the crib)")
assert hits == ["Wren"], hits
print("alongside Kittiwake:", hits)
