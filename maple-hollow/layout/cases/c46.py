from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 46, "Heat Wave"

HINTS = ("""“Every glass started with twelve cubes. Work backward from 8:15: the last fifteen minutes melted cubes twice as fast as
the time before. How many cubes went before eight o’clock?”""",
         """“Each pour time matches one order slip. Now set the ice beside what everyone says about where they sat. And look at the
map: which bench backs onto Mr. Whitby’s?”""")

SOLUTION = """
<div class="sol-head"><span class="n">46</span><span class="t">Heat Wave</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Two rates.</b> From 8:00 to 8:15 the air conditioning was off: a cube every 3 minutes, so <b>5 cubes</b>
melted in the blackout in every glass. Before 8:00, one every 6 minutes. A glass with <i>L</i> cubes left lost 12 − <i>L</i> − 5 before eight,
so it was poured 6 × (7 − <i>L</i>) minutes before 8:00.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Seat</th><th>Cubes left</th><th>Melted before 8:00</th><th>Poured</th><th>Order slip</th><th>Says they sat</th></tr>
<tr><td style="width:auto">1W</td><td>1</td><td>6</td><td>7:24</td><td>Fern</td><td>1W ✓</td></tr>
<tr><td style="width:auto">1E</td><td>2</td><td>5</td><td>7:30</td><td>Hollis</td><td>1E ✓</td></tr>
<tr><td style="width:auto"><b>3W</b></td><td>3</td><td>4</td><td>7:36</td><td><b>Lyman</b></td><td><b>stool 1 ✗</b></td></tr>
<tr><td style="width:auto">3E</td><td>6</td><td>1</td><td>7:54</td><td>Odette</td><td>3E ✓</td></tr>
<tr><td style="width:auto">stool 3</td><td>5</td><td>2</td><td>7:48</td><td>Quint</td><td>stool 3 ✓</td></tr>
<tr><td style="width:auto">stool 4</td><td>4</td><td>3</td><td>7:42</td><td>Ines</td><td>stool 4 ✓</td></tr></table>
<div class="step"><span class="s">Step 2</span><p><b>The map.</b> Mr. Whitby was stabbed from directly behind, over the back of his bench (E2). He sat on 2E,
and the only bench whose high back meets 2E is <b>3W</b> — the seat whose glass belongs to <b>Lyman Pell</b>, who says he sat on stool 1.</p></div>
<p class="small"><b>The traps.</b> Use the blackout rate for the whole evening and the glass on 3W seems to have been poured at 7:48 — Quint’s
slip — while three other glasses match no slip at all. Use the slow rate throughout and nothing matches.</p>
<p class="small"><b>Why there is no other answer.</b> Each glass matches exactly one slip, every other suspect sat where they said, and only
3W backs onto the victim.</p>
<div class="verdict"><p>Lyman Pell carried his iced tea to booth 3 at 7:36 and sat with his back to Norris Whitby, who had sold him a lakeside
lot last spring that turned out to be under water every April. When the lights went out he stood, reached over the bench back with the parlor’s
ice pick, and slid onto the empty stool 1 in the dark — forgetting the glass he had left behind him.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "The Scoop", "MAP", 4, "Wednesday, August 26 · 8:00 p.m.") + """
<div class="scene">
<p>On the fifth night of the heat wave, the whole town was at The Scoop, the ice-cream parlor on the Green, because The Scoop has the only air
conditioner on the Green. At eight o’clock it gave up, and so did every light on the block.</p>
<p>The blackout lasted fifteen minutes. When the lights came back on at 8:15, Norris Whitby was slumped in booth 2 with the parlor’s ice pick in
the back of his neck. Everyone else, says Phyllis behind the counter, was exactly where they had been — or swears they were.</p>
<p>Benny, who had been eating a sundae on the end stool, didn’t let anyone touch a thing. Before anything else, he went around the room and
counted the ice left in every glass.</p>
<p class="you">“Ice is a clock,” says Dr. Ashby, “if you know how fast it runs. And tonight it ran at two speeds.”</p>
</div>
<div class="question"><p>Where did each suspect really sit — and who sat behind Norris Whitby?</p></div>
<p class="small" style="text-align:left">The suspects: <b>Fern Gallagher</b>, <b>Hollis Bright</b>, <b>Lyman Pell</b>, <b>Ines Carvalho</b>, <b>Quint Abernathy</b>
and <b>Odette Lamb</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Glasses and seats") + f"""
<figure style="margin-top:0">{parlor_map()}<figcaption>The Scoop, from above · each booth: a west bench, a table, an east bench</figcaption></figure>
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Phyllis · Dr. Ashby</span></div>
<p>Phyllis: “<b>Twelve cubes</b> in every iced tea, poured at the counter. People carry their glasses wherever they like.” Ashby, timing it the
next night: “With the air conditioning on, a cube melts every <b>6 minutes</b>. With it off, in this heat, every <b>3</b>.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Dr. Ashby</span></div>
<p>“Stabbed from directly behind him, over the back of the bench. Whoever did it was sitting with their back to his.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Benny’s count at 8:15</span></div>
<table class="ledger" style="font-size:9pt"><tr><th>Seat</th><th>Cubes left</th><th>Seat</th><th>Cubes left</th></tr>
<tr><td>1W</td><td>1</td><td>3E</td><td>6</td></tr><tr><td>1E</td><td>2</td><td>stool 3</td><td>5</td></tr>
<tr><td>3W</td><td>3</td><td>stool 4</td><td>4</td></tr></table>
<p class="small" style="margin:0">No glass on 2W, stool 1 or stool 2. Mr. Whitby drank coffee.</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Order slips · iced tea</span></div>
<table class="ledger" style="font-size:9pt"><tr><td>7:20</td><td>Abbott (left 7:50)</td><td>7:42</td><td>Carvalho</td></tr>
<tr><td>7:24</td><td>Gallagher</td><td>7:48</td><td>Abernathy</td></tr><tr><td>7:30</td><td>Bright</td><td>7:54</td><td>Lamb</td></tr>
<tr><td>7:36</td><td>Pell</td><td></td><td></td></tr></table>
<p class="small" style="margin:0">Phyllis cleared Mr. Abbott’s glass at 7:52.</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>Where they say they sat</span></div>
<p>Fern: “1W, all evening.” · Hollis: “Across from Fern, on 1E.” · Lyman: “At the counter, stool 1. Somebody must have walked off with my glass in
the dark.” · Ines: “Stool 4.” · Quint: “Stool 3, next to Ines.” · Odette: “Booth 3, east bench, facing the window.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Seat</th><th>Cubes left at 8:15</th><th>Melted in the blackout</th><th>Melted before 8:00</th><th>Poured at</th><th>Whose slip?</th><th>Says they sat</th></tr>
""" + "".join(f'<tr><td style="height:0.42in;width:0.8in">{s}</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>' for s in
              ["1W", "1E", "3W", "3E", "stool 3", "stool 4"]) + """</table>
<div class="notes-label">The bench behind 2E is</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:2in"></div>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
