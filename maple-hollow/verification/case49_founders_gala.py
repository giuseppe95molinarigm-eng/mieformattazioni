"""Case 49 — The Founders' Day Gala (GRID 5x5, four leaves). Guests x seat (1-5 along the head table; the guest of
honor sits in seat 6, at the right-hand end) x dessert x drink x order of toasts. Honoria Vane was killed by a praline
tart passed to her from seat 5; the question is who sat there with the praline.
Plain staged enumeration (no solver library)."""
import itertools
P = ["Augusta", "Bertram", "Cordelia", "Montgomery", "Philippa"]
ORDER = ["toast", "seat", "dessert", "drink"]
CAT = {"toast": [1, 2, 3, 4, 5], "seat": [1, 2, 3, 4, 5],
       "dessert": ["praline", "lemon", "maple", "mousse", "crumble"], "drink": ["champagne", "cider", "punch", "coffee", "tea"]}
def of(w, c, v): return next(p for p in P if w[p][c] == v)
S = lambda w, p: w[p]["seat"]
T = lambda w, p: w[p]["toast"]
adj = lambda a, b: abs(a - b) == 1
CLUES = [
    ("1", {"seat"}, lambda w: S(w, "Cordelia") + 1 == S(w, "Bertram")),
    ("2", {"seat", "drink"}, lambda w: not adj(S(w, of(w, "drink", "coffee")), S(w, of(w, "drink", "cider")))),
    ("3", {"toast", "dessert"}, lambda w: T(w, "Augusta") + 1 == T(w, of(w, "dessert", "mousse"))),
    ("4", {"drink"}, lambda w: w["Augusta"]["drink"] != "cider"),
    ("5", {"seat", "dessert", "drink"}, lambda w: S(w, of(w, "dessert", "mousse")) + 1 == S(w, of(w, "drink", "coffee"))),
    ("6", {"toast", "dessert", "drink"}, lambda w: T(w, of(w, "drink", "champagne")) < T(w, of(w, "dessert", "praline"))),
    ("7", {"seat", "drink"}, lambda w: S(w, "Bertram") + 1 == S(w, of(w, "drink", "punch"))),
    ("8", {"seat", "dessert"}, lambda w: S(w, of(w, "dessert", "crumble")) + 1 == S(w, of(w, "dessert", "praline"))),
    ("9", {"toast", "drink"}, lambda w: T(w, of(w, "drink", "champagne")) == 1),
    ("10", {"seat", "dessert", "drink"}, lambda w: S(w, of(w, "drink", "coffee")) + 1 == S(w, of(w, "dessert", "crumble"))),
    ("11", {"seat", "drink"}, lambda w: not adj(S(w, of(w, "drink", "cider")), S(w, of(w, "drink", "champagne")))),
    ("12", {"seat", "dessert"}, lambda w: S(w, of(w, "dessert", "maple")) + 1 == S(w, "Philippa")),
    ("13", {"toast", "dessert"}, lambda w: T(w, "Montgomery") + 2 <= T(w, of(w, "dessert", "maple"))),
]
def solve(clues):
    sols = []
    def rec(level, w):
        if level == len(ORDER):
            sols.append({p: dict(w[p]) for p in P}); return
        c = ORDER[level]; have = set(ORDER[:level + 1])
        test = [f for _, need, f in clues if need <= have and c in need]
        for perm in itertools.permutations(CAT[c]):
            for p, v in zip(P, perm): w[p][c] = v
            if all(f(w) for f in test): rec(level + 1, w)
        for p in P: w[p].pop(c, None)
    rec(0, {p: {} for p in P})
    return sols
sols = solve(CLUES)
print("solutions:", len(sols))
for p in P: print(f"  {p:10s}", "  ".join(f"{c}={sols[0][p][c]}" for c in ORDER))
assert len(sols) == 1
print("necessity of each clue:")
for i, (lab, _, _) in enumerate(CLUES):
    n = len(solve(CLUES[:i] + CLUES[i + 1:]))
    print(f"  without {lab:3s} -> {n} solutions{'' if n > 1 else '  <-- REDUNDANT'}")
k = of(sols[0], "seat", 5)
print("seat 5, beside the guest of honor:", k, "with", sols[0][k]["dessert"])
