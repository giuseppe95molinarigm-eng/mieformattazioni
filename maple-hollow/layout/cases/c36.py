from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 36, "Rummage Sale"

HINTS = ("""“Add up the whole trip: back room, out to a car, back in, back to the hall. How many minutes is that?”""",
         """“For each suspect, list the times a record puts them in the hall. Who has a gap of six minutes, starting inside
the window?”""")

SOLUTION = """
<div class="sol-head"><span class="n">36</span><span class="t">Rummage Sale</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The trip.</b> One minute to the back room, two out the side door to the lot, two back, one
back to the hall: <b>six minutes</b> away, and the box was lifted between 10:20 and 10:35 (E1, E3).</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Each suspect’s gaps.</b></p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Suspect</th><th>On record</th><th>Longest gap</th><th>Enough?</th></tr>
<tr><td style="width:auto">Corliss</td><td>till 10:18 · till 10:33</td><td>15 min</td><td><b>Yes</b></td></tr>
<tr><td style="width:auto">Marian</td><td>till 10:21, 10:25, 10:30 · bake table 10:34</td><td>5 min</td><td>No</td></tr>
<tr><td style="width:auto">Teodoro</td><td>book table except 10:22–10:26</td><td>4 min</td><td>No</td></tr>
<tr><td style="width:auto">Beulah</td><td>photos 10:19, 10:24, 10:29, 10:34</td><td>5 min</td><td>No</td></tr></table>
<p class="small"><b>The trap.</b> Forget the minute back to the hall and five minutes looks like enough: Marian and Beulah join Corliss on the
list. The trip is six minutes, and neither of them had six.</p>
<p class="small"><b>Why there is no other answer.</b> Only Corliss was off the record long enough, inside the window, to take the box to a car
and come back.</p>
<div class="verdict"><p>Corliss Abbott took the box. It held his Aunt Agatha’s kitchen things — and, at the bottom, her diary, which
Teddy had been told about by Agatha’s cleaning woman. When Benny found the box in the trunk of Corliss’s car, the diary was still in
it. Its last entry, the day before Agatha fell down her back stairs in March, reads: “C. came about money again. If I have an accident,
it was no accident.” Corliss is now answering questions about rather more than a rummage sale.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "Harvest Hall", "ALIBI", 3, "The first Saturday in May") + """
<div class="scene">
<p>The Ladies’ Aid rummage sale fills Harvest Hall every May with lampshades, jigsaw puzzles missing one piece, and the entire contents of
any house in town whose owner has recently passed on. This year that included old Agatha Rooney’s kitchen, which arrived in eleven
cartons and one shoebox tied with string.</p>
<p>The shoebox was marked NOT FOR SALE. Teddy Pruitt had asked the Ladies’ Aid to hold it for her: Agatha’s cleaning woman had told
her that Agatha kept a diary, and that Agatha had not believed her own nephew was a nice man. Agatha fell down her back stairs in March.</p>
<p>At 10:20 the treasurer saw the shoebox on the shelf in the back room. At 10:35 it was gone. The back room has two doors: one into the
hall, one out to the parking lot.</p>
<p>Four people who might not want that diary read were at the sale. Every one of them says they never left the hall.</p>
<p class="you">“Whoever took it carried it out to a car,” says Hazel. “Nobody walks around a rummage sale with a shoebox under one arm for
long. Find me six minutes.”</p>
</div>
<div class="question"><p>Who had time to carry the shoebox out of the back room — and who took it?</p></div>
<p class="small" style="text-align:left">The four: <b>Corliss Abbott</b>, Agatha’s nephew; <b>Marian Hoyt</b>, her neighbor; <b>Teodoro Silva</b>, who
ran the book table; and <b>Beulah Fenn</b>, who had been lending Agatha money.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Receipts and photographs") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>The treasurer</span></div>
<p>“The shoebox was on the shelf at <b>10:20</b>. I went back at <b>10:35</b> and it wasn’t.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>The till tape</span></div>
<p class="typed">10:18 lamp, brass — C. Abbott<br>10:21 teapot — M. Hoyt<br>10:25 jigsaw — M. Hoyt<br>10:30 3 aprons — M. Hoyt<br>
10:33 picture frame — C. Abbott</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span>Benny’s walking times</span></div>
<p>Hall to back room <b>1 min</b>. Back room out the side door to the farthest car in the lot <b>2 min</b>, and the same back. Nobody can
do it faster with a box. The till, the book table, the bake table and the hat table are all in the hall.</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Book table log</span></div>
<p>Teodoro Silva behind the book table from 10:15 to 10:45, except his break, <b>10:22 to 10:26</b> (signed out and in by the
co-volunteer).</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Bake table · Teddy’s camera</span></div>
<p>Bake-table receipt: pie, M. Hoyt, <b>10:34</b>. Teddy’s timed photos of the hat table show Beulah Fenn trying on hats at <b>10:19,
10:24, 10:29</b> and <b>10:34</b>.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Alibi worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Shoebox", "Corliss", "Marian", "Teodoro", "Beulah"], start="10:15", end="10:45", row_h=46, label_every=5)}</figure>
<div class="card wide" style="margin-top:8pt"><div class="tag"><b>Calc</b><span>The trip</span></div>
<p style="line-height:2.2">To the back room ____ + out to a car ____ + back in ____ + back to the hall ____ = ______ minutes</p></div>
<table class="answer" style="margin-top:8pt"><tr><th>Suspect</th><th>Times on record</th><th>Longest gap in the window</th><th>Enough?</th></tr>
<tr><td style="width:1.1in">Corliss</td><td></td><td></td><td></td></tr><tr><td>Marian</td><td></td><td></td><td></td></tr>
<tr><td>Teodoro</td><td></td><td></td><td></td></tr><tr><td>Beulah</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The thief</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
