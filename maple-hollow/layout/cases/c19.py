from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 19, "Secret Santa"

HINTS = ("""“Start with Doris: clues 5, 4 and 6 tell you what she got, what she gave and to whom.”""",
         """“The fruitcake giver got the mittens. Who can that be, once you know where the snow globe and the maple candy
went? Then remember: nobody drew their own name.”""")

SOLUTION = """
<div class="sol-head"><span class="n">19</span><span class="t">Secret Santa</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Doris.</b> Doris got the fruitcake (clue 5), so she gave the snow globe (clue 4),
and the snow globe went to Theo (clue 6): <b>Doris → Theo, snow globe</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Who got what.</b> Everyone but Theo still needs a gift from Lorraine, Marvin,
Pearl or Theo: Doris gets the fruitcake, Marvin the maple candy (clue 2), the fruitcake giver the mittens (clue 3), and the
last person the music box. The fruitcake giver can’t be Marvin (he gets the candy) or Theo (he got the globe), so it is Lorraine
or Pearl — and the other of the two gets the music box. Clue 7: Pearl didn’t get the music box. So <b>Pearl gave the fruitcake
to Doris</b> and got the mittens, and <b>Lorraine got the music box</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The last three.</b> Lorraine, Marvin and Theo gave the mittens (to Pearl),
the music box (to Lorraine) and the maple candy (to Marvin). Lorraine can’t give to herself and didn’t give the candy (clue 1):
she gave the mittens. Marvin can’t give to himself: <b>Marvin gave the music box</b>, and Theo gave the candy to Marvin.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Giver</th><th>Gave to</th><th>Gift</th></tr>
<tr><td style="width:auto">Lorraine</td><td>Pearl</td><td>mittens</td></tr><tr><td style="width:auto">Doris</td><td>Theo</td><td>snow globe</td></tr>
<tr><td style="width:auto">Marvin</td><td>Lorraine</td><td>music box</td></tr><tr><td style="width:auto">Pearl</td><td>Doris</td><td>fruitcake</td></tr>
<tr><td style="width:auto">Theo</td><td>Marvin</td><td>maple candy</td></tr></table>
<p class="small"><b>The trap.</b> The money fell out of the music box in the mayor’s hands, and everyone in the room looked at
her. But a gift is only ever touched by the person who gives it.</p>
<p class="small"><b>Why there is no other answer.</b> The seven clues and the rule allow just one way to draw the names. Each gift
sat locked in its giver’s desk until noon, so only the music box’s giver could have put the envelope in it.</p>
<div class="verdict"><p>Marvin Coe took the Holiday Fund. The road agent had lost $600 at the Carver Junction dog track in
November and meant to put it back before anyone counted. He tucked the envelope into the music box to get it past the front
desk, planning to swap the box for a spare before noon. Then Doris rang the bell early. The fund was paid out on Christmas Eve,
and Marvin spent January plowing the church parking lot for free.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Town Hall", "GRID", 2, "The Friday before Christmas") + """
<div class="scene">
<p>Every December the Town Hall staff draw names from the town clerk’s hat, and every year Doris Abernathy — who took over as
clerk when your great-aunt retired — insists that the gifts be modest, wrapped at home and handed over in person at the
noon party. This year she added a rule: “Gifts stay locked in your own desk until I ring the bell.”</p>
<p>At 10:45 Doris counted the Holiday Fund — $612 collected for the families on the county’s list — and put the envelope back in
her drawer. At noon she rang the bell. At 12:20 Mayor Lorraine Vickery opened her gift, a little music box that played
“Silent Night,” and the Holiday Fund envelope fell out onto the cookie tray.</p>
<p>“I have no idea how that got there,” the mayor said into a very long silence.</p>
<p>Nobody is dead. But the fund was meant to buy coats, and Doris is not a woman who lets things go.</p>
<p class="you">Hazel takes the hat — with all five names still in it — off the clerk’s counter. “Somebody gave the mayor that
box,” she says. “Work out who drew whose name.”</p>
</div>
<div class="question"><p>Who drew whose name, and what did each person give? Who gave the music box — and took the money?</p></div>
<p class="small" style="text-align:left">The five were <b>Mayor Lorraine Vickery</b>; <b>Doris Abernathy</b>, town clerk; <b>Marvin Coe</b>,
road agent; <b>Pearl Whitcomb</b>, tax collector; and <b>Theo Nakamura</b>, assessor.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The party") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>The rules · Doris’s memo</span></div>
<p>Each of us draws one name and gives that person one gift. Nobody draws their own name. Gifts stay locked in your own desk
until the bell, and you hand yours over yourself.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s note</span></div>
<p>Five desks, five keys, each kept by its owner. No sign of a forced lock. The envelope was taped inside the music box’s lid,
under the wrapping, which had not been disturbed.</p></div>
</div>
<p class="small" style="text-align:left;margin-top:8pt">The five gifts were a <b>fruitcake</b>, a <b>music box</b>, a pair of
<b>mittens</b>, a box of <b>maple candy</b> and a <b>snow globe</b>.</p>
<h3 class="line">What they remember</h3>
<ol class="clues">
<li>Lorraine did not give the maple candy. <span class="aside">(“I’d never. It sticks to your fillings.”)</span></li>
<li>Whoever gave the maple candy gave it to Marvin.</li>
<li>Whoever got the mittens gave the fruitcake.</li>
<li>Whoever got the fruitcake gave the snow globe.</li>
<li>The fruitcake went to Doris. <span class="aside">(“It always does.”)</span></li>
<li>The snow globe went to Theo.</li>
<li>Pearl did not get the music box.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Giver", ["Lorraine", "Doris", "Marvin", "Pearl", "Theo"],
                 [("Gave to", ["Lorraine", "Doris", "Marvin", "Pearl", "Theo"]),
                  ("Gift", ["Fruitcake", "Music box", "Mittens", "Maple candy", "Snow globe"])])}</div>
<p class="small" style="text-align:left">Tip: cross out the five squares where a giver meets their own name before you start.</p>
<table class="answer" style="margin-top:8pt"><tr><th>Giver</th><th>Gave to</th><th>Gift</th></tr>
<tr><td>Lorraine</td><td></td><td></td></tr><tr><td>Doris</td><td></td><td></td></tr><tr><td>Marvin</td><td></td><td></td></tr>
<tr><td>Pearl</td><td></td><td></td></tr><tr><td>Theo</td><td></td><td></td></tr></table>
<div class="notes-label">The music box came from — the thief</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
