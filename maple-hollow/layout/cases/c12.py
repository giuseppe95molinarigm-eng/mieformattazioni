from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 12, "Turkey Trot"

HINTS = ("""“Each runner’s first mile tells you their pace. A runner who never stops needs exactly twice that long to get from
Mile&nbsp;1 to the finish. Anything more is time spent standing still.”""",
         """“The dead mat hides where three runners were at Mile&nbsp;2, but not how long they took. Now check the first-aid
log: is every missing minute accounted for?”""")

SOLUTION = """
<div class="sol-head"><span class="n">12</span><span class="t">Turkey Trot</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Find each pace.</b> Start mat to Mile 1 is one mile: Doug 8, Penny 9, Ike 10,
Marguerite 10, Carlos 11, Rhoda 14 minutes. On this course a runner who doesn’t stop runs every mile in that same time.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Count the missing minutes after Mile 1.</b> From Mile 1 to the finish is two
more miles, so it should take exactly twice the pace. Anything beyond that is time spent stopped.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Runner</th><th>Mile 1 → finish</th><th>Should take</th><th>Stopped</th><th>Explained?</th></tr>
<tr><td style="width:auto">Doug</td><td>8:08 → 8:24 = 16</td><td>16</td><td>0</td><td>—</td></tr>
<tr><td style="width:auto">Penny</td><td>8:10 → 8:28 = 18</td><td>18</td><td>0</td><td>—</td></tr>
<tr><td style="width:auto">Ike</td><td>8:11 → 8:36 = 25</td><td>20</td><td>5</td><td>Yes — blister, first-aid tent 8:25–8:30</td></tr>
<tr><td style="width:auto">Marguerite</td><td>8:12 → 8:37 = 25</td><td>20</td><td><b>5</b></td><td><b>No</b></td></tr>
<tr><td style="width:auto">Carlos</td><td>8:13 → 8:35 = 22</td><td>22</td><td>0</td><td>—</td></tr>
<tr><td style="width:auto">Rhoda</td><td>8:17 → 8:45 = 28</td><td>28</td><td>0</td><td>—</td></tr></table>
<div class="step"><span class="s">Step 3</span><p><b>Apply the four minutes.</b> Hiding Clifford behind the tent took at least four
minutes off the course. Only Marguerite lost that much time and can’t say where she spent it. Because the Mile 2 mat was dead,
nothing shows where her five minutes went — so nothing stops them being spent at the water tent.</p></div>
<p class="small"><b>The trap.</b> Ike is the obvious suspect: he too has no Mile 2 time and finished five minutes slow. But the
first-aid tent stands just past the Mile 2 mat, and its log accounts for every one of his five minutes.</p>
<p class="small"><b>Why there is no other answer.</b> Doug, Penny, Carlos and Rhoda never stopped at all. Ike’s only stop is on
the nurse’s log. That leaves Marguerite.</p>
<div class="verdict"><p>Marguerite Haskins killed Clifford Rusk with first prize: a fourteen-pound frozen turkey off the prize
table by the water tent. Clifford had spent a year studying old chip times, and he had found that Marguerite won her age group
three Thanksgivings in a row by cutting through the Bellwether Lane backyards. He told her at the water tent that the trophies
were going back. She was the only runner in Tamsin Falls ever to lose five minutes on a short cut.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Bellwether Lane", "TIMELINE", 2, "Thanksgiving morning") + """
<div class="scene">
<p>Every Thanksgiving, before the ovens go on, half of Tamsin Falls runs three miles in paper pilgrim hats. The Turkey Trot is
dead flat: out along Bellwether Lane, past the water tent, round the Mill Pond and back to the Green. Its director, Clifford
Rusk, had run it for twenty years with a clipboard, a whistle and a prize table piled with frozen turkeys.</p>
<p>This year Clifford didn’t blow the whistle at the finish. Volunteers found him at 8:50 behind the water tent, between the
Mile&nbsp;1 and Mile&nbsp;2 mats, struck down with a frozen turkey. First prize was missing from the table.</p>
<p>At 8:15 Clifford had radioed the finish line to say the water tent was “out of cups, out of patience, otherwise fine.”
After that, the radio was silent.</p>
<p>“The race used timing chips this year,” says Teddy Pruitt, who covers the Trot for the <i>Gazette</i>. “Each runner’s bib
beeps on every mat they cross. The only trouble is the Mile 2 mat: its battery died at 8:20 and came back at 8:30.”</p>
<p class="you">Hazel reads down the printout. “Six runners passed the water tent after 8:15, and none of them can have stopped
there without losing time. Moving Clifford behind the tent took at least four minutes. Find the runner who lost those minutes
and can’t say where.”</p>
</div>
<div class="question"><p>Which runner could have killed Clifford Rusk at the water tent?</p></div>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The chip times") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Timing company printout · times to the minute</span></div>
<table class="answer" style="margin:4pt 0 2pt"><tr><th>Runner</th><th>Start mat</th><th>Mile 1</th><th>Mile 2</th><th>Finish</th></tr>
<tr><td style="width:auto">Doug Petrakis</td><td>8:00</td><td>8:08</td><td>8:16</td><td>8:24</td></tr>
<tr><td style="width:auto">Penny Albright</td><td>8:01</td><td>8:10</td><td>8:19</td><td>8:28</td></tr>
<tr><td style="width:auto">Ike Sorensen</td><td>8:01</td><td>8:11</td><td>— no read —</td><td>8:36</td></tr>
<tr><td style="width:auto">Marguerite Haskins</td><td>8:02</td><td>8:12</td><td>— no read —</td><td>8:37</td></tr>
<tr><td style="width:auto">Carlos Ibarra</td><td>8:02</td><td>8:13</td><td>— no read —</td><td>8:35</td></tr>
<tr><td style="width:auto">Rhoda Finch</td><td>8:03</td><td>8:17</td><td>8:31</td><td>8:45</td></tr></table></div>
<div class="card wide"><div class="tag"><b>E2</b><span>The course</span></div>
<p>The mats sit exactly one mile apart: start, Mile 1, Mile 2, finish. The water tent and the prize table are halfway between
Mile 1 and Mile 2. The first-aid tent is just past the Mile 2 mat. Nobody can leave the course and rejoin it further on —
the Mill Pond is on one side and Bellwether Lane’s hedges are on the other.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>The timing company</span></div>
<p>“The course is flat. A runner who doesn’t stop runs every mile in the same time as their first one, to the minute. We see
it every year.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>First-aid tent log · Nurse Pickett</span></div>
<p class="typed">8:25 — I. Sorensen. Blister, left heel. Taped.<br>8:30 — sent him on his way.</p>
<p>No other runner stopped at the tent.</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>What the runners say</span></div>
<p><b>Ike:</b> “I stopped at the nurse, that’s all.” <b>Marguerite:</b> “I never stopped once. I ran my usual race.”
<b>Carlos:</b> “I didn’t even grab a cup.” <b>Doug, Penny</b> and <b>Rhoda</b> say they ran straight through.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Mile 2 mat", "Doug", "Penny", "Ike", "Marguerite", "Carlos", "Rhoda"], start="8:00", end="8:50", row_h=40, label_every=5)}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>Runner</th><th>Pace (min/mile)</th><th>Mile 1 → finish</th><th>Should take</th><th>Minutes stopped</th><th>Explained by</th></tr>
<tr><td style="width:1.3in">Doug</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Penny</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Ike</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Marguerite</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Carlos</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Rhoda</td><td></td><td></td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
