"""Case 27 — Mud Season (TIMELINE, three stars). Each of five tire tracks on Brandt Road was made in one of four
periods, fixed by Mabel's log: EVENING (thawed mud, deep ruts, before 9 pm), EARLY NIGHT (frozen, faint ruts, frost
fell in them, 9 pm-2 am), LATE NIGHT (frozen, faint, no frost in them, 3-10 am), MORNING (thawed again, deep, after
10 am). A track lying on top of another was made later. Death: 11 pm-1 am (Dr. Ashby)."""
import itertools
PERIODS = ["evening", "early night", "late night", "morning"]
OBS = {  # track: (depth, frost in the ruts?)
    "A": ("deep", None), "B": ("deep", None), "C": ("faint", True), "D": ("deep", None), "E": ("faint", False)}
OVER = [("B", "A"), ("C", "A"), ("E", "C"), ("D", "E"), ("D", "B"), ("C", "B")]   # (top, bottom)
def allowed(t):
    depth, frost = OBS[t]
    if depth == "deep":
        return ["evening", "morning"]
    return ["early night"] if frost else ["late night"]
sols = []
for combo in itertools.product(*(allowed(t) for t in OBS)):
    when = dict(zip(OBS, combo))
    if all(PERIODS.index(when[top]) >= PERIODS.index(when[bot]) for top, bot in OVER):
        if all(not (when[top] == when[bot] == "morning") or True for top, bot in OVER):
            sols.append(when)
for s in sols:
    print(s)
periods = {t: {s[t] for s in sols} for t in OBS}
print("possible periods per track:", periods)
VEH = {"A": "Royce Dunning's sedan (victim)", "B": "Mayor Vickery's Volvo", "C": "Wyatt Brandt's pickup",
       "D": "Gordon Pease's milk truck", "E": "Fern Achterberg's hatchback"}
on_road = [VEH[t] for t in OBS if t != "A" and periods[t] == {"early night"}]
print("vehicles on the road between 9 pm and 2 am (covers 11 pm-1 am):", on_road)
assert on_road == ["Wyatt Brandt's pickup"] and periods["B"] == {"evening"} and periods["D"] == {"morning"}
