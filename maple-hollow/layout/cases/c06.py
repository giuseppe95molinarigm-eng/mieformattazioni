from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 6, "Death on the Covered Bridge"

HINTS = ("""“Abner fished below the bridge. Could he have been on the south bank? Count how many people would then need it.”""",
         """“Once you know who stood where, read each statement again with the sight table in your other hand. Three of
them saw what their spot allows. One of them didn’t.”""")

SOLUTION = """
<div class="sol-head"><span class="n">6</span><span class="t">Death on the Covered Bridge</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Clue 1: Abner fished downstream, at spot 2 or spot 3. If he were at spot 3, on the south
bank, Maggie would be on the south bank too (clue 2) — and so would Delphine (clue 3). Three people, two south spots.
So <b>Abner fished at spot 2</b>, and <b>Maggie</b>, on the same north bank, <b>at spot 1</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p>Maggie is upstream, so Delphine is upstream too (clue 4), and on the south bank (clue
3): <b>Delphine at spot 4</b>. That leaves <b>Jasper at spot 3</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>Now check each statement against the sight table. Maggie (spot 1) and Delphine
(spot 4) both describe Heron Rock, which both spots can see. Abner (spot 2) describes the mill wheel, which spot 2 can
see. Jasper describes Orrin at the downstream window — but from spot 3 the willows hide the window completely. <b>The
only place Jasper could have watched Orrin from was the bridge itself.</b></p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Spot</th><th>Angler</th><th>Claims to have seen</th><th>Visible from there?</th></tr>
<tr><td>1</td><td>Maggie Shaw</td><td>the heron leaving Heron Rock</td><td>yes</td></tr>
<tr><td>2</td><td>Abner Cobb</td><td>the mill wheel jamming</td><td>yes</td></tr>
<tr><td>3</td><td>Jasper Quint</td><td>Orrin alone at the downstream window</td><td><b>no</b></td></tr>
<tr><td>4</td><td>Delphine Roux</td><td>the heron leaving Heron Rock</td><td>yes</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The four clues allow one placement out of 24; each clue is needed (without
any one of them, two placements fit). In that placement exactly one statement describes something its speaker could not
have seen.</p>
<div class="verdict"><p>Jasper Quint pushed Orrin Pell from the bridge window. His record-breaking derby trout had been weighed on
Orrin’s scale at 6:05 — and Orrin, gutting it, had found eleven lead sinkers inside. Jasper walked up the north-bank path
while everyone else watched their lines, and told the one story he thought nobody could check: what he’d seen at the
window. He had seen it, all right. From much closer than spot 3.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "The Covered Bridge &amp; Old Mill", "MAP", 1, "Derby morning, October") + """
<div class="scene">
<p>The Fall Trout Derby starts at first light and ends at noon, and for thirty years its weigh station has been a card table
inside the covered bridge, presided over by Orrin Pell of Pell’s Bait &amp; Tackle. Orrin weighed every fish twice, wrote
every weight in pencil, and had never once been accused of a mistake. He had, however, been accused of almost
everything else.</p>
<p>At a quarter past six, four anglers along the river heard a cry and a splash. Orrin had gone into the Tamsin from the
bridge’s downstream window. The current carried him two hundred yards before Abner Cobb could hook his jacket. Dr. Ashby
found a bruise on his chest the shape of the heel of a hand.</p>
<p>The four had each claimed one of the derby’s marked spots before dawn. Each swears they never left it, and each tells
you what they were looking at the moment they heard the splash.</p>
<p class="you">“The next morning Benny and I stood at every spot at a quarter past six,” Chief Dunmore says, “and wrote down
exactly what you can see from each one. Willows, alders, the bridge itself — they hide more than you’d think.” She unfolds
a map on the hood of the Buick. “Somebody told me what they saw from a place they weren’t.”</p>
</div>
<div class="question"><p>Who stood at which spot — and which angler pushed Orrin Pell?</p></div>
<p class="small" style="text-align:left">The anglers were <b>Abner Cobb</b>, a retired game warden; <b>Delphine Roux</b>, who teaches
French at the high school; <b>Jasper Quint</b>, last year’s derby champion; and <b>Maggie Shaw</b>, who has never won anything
and says so.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The river") + f"""
<figure style="margin-top:0">{river_bend()}<figcaption>The four marked spots · the bridge’s only window faces downstream</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>Sight table</b><span>Chief Dunmore &amp; Benny · checked at 6:15 a.m.</span></div>
<p><b>Spot 1:</b> Heron Rock — nothing of the bridge but its blank upstream wall. <b>Spot 2:</b> the downstream window and the
mill wheel. <b>Spot 3:</b> the mill wheel; the willows hide the window completely. <b>Spot 4:</b> Heron Rock; the alders hide
the bridge.</p></div>
<div class="card"><div class="tag"><b>S1</b><span>Maggie Shaw</span></div><p>“A heron took off from Heron Rock, right as I heard
it. Scared me half to death.”</p></div>
<div class="card"><div class="tag"><b>S2</b><span>Abner Cobb</span></div><p>“I had my back to the bridge, changing flies. I was
looking at the mill wheel — a branch had just jammed it.”</p></div>
<div class="card"><div class="tag"><b>S3</b><span>Jasper Quint</span></div><p>“I saw Orrin lean out of the downstream window, all
alone. Then he just — went. Must have been dizzy.”</p></div>
<div class="card"><div class="tag"><b>S4</b><span>Delphine Roux</span></div><p>“The heron. It left Heron Rock the second I heard
the splash, and I thought: that bird knows something.”</p></div>
</div>
<p style="margin-top:8pt">The anglers agree on these facts:</p>
<ol class="clues">
<li>Abner fished downstream of the bridge.</li>
<li>Maggie fished from the same bank as Abner. <span class="aside">(They argued about flies all morning.)</span></li>
<li>Delphine fished from the south bank.</li>
<li>Maggie and Delphine fished on the same side of the bridge — both upstream, or both downstream.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<figure style="margin-top:0">{river_bend()}<figcaption>Write each angler’s name by their spot</figcaption></figure>
<div style="margin-top:8pt">{simple_grid("Anglers", ["Abner", "Delphine", "Jasper", "Maggie"], "Spot", ["1", "2", "3", "4"])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Angler</th><th>Spot</th><th>Says they saw</th><th>Visible from there?</th></tr>
<tr><td>Maggie</td><td></td><td>the heron</td><td></td></tr><tr><td>Abner</td><td></td><td>the mill wheel</td><td></td></tr>
<tr><td>Jasper</td><td></td><td>the window</td><td></td></tr><tr><td>Delphine</td><td></td><td>the heron</td><td></td></tr></table>
<div class="notes-label">The angler who pushed Orrin</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
