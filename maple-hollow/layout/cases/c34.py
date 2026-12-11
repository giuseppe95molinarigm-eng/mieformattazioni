from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

HINTS = ("""“Amos wrote every time from his wall clock. Benny’s watch tells you whether to trust it.”""",
         """“Correct every ledger time by the same amount, and mark the draws, the snow and the flicker before you
place a single visitor. The gaps between them will do the rest.”""")

SOLUTION = """
<div class="sol-head"><span class="n">34</span><span class="t">The Last Boil</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Correct the clock.</b> At 10:20 and again at 11:20 by Benny’s watch, the wind-up wall clock read
fifteen minutes behind (F1): it ran <b>15 minutes slow</b> all evening, flicker or no flicker. Every ledger time (F2) moves
forward 15 minutes. The draws began at <b>8:00, 8:20, 8:40, 9:00, 9:20 and 9:40</b>. Amos was alive and working from 9:40
to 9:42. The draw due at 10:00 was never written.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Place each visitor</b> (each stayed 10 to 15 minutes, F5).</p></div>
<div class="why-not">
<p><b>Hollis</b> saw no snow at all, so he left before 8:30 (F3, F6). He watched a draw, so he was there for the 8:00 or the
8:20 draw. <i>Window: 7:45 to 8:28.</i></p>
<p><b>June</b> was inside when the snow began at 8:30 (F7). She saw no draw, so she arrived after the 8:20 draw ended and
left before the 8:40 one. <i>Window: 8:23 to 8:39.</i> Hollis had left before 8:30 and June was there at 8:30, so Hollis
came first.</p>
<p><b>Lorraine</b> was inside for the 9:00 flicker (F4, F8). <i>Window: 8:46 to 9:14.</i></p>
<p><b>Pete</b> arrived after the snow stopped at 9:10 (F9) and saw no draw. A stay of ten minutes or more can’t fit between
9:10 and the 9:20 draw, so he arrived after that draw ended — 9:23 or later. He was home at 9:50 (F10) after at least 12
minutes on the trail, so he left by 9:38. <i>Window: 9:23 to 9:38.</i></p>
<p><b>Ada</b> paid for coffee in the village at 9:33 (F11) and needed at least 10 minutes to drive up: she arrived at 9:43
or later.</p>
</div>
<div class="step"><span class="s">Step 3</span><p><b>The order is fixed:</b> Hollis, then June, then Lorraine, then Pete, then Ada. Amos was drawing
syrup at 9:40. Pete was gone by 9:38. Ada arrived at 9:43 or later — and no one else came (F5). She is the only visitor who
could have been with Amos after his last draw.</p></div>
<p class="small"><b>The trap.</b> Read the ledger at face value and Amos seems last seen alive at 9:25. Pete — who could have
stayed until 9:38, and left his warm thermos behind — then becomes a suspect alongside Ada. The fifteen-minute correction
clears him: Amos was still drawing syrup two minutes after Pete had gone.</p>
<p class="small"><b>Why there is no other answer.</b> The facts allow only one order of arrival out of the 120 possible, and in
every timing that fits them, Ada alone is present after the 9:40 draw. Everything in F12 points to motive, never to opportunity.</p>
<div class="verdict"><p>Ada Moreau killed Amos Vickery. For two seasons she had been cutting cheap syrup into the co-op’s Grade A
and pocketing the difference. Amos tasted her “sample jar” and told her he was calling the state inspector in the morning.</p></div>
</div>"""


def render(P):
    page(case_header(34, "The Last Boil", "Sugaring Season · Mud &amp; Maple", "Vickery Sugarhouse", "TIMELINE", 3, "A Friday night in March") + f"""
    <div class="scene">
    <p>When the sap runs, the Vickery Sugarhouse never sleeps. For fifty springs, old Amos Vickery — the mayor’s cousin, and the
    most stubborn man in three counties — had stood at his wood-fired evaporator through the long March nights, drawing off
    fresh syrup every twenty minutes and writing down every draw in a battered ledger.</p>
    <p>On Friday night, the draws stopped. At 10:20, Officer Castellanos noticed that the column of steam above the sugarhouse
    had thinned to nothing. He drove up the dead-end road and found Amos on the floor beside the evaporator, an old wooden sap
    mallet on the boards next to him. The last batch had scorched in the pan.</p>
    <p>Amos had five visitors that night and quarreled with every one of them. <b>Hollis Brandt</b>, his neighbor, wanted the
    boundary moved twelve feet. <b>June Tuttle</b>, his fiancée of thirty-one years, had come to give back the ring. <b>Lorraine
    Vickery</b>, his cousin and heir, wanted him to sell the sugar bush to a resort developer. <b>Pete Szymanski</b>, his hired
    hand, wanted his back pay. And <b>Ada Moreau</b>, buyer for the Hollow Valley Syrup Co-op, had come about “a quality issue.”</p>
    <p class="you">Chief Dunmore spreads Benny’s notes across the hood of her Buick. “Every one of them swears Amos was alive and
    cussing when they left,” she says. “Benny took all five statements tonight, before anybody knew about the ledger, the clock
    or Mabel’s weather log — so they had no reason to lie about the snow, the lights or the syrup. It’s the ‘alive and cussing’
    part I don’t buy.”</p>
    </div>
    <div class="question"><p>In what order did the five visitors arrive — and which of them was with Amos after the last moment
    he is known to have been alive?</p></div>
    <figure>{sugarhouse_map()}<figcaption>The only two ways to the sugarhouse: Sugarhouse Road and the snowmobile trail</figcaption></figure>
    """, P, "Case 34", (34, "story"))

    page(cont_header(34, "The Last Boil", "The facts") + """
    <div class="evidence">
    <div class="card wide"><div class="tag"><b>F1</b><span>Benny’s notebook · the wall clock</span></div>
    <p class="benny">Reached sugarhouse 10:20 p.m. by my watch (set by radio at 6 p.m.). Wall clock reads 10:05. Wind-up
    pendulum, no plug — power can’t touch it. At 11:20 by my watch it read 11:05.</p>
    <p>Lorraine: “That clock keeps perfect time. Just never the right time. Like Amos.”</p></div>
    <div class="card wide"><div class="tag"><b>F2</b><span>Amos’s boil ledger, Friday</span></div>
    <p>Every twenty minutes Amos began a draw and logged the time it <i>began</i>, off the wall clock. A draw takes two
    minutes; no one else ever did one. Every entry is in his own hand.</p>
    <table class="ledger"><tr><th>Draw</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr>
    <tr><td>Time</td><td>7:45</td><td>8:05</td><td>8:25</td><td>8:45</td><td>9:05</td><td>9:25</td><td style="font-family:var(--serif);font-style:italic;font-size:9pt">never written</td></tr></table></div>
    <div class="card"><div class="tag"><b>F3</b><span>Mabel’s weather log</span></div>
    <p class="typed">Snow began 8:30 p.m. Stopped 9:10 p.m.</p>
    <p>Mabel sets the library clock by the radio every morning.</p></div>
    <div class="card"><div class="tag"><b>F4</b><span>Hollow Valley Electric</span></div>
    <p class="typed">Power flicker, all of Sugarhouse Road: 9:00 p.m. exactly.</p></div>
    <div class="card wide"><div class="tag"><b>F5</b><span>The Chief’s summary</span></div>
    <p>“Fifteen minutes and out,” was Amos’s rule: each visitor came once, alone, and stayed 10 to 15 minutes; none saw
    another. No one else came, by road or trail. <b>Travel, at least:</b> Copper Kettle to sugarhouse 10 min
    by car; sugarhouse to Szymanski farm 12 min by snowmobile.</p></div>
    <div class="card"><div class="tag"><b>F6</b><span>Hollis Brandt</span></div>
    <p>“He drew off a batch right in front of me while I was talking. There wasn’t a flake of snow on the ground, coming or going.”</p></div>
    <div class="card"><div class="tag"><b>F7</b><span>June Tuttle</span></div>
    <p>“It started snowing while I was inside — big flakes past the window. He didn’t draw any syrup while I was there.”</p></div>
    <div class="card"><div class="tag"><b>F8</b><span>Lorraine Vickery</span></div>
    <p>“The lights flickered while I was there, and Amos cursed the power company for a full minute.”</p></div>
    <div class="card"><div class="tag"><b>F9</b><span>Pete Szymanski</span></div>
    <p>“The snow had already stopped when I pulled up. He didn’t draw any syrup while I was there.” Pete rode straight home.</p></div>
    <div class="card"><div class="tag"><b>F10</b><span>Mrs. Szymanski</span></div>
    <p>“Pete walked in the kitchen door just as the radio played the farm-report jingle.”</p>
    <p class="benny">Farm report: 9:50 sharp.</p></div>
    <div class="card"><div class="tag"><b>F11</b><span>Copper Kettle receipt · Gus</span></div>
    <p>Coffee to go, <b>9:33 p.m.</b>, paid by Ada Moreau. Gus: “She said she was heading straight up to the sugarhouse.”</p>
    <p class="benny">Register clock agrees with my watch.</p></div>
    <div class="card wide"><div class="tag"><b>F12</b><span>Found in the sugarhouse</span></div>
    <p>Pete’s thermos (still warm) · June’s ring · a surveyor’s stake initialed “H.B.” · a co-op sample jar marked “A.M.” ·
    an unsigned letter to a resort developer, in Lorraine’s hand.</p></div>
    </div>
    """, P + 1, "Case 34 · Facts", (34, "evidence"))

    page(cont_header(34, "The Last Boil", "Timeline worksheet") + f"""
    <p class="small" style="margin-bottom:2pt">Mark the snow, the flicker and each syrup draw, then fit each visitor into the gaps.
    Big ticks every 5 minutes, small ticks every minute.</p>
    <figure style="margin-top:0">{timeline_svg(["Snow", "Lights", "Syrup draws", "Hollis", "June", "Lorraine", "Pete", "Ada", ""], start="7:45", end="10:15", row_h=40)}</figure>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.3in;margin-top:4pt">
    <div><div class="notes-label" style="margin-top:0">Order of arrival</div>
    <table class="answer"><tr><td>1st</td><td></td></tr><tr><td>2nd</td><td></td></tr><tr><td>3rd</td><td></td></tr><tr><td>4th</td><td></td></tr><tr><td>5th</td><td></td></tr></table></div>
    <div><div class="notes-label" style="margin-top:0">Amos was last known alive at</div><div class="notes" style="height:0.34in"></div>
    <div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
    <div class="notes-label">Notes</div><div class="notes" style="height:0.68in"></div></div>
    </div>
    """, P + 2, "Case 34 · Worksheet", (34, "worksheet"))
    notes_page(34, P + 3)

