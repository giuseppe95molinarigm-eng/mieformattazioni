"""Case 13 — First Snow (MAP, two stars). Match the five trails to the five suspects by tread and size,
then keep only trails that (a) reach the bandstand and (b) were made after the victim arrived (crisp)."""
import itertools
BOOTS = {"Abigail": ("smooth", 7), "Hector": ("lug", 12), "Mae": ("chevron", 8), "Fitz": ("lug", 9), "Lyman": ("waffle", 11)}
TRAILS = {  # tread, size, crisp?, reaches bandstand?
    "A": ("chevron", 8, False, False), "B": ("waffle", 11, True, False), "C": ("lug", 12, False, True),
    "D": ("lug", 9, True, True), "E": ("smooth", 7, True, False)}
ok = [dict(zip(TRAILS, perm)) for perm in itertools.permutations(BOOTS)
      if all(BOOTS[p] == TRAILS[t][:2] for t, p in zip(TRAILS, perm))]
assert len(ok) == 1, ok
m = ok[0]; print("trail owners:", m)
killers = [m[t] for t, (_, _, crisp, reach) in TRAILS.items() if crisp and reach]
naive = [m[t] for t, (_, _, crisp, reach) in TRAILS.items() if reach]
print("killer:", killers, "| ignoring crisp/softened:", naive)
lug_only = [p for p, b in BOOTS.items() if b[0] == "lug"]
print("matching by tread alone leaves trail D ambiguous between:", lug_only)
assert killers == ["Fitz"]
