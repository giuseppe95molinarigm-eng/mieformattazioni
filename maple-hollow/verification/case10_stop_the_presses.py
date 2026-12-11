"""Case 10 — Stop the Presses (TIMELINE).
The press started at 9:00, prints 20 copies a minute and stopped when Orville fell on the stop bar, at 1,340 copies.
It was also stopped by a jam from 9:30 to 9:38. True time of death: 9:00 + 1340/20 + 8 = 10:15.
Naive time (ignoring the jam): 10:07. For each suspect: could they stand in the pressroom at that minute?"""

def m(s):
    h, mi = map(int, s.split(":")); return h * 60 + mi

def hm(x):
    return "%d:%02d" % divmod(x, 60)

RUN_START, RATE, COUNT, JAM = m("9:00"), 20, 1340, m("9:38") - m("9:30")
TRUE = RUN_START + COUNT // RATE + JAM
NAIVE = RUN_START + COUNT // RATE
WALK = {"Copper Kettle": 2, "Town Hall": 3, "Depot": 6, "Lorna's house": 10, "Sunoco": 5, "Carver Jct newsstand": 25}
# confirmed (time, place) for each suspect — every source is a record or a non-suspect
REC = {
    "Vernon":    [("10:10", "Depot")],                                     # ticket punched as he boarded
    "Lorna":     [("10:05", "Copper Kettle"), ("10:20", "Lorna's house")], # receipt; phone exchange log
    "Mitch":     [("9:58", "Sunoco"), ("10:30", "Carver Jct newsstand")],  # pump receipt; newsstand log
    "Henrietta": [("10:08", "Town Hall")],                                 # Town Meeting minutes: rose to object
}


def could_be_there(recs, t):
    return all(abs(t - m(tt)) >= WALK[pl] for tt, pl in recs)


print("true time of death:", hm(TRUE), "| naive:", hm(NAIVE))
for label, t in (("true", TRUE), ("naive", NAIVE)):
    print(f"at {hm(t)} ({label}):", [p for p, r in REC.items() if could_be_there(r, t)])
assert [p for p, r in REC.items() if could_be_there(r, TRUE)] == ["Henrietta"]
