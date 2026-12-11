from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 5, "The Rare Book Room"
SLIPS = [("A Field Guide to Northern Mushrooms", "RETURNED 6:10 PM"), ("The Complete Pickler", "RETURNED 6:25 PM"),
         ("Teach Yourself the Accordion", "RETURNED 6:50 PM"), ("Knitting for Your Cat", "RETURNED 7:05 PM"),
         ("Covered Bridges of New England", "RETURNED 7:40 PM"), ("The Mysteries of Udolpho", None)]

HINTS = ("""“Two pairs of slips are forty minutes apart. Only one of those pairs leaves room for Silas fifteen minutes after
Nora.”""",
         """“Once Gertrude has her slip, Augie takes the next one. That leaves two patrons for two books — and Felix never
touched the bridges.”""")

SOLUTION = """
<div class="sol-head"><span class="n">5</span><span class="t">The Rare Book Room</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Each slip time is the moment a patron walked up to the desk, and the unstamped
<i>Udolpho</i> was handed in after 7:40 — by the killer. So the question is: who returned <i>Udolpho</i>?</p></div>
<div class="step"><span class="s">Step 2</span><p>Clue 2: Gertrude and Nora both have stamped slips, forty minutes apart. Only two
pairs of slips are forty minutes apart: 6:10 and 6:50, or 6:25 and 7:05. Clue 3: Silas came fifteen minutes after Nora.
If Nora were at 7:05, Silas would need a 7:20 slip, and there isn’t one. So <b>Gertrude 6:10</b>, <b>Nora 6:50</b> and
<b>Silas 7:05</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>Clue 1: Augie came in right after Gertrude: <b>Augie 6:25</b>. Constance and Felix
are left with the 7:40 bridge book and the unstamped <i>Udolpho</i>. Felix never returned the bridge book (clue 4), so
<b>Constance returned it at 7:40</b> and <b>Felix returned <i>Udolpho</i></b>, after 7:40.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Time</th><th>Patron</th><th>Book returned</th></tr>
<tr><td>6:10</td><td>Gertrude Fogg</td><td>A Field Guide to Northern Mushrooms</td></tr>
<tr><td>6:25</td><td>Augie Ramos</td><td>The Complete Pickler</td></tr>
<tr><td>6:50</td><td>Nora Bright</td><td>Teach Yourself the Accordion</td></tr>
<tr><td>7:05</td><td>Silas Webb</td><td>Knitting for Your Cat</td></tr>
<tr><td>7:40</td><td>Constance Duff</td><td>Covered Bridges of New England</td></tr>
<tr><td>after 7:40</td><td>Felix Arno</td><td>The Mysteries of Udolpho — unstamped</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Of the 720 possible orders, only this one fits all four clues, and each clue
is needed: without any one of them, between two and eight orders fit.</p>
<div class="verdict"><p>Felix Arno killed Rupert Gale. Felix is a rare-book dealer from Boston who had spent three Thursdays
“researching” in Tamsin Falls; on the fourth he asked to see the <i>Tamsin Valley Herbal</i> and brought back a library
book to make the visit look ordinary. Rupert caught him with the glass case open. The <i>Herbal</i> was found in the trunk of
Felix’s car, wrapped in a library tote bag. Cornelius Fairweather, called in to examine it, pronounced it undamaged and
“a page-turner, in every sense.” Nobody laughed.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Tamsin Falls Public Library", "TIMELINE", 1, "A Thursday evening in October") + """
<div class="scene">
<p>The rare book room of the Tamsin Falls Public Library is a closet with ambitions: one glass case, one humidity gauge and
one treasure, the hand-colored <i>Tamsin Valley Herbal</i> of 1802. On Thursday evenings the library is minded by Rupert
Gale, a gentle young man who stamps every returned book with the exact time from the desk clock, “so there are no
arguments about fines.”</p>
<p>At 7:58, Mr. Oyelaran, the night custodian, found Rupert on the floor behind the circulation desk. He had been struck
with a heavy marble bookend. The door to the rare book room stood open, and the glass case was empty.</p>
<p>On the desk lay six returned books. Five had slips stamped with the time they were handed in. The sixth, a library
copy of <i>The Mysteries of Udolpho</i>, had no stamp at all — and the stamp itself lay on the floor beside Rupert’s hand.</p>
<p class="you">“Six patrons came in tonight, one at a time, each to return one book,” Chief Dunmore says. “Rupert served each of
them the moment they reached the desk. Mabel sets that desk clock by the radio, so the stamps are right to the minute.
Whoever brought back the book Rupert never stamped came in after 7:40.” She hands you the slips. “Put them in order.”</p>
</div>
<div class="question"><p>Which patron returned the unstamped book — and killed Rupert Gale? Give each patron’s time and book.</p></div>
<p class="small" style="text-align:left">The six patrons were <b>Gertrude Fogg</b>, <b>Augie Ramos</b>, <b>Nora Bright</b>, <b>Silas
Webb</b>, <b>Constance Duff</b> and <b>Felix Arno</b>, a book dealer visiting from Boston.</p>
""", P, f"Case {N}", (N, "story"))

    slips = "".join(
        f'<div class="slip{" blank" if s is None else ""}"><div class="lib">Tamsin Falls Public Library</div><i>{t}</i>'
        f'<div class="stamp">{s if s else "— no stamp —"}</div></div>' for t, s in SLIPS)
    page(cont_header(N, TITLE, "The slips") + f"""
<div class="slips">{slips}</div>
<p>Benny talked to every patron who came in before 7:40. These facts are confirmed by at least two of them:</p>
<ol class="clues" style="margin:6pt 0 12pt">
<li>Augie came in right after Gertrude. <span class="aside">(“She was telling Rupert about a mushroom. At length.”)</span></li>
<li>Nora returned her book exactly forty minutes after Gertrude returned hers.</li>
<li>Silas returned his book exactly fifteen minutes after Nora returned hers.</li>
<li>Felix never touched the book about covered bridges. <span class="aside">(He told Benny he “doesn’t do bridges.”)</span></li>
</ol>
<div class="card wide"><div class="tag"><b>Fact</b><span>Chief Dunmore</span></div>
<p>Each patron came in once, returned exactly one of the six books, and had it stamped (or not) the moment they reached the
desk. No one came in after the person who brought the unstamped book.</p></div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + f"""
<p class="small" style="text-align:left;margin-bottom:2pt">Mark each slip time on the top row, then place each patron. Big ticks every
5 minutes, small ticks every minute.</p>
<figure style="margin-top:0">{timeline_svg(["Slips", "Gertrude", "Augie", "Nora", "Silas", "Constance", "Felix"], start="6:00", end="8:00", row_h=40)}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>Time</th><th>Patron</th><th>Book</th></tr>
<tr><td>6:10</td><td></td><td></td></tr><tr><td>6:25</td><td></td><td></td></tr><tr><td>6:50</td><td></td><td></td></tr>
<tr><td>7:05</td><td></td><td></td></tr><tr><td>7:40</td><td></td><td></td></tr><tr><td>after 7:40</td><td></td><td></td></tr></table>
<div class="notes-label">Returned the unstamped book — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
