"""Case 2 — Last Call at the Copper Kettle. Five customers on six stools; Trudy's order tickets
fix what was eaten on each stool (stool 2 has no ticket: it was empty). The killer sat on stool 6."""
import itertools

NAMES = ["Hank", "Rosalind", "Earl", "Minnie", "Lyle"]
TICKETS = {1: "chili", 3: "tuna melt", 4: "coffee", 5: "pie a la mode", 6: "grilled cheese"}  # stool 2: none


def worlds():
    for p in itertools.permutations(range(1, 7), 5):
        w = dict(zip(NAMES, p))
        if set(p) == set(TICKETS):          # the tickets: exactly stools 1, 3, 4, 5, 6 were taken
            yield w


eats = lambda w, n: TICKETS[w[n]]
at = lambda w, food: next(n for n in NAMES if eats(w, n) == food)
clues = [
    ("1", lambda w: abs(w["Rosalind"] - 2) == 1),                       # right beside the empty stool
    ("2", lambda w: sorted([w["Earl"], w["Lyle"]]) == [w[at(w, "pie a la mode")] - 1, w[at(w, "pie a la mode")] + 1]),
    ("3", lambda w: abs(w["Earl"] - w["Rosalind"]) == 1),
    ("4", lambda w: eats(w, "Minnie") != "chili"),
]
W = list(worlds())
sols = [w for w in W if all(f(w) for _, f in clues)]
print(f"seatings consistent with the tickets: {len(W)}  solutions: {len(sols)}")
for w in sols:
    print("  " + ", ".join(f"stool {s}: {n} ({TICKETS[s]})" for n, s in sorted(w.items(), key=lambda x: x[1])))
for i, (lab, _) in enumerate(clues):
    rest = [f for j, (_, f) in enumerate(clues) if j != i]
    print(f"  without clue {lab}: {sum(all(f(w) for f in rest) for w in W)} solutions")
assert len(sols) == 1
print("stool 6 (the only customer who could reach the corner booth):", next(n for n, s in sols[0].items() if s == 6))
