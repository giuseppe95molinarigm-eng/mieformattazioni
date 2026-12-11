from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

HINTS = ("""“Two of the pies can be put on their tables straight away, dear. Start there.”""",
         """“Can Opal be at table 4? Think about her apron. Then ask yourself which even table the blue apron
can possibly be at.”""")

SOLUTION = """
<div class="sol-head"><span class="n">3</span><span class="t">A Slice of Spite</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Clue 1: the odd tables are 1 and 3, and it isn’t 1 — so the <b>pumpkin pie is at table 3</b>.
Clue 2: the <b>blueberry pie is at table 4</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p>Clue 3 leaves three possibilities: Wendell 1 and Opal 2, Wendell 2 and Opal 3, or Wendell 3 and
Opal 4. Opal wears green (clue 4) and the baker at table 4 wears yellow (clue 5), so Opal is not at table 4.</p></div>
<div class="step"><span class="s">Step 3</span><p>Clue 6: blue is at an even table. Table 4 is yellow, so <b>blue is at table 2</b>. If Opal were at
table 2 she would be wearing blue — but she wears green. So <b>Opal is at table 3</b> (pumpkin, green) and <b>Wendell at
table 2</b> (blue).</p></div>
<div class="step"><span class="s">Step 4</span><p>Harriet and Delia share tables 1 and 4. Table 4 is next to Opal’s table 3, which clue 7 rules out
for Harriet. So <b>Harriet is at table 1</b> and <b>Delia at table 4</b> (blueberry, yellow).</p></div>
<div class="step"><span class="s">Step 5</span><p>The only apron left is red, and the only baker without one is Harriet. Apple crumb and maple pecan
remain for tables 1 and 2; clue 8 gives Wendell the apple crumb and Harriet the maple pecan.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Table</th><th>Baker</th><th>Pie</th><th>Apron</th></tr>
<tr><td>1</td><td>Harriet Boone</td><td>maple pecan</td><td>red</td></tr>
<tr><td>2</td><td>Wendell Sykes</td><td>apple crumb</td><td>blue</td></tr>
<tr><td>3</td><td>Opal Greenleaf</td><td>pumpkin</td><td>green</td></tr>
<tr><td>4</td><td>Delia Marchetti</td><td>blueberry</td><td>yellow</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Every step above is forced by the clues; nothing is guessed. And every one
of the eight clues earns its place: leave any one out and a second arrangement sneaks in.</p>
<div class="verdict"><p>The red apron belonged to Harriet Boone. Twelve years of scorecards reading “competent but uninspired”
had worn through her patience; she ground enough of her late husband’s sleeping pills into the judge’s cup to make sure he
never woke up. She still insists the pecan deserved a ribbon.</p></div>
</div>"""


def render(P):
    page(case_header(3, "A Slice of Spite", "Autumn · The Leaves Fall", "Harvest Hall", "GRID", 1, "The Harvest Fair") + """
    <div class="scene">
    <p>For twenty-two years, Judge Homer Kettleby had presided over the Harvest Fair pie contest with a silver fork, a stack of
    scorecards and one iron rule: no ribbon, ever, for anything with raisins in it. He had made enemies of half the bakers in
    the county. This year, one of them did something about it.</p>
    <p>Between the third slice and the fourth, the judge took a long sip of tea, set down his fork, slumped across his
    scorecards — and never got up again. “It wasn’t the pie,” Dr. Ashby told Chief Dunmore, tilting the judge’s cup to the
    light. “Whatever went into this tea, it wasn’t sugar.”</p>
    <p>Gus Ferraro, who had spent the afternoon losing a wrestling match with the hall’s tea urn — and quietly cheering Homer’s
    war on raisins — remembered the moment. “One of the four finalists brought him a fresh cup, ten minutes before he went
    down. Didn’t see a face, but I saw the apron. Bright red.” Only the four finalists wore aprons that day, and at the first
    sign of trouble all four had pulled them off and stuffed them into the laundry bin. Nobody admits to the red one.</p>
    <p>Over at the cider table, Mabel Thistlewood sighed. “Your Aunt Winnie won this contest seven years running, you know.
    Wouldn’t touch the urn tea — said it tasted like a radiator. Carried her own little blue tin of chamomile everywhere she
    went and never drank a drop of anybody else’s. Homer should’ve taken the hint.”</p>
    <p class="you">Chief Dunmore hands you Benny’s notebook. “Four bakers, four pies, four tables, four aprons,” she says.
    “You’re the one who’s good with lists.”</p>
    </div>
    <div class="question"><p>Which finalist wore the red apron and poured the poisoned tea? Give each baker’s pie, table and apron.</p></div>
    <p class="small" style="text-align:left">The finalists are <b>Opal Greenleaf</b>, <b>Harriet Boone</b>, <b>Delia Marchetti</b> and
    <b>Wendell Sykes</b>. Each baked a different pie (apple crumb, pumpkin, maple pecan, blueberry), stood at a different table
    and wore a different apron (red, blue, yellow, green).</p>
    """, P, "Case 3", (3, "story"))

    page(cont_header(3, "A Slice of Spite", "Benny’s notes") + f"""
    <ol class="clues" style="margin-bottom:12pt">
    <li>The pumpkin pie sat at an odd-numbered table, but not at table 1.</li>
    <li>The blueberry pie was at the highest-numbered table.</li>
    <li>Opal’s table number was exactly one higher than Wendell’s.</li>
    <li>Opal wore the green apron. <span class="aside">(“It brings out my eyes.”)</span></li>
    <li>The baker in the yellow apron stood at table 4.</li>
    <li>The blue apron was at an even-numbered table.</li>
    <li>Harriet’s table was not next to Opal’s. <span class="aside">(They haven’t spoken since the Great Rhubarb Incident of 2009.)</span></li>
    <li>Wendell did not bake the maple pecan pie.</li>
    </ol>
    <figure>{harvest_hall()}<figcaption>Harvest Hall, 3:40 p.m. · the four tables stand in one row, numbered 1 to 4 from left to right.
    “Next to” means directly beside.</figcaption></figure>
    """, P + 1, "Case 3 · Evidence", (3, "evidence"))

    page(cont_header(3, "A Slice of Spite", "Worksheet") + f"""
    <div style="margin-top:4pt">{logic_grid("Bakers", ["Opal", "Harriet", "Delia", "Wendell"],
                     [("Pie", ["Apple crumb", "Pumpkin", "Maple pecan", "Blueberry"]),
                      ("Table", ["Table 1", "Table 2", "Table 3", "Table 4"]),
                      ("Apron", ["Red", "Blue", "Yellow", "Green"])])}</div>
    <table class="answer" style="margin-top:12pt"><tr><th>Table</th><th>Baker</th><th>Pie</th><th>Apron</th></tr>
    <tr><td>1</td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td></tr>
    <tr><td>3</td><td></td><td></td><td></td></tr><tr><td>4</td><td></td><td></td><td></td></tr></table>
    <div class="notes-label">The red apron belonged to</div><div class="notes" style="height:0.34in"></div>
    """, P + 2, "Case 3 · Worksheet", (3, "worksheet"))
    notes_page(3, P + 3)

