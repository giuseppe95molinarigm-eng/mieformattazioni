"""Case 24 — Frozen Assets (ALIBI, two stars). The killer had to be at the key cabinet at 6:09 (Key B out) and 6:24
(Key B back), and at the vault at 6:12 (opened) and 6:20 (closed from outside with Key B). For each suspect we merge
those four required stops with their confirmed whereabouts and check that every move fits the walking times.
Records and non-suspects are true; a suspect's word is not evidence (house rule 4)."""
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
WALK = {frozenset(p): t for p, t in [
    (("cabinet", "vault"), 1), (("cabinet", "break room"), 1), (("vault", "break room"), 1),
    (("cabinet", "lobby"), 1), (("vault", "lobby"), 1), (("lobby", "break room"), 1),
    (("lobby", "parking lot"), 2), (("vault", "parking lot"), 3), (("cabinet", "parking lot"), 3),
    (("lobby", "roof door"), 3), (("vault", "roof door"), 4), (("cabinet", "roof door"), 4),
    (("lobby", "drive-up"), 1), (("vault", "drive-up"), 2), (("cabinet", "drive-up"), 2),
    (("lobby", "bus stop"), 4), (("vault", "bus stop"), 5), (("cabinet", "bus stop"), 5)]}
walk = lambda a, b: 0 if a == b else WALK[frozenset((a, b))]
NEEDED = [("6:09", "cabinet"), ("6:12", "vault"), ("6:20", "vault"), ("6:24", "cabinet")]
# confirmed whereabouts, each (from, to, place); records only
REC = {
    "Ruiz":  [("6:08", "6:26", "drive-up")],                         # drive-up camera
    "Pell":  [],                                                      # only Kemp's word
    "Kemp":  [("6:08", "6:22", "break room")],                        # break-room phone, exchange log
    "Park":  [("6:10", "6:10", "lobby"), ("6:15", "6:15", "bus stop")],  # front-door alarm log, bus driver
    "Fyfe":  [("6:07", "6:07", "lobby"), ("6:13", "6:13", "parking lot"), ("6:19", "6:19", "roof door"), ("6:25", "6:25", "lobby")],
}
MUTUAL = {"Pell": [("6:05", "6:30", "break room")], "Kemp": [("6:05", "6:30", "break room")]}

def feasible(name, extra=()):
    pts = []
    for a, b, place in list(REC[name]) + list(extra):
        pts += [(m(a), place, "rec"), (m(b), place, "rec")]
    pts += [(m(t), place, "need") for t, place in NEEDED]
    pts.sort()
    # a required stop may not fall strictly inside a confirmed interval elsewhere
    for a, b, place in list(REC[name]) + list(extra):
        for t, p in NEEDED:
            if m(a) < m(t) < m(b) and p != place:
                return False
    return all(t2 - t1 >= walk(p1, p2) for (t1, p1, _), (t2, p2, _) in zip(pts, pts[1:]))

ok = [s for s in REC if feasible(s)]
print("could have done it (records only):", ok)
print("if the mutual alibi is believed:", [s for s in REC if feasible(s, MUTUAL.get(s, []))])
assert ok == ["Pell"]
