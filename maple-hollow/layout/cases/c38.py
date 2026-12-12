from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 38, "Under the Black Light"

HINTS = ("""“Two documents that were dark at six seem to glow at nine. Look at where the glow is: on the sheet itself, or on
something stuck to it?”""",
         """“A swap takes six minutes alone with the frame. For each person, work out how long they were in the gallery with
neither Mr. Quill nor anybody else in it. Then ask who could have laid hands on the paper.”""")

SOLUTION = """
<div class="sol-head"><span class="n">38</span><span class="t">Under the Black Light</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Which item was swapped?</b> Paper made before 1950 does not glow (E3). Compare the two tests:</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Item</th><th>6 p.m.</th><th>9:15</th><th>Verdict</th></tr>
<tr><td style="width:auto">1789 Charter</td><td>glows</td><td>glows</td><td>Unchanged — whatever it is, it was that way before tonight</td></tr>
<tr><td style="width:auto">1823 deed · 1931 photo</td><td>dark</td><td>dark</td><td>Untouched</td></tr>
<tr><td style="width:auto">1956 poster</td><td>glows</td><td>glows</td><td>Made after 1950: it should glow</td></tr>
<tr><td style="width:auto">1841 survey map</td><td>dark</td><td>tape only</td><td>The new hinge tape glows; the sheet is still dark</td></tr>
<tr><td style="width:auto"><b>1862 letter</b></td><td>dark</td><td><b>sheet glows</b></td><td><b>Swapped tonight, after 6:15</b></td></tr></table>
<div class="step"><span class="s">Step 2</span><p><b>Six minutes alone.</b> Mr. Quill was out of the gallery from 6:35 to 7:26 and from 8:00 on.
Lyle was in Haskell’s by 6:58, five minutes’ walk away: one minute at most. Junie came in at 7:31, while Mr. Quill was there, and was
gone by 7:50. Ada had no code. Harriet was alone from 8:12 until Penrose walked in at 8:20: <b>eight minutes</b>. Penrose was alone
after Harriet left at 8:31, if he stayed.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The paper.</b> The fake is on Crandall Bond, which is kept in the office cupboard. Four
people hold its key — Mr. Quill, Harriet, Lyle and Junie — and Penrose is not one of them. Of the two people with time to swap the
letter, only <b>Harriet</b> had the paper to make it.</p></div>
<p class="small"><b>The trap.</b> Count the glowing tape and the survey map looks swapped — and its lender, Penrose, had the gallery to himself
after 8:31. But the map’s sheet is dark, and Penrose could not have had the paper.</p>
<p class="small"><b>Why there is no other answer.</b> Only one item was swapped, and only one person had both the time and the paper.</p>
<div class="verdict"><p>Harriet Lyme took the 1862 letter. She had printed the copy weeks earlier from the photograph in the loan file, and
sold the original to a dealer in Boston for enough to clear her late husband’s debts. Ambrose Quill came back from his phone call, noticed
a scratched screw head on the letter’s frame and went up the ladder for his lamp. Harriet had not gone home. The letter was recovered in
Boston; the dealer had not yet paid her.</p></div>
<p class="small" style="margin-top:8pt;font-style:italic">Hazel, closing the file: “And the Charter? It glowed at six as well.” Dr. Ashby: “Not
tonight’s business, Chief. But somebody ought to ask why.”</p>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "The Historical Society", "EVIDENCE", 4, "Tuesday, June 30") + """
<div class="scene">
<p>The Historical Society’s summer exhibit opens tomorrow: <i>Paper Trail — Two Centuries of Tamsin Falls</i>, six documents in six
glass-fronted frames along the gallery wall. The curator, Ambrose Quill, spent the evening hanging them. At nine o’clock the intern
found him at the foot of the gallery ladder with a broken neck and a black-light lamp smashed beside him.</p>
<p>Mr. Quill was a careful man. Before hanging anything, he tested every sheet under the lamp and wrote the results in his notebook.
Dr. Ashby borrows a lamp from the clinic and tests every sheet again.</p>
<p>“Somebody moved that ladder while he was on it,” he says. “And somebody has been at these frames. One of these documents isn’t the
one he hung.”</p>
<p class="you">Hazel reads the keypad log off the gallery door. “Everybody who came in tonight had a code,” she says. “Which of them
had the time — and the means?”</p>
</div>
<div class="question"><p>Which document was swapped for a fake tonight — and who made the swap?</p></div>
<p class="small" style="text-align:left">The Society people: <b>Harriet Lyme</b>, the secretary; <b>Lyle Burgess</b>, the handyman;
<b>Junie Park</b>, the summer intern; <b>Silas Penrose</b>, the board president, who lent the survey map; and <b>Ada Fenwick</b>, who
lent the 1862 letter.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The lamp, the paper, the door") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Mr. Quill’s notebook · 6 p.m.</span></div>
<table class="ledger" style="font-size:9pt"><tr><td>6:05</td><td>1789 Town Charter (ours; from Fairweather Antiques, 1998)</td><td>GLOWS (?) — recheck</td></tr>
<tr><td>6:10</td><td>1823 mill deed (ours)</td><td>dark</td></tr><tr><td>6:15</td><td>1862 letter (Fenwick)</td><td>dark</td></tr>
<tr><td>6:20</td><td>1931 flood photograph</td><td>dark</td></tr><tr><td>6:25</td><td>1956 meeting poster</td><td>glows</td></tr>
<tr><td>7:30</td><td>1841 survey map (Penrose)</td><td>dark</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>Dr. Ashby · 9:15 p.m.</span></div>
<table class="ledger" style="font-size:9pt"><tr><td>Charter</td><td>sheet glows</td></tr><tr><td>Mill deed</td><td>dark</td></tr>
<tr><td>1862 letter</td><td>sheet glows</td></tr><tr><td>Flood photo</td><td>dark</td></tr><tr><td>Poster</td><td>sheet glows</td></tr>
<tr><td>Survey map</td><td>sheet dark; new hinge tape on the back glows</td></tr></table></div>
<div class="card wide"><div class="tag"><b>E3</b><span>Dr. Ashby, on the black light</span></div>
<p>“Paper made since about 1950 has brighteners in it, and they glow blue-white under this lamp. <b>Paper made before 1950 doesn’t glow.</b>
Tape, glue and new labels glow too, so look at the sheet, not what’s stuck to it. Whichever sheet is the fake, it’s on modern paper:
held up to the light, it shows a watermark — <b>CRANDALL BOND</b>.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Harriet · Lyle</span></div>
<p>Harriet: “Crandall Bond is what we buy for the office. It’s kept in the supply cupboard, and four of us have the key: Ambrose,
me, Lyle and Junie. Silas never has.” Lyle: “Each frame is eight screws. <b>Six minutes</b> to open one and close it.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Gallery keypad · entries only</span></div>
<table class="ledger" style="font-size:9pt"><tr><td>6:01</td><td>Quill</td><td>7:31</td><td>Park</td></tr>
<tr><td>6:52</td><td>Burgess</td><td>8:12</td><td>Lyme</td></tr><tr><td>7:26</td><td>Quill</td><td>8:20</td><td>Penrose</td></tr>
<tr><td>7:28</td><td>Penrose</td><td>9:00</td><td>Park</td></tr></table>
<p class="small" style="margin:0">Leaving needs no code. Ada Fenwick has none.</p></div>
<div class="card wide"><div class="tag"><b>E6</b><span>Benny’s notes</span></div>
<p>Mr. Quill at the Copper Kettle: seated 6:38, paid 7:21 (Gus), so out of the gallery from <b>6:35</b> until <b>7:26</b>. Back in it until
<b>8:00</b>, then on the office phone to Mabel until 8:34 (phone record). At 8:31 he told her, “Harriet just put her head in to say goodnight.”
· Lyle: receipt at Haskell’s Hardware, <b>6:58</b>, five minutes’ walk away. · Junie: receipt at the print shop, <b>7:58</b>, eight minutes’
walk. · Penrose came at 7:28 with his map and left with Mr. Quill’s thanks. He came back at 8:20: “For my reading glasses. Harriet was
at the poster case. I don’t know when she left.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Evidence worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Document</th><th>Year</th><th>6 p.m.</th><th>9:15</th><th>Glow on the sheet?</th><th>Swapped?</th></tr>
""" + "".join(f'<tr><td style="height:0.3in;width:1.4in">{d}</td><td></td><td></td><td></td><td></td><td></td></tr>' for d in
              ["Charter", "Mill deed", "1862 letter", "Flood photo", "Poster", "Survey map"]) + """</table>
<table class="answer" style="margin-top:8pt"><tr><th>Suspect</th><th>In the gallery from… to…</th><th>Minutes alone there</th><th>Crandall Bond?</th><th>Could swap?</th></tr>
""" + "".join(f'<tr><td style="height:0.36in;width:1in">{s}</td><td></td><td></td><td></td><td></td></tr>' for s in
              ["Harriet", "Lyle", "Junie", "Penrose", "Ada"]) + """</table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.3in"></div>
<div class="notes-label">The document — and who swapped it</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
