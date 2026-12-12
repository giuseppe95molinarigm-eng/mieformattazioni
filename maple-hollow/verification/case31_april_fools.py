"""Case 31 — April Fools (WITNESS, three stars). Four pranksters, four pranks, one each. Whoever rigged the bucket
over the door killed Mr. Pettibone (the bucket was swapped for an iron kettle). Club rule: on April Fools' Day each
member tells exactly ONE fib in three statements. The killer, covering up, told TWO."""
import itertools
P = ["Rex", "Della", "Hobart", "Minnie"]
PR = ["bucket", "salt", "snake", "coins"]
S = {
    "Rex":    [lambda w: w["Della"] == "salt", lambda w: w["Rex"] == "salt", lambda w: w["Hobart"] != "coins"],
    "Della":  [lambda w: w["Rex"] != "snake", lambda w: w["Hobart"] == "coins", lambda w: w["Rex"] != "coins"],
    "Hobart": [lambda w: w["Hobart"] != "coins", lambda w: w["Minnie"] == "snake", lambda w: w["Della"] != "snake"],
    "Minnie": [lambda w: w["Minnie"] != "bucket", lambda w: w["Della"] == "snake", lambda w: w["Rex"] != "bucket"],
}
sols = []
for perm in itertools.permutations(PR):
    w = dict(zip(P, perm)); k = next(p for p in P if w[p] == "bucket")
    if all(sum(not f(w) for f in S[p]) == (2 if p == k else 1) for p in P):
        sols.append(w)
print("solutions:", sols)
for k in P:
    n = sum(1 for perm in itertools.permutations(PR) for w in [dict(zip(P, perm))]
            if w[k] == "bucket" and all(sum(not f(w) for f in S[p]) == (2 if p == k else 1) for p in P))
    print(f"  worlds with {k} on the bucket that fit the rule: {n}")
assert len(sols) == 1 and sols[0]["Minnie"] == "bucket"
