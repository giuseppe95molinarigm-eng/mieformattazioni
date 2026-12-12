"""Case 43 — Camp Pinecrest Reunion (ALIBI, four leaves). Six suspects, window 9:30-10:15, five-minute slices.
Getting to the dock, killing Duncan and getting back takes at least 15 minutes, so the killer is the suspect left
uncleared for three consecutive slices or more.
Rules on the page:
  * a record or a non-suspect clears whoever it places away from the dock, for the time it covers;
  * a suspect's word clears another suspect only when BOTH tell the same story AND the other one is already
    cleared for that same time some other way — every chain has to end in a record."""
def m(t): h, mm = map(int, t.split(":")); return h * 60 + mm
SL = list(range(m("9:30"), m("10:15"), 5))                 # slice starts 9:30 ... 10:10
S = ["Annabelle", "Buddy", "Cassie", "Franklin", "Georgie", "Imogen"]
def span(a, b): return {t for t in SL if m(a) <= t < m(b)}
FIRE = span("10:05", "10:15")                             # Teddy's 10:05 photo + Gus: nobody left the fire after
RECORDS = {
    "Imogen":    span("9:30", "10:15"),                   # Lem: never left the lodge
    "Franklin":  span("9:45", "10:15"),                   # Lem: came into the kitchen at 9:45, stayed
    "Cassie":    span("9:30", "9:55") | FIRE,             # Rosa: counting T-shirts in the camp store until 9:55
    "Annabelle": span("9:45", "10:15"),                   # Pastor Wick: from the shore-path bench at 9:45 to the fire at 10:05
    "Georgie":   span("9:45", "10:15"),                   #   (with Annabelle)
    "Buddy":     FIRE,
}
STORIES = [   # (teller, about, from, to, does the other one tell the same story?)
    ("Franklin",  "Cassie",   "9:30", "9:45", True),     # in the store doorway, talking to Cassie
    ("Annabelle", "Franklin", "9:30", "9:45", True),     # on the store steps with Franklin
    ("Georgie",   "Imogen",   "9:30", "9:45", True),     # at the photo boards in the lodge dining room
    ("Buddy",     "Imogen",   "9:30", "9:55", False),    # Imogen: "I never saw Buddy until the fire."
    ("Buddy",     "Cassie",   "9:55", "10:05", True),    # walked down from the store to the fire together
]
def clear(trust_one_sided=False, use_stories=True):
    c = {s: set(RECORDS[s]) for s in S}
    changed = use_stories
    while changed:
        changed = False
        for a, b, f, t, both in STORIES:
            if not both and not trust_one_sided: continue
            pairs = [(a, b), (b, a)] if both else [(a, b)]
            for x, y in pairs:
                gain = span(f, t) & (c[y] if not (trust_one_sided and not both) else span(f, t))
                if not gain <= c[x]: c[x] |= gain; changed = True
    return c
def longest_gap(cs):
    best = run = 0
    for t in SL:
        run = 0 if t in cs else run + 1; best = max(best, run)
    return best * 5
for label, kw in (("the rules", {}), ("trap: believing Buddy's one-sided story", {"trust_one_sided": True}),
                  ("trap: records only, no stories", {"use_stories": False})):
    c = clear(**kw)
    print(label + ":", ", ".join(f"{s} {longest_gap(c[s])}" for s in S), "(longest uncleared minutes)")
c = clear()
killer = [s for s in S if longest_gap(c[s]) >= 15]
print("killer:", killer)
assert killer == ["Buddy"], killer
