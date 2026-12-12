"""Case 41 — Dead Letter Office (WITNESS, four leaves, ◆). Five suspects, two statements each.
Rules on the page: exactly one person went through the back-room door after 4:30, and that person is the killer;
exactly two suspects are lying (Doreen, not a suspect); a liar's two statements are both false, a truthful suspect's both true;
the killer is one of the liars.
Finale thread (not part of this logic): Winnie's dead letter of Oct 29 — "I will speak to the seller myself on Thursday the 30th." """
import itertools
S = ["Opal", "Jasper", "Rosalind", "Walt", "Millie"]
WOMEN = {"Opal", "Rosalind", "Millie"}
ST = {
    "Opal":     [("It was Rosalind or Walt who went in.", lambda k, L: k in ("Rosalind", "Walt")),
                 ("It was a man who went in.",            lambda k, L: k not in WOMEN)],
    "Jasper":   [("I never went into the back room.",     lambda k, L: k != "Jasper"),
                 ("Rosalind never went in.",              lambda k, L: k != "Rosalind")],
    "Rosalind": [("Walt is lying.",                       lambda k, L: "Walt" in L),
                 ("Millie never went in.",                lambda k, L: k != "Millie")],
    "Walt":     [("Jasper went into the back room.",      lambda k, L: k == "Jasper"),
                 ("It was Rosalind or Millie.",           lambda k, L: k in ("Rosalind", "Millie"))],
    "Millie":   [("It was Opal or Walt.",                 lambda k, L: k in ("Opal", "Walt")),
                 ("Jasper never went in.",                lambda k, L: k != "Jasper")],
}
def holds(w, skip=None):
    k, L = w
    return all((all(f(k, L) for _, f in ST[s]) if s not in L else not any(f(k, L) for _, f in ST[s])) for s in S if s != skip)
worlds = [(k, L) for k in S for L in itertools.combinations(S, 2) if k in L]
sols = [w for w in worlds if holds(w)]
print(f"worlds: {len(worlds)}  solutions: {sols}")
assert sols == [("Opal", ("Opal", "Walt"))]
for d in S:
    print(f"  without {d:8s}'s statements -> {len([w for w in worlds if holds(w, d)])} solutions")
