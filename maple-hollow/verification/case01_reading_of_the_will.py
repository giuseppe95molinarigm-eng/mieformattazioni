"""Case 1 — Reading of the Will. Four morning appointments; the 11 o'clock visitor is the killer."""
from gridlib import check, who

P = ["Agnes", "Mortimer", "Celeste", "Rex"]
C = {"time": [9, 10, 11, 12], "business": ["house", "divorce", "will", "neighbor"],
     "coat": ["tweed", "slicker", "stole", "denim"]}
clues = [
    ("1", lambda w: w[who(w, "business", "house")]["time"] == 9),
    ("2", lambda w: w["Rex"]["time"] + 1 == w[who(w, "coat", "tweed")]["time"]),
    ("3", lambda w: w[who(w, "coat", "stole")]["business"] == "neighbor"),
    ("4", lambda w: w[who(w, "business", "divorce")]["time"] in (10, 11)),
    ("5", lambda w: w["Celeste"]["coat"] not in ("denim", "tweed")),
    ("6", lambda w: w["Agnes"]["time"] > w["Mortimer"]["time"]),
    ("7", lambda w: w["Mortimer"]["business"] not in ("divorce", "neighbor")),
    ("8", lambda w: w["Celeste"]["time"] < w["Mortimer"]["time"]),
]
sols = check(P, C, clues)
assert len(sols) == 1
print("11 o'clock (killer):", who(sols[0], "time", 11))
