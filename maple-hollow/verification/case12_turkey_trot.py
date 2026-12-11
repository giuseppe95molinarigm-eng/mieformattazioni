"""Case 12 — Turkey Trot (TIMELINE, two stars). Three equal miles; a runner who doesn't stop runs every mile in the
same time as their first (to the minute). The Mile 2 mat was dead 8:20–8:30, so three runners have no Mile 2 read.
Hiding the body behind the water tent (between Mile 1 and Mile 2) took at least 4 minutes.
For each runner: minutes between Mile 1 and the finish beyond 2 x (first mile), minus any recorded stop."""

def m(s):
    h, mi = map(int, s.split(":")); return h * 60 + mi

CHIP = {  # start mat, Mile 1, Mile 2 (None = mat dead), finish
    "Doug":       ("8:00", "8:08", "8:16", "8:24"),
    "Penny":      ("8:01", "8:10", "8:19", "8:28"),
    "Ike":        ("8:01", "8:11", None,   "8:36"),
    "Marguerite": ("8:02", "8:12", None,   "8:37"),
    "Carlos":     ("8:02", "8:13", None,   "8:35"),
    "Rhoda":      ("8:03", "8:17", "8:31", "8:45"),
}
RECORDED_STOPS = {"Ike": 5}          # first-aid tent log, 8:25–8:30 (blister)
OUTAGE = (m("8:20"), m("8:30"))
NEED = 4

suspects = []
for p, (s, a, b, f) in CHIP.items():
    pace = m(a) - m(s)
    if b is not None:
        assert not OUTAGE[0] <= m(b) < OUTAGE[1]
        mile2 = m(b) - m(a) - pace                      # extra minutes in the water-station mile
        mile3 = m(f) - m(b) - pace
        extra_mid, extra_total = mile2, mile2 + mile3
    else:
        extra_total = m(f) - m(a) - 2 * pace
        extra_mid = extra_total                          # could all have been spent at the water tent
    unexplained = extra_total - RECORDED_STOPS.get(p, 0)
    could = min(extra_mid, unexplained) >= NEED
    print(f"  {p:11s} pace {pace:2d}  extra after Mile 1: {extra_total}  recorded stop: {RECORDED_STOPS.get(p, 0)}"
          f"  unexplained: {unexplained}  {'<-- could have done it' if could else ''}")
    if could:
        suspects.append(p)
naive = [p for p, (s, a, b, f) in CHIP.items() if m(f) - m(a) - 2 * (m(a) - m(s)) >= NEED]
print("killer:", suspects, "| ignoring the first-aid log:", naive)
assert suspects == ["Marguerite"]
