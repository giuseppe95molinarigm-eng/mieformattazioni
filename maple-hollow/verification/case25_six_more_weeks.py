"""Case 25 — Six More Weeks (WITNESS, two stars). Four witnesses, one statement each; exactly two are lying.
The killer is one of the four."""
import itertools
W = ["Phineas", "Marigold", "Toby", "Lorraine"]
S = {
    "Phineas":  ("I didn't do it.",                 lambda k, L: k != "Phineas"),
    "Marigold": ("Toby did it.",                    lambda k, L: k == "Toby"),
    "Toby":     ("Lorraine did it.",                lambda k, L: k == "Lorraine"),
    "Lorraine": ("Phineas is telling the truth.",   lambda k, L: "Phineas" not in L),
}
sols = []
for k in W:
    for L in itertools.combinations(W, 2):
        L = set(L)
        if all(S[w][1](k, L) == (w not in L) for w in W):
            sols.append((k, sorted(L)))
for k in W:   # Lorraine's statement is true exactly when Phineas's is
    ph = S["Phineas"][1](k, set())
    truth = {"Phineas": ph, "Marigold": S["Marigold"][1](k, set()), "Toby": S["Toby"][1](k, set()), "Lorraine": ph}
    print(f"if {k:8s} did it: liars = {[w for w in W if not truth[w]]}  ({sum(not v for v in truth.values())} liars)")
print("solutions (killer, liars):", sols)
assert len(sols) == 1 and sols[0][0] == "Marigold"
