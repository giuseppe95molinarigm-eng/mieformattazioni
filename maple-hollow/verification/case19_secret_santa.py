"""Case 19 — Secret Santa (GRID, two stars; a theft, no murder). Five Town Hall staff each drew one name
(nobody drew their own) and gave that person one gift. The Holiday Fund envelope turned up inside the music box;
each gift sat locked in its giver's own desk until it was handed over, so the music box's giver is the thief."""
from gridlib import check, worlds
P = ["Lorraine", "Doris", "Marvin", "Pearl", "Theo"]
C = {"to": P, "gift": ["fruitcake", "music box", "mittens", "maple candy", "snow globe"]}
giver_of = lambda w, g: next(p for p in P if w[p]["gift"] == g)
got = lambda w, p: next(q for q in P if w[q]["to"] == p)
clues = [
    ("rule", lambda w: all(w[p]["to"] != p for p in P)),
    ("1", lambda w: w["Lorraine"]["gift"] != "maple candy"),
    ("2", lambda w: w[giver_of(w, "maple candy")]["to"] == "Marvin"),
    ("3", lambda w: w[w[giver_of(w, "mittens")]["to"]]["gift"] == "fruitcake"),
    ("4", lambda w: w[w[giver_of(w, "fruitcake")]["to"]]["gift"] == "snow globe"),
    ("5", lambda w: w[giver_of(w, "fruitcake")]["to"] == "Doris"),
    ("6", lambda w: w[giver_of(w, "snow globe")]["to"] == "Theo"),
    ("7", lambda w: w[got(w, "Pearl")]["gift"] != "music box"),
]
sols = check(P, C, clues)
assert len(sols) == 1
w = sols[0]
print("the music box was given by:", giver_of(w, "music box"), "to", w[giver_of(w, "music box")]["to"])
