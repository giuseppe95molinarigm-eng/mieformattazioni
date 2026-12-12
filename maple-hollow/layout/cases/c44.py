from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 44, "The Strawberry Social"

HINTS = ("""“Carl talks about Bea, and Flo talks about Dolly. If Carl says Bea is lying, can they both be telling the truth? Can they
both be lying?”""",
         """“Each of those two pairs holds exactly one truth-teller. Mabel says there are only two truth-tellers in all. So what
must be true of Eustace and Gil?”""")

SOLUTION = """
<div class="sol-head"><span class="n">44</span><span class="t">The Strawberry Social</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Two pairs.</b> Carl says Bea is lying. If Bea is telling the truth, Carl isn’t; if Bea is lying,
Carl is right. Either way, exactly one of Bea and Carl tells the truth. The same goes for Flo and Dolly.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Mabel’s count.</b> Only two of the six are telling the truth (E1), and the two pairs already
account for both. So <b>Eustace and Gil are both lying</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The killer.</b> Gil said, “Eustace didn’t do it.” Gil is lying: <b>Eustace did it</b>. Check the rest:
Eustace’s “Carl did it” is false, as it should be. Bea’s “Carl or Dolly” is false, so Carl is the true one of that pair; Dolly’s “Bea or Flo”
is false, so Flo is the true one of hers. Exactly two true statements — Carl’s and Flo’s.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>If Mabel had said…</th><th>…the killer could be</th></tr>
<tr><td style="width:auto">two are telling the truth</td><td><b>Eustace only</b></td></tr>
<tr><td style="width:auto">three are telling the truth</td><td>Bea, Dolly, Flo or Gil — no single answer</td></tr>
<tr><td style="width:auto">four are telling the truth</td><td>Carl</td></tr></table>
<p class="small"><b>The trap.</b> Count accusations and Carl looks worst: Bea and Eustace both point at him. But only two people are telling the
truth, and neither of them accused Carl.</p>
<p class="small"><b>Why there is no other answer.</b> With exactly two true statements, every other suspect as killer makes the count come out
wrong.</p>
<div class="verdict"><p>Eustace Pond pushed Lucinda Marlowe down the Grange’s back stairs. She had been Strawberry Queen for thirty-one
summers running, and every year the judging of the shortcake contest — which she also ran — went to her own recipe. This year Eustace had
entered his late wife’s shortcake, and Lucinda had called it “a brave attempt.” He says he only meant to give her a fright. Mabel says he
has been saying that since 1962.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "Harvest Hall", "WITNESS", 4, "Sunday, August 16") + """
<div class="scene">
<p>The Strawberry Social has been held at Harvest Hall on the third Sunday of August since 1911, and for the last thirty-one of those years its
queen has been Lucinda Marlowe — crowned, every year, by the committee she chairs, in a tiara she keeps in her own sideboard.</p>
<p>This year she was crowned at four, judged the shortcake contest at half past, and was found at a quarter to five at the bottom of the hall’s
steep back stairs, among the folding chairs, with strawberry sauce on her sash and her tiara three steps above her.</p>
<p>Six people had been in the back hallway in those fifteen minutes. Each of them, asked by Hazel, says one thing — and no two of them agree.</p>
<p class="you">Mabel, who has known all six since they were in short pants, takes a long look at each of them. “Two of them are telling you
the truth, Hazel,” she says. “The other four are lying. I’d know those faces anywhere.”</p>
</div>
<div class="question"><p>Which two suspects are telling the truth — and who pushed the Strawberry Queen?</p></div>
<p class="small" style="text-align:left">In the back hallway: <b>Bea Kittredge</b>, <b>Carl Duquette</b>, <b>Dolly Rasmussen</b>, <b>Eustace Pond</b>,
<b>Flo Iverson</b> and <b>Gil Marchetti</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Six statements, one count") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Mabel Thistlewood · not a suspect</span></div>
<p>“Exactly <b>two</b> of the six are telling the truth. The other four are lying.” Dr. Ashby adds: “One person pushed her. Nobody else
touched her.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Bea Kittredge</span></div><p class="typed" style="font-size:11pt">“It was Carl or Dolly.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Carl Duquette</span></div><p class="typed" style="font-size:11pt">“Bea is lying.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Dolly Rasmussen</span></div><p class="typed" style="font-size:11pt">“It was Bea or Flo.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Eustace Pond</span></div><p class="typed" style="font-size:11pt">“Carl did it.”</p></div>
<div class="card"><div class="tag"><b>E6</b><span>Flo Iverson</span></div><p class="typed" style="font-size:11pt">“Dolly is lying.”</p></div>
<div class="card"><div class="tag"><b>E7</b><span>Gil Marchetti</span></div><p class="typed" style="font-size:11pt">“Eustace didn’t do it.”</p></div>
<div class="card wide"><div class="tag"><b>E8</b><span>Benny’s notes</span></div>
<p>Shortcake contest results, as announced by the queen at 4:30: 1st, Mrs. L. Marlowe; 2nd, Mrs. B. Kittredge; “a brave attempt,” Mr. E. Pond.
The back stairs lead only to the cellar. The six were the only people in the back hallway between 4:30 and 4:45 (the hall committee, at the
door).</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>If the killer is…</th>""" + "".join(f"<th>{s}</th>" for s in ["Bea", "Carl", "Dolly", "Eustace", "Flo", "Gil"]) + """<th>True statements</th></tr>
""" + "".join(f'<tr><td style="height:0.42in;width:1.1in">{s}</td>' + "<td></td>" * 7 + "</tr>" for s in
              ["Bea", "Carl", "Dolly", "Eustace", "Flo", "Gil"]) + """</table>
<p class="small" style="margin-top:3pt">Mark each statement T or F for each possible killer. Careful: Carl’s and Flo’s statements are about other statements.</p>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:2.6in"></div>
<div class="notes-label">The two truth-tellers — and the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
