"""Case 7 — The Doctor Is In (GRID). The symptoms point to monkshood; whoever carried the monkshood is the killer."""
from gridlib import check, who

P = ["Ruth", "Otis", "Lucinda", "Fergus"]
C = {"chair": [1, 2, 3, 4], "plant": ["foxglove", "monkshood", "yew", "lily"],
     "complaint": ["flu shot", "wrist", "bee sting", "blood pressure"]}
clues = [
    ("1", lambda w: w[who(w, "plant", "yew")]["chair"] == 3),
    ("2", lambda w: w["Otis"]["chair"] == w[who(w, "complaint", "bee sting")]["chair"] + 1),
    ("3", lambda w: w[who(w, "complaint", "flu shot")]["plant"] == "foxglove"),
    ("4", lambda w: w["Lucinda"]["chair"] == 1),
    ("5", lambda w: w["Ruth"]["complaint"] == "bee sting"),
    ("6", lambda w: w["Fergus"]["complaint"] != "flu shot"),
    ("7", lambda w: abs(w[who(w, "complaint", "wrist")]["chair"] - w[who(w, "complaint", "flu shot")]["chair"]) == 1),
    ("8", lambda w: w[who(w, "plant", "lily")]["complaint"] != "wrist"),
]
sols = check(P, C, clues)
assert len(sols) == 1
print("carried the monkshood (killer):", who(sols[0], "plant", "monkshood"))
