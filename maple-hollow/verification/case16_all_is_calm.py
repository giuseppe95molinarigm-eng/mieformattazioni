"""Case 16 — All Is Calm (GRID, two stars). Five actors, five costumes, five entrance scenes.
The sandbag rope was untied during Scene 2. Once an actor has entered, they stay on stage to the end
(director's rule, confirmed by the audience), so the killer entered in Scene 3 or later. Straw on the
ladder: only the Donkey and Shepherd costumes shed straw."""
from gridlib import check
P = ["Dorothea", "Rufus", "Clementine", "Barnaby", "Ivy"]
C = {"costume": ["Angel", "Donkey", "Shepherd", "Innkeeper", "Wise Man"], "scene": [1, 2, 3, 4, 5]}
sc = lambda w, cos: next(d["scene"] for d in w.values() if d["costume"] == cos)
clues = [
    ("1", lambda w: w["Dorothea"]["scene"] + 1 == w["Clementine"]["scene"]),
    ("2", lambda w: w["Rufus"]["scene"] == sc(w, "Innkeeper") + 1),
    ("3", lambda w: w["Barnaby"]["scene"] == sc(w, "Shepherd") + 1),
    ("4", lambda w: w["Rufus"]["scene"] + 1 == w["Ivy"]["scene"]),
    ("5", lambda w: sc(w, "Donkey") + 1 == sc(w, "Wise Man")),
]
sols = check(P, C, clues)
assert len(sols) == 1
w = sols[0]
k = [p for p in P if w[p]["costume"] in ("Donkey", "Shepherd") and w[p]["scene"] >= 3]
print("straw costume AND entered after Scene 2:", k)
assert k == ["Rufus"]
