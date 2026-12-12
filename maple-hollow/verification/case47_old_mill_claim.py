"""Case 47 — The Old Mill Claim (ALIBI, four leaves, ◆). Marcus Delacorte died at the Old Mill lot between 6:02 (his last
call) and 6:30. What each alibi document really proves:
  * the stationmaster stamps a ticket when it is SOLD; the conductor punches it ON BOARD, each conductor with their own shape;
  * the 5:40 train's conductor punches a star; the 7:10's punches a crescent.
Finale thread (not part of this case): the auction program — Lot 1 appraised at $2,000,000; the seller's claim
(C. Fairweather) rests only on clause 7 of the 1789 Charter."""
def m(t): h, mm = map(int, t.split(":")); return (h + 12) * 60 + mm
W0, W1 = m("6:02"), m("6:30")
TRAIN = {"star": ("5:40", "Carver Junction 6:05"), "crescent": ("7:10", "Carver Junction 7:35")}
ALIBIS = {   # suspect: (document, interval it proves the suspect was away from the mill)
    "Wade Conroy":       ("ticket stamped 5:38, punched with a crescent", (m("7:10"), m("7:35"))),
    "Simone Archambault": ("Hollow Pines dining-room log: seated 6:00, paid 7:30; the waiter never saw her leave", (m("6:00"), m("7:30"))),
    "Gloria Delacorte":  ("phone company: her Carver Junction landline, call 6:05-6:40; the mill is 25 minutes away", (m("6:05") - 25, m("6:40") + 25)),
    "Cornelius Fairweather": ("on the Grange stage as seller, 5:30-7:00, in front of ninety people", (m("5:30"), m("7:00"))),
}
for s, (doc, (a, b)) in ALIBIS.items():
    covered = a <= W0 and b >= W1
    print(f"  {s:22s} {doc}\n  {'':22s} -> covers 6:02-6:30? {'yes' if covered else 'NO'}")
open_ = [s for s, (_, (a, b)) in ALIBIS.items() if not (a <= W0 and b >= W1)]
assert open_ == ["Wade Conroy"]
print("alibi that fails:", open_, "| trusting the 5:38 stamp, Wade would be on the 5:40 (in Carver Junction by 6:05) and everyone is cleared")
