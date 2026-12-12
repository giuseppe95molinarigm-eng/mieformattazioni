from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 42, "The County Fair"

HINTS = ("""“Start with Hattie’s time. Clue 7 puts someone half an hour before her and clue 2 puts Clyde an hour or more after.
That leaves only two possibilities — and one of them falls apart.”""",
         """“Once Hattie is at 1:30 she has pen 3 (clue 4) and Ruthie pen 4. Now try each pen for the pig, using clue 5: the pig sits
right below the white ribbon.”""")

SOLUTION = """
<div class="sol-head"><span class="n">42</span><span class="t">The County Fair</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Hattie’s time.</b> The white ribbon came right before her (7) and Clyde at least an hour
after (2), so Hattie showed at 1:30 or 2:00. <i>Try 2:00.</i> Clyde is at 3:00; the 1:30 entry, pen 3 (4), won white, so the pig is in pen 2 (5).
Ruthie can’t be in pen 3 (then Hattie’s pen 2 holds the pig, and the sheep and goat can’t both fit below Ruthie), so Hattie is in pen 4 and Ruthie
in 5; the goat, blue, can’t be the white pen 3, so it is Hattie’s. Nell then has pen 2 or 3, the rabbit is in pen 1 (3), and either way the cow
ends up with Ruthie at 1:00 or 2:30 — never right after the pig (8). So <b>Hattie showed at 1:30, in pen 3</b> (4), Ruthie has pen 4 (6),
and the white ribbon was judged at 1:00.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The pens.</b> The goat is below Ruthie with the sheep below it (10, 12). If the goat were in pen 2 and the sheep in 1, the pig — right below the white ribbon (5) — would be Hattie’s (pen 3) or
Ruthie’s (pen 4). Hattie’s pig puts white on Ruthie at 1:00, the rabbit with her and the cow with Nell in pen 5 (3) at 2:00 (8); Clyde and Amos
share 2:30 and 3:00, and the champion, after the sheep (9), lands on the blue goat. Ruthie’s pig puts white in pen 5 at 1:00, and then
neither the cow nor the rabbit can go there (8, 3). So the goat is Hattie’s, in pen 3, with blue. The pig is right below the white ribbon (5): not pen 2 (pen 3 is blue), not pen 4 (the cow, judged
right after the pig, would have to be in pen 1 or 2, leaving the rabbit in pen 5 with no room for Nell above it, 3). So <b>the pig is in pen 1</b>,
and pen 2 won white at 1:00 — the sheep.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The rest.</b> The rabbit is below Nell (3), so the rabbit is Ruthie’s (pen 4) and Nell has the cow in pen 5.
Clyde comes at 2:30 or later, so he isn’t the 1:00 sheep: Clyde has the pig, Amos the sheep. The cow comes right after the pig (8): Clyde
2:30, Nell 3:00, Ruthie 2:00. Red isn’t pen 4 (11) and comes before the champion (1): Clyde red, Nell champion, Ruthie yellow.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Breeder</th><th>Animal</th><th>Pen</th><th>Ribbon</th><th>Judged</th></tr>
<tr><td style="width:auto">Amos Tibbets</td><td>Suffolk sheep</td><td>2</td><td>White</td><td>1:00</td></tr>
<tr><td style="width:auto">Hattie Grummond</td><td>Nubian goat</td><td>3</td><td>Blue</td><td>1:30</td></tr>
<tr><td style="width:auto">Ruthie Vail</td><td>Flemish Giant rabbit</td><td>4</td><td>Yellow</td><td>2:00</td></tr>
<tr><td style="width:auto"><b>Clyde Hasbrouck</b></td><td>Berkshire pig</td><td>1</td><td>Red</td><td><b>2:30</b></td></tr>
<tr><td style="width:auto">Nell Ostrowski</td><td>Holstein cow</td><td>5</td><td>Champion</td><td>3:00</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The verification script finds exactly one arrangement, and every one of the thirteen
clues is needed.</p>
<div class="verdict"><p>Clyde Hasbrouck showed at 2:30, and Everett Cobb gave his pig a red ribbon — the fourth year in a row that Clyde had
been told he was second best. Clyde followed the judge out behind the barn to “talk it over” and hit him with a show cane. He put the body
in the wash rack and went back to brush his pig. The 3:00 cow was judged by the assistant, who had never been so frightened in her life.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "The Fairgrounds", "GRID", 4, "Saturday, August 8") + """
<div class="scene">
<p>The Tamsin County Fair has a Ferris wheel, a pie tent, a pig race and a demolition derby, but the people who matter spend the whole week in
the livestock barn. This year the open class was judged by Everett Cobb, who had judged it for twenty-two years and had never once been
accused of being kind.</p>
<p>Five breeders showed one animal each, in five pens, at five half-hour slots from one o’clock. At ten to three, a boy fetching water found
Mr. Cobb in the wash rack behind the barn. His clipboard was beside him. The card for the 2:30 entry was filled in and signed; the card for
3:00 was blank.</p>
<p class="you">“Whoever showed at half past two walked out of the ring with him,” says Hazel. “The trouble is that the schedule went into
the wash rack too.”</p>
<p>The schedule, the pen cards and the ribbon board have to be rebuilt from what everybody remembers — and in the barn, everybody remembers
everything.</p>
</div>
<div class="question"><p>Which animal did each breeder show, in which pen, with what ribbon, at what time — and who showed at 2:30?</p></div>
<p class="small" style="text-align:left">The breeders: <b>Hattie Grummond</b>, <b>Clyde Hasbrouck</b>, <b>Nell Ostrowski</b>, <b>Amos Tibbets</b> and
<b>Ruthie Vail</b>. The animals: a Holstein <b>cow</b>, a Berkshire <b>pig</b>, a Suffolk <b>sheep</b>, a Nubian <b>goat</b> and a Flemish Giant
<b>rabbit</b>. Pens <b>1–5</b> stand in a row. Ribbons: <b>champion</b>, <b>blue</b>, <b>red</b>, <b>white</b>, <b>yellow</b>. Times: <b>1:00, 1:30,
2:00, 2:30, 3:00</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "What the barn remembers") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Benny’s list · every item checked with at least two people</span></div>
<ol class="clues">
<li>The red ribbon was judged earlier than the champion.</li>
<li>Hattie was judged at least an hour before Clyde.</li>
<li>The rabbit’s pen has a lower number than Nell’s.</li>
<li>Whoever had pen 3 was judged at 1:30.</li>
<li>The pig was in the pen numbered one lower than the white-ribbon winner’s.</li>
<li>Hattie’s pen is numbered one lower than Ruthie’s.</li>
<li>The white-ribbon winner was judged half an hour before Hattie.</li>
<li>The pig was judged half an hour before the cow.</li>
<li>The sheep was judged earlier than the champion.</li>
<li>The goat’s pen has a lower number than Ruthie’s.</li>
<li>The red-ribbon winner did not have pen 4.</li>
<li>The sheep’s pen has a lower number than the goat’s.</li>
<li>The goat won the blue ribbon.</li>
</ol></div>
<div class="card"><div class="tag"><b>E2</b><span>Dr. Ashby</span></div>
<p>“Struck from behind with something long and hard. Not a hoof, Chief — whatever the barn is saying.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>The fair secretary</span></div>
<p>“One animal per breeder, one pen each, one ribbon each. Mr. Cobb took them in order, every half hour, on the dot.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:2pt">{logic_grid("Breeder", ["Hattie", "Clyde", "Nell", "Amos", "Ruthie"],
     [("Animal", ["cow", "pig", "sheep", "goat", "rabbit"]), ("Pen", ["1", "2", "3", "4", "5"]),
      ("Ribbon", ["champ.", "blue", "red", "white", "yellow"]), ("Time", ["1:00", "1:30", "2:00", "2:30", "3:00"])])}</div>
<div class="notes-label">Shown at 2:30</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
