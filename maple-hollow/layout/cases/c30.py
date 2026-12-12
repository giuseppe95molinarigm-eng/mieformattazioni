from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 30, "Forty Clocks"

HINTS = ("""“Every time in this case was read off a different clock. Correct each one with Cornelius’s ledger before you compare
anything — including the cuckoo.”""",
         """“A fast clock shows a time that hasn’t happened yet: subtract. A slow one is behind: add. And look at the barber’s clock
in a mirror — or subtract its reading from twelve.”""")

SOLUTION = """
<div class="sol-head"><span class="n">30</span><span class="t">Forty Clocks</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Trust the ledger.</b> Benny checked every running clock against his watch and each one
was off by exactly what Cornelius wrote on Monday (E2), so the ledger’s figure for the stopped cuckoo is good too.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The time of death.</b> The cuckoo stopped at 3:47 and runs 12 minutes fast: Mr. Fell died at
<b>3:35</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Correct Pip’s day book.</b></p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Customer</th><th>Pip wrote</th><th>Clock</th><th>Correction</th><th>Really left</th></tr>
<tr><td style="width:auto">Gideon</td><td>8:29</td><td>barber’s</td><td>mirror: 12:00 − 8:29</td><td>3:31</td></tr>
<tr><td style="width:auto">Tabitha</td><td>3:48</td><td>banjo</td><td>20 fast: − 20</td><td>3:28</td></tr>
<tr><td style="width:auto">Dexter</td><td>3:41</td><td>ship’s</td><td>3 fast: − 3</td><td><b>3:38</b></td></tr>
<tr><td style="width:auto">Prudence</td><td>3:27</td><td>grandfather</td><td>5 slow: + 5</td><td>3:32</td></tr></table>
<div class="step"><span class="s">Step 4</span><p>Nobody came in after 3:15 and Pip never left the counter, so whoever killed Mr. Fell was still inside
at 3:35. Only <b>Dexter</b> left after that.</p></div>
<p class="small"><b>The trap.</b> Read the clocks at face value and only Tabitha seems to leave after the cuckoo’s 3:47 — but the banjo clock
is twenty minutes fast. And Cornelius, whose shop it is, was on the air at WTFH from three to four, as half the county heard.</p>
<p class="small"><b>Why there is no other answer.</b> Once every reading is corrected, three customers were gone before 3:35 and one
was not.</p>
<div class="verdict"><p>Dexter Fell killed his uncle Barnabas. Barnabas had come to sell the family’s Willard banjo clock, the one
heirloom Dexter had been promised, and wouldn’t be talked out of it in the back room. Dexter struck him with a brass carriage clock and
walked out past Pip. “Time,” Cornelius said on the radio that evening, when the news reached the station, “waits for no man — but
in my shop, it does stop for questioning.” Nobody laughed. Prudence Hale wrote to the station to complain.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Fairweather Antiques", "TIMELINE", 3, "A Wednesday in April") + """
<div class="scene">
<p>Fairweather Antiques has forty clocks on its walls and not one of them agrees with another. Cornelius Fairweather says this is
the charm of the place. Prudence Hale says it is a public nuisance, and comes in every Wednesday to tell him so.</p>
<p>On Wednesday afternoon, while Cornelius was across town on the air at WTFH with his weekly “Antiques Hour,” his apprentice Pip minded
the shop. At 3:55 Pip found a customer, old Barnabas Fell, dead in the back showroom, struck with a brass carriage clock. The cuckoo
clock over the door had been knocked off the wall in the struggle and had stopped.</p>
<p>Pip, who is seventeen and conscientious, writes every customer’s departure in the day book. Unfortunately he writes the time from
whichever clock he happens to be looking at, and he notes which one.</p>
<p>Cornelius came straight back from the station, took one look at the day book and groaned. “Every clock in this shop is wrong,” he
said, “but each one is wrong in its own reliable way. I write them all down every Monday. A clock is like a man, Chief: you can trust
it if you know how it lies.” Benny spent an hour checking.</p>
<p class="you">“Forty clocks and one dead man,” says Hazel. “Find out what time it really was.”</p>
</div>
<div class="question"><p>When did Barnabas Fell die, when did each customer really leave — and who killed him?</p></div>
<p class="small" style="text-align:left">The four customers that afternoon: <b>Gideon Ware</b>, <b>Tabitha Crump</b>, <b>Dexter Fell</b> (the
victim’s nephew) and <b>Prudence Hale</b>, who had come about a grandfather clock.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The day book and the ledger") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Pip’s day book · Wednesday afternoon</span></div>
<table class="ledger"><tr><th>Customer</th><th>Left at</th><th>By the…</th></tr>
<tr><td>G. Ware</td><td>8:29</td><td>barber’s clock (over the till)</td></tr>
<tr><td>T. Crump</td><td>3:48</td><td>banjo clock</td></tr>
<tr><td>D. Fell</td><td>3:41</td><td>ship’s clock</td></tr>
<tr><td>P. Hale</td><td>3:27</td><td>grandfather clock (“the disputed one”)</td></tr></table>
<p>Pip: “Nobody came in after a quarter past three. I never left the counter. The back showroom has its own door off the side hall —
I can’t see who goes in.”</p></div>
<div class="card wide"><div class="tag"><b>E2</b><span>Cornelius’s ledger · checked Monday against the WTFH time pips</span></div>
<p class="typed">Cuckoo — 12 min fast · Banjo (Willard) — 20 min fast · Grandfather — 5 min slow · Ship’s — 3 min fast ·
Mantel (French) — 9 min slow · Regulator — exact · Barber’s — exact, but mirror face: the numbers run backwards and so do the
hands, for reading in a barber’s mirror.</p>
<p><b>Benny’s note:</b> checked every clock still running against my watch. Each one is off by exactly what the ledger says.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>The cuckoo clock</span></div>
<p>Knocked off its hook in the struggle. Its hands stopped at <b>3:47</b>. Dr. Ashby: “It fell when he did.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>WTFH station log</span></div>
<p>“Antiques Hour,” live, 3:00 to 4:00 p.m. Host: C. Fairweather, in the studio throughout. Callers: four, about clocks.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + f"""
<table class="answer" style="margin-top:6pt"><tr><th>Event</th><th>Reading</th><th>Clock</th><th>Correction</th><th>True time</th></tr>
<tr><td style="width:1.4in;height:0.45in">Cuckoo stops</td><td>3:47</td><td>cuckoo</td><td></td><td></td></tr>
<tr><td style="height:0.45in">Gideon leaves</td><td>8:29</td><td>barber’s</td><td></td><td></td></tr>
<tr><td style="height:0.45in">Tabitha leaves</td><td>3:48</td><td>banjo</td><td></td><td></td></tr>
<tr><td style="height:0.45in">Dexter leaves</td><td>3:41</td><td>ship’s</td><td></td><td></td></tr>
<tr><td style="height:0.45in">Prudence leaves</td><td>3:27</td><td>grandfather</td><td></td><td></td></tr></table>
<figure style="margin-top:10pt">{timeline_svg(["Death", "Gideon", "Tabitha", "Dexter", "Prudence"], start="3:15", end="3:55", row_h=40, label_every=5)}</figure>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
