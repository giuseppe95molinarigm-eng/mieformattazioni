"""Tiny brute-force helper for logic-grid cases: enumerate every world, keep the ones that satisfy
all clues, and check that each clue is necessary (dropping it lets a second world in)."""
import itertools


def worlds(people, cats):
    """cats: {name: values}. Each world maps person -> {cat: value}, every category a bijection."""
    names = list(cats)
    for perms in itertools.product(*(itertools.permutations(cats[c]) for c in names)):
        yield {p: {c: perms[i][k] for i, c in enumerate(names)} for k, p in enumerate(people)}


def check(people, cats, clues, show=None):
    all_w = list(worlds(people, cats))
    sols = [w for w in all_w if all(f(w) for _, f in clues)]
    print(f"worlds: {len(all_w)}  solutions: {len(sols)}")
    for w in sols:
        for p in people:
            print(f"  {p:10s} " + "  ".join(f"{c}={w[p][c]}" for c in cats))
    print("necessity of each clue (solutions without it):")
    for i, (label, _) in enumerate(clues):
        rest = [f for j, (_, f) in enumerate(clues) if j != i]
        n = sum(1 for w in all_w if all(f(w) for f in rest))
        print(f"  without {label:4s} -> {n} solutions{'' if n > 1 else '   <-- REDUNDANT'}")
    return sols


def who(w, cat, val):
    return next(p for p, d in w.items() if d[cat] == val)


def tighten(people, cats, clues, pool, max_add=6):
    """Greedy helper used while WRITING a case (not needed to verify it): add the pool clue that cuts
    the solution count most until one world is left, then drop clues that became redundant."""
    all_w = list(worlds(people, cats))
    chosen = list(clues)
    count = lambda cl: sum(1 for w in all_w if all(f(w) for _, f in cl))
    while count(chosen) > 1 and max_add:
        best = min(pool, key=lambda c: count(chosen + [c]))
        chosen.append(best); pool = [c for c in pool if c is not best]; max_add -= 1
        print("  add", best[0], "->", count(chosen))
    changed = True
    while changed:
        changed = False
        for c in list(chosen):
            rest = [x for x in chosen if x is not c]
            if count(rest) == 1:
                chosen = rest; changed = True; print("  drop", c[0]); break
    return chosen
