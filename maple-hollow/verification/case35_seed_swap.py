"""Case 35 — The Seed Swap (GRID, three stars). Five gardeners, five envelopes; the envelope labeled SHALLOTS held daffodil bulbs. Whoever
brought the daffodils labeled them shallots: the killer."""
from gridlib import check, who
P = ["Ferris", "Bettina", "Hamlin", "Winona", "Leopold"]
K = ["shallots", "daffodils", "tulips", "garlic", "crocus"]
C = {"contents": K, "label": K}
lab = lambda w, c: next(v["label"] for v in w.values() if v["contents"] == c)
clues = [
    ("fact", lambda w: lab(w, "daffodils") == "shallots"),
    ("1", lambda w: w["Winona"]["label"] == w["Ferris"]["contents"]),
    ("2", lambda w: w["Winona"]["contents"] != "tulips"),
    ("3", lambda w: w["Winona"]["contents"] != "crocus"),
    ("4", lambda w: w["Leopold"]["label"] != "crocus"),
    ("5", lambda w: w["Ferris"]["label"] != "garlic"),
    ("6", lambda w: w["Leopold"]["label"] == w["Bettina"]["contents"]),
    ("7", lambda w: w["Ferris"]["label"] == w["Leopold"]["contents"]),
    ("8", lambda w: lab(w, "garlic") == "tulips"),
    ("9", lambda w: lab(w, "tulips") == "crocus"),
]
sols = check(P, C, clues)
assert len(sols) == 1
print("brought the daffodils:", who(sols[0], "contents", "daffodils"))
