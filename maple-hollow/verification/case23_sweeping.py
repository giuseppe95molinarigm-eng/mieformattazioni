"""Case 23 — Sweeping Accusations (GRID, two stars). Five curlers, five sheets (A-E, left to right from the
clubhouse window), five thermoses. The compressor-room door is behind sheet E: only the curler on E could slip in
unseen, and a puddle of cider by the door says the same."""
from gridlib import check, who
P = ["Ingrid", "Buck", "Nell", "Ozzie", "Florence"]
C = {"sheet": ["A", "B", "C", "D", "E"], "drink": ["cocoa", "coffee", "tea", "broth", "cider"]}
i = lambda s: "ABCDE".index(s)
sh = lambda w, d: i(next(v["sheet"] for v in w.values() if v["drink"] == d))
clues = [
    ("1", lambda w: sh(w, "cocoa") < sh(w, "broth")),
    ("2", lambda w: i(w["Ozzie"]["sheet"]) < i(w["Florence"]["sheet"])),
    ("3", lambda w: abs(sh(w, "tea") - sh(w, "broth")) == 1),
    ("4", lambda w: i(w["Ozzie"]["sheet"]) == i(w["Buck"]["sheet"]) + 2),
    ("5", lambda w: abs(i(w["Ingrid"]["sheet"]) - sh(w, "coffee")) == 1),
    ("6", lambda w: i(w["Ingrid"]["sheet"]) < i(w["Nell"]["sheet"])),
    ("7", lambda w: abs(i(w["Buck"]["sheet"]) - sh(w, "tea")) == 1),
]
sols = check(P, C, clues)
assert len(sols) == 1
w = sols[0]
print("sheet E:", who(w, "sheet", "E"), "| cider:", who(w, "drink", "cider"))
assert who(w, "sheet", "E") == who(w, "drink", "cider") == "Florence"
