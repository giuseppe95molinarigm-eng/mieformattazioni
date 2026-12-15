"""The book plan, shared by every module: case list, parts, and the page every piece lands on.

Page map (8.5 x 11, ~284 pages):
  1–8 front matter · part divider (recto) + part intro (verso) · each case = 4 pages
  story (recto) | evidence (verso) + worksheet (recto) | notes (verso)
  223–232 Ask Mabel (five cases per page) · 233 Case Files Closed opener · 234–283 one solution per page
  (the finale's runs over to 284) · 285 epilogue · 286 blank (the printer's production code goes there)
"""

CASES = [  # (no, title, type, difficulty)
    (1, "Reading of the Will", "GRID", 1), (2, "Last Call at the Copper Kettle", "MAP", 1),
    (3, "A Slice of Spite", "GRID", 1), (4, "The Book Club Will Now Come to Order", "WITNESS", 1),
    (5, "The Rare Book Room", "TIMELINE", 1), (6, "Death on the Covered Bridge", "MAP", 1),
    (7, "The Doctor Is In", "GRID", 1), (8, "Scarecrow Row", "ALIBI", 1),
    (9, "Hayride to Nowhere", "MAP", 1), (10, "Stop the Presses", "TIMELINE", 1),
    (11, "The Card Catalog", "GRID", 2), (12, "Turkey Trot", "TIMELINE", 2),
    (13, "First Snow", "MAP", 2), (14, "Overdue Notice", "TIMELINE", 2),
    (15, "Shanty Town", "MAP", 2), (16, "All Is Calm", "GRID", 2),
    (17, "The Plow Route", "TIMELINE", 2), (18, "Room Six, Do Not Disturb", "ALIBI", 2),
    (19, "Secret Santa", "GRID", 2), (20, "Carolers at the Door", "ALIBI", 2),
    (21, "Midnight at Town Hall", "MAP", 2), (22, "The Attic at Bellwether Lane", "WITNESS", 2),
    (23, "Sweeping Accusations", "GRID", 2), (24, "Frozen Assets", "ALIBI", 2),
    (25, "Six More Weeks", "WITNESS", 2), (26, "The Garden Club Map", "MAP", 3),
    (27, "Mud Season", "TIMELINE", 3), (28, "Point of Order", "GRID", 3),
    (29, "The Bus to Carver Junction", "ALIBI", 3), (30, "Forty Clocks", "TIMELINE", 3),
    (31, "April Fools", "WITNESS", 3), (32, "The Golden Egg", "MAP", 3),
    (33, "From the Archives", "EVIDENCE", 3), (34, "The Last Boil", "TIMELINE", 3),
    (35, "The Seed Swap", "GRID", 3), (36, "Rummage Sale", "ALIBI", 3),
    (37, "Opening Day", "MAP", 3), (38, "Under the Black Light", "EVIDENCE", 4),
    (39, "Fourth of July", "TIMELINE", 4), (40, "The Regatta", "MAP", 4),
    (41, "Dead Letter Office", "WITNESS", 4), (42, "The County Fair", "GRID", 4),
    (43, "Camp Pinecrest Reunion", "ALIBI", 4), (44, "The Strawberry Social", "WITNESS", 4),
    (45, "The Ledger", "TIMELINE", 4), (46, "Heat Wave", "MAP", 4),
    (47, "The Old Mill Claim", "ALIBI", 4), (48, "Lights Out at the Drive-In", "TIMELINE", 4),
    (49, "The Founders’ Day Gala", "GRID", 4), (50, "Things That Don’t Add Up", "EVIDENCE", 5),
]
PARTS = [(1, "One", "The Leaves Fall", "Autumn", 1, 12, 9), (2, "Two", "Snowbound", "Winter", 13, 25, 59),
         (3, "Three", "Mud &amp; Maple", "Sugaring Season", 26, 37, 113), (4, "Four", "Lakeside", "Summer", 38, 49, 163),
         (5, "Five", "The Finale", "One Year Later", 50, 50, 213)]
ASK_MABEL, SOLUTIONS = 223, 234
SOLUTIONS_OPENER = 233


def story_page(n):
    for _, _, _, _, a, b, divider in PARTS:
        if a <= n <= b:
            return divider + 2 + 4 * (n - a)
    raise ValueError(n)


def sol_page(n):
    return SOLUTIONS + n - 1


def hint_page(n):
    return ASK_MABEL + (n - 1) // 5


def case_meta(n):
    return next(c for c in CASES if c[0] == n)


def part_of(n):
    return next(p for p in PARTS if p[4] <= n <= p[5])


# never two cases of the same type in a row
for (a, _, ta, _), (b, _, tb, _) in zip(CASES, CASES[1:]):
    assert ta != tb, f"cases {a} and {b} share the type {ta}"
assert sol_page(50) == 283 and hint_page(50) == 232
