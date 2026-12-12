from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 29, "The Bus to Carver Junction"

HINTS = ("""“A written time can be a lie. The order of the lines can’t: everyone signs the next empty line. Which times on the
sheet can you trust?”""",
         """“The killer got on while the bus stood empty, between 2:40 and 2:55 — before Ray signed. Whose line is above
his?”""")

SOLUTION = """
<div class="sol-head"><span class="n">29</span><span class="t">The Bus to Carver Junction</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The window.</b> Ray stood at the door from 2:00 to 2:40 and nobody got on. Mrs. Shore
was alive at 2:40. Ray was inside the mill until 2:55, and from then on he sat in his seat and watched the door. So the killer
boarded <b>between 2:40 and 2:55</b>, while the bus stood unattended.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Line order is boarding order.</b> Everyone signs the next empty line (E2, and the old
sheet shows it is always done that way). The written times can be lies, but Ray’s and Mabel’s are true.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Line</th><th>Name</th><th>Wrote</th><th>Really boarded</th></tr>
<tr><td>1</td><td style="width:auto">Winston</td><td>3:00</td><td><b>before Ray, 2:40–2:55</b></td></tr>
<tr><td>2</td><td style="width:auto">Ray (driver)</td><td>2:55</td><td>2:55</td></tr>
<tr><td>3</td><td style="width:auto">Clara</td><td>3:05</td><td>2:55–3:10, with Ray watching</td></tr>
<tr><td>4</td><td style="width:auto">Mabel</td><td>3:10</td><td>3:10</td></tr>
<tr><td>5</td><td style="width:auto">Sylvester</td><td>3:12</td><td>after 3:10</td></tr>
<tr><td>6</td><td style="width:auto">Norbert</td><td>2:50</td><td>after 3:10</td></tr></table>
<p class="small"><b>The trap.</b> Norbert wrote 2:50 — right inside the window. But his name is on the last line, below Mabel’s 3:10. He
wrote an early time to look as though he’d been waiting patiently, and was in fact the last one back, with a bag of cider doughnuts.</p>
<p class="small"><b>Why there is no other answer.</b> Only one name is above the driver’s. Everyone below it got on while Ray was in
his seat.</p>
<div class="verdict"><p>Winston Pryor killed Lavinia Shore. She was the last living witness to the will his uncle had signed in
1979, and she had begun telling people on the bus — loudly — that the will in the courthouse was not the one she had seen. At the
cider mill Winston watched Ray go inside, climbed back aboard, smothered her with her own travel pillow and signed the sheet with
a time fifteen minutes later than the truth. He forgot that a clipboard has an order, even if a clock doesn’t.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "The library bus", "ALIBI", 3, "A Saturday in April") + """
<div class="scene">
<p>Twice a year the Tamsin Falls Library charters a bus, and Mabel Thistlewood — who has led every trip since 1971 — takes a load of
readers somewhere improving and brings them back by dark. This spring it was the Carver Junction historical museum, with a stop on
the way home at the Hadley cider mill.</p>
<p>At the cider mill everyone got off but Lavinia Shore, ninety-one, who said she had seen enough cider in her life and wanted a nap.
At 3:20, when the bus pulled out, Mabel went down the aisle counting heads and found Lavinia in her seat, dead, her own travel pillow
in her lap.</p>
<p>Mabel’s rule is iron: when you get back on the bus, you sign the clipboard on the dashboard — on the next empty line — and write
the time from the bus clock. Four passengers had good reason to wish Lavinia would stop talking, and all four signed.</p>
<p class="you">Mabel hands you the clipboard with shaking hands. “I never thought my sign-up sheet would be evidence,” she says. “Look
underneath it, too. I never throw one away.”</p>
</div>
<div class="question"><p>Who boarded the bus while it stood empty — and killed Lavinia Shore?</p></div>
<p class="small" style="text-align:left">The four suspects: <b>Winston Pryor</b>, <b>Clara Bigelow</b>, <b>Sylvester Hume</b> and <b>Norbert
Eakins</b>. Ray Tolliver, the driver, and Mabel are not suspects.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The clipboard") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Today’s sheet · back on the bus at Hadley’s</span></div>
<table class="ledger"><tr><th>Line</th><th>Name</th><th>Time (bus clock)</th></tr>
<tr><td>1</td><td>Winston Pryor</td><td>3:00</td></tr><tr><td>2</td><td>Ray Tolliver (driver)</td><td>2:55</td></tr>
<tr><td>3</td><td>Clara Bigelow</td><td>3:05</td></tr><tr><td>4</td><td>Mabel Thistlewood</td><td>3:10</td></tr>
<tr><td>5</td><td>Sylvester Hume</td><td>3:12</td></tr><tr><td>6</td><td>Norbert Eakins</td><td>2:50</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s note</span></div>
<p>The sheet has no gaps or crossings-out. Each name is on the line below the last. The bus clock is right. A passenger can write
any time they like.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Ray Tolliver, the driver</span></div>
<p>“I stood at the door from two till twenty to three, and nobody got on. I said goodbye to Mrs. Shore through the window at 2:40,
then went in for a doughnut. Back at 2:55 — signed — and I sat in my seat watching that door till we left.”</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Underneath, an older sheet</span></div>
<p class="typed">LIBRARY TRIP — Thursday, October 30 — Boston museums. Out 7:00 a.m. · Back 10:00 p.m.<br>
1. M. Thistlewood (trip leader) 9:52 pm · 2. R. Tolliver (driver) 9:53 pm · 3. ... <br>
“Sign the next empty line. Write the time from the bus clock. — M.T.”</p>
<p>“That was last fall,” Mabel says quietly. “The day before Winnie died. I was in Boston all day and never even got to say
goodbye.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Alibi worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Bus door", "Winston", "Clara", "Sylvester", "Norbert"], start="2:30", end="3:20", row_h=44, label_every=5)}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>Line</th><th>Name</th><th>Wrote</th><th>Trustworthy?</th><th>Really boarded between…</th></tr>
<tr><td>1</td><td style="width:1.3in">Winston</td><td>3:00</td><td></td><td></td></tr>
<tr><td>2</td><td>Ray (driver)</td><td>2:55</td><td></td><td></td></tr>
<tr><td>3</td><td>Clara</td><td>3:05</td><td></td><td></td></tr>
<tr><td>4</td><td>Mabel</td><td>3:10</td><td></td><td></td></tr>
<tr><td>5</td><td>Sylvester</td><td>3:12</td><td></td><td></td></tr>
<tr><td>6</td><td>Norbert</td><td>2:50</td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
