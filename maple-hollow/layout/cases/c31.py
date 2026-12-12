from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 31, "April Fools"

HINTS = ("""“Rex can’t be right both times about who salted the sugar. And Hobart and Della can’t both be right about the coins.
Pairs like these tell you where the fibs must be.”""",
         """“Suppose Minnie rigged the bucket: she needs two fibs, everyone else exactly one. Follow it through. Then try the
others the same way.”""")

SOLUTION = """
<div class="sol-head"><span class="n">31</span><span class="t">April Fools</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Hobart on the bucket?</b> He’d need two fibs, so his second and third statements would be false:
Della did the snake. Then Minnie’s three statements are all true — no fib at all. Impossible.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Rex on the bucket?</b> Minnie’s third statement is false, so her other two are true: Della did the
snake. Then Hobart’s third is false, so his second must be true — Minnie did the snake. Two snakes. Impossible.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Della on the bucket?</b> Rex’s first statement is false. If Hobart did the coins, Rex’s third is
false too — two fibs for an innocent. If he didn’t, Rex didn’t do the salt either (Della needs two fibs: her second, and one about
Rex doing the snake or coins), so Rex’s second is false as well. Either way Rex fibs twice. Impossible.</p></div>
<div class="step"><span class="s">Step 4</span><p><b>Minnie on the bucket.</b> Her first statement is false and her third true, so to fib twice her
second is false: Della didn’t do the snake. Hobart’s third is then true and his second false (Minnie did the bucket), so his first is true:
he didn’t do the coins. Della’s second is false, so her other two are true: Rex did neither snake nor coins — <b>Rex did the salt</b>,
Della the <b>coins</b>, Hobart the <b>snake</b>. Rex: first false, second and third true. One fib each. Everything fits.</p></div>
<p class="small"><b>Why there is no other answer.</b> Only Minnie can be the bucket-rigger, and then the other three pranks fall into
place one way.</p>
<div class="verdict"><p>Minnie Gault killed Cyrus Pettibone. Cyrus had started the Bellwether Lane prank war in 1988 and had won
it every year since, and last April he had put a goat in Minnie’s sunroom during her bridge party. This year, with the whole lane
pranking at once, she swapped her bucket of water over his porch door for his own cast-iron kettle. She told one fib too many.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Bellwether Lane", "WITNESS", 3, "April 1st") + """
<div class="scene">
<p>The Bellwether Lane April Fools’ War has been fought every year since 1988, and its rules are written on a card pinned up in Cyrus
Pettibone’s porch: one prank each, no damage, no animals (since the goat), and — on April Fools’ Day only — every member may tell
<i>one</i> fib when asked about it, and no more. “It’s tradition,” says Cyrus’s card. “And it keeps things sporting.”</p>
<p>This year four neighbors each played one prank on Cyrus: salt in his sugar bowl, a rubber snake in his mailbox, quarters glued to his
front walk, and a bucket of water balanced over his porch door. When Cyrus came home at noon, the door swung, and it wasn’t a
bucket of water that came down. It was his own cast-iron kettle.</p>
<p>The four have all been asked, under the rules, what they did. Each made three statements. “Fair’s fair,” says Benny: “three
statements, one fib each, as per the card.” Hazel isn’t so sure. “Somebody here has more to hide than a rubber snake.”</p>
<p class="you">“The one who rigged the bucket,” she says, “has had to fib twice. Everybody else, just once. Sort it out.”</p>
</div>
<div class="question"><p>Who played which prank — and who rigged the bucket that killed Cyrus Pettibone?</p></div>
<p class="small" style="text-align:left">The pranksters: <b>Rex Talbot</b>, <b>Della Okafor</b>, <b>Hobart Lind</b> and <b>Minnie Gault</b>. Each played
exactly one of the four pranks.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Statements") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>Four pranks — <b>bucket</b>, <b>salt</b>, <b>snake</b>, <b>coins</b> — one per person. Each innocent prankster told exactly <b>one</b> fib in their
three statements. The bucket-rigger told exactly <b>two</b>.</p></div>
<div class="card"><div class="tag"><b>Rex</b><span>Rex Talbot</span></div>
<p>1. “Della did the salt.”<br>2. “I did the salt.”<br>3. “Hobart didn’t glue the coins.”</p></div>
<div class="card"><div class="tag"><b>Della</b><span>Della Okafor</span></div>
<p>1. “Rex didn’t do the snake.”<br>2. “Hobart glued the coins.”<br>3. “Rex didn’t glue the coins.”</p></div>
<div class="card"><div class="tag"><b>Hobart</b><span>Hobart Lind</span></div>
<p>1. “I didn’t glue the coins.”<br>2. “Minnie did the snake.”<br>3. “Della didn’t do the snake.”</p></div>
<div class="card"><div class="tag"><b>Minnie</b><span>Minnie Gault</span></div>
<p>1. “I didn’t rig the bucket.”<br>2. “Della did the snake.”<br>3. “Rex didn’t rig the bucket.”</p></div>
<div class="card wide"><div class="tag"><b>E2</b><span>Ledger</span></div>
<p>Has been sitting on Cyrus’s porch rail all morning, watching the lane, and declines to make any statement whatsoever.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Witness worksheet") + f"""
<div style="margin-top:4pt">{simple_grid("Prankster", ["Rex", "Della", "Hobart", "Minnie"], "Prank",
                                        ["Bucket", "Salt", "Snake", "Coins"], cell="0.62in")}</div>
<table class="answer" style="margin-top:12pt"><tr><th>If the bucket was…</th><th>Rex 1 · 2 · 3</th><th>Della 1 · 2 · 3</th><th>Hobart 1 · 2 · 3</th><th>Minnie 1 · 2 · 3</th><th>Works?</th></tr>
<tr><td style="height:0.6in;width:1.2in">Rex’s</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.6in">Della’s</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.6in">Hobart’s</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.6in">Minnie’s</td><td></td><td></td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The bucket-rigger — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
