"""Case 5 — The Rare Book Room (TIMELINE).
Rupert stamped each returned book with the time from the desk clock. Five slips are stamped; the sixth book
(The Mysteries of Udolpho) lies unstamped beside his body, so whoever returned it came in after 7:40 — the killer.
Each patron came in once, returned exactly one book, and was served at once (the slip time = arrival time)."""
import itertools

PEOPLE = ["Gertrude", "Augie", "Nora", "Silas", "Constance", "Felix"]
SLIPS = [("Mushrooms", 6 * 60 + 10), ("Pickler", 6 * 60 + 25), ("Accordion", 6 * 60 + 50),
         ("Knitting", 7 * 60 + 5), ("Bridges", 7 * 60 + 40), ("Udolpho", None)]   # None: after 7:40, unstamped
LATE = 7 * 60 + 41

def t(w, p):
    i = w[p]
    return SLIPS[i][1] if SLIPS[i][1] is not None else LATE

clues = [
    ("1", lambda w: w["Augie"] == w["Gertrude"] + 1),                          # came in right after Gertrude
    ("2", lambda w: SLIPS[w["Nora"]][1] is not None and SLIPS[w["Gertrude"]][1] is not None
                    and SLIPS[w["Nora"]][1] - SLIPS[w["Gertrude"]][1] == 40),
    ("3", lambda w: SLIPS[w["Silas"]][1] is not None and SLIPS[w["Nora"]][1] is not None
                    and SLIPS[w["Silas"]][1] - SLIPS[w["Nora"]][1] == 15),
    ("4", lambda w: SLIPS[w["Felix"]][0] != "Bridges"),
]
W = [dict(zip(PEOPLE, p)) for p in itertools.permutations(range(6))]
sols = [w for w in W if all(f(w) for _, f in clues)]
print(f"orders: {len(W)}  solutions: {len(sols)}")
for w in sols:
    for p in sorted(PEOPLE, key=lambda p: w[p]):
        b, tm = SLIPS[w[p]]
        print(f"  {p:10s} {b:10s} {'%d:%02d' % divmod(tm, 60) if tm else 'unstamped (after 7:40)'}")
for i, (lab, _) in enumerate(clues):
    rest = [f for j, (_, f) in enumerate(clues) if j != i]
    print(f"  without clue {lab}: {sum(all(f(w) for f in rest) for w in W)} solutions")
assert len(sols) == 1
print("returned the unstamped book (killer):", next(p for p in PEOPLE if sols[0][p] == 5))
