from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 8, "Scarecrow Row"

HINTS = ("""“Look at Teddy’s first photograph, dear — at what’s behind Thaddeus. Then ask yourself whether every one of her
time stamps needs the same treatment.”""",
         """“Take ten minutes off every photo, and only the photos. Then shade each contestant’s confirmed minutes between 2:00
and 2:40 and look for a gap of twenty.”""")

SOLUTION = """
<div class="sol-head"><span class="n">8</span><span class="t">Scarecrow Row</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Correct the camera.</b> Teddy’s first photo is stamped 2:10, but the Town Hall
clock behind Thaddeus reads 2:00. Her camera runs ten minutes fast, so every photo happened ten minutes before its stamp.
The receipts, tickets, logs and the band program use correct clocks and need no change.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Fix the window.</b> Thaddeus was alive at 2:00 (photo 1) and already inside
scarecrow #4 at 2:40 (photo 6, stamped 2:50). Hiding him took at least twenty unbroken minutes.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Find the longest gap for each contestant</b>, between 2:00 and 2:40:</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Contestant</th><th>Confirmed (corrected)</th><th>Longest gap</th></tr>
<tr><td style="width:auto">Ida</td><td>hayride 2:00–2:20 · photo 2:25 · raffle 2:34</td><td>9 min</td></tr>
<tr><td style="width:auto">Walter</td><td>weigh-in 2:05 · face paint 2:15–2:30 · photo 2:38</td><td>10 min</td></tr>
<tr><td style="width:auto">Rosie</td><td>pie tent 2:02 · raffle 2:12 · hayride 2:30–2:50</td><td>18 min</td></tr>
<tr><td style="width:auto">Clarabelle</td><td>raffle 2:01 · photo 2:12 · pie tent 2:33</td><td><b>21 min</b></td></tr>
<tr><td style="width:auto">Hiram</td><td>band 2:00–2:15 · photo 2:34</td><td>19 min</td></tr></table>
<p class="small"><b>The trap.</b> Read the photo stamps at face value and Hiram’s photo seems to be at 2:44, leaving him a
25-minute gap after the band stopped — he becomes a suspect. Corrected, his photo was at 2:34 and his gap is only
nineteen minutes.</p>
<p class="small"><b>Why there is no other answer.</b> With the photos corrected, only Clarabelle has twenty unbroken minutes
inside the window: from 2:12 to 2:33.</p>
<div class="verdict"><p>Clarabelle Nutt killed Thaddeus Grubb. Her scarecrows had won six years running, and for six years
they had been built by her cousin in Vermont, who designs sets for a summer theater and ships them flat in a crate.
Thaddeus had found the shipping receipts and meant to read them aloud at the ceremony. Clarabelle meant him to be
standing very still by then.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "The Town Green", "ALIBI", 1, "Scarecrow Saturday, late October") + """
<div class="scene">
<p>On the last Saturday of October, Scarecrow Row runs the length of the Green: twenty scarecrows on twenty posts, built by
twenty households in deadly earnest. Thaddeus Grubb had chaired the Scarecrow Committee for eleven years. He judged with
a yardstick and a rulebook, and he disqualified entries for “anatomical implausibility.”</p>
<p>At 3:30, when the judges reached scarecrow #4 — a farmer in overalls with a pumpkin for a head — Walter Kemp remarked
that it was “awfully lifelike this year.” It was. Inside the overalls, propped on the post and stuffed around with
straw, was Thaddeus Grubb. Dr. Ashby found he had been struck from behind.</p>
<p>Teddy Pruitt had photographed Scarecrow Row all afternoon for the <i>Gazette</i>. Her pictures show Thaddeus alive and
scolding a scarecrow early in the afternoon, and scarecrow #4 noticeably plumper later on. Benny tried hiding a dummy the
same way: it took him at least <b>twenty unbroken minutes</b>, alone.</p>
<p class="you">“Five people had a quarrel with Thaddeus this year,” the Chief says, “and all five were on the Green all afternoon.
None of them can account for every minute. Nobody can. But one of them had twenty minutes nobody can account for.”
She hands you Teddy’s photo log and a stack of receipts. “Teddy’s camera has never been right in its life. Check it.”</p>
</div>
<div class="question"><p>Which contestant had twenty unbroken minutes unaccounted for while Thaddeus could be killed —
and hid him in scarecrow #4?</p></div>
<p class="small" style="text-align:left">The five were <b>Ida Barlow</b>, <b>Walter Kemp</b>, <b>Rosie Delgado</b>, <b>Clarabelle
Nutt</b> (six-time champion) and <b>Hiram Stokes</b>, who plays the tuba in the town band.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The records") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>T</b><span>Teddy Pruitt’s photo log · stamps as printed by her camera</span></div>
<table class="ledger"><tr><th>Photo</th><th>Stamp</th><th>What it shows</th></tr>
<tr><td>1</td><td>2:10</td><td style="font-family:var(--serif)">Thaddeus measuring scarecrow #2. The Town Hall clock behind him reads <b>2:00</b>.</td></tr>
<tr><td>2</td><td>2:22</td><td style="font-family:var(--serif)">Clarabelle at the band shell, waving.</td></tr>
<tr><td>3</td><td>2:35</td><td style="font-family:var(--serif)">Ida eating pie at the pie tent.</td></tr>
<tr><td>4</td><td>2:44</td><td style="font-family:var(--serif)">Hiram polishing his tuba by the raffle booth.</td></tr>
<tr><td>5</td><td>2:48</td><td style="font-family:var(--serif)">Walter, face painted as a tiger, at the cider press.</td></tr>
<tr><td>6</td><td>2:50</td><td style="font-family:var(--serif)">Scarecrow #4, “noticeably plumper.”</td></tr></table>
<p class="benny">The Town Hall clock is set by the radio every morning. It was right.</p></div>
<div class="card"><div class="tag"><b>R1</b><span>Hayride tickets · stamped at boarding</span></div>
<p>Ida boarded at <b>2:00</b>; Rosie at <b>2:30</b>. The ride lasts exactly 20 minutes and nobody gets off.</p></div>
<div class="card"><div class="tag"><b>R2</b><span>Grange pie tent · receipts</span></div>
<p>Rosie <b>2:02</b>. Clarabelle <b>2:33</b>.</p></div>
<div class="card"><div class="tag"><b>R3</b><span>Raffle booth · ticket stubs</span></div>
<p>Clarabelle <b>2:01</b>. Rosie <b>2:12</b>. Ida <b>2:34</b>.</p></div>
<div class="card"><div class="tag"><b>R4</b><span>Giant-pumpkin weigh-in log</span></div>
<p>Walter’s pumpkin weighed at <b>2:05</b>. 311 lbs.</p></div>
<div class="card"><div class="tag"><b>R5</b><span>Face-painting sign-up sheet</span></div>
<p>Walter in the chair <b>2:15 to 2:30</b>. (“A tiger takes fifteen minutes. Stripes are fiddly.”)</p></div>
<div class="card"><div class="tag"><b>R6</b><span>Town band program</span></div>
<p>Hiram on tuba, <b>2:00 to 2:15</b>, in full view of the whole Green.</p></div>
<div class="card wide"><div class="tag"><b>Fact</b><span>Chief Dunmore</span></div>
<p>The receipts, stubs, logs and program all come from clocks Benny checked against his watch: they are right. The Green is
small: anyone could walk from any booth to Scarecrow Row in under a minute.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Alibi board") + f"""
<p class="small" style="text-align:left;margin-bottom:2pt">Shade every minute each contestant is confirmed somewhere else, after
correcting the photos. The window is 2:00 to 2:40. Look for twenty unshaded minutes in a row.</p>
<figure style="margin-top:0">{timeline_svg(["Thaddeus", "Ida", "Walter", "Rosie", "Clarabelle", "Hiram"], start="1:55", end="2:45", row_h=46, label_every=5)}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>Contestant</th><th>Longest unconfirmed stretch</th></tr>
<tr><td style="width:1.3in">Ida</td><td></td></tr><tr><td>Walter</td><td></td></tr><tr><td>Rosie</td><td></td></tr>
<tr><td>Clarabelle</td><td></td></tr><tr><td>Hiram</td><td></td></tr></table>
<div class="notes-label">Teddy’s camera is off by</div><div class="notes" style="height:0.34in"></div>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
