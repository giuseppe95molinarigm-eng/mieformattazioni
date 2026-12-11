from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 11, "The Card Catalog"
CHECKOUTS = [("0417", "Clocks and Clockmakers of New England"), ("0522", "The Compleat Angler"),
             ("0638", "A Field Guide to Ferns"), ("0751", "The Joy of Jam"), ("0809", "Birds of the Northern Woods")]

HINTS = ("""“Wallace, Imogen and Hamish sit in three carrels in a row. There are only three places such a row can go —
and the jam and the birds are already sitting in two of those carrels.”""",
         """“Try the row in carrels 1–3 and then 2–4; in each, look at the card Hamish would end up with, and at clue 6.
Then let clue 5 sort out the two readers by the door.”""")

SOLUTION = """
<div class="sol-head"><span class="n">11</span><span class="t">The Card Catalog</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p>The jam (card 0751) is at carrel 4 (clue 1), so the birds (card 0809) are at carrel 3
(clue 4). Clues 2 and 3 put <b>Wallace, Imogen and Hamish in three carrels in a row</b>: 1–2–3, 2–3–4 or 3–4–5.</p></div>
<div class="step"><span class="s">Step 2</span><p>If they sat at 1–2–3, Hamish would be at carrel 3 with card 0809, the highest number —
and clue 6 needs Beatrix’s card to be higher still. If they sat at 2–3–4, Hamish would have card 0751 and Beatrix would
need 0809, which is Imogen’s. Both fail. So <b>Wallace is at carrel 3 (0809), Imogen at 4 (0751) and Hamish at 5</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p>Beatrix and Cornelius share carrels 1 and 2; cards 0417, 0522 and 0638 are left for
them and Hamish. The lowest card, 0417, sits at an even carrel (clue 5): carrel 2, since Hamish’s carrel 5 is odd. If
Beatrix were at carrel 2 she would hold 0417, and Hamish’s card couldn’t be lower than hers (clue 6). So <b>Cornelius is at
carrel 2 with card 0417</b> and <b>Beatrix at carrel 1</b>. Clue 6 then gives <b>Hamish 0522</b> and <b>Beatrix 0638</b>.</p></div>
<table class="answer" style="margin:6pt 0 8pt"><tr><th>Carrel</th><th>Reader</th><th>Card</th><th>Book checked out</th></tr>
<tr><td>1</td><td>Beatrix Lowell</td><td>0638</td><td>A Field Guide to Ferns</td></tr>
<tr><td>2</td><td>Cornelius Fairweather</td><td>0417</td><td>Clocks and Clockmakers of New England</td></tr>
<tr><td>3</td><td>Wallace Ng</td><td>0809</td><td>Birds of the Northern Woods</td></tr>
<tr><td>4</td><td>Imogen Clarke</td><td>0751</td><td>The Joy of Jam</td></tr>
<tr><td>5</td><td>Hamish Reid</td><td>0522</td><td>The Compleat Angler</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> Of 14,400 ways to give five readers five cards and five carrels, one fits
all six clues, and each clue is needed.</p>
<div class="verdict"><p>Hamish Reid toppled the card catalog onto Lucas Venn. Venn had lifted Hamish’s wallet from carrel 5 and
taken it into the alcove to go through it — and found, folded inside, the receipt for a first edition Hamish had “borrowed”
from the Carver Junction library himself. Two book thieves, one alcove. Hamish had his <i>Angler</i> in his hand when he went
in, and Venn’s fingers closed on its jacket as the cabinet came down.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "Tamsin Falls Public Library", "GRID", 2, "A rainy Saturday in November") + """
<div class="scene">
<p>For three weeks Mabel Thistlewood had been watching a polite stranger named Lucas Venn, who had library cards in three
counties and a habit of leaving each library a little lighter. “He reads with his coat on,” she told the Chief. “Nobody
reads with his coat on.”</p>
<p>At 4:20 on a rainy Saturday, a crash shook the reading room. The card catalog — sixty oak drawers, four hundred pounds,
untouched since 1938 — had come down in its alcove, and Lucas Venn was under it. Benny found the floor wedges kicked
out from beneath the cabinet. It had been pulled.</p>
<p>Under Venn’s hand lay a library copy of <i>The Compleat Angler</i>, checked out that afternoon; his fingers had torn its
jacket. Every other book checked out that day was still on its reader’s carrel. The pocket card inside shows the library
card it went out on: <b>0522</b>.</p>
<p class="you">Five readers were at the carrels. Mabel stamped their books, but at the desk she reads card numbers, not faces —
“at my age, I remember numbers better than people.” Cornelius Fairweather, who had been researching an antique clock, helps
Benny lift the cabinet. “Many hands make light work,” he says, “though this is a very heavy catalog of errors.” The
Chief gives him a look, then gives you Mabel’s notes.</p>
</div>
<div class="question"><p>Who holds library card 0522 — and pulled the card catalog down on Lucas Venn? Give every reader’s card
and carrel.</p></div>
<p class="small" style="text-align:left">The readers were <b>Cornelius Fairweather</b>, of Fairweather Antiques; <b>Beatrix
Lowell</b>, a retired judge; <b>Hamish Reid</b>, an accountant; <b>Imogen Clarke</b>, home from college; and <b>Wallace Ng</b>, who
keeps bees.</p>
""", P, f"Case {N}", (N, "story"))

    rows = "".join(f'<tr><td>{c}</td><td style="font-family:var(--serif)"><i>{t}</i></td></tr>' for c, t in CHECKOUTS)
    page(cont_header(N, TITLE, "Mabel’s notes") + f"""
<figure style="margin-top:0">{reading_room()}<figcaption>The reading room, Saturday afternoon</figcaption></figure>
<div class="card wide" style="margin-bottom:8pt"><div class="tag"><b>Record</b><span>Saturday’s checkouts, by card number</span></div>
<table class="ledger"><tr><th>Card</th><th>Book</th></tr>{rows}</table></div>
<ol class="clues" style="margin:4pt 0 0">
<li>The reader who checked out <i>The Joy of Jam</i> sat at carrel 4.</li>
<li>Imogen sat in the carrel right after Wallace’s. <span class="aside">(“She asked him about bees for an hour.”)</span></li>
<li>Hamish sat in the carrel right after Imogen’s.</li>
<li>The jam reader sat in the carrel right after the bird reader’s.</li>
<li>The lowest-numbered card was used at an even-numbered carrel.</li>
<li>Hamish’s card number is lower than Beatrix’s.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Readers", ["Cornelius", "Beatrix", "Hamish", "Imogen", "Wallace"],
                 [("Card", ["0417", "0522", "0638", "0751", "0809"]),
                  ("Carrel", ["Carrel 1", "Carrel 2", "Carrel 3", "Carrel 4", "Carrel 5"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Carrel</th><th>Reader</th><th>Card</th><th>Book</th></tr>
<tr><td>1</td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td></tr><tr><td>3</td><td></td><td></td><td></td></tr>
<tr><td>4</td><td></td><td></td><td></td></tr><tr><td>5</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">Card 0522 belongs to — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
