from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 49, "The Founders’ Day Gala"

HINTS = ("""“Clues 5, 10 and 8 make a chain of four seats in a row: mousse, then the coffee drinker, then crumble, then praline. It can
start at seat 1 or seat 2. Try both.”""",
         """“If the chain starts at seat 1, follow clues 12 and 1 to place Philippa, Cordelia and Bertram — then look at who gave the
first toast, and at clue 3.”""")

SOLUTION = """
<div class="sol-head"><span class="n">49</span><span class="t">The Founders’ Day Gala</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Two chains.</b> Clues 5, 10 and 8 give four seats in a row: mousse, coffee, crumble, praline — starting at seat 1
or 2. Clues 1 and 7 give three: Cordelia, Bertram, the punch drinker.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Starting at seat 1?</b> Mousse 1, coffee 2, crumble 3, praline 4. The maple, right before Philippa (12), must be in seat 2,
so Philippa is in 3 and the lemon in 5. Only Cordelia 1, Bertram 2, punch 3 fits. Cider can’t sit next to the coffee in seat 2 (2), so it is in seat 4 or 5,
and champagne, kept away from cider (11), can only be Cordelia’s in seat 1. Then Cordelia gave the first toast (9) — but Augusta toasted right before
the mousse, Cordelia’s (3). Impossible.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>So the chain starts at seat 2:</b> mousse 2, coffee 3, crumble 4, <b>praline 5</b>. If the maple were in seat 1, Philippa would be in 2,
and only Cordelia 3, Bertram 4, punch 5 would fit; cider would have to be seat 1 (2), so Augusta (no cider, 4) is in seat 5 and Montgomery in seat 1 with
the maple — but Montgomery toasted at least two places before the maple eater (13), himself. So the maple is in seat 3 and Philippa in 4; then
<b>Cordelia 2, Bertram 3, Philippa 4</b>, with the punch. Seat 1 has the lemon.</p></div>
<div class="step"><span class="s">Step 4</span><p><b>Drinks and toasts.</b> Cider is in seat 1 or 5 (2). Champagne gave the first toast (9), so it isn’t Cordelia’s
(clue 3 again); it is in seat 1 or 5, and it toasted before the praline in seat 5 (6): <b>champagne in seat 1, cider in seat 5</b>, tea for Cordelia.
Augusta takes no cider (4): Augusta is in seat 1 and toasted first; <b>Montgomery is in seat 5</b>. Cordelia toasted second (3); clue 13 gives
Montgomery third, Philippa fourth and Bertram last.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Seat</th><th>Guest</th><th>Dessert</th><th>Drink</th><th>Toast</th></tr>
<tr><td>1</td><td style="width:auto">Augusta Lowell</td><td>Lemon cake</td><td>Champagne</td><td>1st</td></tr>
<tr><td>2</td><td style="width:auto">Cordelia Finch</td><td>Chocolate mousse</td><td>Tea</td><td>2nd</td></tr>
<tr><td>3</td><td style="width:auto">Bertram Haynes</td><td>Maple pie</td><td>Coffee</td><td>5th</td></tr>
<tr><td>4</td><td style="width:auto">Philippa Ashgrove</td><td>Berry crumble</td><td>Punch</td><td>4th</td></tr>
<tr><td>5</td><td style="width:auto"><b>Montgomery Reed</b></td><td><b>Praline tart</b></td><td>Cider</td><td>3rd</td></tr></table>
<div class="verdict"><p>Montgomery Reed passed Honoria Vane his praline tart “to try,” knowing that she could not eat a peanut and that the kitchen had
used peanut praline for the first time this year. Honoria had just told the Founders’ Committee she meant to leave her house on the Green to the town
instead of to her nephew — Montgomery. As the ambulance pulled away, Dr. Ashby stood up at the head table, tapped his glass, and asked the Chief, in
front of everyone, to reopen the file on Winifred Marsh.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "Town Hall", "GRID", 4, "Monday, August 31") + """
<div class="scene">
<p>Founders’ Day ends the summer in Tamsin Falls: a parade at noon, a band concert at four, and in the evening the Gala, black tie, in the Vickery wing
of Town Hall. At the head table sit five members of the Founders’ Committee, in seats 1 to 5, and at the right-hand end, in seat 6, this year’s guest of
honor — Honoria Vane, ninety-one, the last of the Vanes of the Green.</p>
<p>Each of the five gave a toast. During the last of them Honoria put her hand to her throat and fell forward among the desserts. Dr. Ashby, at the
next table, was beside her in seconds. “Peanut,” he said. “She’s carried an injector for seventy years. Where is it?” It was not in her bag.</p>
<p>On her plate was half a praline tart — the only peanut dish on the menu. Honoria had ordered the lemon cake. The tart had been passed along the table
by her neighbor.</p>
<p class="you">“Seat 5,” says Hazel. “Whoever had the praline and sat in seat 5. Unfortunately the place cards went into the punch.”</p>
</div>
<div class="question"><p>Give each committee member’s seat, dessert, drink and place in the toasts — and say who passed Honoria the praline tart.</p></div>
<p class="small" style="text-align:left">The committee: <b>Augusta Lowell</b>, <b>Bertram Haynes</b>, <b>Cordelia Finch</b>, <b>Montgomery Reed</b> and <b>Philippa
Ashgrove</b>. Desserts: <b>praline</b> tart, <b>lemon</b> cake, <b>maple</b> pie, chocolate <b>mousse</b>, berry <b>crumble</b>. Drinks: <b>champagne</b>, <b>cider</b>,
<b>punch</b>, <b>coffee</b>, <b>tea</b>. Toasts: <b>1st</b> to <b>5th</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The head table") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>The head table · seats numbered left to right, as the room sees it</span></div>
<p style="font-family:var(--type);text-align:center;letter-spacing:0.15em;margin:4pt 0">[ 1 ] [ 2 ] [ 3 ] [ 4 ] [ 5 ] [ 6 · Honoria ]</p>
<p class="small" style="margin:0">“Next to” means in the seat immediately to either side.</p></div>
<div class="card wide"><div class="tag"><b>E2</b><span>What the waiters, the band and the photographer remember</span></div>
<ol class="clues">
<li>Cordelia’s seat number is one lower than Bertram’s.</li>
<li>The coffee drinker did not sit next to the cider drinker.</li>
<li>Augusta gave her toast immediately before the one who ate the mousse.</li>
<li>Augusta did not drink cider.</li>
<li>The mousse eater’s seat number is one lower than the coffee drinker’s.</li>
<li>The champagne drinker toasted before the one who had the praline tart.</li>
<li>Bertram’s seat number is one lower than the punch drinker’s.</li>
<li>The crumble eater’s seat number is one lower than the praline eater’s.</li>
<li>The champagne drinker gave the first toast.</li>
<li>The coffee drinker’s seat number is one lower than the crumble eater’s.</li>
<li>The cider drinker did not sit next to the champagne drinker.</li>
<li>The maple-pie eater’s seat number is one lower than Philippa’s.</li>
<li>Montgomery toasted at least two places before the one who ate the maple pie.</li>
</ol></div>
<div class="card"><div class="tag"><b>E3</b><span>The kitchen</span></div>
<p>“One dessert and one drink each, all different. Only the praline tart had peanut in it — the first year we’ve made it that way.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Dr. Ashby</span></div>
<p>“The tart killed her. Whoever passed it knew where her injector was — and that it wasn’t in her bag tonight.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:2pt">{logic_grid("Guest", ["Augusta", "Bertram", "Cordelia", "Montg.", "Philippa"],
     [("Seat", ["1", "2", "3", "4", "5"]), ("Dessert", ["praline", "lemon", "maple", "mousse", "crumble"]),
      ("Drink", ["champ.", "cider", "punch", "coffee", "tea"]), ("Toast", ["1st", "2nd", "3rd", "4th", "5th"])])}</div>
<div class="notes-label">Seat 5, with the praline</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
