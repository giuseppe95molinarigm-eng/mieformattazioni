"""Case 6 — Death on the Covered Bridge (MAP).
Four anglers at four marked spots. The clues fix who stood where; the map's sight table then shows which
statements could be true from that spot. Only the killer needs to lie: the statement that describes something
invisible from its speaker's spot gives the killer away."""
import itertools

PEOPLE = ["Abner", "Delphine", "Jasper", "Maggie"]
BANK = {1: "north", 2: "north", 3: "south", 4: "south"}
SIDE = {1: "up", 2: "down", 3: "down", 4: "up"}            # upstream / downstream of the bridge
SEES = {1: {"rock"}, 2: {"window", "wheel"}, 3: {"wheel"}, 4: {"rock"}}   # printed sight table
CLAIM = {"Maggie": "rock", "Abner": "wheel", "Jasper": "window", "Delphine": "rock"}

clues = [
    ("1", lambda w: SIDE[w["Abner"]] == "down"),                         # Abner fished downstream of the bridge
    ("2", lambda w: BANK[w["Maggie"]] == BANK[w["Abner"]]),              # Maggie: same bank as Abner
    ("3", lambda w: BANK[w["Delphine"]] == "south"),                     # Delphine: south bank
    ("4", lambda w: SIDE[w["Maggie"]] == SIDE[w["Delphine"]]),           # Maggie and Delphine: same side of the bridge
]
W = [dict(zip(PEOPLE, p)) for p in itertools.permutations([1, 2, 3, 4])]
sols = [w for w in W if all(f(w) for _, f in clues)]
print(f"placements: {len(W)}  solutions: {len(sols)}")
for w in sols:
    for p in PEOPLE:
        ok = CLAIM[p] in SEES[w[p]]
        print(f"  {p:9s} spot {w[p]} ({BANK[w[p]]} bank, {SIDE[w[p]]}stream)  claims to have seen the {CLAIM[p]:6s} -> {'possible' if ok else 'IMPOSSIBLE'}")
for i, (lab, _) in enumerate(clues):
    rest = [f for j, (_, f) in enumerate(clues) if j != i]
    print(f"  without clue {lab}: {sum(all(f(w) for f in rest) for w in W)} solutions")
assert len(sols) == 1
liars = [p for p in PEOPLE if CLAIM[p] not in SEES[sols[0][p]]]
assert len(liars) == 1
print("the only statement impossible from its speaker's spot:", liars[0])
