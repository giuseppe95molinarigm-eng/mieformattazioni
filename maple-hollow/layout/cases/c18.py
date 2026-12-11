from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

HINTS = ("""“You’ve been handed two times for that poor man’s death. Neither of them is the right one.”""",
         """“Mrs. Penn looked at her watch the very second she heard the thump. Fix that minute properly — then
test each alibi at that minute and no other.”""")

SOLUTION = """
<div class="sol-head"><span class="n">18</span><span class="t">Room Six, Do Not Disturb</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Throw out 9:15.</b> Quill’s watch was stopped by pulling the crown, which a fall cannot
do (E4). Someone set it on purpose — and a 9:15 death helps only a suspect with a perfect alibi for 9:15: Simon Arkwright,
at the depot window from 9:12 to 9:25 (E8).</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Find the true time.</b> Mrs. Penn checked her watch the very second she heard the thump, and
the typing never started again: it read 8:50 (E1). Benny confirmed the watch is exactly ten minutes fast (E2). Quill died
at <b>8:40</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Test every alibi at 8:40.</b></p></div>
<div class="why-not">
<p><b>Prudence Hale</b> was on the corded desk phone with the mayor from 8:30 to 8:55 (E3). Cleared.</p>
<p><b>Rafael Duarte</b> was at the Larkins’ table from 8:30 to 8:45, by a clock Benny checked (E5). Tobias’s statement (E9)
looks bad for him but fits perfectly: the chef wasn’t in the kitchen because he was in the dining room. Cleared.</p>
<p><b>Marjorie Pike</b> was at the parlor piano, in the Larkins’ sight the whole time, for the same fifteen minutes (E6). Cleared.</p>
<p><b>Gus Ferraro</b> rang up a receipt at the diner at 8:38 and was still there at 8:45 (E7). Room 6 is six minutes away
each way: he could not have been there at 8:40 and back by 8:45. Cleared.</p>
</div>
<div class="step"><span class="s">Step 4</span><p><b>Only Simon is left</b> — alone in Room 4, right next door, with no witness. And his own words
give him away (E10): he says Quill was “still typing away” at five to nine, when the typing had stopped for good at 8:40.
He also heard nothing through a wall that carried the thump clearly to the room on the other side.</p></div>
<p class="small"><b>Why there is no other answer.</b> At 8:40, every suspect except Simon is placed elsewhere by records or by
people who are not suspects — never by another suspect’s word. Both tempting wrong times fail: at 8:50 (Mrs. Penn’s watch
taken at face value) the chef and Miss Pike are no longer covered; at 9:15 (the staged watch) Simon is the one person who
<i>can’t</i> be guilty.</p>
<div class="verdict"><p>Simon Arkwright killed Quill at 8:40, set the watch to 9:15 and waited in his room. At five to nine he
strolled out past Prudence and made sure the stationmaster was chatting with him well before 9:15. For three years he had
written most of Quill’s reviews; that evening, Quill told him he was being replaced by “a typist without opinions.”</p></div>
</div>"""


def render(P):
    page(case_header(18, "Room Six, Do Not Disturb", "Winter · Snowbound", "Hollow Pines Inn", "ALIBI", 2, "A Saturday in December") + """
    <div class="scene">
    <p>Bartholomew Quill could close a restaurant with a single adjective. In thirty years as the critic of <i>The Northeastern
    Table</i>, he had called one bistro “a crime scene with napkins” and described the Copper Kettle’s meatloaf as “a brick with
    a backstory.” When he checked into the Hollow Pines Inn to review its new dining room, every kitchen in Tamsin Falls broke
    into a sweat.</p>
    <p>He never filed the review. At ten o’clock on Saturday night, innkeeper Prudence Hale knocked on Room 6 with his cocoa
    and found him slumped over his typewriter, a heavy brass doorstop on the rug beside him.</p>
    <p>By eleven, Chief Dunmore had five names on her list and a stack of statements Benny had typed up in the parlor.
    Prudence, pouring coffee for everyone, couldn’t stop talking. “This inn has seen everything. Winnie Marsh lunched here
    every Thursday for twenty years — and the only Thursday she ever canceled was the day before she died. October thirtieth.
    She phoned to say someone was coming about the house that afternoon. Wouldn’t say who. And now <i>this</i>.”</p>
    <p class="you">The Chief squares the stack and hands it to you. “Everybody has an alibi,” she says. “That’s the trouble.
    Somebody’s alibi covers the wrong time.”</p>
    </div>
    <h3 class="line">The suspects</h3>
    <div class="suspects">
    <div><b>Prudence Hale</b><br>Innkeeper. A bad review could close the inn for good.</div>
    <div><b>Rafael Duarte</b><br>Chef. Quill once called his cooking “ambitious, the way a toddler with a hammer is ambitious.”</div>
    <div><b>Marjorie Pike</b><br>Rival columnist, staying in Room 2. Quill took her job in 1998; she has mentioned it since.</div>
    <div><b>Gus Ferraro</b><br>Owner of the Copper Kettle. The meatloaf review. Need we say more?</div>
    <div><b>Simon Arkwright</b><br>Quill’s typist for eleven years, in Room 4. The only person who ever said a kind word about
    Quill — in public.</div>
    <div style="border-left-style:dotted"><i>Not suspects:</i> Mrs. Dorothea Penn (Room 5), Mr. and Mrs. Larkin (dinner guests),
    Tobias Reed (dishwasher, 17), Hal Briggs (stationmaster). None had met Quill before that weekend.</div>
    </div>
    <div class="question"><p>Who killed Bartholomew Quill? Work out the true time of death, and show why each of the other four
    suspects could not have been in Room 6 at that moment.</p></div>
    """, P, "Case 18", (18, "story"))

    page(cont_header(18, "Room Six, Do Not Disturb", "The evidence") + """
    <div class="evidence">
    <div class="card wide"><div class="tag"><b>E1</b><span>Mrs. Dorothea Penn, Room 5</span></div>
    <p>“I could hear his typewriter through the wall all evening, clackety-clack. Then a heavy thump that made me jump — and
    then nothing, not one more key. I looked at my watch that very second. It said ten minutes to nine.”</p></div>
    <div class="card"><div class="tag"><b>E2</b><span>Mrs. Penn’s watch</span></div>
    <p>“I keep it ten minutes fast, so I’m never late for a train.”</p>
    <p class="benny">Checked it against mine at 11:00 p.m. Exactly ten minutes fast.</p></div>
    <div class="card"><div class="tag"><b>E3</b><span>Telephone exchange record</span></div>
    <p>Front-desk phone to Mayor Vickery, <b>8:30 to 8:55 p.m.</b> The desk phone is on a short cord. The mayor: “Prudence
    talked the entire time.”</p></div>
    <div class="card wide"><div class="tag"><b>E4</b><span>Dr. Nathan Ashby, medical examiner</span></div>
    <p>“From the body alone, he died between eight and ten. His watch stopped at 9:15 — but the crown is pulled out. That’s how
    you set a watch, and it stops the hands. A fall doesn’t pull out a crown. Somebody wanted us to read 9:15.”</p></div>
    <div class="card"><div class="tag"><b>E5</b><span>Mr. &amp; Mrs. Larkin</span></div>
    <p>“The chef flambéed our crêpes himself, right at our table. He came out as the dining-room clock chimed half past eight
    and stayed chatting until it chimed a quarter to nine.”</p>
    <p class="benny">Dining-room clock checked at 11:00: right on time.</p></div>
    <div class="card"><div class="tag"><b>E6</b><span>The Larkins, again</span></div>
    <p>“All the while the chef was with us, Miss Pike sat at the parlor piano, playing. We could see her the whole time,
    through the archway.”</p></div>
    <div class="card wide"><div class="tag"><b>E7</b><span>Copper Kettle receipt · Benny</span></div>
    <p>Receipt: one slice of apple pie, printed <b>8:38 p.m.</b> Benny: “Gus rang me up himself, and he was still mopping when
    I left at a quarter to nine.”</p>
    <p class="benny">Register clock agrees with my watch. Copper Kettle to inn by car: 5 min. Front door to Room 6: 1 more min.</p></div>
    <div class="card wide"><div class="tag"><b>E8</b><span>Prudence Hale · depot records</span></div>
    <p>Prudence: “Mr. Arkwright came down the stairs at five to nine, just as I hung up, and went straight out.” A ticket in
    Simon’s coat was stamped at the depot at <b>9:12 p.m.</b> Stationmaster Hal Briggs chatted with him from 9:12 until the
    9:25 to Carver Junction pulled out. The depot is a 9-minute walk from the inn.</p></div>
    <div class="card"><div class="tag"><b>E9</b><span>Tobias Reed, dishwasher</span></div>
    <p>“Chef wasn’t in the kitchen from half past eight till a quarter to nine. Don’t know where he went.”</p></div>
    <div class="card"><div class="tag"><b>E10</b><span>Simon Arkwright</span></div>
    <p>“I was packing in Room 4 from eight o’clock. When I left at five to nine, Mr. Quill was still typing away — I could hear
    him. Otherwise I didn’t hear a thing.”</p></div>
    </div>
    """, P + 1, "Case 18 · Evidence", (18, "evidence"))

    page(cont_header(18, "Room Six, Do Not Disturb", "Floor plan &amp; alibi board") + f"""
    <figure style="margin-top:0">{inn_plan()}<figcaption>Hollow Pines Inn · the front-hall staircase is the only way upstairs</figcaption></figure>
    <h3 class="line">Alibi board</h3>
    <p class="small" style="margin-bottom:2pt">Shade each suspect’s confirmed whereabouts, then draw a vertical line at the true time of death.</p>
    <figure style="margin-top:0">{timeline_svg(["Prudence", "Rafael", "Marjorie", "Gus", "Simon"], start="8:20", end="9:30", row_h=36, label_every=5)}</figure>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.3in">
    <div><div class="notes-label">True time of death</div><div class="notes" style="height:0.34in"></div></div>
    <div><div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div></div>
    </div>
    """, P + 2, "Case 18 · Worksheet", (18, "worksheet"))
    notes_page(18, P + 3)

