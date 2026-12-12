from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 43, "Camp Pinecrest Reunion"

HINTS = ("""“Start with what nobody can argue with: Lem, Rosa, Pastor Wick, Teddy’s photograph. Shade those stretches on the strip.
Then look at what is left white.”""",
         """“A story counts only if both people tell it, and only if the other one is already shaded for that time. Imogen is
shaded all evening — so whoever she backs up is shaded too. Does she back up everyone who names her?”""")

SOLUTION = """
<div class="sol-head"><span class="n">43</span><span class="t">Camp Pinecrest Reunion</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The records.</b> Lem: Imogen 9:30–10:15, Franklin 9:45–10:15. Rosa: Cassie 9:30–9:55.
Pastor Wick: Annabelle and Georgie 9:45–10:05. Teddy and Gus: Annabelle, Georgie, Cassie and Buddy at the fire from 10:05.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Follow the chains.</b> Georgie and Imogen tell the same story, and Imogen is cleared:
Georgie is cleared 9:30–9:45. Franklin and Cassie agree about the store doorway, and Cassie is cleared: Franklin is cleared 9:30–9:45.
Annabelle and Franklin agree about the store steps, and Franklin is now cleared: Annabelle is cleared 9:30–9:45 — a chain of two,
ending in Rosa.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Buddy.</b> His story puts him with Imogen until 9:55, but Imogen never saw him (and Georgie
says it was just the two of them). One-sided, it clears nothing. His walk with Cassie, 9:55–10:05, agrees with hers — but Cassie isn’t
cleared for those minutes either, so it proves nothing for either of them.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Suspect</th><th>Cleared</th><th>Longest gap</th></tr>
<tr><td style="width:auto">Annabelle</td><td>9:30–9:45 (chain) · 9:45–10:15</td><td>none</td></tr>
<tr><td style="width:auto"><b>Buddy</b></td><td>10:05–10:15 only</td><td><b>35 minutes</b></td></tr>
<tr><td style="width:auto">Cassie</td><td>9:30–9:55 · 10:05–10:15</td><td>10 minutes</td></tr>
<tr><td style="width:auto">Franklin</td><td>9:30–9:45 (chain) · 9:45–10:15</td><td>none</td></tr>
<tr><td style="width:auto">Georgie</td><td>9:30–9:45 (chain) · 9:45–10:15</td><td>none</td></tr>
<tr><td style="width:auto">Imogen</td><td>all evening</td><td>none</td></tr></table>
<p class="small"><b>The traps.</b> Believe Buddy’s story and nobody has fifteen free minutes. Ignore the stories altogether and four people seem
to — Annabelle, Franklin, Georgie and Buddy.</p>
<p class="small"><b>Why there is no other answer.</b> Only Buddy is left uncleared long enough to reach the dock and come back.</p>
<div class="verdict"><p>Buddy Lisle walked down to the dock at half past nine, where Duncan Frawley was waiting to “talk about the old
days”. In the summer of 1979 a canoe had overturned on Lake Tamsin with two campers in it; Buddy had been the counselor on the dock, and he
hadn’t been on it. Duncan had covered for him for forty-six years, and had lately begun to ask for a little something in return.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "Camp Pinecrest", "ALIBI", 4, "Saturday, August 1") + """
<div class="scene">
<p>Camp Pinecrest closed in 1989, but its cabins still stand among the pines on the north shore of Lake Tamsin, and every ten years the
counselors of the summer of ’79 come back for a weekend of bug spray, bad singing and worse coffee.</p>
<p>At twenty past ten on Saturday night, the caretaker, Lem, found their old head counselor, Duncan Frawley, face down in the water beside the
dock. He had last been seen at half past nine, walking down the dock path with a flashlight.</p>
<p>The dock is at the far end of camp, down a long path through the woods. Six of the old counselors had the evening to themselves, and every
one of them has a story. Most of the stories lean on somebody else’s.</p>
<p class="you">“Alibis held up by alibis,” says Hazel, unpacking a stack of Benny’s notes on the dining-room table. “I want to know which
of them stand on something solid.”</p>
</div>
<div class="question"><p>Which suspect was left without a true alibi long enough to reach the dock and come back?</p></div>
<p class="small" style="text-align:left">The six: <b>Annabelle Croft</b>, <b>Buddy Lisle</b>, <b>Cassie Moreau</b>, <b>Franklin Oyelaran</b>,
<b>Georgie Hatch</b> and <b>Imogen Price</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Records and stories") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Dr. Ashby · Benny</span></div>
<p>Duncan died between <b>9:30 and 10:15</b>. From anywhere in camp, down to the dock, the deed, and back: <b>fifteen minutes</b> at the very least.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Hazel’s rules</span></div>
<p>A record or a non-suspect clears whoever it places, for the time it covers. A suspect’s story clears another suspect only if <b>both</b>
tell it, and the other is <b>already cleared</b> for that time.</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span>Records and non-suspects</span></div>
<p><b>Lem, the caretaker</b> (lodge kitchen all evening): “Imogen never left the lodge, 9:30 to 10:15. Franklin came into the kitchen at 9:45 to
help me with the mugs and stayed.” · <b>Rosa, at the camp store</b>: “Cassie was counting old T-shirts with me until 9:55. Franklin stood in
the doorway a while — I wasn’t watching the clock.” · <b>Pastor Wick</b>: “I met Annabelle and Georgie at the shore-path bench at 9:45, and we
walked to the campfire together, arriving 10:05.” · <b>Teddy’s photo at the fire, 10:05</b>: Annabelle, Georgie, Cassie and Buddy. <b>Gus</b>: “Nobody
left the fire after that until Lem shouted.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Annabelle Croft</span></div>
<p>“I sat on the camp-store steps with Franklin until 9:45, then crossed to the bench.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Buddy Lisle</span></div>
<p>“I was at the photo boards in the lodge with Imogen until 9:55. Then I met Cassie outside the store and we walked down to the fire.”</p></div>
<div class="card"><div class="tag"><b>E6</b><span>Cassie Moreau</span></div>
<p>“Franklin talked to me from the store doorway until 9:45. At 9:55 I met Buddy outside, and we walked down to the fire together.”</p></div>
<div class="card"><div class="tag"><b>E7</b><span>Franklin Oyelaran</span></div>
<p>“I was in the store doorway talking to Cassie until 9:45 — Annabelle was on the steps beside me the whole time. Then up to the kitchen.”</p></div>
<div class="card"><div class="tag"><b>E8</b><span>Georgie Hatch</span></div>
<p>“I was at the photo boards in the lodge with Imogen until 9:45 — just the two of us. Then I went down to the bench.”</p></div>
<div class="card"><div class="tag"><b>E9</b><span>Imogen Price</span></div>
<p>“Georgie was with me at the boards until 9:45. Buddy? I never saw Buddy all evening until the fire.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<p class="small" style="margin:0 0 4pt">Shade each stretch a record clears. Then add the stretches that a chain of agreed stories carries back to a record.</p>
<figure style="margin-top:0">{timeline_svg(["Annabelle", "Buddy", "Cassie", "Franklin", "Georgie", "Imogen"], start="9:30", end="10:15", row_h=44, label_every=5)}</figure>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:2.3in"></div>
<div class="notes-label">The suspect with fifteen minutes unaccounted for</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
