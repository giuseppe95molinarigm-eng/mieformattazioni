from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 17, "The Plow Route"

HINTS = ("""“The car sits on top of one pass and under the next. Work out when the plow went over that exact spot each time —
and read Moose’s fuel slip.”""",
         """“The window runs from 2:22 to 3:32. For each driver, find a gap long enough to drive to Quarry Road, spend five
minutes ramming, and drive on to the next place they were seen.”""")

SOLUTION = """
<div class="sol-head"><span class="n">17</span><span class="t">The Plow Route</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The plow’s timetable.</b> At 4 minutes a mile, one loop (10 miles) takes 40
minutes. The car is half a mile into Quarry Road, 5½ miles into the loop: 22 minutes. First pass: <b>2:22</b>. The loop ends at
2:40, Moose refuels until 3:10 (E3), and the second pass reaches the spot at <b>3:32</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The window.</b> The tire tracks run on the scraped surface of the first pass, and
the car lies under the berm of the second (E2). It went into the ditch between <b>2:22 and 3:32</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Each driver.</b> The pusher needed to drive to the spot, spend 5 minutes there,
and drive on (E4).</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Driver</th><th>Free gap</th><th>Needs</th><th>At the spot in the window?</th></tr>
<tr><td style="width:auto">Dale</td><td>3:10–3:40</td><td>15 + 5 + 20 = 40 min</td><td>No — 30 min isn’t enough</td></tr>
<tr><td style="width:auto">Bonnie</td><td>3:05–3:40</td><td>10 + 5 + 10 = 25 min</td><td><b>Yes</b> — there 3:15 to 3:20</td></tr>
<tr><td style="width:auto">Hal</td><td>2:00–2:24</td><td>8 + 5 + 8 = 21 min</td><td>No — must leave the spot by 2:16</td></tr>
<tr><td style="width:auto">Wanda</td><td>2:50–3:00</td><td>12 + 5 + 6 = 23 min</td><td>No — 10 min isn’t enough</td></tr></table>
<p class="small"><b>The traps.</b> Forget the refuel and the second pass seems to come at 3:02: then nobody could have done it,
and you know something is wrong. Ignore the tracks on the scraped surface and Hal could have pushed the car at 2:08 — but at
2:08 Quarry Road hadn’t been plowed yet.</p>
<p class="small"><b>Why there is no other answer.</b> Every driver except Bonnie is confirmed by records too close together to
reach Quarry Road inside the window.</p>
<div class="verdict"><p>Bonnie Kearns killed Vince Harlow. She signed off her hospital shift at 3:05, met Vince where he’d
stopped on Quarry Road to wait out the storm — he had come to collect the money he’d lent her husband, and he wanted it
tonight — and when he turned his back she hit him with a tire iron. Then she rammed his car into the ditch with her husband’s
plow truck and stopped for gas on the way home. Moose’s second pass buried it neatly. She had counted on the snow. She hadn’t
counted on Moose being hungry.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Quarry Road", "TIMELINE", 2, "A Tuesday night in late December") + """
<div class="scene">
<p>When the snow comes sideways, Moose Gallagher drives the town plow all night, and he drives it the same way every time:
the same loop, the same speed, the same stop for fuel and a doughnut. He has done it for nineteen winters and he has
never once been late with the Main Street run.</p>
<p>At 5:15 on Wednesday morning, on his fourth loop, the plow’s blade struck something in the ditch on Quarry Road. It was a
blue sedan, half buried under the bank of snow the plow throws up. Inside was Vince Harlow, a moneylender from Carver
Junction, dead of a blow to the head.</p>
<p>The car’s rear bumper had two deep dents in it, the size and shape of a plow-truck push bar. Somebody had rammed it into
the ditch. In Tamsin Falls, four people own a pickup with a push bar, and all four owed Vince money.</p>
<p class="you">“Moose’s plow went over that spot again and again,” says Hazel. “The snow keeps a record of every pass. Work out
when the car went in, and then see who could have been there.”</p>
</div>
<div class="question"><p>Between what times was the car pushed into the ditch — and which driver could have done it?</p></div>
<p class="small" style="text-align:left">The four drivers are <b>Dale Ruskin</b>, who runs the tow company; <b>Bonnie Kearns</b>, a
night nurse; <b>Hal Petty</b>, a dairy farmer; and <b>Wanda Szabo</b>, who bakes the Copper Kettle’s doughnuts.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The plow log") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Moose’s plow log</span></div>
<p class="typed">Left depot 2:00 a.m. sharp. 4 min a mile, steady — always.<br>
Loop: Main St 2 mi · Mill Rd 3 mi · Quarry Rd 1½ mi · Ridge Rd 2½ mi · back to depot 1 mi.<br>
Loops run back to back unless I stop.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s note at the ditch</span></div>
<p>The car is <b>½ mile</b> along Quarry Road from the Mill Road end. Its tracks run on the scraped surface of the first pass.
The car lies under the berm thrown up by the second pass — and only the second.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Depot fuel slip</span></div>
<p>Plow No. 1, Moose Gallagher. Fueled after loop 1. In <b>2:40</b>, out <b>3:10</b> (“and a doughnut”).</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Dr. Ashby and Benny</span></div>
<p>Ramming a car off the road with a push bar — two blows, and backing up between them — takes at least <b>5 minutes</b> at
the spot. Driving times to the spot on Quarry Road, in that storm: dispatch office 15 min · Dale’s house 20 min · hospital 10 min ·
Sunoco 10 min · Grange Hall 8 min · Hal’s farm 8 min · Wanda’s house 12 min · Copper Kettle 6 min.</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>The records</span></div>
<p><b>Dale:</b> on the tow-dispatch radio from the office, every few minutes, 2:00 to 3:10; his wife saw him walk in at home at
3:40. <b>Bonnie:</b> on shift at the hospital all night until she signed out at 3:05; Sunoco receipt 3:40. <b>Hal:</b> at the
Grange poker game until 2:00 (five players); his barn camera shows him home from 2:24 on. <b>Wanda:</b> on the phone at home
1:30 to 2:50 (exchange log); Gus saw her arrive at the Kettle at 3:00, and she was there until dawn.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + f"""
<div class="card wide" style="margin-bottom:8pt"><div class="tag"><b>Calc</b><span>When did the plow pass the car?</span></div>
<p style="line-height:2.2">Miles to the car each loop: ______ × 4 min = ______ min. &nbsp; First pass: ______ &nbsp; Loop ends: ______<br>
Second loop starts: ______ &nbsp; Second pass: ______ &nbsp; → The car went in between ______ and ______</p></div>
<figure style="margin-top:0">{timeline_svg(["Plow", "Dale", "Bonnie", "Hal", "Wanda"], start="1:30", end="4:00", row_h=46, label_every=15)}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>Driver</th><th>Free gap</th><th>Minutes needed</th><th>At the spot inside the window?</th></tr>
<tr><td style="width:1.2in">Dale</td><td></td><td></td><td></td></tr><tr><td>Bonnie</td><td></td><td></td><td></td></tr>
<tr><td>Hal</td><td></td><td></td><td></td></tr><tr><td>Wanda</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
