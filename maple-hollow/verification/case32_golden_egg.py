"""Case 32 — The Golden Egg (MAP, three stars; a theft). The Green's paths are roped (no cutting across the beds).
Everyone walks at the same marshal-timed pace: 1 minute per 50 yards. The golden egg sat on the bench halfway along
the Bandstand-Memorial path. For each leg between two stamps, list every simple route whose length matches the time
exactly; the thief is the only hunter one of whose legs must use the Bandstand-Memorial path."""
import itertools
EDGES = {("Church", "Library"): 150, ("Church", "Bandstand"): 200, ("Library", "Bandstand"): 100,
         ("Library", "Town Hall"): 200, ("Bandstand", "Memorial"): 150, ("Bandstand", "Kettle"): 200,
         ("Kettle", "Memorial"): 100, ("Memorial", "Town Hall"): 150, ("Kettle", "Elm"): 150,
         ("Elm", "Town Hall"): 250, ("Church", "Kettle"): 300}
G = {}
for (a, b), d in EDGES.items():
    G.setdefault(a, {})[b] = d; G.setdefault(b, {})[a] = d
def routes(a, b, path=None):
    path = path or [a]
    if path[-1] == b:
        yield path; return
    for n in G[path[-1]]:
        if n not in path:
            yield from routes(a, b, path + [n])
length = lambda p: sum(G[x][y] for x, y in zip(p, p[1:]))
uses = lambda p: any({x, y} == {"Bandstand", "Memorial"} for x, y in zip(p, p[1:]))
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
STAMPS = {
    "Ada":    [("Church", "10:00"), ("Kettle", "10:06"), ("Town Hall", "10:11")],
    "Barton": [("Library", "10:00"), ("Town Hall", "10:04"), ("Kettle", "10:09")],
    "Coral":  [("Church", "10:00"), ("Bandstand", "10:04"), ("Kettle", "10:08")],
    "Dewey":  [("Library", "10:00"), ("Memorial", "10:05"), ("Elm", "10:10")],
}
thief = []
for h, st in STAMPS.items():
    must = False
    for (a, ta), (b, tb) in zip(st, st[1:]):
        yards = (m(tb) - m(ta)) * 50
        fits = [p for p in routes(a, b) if length(p) == yards]
        print(f"  {h:7s} {a}->{b} in {m(tb) - m(ta)} min = {yards} yd: " +
              (" | ".join("-".join(x[:3] for x in p) + (" *" if uses(p) else "") for p in fits) or "NO ROUTE"))
        assert fits, "every leg must be walkable"
        if all(uses(p) for p in fits):
            must = True
    if must:
        thief.append(h)
print("* = passes the golden egg's bench. Hunters who must have passed it:", thief)
assert thief == ["Dewey"]
