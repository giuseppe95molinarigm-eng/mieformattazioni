"""Case 26 — The Garden Club Map (MAP, three stars, ◆). Step 1: the symptoms match only lily of the valley
(Dr. Ashby's table). Step 2: lily of the valley grows only in plot 6. Step 3: place the five members in the five
unnamed plots (1, 3, 5, 6, 8). Plots 1-4 are on the north side, west to east; 5-8 on the south; plot n faces n+4.
Finale thread: foxglove grows only in the Thistlewood, Fairweather and Vickery gardens."""
import itertools
SYMPTOMS = {"nausea", "slow uneven heartbeat"}
TABLE = {"foxglove": {"nausea", "slow uneven heartbeat", "yellow halos"},
         "monkshood": {"tingling lips", "racing heart"}, "lily of the valley": {"nausea", "slow uneven heartbeat"},
         "daffodils": {"nausea", "vomiting"}, "rhubarb": {"burning mouth"}, "delphinium": {"tingling lips", "nausea"},
         "bleeding heart": {"trembling"}}
match = [p for p, s in TABLE.items() if s == SYMPTOMS]
print("plants whose symptoms match exactly:", match)
GROWS = {1: ["roses", "delphinium"], 2: ["foxglove", "monkshood", "rhubarb"], 3: ["tulips", "peonies"],
         4: ["foxglove", "boxwood"], 5: ["daffodils", "hosta"], 6: ["lily of the valley", "ferns"],
         7: ["foxglove", "lilac"], 8: ["iris", "bleeding heart"]}
plot = [n for n, g in GROWS.items() if match[0] in g]
print("grows in plot(s):", plot, "| foxglove grows in:", [n for n, g in GROWS.items() if "foxglove" in g])
P = ["Cordelia", "Ethel", "Sybil", "Viola", "Nettie"]
FIX = {"Mabel": 2, "Cornelius": 4, "Lorraine": 7}
side = lambda p: p > 4
col = lambda p: (p - 1) % 4
pos = lambda w, x: w.get(x, FIX.get(x))
clues = [
    ("1", lambda w: side(w["Ethel"]) == side(w["Cordelia"]) and col(w["Ethel"]) > col(w["Cordelia"])),
    ("2", lambda w: side(w["Viola"]) == side(w["Nettie"]) and col(w["Viola"]) > col(w["Nettie"])),
    ("3", lambda w: side(w["Sybil"]) != side(w["Cordelia"]) and col(w["Sybil"]) == col(w["Cordelia"])),
]
W = [dict(zip(P, perm)) for perm in itertools.permutations([1, 3, 5, 6, 8])]
sols = [w for w in W if all(f(w) for _, f in clues)]
print("arrangements:", len(W), "solutions:", sols)
for i, (lab, _) in enumerate(clues):
    print(f"  without clue {lab}:", sum(all(f(w) for j, (_, f) in enumerate(clues) if j != i) for w in W))
assert len(match) == 1 and plot == [6] and len(sols) == 1
print("plot 6 belongs to:", next(p for p, v in sols[0].items() if v == 6))
