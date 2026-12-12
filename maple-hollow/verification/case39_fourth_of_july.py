"""Case 39 — Fourth of July (TIMELINE, four leaves). Sound covers 1,100 ft per second; light arrives at once.
Each phone video (network time, true) shows some flashes and some booms; videos start late, so the first boom on a video
need not belong to the first flash on it. Align by the pattern of gaps -> each witness's distance from the barge.
Then three arrival times of the shot fix where (and when) it was fired."""
from fractions import Fraction as F
SPEED = 1100
LAUNCH = [F(0), F(3), F(6), F(19, 2), F(12), F(15), F(17)]          # seconds after 9:41:00 (firing script)
VIDEOS = {  # witness: (video start, booms heard on the video, crack heard)
    "Benny": (F(0),  [F(1, 2), F(7, 2), F(13, 2), F(10), F(25, 2), F(31, 2), F(35, 2)], F(23)),
    "Gus":   (F(5),  [F(5), F(8), F(23, 2), F(14), F(17), F(19)], F(43, 2)),
    "Teddy": (F(2),  [F(4), F(7), F(10), F(27, 2), F(16), F(19), F(21)], F(41, 2)),
}
dist = {}
for w, (start, booms, crack) in VIDEOS.items():
    fits = []
    for d in [F(k, 2) for k in range(0, 21)]:                       # delays 0 .. 10 s in half seconds
        heard = [t + d for t in LAUNCH if start <= t + d]
        if heard[:len(booms)] == booms and len(heard) == len(booms):
            fits.append(d)
    flashes = [t for t in LAUNCH if t >= start]
    naive = next(b for b in booms if b >= flashes[0]) - flashes[0]
    assert len(fits) == 1, (w, fits)
    dist[w] = fits[0] * SPEED
    print(f"  {w:6s} delay {float(fits[0]):.1f}s -> {int(dist[w])} ft   (naive first-flash pairing: {float(naive):.1f}s)")
# where was the shot? every position 0..6000 ft in 10-ft steps, any firing time
cands = []
for S in range(0, 6001, 10):
    t0s = {VIDEOS[w][2] - F(abs(dist[w] - S), SPEED) for w in VIDEOS}
    if len(t0s) == 1:
        cands.append((S, float(t0s.pop())))
print("shot positions consistent with all three cracks:", cands)
assert len(cands) == 1 and cands[0][0] == 3850
BLANKETS = {"Orrin": 1650, "Dwight": 2750, "Celeste": 3300, "Reggie": 3850, "Mavis": 4950}
VICTIM = 3520
print("shooter:", [s for s, x in BLANKETS.items() if x == cands[0][0]],
      "| nearest blanket to the victim (trap):", min(BLANKETS, key=lambda s: abs(BLANKETS[s] - VICTIM)))
