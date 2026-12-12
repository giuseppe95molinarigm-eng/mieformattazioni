from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 37, "Opening Day"

HINTS = ("""“The string tells you the position, not the person. So the real puzzle is the lineup card: who was playing third base
when the ball came through the fence?”""",
         """“Clues 1 and 2 both name the batter right before Wren — so Hank is the pitcher. Then ask where Lou can bat: someone has to
bat right before him.”""")

SOLUTION = """
<div class="sol-head"><span class="n">37</span><span class="t">Opening Day</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The string.</b> The only way into the dugout is the gap at the home-plate end
of the fence, and Benny’s string from the coach’s seat out through that gap runs straight to <b>third base</b>. The ball was thrown
by whoever was playing third.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The pitcher.</b> Hank bats right before Wren (clue 1), and so does the pitcher
(clue 2): <b>Hank is the pitcher</b>. Lou bats before Wren (clue 3) but cannot bat first, because someone — the first baseman — bats
right before him (clue 4). So Wren bats fourth or fifth.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>If Wren bats fourth</b>, Hank bats third, Lou second and the first baseman first.
The catcher and the third baseman bat back to back (clue 7) in slots that are neither Hank’s nor the first baseman’s: only 4–5 is
left. But then the catcher bats fourth and nobody after him is the second baseman (clue 5). Impossible.</p></div>
<div class="step"><span class="s">Step 4</span><p><b>So Wren bats fifth and Hank fourth.</b> The catcher–third pair is 1–2 or 2–3.
With 1–2, whoever bats right before Lou (in slot 2 or 3) would be the catcher or the third baseman, never the first baseman. So the
<b>catcher bats second and the third baseman third</b>. The first baseman must bat right before Lou, so Lou bats second — <b>Lou is
the catcher</b> — and the first baseman bats first.</p></div>
<div class="step"><span class="s">Step 5</span><p><b>The rest.</b> Wren, batting fifth, takes the last position: second base. Dot and
Skip fill slots 1 and 3, and Dot bats first (clue 6): Dot plays first base, and <b>Skip plays third</b>.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Bats</th><th>Player</th><th>Position</th></tr>
<tr><td>1</td><td>Dot Larkin</td><td>First base</td></tr><tr><td>2</td><td>Lou Bianchi</td><td>Catcher</td></tr>
<tr><td>3</td><td><b>Skip Tarrant</b></td><td><b>Third base</b></td></tr><tr><td>4</td><td>Hank Oduya</td><td>Pitcher</td></tr>
<tr><td>5</td><td>Wren Halloran</td><td>Second base</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The verification script finds exactly one lineup, and every one of the seven
clues is needed to reach it.</p>
<div class="verdict"><p>Skip Tarrant threw the ball. Coach Dale Pruitt had told him that morning he was being dropped to the bench
for Wren — after eleven seasons at third. During the infield warm-up, with the coach bent over the scorebook, Skip fired one throw
low and hard through the gap in the fence. “It got away from me,” he said. The bruise on the coach’s temple was exactly level with
the gap; a throw that “got away” from third base doesn’t find a hole six inches wide.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Tolliver Field", "MAP", 3, "Saturday, April 25") + """
<div class="scene">
<p>Opening day of the Tamsin Falls adult softball league, and the Kettles — sponsored by Gus, in Gus’s coffee-brown jerseys — are
warming up for the first game of the season. Their coach, Dale Pruitt, is sitting in the dugout on the first-base side with the
scorebook open on his knees.</p>
<p>The dugout is fenced in chain-link, floor to roof, except for one gap a few inches wide where a post was never put back, down at
the home-plate end. During infield practice a hard throw came through that gap and struck the coach on the temple. He was dead
before the ambulance reached the field.</p>
<p>Five Kettles were on the diamond at the time, each at their own position. Each says the ball wasn’t theirs.</p>
<p class="you">Benny, who never goes anywhere without a ball of kite string, has already tied one end to the coach’s seat. “There’s
only one hole,” he says. “A ball goes in a straight line. So does string.”</p>
</div>
<div class="question"><p>Which base does Benny’s string point to — and who was playing that position when the ball was thrown?</p></div>
<p class="small" style="text-align:left">On the field: <b>Hank Oduya</b>, <b>Lou Bianchi</b>, <b>Dot Larkin</b>, <b>Skip Tarrant</b>
and <b>Wren Halloran</b>. Each plays exactly one of pitcher, catcher, first base, second base and third base, and each has a
different place in the batting order, 1 to 5.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The field and the lineup card") + f"""
<figure style="margin-top:0">{ball_field()}<figcaption>Tolliver Field, from Benny’s sketch · the Kettles’ dugout on the first-base side</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>The lineup card · in the coach’s hand, partly torn away</span></div>
<p>The names and positions were on the half that tore off. Hazel pieces the rest together from the team.</p>
<ol class="clues">
<li>Hank bats right before Wren.</li>
<li>Wren bats right after the pitcher.</li>
<li>Lou bats somewhere before Wren.</li>
<li>Lou bats right after the first baseman.</li>
<li>The catcher bats somewhere before the second baseman.</li>
<li>Dot bats somewhere before Skip.</li>
<li>The catcher bats right before the third baseman.</li>
</ol></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s string</span></div>
<p>Tied to the back of the coach’s seat, pulled tight out through the gap in the fence and across the infield, it ends at a base.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>The umpire</span></div>
<p>“Nobody had moved off their position. Infield practice — everyone stays put and throws.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + logic_grid("Player", ["Hank", "Lou", "Dot", "Skip", "Wren"],
         [("Position", ["P", "C", "1B", "2B", "3B"]), ("Bats", ["1", "2", "3", "4", "5"])]) + """
<div class="notes-label">The string points to</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.4in"></div>
<div class="notes-label">The thrower</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
