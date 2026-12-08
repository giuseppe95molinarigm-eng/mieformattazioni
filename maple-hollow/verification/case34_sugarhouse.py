"""Case 34 - The Last Boil: exhaustive check of the timeline.

Every visitor's arrival minute (7:00-10:20) and stay (10-15 min, per Fact 5)
is enumerated. A world survives if it satisfies every fact on the case page.
We then ask, over ALL surviving worlds:
  * Is the order of arrivals always the same?
  * Who could have been with Amos after his last proven sign of life?
The check is run twice: with the correct reading of the boil log
(wall clock 15 min slow) and with the naive reading, to show the trap works.
"""


def hm(s):
    h, m = map(int, s.split(":"))
    return h * 60 + m


def fmt(t):
    return f"{t // 60}:{t % 60:02d}"


VISITORS = ["Hollis Grange", "June Tuttle", "Lorraine Vickery", "Pete Szymanski", "Ada Moreau"]

# --- Facts from the page -------------------------------------------------
WALL_CLOCK_READING_AT_1020 = hm("10:05")         # Fact 1 (Benny's watch: 10:20)
OFFSET = hm("10:20") - WALL_CLOCK_READING_AT_1020  # = 15 minutes slow
LOG = ["7:45", "8:05", "8:25", "8:45", "9:05", "9:25"]   # Fact 2, wall-clock times
SNOW_START, SNOW_END = hm("8:30"), hm("9:10")    # Fact 3 (library clock, correct)
FLICKER = hm("9:00")                              # Fact 4
STAY = range(10, 16)                              # Fact 5
DRAW_LEN = 2                                      # Fact 2: a draw takes two minutes
GUS_RECEIPT = hm("9:33")                          # Fact 10 (register clock correct)
KETTLE_TO_SUGARHOUSE = 10                         # Fact 6
PETE_HOME = hm("9:50")                            # Fact 9 (radio news chime)
SUGARHOUSE_TO_SZYMANSKI = 12                      # Fact 6
FOUND = hm("10:20")                               # Fact 1


def draws(correct):
    shift = OFFSET if correct else 0
    return [hm(x) + shift for x in LOG]


def saw_draw(a, e, D):
    # present for (any part of) a two-minute draw
    return any(a <= d + DRAW_LEN and d <= e for d in D)


def ok(v, a, e, D):
    if v == "Hollis Grange":      # Fact 7: saw a draw; no snow on the ground, coming or going
        return e < SNOW_START and saw_draw(a, e, D)
    if v == "June Tuttle":        # Fact 8: it started snowing while she was inside; saw no draw
        return a < SNOW_START < e and not saw_draw(a, e, D)
    if v == "Lorraine Vickery":   # Fact 9a: the lights flickered while she was inside
        return a < FLICKER < e
    if v == "Pete Szymanski":     # Fact 9b: snow had stopped before he arrived; saw no draw; home by 9:50
        return a >= SNOW_END and not saw_draw(a, e, D) and e + SUGARHOUSE_TO_SZYMANSKI <= PETE_HOME
    if v == "Ada Moreau":         # Fact 10: receipt at the Kettle 9:33, then drove straight up
        return a >= GUS_RECEIPT + KETTLE_TO_SUGARHOUSE
    raise ValueError(v)


def domains(correct):
    D = draws(correct)
    return {v: [(a, a + s) for a in range(hm("7:00"), FOUND) for s in STAY
                if a + s < FOUND and ok(v, a, a + s, D)] for v in VISITORS}


def feasible(order, dom, fixed=None):
    """Can the visitors arrive in this order with no overlaps (Fact 5)?
    Greedy earliest-finish is exact here: each step only needs the
    previous departure time. `fixed` pins one visitor to one interval."""
    prev_end = -1
    for v in order:
        cands = [fixed[1]] if fixed and fixed[0] == v else dom[v]
        ends = [e for a, e in cands if a > prev_end]
        if not ends:
            return False
        prev_end = min(ends)
    return True


def report(correct):
    from itertools import permutations
    D = draws(correct)
    dom = domains(correct)
    last_alive = max(D) + DRAW_LEN
    orders = [o for o in permutations(VISITORS) if feasible(o, dom)]
    suspects = set()
    for v in VISITORS:
        for iv in dom[v]:
            if iv[1] > last_alive and any(feasible(o, dom, (v, iv)) for o in orders):
                suspects.add(v)
                break
    label = "CORRECT reading (clock 15 min slow)" if correct else "NAIVE reading (log taken at face value)"
    print(f"== {label}")
    print(f"   true draw times: {', '.join(fmt(d) for d in D)}; Amos last seen alive at {fmt(max(D))}")
    print(f"   arrival orders consistent with all facts (of 120): {len(orders)}")
    for o in orders:
        print("     " + " -> ".join(o))
    print(f"   visitors who could be with Amos after the last draw ended ({fmt(last_alive)}): {sorted(suspects)}")
    return orders, suspects, dom


if __name__ == "__main__":
    print(f"Wall clock offset: {OFFSET} minutes slow\n")
    o1, s1, dom = report(True)
    print()
    o2, s2, _ = report(False)
    # per-visitor windows in the correct reading
    print("\nWindows (correct reading) - earliest arrival / latest departure per visitor:")
    lo, hi = {}, {}
    for v in VISITORS:
        good = [iv for iv in dom[v] if any(feasible(o, dom, (v, iv)) for o in o1)]
        lo[v] = min(a for a, e in good); hi[v] = max(e for a, e in good)
    for v in VISITORS:
        print(f"   {v:17s} arrives no earlier than {fmt(lo[v])}, leaves no later than {fmt(hi[v])}")
    assert len(o1) == 1 and s1 == {"Ada Moreau"}, "puzzle not unique!"
    print("\nUNIQUE: one order, one possible killer.")
