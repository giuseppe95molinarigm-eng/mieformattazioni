"""Case 28 — Point of Order (GRID, three stars). Five Select Board members on the stage bench (seats 1-5, left to
right as the hall sees them), each the mover of one warrant article (1-5). Teddy's photo of the Article 3 hand vote
shows seat 4 empty: whoever sat in seat 4 is the one who left the stage."""
from gridlib import check, who
P = ["Harlan", "Minerva", "Quentin", "Lottie", "Edgar"]
C = {"seat": [1, 2, 3, 4, 5], "article": [1, 2, 3, 4, 5]}
st = lambda w, a: next(v["seat"] for v in w.values() if v["article"] == a)
clues = [
    ("1", lambda w: w["Harlan"]["seat"] == w["Minerva"]["seat"] + 2),
    ("2", lambda w: abs(w["Lottie"]["seat"] - st(w, 3)) == 1),
    ("3", lambda w: st(w, 5) < st(w, 1)),
    ("4", lambda w: w["Lottie"]["seat"] == w["Edgar"]["seat"] + 2),
    ("5", lambda w: w["Harlan"]["seat"] < w["Quentin"]["seat"]),
    ("6", lambda w: w["Harlan"]["article"] < w["Lottie"]["article"]),
    ("7", lambda w: w["Minerva"]["seat"] != 2),
    ("8", lambda w: w["Minerva"]["article"] < w["Quentin"]["article"]),
]
sols = check(P, C, clues)
assert len(sols) == 1
print("seat 4:", who(sols[0], "seat", 4))
