"""Case 37 — Opening Day (MAP, three stars). Five Kettles fielders, five positions, batting order 1-5.
Benny's string from the coach's seat through the only gap in the dugout fence runs straight to third base:
the ball was thrown by whoever was playing third."""
from gridlib import check, who
P = ["Hank", "Lou", "Dot", "Skip", "Wren"]
C = {"pos": ["pitcher", "catcher", "first", "second", "third"], "bat": [1, 2, 3, 4, 5]}
bt = lambda w, pos: next(v["bat"] for v in w.values() if v["pos"] == pos)
clues = [
    ("1", lambda w: w["Hank"]["bat"] + 1 == w["Wren"]["bat"]),
    ("2", lambda w: w["Wren"]["bat"] == bt(w, "pitcher") + 1),
    ("3", lambda w: w["Lou"]["bat"] < w["Wren"]["bat"]),
    ("4", lambda w: w["Lou"]["bat"] == bt(w, "first") + 1),
    ("5", lambda w: bt(w, "catcher") < bt(w, "second")),
    ("6", lambda w: w["Dot"]["bat"] < w["Skip"]["bat"]),
    ("7", lambda w: bt(w, "catcher") + 1 == bt(w, "third")),
]
sols = check(P, C, clues)
assert len(sols) == 1
print("playing third:", who(sols[0], "pos", "third"))
