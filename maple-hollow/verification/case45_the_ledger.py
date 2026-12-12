"""Case 45 — The Ledger (TIMELINE, four leaves, ◆). Emil Hartzell's job book, Mon-Wed; Fairweather's stock register.
Rules on the page: Emil opened at 9 and wrote 'closed 6 p.m.' as the last line of every working day; entries are in
the order he wrote them. Death: after his last genuine entry and before he would have written 'closed'.
Finale thread (not part of this case): register lines '#212 ... blue tole tea tin ... not for sale' (Oct 28) and
'Oct. 30 — appraisal, Marsh, 14 Bellwether Ln.'"""
def m(t): h, mm = map(int, t.split(":")); h = h + 12 if h < 8 else h; return h * 60 + mm
BOOK = {   # day: entries in written order (time, text, item)
    "Mon": [("9:00", "opened", None), ("11:00", "handle resoldered", 209), ("4:00", "collected, paid", 209), ("6:00", "closed", None)],
    "Tue": [("9:00", "opened", None), ("10:30", "cleaned, regulated", 213), ("3:00", "collected, paid", 210),
            ("6:00", "closed", None), ("4:00", "collected, paid", 215)],
    "Wed": [("9:00", "opened", None), ("10:00", "collected, paid", 213), ("2:00", "collected, paid", 211)],
}
REGISTER = {209: "M. Gorski", 210: "P. Lindqvist", 211: "J. Thibodeau", 213: "R. Sheffield", 214: "E. Corcoran", 215: "H. Danforth"}
forged = []
for day, es in BOOK.items():
    closed = next((i for i, e in enumerate(es) if e[1] == "closed"), None)
    for i, (t, txt, item) in enumerate(es):
        after_close = closed is not None and i > closed
        out_of_order = i > 0 and m(t) < m(es[i - 1][0])
        if after_close or out_of_order: forged.append((day, t, item))
print("entries that can't be Emil's:", forged)
assert forged == [("Tue", "4:00", 215)]
last = BOOK["Wed"][-1]
print(f"last genuine entry: Wednesday {last[0]} p.m.; phone record: Emil called his sister 2:40-2:43 p.m.")
print("death window: Wednesday 2:43 p.m. to 6:00 p.m. (no 'closed' line)")
# where the buyers were on Wednesday afternoon (records)
WED = {"J. Thibodeau": "admitted to Carver Junction Hospital 2:30 p.m. for oral surgery, kept overnight",
       "H. Danforth": "parking ticket, Mill Street outside No. 9, 3:20 p.m.",
       "R. Sheffield": "on the 1:15 train to Boston (stamped ticket), home Friday",
       "M. Gorski": "running the church rummage table 1-6 (Rev. Hale)",
       "P. Lindqvist": "at the Copper Kettle counter 1:45-6:15 (Gus)",
       "E. Corcoran": "bridge at her house 2-6 with three guests; came for her sampler Thursday 10 a.m., no answer"}
for b, w in WED.items(): print(f"  {b:13s} {w}")
print("the forged line covers item", forged[0][2], "->", REGISTER[forged[0][2]], "— who was on Mill Street at 3:20 Wednesday")
print("trap: the last genuine visitor (2:00 p.m., #211 ->", REGISTER[211], ") was in hospital by 2:30, before Emil's 2:40 phone call")
