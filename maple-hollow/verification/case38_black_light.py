"""Case 38 — Under the Black Light (EVIDENCE, four leaves, ◆). Three independent filters, each from a different record.
F1 the UV re-test identifies the swapped item (glow on the sheet itself, pre-1950, dark at 6 p.m.).
F2 the fake is on Crandall Bond: only holders of the office-cupboard key could have it.
F3 the swap needs about six minutes alone in the gallery (eight screws per frame), after the 6:15 dark test.
Finale thread (not part of this case's answer): the 1789 Charter, from Fairweather Antiques, glowed at 6:05 AND at 9:15."""
ITEMS = {  # item: (year, 6 p.m. result, 9:15 result, where the 9:15 glow is)
    "1789 Charter":        (1789, "glows", "glows", "sheet"),
    "1823 mill deed":      (1823, "dark",  "dark",  None),
    "1862 letter":         (1862, "dark",  "glows", "sheet"),
    "1931 flood photo":    (1931, "dark",  "dark",  None),
    "1956 meeting poster": (1956, "glows", "glows", "sheet"),
    "1841 survey map":     (1841, "dark",  "glows", "hinge tape on the back only"),
}
swapped = [i for i, (y, a, b, w) in ITEMS.items() if y < 1950 and a == "dark" and b == "glows" and w == "sheet"]
naive = [i for i, (y, a, b, w) in ITEMS.items() if y < 1950 and a == "dark" and b == "glows"]
assert swapped == ["1862 letter"], swapped
print("swapped tonight:", swapped, "| counting tape glow too:", naive)
# Gallery: keypad logs entries only; leaving is free. Quill out of the gallery 6:35-7:26 (dinner) and from 8:00 (phone in office).
def m(t): h, mm = map(int, t.split(":")); return h * 60 + mm
quill_out = [(m("6:35"), m("7:26")), (m("8:00"), m("8:45"))]
# suspect: (entered, last moment they can still be in the gallery, from another record)
SUSPECTS = {
    "Lyle":    ("6:52", "6:53"),   # Haskell Hardware receipt 6:58, five minutes' walk
    "Junie":   ("7:31", "7:50"),   # print-shop receipt 7:58, eight minutes' walk
    "Harriet": ("8:12", "8:20"),   # alone until Penrose walked in at 8:20 (in the gallery until 8:31, when she looked into the office)
    "Penrose": ("8:31", "8:45"),   # in at 8:20 with Harriet there; alone once she left at 8:31, if he stayed
    "Ada":     (None, None),       # no keypad code; never entered
}
CUPBOARD = {"Quill", "Harriet", "Lyle", "Junie"}
need = 6
for s, (a, b) in SUSPECTS.items():
    alone = 0
    if a:
        lo, hi = m(a), m(b)
        alone = max(max(0, min(hi, q1) - max(lo, q0)) for q0, q1 in quill_out)
    print(f"  {s:8s} alone in gallery: {alone:2d} min  paper: {'yes' if s in CUPBOARD else 'no '}  ->",
          "CAN" if alone >= need and s in CUPBOARD else "no")
culprit = [s for s, (a, b) in SUSPECTS.items() if a and s in CUPBOARD and
           max(max(0, min(m(b), q1) - max(m(a), q0)) for q0, q1 in quill_out) >= need]
assert culprit == ["Harriet"], culprit
print("culprit:", culprit)
print("trap: thinking the survey map was swapped points at its lender, Penrose, who was alone from 8:20 — but he had no Crandall Bond.")
