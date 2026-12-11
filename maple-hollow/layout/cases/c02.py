from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 2, "Last Call at the Copper Kettle"
TICKETS = {1: "chili", 3: "tuna|melt", 4: "coffee", 5: "pie à|la mode", 6: "grilled|cheese"}

HINTS = ("""“Trudy’s tickets already tell you which stool was empty. And clue 2 tells you exactly where the pie was eaten.”""",
         """“Rosalind has only two stools to choose from, dear — and one of them has nobody next to it but the empty one.”""")

SOLUTION = """
<div class="sol-head"><span class="n">2</span><span class="t">Last Call at the Copper Kettle</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>Stool 2 has no ticket, so <b>stool 2 was the empty one</b>. The pie à la mode was eaten on
stool 5, so clue 2 puts <b>Earl and Lyle on stools 4 and 6</b>, one on each side of it.</p></div>
<div class="step"><span class="s">Step 2</span><p>Clue 1: Rosalind sat right beside the empty stool — on stool 1 or stool 3. Clue 3: Earl
sat right beside Rosalind. Earl is on 4 or 6, and the only stool next to either of those that Rosalind could have is 3.
So <b>Rosalind sat on stool 3</b>, <b>Earl on stool 4</b> and <b>Lyle on stool 6</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>Hank and Minnie are left with stools 1 and 5. Stool 1 ate the chili, and Minnie didn’t
(clue 4). So <b>Minnie sat on stool 5</b> and <b>Hank on stool 1</b>.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Stool</th><th>Customer</th><th>Order</th></tr>
<tr><td>1</td><td>Hank Doyle</td><td>chili</td></tr>
<tr><td>2</td><td><i>empty</i></td><td>—</td></tr>
<tr><td>3</td><td>Rosalind Pratt</td><td>tuna melt</td></tr>
<tr><td>4</td><td>Earl Finch</td><td>coffee</td></tr>
<tr><td>5</td><td>Minnie Ostrow</td><td>pie à la mode</td></tr>
<tr><td>6</td><td>Lyle Bassett</td><td>grilled cheese</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Of the 120 ways to seat five people on the five ticketed stools, only this
one fits all four facts, and each fact is needed: drop any one and between two and six seatings fit. Trudy saw only one
person leave a stool after 9:30 — the person on stool 6, the only stool from which the corner booth can be reached without
passing the counter.</p>
<div class="verdict"><p>Lyle Bassett killed Walt Tibbets. Twenty years ago Walt had delivered a postcard to the Bassett insurance
agency — from a policyholder Lyle had sworn was dead when he paid out the claim. Walt kept the card. This year he finally
mentioned it, over pie. Lyle ordered a grilled cheese, waited for Gus to go into the kitchen, and said he was going to the
restroom.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "The Copper Kettle Diner", "MAP", 1, "A Tuesday in September") + """
<div class="scene">
<p>For forty-one years, Walt Tibbets delivered the mail in Tamsin Falls, and for forty-one years he read the postcards. Since
he retired, he had spent every evening in the corner booth of the Copper Kettle with a slice of pie and the crossword,
saying things like “Your cousin in Phoenix — how’s her hip?” to people who had never told him about the hip.</p>
<p>At two minutes past ten, Gus Ferraro came out of the kitchen to close up and found Walt face-down on the crossword. He had
been struck with the diner’s heavy glass sugar pourer.</p>
<p>Gus had spent the last half hour scraping the grill and left the counter to Trudy Vance, his new waitress. It is Trudy’s
first week in town. She knows every order she took tonight, and not one name.</p>
<p>“Five customers at the counter, one stool empty,” she tells Chief Dunmore. “Nobody came in or out the front after nine-thirty —
the bell would’ve rung. And only one person got off a stool the whole time: whoever was on six, at the far end. Said
‘restroom,’ went down the back hall, came back four, five minutes later. I didn’t look up. I was doing the ketchups.”</p>
<p class="you">The Chief arrived with a raincoat over her pajamas; she lives two doors down. Gus pours her a coffee without asking,
reaches for the sugar, remembers, and stops. “Five people, six stools,” she says to you. “The booth is behind the pie case,
where nobody at the counter could see it. Seat them for me.”</p>
</div>
<div class="question"><p>Who sat on stool 6 — and killed Walt Tibbets? Seat all five customers.</p></div>
<p class="small" style="text-align:left">The customers were <b>Hank Doyle</b>, the mechanic; <b>Rosalind Pratt</b>, the church
organist; <b>Earl Finch</b>, the barber; <b>Minnie Ostrow</b>, who drives the school bus; and <b>Lyle Bassett</b>, the insurance
agent. Each sat on a different stool and each ordered something different.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The counter") + f"""
<figure style="margin-top:0">{diner_counter(TICKETS)}<figcaption>The counter at 9:30 p.m. · stools numbered 1 to 6 from the register ·
Trudy’s order tickets under each stool</figcaption></figure>
<p>Benny took a statement from each customer before they went home. The four facts below are the ones <b>all five
agreed on</b> — so they are true.</p>
<ol class="clues" style="margin:6pt 0 12pt">
<li>Rosalind sat right beside the empty stool. <span class="aside">(“Saving it for my hymnal and my hat.”)</span></li>
<li>Whoever ordered the pie à la mode sat between Earl and Lyle.</li>
<li>Earl sat right beside Rosalind. <span class="aside">(He spent the evening telling her what was wrong with the organ.)</span></li>
<li>Minnie didn’t order the chili. <span class="aside">(“Not before a morning bus route. Never again.”)</span></li>
</ol>
<div class="card wide"><div class="tag"><b>Note</b><span>Gus</span></div>
<p>“From stool 6 you step straight into the back hall, and the booth’s right there. From any other stool you’d walk the whole
length of the counter in front of Trudy.”</p></div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<figure style="margin-top:0">{diner_counter(blank=True)}<figcaption>Write a name under each stool</figcaption></figure>
<div style="margin-top:10pt">{simple_grid("Customers", ["Hank", "Rosalind", "Earl", "Minnie", "Lyle"], "Stool", ["1", "2", "3", "4", "5", "6"])}</div>
<div class="notes-label" style="margin-top:14pt">The customer on stool 6 — and the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
