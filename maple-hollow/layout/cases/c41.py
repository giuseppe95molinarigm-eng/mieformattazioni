from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 41, "Dead Letter Office"

HINTS = ("""“Read Walt’s two statements side by side. Can they both be true at once? If not, what does that make Walt?”""",
         """“Once you know one liar, Doreen tells you there is exactly one more — and the killer must be one of the two. Test each
remaining suspect as the second liar.”""")

SOLUTION = """
<div class="sol-head"><span class="n">41</span><span class="t">Dead Letter Office</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Walt.</b> “Jasper went in” and “it was Rosalind or Millie” cannot both be true: only one
person went in. A truthful suspect’s statements are both true, so <b>Walt is lying</b> — and both his statements are false: Jasper did
not go in, and neither did Rosalind or Millie.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>So the one who went in was Opal or Walt.</b> Rosalind said “Walt is lying” — true — so
Rosalind is truthful. Millie’s “Opal or Walt” and “Jasper never went in” are both true: Millie is truthful. Jasper’s “I never went in”
and “Rosalind never went in” are both true: Jasper is truthful.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The second liar.</b> Doreen says two are lying. Walt is one; Rosalind, Millie and Jasper
are truthful; so <b>Opal is the other</b>. Both her statements must be false. “It was Rosalind or Walt” is false, so it was not Walt —
and it was not a man, which fits. The one who went in was <b>Opal</b>.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Suspect</th><th>Statements</th><th>Verdict</th></tr>
<tr><td style="width:auto">Opal</td><td>false · false</td><td><b>Liar — went in</b></td></tr>
<tr><td style="width:auto">Jasper</td><td>true · true</td><td>Truthful</td></tr>
<tr><td style="width:auto">Rosalind</td><td>true · true</td><td>Truthful</td></tr>
<tr><td style="width:auto">Walt</td><td>false · false</td><td>Liar (not the killer)</td></tr>
<tr><td style="width:auto">Millie</td><td>true · true</td><td>Truthful</td></tr></table>
<p class="small"><b>The trap.</b> Walt is the obvious liar, and the killer is one of the liars — but Walt’s lie points away from himself and
from Opal at once. It is Opal’s statements, both false, that settle it.</p>
<p class="small"><b>Why there is no other answer.</b> Of the twenty ways to choose a killer and a second liar, only one makes every statement
fit the rules.</p>
<div class="verdict"><p>Opal Merritt went through the back-room door at 4:40 and hit Wendell Oakes with a brass postal weight. Wendell had
been opening her mail — letters from a bank in Boston about an account her husband didn’t know about — and had started asking for money to
stop. Walt lied to protect her; he had been sweet on her since the sixth grade, and he still is.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "The Post Office", "WITNESS", 4, "Friday, July 31") + """
<div class="scene">
<p>Every letter that can’t be delivered or returned comes to rest in the back room of the Tamsin Falls Post Office, in a gray steel cabinet
labeled DEAD LETTERS. On the last day of July each year, the postmaster empties it and sends the lot to the regional office to be shredded.</p>
<p>This year the postmaster, Wendell Oakes, didn’t finish. Doreen, the counter clerk, found him at five o’clock on the floor of the back
room, with letters all around him and a brass postal weight beside his head.</p>
<p>Five customers were in the front office between half past four and five, waiting on a slow line and a slower scale. The door to the
back room is in plain sight of the line. Doreen didn’t see who went through it — she was in the stamp vault — but she has heard all five
stories twice.</p>
<p class="you">“Only one of them went in back after half past four,” says Hazel. “And Doreen says two of them are lying.”</p>
</div>
<div class="question"><p>Which two suspects are lying — and who went into the back room?</p></div>
<p class="small" style="text-align:left">In the line: <b>Opal Merritt</b>, <b>Jasper Kline</b>, <b>Rosalind Pike</b>, <b>Walt Ennis</b> and
<b>Millie Sorrell</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Five in the line") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Hazel’s rules for this one</span></div>
<p>Exactly <b>one</b> person went through the back-room door after 4:30, and that person killed Wendell. Exactly <b>two</b> suspects are lying
(Doreen). A liar’s two statements are both false; a truthful suspect’s are both true. The killer is one of the two liars.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Opal Merritt</span></div>
<p>“It was Rosalind or Walt who went in.”<br>“It was a man who went in.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Jasper Kline</span></div>
<p>“I never went into the back room.”<br>“Rosalind never went in.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Rosalind Pike</span></div>
<p>“Walt is lying.”<br>“Millie never went in.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Walt Ennis</span></div>
<p>“Jasper went into the back room.”<br>“It was Rosalind or Millie.”</p></div>
<div class="card"><div class="tag"><b>E6</b><span>Millie Sorrell</span></div>
<p>“It was Opal or Walt.”<br>“Jasper never went in.”</p></div>
<div class="card"><div class="tag"><b>E7</b><span>Benny</span></div>
<p>Opal, Rosalind and Millie are women; Jasper and Walt are men. The back room has no other door, and its window is painted shut.</p></div>
<div class="card wide"><div class="tag"><b>E8</b><span>On the sorting table · the tray for last October, half emptied</span></div>
<p>An envelope addressed to “The Board, Historical Society, Old Town Hall Annex” — the Society moved out of the annex years ago — with no
return address. Wendell had slit it open, as the rules allow, to look for one.</p>
<p class="typed" style="margin-left:10pt">Wednesday, October 29<br>To the Board — This evening I put our 1789 Charter under the office lamp. It
glows, and paper that old should not. I won’t accuse anyone until I’m sure. I will speak to the seller myself on Thursday the 30th,
and write to you again after. — W. Marsh</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Suspect</th><th>Statement 1</th><th>Statement 2</th><th>Liar or truthful?</th></tr>
""" + "".join(f'<tr><td style="height:0.5in;width:1in">{s}</td><td></td><td></td><td></td></tr>' for s in
              ["Opal", "Jasper", "Rosalind", "Walt", "Millie"]) + """</table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:3.4in"></div>
<div class="notes-label">The two liars — and who went in</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
