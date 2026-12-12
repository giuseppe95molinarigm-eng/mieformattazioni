"""Case 29 — The Bus to Carver Junction (ALIBI, three stars, ◆). Passengers sign the re-boarding sheet on the next
empty line, so the LINE ORDER is the true boarding order even when a written time is false. Times written by
non-suspects (the driver, Mabel) are true. The driver stood at the door 2:00-2:40 and nobody boarded; he was inside
the cider mill 2:40-2:55; Mrs. Shore was alive at 2:40 and found dead at 3:20. So the killer boarded 2:40-2:55,
i.e. signed above the driver's 2:55 line.
Finale thread: last October 30th's sheet, still on the clipboard, shows Mabel out 7:00 a.m., back 10:00 p.m."""
SHEET = [("Winston", "3:00", False), ("Ray (driver)", "2:55", True), ("Clara", "3:05", False),
         ("Mabel", "3:10", True), ("Sylvester", "3:12", False), ("Norbert", "2:50", False)]
def m(s): h, mi = map(int, s.split(":")); return h * 60 + mi
lo, hi = m("2:40"), m("2:55")
# bounds from true anchors: a line boarded no earlier than the anchor above it, no later than the anchor below
bounds = {}
for i, (name, t, true) in enumerate(SHEET):
    above = [m(x) for _, x, tr in SHEET[:i] if tr]
    below = [m(x) for _, x, tr in SHEET[i + 1:] if tr]
    early = max(above) if above else lo          # nobody boarded before 2:40 (driver at the door)
    late = min(below) if below else m("3:20")
    if true:
        early = late = m(t)
    bounds[name] = (early, late)
    print(f"line {i + 1}: {name:13s} wrote {t}  -> really boarded between {early // 60}:{early % 60:02d} and {late // 60}:{late % 60:02d}")
in_window = [n for n, (a, b) in bounds.items() if b <= hi and "driver" not in n]
naive = [n for n, t, tr in SHEET if lo <= m(t) < hi and not tr]
print("boarded while the bus was unattended (2:40-2:55):", in_window, "| trusting the written times:", naive)
assert in_window == ["Winston"] and naive == ["Norbert"]
