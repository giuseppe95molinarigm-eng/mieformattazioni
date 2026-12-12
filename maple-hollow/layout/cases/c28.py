from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 28, "Point of Order"

HINTS = ("""“Seat the board first. Clues 1, 4, 5 and 7 are all about seats, and between them they leave only one way to fill
the bench.”""",
         """“With the seats fixed, clue 2 gives Article 3 to one of two people. Try Harlan: can clues 3, 6 and 8 all be true?”""")

SOLUTION = """
<div class="sol-head"><span class="n">28</span><span class="t">Point of Order</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The seats.</b> Clue 1: Minerva and Harlan are in seats 1 &amp; 3, 2 &amp; 4 or 3 &amp; 5; clue 7
rules out 2 &amp; 4, and clue 5 (Quentin right of Harlan) rules out Harlan in 5. So <b>Minerva 1, Harlan 3</b>. Clue 4: Edgar and Lottie
two apart, avoiding 1 and 3: <b>Edgar 2, Lottie 4</b>. Quentin takes <b>seat 5</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Article 3.</b> Clue 2: its mover sat next to Lottie — seat 3 or 5, Harlan or
Quentin. If Harlan moved it, Lottie moved 4 or 5 (clue 6). With Lottie on 5, clue 3 would put Article 1 in seat 5 too — impossible.
With Lottie on 4, every way of sharing 1, 2 and 5 among Minerva, Edgar and Quentin with Minerva below Quentin (clue 8) puts Article 5
to the right of Article 1, against clue 3. So <b>Quentin moved Article 3</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The rest.</b> Clue 8: Minerva moved 1 or 2. Clue 6: Harlan didn’t move 5, and Minerva
can’t. If Lottie moved 5, Article 1 would have to sit right of seat 4 — Quentin, who moved 3. So <b>Edgar moved 5</b>, and clue 3 puts
Article 1 right of seat 2: <b>Harlan 1</b> (Lottie can’t have it, by clue 6). Then <b>Minerva 2, Lottie 4</b>.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Seat</th><th>Member</th><th>Article</th></tr>
<tr><td>1</td><td>Minerva</td><td>2</td></tr><tr><td>2</td><td>Edgar</td><td>5</td></tr><tr><td>3</td><td>Harlan</td><td>1</td></tr>
<tr><td>4</td><td>Lottie</td><td>4</td></tr><tr><td>5</td><td>Quentin</td><td>3</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The eight clues allow one seating, and Teddy’s photograph shows seat 4 empty
during the Article 3 vote: Lottie Haines.</p>
<div class="verdict"><p>Lottie Haines killed Thaddeus Crane. Article 4 — hers — would sell the town’s gravel pit to her brother-in-law
for a dollar, and Thaddeus had told her at supper that he would rule it out of order. During the Article 3 vote, with every eye on the
hands in the hall, she slipped behind the curtain, found him checking his notes in the green room and struck him with the ballot box.
She was back on the bench for Article 4, which nobody remembered to vote on.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Town Hall", "GRID", 3, "Town Meeting, the second Tuesday in March") + """
<div class="scene">
<p>Town Meeting in Tamsin Falls is democracy the old way: every voter in one hall, every article debated until the coffee runs out,
and every vote taken by a show of hands under the eye of the moderator, Thaddeus Crane, who has never once been seen to smile.</p>
<p>During the vote on Article 3 (“To see if the Town will repaint the bandstand”), Thaddeus stepped behind the stage curtain to fetch
his rule book. When he didn’t return, Doris Abernathy went to look and found him on the floor of the green room, struck down with
the oak ballot box.</p>
<p>The five members of the Select Board sat on a bench across the front of the stage, facing the hall, and each of them moved one
of the evening’s five articles. Teddy photographed the Article 3 vote from the floor. In her picture, seat 4 on the bench is empty.</p>
<p>None of the five admits to having left the stage, and none of them can agree on where anyone was sitting. Doris’s minutes, and the
memories of the front row, will have to do.</p>
<p class="you">“The empty seat is a point of order,” says Hazel. “Put every member in a seat and every article in a hand.”</p>
</div>
<div class="question"><p>Where did each member sit, and which article did each move? Who left seat 4?</p></div>
<p class="small" style="text-align:left">The Select Board: <b>Harlan Beck</b>, <b>Minerva Stokes</b>, <b>Quentin Ames</b>, <b>Lottie Haines</b> and
<b>Edgar Moody</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The minutes and the front row") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>The bench has five seats, numbered 1 to 5 from left to right <b>as the hall sees them</b>. “Right of” and “left of” are as the
hall sees them too.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Teddy’s photograph</span></div>
<p>Article 3 hand vote, 8:40 p.m. Seat 4 is empty; the other four members have their hands up.</p></div>
</div>
<h3 class="line">What the minutes and the front row say</h3>
<ol class="clues">
<li>Harlan sat two seats to the right of Minerva.</li>
<li>Lottie sat right next to whoever moved Article 3.</li>
<li>Whoever moved Article 5 sat somewhere to the left of whoever moved Article 1.</li>
<li>Lottie sat two seats to the right of Edgar. <span class="aside">(“They passed notes across Harlan all night.”)</span></li>
<li>Harlan sat somewhere to the left of Quentin.</li>
<li>Harlan moved a lower-numbered article than Lottie.</li>
<li>Minerva was not in seat 2.</li>
<li>Minerva moved a lower-numbered article than Quentin.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Members", ["Harlan", "Minerva", "Quentin", "Lottie", "Edgar"],
                 [("Seat", ["Seat 1", "Seat 2", "Seat 3", "Seat 4", "Seat 5"]),
                  ("Article", ["Art. 1", "Art. 2", "Art. 3", "Art. 4", "Art. 5"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Seat</th><th>Member</th><th>Article</th></tr>
<tr><td>1</td><td></td><td></td></tr><tr><td>2</td><td></td><td></td></tr><tr><td>3</td><td></td><td></td></tr>
<tr><td>4</td><td></td><td></td></tr><tr><td>5</td><td></td><td></td></tr></table>
<div class="notes-label">Seat 4 — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
