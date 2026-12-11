"""Case 8 — Scarecrow Row (ALIBI).
Window: Thaddeus alive at 2:00, already inside scarecrow #4 at 2:40 (both from Teddy's photos, corrected).
Hiding him took at least 20 unbroken unobserved minutes. Teddy's camera runs 10 minutes fast
(photo of the Town Hall clock: stamp 2:10, clock 2:00); every other record is right.
For each contestant: longest unconfirmed stretch inside the window, with photo times corrected and naively."""

def m(s):
    h, mi = map(int, s.split(":")); return h * 60 + mi

FAST = 10
START, END, NEED = m("2:00"), m("2:40"), 20
# each record: (kind, start, end) — photos are instants with camera time
RECORDS = {
    "Ida":        [("hayride", "2:00", "2:20"), ("photo", "2:35", None), ("raffle", "2:34", "2:34")],
    "Walter":     [("weigh-in", "2:05", "2:05"), ("face paint", "2:15", "2:30"), ("photo", "2:48", None)],
    "Rosie":      [("pie tent", "2:02", "2:02"), ("raffle", "2:12", "2:12"), ("hayride", "2:30", "2:50")],
    "Clarabelle": [("raffle", "2:01", "2:01"), ("photo", "2:22", None), ("pie tent", "2:33", "2:33")],
    "Hiram":      [("band", "2:00", "2:15"), ("photo", "2:44", None)],
}


def longest_gap(recs, correct):
    spans = []
    for kind, a, b in recs:
        if kind == "photo":
            t = m(a) - (FAST if correct else 0); spans.append((t, t))
        else:
            spans.append((m(a), m(b)))
    spans = sorted((max(a, START), min(b, END)) for a, b in spans if b >= START and a <= END)
    best, cur = 0, START
    for a, b in spans:
        best = max(best, a - cur); cur = max(cur, b)
    return max(best, END - cur)


for label, corr in (("corrected", True), ("naive (camera time taken at face value)", False)):
    print(label)
    for p, r in RECORDS.items():
        g = longest_gap(r, corr)
        print(f"  {p:11s} longest unconfirmed stretch: {g:2d} min {'<-- could have done it' if g >= NEED else ''}")
real = [p for p, r in RECORDS.items() if longest_gap(r, True) >= NEED]
naive = [p for p, r in RECORDS.items() if longest_gap(r, False) >= NEED]
assert real == ["Clarabelle"], real
print("killer:", real[0], "| naive reading would accuse:", naive)
