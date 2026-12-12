"""Case 36 — Rummage Sale (ALIBI, three stars; a theft). The box was taken from the back room between 10:20 and
10:35. Taking it meant 1 minute to the back room, 4 minutes out the side door to a car and back, 1 minute back to
the hall: 6 minutes away, with the grab inside the window. Records: register tape (the buyer stood at the till),
Teddy's timed photos, the book-table break log, the bake-table receipt."""
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
REC = {
    "Corliss":  ["10:18", "10:33"],                       # till: lamp 10:18, picture frame 10:33
    "Marian":   ["10:21", "10:25", "10:30", "10:34"],     # till ×3, bake table receipt 10:34
    "Teodoro":  ["10:15", "10:22", "10:26", "10:45"],     # book table; on break 10:22-10:26 only
    "Beulah":   ["10:19", "10:24", "10:29", "10:34"],     # in Teddy's photos of the hat table
}
CONTINUOUS = {"Teodoro": [("10:15", "10:22"), ("10:26", "10:45")]}
AWAY, LO, HI = 6, m("10:20"), m("10:35")
def can(name, extra=()):
    pts = sorted(m(x) for x in list(REC[name]) + list(extra))
    for a, b in zip(pts, pts[1:]):
        if any(m(x) <= a and b <= m(y) for x, y in CONTINUOUS.get(name, [])):
            continue
        grab = max(a + 1, LO)                      # reach the back room at the earliest
        if grab <= HI and grab + AWAY - 1 <= b:    # then 5 more minutes before the next record
            return f"free {a // 60}:{a % 60:02d}-{b // 60}:{b % 60:02d}"
    return None
res = {n: can(n) for n in REC}
print("could have taken the box:", {k: v for k, v in res.items() if v})
AWAY = 5
print("forgetting the walk back to the hall (5 minutes):", [n for n in REC if can(n)])
assert [k for k, v in res.items() if v] == ["Corliss"]
