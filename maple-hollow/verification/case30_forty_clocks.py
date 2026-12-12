"""Case 30 — Forty Clocks (TIMELINE, three stars). Every clock keeps a fixed error (Cornelius's Monday ledger,
confirmed by Benny on every clock still running). fast +n: true = reading - n; slow -n: true = reading + n.
The barber's clock has a mirror face: it runs backwards, so true = 12:00 - reading.
The cuckoo clock stopped when it was knocked off the wall in the struggle."""
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
def t(x): return f"{x // 60}:{x % 60:02d}"
LEDGER = {"cuckoo": +12, "banjo": +20, "grandfather": -5, "ship's": +3, "mantel": -9, "regulator": 0, "barber's": "mirror"}
def true(reading, clock):
    off = LEDGER[clock]
    return 12 * 60 - m(reading) if off == "mirror" else m(reading) - off
death = true("3:47", "cuckoo")
print("death (cuckoo stopped at 3:47):", t(death))
DAYBOOK = [("Gideon", "8:29", "barber's"), ("Tabitha", "3:48", "banjo"), ("Dexter", "3:41", "ship's"), ("Prudence", "3:27", "grandfather")]
still_there = []
for who, r, c in DAYBOOK:
    tt = true(r, c)
    print(f"  {who:8s} left at {r} by the {c:11s} -> really {t(tt)}{'  (still in the shop at the time of death)' if tt > death else ''}")
    if tt > death:
        still_there.append(who)
naive = [w for w, r, c in DAYBOOK if c != "barber's" and m(r) > m("3:47")]
print("killer:", still_there, "| reading every clock at face value:", naive)
assert still_there == ["Dexter"]
