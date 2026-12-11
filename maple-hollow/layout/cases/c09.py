from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 9, "Hayride to Nowhere"

HINTS = ("""“Leland’s seat is known. So ‘right beside Leland’ leaves Sunny exactly one place to sit.”""",
         """“Put Barney behind Sunny, then see how many left-side seats are still open for Ophelia.”""")

SOLUTION = """
<div class="sol-head"><span class="n">9</span><span class="t">Hayride to Nowhere</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Leland sat in row 2, right. The only seat right beside him is row 2, left — so
<b>Sunny sat in row 2, left</b> (clue 2), and <b>Barney</b>, directly behind her, <b>in row 3, left</b> (clue 3).</p></div>
<div class="step"><span class="s">Step 2</span><p>Ophelia sat on the left (clue 4); the only left seat still free is row 1, so
<b>Ophelia sat in row 1, left</b>. Ned sat in the front row (clue 1): <b>row 1, right</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>One seat is left — row 3, right, directly behind Leland — and one rider:
<b>Gwendolyn</b>.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Row</th><th>Left</th><th>Right</th></tr>
<tr><td>1</td><td>Ophelia Grant</td><td>Ned Pickett</td></tr>
<tr><td>2</td><td>Sunny Alvarez</td><td>Leland Pierce</td></tr>
<tr><td>3</td><td>Barney Kowal</td><td>Gwendolyn Shore</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Of the 120 ways to seat five riders in five seats, only this one fits all four
clues, and each clue is needed. Dr. Ashby’s finding leaves only one seat from which the blow could be struck: the one
directly behind Leland.</p>
<div class="verdict"><p>Gwendolyn Shore struck Leland Pierce in the dark of the barn. Pierce was a developer from Carver Junction
who had been buying up farmland along the Tamsin — and who had just bought the mortgage on the Shore orchard, with
foreclosure papers in his coat pocket. Gwendolyn had booked the seat behind him a week before. She told Benny she
had “always liked the back.”</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Tolliver Farm", "MAP", 1, "Halloween night") + """
<div class="scene">
<p>The Tolliver Farm hayride has run every Halloween since the Eisenhower administration: one tractor, one wagon, six
hay-bale seats, and a twenty-minute loop through the orchard that ends in the Haunted Barn, where Old Man Tolliver’s
grandsons jump out of stalls in rubber masks. Each rider is handed a big rubber flashlight at the start. Inside the barn,
all flashlights must be off. That’s the fun.</p>
<p>The wagon spent forty-five seconds in the pitch dark of the barn. When it rolled out into the moonlight, Leland Pierce, a
land developer from Carver Junction, was slumped forward in his seat. Dr. Ashby, who had been handing out cider at the
gate, reached him first.</p>
<p>“One blow, to the back of the head, with something heavy — one of those flashlights, I’d say,” he tells the Chief. “Struck
from directly behind, by someone sitting down. From any other seat you couldn’t reach the back of his head over the bales.”</p>
<p class="you">The grandsons swear nobody left the wagon, and the driver, looking back the moment they left the barn, saw everyone
in a seat. The flashlights were all tossed into the same bin. Chief Dunmore hands you the ride sheet. “Five riders besides
Leland, six seats. Benny got four facts that every rider agrees on. Seat them.”</p>
</div>
<div class="question"><p>Where did each rider sit — and who struck Leland Pierce?</p></div>
<p class="small" style="text-align:left">The other riders were <b>Gwendolyn Shore</b>, who grows apples; <b>Barney Kowal</b>, a plumber;
<b>Ophelia Grant</b>, the high-school drama teacher; <b>Ned Pickett</b>, who sells insurance; and <b>Sunny Alvarez</b>, who runs the
farm stand.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The wagon") + f"""
<figure style="margin-top:0">{hay_wagon()}<figcaption>The Tolliver hay wagon from above · Leland’s seat shaded · “left” and “right” as the
riders face</figcaption></figure>
<p>Benny’s four facts, agreed by every rider:</p>
<ol class="clues" style="margin:6pt 0 12pt">
<li>Ned sat in the front row. <span class="aside">(“Best view of the tractor. Every year.”)</span></li>
<li>Sunny sat right beside Leland, on the same bench. <span class="aside">(He spent the ride trying to buy her farm stand.)</span></li>
<li>Barney sat directly behind Sunny.</li>
<li>Ophelia sat on the left side of the wagon.</li>
</ol>
<div class="card wide"><div class="tag"><b>Fact</b><span>Dr. Ashby</span></div>
<p>Only the rider sitting directly behind Leland could have struck the blow.</p></div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<figure style="margin-top:0">{hay_wagon(blank=True)}<figcaption>Write a name on each seat</figcaption></figure>
<div style="margin-top:10pt">{simple_grid("Riders", ["Gwendolyn", "Barney", "Ophelia", "Ned", "Sunny"], "Seat",
                                         ["1 L", "1 R", "2 L", "3 L", "3 R"], cell="0.42in")}</div>
<div class="notes-label" style="margin-top:14pt">Directly behind Leland — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
