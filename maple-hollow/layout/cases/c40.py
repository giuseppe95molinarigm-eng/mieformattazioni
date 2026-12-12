from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 40, "The Regatta"

HINTS = ("""“Look at the old crib on the map. Two legs of the course run right past it. How far along each of those legs is it?
Count squares; don’t guess.”""",
         """“On a leg, a boat sails at a steady speed. If the crib is a third of the way along a leg, a boat reaches it a third
of the way through the minutes it took to sail that leg.”""")

SOLUTION = """
<div class="sol-head"><span class="n">40</span><span class="t">The Regatta</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The crib is on two legs.</b> It stands at (6, 8). The leg from B (2, 8) to C (10, 8) passes it
<b>halfway</b> along. The leg from D (4, 11) to the finish (10, 2) runs 6 squares east and 9 south; the crib is 2 east and 3 south of D —
<b>one third</b> of the way.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Who was at the crib at 2:47?</b> At a steady speed, a boat passes the crib halfway through
its B–C leg or one third of the way through its D–finish leg.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Boat</th><th>B → C</th><th>At the crib</th><th>D → finish</th><th>At the crib</th></tr>
<tr><td style="width:auto">Red Fox</td><td>2:30 → 2:36</td><td>2:33</td><td>2:41 → 2:50</td><td>2:44</td></tr>
<tr><td style="width:auto"><b>Wren</b></td><td>2:31 → 2:38</td><td>2:34½</td><td>2:44 → 2:53</td><td><b>2:47</b></td></tr>
<tr><td style="width:auto">Loon</td><td>2:27 → 2:33</td><td>2:30</td><td>2:41 → 2:53</td><td>2:45</td></tr>
<tr><td style="width:auto">Heron</td><td>2:40 → 2:56</td><td>2:48</td><td>3:04 → 3:13</td><td>3:07</td></tr>
<tr><td style="width:auto">Petrel</td><td>2:43 → 2:53</td><td>2:48</td><td>3:02 → 3:11</td><td>3:05</td></tr></table>
<div class="step"><span class="s">Step 3</span><p>Only <b>Wren</b> was at the crib at 2:47. Kittiwake, sailing from B (2:41) toward C, was halfway
there at 2:47 — the two boats met at the crib, exactly as Dr. Ashby saw.</p></div>
<p class="small"><b>The traps.</b> Assume the crib is halfway along D–finish too and Loon (2:41 → 2:53) arrives at 2:47. Heron and Petrel were on the
same leg as Kittiwake, close behind her, but still 50 and 80 yards short of the crib.</p>
<p class="small"><b>Why there is no other answer.</b> At a steady speed on straight legs, every boat’s position at 2:47 is fixed, and only one is
at the crib.</p>
<div class="verdict"><p>Garrett Lowe, sailing Wren, brought her alongside Kittiwake at the crib, where the stone pier hid them from the
committee launch, and struck Spencer Whitcomb with a boat hook. Spencer had bought the marina from under him in the spring. Garrett finished
fourth and was the first to offer his condolences.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "Lake Tamsin", "MAP", 4, "Sunday, July 19") + """
<div class="scene">
<p>The Tamsin Falls Yacht Club — eleven members, one clubhouse, no yachts — sails its summer regatta every third Sunday in July. Six
small boats, one sailor each, race once around the buoys and back to the finish.</p>
<p>Only five finished. The sixth, Kittiwake, was found drifting south of the course with her sail flapping and her skipper, Spencer
Whitcomb, dead in the bottom of the boat. Dr. Ashby says he was struck on the back of the head with something hard and hooked.</p>
<p>The committee launch watched the whole race from the start line, but the old crib — the stone footing of a pier that washed away in
1938 — blocks the view of a stretch of the course. And on Heron Point, as luck would have it, Dr. Ashby himself was watching for
ospreys, with his birding log open on his knee.</p>
<p class="you">“I saw them,” he says unhappily. “Two boats, touching, by the crib. I thought someone was handing over a sandwich.”</p>
</div>
<div class="question"><p>Which boat was beside Kittiwake at the old crib — and who was sailing it?</p></div>
<p class="small" style="text-align:left">The other five: <b>Red Fox</b> (Pauline Driscoll), <b>Wren</b> (Garrett Lowe), <b>Loon</b> (Hugo
Sorensen), <b>Heron</b> (Delia Okafor) and <b>Petrel</b> (Max Kowalczyk).</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The course, the marks, the log") + f"""
<figure style="margin-top:0">{regatta_map()}<figcaption>The regatta course · start at 2:00 for every boat · F → A → B → C → D → finish</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Race committee · times each boat rounded each mark</span></div>
<table class="ledger"><tr><th>Boat</th><th>A</th><th>B</th><th>C</th><th>D</th><th>Finish</th></tr>
<tr><td>Kittiwake</td><td>2:22</td><td>2:41</td><td colspan="3">— did not round C —</td></tr>
<tr><td>Red Fox</td><td>2:16</td><td>2:30</td><td>2:36</td><td>2:41</td><td>2:50</td></tr>
<tr><td>Wren</td><td>2:18</td><td>2:31</td><td>2:38</td><td>2:44</td><td>2:53</td></tr>
<tr><td>Loon</td><td>2:14</td><td>2:27</td><td>2:33</td><td>2:41</td><td>2:53</td></tr>
<tr><td>Heron</td><td>2:21</td><td>2:40</td><td>2:56</td><td>3:04</td><td>3:13</td></tr>
<tr><td>Petrel</td><td>2:22</td><td>2:43</td><td>2:53</td><td>3:02</td><td>3:11</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>The race officer</span></div>
<p>“Each boat sails straight from mark to mark, and holds a <b>steady speed along each leg</b> — the wind was dead even today. Nobody
left the course; we’d have seen it.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Dr. Ashby’s birding log</span></div>
<p class="typed" style="font-size:9pt">2:31 Common loon, pair, off Heron Pt.<br>2:47 Osprey dives — takes a perch — right beside the old crib.
Kittiwake and another boat touching there.<br>2:52 Kittiwake alone, sail loose, drifting S.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<div class="notes-label">The crib lies on these legs, this far along</div><div class="notes" style="height:0.6in"></div>
<table class="answer" style="margin-top:8pt"><tr><th>Boat</th><th>First leg past the crib: times</th><th>Reaches the crib</th><th>Second leg past the crib: times</th><th>Reaches the crib</th></tr>
""" + "".join(f'<tr><td style="height:0.42in;width:1in">{b}</td><td></td><td></td><td></td><td></td></tr>' for b in
              ["Kittiwake", "Red Fox", "Wren", "Loon", "Heron", "Petrel"]) + """</table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.6in"></div>
<div class="notes-label">The boat at the crib at 2:47 — and its skipper</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
