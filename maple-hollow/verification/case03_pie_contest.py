"""Case 3 - A Slice of Spite: brute-force uniqueness check for the logic grid.

Enumerates every assignment of pie, table and apron to the four bakers
(4! x 4! x 4! = 13,824 worlds) and keeps those consistent with the clues.
Then re-runs with each clue removed, to show which clues are load-bearing.
"""
from itertools import permutations

BAKERS = ["Opal Greenleaf", "Harriet Boone", "Delia Marchetti", "Wendell Sykes"]
PIES = ["apple crumb", "pumpkin", "maple pecan", "blueberry"]
TABLES = [1, 2, 3, 4]
APRONS = ["red", "blue", "yellow", "green"]
O, H, D, W = BAKERS


def clues(pie, table, apron):
    who_pie = {v: k for k, v in pie.items()}
    who_apron = {v: k for k, v in apron.items()}
    t = table
    return {
        1: t[who_pie["pumpkin"]] % 2 == 1 and t[who_pie["pumpkin"]] != 1,
        2: t[who_pie["blueberry"]] == 4,
        3: t[O] == t[W] + 1,
        4: apron[O] == "green",
        5: t[who_apron["yellow"]] == 4,
        6: t[who_apron["blue"]] % 2 == 0,
        7: abs(t[H] - t[O]) != 1,
        8: pie[W] != "maple pecan",
    }


def solve(skip=None):
    sols = []
    for p in permutations(PIES):
        pie = dict(zip(BAKERS, p))
        for tp in permutations(TABLES):
            table = dict(zip(BAKERS, tp))
            for a in permutations(APRONS):
                apron = dict(zip(BAKERS, a))
                c = clues(pie, table, apron)
                if all(v for k, v in c.items() if k != skip):
                    sols.append((pie, table, apron))
    return sols


if __name__ == "__main__":
    sols = solve()
    print(f"Solutions with all 8 clues: {len(sols)}")
    for pie, table, apron in sols:
        for b in sorted(BAKERS, key=lambda x: table[x]):
            print(f"  Table {table[b]}: {b:16s} {pie[b]:12s} {apron[b]} apron")
        red = [b for b in BAKERS if apron[b] == "red"][0]
        print(f"  -> Baker in the red apron: {red}")
    print()
    for k in range(1, 9):
        n = len(solve(skip=k))
        print(f"Without clue {k}: {n} solution(s){'  (clue is necessary)' if n > 1 else '  (redundant)'}")
