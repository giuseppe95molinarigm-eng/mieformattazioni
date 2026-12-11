"""Build the sample-interior proof: HTML -> PDF (8.5 x 11 in) with Playwright/Chromium.

    python3 layout/build.py

Page numbers are the REAL ones the pages will have in the finished book (see PLAN below), so the
proof is an excerpt: front matter, Part One opener, Cases 3, 18 and 34, an "Ask Mabel" page and
three solutions. The build fails if:
  * any page's content runs into the footer,
  * a case does not follow the 4-page rhythm  story (recto) | evidence (verso) + worksheet (recto) | notes (verso),
    i.e. if a worksheet does not face its evidence.
"""
import json
import pathlib
import subprocess
import sys
from parts import (ICONS, LEAF_PATH, leaves, case_header, cont_header, folio, logic_grid, timeline_svg,
                   sprig, brush, sprig_pair)
from figures import harvest_hall, inn_plan, sugarhouse_map, town_map

HERE = pathlib.Path(__file__).parent
OUT_HTML = HERE / "samples.html"
OUT_PDF = HERE.parent / "samples" / "Tamsin_Falls_Sample_Cases.pdf"

# ------------------------------------------------------------------ book plan (shared with the contents page)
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
ASK_MABEL, SOLUTIONS = 223, 235


def story_page(n):
    for _, _, _, _, a, b, divider in PARTS:
        if a <= n <= b:
            return divider + 2 + 4 * (n - a)
    raise ValueError(n)


SOL_PAGE = {3: 237, 18: 252, 34: 268}
# consecutive-type rule (never two cases of the same type in a row)
for (a, _, ta, _), (b, _, tb, _) in zip(CASES, CASES[1:]):
    assert ta != tb, f"cases {a} and {b} share the type {ta}"

pages, roles = [], []


def page(body, n, folio_text, role=None):
    verso = (n % 2 == 0)
    body = body.replace('<div class="question">',
                        f'<div class="question"><div class="q-label">{sprig_pair("The Question")}</div>')
    body = body.replace('<div class="sol-head"><span class="n">', '<div class="sol-head"><span class="n plaque">')
    pages.append(f'<section class="page{" verso" if verso else ""}" data-n="{n}">{body}{folio(n, folio_text) if folio_text else ""}</section>')
    if role:
        roles.append((role[0], role[1], n))


def notes_page(case_no, n):
    page(cont_header(case_no, dict((c[0], c[1]) for c in CASES)[case_no], "Case notes") +
         '<div class="notes" style="height:7.6in"></div>'
         f'<p class="small" style="text-align:center;margin-top:8pt"><b>Stuck?</b> Ask Mabel, page {ASK_MABEL} · '
         f'<b>Solution:</b> page {SOL_PAGE[case_no]}</p>', n, f"Case {case_no} · Notes", (case_no, "notes"))


def big_leaf():
    return f'<svg class="big-leaf" viewBox="0 0 24 24"><path d="{LEAF_PATH}" fill="#1c1a19"/></svg>'


# ================================================================== FRONT MATTER
page(f"""
<div class="title-page">
  <div class="banner plaque">A Tamsin Falls Casebook · Book One</div>
  <div class="murder">Murder</div>
  {sprig_pair("in", "sprig-line in")}
  <div class="town">Tamsin Falls</div>
  {brush(cls="brush title-brush")}
  <div class="sub-plaque plaque"><span class="fifty">50</span><span class="words">Cozy Murder Mystery<br>Logic Puzzles</span></div>
  <div class="tagline">50 cases. One year.<br><b>One hidden killer.</b></div>
  <div class="series">[Author Name]</div>
</div>""", 1, "")

page("""
<div class="copyright">
<p><b>Murder in Tamsin Falls</b><br>50 Cozy Murder Mystery Logic Puzzles<br>A Tamsin Falls Casebook, Book One</p>
<p>Copyright © 2027 by [Author Name]. All rights reserved. No part of this book may be reproduced in any form without
written permission from the publisher, except for brief quotations in reviews.</p>
<p>This is a work of fiction. Tamsin Falls, its residents and its many, many murders are products of the author’s
imagination. Any resemblance to real people, places or casseroles is coincidental.</p>
<p>Every case in this book has been independently checked to have exactly one solution.</p>
<p>Published by [Publisher / imprint] · [City]<br>ISBN [paperback]<br>First edition</p>
<p>Interior set in Libre Baskerville, Playfair Display and Work Sans (SIL Open Font License) and Special Elite (Apache License 2.0).</p>
</div>""", 2, "")

# ---- contents
ICON_SMALL = {k: v for k, v in ICONS.items()}
toc_parts = []
for _, num, name, season, a, b, divider in PARTS:
    rows = []
    for no, title, typ, diff in CASES[a - 1:b]:
        lv = f'<span class="inline-leaves" style="white-space:nowrap">{leaves(min(diff, 4)) if diff <= 4 else leaves(4)}</span>'
        rows.append(f'<div><span class="n">{no}</span><span>{title}</span>{ICON_SMALL[typ]}<span class="pg">{story_page(no)}</span></div>')
    head = f'<div class="toc-part"><span>Part {num} · {name}</span><span>{season} · {"leaf " * 0}{leaves(min(b // 13 + 1, 4)) if False else ""}</span></div>'
    toc_parts.append(head + f'<div class="toc">{"".join(rows)}</div>')
page(f"""
<div class="cont-head"><span><b>Contents</b></span><span>&nbsp;</span></div>
<div class="toc" style="grid-template-columns:1fr 1fr;margin-bottom:6pt">
<div><span class="n"></span><span>Welcome to Tamsin Falls</span><span></span><span class="pg">4</span></div>
<div><span class="n"></span><span>How to Investigate</span><span></span><span class="pg">6</span></div>
<div><span class="n"></span><span>Who’s Who</span><span></span><span class="pg">5</span></div>
<div><span class="n"></span><span>Winnie’s Shoebox</span><span></span><span class="pg">7</span></div>
</div>
{''.join(toc_parts)}
<div class="toc" style="grid-template-columns:1fr 1fr;margin-top:8pt">
<div><span class="n"></span><span><b>Ask Mabel</b> — hints</span><span></span><span class="pg">{ASK_MABEL}</span></div>
<div><span class="n"></span><span><b>Case Files Closed</b> — solutions</span><span></span><span class="pg">{SOLUTIONS}</span></div>
</div>
""", 3, "Contents")

page(f"""
<div class="cont-head"><span><b>Welcome to Tamsin Falls</b></span><span>Pop. 2,317</span></div>
<p>Tamsin Falls sits in a fold of the northern hills where the Tamsin River tumbles over a ledge of granite, catches its
breath, and turns an old mill wheel. The town has one traffic light (which nobody obeys), one diner (which everybody visits), a weekly newspaper that
prints the police log on page one, and a sugarhouse that has been boiling sap every March since before the Revolution — or
so the Vickery family says.</p>
<p>Your great-aunt, Winifred “Winnie” Marsh, was town clerk here for forty-one years and wrote the Gazette’s Sunday
crossword for thirty. She died last Halloween in her armchair at 14 Bellwether Lane. Heart failure, said the certificate.</p>
<p>She left you her house, her disapproving orange cat, Ledger, and a shoebox of notes labeled, in her neat clerk’s hand,
<i>THINGS THAT DON’T ADD UP</i>. She also left you a habit — learned over twenty summers of doing her crosswords at her kitchen
table — of noticing what doesn’t fit.</p>
<figure style="margin-top:10pt">{town_map()}<figcaption>Tamsin Falls and its surroundings (not to scale)</figcaption></figure>
""", 4, "Welcome")

page("""
<div class="cont-head"><span><b>Who’s Who</b></span><span>The people you’ll keep running into</span></div>
<div class="suspects" style="font-size:9.8pt;gap:9pt 16pt">
<div><b>Chief Hazel Dunmore</b><br>Runs a three-person police department out of the Town Hall basement. Believes in
timetables, not hunches. Has eaten the same breakfast at Gus’s counter for eleven years and insists it means nothing.</div>
<div><b>Officer Benny Castellanos</b><br>Her deputy. Sets his watch by the WTFH time signal every evening — in Tamsin Falls,
those six radio pips are practically a sacrament. Writes everything down. <i>Benny’s notes are always true.</i></div>
<div><b>Mabel Thistlewood</b><br>Retired librarian, keeper of the town weather log, Winnie’s best friend for sixty years.
Grows the most dangerous garden in the county and finds that funny.</div>
<div><b>Gus Ferraro</b><br>Owner of the Copper Kettle. “A receipt is a promise.” Has strong opinions about raisins, and about
the Chief, which he keeps to himself.</div>
<div><b>Teddy Pruitt</b><br>Editor, reporter, photographer and delivery driver of the <i>Tamsin Falls Gazette</i>. Never off the
record. Has never once lost an argument with the mayor, by her own count.</div>
<div><b>Dr. Nathan Ashby</b><br>Town doctor and county medical examiner. Keeps a birding log timed to the minute. He signed
Winnie’s death certificate, and it bothers him more than he lets on.</div>
<div><b>Mayor Lorraine Vickery</b><br>Heir to the Vickery Sugarhouse and the Vickery wing of Town Hall. Polished, ambitious,
and very keen to see the Old Mill land “brought into the twenty-first century.”</div>
<div><b>Cornelius Fairweather</b><br>Antiques dealer and Historical Society treasurer. Tells unforgivable puns. Has been
feuding with Prudence Hale over a grandfather clock since 1994.</div>
<div><b>Det. Lt. Roy Kessler</b><br>State Police. Drives in from Carver Junction whenever a case gets “serious,” and thinks
amateurs belong in book clubs.</div>
<div><b>Ledger</b><br>Winnie’s orange tom, now yours. Disapproves of everyone equally. Will sit on whatever you are reading.</div>
<div style="grid-column:1/-1"><b>And you</b><br>The newcomer at 14 Bellwether Lane, with a shoebox of Winnie’s notes and her
knack for lists.</div>
</div>
""", 5, "Who’s Who")

page(f"""
<div class="cont-head"><span><b>Before You Begin</b></span><span>How to investigate</span></div>
<p>Every case in this book can be solved with the pages in front of you and a pencil. No chemistry degree, no trivia, no
guessing what the author had in mind. If a fact matters, someone in Tamsin Falls says it out loud — usually Dr. Ashby.
And every case has been checked to have exactly one solution.</p>
<h3 class="line">The house rules</h3>
<ol class="clues">
<li><b>Read the scene, then the Question.</b> The Question tells you exactly what a complete answer looks like.</li>
<li><b>Trust the record.</b> Receipts, logs, tickets, phone records, <i>Benny’s notes</i>, and the words of people who are
not suspects are true.</li>
<li><b>Don’t trust every clock.</b> When a clock or watch is wrong, the case always gives you a way to find out by how much.</li>
<li><b>Suspects may lie</b> — unless the case tells you which parts of their stories you can believe.</li>
<li><b>Turn the page once.</b> Each case opens with the scene. Turn the page and the evidence sits on the left, the worksheet
on the right — no flipping back and forth.</li>
<li><b>Stuck?</b> <i>Ask Mabel</i> (page {ASK_MABEL}) gives two gentle nudges per case. <b>Done?</b> <i>Case Files Closed</i>
(page {SOLUTIONS}) walks through every solution and shows why every other suspect is ruled out.</li>
</ol>
<h3 class="line">Reading the case headers</h3>
<div class="legend">
  <div>{ICONS['GRID']}<span><b>Logic Grid</b>Match people to things, places and times.</span></div>
  <div>{ICONS['TIMELINE']}<span><b>Timeline</b>Put events in order and pin down the minutes.</span></div>
  <div>{ICONS['ALIBI']}<span><b>Alibi</b>Who was confirmed where — and when?</span></div>
  <div>{ICONS['MAP']}<span><b>Map</b>Positions, paths and lines of sight.</span></div>
  <div>{ICONS['WITNESS']}<span><b>Witness</b>Some statements are true, some are not.</span></div>
  <div>{ICONS['EVIDENCE']}<span><b>Evidence</b>Follow a chain of objects and records.</span></div>
</div>
<table class="answer" style="margin-top:4pt"><tr><th>Difficulty</th><th>Roughly</th><th>Where</th></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(1)}</td><td>10 minutes</td><td>Autumn</td></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(2)}</td><td>20 minutes</td><td>Winter</td></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(3)}</td><td>30–40 minutes</td><td>Sugaring season</td></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(4)}</td><td>60 minutes or more</td><td>Summer &amp; the finale</td></tr></table>
""", 6, "How to investigate")

page("""
<div class="cont-head"><span><b>Winnie’s Shoebox</b></span><span>Things that don’t add up</span></div>
<p>Some details in these pages have nothing to do with the case at hand. Your great-aunt would have noticed them anyway.
When something strikes you as odd — a name, a date, an object that turns up twice — write it down here. When you reach
Case 50, you’ll be sent back to the cases where the important ones appeared. Readers who kept the shoebox will find
they have already done half the work.</p>
<table class="shoebox" style="margin-top:8pt"><tr><th>Case</th><th>What doesn’t add up?</th></tr>
""" + "<tr><td></td><td></td></tr>" * 19 + "</table>", 7, "Winnie’s Shoebox")

page("""<div style="height:100%;display:flex;align-items:center;justify-content:center">
<p style="font-family:var(--display);font-style:italic;font-size:16pt;text-align:center">For W. M.,<br>who noticed everything.</p></div>""",
     8, "")

page(f"""<div class="part-page"><div class="pn plaque">Part One</div><h2>The Leaves Fall</h2>
{brush(cls="brush part-brush")}{sprig_pair("Autumn · Cases 1–12", "sprig-line cases")}{big_leaf()}</div>""", 9, "")

page("""
<div class="cont-head"><span><b>Autumn in Tamsin Falls</b></span><span>Part One</span></div>
<div class="scene" style="margin-top:0.6in">
<p>September comes in gold and goes out red. You spend the first week opening Winnie’s windows and the second learning which
of her neighbors bring casseroles and which bring questions. Ledger spends both weeks sitting on whatever you are trying
to read.</p>
<p>It is Chief Dunmore who knocks first, hat in her hands and a case file under her arm. “Winnie used to look these over for
me,” she says. “Unofficially. Twenty summers of her crosswords — you’ve picked up the habit. I can tell.”</p>
<p>By Halloween, the <i>Gazette</i> has added a small box to its front page: DAYS WITHOUT A MURDER. It never gets past nine.</p>
<p>And in the shoebox on Winnie’s desk, under a bundle of old ballots, you find a single index card in her hand, dated the
day before she died:</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:14pt 0">Things that don’t add up — No. 1: the paper.</p>
<p>There is no No. 2.</p>
</div>""", 10, "Part One")

# ================================================================== CASE 3
P3 = story_page(3)
page(case_header(3, "A Slice of Spite", "Autumn · The Leaves Fall", "Harvest Hall", "GRID", 1, "The Harvest Fair") + """
<div class="scene">
<p>For twenty-two years, Judge Homer Kettleby had presided over the Harvest Fair pie contest with a silver fork, a stack of
scorecards and one iron rule: no ribbon, ever, for anything with raisins in it. He had made enemies of half the bakers in
the county. This year, one of them did something about it.</p>
<p>Between the third slice and the fourth, the judge took a long sip of tea, set down his fork, slumped across his
scorecards — and never got up again. “It wasn’t the pie,” Dr. Ashby told Chief Dunmore, tilting the judge’s cup to the
light. “Whatever went into this tea, it wasn’t sugar.”</p>
<p>Gus Ferraro, who had spent the afternoon losing a wrestling match with the hall’s tea urn — and quietly cheering Homer’s
war on raisins — remembered the moment. “One of the four finalists brought him a fresh cup, ten minutes before he went
down. Didn’t see a face, but I saw the apron. Bright red.” Only the four finalists wore aprons that day, and at the first
sign of trouble all four had pulled them off and stuffed them into the laundry bin. Nobody admits to the red one.</p>
<p>Over at the cider table, Mabel Thistlewood sighed. “Your Aunt Winnie won this contest seven years running, you know.
Wouldn’t touch the urn tea — said it tasted like a radiator. Carried her own little blue tin of chamomile everywhere she
went and never drank a drop of anybody else’s. Homer should’ve taken the hint.”</p>
<p class="you">Chief Dunmore hands you Benny’s notebook. “Four bakers, four pies, four tables, four aprons,” she says.
“You’re the one who’s good with lists.”</p>
</div>
<div class="question"><p>Which finalist wore the red apron and poured the poisoned tea? Give each baker’s pie, table and apron.</p></div>
<p class="small" style="text-align:left">The finalists are <b>Opal Greenleaf</b>, <b>Harriet Boone</b>, <b>Delia Marchetti</b> and
<b>Wendell Sykes</b>. Each baked a different pie (apple crumb, pumpkin, maple pecan, blueberry), stood at a different table
and wore a different apron (red, blue, yellow, green).</p>
""", P3, "Case 3", (3, "story"))

page(cont_header(3, "A Slice of Spite", "Benny’s notes") + f"""
<ol class="clues" style="margin-bottom:12pt">
<li>The pumpkin pie sat at an odd-numbered table, but not at table 1.</li>
<li>The blueberry pie was at the highest-numbered table.</li>
<li>Opal’s table number was exactly one higher than Wendell’s.</li>
<li>Opal wore the green apron. <span class="aside">(“It brings out my eyes.”)</span></li>
<li>The baker in the yellow apron stood at table 4.</li>
<li>The blue apron was at an even-numbered table.</li>
<li>Harriet’s table was not next to Opal’s. <span class="aside">(They haven’t spoken since the Great Rhubarb Incident of 2009.)</span></li>
<li>Wendell did not bake the maple pecan pie.</li>
</ol>
<figure>{harvest_hall()}<figcaption>Harvest Hall, 3:40 p.m. · the four tables stand in one row, numbered 1 to 4 from left to right.
“Next to” means directly beside.</figcaption></figure>
""", P3 + 1, "Case 3 · Evidence", (3, "evidence"))

page(cont_header(3, "A Slice of Spite", "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Bakers", ["Opal", "Harriet", "Delia", "Wendell"],
                 [("Pie", ["Apple crumb", "Pumpkin", "Maple pecan", "Blueberry"]),
                  ("Table", ["Table 1", "Table 2", "Table 3", "Table 4"]),
                  ("Apron", ["Red", "Blue", "Yellow", "Green"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Table</th><th>Baker</th><th>Pie</th><th>Apron</th></tr>
<tr><td>1</td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td></tr>
<tr><td>3</td><td></td><td></td><td></td></tr><tr><td>4</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The red apron belonged to</div><div class="notes" style="height:0.34in"></div>
""", P3 + 2, "Case 3 · Worksheet", (3, "worksheet"))
notes_page(3, P3 + 3)

# ================================================================== CASE 18
P18 = story_page(18)
page(case_header(18, "Room Six, Do Not Disturb", "Winter · Snowbound", "Hollow Pines Inn", "ALIBI", 2, "A Saturday in December") + """
<div class="scene">
<p>Bartholomew Quill could close a restaurant with a single adjective. In thirty years as the critic of <i>The Northeastern
Table</i>, he had called one bistro “a crime scene with napkins” and described the Copper Kettle’s meatloaf as “a brick with
a backstory.” When he checked into the Hollow Pines Inn to review its new dining room, every kitchen in Tamsin Falls broke
into a sweat.</p>
<p>He never filed the review. At ten o’clock on Saturday night, innkeeper Prudence Hale knocked on Room 6 with his cocoa
and found him slumped over his typewriter, a heavy brass doorstop on the rug beside him.</p>
<p>By eleven, Chief Dunmore had five names on her list and a stack of statements Benny had typed up in the parlor.
Prudence, pouring coffee for everyone, couldn’t stop talking. “This inn has seen everything. Winnie Marsh lunched here
every Thursday for twenty years — and the only Thursday she ever canceled was the day before she died. October thirtieth.
She phoned to say someone was coming about the house that afternoon. Wouldn’t say who. And now <i>this</i>.”</p>
<p class="you">The Chief squares the stack and hands it to you. “Everybody has an alibi,” she says. “That’s the trouble.
Somebody’s alibi covers the wrong time.”</p>
</div>
<h3 class="line">The suspects</h3>
<div class="suspects">
<div><b>Prudence Hale</b><br>Innkeeper. A bad review could close the inn for good.</div>
<div><b>Rafael Duarte</b><br>Chef. Quill once called his cooking “ambitious, the way a toddler with a hammer is ambitious.”</div>
<div><b>Marjorie Pike</b><br>Rival columnist, staying in Room 2. Quill took her job in 1998; she has mentioned it since.</div>
<div><b>Gus Ferraro</b><br>Owner of the Copper Kettle. The meatloaf review. Need we say more?</div>
<div><b>Simon Arkwright</b><br>Quill’s typist for eleven years, in Room 4. The only person who ever said a kind word about
Quill — in public.</div>
<div style="border-left-style:dotted"><i>Not suspects:</i> Mrs. Dorothea Penn (Room 5), Mr. and Mrs. Larkin (dinner guests),
Tobias Reed (dishwasher, 17), Hal Briggs (stationmaster). None had met Quill before that weekend.</div>
</div>
<div class="question"><p>Who killed Bartholomew Quill? Work out the true time of death, and show why each of the other four
suspects could not have been in Room 6 at that moment.</p></div>
""", P18, "Case 18", (18, "story"))

page(cont_header(18, "Room Six, Do Not Disturb", "The evidence") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Mrs. Dorothea Penn, Room 5</span></div>
<p>“I could hear his typewriter through the wall all evening, clackety-clack. Then a heavy thump that made me jump — and
then nothing, not one more key. I looked at my watch that very second. It said ten minutes to nine.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Mrs. Penn’s watch</span></div>
<p>“I keep it ten minutes fast, so I’m never late for a train.”</p>
<p class="benny">Checked it against mine at 11:00 p.m. Exactly ten minutes fast.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Telephone exchange record</span></div>
<p>Front-desk phone to Mayor Vickery, <b>8:30 to 8:55 p.m.</b> The desk phone is on a short cord. The mayor: “Prudence
talked the entire time.”</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Dr. Nathan Ashby, medical examiner</span></div>
<p>“From the body alone, he died between eight and ten. His watch stopped at 9:15 — but the crown is pulled out. That’s how
you set a watch, and it stops the hands. A fall doesn’t pull out a crown. Somebody wanted us to read 9:15.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Mr. &amp; Mrs. Larkin</span></div>
<p>“The chef flambéed our crêpes himself, right at our table. He came out as the dining-room clock chimed half past eight
and stayed chatting until it chimed a quarter to nine.”</p>
<p class="benny">Dining-room clock checked at 11:00: right on time.</p></div>
<div class="card"><div class="tag"><b>E6</b><span>The Larkins, again</span></div>
<p>“All the while the chef was with us, Miss Pike sat at the parlor piano, playing. We could see her the whole time,
through the archway.”</p></div>
<div class="card wide"><div class="tag"><b>E7</b><span>Copper Kettle receipt · Benny</span></div>
<p>Receipt: one slice of apple pie, printed <b>8:38 p.m.</b> Benny: “Gus rang me up himself, and he was still mopping when
I left at a quarter to nine.”</p>
<p class="benny">Register clock agrees with my watch. Copper Kettle to inn by car: 5 min. Front door to Room 6: 1 more min.</p></div>
<div class="card wide"><div class="tag"><b>E8</b><span>Prudence Hale · depot records</span></div>
<p>Prudence: “Mr. Arkwright came down the stairs at five to nine, just as I hung up, and went straight out.” A ticket in
Simon’s coat was stamped at the depot at <b>9:12 p.m.</b> Stationmaster Hal Briggs chatted with him from 9:12 until the
9:25 to Carver Junction pulled out. The depot is a 9-minute walk from the inn.</p></div>
<div class="card"><div class="tag"><b>E9</b><span>Tobias Reed, dishwasher</span></div>
<p>“Chef wasn’t in the kitchen from half past eight till a quarter to nine. Don’t know where he went.”</p></div>
<div class="card"><div class="tag"><b>E10</b><span>Simon Arkwright</span></div>
<p>“I was packing in Room 4 from eight o’clock. When I left at five to nine, Mr. Quill was still typing away — I could hear
him. Otherwise I didn’t hear a thing.”</p></div>
</div>
""", P18 + 1, "Case 18 · Evidence", (18, "evidence"))

page(cont_header(18, "Room Six, Do Not Disturb", "Floor plan &amp; alibi board") + f"""
<figure style="margin-top:0">{inn_plan()}<figcaption>Hollow Pines Inn · the front-hall staircase is the only way upstairs</figcaption></figure>
<h3 class="line">Alibi board</h3>
<p class="small" style="margin-bottom:2pt">Shade each suspect’s confirmed whereabouts, then draw a vertical line at the true time of death.</p>
<figure style="margin-top:0">{timeline_svg(["Prudence", "Rafael", "Marjorie", "Gus", "Simon"], start="8:20", end="9:30", row_h=36, label_every=5)}</figure>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.3in">
<div><div class="notes-label">True time of death</div><div class="notes" style="height:0.34in"></div></div>
<div><div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div></div>
</div>
""", P18 + 2, "Case 18 · Worksheet", (18, "worksheet"))
notes_page(18, P18 + 3)

# ================================================================== CASE 34
P34 = story_page(34)
page(case_header(34, "The Last Boil", "Sugaring Season · Mud &amp; Maple", "Vickery Sugarhouse", "TIMELINE", 3, "A Friday night in March") + f"""
<div class="scene">
<p>When the sap runs, the Vickery Sugarhouse never sleeps. For fifty springs, old Amos Vickery — the mayor’s cousin, and the
most stubborn man in three counties — had stood at his wood-fired evaporator through the long March nights, drawing off
fresh syrup every twenty minutes and writing down every draw in a battered ledger.</p>
<p>On Friday night, the draws stopped. At 10:20, Officer Castellanos noticed that the column of steam above the sugarhouse
had thinned to nothing. He drove up the dead-end road and found Amos on the floor beside the evaporator, an old wooden sap
mallet on the boards next to him. The last batch had scorched in the pan.</p>
<p>Amos had five visitors that night and quarreled with every one of them. <b>Hollis Brandt</b>, his neighbor, wanted the
boundary moved twelve feet. <b>June Tuttle</b>, his fiancée of thirty-one years, had come to give back the ring. <b>Lorraine
Vickery</b>, his cousin and heir, wanted him to sell the sugar bush to a resort developer. <b>Pete Szymanski</b>, his hired
hand, wanted his back pay. And <b>Ada Moreau</b>, buyer for the Hollow Valley Syrup Co-op, had come about “a quality issue.”</p>
<p class="you">Chief Dunmore spreads Benny’s notes across the hood of her Buick. “Every one of them swears Amos was alive and
cussing when they left,” she says. “Benny took all five statements tonight, before anybody knew about the ledger, the clock
or Mabel’s weather log — so they had no reason to lie about the snow, the lights or the syrup. It’s the ‘alive and cussing’
part I don’t buy.”</p>
</div>
<div class="question"><p>In what order did the five visitors arrive — and which of them was with Amos after the last moment
he is known to have been alive?</p></div>
<figure>{sugarhouse_map()}<figcaption>The only two ways to the sugarhouse: Sugarhouse Road and the snowmobile trail</figcaption></figure>
""", P34, "Case 34", (34, "story"))

page(cont_header(34, "The Last Boil", "The facts") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>F1</b><span>Benny’s notebook · the wall clock</span></div>
<p class="benny">Reached sugarhouse 10:20 p.m. by my watch (set by radio at 6 p.m.). Wall clock reads 10:05. Wind-up
pendulum, no plug — power can’t touch it. At 11:20 by my watch it read 11:05.</p>
<p>Lorraine: “That clock keeps perfect time. Just never the right time. Like Amos.”</p></div>
<div class="card wide"><div class="tag"><b>F2</b><span>Amos’s boil ledger, Friday</span></div>
<p>Every twenty minutes Amos began a draw and logged the time it <i>began</i>, off the wall clock. A draw takes two
minutes; no one else ever did one. Every entry is in his own hand.</p>
<table class="ledger"><tr><th>Draw</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr>
<tr><td>Time</td><td>7:45</td><td>8:05</td><td>8:25</td><td>8:45</td><td>9:05</td><td>9:25</td><td style="font-family:var(--serif);font-style:italic;font-size:9pt">never written</td></tr></table></div>
<div class="card"><div class="tag"><b>F3</b><span>Mabel’s weather log</span></div>
<p class="typed">Snow began 8:30 p.m. Stopped 9:10 p.m.</p>
<p>Mabel sets the library clock by the radio every morning.</p></div>
<div class="card"><div class="tag"><b>F4</b><span>Hollow Valley Electric</span></div>
<p class="typed">Power flicker, all of Sugarhouse Road: 9:00 p.m. exactly.</p></div>
<div class="card wide"><div class="tag"><b>F5</b><span>The Chief’s summary</span></div>
<p>“Fifteen minutes and out,” was Amos’s rule: each visitor came once, alone, and stayed 10 to 15 minutes; none saw
another. No one else came, by road or trail. <b>Travel, at least:</b> Copper Kettle to sugarhouse 10 min
by car; sugarhouse to Szymanski farm 12 min by snowmobile.</p></div>
<div class="card"><div class="tag"><b>F6</b><span>Hollis Brandt</span></div>
<p>“He drew off a batch right in front of me while I was talking. There wasn’t a flake of snow on the ground, coming or going.”</p></div>
<div class="card"><div class="tag"><b>F7</b><span>June Tuttle</span></div>
<p>“It started snowing while I was inside — big flakes past the window. He didn’t draw any syrup while I was there.”</p></div>
<div class="card"><div class="tag"><b>F8</b><span>Lorraine Vickery</span></div>
<p>“The lights flickered while I was there, and Amos cursed the power company for a full minute.”</p></div>
<div class="card"><div class="tag"><b>F9</b><span>Pete Szymanski</span></div>
<p>“The snow had already stopped when I pulled up. He didn’t draw any syrup while I was there.” Pete rode straight home.</p></div>
<div class="card"><div class="tag"><b>F10</b><span>Mrs. Szymanski</span></div>
<p>“Pete walked in the kitchen door just as the radio played the farm-report jingle.”</p>
<p class="benny">Farm report: 9:50 sharp.</p></div>
<div class="card"><div class="tag"><b>F11</b><span>Copper Kettle receipt · Gus</span></div>
<p>Coffee to go, <b>9:33 p.m.</b>, paid by Ada Moreau. Gus: “She said she was heading straight up to the sugarhouse.”</p>
<p class="benny">Register clock agrees with my watch.</p></div>
<div class="card wide"><div class="tag"><b>F12</b><span>Found in the sugarhouse</span></div>
<p>Pete’s thermos (still warm) · June’s ring · a surveyor’s stake initialed “H.B.” · a co-op sample jar marked “A.M.” ·
an unsigned letter to a resort developer, in Lorraine’s hand.</p></div>
</div>
""", P34 + 1, "Case 34 · Facts", (34, "evidence"))

page(cont_header(34, "The Last Boil", "Timeline worksheet") + f"""
<p class="small" style="margin-bottom:2pt">Mark the snow, the flicker and each syrup draw, then fit each visitor into the gaps.
Big ticks every 5 minutes, small ticks every minute.</p>
<figure style="margin-top:0">{timeline_svg(["Snow", "Lights", "Syrup draws", "Hollis", "June", "Lorraine", "Pete", "Ada", ""], start="7:45", end="10:15", row_h=40)}</figure>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.3in;margin-top:4pt">
<div><div class="notes-label" style="margin-top:0">Order of arrival</div>
<table class="answer"><tr><td>1st</td><td></td></tr><tr><td>2nd</td><td></td></tr><tr><td>3rd</td><td></td></tr><tr><td>4th</td><td></td></tr><tr><td>5th</td><td></td></tr></table></div>
<div><div class="notes-label" style="margin-top:0">Amos was last known alive at</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">Notes</div><div class="notes" style="height:0.68in"></div></div>
</div>
""", P34 + 2, "Case 34 · Worksheet", (34, "worksheet"))
notes_page(34, P34 + 3)

# ================================================================== ASK MABEL (excerpt)
page("""
<div class="cont-head"><span><b>Ask Mabel</b></span><span>Hints · excerpt</span></div>
<p class="small" style="font-style:italic">Mabel never gives the answer away. Read one nudge at a time, and cover the next with your hand.</p>
<div class="hint-case">Case 3 · A Slice of Spite</div>
<div class="hint"><span class="h">Nudge 1</span><p>“Two of the pies can be put on their tables straight away, dear. Start there.”</p></div>
<div class="hint"><span class="h">Nudge 2</span><p>“Can Opal be at table 4? Think about her apron. Then ask yourself which even table the blue apron
can possibly be at.”</p></div>
<div class="hint-case">Case 18 · Room Six, Do Not Disturb</div>
<div class="hint"><span class="h">Nudge 1</span><p>“You’ve been handed two times for that poor man’s death. Neither of them is the right one.”</p></div>
<div class="hint"><span class="h">Nudge 2</span><p>“Mrs. Penn looked at her watch the very second she heard the thump. Fix that minute properly — then
test each alibi at that minute and no other.”</p></div>
<div class="hint-case">Case 34 · The Last Boil</div>
<div class="hint"><span class="h">Nudge 1</span><p>“Amos wrote every time from his wall clock. Benny’s watch tells you whether to trust it.”</p></div>
<div class="hint"><span class="h">Nudge 2</span><p>“Correct every ledger time by the same amount, and mark the draws, the snow and the flicker before you
place a single visitor. The gaps between them will do the rest.”</p></div>
""", ASK_MABEL, "Ask Mabel")

# ================================================================== SOLUTIONS
SOL3 = """
<div class="sol-head"><span class="n">3</span><span class="t">A Slice of Spite</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Clue 1: the odd tables are 1 and 3, and it isn’t 1 — so the <b>pumpkin pie is at table 3</b>.
Clue 2: the <b>blueberry pie is at table 4</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p>Clue 3 leaves three possibilities: Wendell 1 and Opal 2, Wendell 2 and Opal 3, or Wendell 3 and
Opal 4. Opal wears green (clue 4) and the baker at table 4 wears yellow (clue 5), so Opal is not at table 4.</p></div>
<div class="step"><span class="s">Step 3</span><p>Clue 6: blue is at an even table. Table 4 is yellow, so <b>blue is at table 2</b>. If Opal were at
table 2 she would be wearing blue — but she wears green. So <b>Opal is at table 3</b> (pumpkin, green) and <b>Wendell at
table 2</b> (blue).</p></div>
<div class="step"><span class="s">Step 4</span><p>Harriet and Delia share tables 1 and 4. Table 4 is next to Opal’s table 3, which clue 7 rules out
for Harriet. So <b>Harriet is at table 1</b> and <b>Delia at table 4</b> (blueberry, yellow).</p></div>
<div class="step"><span class="s">Step 5</span><p>The only apron left is red, and the only baker without one is Harriet. Apple crumb and maple pecan
remain for tables 1 and 2; clue 8 gives Wendell the apple crumb and Harriet the maple pecan.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Table</th><th>Baker</th><th>Pie</th><th>Apron</th></tr>
<tr><td>1</td><td>Harriet Boone</td><td>maple pecan</td><td>red</td></tr>
<tr><td>2</td><td>Wendell Sykes</td><td>apple crumb</td><td>blue</td></tr>
<tr><td>3</td><td>Opal Greenleaf</td><td>pumpkin</td><td>green</td></tr>
<tr><td>4</td><td>Delia Marchetti</td><td>blueberry</td><td>yellow</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Every step above is forced by the clues; nothing is guessed. And every one
of the eight clues earns its place: leave any one out and a second arrangement sneaks in.</p>
<div class="verdict"><p>The red apron belonged to Harriet Boone. Twelve years of scorecards reading “competent but uninspired”
had worn through her patience; she ground enough of her late husband’s sleeping pills into the judge’s cup to make sure he
never woke up. She still insists the pecan deserved a ribbon.</p></div>
</div>"""

SOL18 = """
<div class="sol-head"><span class="n">18</span><span class="t">Room Six, Do Not Disturb</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Throw out 9:15.</b> Quill’s watch was stopped by pulling the crown, which a fall cannot
do (E4). Someone set it on purpose — and a 9:15 death helps only a suspect with a perfect alibi for 9:15: Simon Arkwright,
at the depot window from 9:12 to 9:25 (E8).</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Find the true time.</b> Mrs. Penn checked her watch the very second she heard the thump, and
the typing never started again: it read 8:50 (E1). Benny confirmed the watch is exactly ten minutes fast (E2). Quill died
at <b>8:40</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Test every alibi at 8:40.</b></p></div>
<div class="why-not">
<p><b>Prudence Hale</b> was on the corded desk phone with the mayor from 8:30 to 8:55 (E3). Cleared.</p>
<p><b>Rafael Duarte</b> was at the Larkins’ table from 8:30 to 8:45, by a clock Benny checked (E5). Tobias’s statement (E9)
looks bad for him but fits perfectly: the chef wasn’t in the kitchen because he was in the dining room. Cleared.</p>
<p><b>Marjorie Pike</b> was at the parlor piano, in the Larkins’ sight the whole time, for the same fifteen minutes (E6). Cleared.</p>
<p><b>Gus Ferraro</b> rang up a receipt at the diner at 8:38 and was still there at 8:45 (E7). Room 6 is six minutes away
each way: he could not have been there at 8:40 and back by 8:45. Cleared.</p>
</div>
<div class="step"><span class="s">Step 4</span><p><b>Only Simon is left</b> — alone in Room 4, right next door, with no witness. And his own words
give him away (E10): he says Quill was “still typing away” at five to nine, when the typing had stopped for good at 8:40.
He also heard nothing through a wall that carried the thump clearly to the room on the other side.</p></div>
<p class="small"><b>Why there is no other answer.</b> At 8:40, every suspect except Simon is placed elsewhere by records or by
people who are not suspects — never by another suspect’s word. Both tempting wrong times fail: at 8:50 (Mrs. Penn’s watch
taken at face value) the chef and Miss Pike are no longer covered; at 9:15 (the staged watch) Simon is the one person who
<i>can’t</i> be guilty.</p>
<div class="verdict"><p>Simon Arkwright killed Quill at 8:40, set the watch to 9:15 and waited in his room. At five to nine he
strolled out past Prudence and made sure the stationmaster was chatting with him well before 9:15. For three years he had
written most of Quill’s reviews; that evening, Quill told him he was being replaced by “a typist without opinions.”</p></div>
</div>"""

SOL34 = """
<div class="sol-head"><span class="n">34</span><span class="t">The Last Boil</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Correct the clock.</b> At 10:20 and again at 11:20 by Benny’s watch, the wind-up wall clock read
fifteen minutes behind (F1): it ran <b>15 minutes slow</b> all evening, flicker or no flicker. Every ledger time (F2) moves
forward 15 minutes. The draws began at <b>8:00, 8:20, 8:40, 9:00, 9:20 and 9:40</b>. Amos was alive and working from 9:40
to 9:42. The draw due at 10:00 was never written.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Place each visitor</b> (each stayed 10 to 15 minutes, F5).</p></div>
<div class="why-not">
<p><b>Hollis</b> saw no snow at all, so he left before 8:30 (F3, F6). He watched a draw, so he was there for the 8:00 or the
8:20 draw. <i>Window: 7:45 to 8:28.</i></p>
<p><b>June</b> was inside when the snow began at 8:30 (F7). She saw no draw, so she arrived after the 8:20 draw ended and
left before the 8:40 one. <i>Window: 8:23 to 8:39.</i> Hollis had left before 8:30 and June was there at 8:30, so Hollis
came first.</p>
<p><b>Lorraine</b> was inside for the 9:00 flicker (F4, F8). <i>Window: 8:46 to 9:14.</i></p>
<p><b>Pete</b> arrived after the snow stopped at 9:10 (F9) and saw no draw. A stay of ten minutes or more can’t fit between
9:10 and the 9:20 draw, so he arrived after that draw ended — 9:23 or later. He was home at 9:50 (F10) after at least 12
minutes on the trail, so he left by 9:38. <i>Window: 9:23 to 9:38.</i></p>
<p><b>Ada</b> paid for coffee in the village at 9:33 (F11) and needed at least 10 minutes to drive up: she arrived at 9:43
or later.</p>
</div>
<div class="step"><span class="s">Step 3</span><p><b>The order is fixed:</b> Hollis, then June, then Lorraine, then Pete, then Ada. Amos was drawing
syrup at 9:40. Pete was gone by 9:38. Ada arrived at 9:43 or later — and no one else came (F5). She is the only visitor who
could have been with Amos after his last draw.</p></div>
<p class="small"><b>The trap.</b> Read the ledger at face value and Amos seems last seen alive at 9:25. Pete — who could have
stayed until 9:38, and left his warm thermos behind — then becomes a suspect alongside Ada. The fifteen-minute correction
clears him: Amos was still drawing syrup two minutes after Pete had gone.</p>
<p class="small"><b>Why there is no other answer.</b> The facts allow only one order of arrival out of the 120 possible, and in
every timing that fits them, Ada alone is present after the 9:40 draw. Everything in F12 points to motive, never to opportunity.</p>
<div class="verdict"><p>Ada Moreau killed Amos Vickery. For two seasons she had been cutting cheap syrup into the co-op’s Grade A
and pocketing the difference. Amos tasted her “sample jar” and told her he was calling the state inspector in the morning.</p></div>
</div>"""

page('<div class="cont-head"><span><b>Case Files Closed</b></span><span>Solutions · excerpt</span></div>' + SOL3, SOL_PAGE[3], "Solutions")
page(SOL18, SOL_PAGE[18], "Solutions")
page(SOL34, SOL_PAGE[34], "Solutions")

# ------------------------------------------------------------------ structural check: worksheets face their evidence
by_case = {}
for case, role, n in roles:
    by_case.setdefault(case, {})[role] = n
for case, r in by_case.items():
    assert r["story"] % 2 == 1, f"Case {case}: story must open on a recto (odd page), got {r['story']}"
    assert r["evidence"] == r["story"] + 1 and r["evidence"] % 2 == 0, f"Case {case}: evidence must be the verso after the story"
    assert r["worksheet"] == r["evidence"] + 1, f"Case {case}: worksheet must face the evidence"
    assert r["notes"] == r["worksheet"] + 1, f"Case {case}: notes page must follow the worksheet"

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Murder in Tamsin Falls — Interior proof</title>
<link rel="stylesheet" href="book.css"></head><body>
{''.join(pages)}
</body></html>"""
OUT_HTML.write_text(html, encoding="utf-8")
OUT_PDF.parent.mkdir(exist_ok=True)

res = subprocess.run(["node", "-e", f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{OUT_HTML.resolve()}', {{waitUntil: 'networkidle'}});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({{path: '{OUT_PDF.resolve()}', preferCSSPageSize: true, printBackground: true}});
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map(pg => {{
    const folio = pg.querySelector('.folio');
    const limit = (folio ? folio.getBoundingClientRect().top : pg.getBoundingClientRect().bottom) - 4;
    let max = 0; pg.querySelectorAll(':scope > *:not(.folio):not(.copyright)').forEach(el => {{ max = Math.max(max, el.getBoundingClientRect().bottom); }});
    return {{n: pg.dataset.n, over: Math.round(max - limit)}};
  }}).filter(x => x.over > 0));
  console.log(JSON.stringify(over));
  await b.close();
}})();
"""], check=True, capture_output=True, text=True)
over = json.loads(res.stdout.strip().splitlines()[-1])
print("wrote", OUT_PDF)
if over:
    print("PAGES RUNNING INTO THE FOOTER:", over)
    sys.exit(1)
print("layout check passed: no overflow; every worksheet faces its evidence")
