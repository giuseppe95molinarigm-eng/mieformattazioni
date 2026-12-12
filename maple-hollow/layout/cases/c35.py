from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 35, "The Seed Swap"

HINTS = ("""“Clues 1, 7 and 6 make a chain: what Winona’s label says, Ferris brought; what Ferris’s label says, Leopold brought;
what Leopold’s label says, Bettina brought.”""",
         """“Clues 2 and 3 leave Winona three possible envelopes. Try garlic first: clues 8 and 9 then run straight down the
chain.”""")

SOLUTION = """
<div class="sol-head"><span class="n">35</span><span class="t">The Seed Swap</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Two chains.</b> From clues 8, 9 and E2: the garlic was labeled “tulips,” the tulips “crocus,”
the daffodils “shallots.” From clues 1, 7 and 6: Winona’s label names what Ferris brought, Ferris’s names what Leopold brought, and
Leopold’s names what Bettina brought. Clues 2 and 3: Winona brought shallots, daffodils or garlic.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Winona brought garlic.</b> Her label says “tulips,” so <b>Ferris brought tulips</b>; his label says
“crocus,” so <b>Leopold brought crocus</b>. Leopold’s label names Bettina’s bulbs: shallots or daffodils. It can’t be “shallots” — that label
belongs to the daffodils — so it says “daffodils”: <b>Bettina brought the daffodils</b>, labeled “shallots,” and Hamlin brought the shallots,
labeled “garlic.” Clues 4 and 5 both hold.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The other choices fail.</b> If Winona brought the daffodils, her label says “shallots,” so Ferris brought
shallots; every way of finishing the chain then puts “garlic” on Ferris’s envelope (against clue 5) or the same label on two envelopes.
If Winona brought the shallots, Ferris brought tulips, garlic or crocus, and each choice puts “crocus” on Leopold’s envelope (against
clue 4), “garlic” on Ferris’s (against clue 5), or one label twice.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Gardener</th><th>Brought</th><th>Labeled</th></tr>
<tr><td style="width:auto">Ferris</td><td>tulips</td><td>crocus</td></tr><tr><td style="width:auto">Bettina</td><td>daffodils</td><td>shallots</td></tr>
<tr><td style="width:auto">Hamlin</td><td>shallots</td><td>garlic</td></tr><tr><td style="width:auto">Winona</td><td>garlic</td><td>tulips</td></tr>
<tr><td style="width:auto">Leopold</td><td>crocus</td><td>daffodils</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The nine clues and the shallots envelope allow one way to match envelopes, contents
and labels.</p>
<div class="verdict"><p>Bettina Lowry killed Clarence Tuttle. Every spring for thirty years Clarence had taken the shallots at the seed swap,
and every summer he had beaten Bettina for the blue ribbon in alliums at the county fair. This year she brought a packet of daffodil bulbs —
which look just like shallots once the papery skin is rubbed off — wrote SHALLOTS on the envelope, and left it on top of the pile where he
always reached first. The other labels were a joke of Hamlin’s, who switches everything round every year. Bettina had only borrowed the
joke.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Harvest Hall", "GRID", 3, "The last Saturday in April") + """
<div class="scene">
<p>The seed swap at Harvest Hall is the Garden Club’s gentlest event: a long table, a pile of brown envelopes, and gardeners trading
whatever they saved last fall. By tradition — Hamlin Doyle’s tradition, much resented — at least some envelopes are labeled wrong,
“to keep people on their toes.”</p>
<p>Clarence Tuttle took home the envelope marked SHALLOTS, as he did every year, and fried them with his eggs on Sunday morning. They
weren’t shallots. They were daffodil bulbs, which do a great deal of harm when eaten and look very like shallots once peeled. Clarence
died on Monday.</p>
<p>Five gardeners brought one envelope each, and each envelope bore one of five labels. Not one of them will say what they brought or
what they wrote. Mabel, who ran the table, can only remember scraps.</p>
<p class="you">“Five envelopes, five contents, five labels,” says Hazel. “One gardener wrote ‘shallots’ on a packet of daffodils. Find
out who.”</p>
</div>
<div class="question"><p>What did each gardener bring, and how was each envelope labeled? Who put daffodil bulbs in the envelope
marked SHALLOTS?</p></div>
<p class="small" style="text-align:left">The gardeners: <b>Ferris Oakes</b>, <b>Bettina Lowry</b>, <b>Hamlin Doyle</b>, <b>Winona Briar</b> and <b>Leopold
Kuhn</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Mabel’s scraps") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>Five envelopes, one per gardener. Contents: <b>shallots, daffodil bulbs, tulip bulbs, garlic, crocus corms</b>. Labels: the same five
words, each used once.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Dr. Ashby</span></div>
<p>The envelope Clarence took is labeled <b>SHALLOTS</b>. There are daffodil bulb skins in it. “Narcissus. No question.”</p></div>
</div>
<h3 class="line">What Mabel remembers</h3>
<ol class="clues">
<li>Winona’s label named whatever Ferris brought.</li>
<li>Winona did not bring tulips.</li>
<li>Winona did not bring crocus. <span class="aside">(“She says they’re vulgar.”)</span></li>
<li>Leopold’s envelope was not labeled “crocus.”</li>
<li>Ferris’s envelope was not labeled “garlic.”</li>
<li>Leopold’s label named whatever Bettina brought.</li>
<li>Ferris’s label named whatever Leopold brought.</li>
<li>The garlic was in the envelope labeled “tulips.”</li>
<li>The tulips were in the envelope labeled “crocus.”</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Gardener", ["Ferris", "Bettina", "Hamlin", "Winona", "Leopold"],
                 [("Brought", ["Shallots", "Daffodils", "Tulips", "Garlic", "Crocus"]),
                  ("Label", ["“Shallots”", "“Daffodils”", "“Tulips”", "“Garlic”", "“Crocus”"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Gardener</th><th>Brought</th><th>Labeled</th></tr>
<tr><td>Ferris</td><td></td><td></td></tr><tr><td>Bettina</td><td></td><td></td></tr><tr><td>Hamlin</td><td></td><td></td></tr>
<tr><td>Winona</td><td></td><td></td></tr><tr><td>Leopold</td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
