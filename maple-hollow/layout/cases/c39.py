from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 39, "Fourth of July"

HINTS = ("""“A video that starts late can begin with the boom of a rocket whose flash it never caught. Don’t pair the first flash
with the next boom — look for the one long gap, three and a half seconds, in both lists.”""",
         """“Once you know where the three phones were, try each blanket. A shot from there would reach each phone a certain
number of seconds later. Only one blanket gives the same firing time for all three.”""")

SOLUTION = """
<div class="sol-head"><span class="n">39</span><span class="t">Fourth of July</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Where were the phones?</b> The firing script has one long gap: 3½ seconds, between
rockets 3 and 4. Find the same 3½-second gap among each video’s booms, and you know which boom belongs to which rocket.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Video</th><th>The 3½-second gap in the booms</th><th>Belongs to rockets</th><th>Delay</th><th>Distance</th></tr>
<tr><td style="width:auto">Benny</td><td>6.5 → 10</td><td>3 → 4 (6 → 9.5)</td><td>0.5 s</td><td>550 ft</td></tr>
<tr><td style="width:auto">Gus</td><td>8 → 11.5</td><td>3 → 4</td><td>2 s</td><td>2,200 ft</td></tr>
<tr><td style="width:auto">Teddy</td><td>10 → 13.5</td><td>3 → 4</td><td><b>4 s</b></td><td><b>4,400 ft</b></td></tr></table>
<div class="step"><span class="s">Step 2</span><p><b>Where was the gun?</b> The crack reached Teddy first (20.5 s), then Gus (21.5), then
Benny (23.0). A shot between Gus and Teddy reaches Gus one second after Teddy only if it is 550 feet nearer Teddy’s side of the midpoint
(3,300 ft): <b>3,850 feet</b>. Check: fired at 20.0 s, it reaches Teddy (550 ft away) at 20.5, Gus (1,650 ft) at 21.5 and Benny
(3,300 ft) at 23.0. No other spot on the Walk fits all three.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Whose blanket?</b> The blanket at 3,850 feet is <b>Reggie Vance’s</b>.</p></div>
<p class="small"><b>The traps.</b> Pair Teddy’s first flash with the boom right after it and her phone seems to be 1,100 feet out — and the three
cracks can’t be made to agree. And Ned lay nearest Celeste’s blanket, but the shot came from 330 feet up the Walk.</p>
<p class="small"><b>Why there is no other answer.</b> Each video fits the firing script at only one delay, and the three cracks fit only one
point on the Walk.</p>
<div class="verdict"><p>Reggie Vance shot Ned Corrigan with a target pistol, timed to the last rocket of the finale — he had the firing script,
because he had helped Ned load the barge. Ned had been the only witness when Reggie’s boat “drifted” into the marina fuel dock last August,
and the insurance check had just cleared. Reggie had counted on the boom to cover the crack. He had not counted on sound taking its time.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "The Lake Walk", "TIMELINE", 4, "Saturday, July 4 · 9:41 p.m.") + """
<div class="scene">
<p>Half of Tamsin Falls watches the fireworks from blankets along the Lake Walk, the straight gravel path that runs from the boat launch
out to the point. The barge is moored just off the launch. The show ends, as it has since 1958, with a finale of seven big rockets
fired from a script.</p>
<p>When the lights came up, Ned Corrigan, who had loaded the barge that afternoon, was lying on his blanket with a bullet in his back.</p>
<p>Nobody heard a shot. Everybody heard the finale. But three phones were recording, and on each of them, among the booms, there is one
sharp crack that doesn’t sound like a rocket.</p>
<p class="you">“Three phones, three cracks,” says Dr. Ashby. “Sound is slow, Chief. It tells you how far it came. Find out how far each
phone was from the barge, and the rest is arithmetic.”</p>
</div>
<div class="question"><p>How far along the Walk was each phone — and from whose blanket was the shot fired?</p></div>
<p class="small" style="text-align:left">On blankets along the Walk: <b>Orrin Blackwood</b>, <b>Dwight Pomeroy</b>, <b>Celeste Arnaud</b>,
<b>Reggie Vance</b> and <b>Mavis Teague</b>. The phones belonged to Benny, Gus and Teddy, and each was somewhere on the Walk.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The finale on three phones") + f"""
<figure style="margin-top:0">{lake_walk()}<figcaption>The Lake Walk · blankets as Benny measured them · phones not marked</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Dr. Ashby</span></div>
<p>“Light reaches you at once. <b>Sound covers 1,100 feet each second.</b> A rocket bursts right over the barge, so the delay between its flash
and its boom tells you how far you are from the barge. The phones keep network time to the tenth of a second, and all three agree.”</p></div>
<div class="card wide"><div class="tag"><b>E2</b><span>The firing script · seconds after 9:41:00 · each rocket flashes the instant it is fired</span></div>
<table class="ledger"><tr><th>Rocket</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>
<tr><th>Flash</th><td>0</td><td>3</td><td>6</td><td>9.5</td><td>12</td><td>15</td><td>17</td></tr></table></div>
<div class="card wide"><div class="tag"><b>E3</b><span>The three videos · seconds after 9:41:00</span></div>
<table class="ledger"><tr><th>Phone</th><th>Recording from</th><th>Booms heard on the video</th><th>The crack</th></tr>
<tr><td>Benny</td><td>0</td><td>0.5 · 3.5 · 6.5 · 10 · 12.5 · 15.5 · 17.5</td><td><b>23.0</b></td></tr>
<tr><td>Gus</td><td>5</td><td>5 · 8 · 11.5 · 14 · 17 · 19</td><td><b>21.5</b></td></tr>
<tr><td>Teddy</td><td>2</td><td>4 · 7 · 10 · 13.5 · 16 · 19 · 21</td><td><b>20.5</b></td></tr></table>
<p class="small" style="margin:0">Every phone shows every flash that happened after it started recording.</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Benny</span></div>
<p>The Walk is dead straight. Distances are measured along it from the launch. Nobody on a blanket moved during the finale — each of
them says so, and their neighbors agree.</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Dr. Ashby, later</span></div>
<p>“Fired from some way off — no powder on his shirt. A small-bore pistol. He died within a minute.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Phone</th><th>First boom on the video belongs to rocket…</th><th>Delay (s)</th><th>Distance from the barge (ft)</th></tr>
<tr><td style="height:0.45in;width:1in">Benny</td><td></td><td></td><td></td></tr>
<tr><td style="height:0.45in">Gus</td><td></td><td></td><td></td></tr>
<tr><td style="height:0.45in">Teddy</td><td></td><td></td><td></td></tr></table>
<table class="answer" style="margin-top:8pt"><tr><th>If fired from…</th><th>Feet to Benny</th><th>Feet to Gus</th><th>Feet to Teddy</th><th>Firing time from each crack</th><th>All the same?</th></tr>
""" + "".join(f'<tr><td style="height:0.4in;width:1.25in">{s}</td><td></td><td></td><td></td><td></td><td></td></tr>' for s in
              ["Orrin · 1,650", "Dwight · 2,750", "Celeste · 3,300", "Reggie · 3,850", "Mavis · 4,950"]) + """</table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.4in"></div>
<div class="notes-label">The shooter</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
