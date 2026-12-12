"""Case 42 — The County Fair (GRID 5x5, four leaves). Breeders x animal x pen x ribbon x judging time.
The judge died during the 2:30 judging, so the killer is whoever showed at 2:30.
Plain staged enumeration (no solver library): each clue is checked as soon as the categories it needs are assigned."""
import itertools
P = ["Hattie", "Clyde", "Nell", "Amos", "Ruthie"]
ORDER = ["time", "pen", "animal", "ribbon"]
CAT = {"time": ["1:00", "1:30", "2:00", "2:30", "3:00"], "pen": [1, 2, 3, 4, 5],
       "animal": ["cow", "pig", "sheep", "goat", "rabbit"], "ribbon": ["champion", "blue", "red", "white", "yellow"]}
T = lambda w, p: CAT["time"].index(w[p]["time"])
def of(w, c, v): return next(p for p in P if w[p][c] == v)
CLUES = [  # (label, categories needed, test)
    ("1", {"time", "ribbon"}, lambda w: T(w, of(w, "ribbon", "red")) < T(w, of(w, "ribbon", "champion"))),
    ("2", {"time"}, lambda w: T(w, "Hattie") + 2 <= T(w, "Clyde")),
    ("3", {"pen", "animal"}, lambda w: w[of(w, "animal", "rabbit")]["pen"] < w["Nell"]["pen"]),
    ("4", {"pen", "time"}, lambda w: w[of(w, "pen", 3)]["time"] == "1:30"),
    ("5", {"pen", "animal", "ribbon"}, lambda w: w[of(w, "animal", "pig")]["pen"] + 1 == w[of(w, "ribbon", "white")]["pen"]),
    ("6", {"pen"}, lambda w: w["Hattie"]["pen"] + 1 == w["Ruthie"]["pen"]),
    ("7", {"time", "ribbon"}, lambda w: T(w, of(w, "ribbon", "white")) + 1 == T(w, "Hattie")),
    ("8", {"time", "animal"}, lambda w: T(w, of(w, "animal", "pig")) + 1 == T(w, of(w, "animal", "cow"))),
    ("9", {"time", "animal", "ribbon"}, lambda w: T(w, of(w, "animal", "sheep")) < T(w, of(w, "ribbon", "champion"))),
    ("10", {"pen", "animal"}, lambda w: w[of(w, "animal", "goat")]["pen"] < w["Ruthie"]["pen"]),
    ("11", {"pen", "ribbon"}, lambda w: w[of(w, "ribbon", "red")]["pen"] != 4),
    ("12", {"pen", "animal"}, lambda w: w[of(w, "animal", "sheep")]["pen"] < w[of(w, "animal", "goat")]["pen"]),
    ("13", {"animal", "ribbon"}, lambda w: w[of(w, "animal", "goat")]["ribbon"] == "blue"),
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
for p in P: print(f"  {p:7s}", "  ".join(f"{c}={sols[0][p][c]}" for c in ORDER))
assert len(sols) == 1
print("necessity of each clue:")
for i, (lab, _, _) in enumerate(CLUES):
    n = len(solve(CLUES[:i] + CLUES[i + 1:]))
    print(f"  without {lab:3s} -> {n} solutions{'' if n > 1 else '  <-- REDUNDANT'}")
print("judged at 2:30 (the killer):", of(sols[0], "time", "2:30"))
