from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 22, "The Attic at Bellwether Lane"

HINTS = ("""“Suppose Dixie is the honest one. Then both her statements are true — where does that put Slats? Does that fit
what everyone else says?”""",
         """“Try each burglar as the honest one. Only one choice lets the other two be wrong about everything.”""")

SOLUTION = """
<div class="sol-head"><span class="n">22</span><span class="t">The Attic at Bellwether Lane</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>If Dixie is honest:</b> she was in the van and Slats was in the attic, so Lenny
was on the porch. Then Lenny’s first statement (“I was the lookout”) is true — but a liar’s statements are all false.
Impossible.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>If Lenny is honest:</b> he was the lookout and Dixie was in the van, so Slats
was in the attic. But then Dixie’s first statement (“I was in the van”) is true. Impossible.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>If Slats is honest:</b> he was on the porch and Lenny never left the van, so
<b>Dixie was in the attic</b>. Check the liars: Dixie wasn’t in the van and Slats wasn’t in the attic — both false. Lenny wasn’t
the lookout and Dixie wasn’t in the van — both false. Everything fits.</p></div>
<p class="small"><b>Why there is no other answer.</b> Only one of the three choices works, and it leaves one burglar in the attic.
(Even if a liar could mix one truth with one lie, Dixie is still the only one who fits.)</p>
<div class="verdict"><p>Dixie Fontaine killed Bert “the Ferret” Gandy. The two of them were going through the desk under the
eaves when the Ferret found an envelope of cash Winnie had tucked away for the church roof, and pocketed it. Dixie saw.
She hit him with Winnie’s old flatiron and was halfway down the ladder when Benny’s flashlight found the van. As for who
hired them — “a man in a car, in Carver Junction, who wanted old papers” — none of the three could say more. You put the
diary page somewhere safe.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "14 Bellwether Lane", "WITNESS", 2, "A Saturday night in January") + """
<div class="scene">
<p>You came home from the Copper Kettle at ten o’clock to find a van in your driveway with its engine running, a man on your
porch pretending to read your gas meter, and Ledger on the stairs with his tail like a bottle brush.</p>
<p>Benny was there in four minutes. By then the man on the porch had run for the van, and a woman was halfway down the
attic ladder. Up in the attic, by Winnie’s old desk under the eaves, lay a fourth man — Bert Gandy, known to the State
Police as “the Ferret” — struck down with Winnie’s cast-iron flatiron. The desk drawers were all pulled out.</p>
<p>Lieutenant Kessler drove over from Carver Junction, looked at the three burglars lined up in your kitchen and announced
that it was “a simple matter of who was in the attic.” Then he went back to Carver Junction.</p>
<p>All three agree on one thing: one of them went up with the Ferret, one kept watch on the porch, and one waited in the
van. Benny didn’t see who came from where. And they agree on nothing else.</p>
<p class="you">Hazel sits down at your kitchen table. “One of these three is telling the truth,” she says. “The other two
haven’t said a true word all night. Your aunt was good at this sort of thing.”</p>
</div>
<div class="question"><p>Who is the honest burglar? Where was each of the three — and who killed the Ferret?</p></div>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Statements") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>Three burglars: one in the attic, one on the porch, one in the van. One of them is telling the whole truth. The other two
lie in <b>both</b> their statements. Whoever was in the attic killed the Ferret: nobody else went up.</p></div>
<div class="card"><div class="tag"><b>Slats</b><span>Slats Mulroney</span></div>
<p>“I was the lookout on the porch.”<br>“Lenny never left the van.”</p></div>
<div class="card"><div class="tag"><b>Dixie</b><span>Dixie Fontaine</span></div>
<p>“I was in the van the whole time.”<br>“Slats went up to the attic with Bert.”</p></div>
<div class="card"><div class="tag"><b>Lenny</b><span>Lenny Vosko</span></div>
<p>“I was the lookout.”<br>“Dixie was in the van with me.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Ledger</span></div>
<p>Will not go up the attic ladder. Sat on Dixie’s coat all evening and growled when she asked for it back.</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span>In the back of the desk’s bottom drawer</span></div>
<p>A single page torn from a small diary, in your great-aunt’s neat clerk’s hand. The Ferret had missed it.</p>
<p class="typed" style="line-height:1.5">Wed. Oct 29 — Took the office counterfeit lamp to the Society after hours. The 1789 paper glows.
It shouldn’t. Wrote to the Society.<br>
Thurs. Oct 30 — Morning cup as usual, felt grand. Called P. to cancel lunch: a visitor at two, about the house.<br>
Evening — Halos, yellow, around every lamp tonight. Call Dr. A. in the morning.</p>
<p>The rest of the diary is not in the desk.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Witness worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>If the honest one is…</th><th>Then the roles are…</th>
<th>Slats’s statements</th><th>Dixie’s statements</th><th>Lenny’s statements</th><th>Possible?</th></tr>
<tr><td style="height:0.9in;width:1.1in">Slats</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.9in">Dixie</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.9in">Lenny</td><td></td><td></td><td></td><td></td><td></td></tr></table>
<table class="answer" style="margin-top:12pt"><tr><th>Burglar</th><th>Attic, porch or van?</th></tr>
<tr><td style="width:1.6in">Slats</td><td></td></tr><tr><td>Dixie</td><td></td></tr><tr><td>Lenny</td><td></td></tr></table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.6in"></div>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
