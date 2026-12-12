"""Case 21 — Midnight at Town Hall (MAP, two stars). Five guests at five spots round the walls of the hall,
in this order: stage - piano - windows - coat rack - punch bowl - (back to the stage). "Next to" = neighboring spots.
Teddy's long exposure is printed mirror-wise (clock and EXIT sign read backwards): the streak that went to the podium
and back starts on the RIGHT of the print, which is the WEST wall in the hall — the punch bowl."""
import itertools
P = ["Vera", "Monty", "Gwen", "Rollo", "Hattie"]
S = ["stage", "piano", "windows", "coat rack", "punch bowl"]
adj = lambda a, b: (S.index(a) - S.index(b)) % 5 in (1, 4)
clues = [
    ("1", lambda w: not adj(w["Monty"], w["Rollo"])),
    ("2", lambda w: adj(w["Gwen"], "coat rack")),
    ("3", lambda w: adj(w["Monty"], "stage")),
    ("4", lambda w: adj(w["Vera"], "stage")),
]
W = [dict(zip(P, perm)) for perm in itertools.permutations(S)]
sols = [w for w in W if all(f(w) for _, f in clues)]
print("arrangements:", len(W), " solutions:", len(sols), sols)
for i, (lab, _) in enumerate(clues):
    print(f"  without clue {lab}:", sum(all(f(w) for j, (_, f) in enumerate(clues) if j != i) for w in W), "solutions")
assert len(sols) == 1
w = sols[0]
mirror = {"punch bowl": "windows", "windows": "punch bowl"}
killer = next(p for p in P if w[p] == "punch bowl")
naive = next(p for p in P if w[p] == mirror["punch bowl"])
print("streak to the podium starts at the punch bowl (west):", killer, "| reading the print unflipped (windows):", naive)
