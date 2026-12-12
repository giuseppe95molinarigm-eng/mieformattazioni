from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 27, "Mud Season"

HINTS = ("""“Mud is soft when it’s warm and hard when it’s frozen. Use Mabel’s log to give each track a period: deep ruts,
faint ruts with frost, faint ruts without.”""",
         """“B and D are both deep — evening or morning? Look at what lies on top of what. Then ask which vehicle was on the
road between eleven and one.”""")

SOLUTION = """
<div class="sol-head"><span class="n">27</span><span class="t">Mud Season</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Four periods.</b> From Mabel’s log (E1): deep ruts were made in soft mud —
before 9 p.m. or after 10 a.m. Faint ruts were made on frozen mud between 9 p.m. and 10 a.m.; if frost fell into them, before 2 a.m.,
and if not, after 3 a.m.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The faint tracks.</b> C has frost in it: <b>9 p.m.–2 a.m.</b> E has none: <b>3–10
a.m.</b></p></div>
<div class="step"><span class="s">Step 3</span><p><b>The deep tracks.</b> D lies on top of E, so it came after 3 a.m.: deep, so
<b>after 10 a.m.</b> B lies under C, so it came before 2 a.m.: deep, so <b>before 9 p.m.</b> A (the sedan) lies under B: before 9 p.m. too.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Track</th><th>Vehicle</th><th>Made</th></tr>
<tr><td>A</td><td style="width:auto">Royce Dunning’s sedan</td><td>before 9 p.m. (stuck)</td></tr>
<tr><td>B</td><td style="width:auto">Mayor Vickery’s Volvo</td><td>before 9 p.m.</td></tr>
<tr><td>C</td><td style="width:auto">Wyatt Brandt’s pickup</td><td><b>9 p.m.–2 a.m.</b></td></tr>
<tr><td>E</td><td style="width:auto">Fern Achterberg’s hatchback</td><td>3–10 a.m.</td></tr>
<tr><td>D</td><td style="width:auto">Gordon Pease’s milk truck</td><td>after 10 a.m.</td></tr></table>
<div class="step"><span class="s">Step 4</span><p><b>The killer.</b> Royce died between 11 p.m. and 1 a.m. Every vehicle came in and went out again
on the same trip (E3). Only one came and went between 9 p.m. and 2 a.m.: <b>Wyatt Brandt’s pickup</b>.</p></div>
<p class="small"><b>The trap.</b> The mayor admits she drove out to argue with Royce about the Old Mill survey. Her track is deep, and it
lies under Wyatt’s: she came and went before the ground froze, while Royce was alive.</p>
<p class="small"><b>Why there is no other answer.</b> The log and the overlaps fix every track to one period, and only one vehicle’s
period covers the time of death.</p>
<div class="verdict"><p>Wyatt Brandt killed Royce Dunning. The surveyor had been hired by a developer from Carver Junction to
map the Old Mill tract, and his stakes ran straight across the sugarbush Wyatt’s grandfather had tapped. When Royce’s car stuck
in the mud, Wyatt found him with a flashlight in the woods, still marking trees. He struck him with a survey stake and drove home.
He had driven Brandt Road ten thousand times. He had never once thought about what time it was.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Brandt Road", "TIMELINE", 3, "A Thursday in April") + """
<div class="scene">
<p>In April the dirt roads of Tamsin Falls turn to pudding by day and set like concrete by night. The town calls it mud season
and plans nothing important until it’s over.</p>
<p>On Friday morning Gordon Pease, driving the milk truck, found a gray sedan sunk to its axles on Brandt Road. Half a mile up
the slope, in the sugarbush, lay its owner, Royce Dunning — a surveyor from Carver Junction — with a blow to the back of his head.
Survey stakes with fresh orange ribbons ran away through the maples.</p>
<p>Dr. Ashby puts the death between eleven at night and one in the morning. Brandt Road is a dead end that runs only to the
sugarbush, and five sets of tire tracks crisscross the mud. Benny has photographed, measured and sketched every one of them, on
his knees, in the cold.</p>
<p class="you">“There’s your timeline,” says Hazel, pointing at the ruts. “Deep, shallow, frosted, one on top of another. The road
froze in the night and thawed in the morning. It was keeping time the whole while.”</p>
</div>
<div class="question"><p>When was each track made — and which vehicle was on Brandt Road when Royce Dunning died?</p></div>
<p class="small" style="text-align:left">Benny matched every track to a vehicle by its tread and width (E2): Royce’s own sedan, <b>Mayor
Lorraine Vickery</b>’s Volvo, <b>Wyatt Brandt</b>’s pickup, <b>Gordon Pease</b>’s milk truck and <b>Fern Achterberg</b>’s hatchback.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The tracks") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Mabel’s weather log · Thursday night</span></div>
<p class="typed">7 pm 41°F, mud soft · 9 pm 32°F, ground freezing — soft mud gone by 9 sharp<br>
2 am to 3 am, hoarfrost falling, settles in every hollow · 3 am clear, no more frost<br>
10 am 33°F, ground thawing — soft again by 10 sharp</p>
<p>“Soft mud takes a deep rut. Frozen mud takes only a faint one.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s track notes</span></div>
<p><b>A</b> deep · Royce’s sedan<br><b>B</b> deep · the mayor’s Volvo<br><b>C</b> faint, frost in the ruts · Wyatt’s pickup<br>
<b>D</b> deep · the milk truck<br><b>E</b> faint, no frost in the ruts · Fern’s hatchback</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Benny’s note</span></div>
<p>Apart from the stuck sedan, every vehicle drove up, turned at the end of the road and drove out again, on the same trip: the in
and out ruts of each are the same. Nobody parked.</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Which track lies on top of which</span></div>
<p>Where two tracks cross, the later one cuts through the earlier.</p>
<p>B cuts through A · C cuts through A · C cuts through B · E cuts through C · D cuts through E · D cuts through B</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>Mayor Lorraine Vickery</span></div>
<p>“Yes, I drove out to see him. I wanted to know who was paying for that survey of the Old Mill tract. He wouldn’t say. I left him
alive and very rude.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Track</th><th>Deep or faint? Frost?</th><th>Possible periods</th><th>Cuts through / cut by</th><th>Made</th></tr>
<tr><td style="height:0.55in;width:0.6in">A</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.55in">B</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.55in">C</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.55in">D</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.55in">E</td><td></td><td></td><td></td><td></td></tr></table>
<div class="card wide" style="margin-top:12pt"><div class="tag"><b>Periods</b><span>From Mabel’s log</span></div>
<p style="line-height:2.3">Before 9 p.m.: ____________ &nbsp;·&nbsp; 9 p.m.–2 a.m.: ____________ &nbsp;·&nbsp; 3–10 a.m.: ____________
&nbsp;·&nbsp; After 10 a.m.: ____________</p></div>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.5in"></div>
<div class="notes-label">The vehicle on the road at the time of death — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
