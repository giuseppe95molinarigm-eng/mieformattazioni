"""Case 14 — Overdue Notice (TIMELINE, two stars, ◆). Fines are 5 cents for every day the library is OPEN after
the due date; it is closed Sundays and Thanksgiving (Nov 27). The book drop was frozen shut, so a returned book
means its borrower handed it over in person, on the date its fine implies, at the place stamped.
Murder: Tuesday Dec 9, noon-4 p.m., on the Green. Dec 1 is a Monday."""
import datetime as dt
D = lambda m, d: dt.date(2025, m, d)          # any year with Dec 1 on a Monday
closed = lambda d: d.weekday() == 6 or d == D(11, 27)

def returned(due, cents, skip_closed=True):
    d, n = due, cents // 5
    while n:
        d += dt.timedelta(1)
        if not (skip_closed and closed(d)):
            n -= 1
    return d

LIST = {  # borrower: (due, fine in cents, where, claimed away (from, to), backed by a record?)
    "Fran":  (D(11, 24), 40, "desk", (D(12, 5), D(12, 12)), True),   # bus tickets
    "Walt":  (D(11, 29), 30, "desk", (D(12, 8), D(12, 12)), True),   # camp register
    "Celia": (D(12, 1), 40, "desk", (D(12, 6), D(12, 9)), True),     # hospital record
    "Leon":  (D(11, 28), 45, "bookmobile at the Green", (D(12, 8), D(12, 10)), False),
}
murder = D(12, 9)
for skip in (True, False):
    print("counting", "open days only" if skip else "every day (the trap)")
    broken = []
    for p, (due, c, where, (a, b), rec) in LIST.items():
        r = returned(due, c, skip)
        bad = a <= r <= b
        print(f"  {p:6s} returned {r:%a %b %d} at {where:24s} claimed away {a:%b %d}-{b:%b %d}"
              f"{'  <-- story broken' if bad else ''}{'  (library closed that day!)' if closed(r) else ''}")
        if bad:
            broken.append(p)
    print("  broken alibis:", broken)
    if skip:
        assert broken == ["Leon"] and returned(*LIST["Leon"][:2]) == murder
print("Only Leon is placed on the Green on Dec 9; Fran, Walt and Celia are away on records that cannot lie.")
print("Finale thread (◆): the binder's old sheet shows card 0417 had Poisonous Plants of the Northern Garden, Oct 20 - Nov 3.")
