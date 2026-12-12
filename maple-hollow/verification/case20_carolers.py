"""Case 20 — Carolers at the Door (ALIBI, two stars). A caroler is CONFIRMED at a stop only if their solo is on
Mrs. Fenwick's tape there (the chorus can't be told apart). Everyone was at Mr. Voss's door at 7:30-7:32 and at the
church at 8:55. To kill Mr. Voss, a caroler had to leave the group after one confirmed stop, walk back to Hemlock
Lane, spend at least 6 minutes inside, and walk to their next confirmed stop in time for their solo."""
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
def t(x): return f"{x // 60}:{x % 60:02d}"
STOPS = [  # name, arrival (songs run arrival..arrival+6), minutes' walk to the Voss house, soloists on the tape
    ("Voss house", "7:30", 0, None),
    ("Pruitt",     "7:38", 6, ["Gloria", "Lucy"]),
    ("Abernathy",  "7:48", 9, ["Lucy", "Jonah", "Wilbur"]),
    ("Whitcomb",   "7:58", 12, ["Wilbur", "Gloria"]),
    ("Kearns",     "8:08", 10, ["Henny", "Jonah", "Wilbur"]),
    ("Ostrowski",  "8:18", 8, ["Wilbur", "Gloria", "Lucy"]),
    ("Thorne",     "8:28", 7, ["Henny", "Wilbur", "Jonah"]),
    ("church",     "8:45", 9, None),
]
CAROLERS = ["Gloria", "Wilbur", "Henny", "Lucy", "Jonah"]
INSIDE = 6
ALIVE_UNTIL, FOUND = m("7:55"), m("8:40")   # phone call with his sister ended 7:55; daughter found him 8:40

def confirmed(c):
    out = []
    for i, (name, a, d, solos) in enumerate(STOPS):
        if solos is None or c in solos:
            start = m(a)
            # the 7:30 doorstep visit lasted 2 minutes; at a soloist's stop they are pinned for the whole 6 minutes
            end = start + (2 if i == 0 else 0 if name == "church" else 6)
            out.append((name, start, end, d))
    return out

def gaps(c, every_song=False):
    pts = confirmed(c)
    res = []
    for (n1, s1, e1, d1), (n2, s2, e2, d2) in zip(pts, pts[1:]):
        free, need = s2 - e1, d1 + INSIDE + d2
        start = max(e1 + d1, ALIVE_UNTIL)          # can't do it while he is still on the phone
        ok = start + INSIDE + d2 <= s2 and start + INSIDE <= FOUND
        res.append((n1, n2, free, need, ok))
    return res

guilty = []
for c in CAROLERS:
    g = gaps(c)
    best = max(g, key=lambda x: x[2] - x[3])
    print(f"{c:7s}", "; ".join(f"{a}->{b}: free {f}, needs {n}{' OK' if ok else ''}" for a, b, f, n, ok in g))
    if any(ok for *_, ok in g):
        guilty.append(c)
print("could have done it:", guilty)
fewest = min(CAROLERS, key=lambda c: len(confirmed(c)))
print("fewest solos (the naive suspect):", fewest, len(confirmed(fewest)) - 2)
assert guilty == ["Lucy"]
