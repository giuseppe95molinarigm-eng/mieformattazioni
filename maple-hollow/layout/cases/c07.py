from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 7, "The Doctor Is In"

HINTS = ("""“Ruth was stung, and Otis sat right after her. Ruth can’t be in chair 1 — Lucinda’s there — so she is in chair 2 or
chair 3. Try both.”""",
         """“With Ruth in chair 2, look for the flu shot: it can’t be Fergus’s, and the yew rules out Otis. Follow clue 7 and
watch what happens to Ruth’s bee sting.”""")

SOLUTION = """
<div class="sol-head"><span class="n">7</span><span class="t">The Doctor Is In</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>The symptoms match only one plant on the poster: tingling and numbness of the lips
within minutes means <b>monkshood</b>. The question is who carried it.</p></div>
<div class="step"><span class="s">Step 2</span><p>Lucinda is in chair 1 (clue 4) and Ruth has the bee sting (clue 5), so Otis sits right
after Ruth (clue 2): Ruth 2 and Otis 3, or Ruth 3 and Otis 4. Suppose Ruth 2, Otis 3: Otis has the yew (clue 1) and
Fergus is in chair 4. The flu shot carried foxglove (clue 3), so it isn’t Otis’s, and it isn’t Fergus’s (clue 6): it is
Lucinda’s, in chair 1. The sprained wrist sits next to it (clue 7) — in chair 2, Ruth’s. But Ruth was stung. Impossible.
So <b>Ruth is in chair 3</b> with the <b>yew</b>, <b>Otis in chair 4</b> and <b>Fergus in chair 2</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>The flu shot is Lucinda’s or Otis’s. If it were Otis’s, the wrist would be next to
chair 4 — in chair 3, Ruth’s. So <b>Lucinda had the flu shot and the foxglove</b>, the <b>wrist is Fergus’s</b> in chair 2,
and <b>Otis came about his blood pressure</b>.</p></div>
<div class="step"><span class="s">Step 4</span><p>Monkshood and lily of the valley are left for Fergus and Otis. The lily wasn’t the
sprained wrist’s (clue 8), so <b>Fergus carried the monkshood</b>.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Chair</th><th>Patient</th><th>Plant</th><th>Complaint</th></tr>
<tr><td>1</td><td>Lucinda Shah</td><td>foxglove</td><td>flu shot</td></tr>
<tr><td>2</td><td>Fergus McKenna</td><td>monkshood</td><td>sprained wrist</td></tr>
<tr><td>3</td><td>Ruth Ingle</td><td>yew</td><td>bee sting</td></tr>
<tr><td>4</td><td>Otis Vandermeer</td><td>lily of the valley</td><td>blood pressure</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Step 2 tests the only other place Ruth could sit and shows it breaks a clue;
the rest is forced. Each of the eight clues is needed.</p>
<div class="verdict"><p>Fergus McKenna poisoned Clement Vane. Vane had bought the building that houses McKenna’s Bakery and doubled
the rent, then doubled it again. Fergus’s “sprained wrist” was real — he had sprained it kneading in a fury — but the
appointment was cover. While Vane was in the restroom, Fergus squeezed the monkshood’s roots into his thermos of peppermint
tea. Dr. Ashby took the poster down that evening to add a line about thermoses. He stood looking at the foxglove entry for
a long time before he put it back up.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Ashby Clinic", "GRID", 1, "A Wednesday in October") + """
<div class="scene">
<p>Every October the Garden Club holds its fall plant sale at Harvest Hall from eight to ten, and every October Dr. Ashby’s
waiting room fills up by eleven with people holding paper sacks. This year it also held Clement Vane, who owned half the
buildings on Main Street and had raised the rent on every one of them.</p>
<p>Vane came in for his gout, set his thermos of peppermint tea on the side table and went to the restroom. When he came back,
he drank, complained that his lips and tongue were “tingling, like after the dentist,” and then that his heart was
racing. By the time Dr. Ashby reached him, he had collapsed. He died on the way to the county hospital.</p>
<p>Four other patients were waiting in the four chairs. When Vane fell, Peg Lowry, the receptionist, swept their four
plant-sale sacks into the coat closet to clear the floor. Now nobody can say which sack was whose. The Garden Club’s tags
show what is in them: a <b>foxglove</b>, a <b>monkshood</b>, a <b>yew</b> sapling and a pot of <b>lily of the valley</b>.</p>
<p class="you">Dr. Ashby points at the poster on his wall. “I wrote that for the Garden Club two years ago,” he says. “I never
thought I’d be using it for this. Read it. It tells you which plant. Then Peg will tell you everything she remembers, and
you can tell the Chief whose sack it was.”</p>
</div>
<div class="question"><p>Who carried the poisonous plant into Clement Vane’s tea? Give each patient’s chair, plant and
complaint.</p></div>
<p class="small" style="text-align:left">The patients were <b>Ruth Ingle</b>, <b>Otis Vandermeer</b>, <b>Lucinda Shah</b> and
<b>Fergus McKenna</b>. Each sat in a different chair (numbered 1 to 4 in order of arrival), carried a different plant and had
come for something different (a flu shot, a sprained wrist, a bee sting, a blood-pressure check).</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The poster &amp; Peg’s memory") + """
<div class="poster">
<h4>Pretty Poisoners of the Northern Garden</h4>
<div class="by">Ashby Clinic · for the Tamsin Falls Garden Club</div>
<dl>
<dt>Foxglove<i>Digitalis</i></dt><dd>Slows and disturbs the heart. An overdose looks exactly like ordinary heart failure.
Victims often see <b>yellow halos around lights</b> before they collapse.</dd>
<dt>Monkshood<i>Aconitum</i></dt><dd><b>Tingling and numbness of the lips and tongue</b> within minutes, then a racing, failing heart.</dd>
<dt>Lily of the valley<i>Convallaria</i></dt><dd>Nausea and stomach pain first, then a slow, uneven heartbeat.</dd>
<dt>Yew<i>Taxus</i></dt><dd>Seeds and needles. Often <b>no warning at all</b> before sudden collapse.</dd>
</dl>
</div>
<p>Peg Lowry is not a suspect; she was at her desk the whole morning. What she remembers:</p>
<ol class="clues" style="margin:6pt 0 0">
<li>The yew was in the sack beside chair 3. <span class="aside">(“It kept poking my ankle.”)</span></li>
<li>Otis sat in the chair right after the bee-sting patient’s.</li>
<li>The patient waiting for a flu shot had bought the foxglove.</li>
<li>Lucinda was first in the door, so she had chair 1.</li>
<li>Ruth was there for a bee sting. <span class="aside">(“She got it at the plant sale. Bees love a plant sale.”)</span></li>
<li>Fergus did not come for a flu shot.</li>
<li>The sprained wrist sat right next to the flu shot.</li>
<li>The lily of the valley did not belong to the sprained wrist.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Patients", ["Ruth", "Otis", "Lucinda", "Fergus"],
                 [("Chair", ["Chair 1", "Chair 2", "Chair 3", "Chair 4"]),
                  ("Plant", ["Foxglove", "Monkshood", "Yew", "Lily"]),
                  ("Complaint", ["Flu shot", "Wrist", "Bee sting", "Blood pr."])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Chair</th><th>Patient</th><th>Plant</th><th>Complaint</th></tr>
<tr><td>1</td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td></tr>
<tr><td>3</td><td></td><td></td><td></td></tr><tr><td>4</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The poison (from the poster)</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">Who carried it — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
