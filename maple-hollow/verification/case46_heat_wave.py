"""Case 46 — Heat Wave (MAP, four leaves). Twelve cubes per glass. With the air conditioning on a cube melts every 6
minutes; during the blackout (8:00-8:15, no air conditioning) one every 3 minutes. Benny counted at 8:15.
Glass on a seat -> pour time -> order slip -> who really sat there. Only bench 3W backs onto the victim's bench 2E."""
def hm(t): h, m = map(int, t.split(":")); return h * 60 + m
def fmt(x): return f"{x // 60}:{x % 60:02d}"
GLASSES = {"1W": 1, "1E": 2, "3W": 3, "3E": 6, "stool 3": 5, "stool 4": 4}     # cubes left at 8:15
SLIPS = {"7:20": "Abbott (left 7:50)", "7:24": "Fern", "7:30": "Hollis", "7:36": "Lyman", "7:42": "Ines", "7:48": "Quint", "7:54": "Odette"}
CLAIMS = {"Fern": "1W", "Hollis": "1E", "Lyman": "stool 1", "Ines": "stool 4", "Quint": "stool 3", "Odette": "3E"}
def pour(left):                                 # 5 cubes went in the blackout; the rest at one per 6 minutes before 8:00
    before = 12 - left - 15 // 3
    return hm("8:00") - 6 * before
def naive(left, rate):                          # one rate all the way to 8:15
    return hm("8:15") - rate * (12 - left)
real = {}
for seat, left in GLASSES.items():
    t = fmt(pour(left)); who = SLIPS.get(t)
    real[who] = seat
    print(f"  {seat:7s} {left} cubes -> poured {t} -> {who:7s} | 3-min rate: {fmt(naive(left, 3))} -> {SLIPS.get(fmt(naive(left, 3)), '-')}"
          f" | 6-min rate: {fmt(naive(left, 6))} -> {SLIPS.get(fmt(naive(left, 6)), '-')}")
liars = [p for p, s in CLAIMS.items() if real.get(p) != s]
print("claims that don't match the ice:", liars, "-> really at", [real[p] for p in liars])
assert liars == ["Lyman"] and real["Lyman"] == "3W"
print("the bench behind the victim (2E) is 3W: killer Lyman")
