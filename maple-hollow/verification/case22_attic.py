"""Case 22 — The Attic at Bellwether Lane (WITNESS, two stars, ◆). Three burglars: one went up to the attic with
the Ferret, one kept lookout on the porch, one waited in the van. Exactly one burglar tells the whole truth (both
statements true); the other two lie in both statements. Whoever was in the attic killed the Ferret.
Finale thread: Winnie's diary page found in the attic desk."""
import itertools
B = ["Slats", "Dixie", "Lenny"]
ROLES = ["attic", "porch", "van"]
ST = {
    "Slats": [lambda r: r["Slats"] == "porch", lambda r: r["Lenny"] == "van"],
    "Dixie": [lambda r: r["Dixie"] == "van", lambda r: r["Slats"] == "attic"],
    "Lenny": [lambda r: r["Lenny"] == "porch", lambda r: r["Dixie"] == "van"],
}
sols = []
for perm in itertools.permutations(ROLES):
    r = dict(zip(B, perm))
    for honest in B:
        if all(all(s(r) for s in ST[p]) if p == honest else not any(s(r) for s in ST[p]) for p in B):
            sols.append((honest, r))
for s in sols:
    print("honest:", s[0], "roles:", s[1])
print("solutions:", len(sols))
# also: is the answer still unique if a liar need only make ONE false statement?
loose = set()
for perm in itertools.permutations(ROLES):
    r = dict(zip(B, perm))
    for honest in B:
        if all(all(s(r) for s in ST[p]) if p == honest else not all(s(r) for s in ST[p]) for p in B):
            loose.add(next(p for p in B if r[p] == "attic"))
print("killers possible if liars may mix truth and lies:", sorted(loose))
assert len(sols) == 1 and sols[0][1]["Dixie"] == "attic"
