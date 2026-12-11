"""Case 4 — The Book Club Will Now Come to Order (WITNESS).
Facts: exactly one of the four went up the mezzanine stairs during the break (that person is the killer);
exactly two of the four statements are false. Check every (who went up) x (which statements are true)."""
import itertools

P = ["Hester", "Ivan", "Josephine", "Kenneth"]


def statements(up):
    down = lambda x: x != up
    hester = down("Hester") and down("Kenneth")          # "I was downstairs the whole break, and so was Kenneth."
    ivan = hester                                        # "Everything Hester just said is true."
    josephine = up == "Ivan"                             # "Ivan went up the stairs."
    kenneth = down("Kenneth") and down("Josephine")      # "I never left the ground floor, and neither did Josephine."
    return {"Hester": hester, "Ivan": ivan, "Josephine": josephine, "Kenneth": kenneth}


sols = []
for up in P:
    st = statements(up)
    liars = [p for p in P if not st[p]]
    print(f"if {up:9s} went up: false statements = {liars}")
    if len(liars) == 2:
        sols.append((up, liars))
print("solutions:", sols)
assert len(sols) == 1 and sols[0][0] in sols[0][1], "the killer must be among the liars"

# robustness: without the 'exactly two are false' fact the case would not close
alts = [up for up in P if 1 <= sum(not v for v in statements(up).values()) <= 4]
print("without the count of liars, possible climbers:", alts)
