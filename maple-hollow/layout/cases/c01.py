from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 1, "Reading of the Will"

HINTS = ("""“Mr. Crabbe came in after somebody and before somebody, dear. That leaves him only two of the four hours.”""",
         """“Try Mr. Crabbe at ten o’clock and follow clue 2 all the way through. The fur stole will tell you it can’t work.”""")

SOLUTION = """
<div class="sol-head"><span class="n">1</span><span class="t">Reading of the Will</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Clue 8 puts Celeste before Mortimer, and clue 6 puts Agnes after him. So Mortimer was
neither first nor last: <b>his appointment was at 10:00 or 11:00</b>. He wasn’t first, so he isn’t the house hunter
(clue 1), and clue 7 rules out the divorce and the lawsuit: <b>Mortimer came to change his will</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p>Suppose Mortimer came at 10:00. Then Celeste came at 9:00, and Agnes and Rex share
11:00 and noon. Rex can’t be at noon (clue 2 needs an hour after him), so Rex is at 11:00 and the tweed jacket at noon —
on Agnes. The 9:00 visitor buys the house (clue 1), Mortimer has the will, and the divorce must be at 10:00 or 11:00
(clue 4), so it is Rex’s. That leaves Agnes with the lawsuit — and the lawsuit came with the fur stole (clue 3), not the
tweed. Impossible. <b>So Mortimer came at 11:00</b>, and Agnes, who came after him, <b>at noon</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>Celeste and Rex share 9:00 and 10:00. If Rex came at 9:00, the tweed jacket would be
Celeste’s at 10:00 — but clue 5 says she never wears tweed. So <b>Rex came at 10:00</b>, the tweed is
<b>Mortimer’s</b> (clue 2), and <b>Celeste came at 9:00</b> to buy the house (clue 1).</p></div>
<div class="step"><span class="s">Step 4</span><p>The divorce was at 10:00 or 11:00 (clue 4); Mortimer had the will, so the
<b>divorce was Rex’s</b> and the <b>lawsuit Agnes’s</b> — with the <b>fur stole</b> (clue 3). Celeste wears neither denim
nor tweed (clue 5), so she wore the <b>yellow slicker</b>, and the <b>denim jacket</b> was Rex’s.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Time</th><th>Visitor</th><th>Business</th><th>Coat</th></tr>
<tr><td>9:00</td><td>Celeste Duvall</td><td>buy a house</td><td>yellow slicker</td></tr>
<tr><td>10:00</td><td>Rex Halloran</td><td>sign divorce papers</td><td>denim jacket</td></tr>
<tr><td>11:00</td><td>Mortimer Crabbe</td><td>change a will</td><td>tweed jacket</td></tr>
<tr><td>Noon</td><td>Agnes Wilder</td><td>sue a neighbor</td><td>fur stole</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Step 2 tries the only other hour Mortimer could have had and shows it
breaks a clue; everything else is forced. Each of the eight clues is needed: leave any one out and a second arrangement
fits.</p>
<div class="verdict"><p>Mortimer Crabbe had the eleven o’clock. He hadn’t come to change his own will at all: he wanted Mr. Quimby
to “find” a newer version of his late sister’s, leaving him the building on Mill Street instead of her stepdaughter.
Mr. Quimby said no, and said the words “bar association.” Daniel Webster settled the argument. At one o’clock, Chief
Dunmore opened the envelope and read Winnie’s will herself. The house, the cat and the shoebox were yours.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Quimby &amp; Quimby, Attorneys", "GRID", 1, "A Thursday in September") + """
<div class="scene">
<p>Ambrose T. Quimby, Esq., had drawn up every will in Tamsin Falls for thirty-eight years and read most of them aloud in the
voice he used for the weather. Your great-aunt Winnie’s was to be read at one o’clock on Thursday, in his office above
Haskell’s Hardware. You arrived early, holding a casserole someone had pressed on you at the post office.</p>
<p>At 11:58, his secretary, Dot Kimball, knocked to announce his noon appointment and found Mr. Quimby slumped across his
blotter. He had been struck down with the bronze bust of Daniel Webster he used as a doorstop. The inkwell had gone over
with him, and a black lake now covers most of his appointment book.</p>
<p>Dot spent the early morning at the Ashby Clinic having her eyes dilated. (“Routine,” she says. “And never again on a
workday.”) She can tell you coats and paperwork. She cannot tell you faces.</p>
<p class="you">Chief Dunmore takes off her hat. “Four appointments this morning, one at the top of each hour. Dot says
Quimby was alive and complaining about his coffee at eleven, as the ten o’clock left. The eleven o’clock went out the back
stairs around twenty to twelve, and the noon appointment was sitting in the waiting room when Dot knocked. Nobody else came
up those stairs.” She looks at you over her glasses. “Winnie always said you were good at puzzles.”</p>
<p>On the desk, under Daniel Webster, lies a fat envelope marked <i>MARSH — TO BE READ ALOUD</i>. It will have to wait.</p>
</div>
<div class="question"><p>Who had the eleven o’clock appointment — and killed Ambrose Quimby? Give each visitor’s time,
business and coat.</p></div>
<p class="small" style="text-align:left">The visitors were <b>Agnes Wilder</b>, <b>Mortimer Crabbe</b>, <b>Celeste Duvall</b> and
<b>Rex Halloran</b>. Each had a different appointment (9:00, 10:00, 11:00, noon), came on different business (to buy a house,
sign divorce papers, change a will, sue a neighbor) and hung a different coat on the stand (a tweed jacket, a yellow
slicker, a fur stole, a denim jacket).</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "What Dot remembers") + f"""
<ol class="clues" style="margin-bottom:12pt">
<li>The house hunter was the first appointment of the day. <span class="aside">(“Nine sharp, checkbook out.”)</span></li>
<li>Mr. Halloran’s appointment was exactly one hour before the tweed jacket’s.</li>
<li>The fur stole came in with the lawsuit against a neighbor. <span class="aside">(“Something about an apple tree.”)</span></li>
<li>The divorce papers were signed neither at the first appointment nor at the last.</li>
<li>Miss Duvall wore neither the denim nor the tweed. <span class="aside">(“Florists don’t do tweed.”)</span></li>
<li>Mrs. Wilder’s appointment was later than Mr. Crabbe’s.</li>
<li>Mr. Crabbe wasn’t there about a divorce, and he isn’t the suing kind.</li>
<li>Miss Duvall’s appointment was earlier than Mr. Crabbe’s.</li>
</ol>
<figure>{appointment_book()}<figcaption>Mr. Quimby’s appointment book, as Benny found it · only the hours survived the ink</figcaption></figure>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Visitors", ["Agnes", "Mortimer", "Celeste", "Rex"],
                 [("Time", ["9:00", "10:00", "11:00", "Noon"]),
                  ("Business", ["House", "Divorce", "Will", "Neighbor"]),
                  ("Coat", ["Tweed", "Slicker", "Fur stole", "Denim"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Time</th><th>Visitor</th><th>Business</th><th>Coat</th></tr>
<tr><td>9:00</td><td></td><td></td><td></td></tr><tr><td>10:00</td><td></td><td></td><td></td></tr>
<tr><td>11:00</td><td></td><td></td><td></td></tr><tr><td>Noon</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The eleven o’clock visitor — and the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
