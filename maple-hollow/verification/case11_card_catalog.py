"""Case 11 — The Card Catalog (GRID, two stars). Five readers, five library cards (each card's checkout is on
Mabel's record), five carrels. Whoever holds card 0522 (The Compleat Angler) is the killer.
Finale thread: the solution gives card 0417 to Cornelius Fairweather."""
from gridlib import check, who

P = ["Cornelius", "Beatrix", "Hamish", "Imogen", "Wallace"]
C = {"card": [417, 522, 638, 751, 809], "carrel": [1, 2, 3, 4, 5]}
BOOK = {417: "Clocks", 522: "Angler", 638: "Ferns", 751: "Jam", 809: "Birds"}
book_at = lambda w, b: w[who(w, "card", next(c for c, t in BOOK.items() if t == b))]["carrel"]
clues = [
    ("1", lambda w: book_at(w, "Jam") == 4),
    ("2", lambda w: w["Imogen"]["carrel"] == w["Wallace"]["carrel"] + 1),
    ("3", lambda w: w["Hamish"]["carrel"] == w["Imogen"]["carrel"] + 1),
    ("4", lambda w: book_at(w, "Jam") == book_at(w, "Birds") + 1),
    ("5", lambda w: w[who(w, "card", 417)]["carrel"] % 2 == 0),
    ("6", lambda w: w["Hamish"]["card"] < w["Beatrix"]["card"]),
]
sols = check(P, C, clues)
assert len(sols) == 1
print("card 0522 (The Compleat Angler, the killer):", who(sols[0], "card", 522))
print("card 0417 (finale thread):", who(sols[0], "card", 417))
