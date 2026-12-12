"""Case 48 — Lights Out at the Drive-In (TIMELINE, four leaves). Program: show 8:20, cartoon 8 min, first picture 98 min,
intermission 15 min, second picture. The film broke at minute 31 of the second picture; 9 minutes to splice, then it
resumed from minute 31. Lloyd died at the bridge crash, minute 40 of the second picture (neighbor)."""
def hm(t): h, m = map(int, t.split(":")); return h * 60 + m
def fmt(x): return f"{x // 60}:{x % 60:02d}"
F2 = hm("8:20") + 8 + 98 + 15
BREAK_AT, BREAK = 31, 9
clock = lambda mn: F2 + mn + (BREAK if mn > BREAK_AT else 0)
naive = lambda mn: F2 + mn
death, death_naive = clock(40), naive(40)
print("second picture starts", fmt(F2), "| bridge crash", fmt(death), "| ignoring the break:", fmt(death_naive))
COVER = {   # suspect: (from, to) as ('clock', 'h:mm') or ('min', n) of the second picture, or ('break', None)
    "Rex":   (("clock", "10:55"), ("clock", "11:05")),     # snack-bar receipts 10:55, 11:00, 11:05; cashier
    "Sal":   (("clock", "11:06"), ("clock", "11:15")),     # receipt 11:06; cashier: talked till 11:15
    "Mona":  (("min", 25), ("min", 104)),                  # neighbor in row 1: from the diner fight to the end
    "Wally": (("break", None), ("min", 45)),               # projectionist: up in the booth from the break until the motel scene
    "Ruby":  (("min", 30), ("min", 50)),                   # gate attendant: fixing the gate arm, minute 30 to 50
}
def t(p, conv):
    kind, v = p
    return hm(v) if kind == "clock" else (F2 + BREAK_AT if kind == "break" else conv(v))
for label, conv, d in (("with the break", clock, death), ("ignoring the break", naive, death_naive)):
    free = [s for s, (a, b) in COVER.items() if not (t(a, conv) <= d <= t(b, conv))]
    print(f"{label}: free at {fmt(d)} ->", free, " | ", ", ".join(f"{s} {fmt(t(a, conv))}-{fmt(t(b, conv))}" for s, (a, b) in COVER.items()))
free = [s for s, (a, b) in COVER.items() if not (t(a, clock) <= death <= t(b, clock))]
assert free == ["Rex"], free
