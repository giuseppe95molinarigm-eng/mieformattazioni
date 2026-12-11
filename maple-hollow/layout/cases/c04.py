from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 4, "The Book Club Will Now Come to Order"

HINTS = ("""“Look at Ivan’s statement first. It is true exactly when Hester’s is true — so those two stand or fall together.”""",
         """“Try each of the four as the one who climbed the stairs and count the false statements. Only one try gives you
exactly two, dear.”""")

SOLUTION = """
<div class="sol-head"><span class="n">4</span><span class="t">The Book Club Will Now Come to Order</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Ivan only vouches for Hester, so <b>Ivan’s statement is true exactly when Hester’s is</b>.
The two of them are either both honest or both lying.</p></div>
<div class="step"><span class="s">Step 2</span><p>Suppose they are both lying. Exactly two statements are false, so Josephine and Kenneth
would be telling the truth — and Josephine says Ivan went up. But if Ivan was the one on the stairs, Hester and Kenneth
were both downstairs and Hester’s statement is true after all. That contradicts the supposition. So <b>Hester and Ivan are
telling the truth</b>, and <b>Josephine and Kenneth are the two liars</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>Hester is honest, so <b>neither Hester nor Kenneth went up</b>. Josephine is lying, so
<b>Ivan didn’t go up either</b>. Only one person is left: <b>Josephine climbed the stairs</b>. Check: Kenneth’s “neither did
Josephine” is indeed false.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>If this person went up…</th><th>False statements</th><th>Count</th></tr>
<tr><td style="width:auto">Hester</td><td>Hester, Ivan, Josephine</td><td>3</td></tr>
<tr><td style="width:auto">Ivan</td><td>none</td><td>0</td></tr>
<tr><td style="width:auto">Josephine</td><td>Josephine, Kenneth</td><td><b>2</b></td></tr>
<tr><td style="width:auto">Kenneth</td><td>all four</td><td>4</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The table tries all four climbers; only Josephine gives exactly two false
statements, as Mabel said. Without Mabel’s count, Hester and Kenneth would still be possible.</p>
<div class="verdict"><p>Josephine Clay pushed Desmond Ruck. Under the name Lavinia Steele she has written nineteen romance novels
that the whole club pretends not to read, and Desmond had found out. His next column was to be titled “Our Local Lavinia,”
and it was a review. Kenneth Moody lied because he saw her go up the stairs and decided he hadn’t. The two of them have
been courting since spring. He has been charged with obstruction, and has asked Mabel whether he may stay in the club.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Tamsin Falls Public Library", "WITNESS", 1, "A Tuesday evening in October") + """
<div class="scene">
<p>Mabel Thistlewood has run the Tuesday Book Club for forty years, and in forty years only one member has ever been asked to
leave (in 1991, for reading ahead). This month’s book was <i>Death Comes to the Vicarage</i>. Desmond Ruck, who writes the
<i>Gazette</i>’s “Ruck’s Reads” column, had already given it one star, out loud, twice.</p>
<p>At 7:30, Mabel called the break and went to put the kettle on. At 7:45 she rang her little brass bell. Desmond didn’t come.
He lay on the reading-room floor below the mezzanine, beneath the iron railing he had been leaning on all evening to
look down at everyone. “That railing is waist-high,” says Dr. Ashby. “Nobody goes over it by accident.”</p>
<p>“There is one way up to the mezzanine,” Mabel tells the Chief, knitting at full speed, “and that’s the iron spiral stair. It
rings like a church bell. During the break it rang once going up and once coming down. One person. I was at the
staff-room door the whole time, but the stair is around the corner and I couldn’t see who it was.”</p>
<p>She sets down her needles. “And two of my members are lying to you, Hazel. Two exactly. Forty years — I know when
someone hasn’t done the reading.”</p>
<p class="you">The Chief hands you Benny’s notebook. “Four statements. Mabel is never wrong about lying. Find the one who climbed
the stairs.”</p>
</div>
<div class="question"><p>Who went up to the mezzanine and pushed Desmond Ruck — and who is the second liar?</p></div>
<p class="small" style="text-align:left">The four members present besides Mabel and Desmond were <b>Hester Lindqvist</b>, a retired
nurse; <b>Ivan Petrosyan</b>, the high-school chemistry teacher; <b>Josephine Clay</b>, who runs the yarn shop; and
<b>Kenneth Moody</b>, the town assessor.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The statements") + """
<div class="evidence" style="grid-template-columns:1fr">
<div class="card"><div class="tag"><b>Fact</b><span>Mabel · the stairs</span></div>
<p>Exactly <b>one</b> of the four went up the spiral stair during the break, and that person pushed Desmond. Nobody else
was on the mezzanine.</p></div>
<div class="card"><div class="tag"><b>Fact</b><span>Mabel · the liars</span></div>
<p>Of the four statements below, exactly <b>two</b> are true and exactly <b>two</b> are false.</p></div>
<div class="card"><div class="tag"><b>S1</b><span>Hester Lindqvist</span></div>
<p>“I spent the whole break downstairs in Mysteries, and Kenneth was down there with me. He kept rearranging the Agatha
Christies by year.”</p></div>
<div class="card"><div class="tag"><b>S2</b><span>Ivan Petrosyan</span></div>
<p>“Everything Hester just told you is true. I’d stake my Bunsen burner on it.”</p></div>
<div class="card"><div class="tag"><b>S3</b><span>Josephine Clay</span></div>
<p>“It was Ivan who went up those stairs. I heard him humming. He always hums the periodic table.”</p></div>
<div class="card"><div class="tag"><b>S4</b><span>Kenneth Moody</span></div>
<p>“I never left the ground floor, and neither did Josephine. We were by the window the whole time — discussing the book.”</p></div>
</div>
<p class="small" style="margin-top:10pt"><i>A statement made of two parts joined by “and” is true only if both parts are true.</i></p>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    rows = "".join(f'<tr><td style="width:1.3in">{p}</td><td></td><td></td><td></td><td></td><td></td></tr>'
                   for p in ("Hester", "Ivan", "Josephine", "Kenneth"))
    page(cont_header(N, TITLE, "Worksheet") + f"""
<p class="small" style="text-align:left">Suppose each member in turn was the one who climbed the stairs. Mark each statement
<b>T</b> (true) or <b>F</b> (false) under that supposition, then count the Fs. Mabel says the right row has exactly two.</p>
<table class="answer" style="margin-top:8pt"><tr><th>If this member went up…</th><th>S1 Hester</th><th>S2 Ivan</th><th>S3 Josephine</th><th>S4 Kenneth</th><th>False</th></tr>
{rows}</table>
<div class="notes-label" style="margin-top:18pt">The one who climbed the stairs — the killer</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">The second liar</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">Working</div><div class="notes" style="height:3.2in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
