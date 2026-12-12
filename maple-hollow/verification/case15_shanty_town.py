"""Case 15 — Shanty Town (MAP, two stars). The ice is a grid of 6 columns (A-F) x 5 rows (1-5).
Each shanty has one window that sees every square in a straight line until the edge or another shanty.
Flagged squares are thin ice: nobody can step on them (but you can see across them).
Every occupant swears they saw nobody; the innocent are telling the truth. So the killer walked from their own
door to the square behind No. 4's stovepipe (and back) through squares no OTHER window could see."""
from collections import deque
COLS, ROWS = 6, 5
DIRS = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
SHANTIES = {  # no: (col, row, window, door)
    1: (0, 0, "E", "S"), 2: (3, 0, "S", "E"), 3: (5, 1, "S", "W"),
    4: (2, 2, None, "N"), 5: (0, 4, "E", "N"), 6: (5, 4, "N", "W")}
PIPE = (3, 2)                      # the square behind No. 4, where the stovepipe comes down
THIN = {(1, 2), (4, 2), (2, 4)}
OCC = {1: "Gil", 2: "Norma", 3: "Roscoe", 5: "Avery", 6: "Junie"}
shanty_at = {(c, r): n for n, (c, r, _, _) in SHANTIES.items()}

def seen_by(n):
    c, r, w, _ = SHANTIES[n]
    out = set()
    if not w:
        return out
    dx, dy = DIRS[w]; x, y = c + dx, r + dy
    while 0 <= x < COLS and 0 <= y < ROWS and (x, y) not in shanty_at:
        out.add((x, y)); x += dx; y += dy
    return out

def reach(k):
    blocked = set().union(*(seen_by(n) for n in SHANTIES if n != k)) | THIN | set(shanty_at)
    c, r, _, d = SHANTIES[k]; start = (c + DIRS[d][0], r + DIRS[d][1])
    if start in blocked:
        return None
    prev, q = {start: None}, deque([start])
    while q:
        cur = q.popleft()
        if cur == PIPE:
            path = []
            while cur:
                path.append(cur); cur = prev[cur]
            return path[::-1]
        for dx, dy in DIRS.values():
            nx = (cur[0] + dx, cur[1] + dy)
            if 0 <= nx[0] < COLS and 0 <= nx[1] < ROWS and nx not in blocked and nx not in prev:
                prev[nx] = cur; q.append(nx)
    return None

name = lambda s: "ABCDEF"[s[0]] + str(s[1] + 1)
for n in SHANTIES:
    print(f"window of No. {n} sees:", " ".join(sorted(name(s) for s in seen_by(n))) or "(no window)")
ok = {}
for k in OCC:
    p = reach(k)
    print(f"  No. {k} ({OCC[k]}):", " -> ".join(map(name, p)) if p else "cannot reach the stovepipe unseen")
    if p:
        ok[k] = p
print("could have done it:", [OCC[k] for k in ok])
