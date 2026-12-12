"""Case 44 — The Strawberry Social (WITNESS, four leaves). Six suspects, one statement each; Mabel (not a suspect):
exactly two of the six are telling the truth. Statements about other statements are solved by checking every
truth assignment for consistency, for every possible killer."""
import itertools
S = ["Bea", "Carl", "Dolly", "Eustace", "Flo", "Gil"]
ST = {
    "Bea":     ("It was Carl or Dolly.",   lambda k, t: k in ("Carl", "Dolly")),
    "Carl":    ("Bea is lying.",           lambda k, t: not t["Bea"]),
    "Dolly":   ("It was Bea or Flo.",      lambda k, t: k in ("Bea", "Flo")),
    "Eustace": ("Carl did it.",            lambda k, t: k == "Carl"),
    "Flo":     ("Dolly is lying.",         lambda k, t: not t["Dolly"]),
    "Gil":     ("Eustace didn't do it.",   lambda k, t: k != "Eustace"),
}
def consistent(k):
    for bits in itertools.product([True, False], repeat=len(S)):
        t = dict(zip(S, bits))
        if all(ST[s][1](k, t) == t[s] for s in S): yield t
for n in range(0, 7):
    ks = [(k, [s for s in S if t[s]]) for k in S for t in consistent(k) if sum(t.values()) == n]
    print(f"exactly {n} true -> " + ("; ".join(f"killer {k} (true: {', '.join(tr)})" for k, tr in ks) or "impossible"))
sol = [k for k in S for t in consistent(k) if sum(t.values()) == 2]
assert sol == ["Eustace"], sol
print("killer:", sol[0])
