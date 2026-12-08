"""Build the sample-case booklet: HTML -> PDF (8.5 x 11 in) with Playwright/Chromium.

    python3 layout/build.py
"""
import pathlib
import subprocess
from parts import (ICONS, leaves, case_header, cont_header, folio, logic_grid, alibi_board, timeline_svg)
from figures import harvest_hall, inn_plan, sugarhouse_map, town_map

HERE = pathlib.Path(__file__).parent
OUT_HTML = HERE / "samples.html"
OUT_PDF = HERE.parent / "samples" / "Maple_Hollow_Sample_Cases.pdf"

pages = []


def page(body, n, folio_text, verso=None):
    if verso is None:
        verso = (n % 2 == 0)
    pages.append(f'<section class="page{" verso" if verso else ""}">{body}{folio(n, folio_text) if n else ""}</section>')


# ------------------------------------------------------------------ front matter
page(f"""
<div class="half-title">
  <div class="kicker">A Year of Cozy Crime</div>
  <h1><i>Murder in</i>Maple Hollow</h1>
  <div class="sub">50 Cozy Murder Mystery Logic Puzzles for Adults</div>
  <div style="margin-top:22pt;width:60pt">{ICONS['MAP'].replace('stroke-width="1.6"','stroke-width="1.1"')}</div>
  <div class="proof">Interior proof · Sample cases 3, 18 &amp; 34<br>Trim 8.5 × 11 in · black &amp; white</div>
</div>""", 0, "", verso=False)

page(f"""
<div class="cont-head"><span><b>Welcome to Maple Hollow</b></span><span>Pop. 2,317</span></div>
<p>Maple Hollow sits in a fold of the northern hills where the Tamsin River slows down long enough to turn an old mill
wheel. The town has one traffic light (which nobody obeys), one diner (which everybody visits), a weekly newspaper that
prints the police log on page one, and a sugarhouse that has been boiling sap every March since before the Revolution — or
so the Vickery family says.</p>
<p>You arrived in September to settle the estate of your great-aunt, Winifred “Winnie” Marsh, town clerk for forty-one
years, who died last Halloween in her armchair at 14 Larkspur Lane. Heart failure, said the certificate. You inherited her
house, her disapproving orange cat, and a shoebox of notes labeled, in her neat clerk’s hand, <i>THINGS THAT DON’T ADD UP</i>.</p>
<figure style="margin-top:12pt">{town_map()}<figcaption>Maple Hollow and its surroundings (not to scale)</figcaption></figure>
<h3 class="line">Who’s who</h3>
<div class="suspects" style="font-size:8.9pt">
<div><b>Chief Hazel Dunmore</b><br>Runs a three-person police department from the Town Hall basement. Believes in timetables, not hunches.</div>
<div><b>Officer Benny Castellanos</b><br>Her deputy. Sets his watch by the radio every evening and writes everything down.</div>
<div><b>Mabel Thistlewood</b><br>Retired librarian, keeper of the town weather log, Winnie’s best friend for sixty years.</div>
<div><b>Gus Ferraro</b><br>Owner of the Copper Kettle. “A receipt is a promise.” Has strong opinions about raisins.</div>
<div><b>Teddy Pruitt</b><br>Editor, reporter and delivery driver of the <i>Maple Hollow Gazette</i>. Never off the record.</div>
<div><b>Dr. Nathan Ashby</b><br>Town doctor and county medical examiner. Explains the science, so you don’t have to know it.</div>
<div><b>Mayor Lorraine Vickery</b><br>Heir to the Vickery Sugarhouse. Polished, ambitious, at war with the Gazette.</div>
<div><b>Cornelius Fairweather</b><br>Antiques dealer, Historical Society treasurer. Quick with a story and a cup of tea.</div>
</div>
""", 2, "Welcome")

page(f"""
<div class="cont-head"><span><b>Before You Begin</b></span><span>How to investigate</span></div>
<h3 class="line">The house rules</h3>
<p>Every case in this book can be solved with the page in front of you and a pencil. No chemistry degree, no trivia, no
guessing what the author had in mind. If a fact matters, someone in Maple Hollow says it out loud — usually Dr. Ashby.</p>
<ol class="clues">
<li><b>Read the scene, then the Question.</b> The Question tells you exactly what a complete answer looks like.</li>
<li><b>Trust the record.</b> Receipts, logs, tickets, phone records, and the words of people who are not suspects are true.</li>
<li><b>Don’t trust every clock.</b> When a clock or watch is wrong, the case always gives you a way to find out by how much.</li>
<li><b>Suspects may lie</b> — unless the case tells you which parts of their stories have been confirmed.</li>
<li><b>Use the worksheet.</b> Each case comes with the tool that suits it: a grid, a timeline, an alibi board, or a map.</li>
<li><b>Check yourself</b> in <i>Case Files Closed</i> at the back. Each solution walks through the reasoning step by step and
shows why every other suspect is ruled out.</li>
</ol>
<h3 class="line">Reading the case headers</h3>
<div class="legend">
  <div>{ICONS['GRID']}<span><b>Logic Grid</b>Match people to things, places and times.</span></div>
  <div>{ICONS['TIMELINE']}<span><b>Timeline</b>Put events in order and pin down the minutes.</span></div>
  <div>{ICONS['ALIBI']}<span><b>Alibi</b>Who was confirmed where — and when?</span></div>
  <div>{ICONS['MAP']}<span><b>Map</b>Positions, paths and lines of sight.</span></div>
  <div>{ICONS['WITNESS']}<span><b>Witness</b>Some statements are true, some are not.</span></div>
  <div>{ICONS['EVIDENCE']}<span><b>Evidence</b>Follow a chain of objects and records.</span></div>
</div>
<p class="small"><span class="case-meta" style="text-align:left"><span class="leaves">{leaves(1)}</span></span> about 10 minutes ·
<span class="case-meta"><span class="leaves">{leaves(2)}</span></span> about 20 ·
<span class="case-meta"><span class="leaves">{leaves(3)}</span></span> 30–40 ·
<span class="case-meta"><span class="leaves">{leaves(4)}</span></span> an hour or so.</p>
<h3 class="line">Winnie’s shoebox</h3>
<p>Some details in these pages have nothing to do with the case at hand. Your great-aunt would have noticed them anyway.
When you reach Case 50, you’ll be sent back to the cases where they appeared — so don’t throw anything away.</p>
""", 3, "Before you begin")

# ------------------------------------------------------------------ CASE 3
page(case_header(3, "A Slice of Spite", "Autumn · The Leaves Fall", "Harvest Hall", "GRID", 1, "The Harvest Fair") + """
<div class="scene">
<p>For twenty-two years, Judge Homer Kettleby had presided over the Harvest Fair pie contest with a silver fork, a stack
of scorecards, and an iron rule against ever giving a ribbon to anything with raisins in it. He had made enemies of half
the bakers in the county. This year, one of them did something about it.</p>
<p>Between the third slice and the fourth, the judge took a long sip of tea, set down his fork, and slumped across his
scorecards. “It wasn’t the pie,” Dr. Ashby told Chief Dunmore
a few minutes later, sniffing the judge’s cup. “Something went into this tea, and it wasn’t sugar.”</p>
<p>Gus Ferraro, who had spent the afternoon wrestling the hall’s ancient tea urn, remembered the moment. “One of the four
finalists brought him a fresh cup, ten minutes before he went down. Didn’t see a face — but I saw the apron. Bright red.” At the first sign of trouble, all four finalists had pulled off
their aprons and stuffed them into the laundry bin. Nobody admits to the red one.</p>
<p>Over at the cider table, Mabel Thistlewood sighed. “Your Aunt Winnie won this contest seven years running, you know.
She’d never touch the urn tea — said it tasted like a radiator. Carried her own little blue tin of chamomile everywhere
she went, and never drank a drop of anyone else’s tea in her life. Homer should have done the same.” The Chief hands
you Benny’s notebook. “Four bakers, four pies, four tables, four aprons. Sort them out.”</p>
</div>
<div class="question"><p>Which finalist wore the red apron and poured the poisoned tea? Give each baker’s pie, table and apron.</p></div>
<p class="small" style="text-align:left">The finalists are <b>Opal Greenleaf</b>, <b>Harriet Boone</b>, <b>Delia Marchetti</b> and
<b>Wendell Sykes</b>. Each baked a different pie (apple crumb, pumpkin, maple pecan, blueberry), stood at a different table
and wore a different apron (red, blue, yellow, green). The four tables stand in a single row, numbered 1 to 4 from left to
right (see the plan on the facing page); “next to” means directly beside.</p>

<h3 class="line">Benny’s notes</h3>
<ol class="clues">
<li>The pumpkin pie sat at an odd-numbered table, but not at table 1.</li>
<li>The blueberry pie was at the highest-numbered table.</li>
<li>Opal’s table number was exactly one higher than Wendell’s.</li>
<li>Opal wore the green apron. <span class="aside">(“It brings out my eyes.”)</span></li>
<li>The baker in the yellow apron stood at table 4.</li>
<li>The blue apron was at an even-numbered table.</li>
<li>Harriet’s table was not next to Opal’s. <span class="aside">(They haven’t spoken since the Great Rhubarb Incident of 2009.)</span></li>
<li>Wendell did not bake the maple pecan pie.</li>
</ol>
""", 4, "Case 3")

page(cont_header(3, "A Slice of Spite", "Worksheet") + f"""
<figure style="width:74%;margin:0 auto 8pt">{harvest_hall()}<figcaption>Harvest Hall, 3:40 p.m. · the four tables stand in a row, numbered 1 to 4</figcaption></figure>
<div style="display:grid;grid-template-columns:auto 1fr;gap:0.28in;align-items:start">
<div>{logic_grid("Bakers", ["Opal", "Harriet", "Delia", "Wendell"],
                 [("Pie", ["Apple crumb", "Pumpkin", "Maple pecan", "Blueberry"]),
                  ("Table", ["Table 1", "Table 2", "Table 3", "Table 4"]),
                  ("Apron", ["Red", "Blue", "Yellow", "Green"])])}</div>
<div style="padding-top:2.6in"><div class="notes-label">Notes</div><div class="notes" style="height:2.4in"></div></div>
</div>
<table class="answer" style="margin-top:8pt"><tr><th>Table</th><th>Baker</th><th>Pie</th><th>Apron</th></tr>
<tr><td>1</td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td></tr>
<tr><td>3</td><td></td><td></td><td></td></tr><tr><td>4</td><td></td><td></td><td></td></tr></table>
""", 5, "Case 3 · Worksheet")

# ------------------------------------------------------------------ CASE 18
page(case_header(18, "Room Six, Do Not Disturb", "Winter · Snowbound", "Hollow Pines Inn", "ALIBI", 2, "A Saturday in January") + """
<div class="scene">
<p>Bartholomew Quill could close a restaurant with a single adjective. In thirty years as the critic of <i>The Northeastern
Table</i>, he had called one bistro “a crime scene with napkins” and described the Copper Kettle’s meatloaf as “a brick with
a backstory.” When he checked into the Hollow Pines Inn to review its new dining room, half of Maple Hollow held its breath.</p>
<p>He never filed the review. At ten o’clock on Saturday night, innkeeper Prudence Hale knocked on Room 6 with his
cocoa and found him slumped over his typewriter, a heavy brass doorstop on the rug beside him.</p>
<p>By eleven, Chief Dunmore had five names on her list and a stack of statements that Benny had typed up in the inn’s
parlor. “Everybody has an alibi,” the Chief says, squaring the stack. “That’s the trouble. Somebody’s alibi covers the
wrong time.”</p>
<p>Prudence, pouring coffee for the room, can’t stop talking. “This inn has seen everything. Winnie Marsh lunched in our
dining room every Thursday for twenty years — and the only Thursday she ever canceled was the day before she died. October
thirtieth. She phoned to say a gentleman was coming to the house to appraise her furniture. And now <i>this</i>.”</p>
</div>
<h3 class="line">The suspects</h3>
<div class="suspects">
<div><b>Prudence Hale</b><br>Innkeeper. A bad review could close the inn for good.</div>
<div><b>Rafael Duarte</b><br>Chef. Quill once called his cooking “ambitious, the way a toddler with a hammer is ambitious.”</div>
<div><b>Marjorie Pike</b><br>Rival columnist, staying in Room 2. Quill took her job in 1998; she has mentioned it ever since.</div>
<div><b>Gus Ferraro</b><br>Owner of the Copper Kettle. The meatloaf review. Need we say more?</div>
<div><b>Simon Arkwright</b><br>Quill’s assistant and typist for eleven years, staying in Room 4. Underpaid, overworked, never thanked.</div>
<div style="border-left-style:dotted"><i>Not suspects:</i> Mrs. Dorothea Penn (Room 5) and Mr. and Mrs. Larkin, dinner guests.
None of them had ever heard of Quill before that weekend.</div>
</div>
<div class="question"><p>Who killed Bartholomew Quill? Work out the true time of death, and show why each of the other four
suspects could not have been in Room 6 at that moment.</p></div>
<p class="small" style="color:#5b5652">Turn the page for the evidence. The floor plan and the alibi board follow it.</p>
""", 6, "Case 18")

page(cont_header(18, "Room Six, Do Not Disturb", "The evidence") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Mrs. Dorothea Penn, Room 5</span></div>
<p>“I could hear his typewriter through the wall all evening, clackety-clack. Then a heavy thump — and then nothing. Not one
more key. I looked at my watch, and it said ten minutes to nine.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Prudence Hale</span></div>
<p>“At dinner Mrs. Penn told the whole table that she keeps her wristwatch exactly ten minutes fast, so she’s never late
for a train.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Telephone exchange record</span></div>
<p>Call from the inn’s front-desk telephone to Mayor Vickery, <b>8:30 to 8:55 p.m.</b> The desk phone is on a short cord and
can’t leave the desk. The mayor: “Prudence talked the entire time. I couldn’t get a word in.”</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Dr. Nathan Ashby, medical examiner</span></div>
<p>“From the body alone I can only say he died between eight and ten. His wristwatch stopped at 9:15 — but look, the
crown is pulled out. Pulling out the crown is how you set a watch, and it stops the hands. A fall doesn’t pull out a
crown. Somebody wanted us to read 9:15.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Mr. &amp; Mrs. Larkin, dinner guests</span></div>
<p>“The chef came out to flambé our crêpes himself, right at our table, just as the dining-room clock chimed half past
eight. He stayed chatting until it chimed a quarter to nine.”</p>
<p class="typed" style="font-size:8.6pt">B.C.: Prudence sets the dining-room clock by the radio time signal every morning.</p></div>
<div class="card"><div class="tag"><b>E6</b><span>The Larkins, again</span></div>
<p>“All the while the chef was with us, Miss Pike was playing the parlor piano. We could see her back through the archway.
My wife called out a request, and she played it straight away.”</p></div>
<div class="card wide"><div class="tag"><b>E7</b><span>Copper Kettle receipt · Officer Castellanos</span></div>
<p>Receipt: one slice of apple pie, printed <b>8:38 p.m.</b> Benny: “Gus rang me up himself, and he was still mopping the
floor when I left at a quarter to nine.” Gus sets his register clock by the radio every morning.</p>
<p class="typed" style="font-size:8.6pt">B.C.: By car, Copper Kettle to inn = 5 min. Inn front door to Room 6 = 1 more min.</p></div>
<div class="card wide"><div class="tag"><b>E8</b><span>Prudence Hale · depot records</span></div>
<p>“Mr. Arkwright came down the stairs at nine o’clock, just after I hung up the phone. He said, ‘Mr. Quill is still
typing away — he doesn’t want to be disturbed until ten,’ and out he went.”</p>
<p>A ticket in Simon’s coat was stamped at the depot window at <b>9:12 p.m.</b> Stationmaster Hal Briggs chatted with him
from 9:12 until the 9:25 to Carver Falls pulled out. The depot is a 9-minute walk from the inn.</p></div>
<div class="card"><div class="tag"><b>E9</b><span>Tobias Reed, kitchen boy</span></div>
<p>“Chef wasn’t in the kitchen from half past eight till a quarter to nine. Don’t know where he went.”</p></div>
<div class="card"><div class="tag"><b>E10</b><span>Simon Arkwright</span></div>
<p>“I was packing in Room 4 from eight until nine. I didn’t hear anything at all.”</p></div>
</div>
""", 7, "Case 18 · Evidence")

page(cont_header(18, "Room Six, Do Not Disturb", "Floor plan & alibi board") + f"""
<figure>{inn_plan()}<figcaption>Hollow Pines Inn · the only way upstairs is the front-hall staircase</figcaption></figure>
<h3 class="line">Alibi board</h3>
<p class="small">Shade each suspect’s confirmed whereabouts. Mark the true time of death with a vertical line.</p>
{alibi_board(["Prudence Hale", "Rafael Duarte", "Marjorie Pike", "Gus Ferraro", "Simon Arkwright"], 8*60+20, 9*60+30)}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.3in;margin-top:6pt">
<div><div class="notes-label">True time of death</div><div class="notes" style="height:0.32in"></div>
<div class="notes-label">The killer</div><div class="notes" style="height:0.32in"></div></div>
<div><div class="notes-label">Notes</div><div class="notes" style="height:0.96in"></div></div>
</div>
""", 8, "Case 18 · Worksheet")

# ------------------------------------------------------------------ CASE 34
page(case_header(34, "The Last Boil", "Sugaring Season · Mud &amp; Maple", "Vickery Sugarhouse", "TIMELINE", 3, "A Friday night in March") + f"""
<div class="scene">
<p>When the sap runs, the Vickery Sugarhouse never sleeps. For fifty springs, old Amos Vickery — the mayor’s cousin, and
the most stubborn man in three counties — had stood at his wood-fired evaporator through the long March nights, drawing
off fresh syrup every twenty minutes and writing down every draw in a battered ledger.</p>
<p>On Friday night, the draws stopped. At 10:20, Officer Castellanos noticed that the column of steam that always rises from
the sugarhouse cupola had thinned to nothing. He drove up the dead-end road and found Amos on the floor beside the evaporator,
an old wooden sap mallet on the boards next to him. The last batch had scorched in the pan.</p>
<p>Amos had five visitors that night, and he had quarreled with every one of them. <b>Hollis Grange</b>, his neighbor, wanted
the boundary moved twelve feet. <b>June Tuttle</b>, his fiancée of thirty-one years, had come to give back the ring.
<b>Lorraine Vickery</b>, his cousin and heir, wanted him to sell the sugar bush to a resort developer. <b>Pete Szymanski</b>,
his hired hand, wanted his back pay. And <b>Ada Moreau</b>, buyer for the Hollow Valley Syrup Co-op, had come to discuss
“a quality issue.”</p>
<p>Chief Dunmore spreads Benny’s notes across the hood of her Buick. “Every one of them swears Amos was alive and cussing
when they left. One of them is lying about that. Benny took all five statements tonight, before anybody knew about the
ledger, the clock, or Mabel’s weather log — so I believe what they told us about the snow, the lights and the syrup.
It’s only that last part I don’t believe.”</p>
</div>
<div class="question"><p>In what order did the five visitors arrive — and which of them was with Amos after the last moment
he is known to have been alive?</p></div>
<figure>{sugarhouse_map()}<figcaption>Sugarhouse Road · the only way up to the sugarhouse</figcaption></figure>
""", 9, "Case 34")

page(cont_header(34, "The Last Boil", "The facts") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>F1</b><span>Benny’s notebook</span></div>
<p class="typed">Reached sugarhouse 10:20 p.m. by my watch (set by the WMHR time signal at 6 p.m., as always). Wall clock
in sugarhouse reads 10:05. Amos ran his whole operation by that clock.</p>
<p>Lorraine: “That old clock keeps perfect time — Amos just never set it right. Always behind, like Amos.”</p></div>
<div class="card wide"><div class="tag"><b>F2</b><span>Amos’s boil ledger, Friday</span></div>
<p>Amos drew off finished syrup every twenty minutes and wrote down the time from the wall clock. A draw takes two minutes,
and he never let anyone else do it. The county lab confirms every entry is in Amos’s own handwriting.</p>
<table class="ledger"><tr><th>Draw</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr>
<tr><td>Time</td><td>7:45</td><td>8:05</td><td>8:25</td><td>8:45</td><td>9:05</td><td>9:25</td><td>—</td></tr></table></div>
<div class="card"><div class="tag"><b>F3</b><span>Mabel’s weather log</span></div>
<p class="typed">Snow began 8:30 p.m. Stopped 9:10 p.m. 1.5 in.</p>
<p>Mabel sets the library clock by the radio every morning.</p></div>
<div class="card"><div class="tag"><b>F4</b><span>Hollow Valley Electric</span></div>
<p class="typed">Momentary power flicker, all of Sugarhouse Road: 9:00 p.m. exactly.</p></div>
<div class="card wide"><div class="tag"><b>F5</b><span>The Chief’s summary</span></div>
<p>Amos’s rule was “Fifteen minutes and out — I’ve got sap to boil.” Each visitor came once, stayed at least ten minutes
and at most fifteen, and saw none of the others: they came one at a time. No one else drove, walked or rode up Sugarhouse
Road that night before Benny. <b>Travel times</b> (see the map): Copper Kettle to the sugarhouse, 10 minutes by car;
Szymanski farm to the sugarhouse, 12 minutes by snowmobile.</p></div>
<div class="card"><div class="tag"><b>F6</b><span>Hollis Grange</span></div>
<p>“He drew off a batch right in front of me while I was talking. There wasn’t a flake of snow on the ground, coming or going.”</p></div>
<div class="card"><div class="tag"><b>F7</b><span>June Tuttle</span></div>
<p>“It started snowing while I was inside — big flakes past the window. He didn’t draw any syrup while I was there. He just
stared at the ring.”</p></div>
<div class="card"><div class="tag"><b>F8</b><span>Lorraine Vickery</span></div>
<p>“The lights flickered while I was there, and Amos cursed the power company for a full minute.”</p></div>
<div class="card"><div class="tag"><b>F9</b><span>Pete Szymanski</span></div>
<p>“The snow had already stopped when I pulled up. He didn’t draw any syrup while I was there — just told me to come back
Monday for my money.” Pete drove his snowmobile straight home.</p></div>
<div class="card"><div class="tag"><b>F10</b><span>Mrs. Szymanski</span></div>
<p>“Pete walked in the kitchen door just as the radio played the jingle for the ten-to-ten farm report.”</p>
<p class="typed" style="font-size:8.6pt">B.C.: WMHR farm report starts 9:50 sharp.</p></div>
<div class="card"><div class="tag"><b>F11</b><span>Copper Kettle receipt · Gus</span></div>
<p>One large coffee to go, <b>9:33 p.m.</b>, paid by Ada Moreau. Gus: “She said she was heading straight up to the sugarhouse.”
Gus sets his register clock by the radio every morning.</p></div>
<div class="card wide"><div class="tag"><b>F12</b><span>Found in the sugarhouse</span></div>
<p>Pete’s thermos (still warm) · June’s engagement ring, on the workbench · a surveyor’s stake initialed “H.G.” · a Syrup
Co-op sample jar labeled “Grade A Amber — A.M.” · a draft letter to a resort developer, unsigned, in Lorraine’s handwriting.</p></div>
</div>

""", 10, "Case 34 · Facts")

page(cont_header(34, "The Last Boil", "Timeline worksheet") + f"""
<p class="small">Mark the snow, the flicker and each syrup draw, then fit each visitor into the gaps. Each box is five minutes.</p>
<figure>{timeline_svg(["Snow", "Lights", "Syrup draws", "Hollis", "June", "Lorraine", "Pete", "Ada", "", ""], row_h=46)}</figure>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.3in;margin-top:4pt">
<div><div class="notes-label">Order of arrival</div>
<table class="answer"><tr><td>1st</td><td></td></tr><tr><td>2nd</td><td></td></tr><tr><td>3rd</td><td></td></tr><tr><td>4th</td><td></td></tr><tr><td>5th</td><td></td></tr></table>
<div class="notes-label">Amos was last known alive at</div><div class="notes" style="height:0.32in"></div>
<div class="notes-label">The killer</div><div class="notes" style="height:0.32in"></div></div>
<div><div class="notes-label">Notes</div><div class="notes" style="height:2.6in"></div></div>
</div>
""", 11, "Case 34 · Worksheet")

# ------------------------------------------------------------------ SOLUTIONS
SOL3 = """
<div class="sol-head"><span class="n">3</span><span class="t">A Slice of Spite</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Clue 1: the odd tables are 1 and 3, and it isn’t 1 — so the <b>pumpkin pie is at table 3</b>.
Clue 2: the <b>blueberry pie is at table 4</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p>Clue 3 leaves three possibilities: Wendell 1 / Opal 2, Wendell 2 / Opal 3, or Wendell 3 / Opal 4.
Opal wears green (clue 4) and the baker at table 4 wears yellow (clue 5), so Opal is not at table 4.</p></div>
<div class="step"><span class="s">Step 3</span><p>Clue 6: blue is at an even table. Table 4 is yellow, so <b>blue is at table 2</b>. If Opal were at
table 2 she would be wearing blue — but she wears green. So <b>Opal is at table 3</b> (pumpkin, green) and <b>Wendell at
table 2</b> (blue).</p></div>
<div class="step"><span class="s">Step 4</span><p>Harriet and Delia share tables 1 and 4. Table 4 is next to Opal’s table 3, which clue 7 forbids for
Harriet. So <b>Harriet is at table 1</b> and <b>Delia at table 4</b> (blueberry, yellow).</p></div>
<div class="step"><span class="s">Step 5</span><p>The only apron left is red, and the only baker without an apron is Harriet. The pies left are apple
crumb and maple pecan, for tables 1 and 2; clue 8 gives Wendell the apple crumb and Harriet the maple pecan.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Table</th><th>Baker</th><th>Pie</th><th>Apron</th></tr>
<tr><td>1</td><td><b>Harriet Boone</b></td><td>maple pecan</td><td><b>red</b></td></tr>
<tr><td>2</td><td>Wendell Sykes</td><td>apple crumb</td><td>blue</td></tr>
<tr><td>3</td><td>Opal Greenleaf</td><td>pumpkin</td><td>green</td></tr>
<tr><td>4</td><td>Delia Marchetti</td><td>blueberry</td><td>yellow</td></tr></table>
<div class="verdict"><b class="who">Harriet Boone</b> wore the red apron and poured the tea. Twelve years of scorecards reading
“competent but uninspired” had worn through her patience — and the sleeping pills she ground into the judge’s cup had
belonged to her late husband. She still insists the pecan pie deserved a ribbon.</div>
<p class="small"><b>Why there is no other answer.</b> Each step above follows by necessity from the clues; no guess is ever
needed. A computer check of all 13,824 possible arrangements confirms that exactly one satisfies all eight clues, and that
removing any single clue allows more than one.</p>
</div>"""

SOL18 = """
<div class="sol-head"><span class="n">18</span><span class="t">Room Six, Do Not Disturb</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Throw out 9:15.</b> Dr. Ashby (E4) explains that Quill’s watch was stopped by pulling the crown,
which a fall cannot do. Someone set it on purpose — and the only person who benefits from a 9:15 death is the one with a
perfect alibi for 9:15: Simon Arkwright, at the depot window from 9:12 to 9:25 (E8).</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Find the true time.</b> Mrs. Penn heard the thump and the typing stopped for good when her watch read
8:50 (E1). Her watch runs exactly ten minutes fast (E2). Quill died at <b>8:40</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Test every alibi at 8:40.</b></p></div>
<div class="why-not">
<p><b>Prudence Hale</b> was on the corded desk phone with the mayor from 8:30 to 8:55 (E3). Cleared.</p>
<p><b>Rafael Duarte</b> was at the Larkins’ table from 8:30 to 8:45 by a clock set every morning (E5). Tobias’s statement
(E9) looks bad for him, but it fits perfectly: the chef wasn’t in the kitchen because he was in the dining room. Cleared.</p>
<p><b>Marjorie Pike</b> was at the parlor piano, in the Larkins’ sight, for the same fifteen minutes — and played a request
on demand, so it was really her (E6). Cleared.</p>
<p><b>Gus Ferraro</b> printed a receipt at the diner at 8:38 and was still there at 8:45 (E7). Room 6 is six minutes away:
he could not have been there at 8:40 and back at the diner by 8:45. Cleared.</p>
</div>
<div class="step"><span class="s">Step 4</span><p><b>Only Simon is left</b> — alone in Room 4, right next door, with no witness from eight to nine (E10).
And his own words convict him: at nine he told Prudence that Quill was “still typing away” (E8), when Mrs. Penn had heard
the typing stop for good twenty minutes earlier. He also claims to have heard nothing through a wall that carried the
thump clearly to the room on the other side.</p></div>
<div class="verdict"><b class="who">Simon Arkwright</b> killed Quill at 8:40, set the watch to 9:15, and waited in his room until he could
walk out past Prudence and make sure the stationmaster saw him at 9:15. For three years he had written most of
Quill’s reviews. That evening Quill told him he was being replaced by “a typist without opinions.”</div>
<p class="small"><b>Why there is no other answer.</b> At 8:40 every suspect except Simon is placed elsewhere by records or
by people who are not suspects. The two tempting wrong readings both fail: at 8:50 (Mrs. Penn’s watch taken at face value)
the chef and Miss Pike are no longer covered, so three suspects remain; at 9:15 (the staged watch) Simon is the only one
who <i>cannot</i> be guilty. A script testing every minute from 8:36 to 8:44 confirms that Simon is the only possible
killer throughout.</p>
</div>"""

SOL34 = """
<div class="sol-head"><span class="n">34</span><span class="t">The Last Boil</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Correct the clock.</b> At 10:20 by Benny’s radio-set watch, the wall clock read 10:05 (F1), and it
keeps steady time: it is <b>15 minutes slow</b> all evening. Every ledger entry (F2) must be moved forward 15 minutes. The
true draws were at <b>8:00, 8:20, 8:40, 9:00, 9:20 and 9:40</b>. Amos was alive and writing at 9:40–9:42; the draw due at
10:00 never happened.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Place each visitor</b> (true times; each visit lasts 10–15 minutes, F5).</p></div>
<div class="why-not">
<p><b>Hollis</b> saw no snow at all, so he left before 8:30 (F3, F6). He watched a draw, so he was there for the 8:00 or the
8:20 draw. <i>Window: between 7:45 and 8:28.</i></p>
<p><b>June</b> was inside when the snow began, at 8:30 (F7). She saw no draw, so she arrived after the 8:20 draw ended and
left before the 8:40 one. <i>Window: 8:23 to 8:39.</i> Since Hollis left before 8:30 and June was there at 8:30, Hollis came first.</p>
<p><b>Lorraine</b> was inside for the 9:00 flicker (F4, F8). <i>Window: 8:46 to 9:14.</i></p>
<p><b>Pete</b> arrived after the snow stopped at 9:10 (F9) and saw no draw. A stay of ten minutes or more cannot fit between
9:10 and the 9:20 draw, so he arrived after that draw ended, at 9:23 or later. He was home at 9:50 (F10) after a 12-minute ride,
so he left by 9:38. <i>Window: 9:23 to 9:38.</i></p>
<p><b>Ada</b> paid for coffee in the village at 9:33 (F11) and drove 10 minutes, so she arrived at 9:43 or later.</p>
</div>
<div class="step"><span class="s">Step 3</span><p><b>The order is fixed:</b> Hollis → June → Lorraine → Pete → Ada. Amos was alive at 9:40. Pete was
gone by 9:38. Ada arrived at 9:43 or later. She is the only visitor who could have been with Amos after his 9:40 draw —
and no one else came up the road (F5).</p></div>
<div class="verdict"><b class="who">Ada Moreau</b> killed Amos Vickery. For two seasons she had been cutting cheap syrup into the
co-op’s Grade A and selling the difference. Amos tasted her “sample jar” (F12) and told her he was calling the state
inspector in the morning.</div>
<p class="small"><b>The trap.</b> Read the ledger at face value and Amos seems to have been last seen alive at 9:25. Pete,
who could have stayed until 9:38 and left his warm thermos behind, then becomes a suspect alongside Ada. The 15-minute
correction clears him: Amos was still drawing syrup two minutes after Pete had gone.</p>
<p class="small"><b>Why there is no other answer.</b> The facts allow only one arrival order out of the 120 possible. A
computer check of every arrival minute and every stay from 10 to 15 minutes confirms that in every possible arrangement,
Ada is the only visitor present after the 9:40 draw. The red herrings in F12 (ring, stake, letter, thermos) point to motive,
never to opportunity.</p>
</div>"""

page('<div class="cont-head"><span><b>Case Files Closed</b></span><span>Solutions</span></div>' + SOL3, 12, "Solutions")
page(SOL18, 13, "Solutions")
page(SOL34, 14, "Solutions")

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Murder in Maple Hollow — Sample Cases</title>
<link rel="stylesheet" href="book.css"></head><body>
{''.join(pages)}
</body></html>"""
OUT_HTML.write_text(html, encoding="utf-8")
OUT_PDF.parent.mkdir(exist_ok=True)

subprocess.run(["node", "-e", f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{OUT_HTML.resolve()}', {{waitUntil: 'networkidle'}});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({{path: '{OUT_PDF.resolve()}', preferCSSPageSize: true, printBackground: true}});
  // overflow check: flag any page whose content runs into the footer
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {{
    const folio = pg.querySelector('.folio'); const limit = folio ? folio.getBoundingClientRect().top : pg.getBoundingClientRect().bottom;
    let max = 0; pg.querySelectorAll(':scope > *:not(.folio)').forEach(el => {{ max = Math.max(max, el.getBoundingClientRect().bottom); }});
    return {{i, over: Math.round(max - limit)}};
  }}).filter(x => x.over > -2));
  console.log('pages running into footer:', JSON.stringify(over));
  await b.close();
}})();
"""], check=True)
print("wrote", OUT_PDF)
