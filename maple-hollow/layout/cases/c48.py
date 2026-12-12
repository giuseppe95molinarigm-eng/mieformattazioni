from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 48, "Lights Out at the Drive-In"

HINTS = ("""“First find when the second picture started, from the program. Then remember that the film didn’t run straight through:
after the break, every scene is late.”""",
         """“Some alibis are in clock time, some in screen time. Turn everything into clock time on the strip, then look at the
moment the truck goes off the bridge.”""")

SOLUTION = """
<div class="sol-head"><span class="n">48</span><span class="t">Lights Out at the Drive-In</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The second picture.</b> 8:20 + 8 (cartoon) + 98 (first picture) + 15 (intermission) = <b>10:21</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The break.</b> The film broke at its minute 31 (10:52) and ran again nine minutes later, from the same
frame (E2). Every scene after minute 31 is nine minutes late: screen minute <i>m</i> is 10:30 + <i>m</i>. The bridge crash, minute 40, came at
<b>11:10</b> — and that is when Lloyd died (E3).</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Suspect</th><th>Covered (clock time)</th><th>At 11:10?</th></tr>
<tr><td style="width:auto"><b>Rex</b></td><td>10:55–11:05 (receipts, cashier)</td><td><b>Free</b></td></tr>
<tr><td style="width:auto">Sal</td><td>11:06–11:15 (receipt, cashier)</td><td>Covered</td></tr>
<tr><td style="width:auto">Mona</td><td>diner fight (10:46) to the end</td><td>Covered</td></tr>
<tr><td style="width:auto">Wally</td><td>the break (10:52) to the motel scene (11:15)</td><td>Covered</td></tr>
<tr><td style="width:auto">Ruby</td><td>phone booth (10:51) to roadblock (11:20)</td><td>Covered</td></tr></table>
<p class="small"><b>The trap.</b> Forget the break and the crash seems to come at 11:01 — when Rex was at the counter and Sal hadn’t yet arrived.
Sal looks guilty; Rex looks safe.</p>
<p class="small"><b>Why there is no other answer.</b> Only one suspect was off the record at 11:10, and the snack bar is a two-minute walk from row 4.</p>
<div class="verdict"><p>Rex Delgado bought a hot dog at 11:05, walked to row 4 and opened the passenger door of Lloyd Pemberton’s Buick just as the
truck went off the bridge — the loudest moment in the picture, which he had seen twice that week and timed. Lloyd owed him eleven thousand dollars
in poker debts and had said, that afternoon, that he didn’t intend to pay. He had built his alibi around a crash at 11:01. Standing at the snack bar, he never noticed that the film had broken.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE.replace("Drive-In", "<span style=\"white-space:nowrap\">Drive-In</span>"), "Summer · Lakeside", "The Starlite Drive-In", "TIMELINE", 4, "Saturday, August 29") + """
<div class="scene">
<p>The Starlite Drive-In on the Carver Junction road closes for the season on the last Saturday of August with a double feature, a cartoon, and
the longest line at the snack bar all year. The sound comes through the car radio, which means that every car in the lot hears every gunshot,
crash and scream at exactly the same moment.</p>
<p>When the lot emptied at the end of the second picture, Lloyd Pemberton was still sitting in his Buick in row 4, dead, with his radio on.</p>
<p>The woman in the next car heard his door, and a cry, at the loudest moment of the second picture. Nobody in a drive-in looks at a watch.
Everybody remembers what was on the screen.</p>
<p class="you">The projectionist hands over his log, a little sheepishly. “You’ll want to know,” he says, “that the second picture broke.”</p>
</div>
<div class="question"><p>At what clock time did Lloyd Pemberton die — and which suspect was free at that moment?</p></div>
<p class="small" style="text-align:left">The suspects: <b>Rex Delgado</b>, <b>Sal Brennan</b>, <b>Mona Fitch</b>, <b>Wally Kim</b> and <b>Ruby Sandoval</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The program and the log") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Tonight’s program</span></div>
<table class="ledger" style="font-size:9pt"><tr><td>8:20</td><td>Show begins: cartoon</td><td>8 min</td></tr>
<tr><td></td><td><i>The Lighthouse Keeper’s Daughter</i></td><td>98 min</td></tr>
<tr><td></td><td>Intermission (countdown clock)</td><td>15 min</td></tr>
<tr><td></td><td><i>Midnight on Route 9</i></td><td>104 min</td></tr></table>
<p class="small" style="margin:0">Each item starts the moment the one before ends.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>The projectionist’s log</span></div>
<p class="typed" style="font-size:9pt">Show on time, 8:20. All smooth to the second picture. <i>Route 9</i> broke at its minute 31 — spliced it in nine
minutes flat, ran it again from the same frame. Nothing else.</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span><i>Midnight on Route 9</i> · the projectionist’s scene sheet · minutes into the picture</span></div>
<table class="ledger"><tr><td>15</td><td>car chase</td><td>40</td><td><b>the truck goes off the bridge</b> — the loudest moment in the picture</td></tr>
<tr><td>25</td><td>fight in the diner</td><td>45</td><td>the motel scene</td></tr>
<tr><td>30</td><td>the phone booth call</td><td>50</td><td>the sheriff’s roadblock</td></tr></table>
<p style="margin:0">The woman in the next car: “His door, and a cry — right as the truck went off the bridge.” Dr. Ashby agrees.</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>The suspects · what others saw</span></div>
<p><b>Rex:</b> snack-bar receipts at <b>10:55</b>, <b>11:00</b> and <b>11:05</b> (register clock, set by the radio); the cashier says he hung around the counter
between them. · <b>Sal:</b> receipt <b>11:06</b>; the cashier says he stayed talking until <b>11:15</b>. · <b>Mona:</b> the couple in row 1 say she sat in their
car from the <b>fight in the diner</b> to the end of the picture. · <b>Wally:</b> the projectionist says he was up in the booth from <b>the moment the film
broke</b> until <b>the motel scene</b>. · <b>Ruby:</b> the gate attendant says she helped him free the jammed gate arm from <b>the phone booth call</b> until
<b>the sheriff’s roadblock</b>.</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>Benny</span></div>
<p>The snack bar is a two-minute walk from row 4; the booth and the gate, about three. The register clock and the projectionist’s clock agree to
the minute.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Route 9", "Rex", "Sal", "Mona", "Wally", "Ruby"], start="10:20", end="11:30", row_h=44, label_every=10)}</figure>
<table class="answer" style="margin-top:6pt"><tr><th>Screen minute</th><th>15</th><th>25</th><th>30</th><th>31 (break)</th><th>40</th><th>45</th><th>50</th></tr>
<tr><td style="height:0.4in">Clock time</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.2in"></div>
<div class="notes-label">Time of death — and the suspect who was free</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
