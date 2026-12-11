"""Case 9 — Hayride to Nowhere (MAP). Six seats in three rows of two; Leland sat in row 2, right.
Only the rider directly behind him (row 3, right) could strike the back of his head."""
import itertools

PEOPLE = ["Gwendolyn", "Barney", "Ophelia", "Ned", "Sunny"]
SEATS = [(1, "L"), (1, "R"), (2, "L"), (3, "L"), (3, "R")]       # (2, "R") is Leland's
LELAND = (2, "R")
clues = [
    ("1", lambda w: w["Ned"][0] == 1),                                         # front row
    ("2", lambda w: w["Sunny"][0] == LELAND[0]),                               # right beside Leland
    ("3", lambda w: w["Barney"] == (w["Sunny"][0] + 1, w["Sunny"][1])),        # directly behind Sunny
    ("4", lambda w: w["Ophelia"][1] == "L"),                                   # left side of the wagon
]
W = [dict(zip(PEOPLE, p)) for p in itertools.permutations(SEATS)]
sols = [w for w in W if all(f(w) for _, f in clues)]
print(f"seatings: {len(W)}  solutions: {len(sols)}")
for w in sols:
    for p, s in sorted(w.items(), key=lambda x: x[1]):
        print(f"  row {s[0]} {s[1]}: {p}")
for i, (lab, _) in enumerate(clues):
    rest = [f for j, (_, f) in enumerate(clues) if j != i]
    print(f"  without clue {lab}: {sum(all(f(w) for f in rest) for w in W)} solutions")
assert len(sols) == 1
print("directly behind Leland (killer):", next(p for p, s in sols[0].items() if s == (3, "R")))
