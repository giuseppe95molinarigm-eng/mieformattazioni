from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 47, "The Old Mill Claim"

HINTS = ("""“Two different people mark a ticket, at two different moments. What does the stationmaster’s stamp prove, and what
does the conductor’s punch prove?”""",
         """“Look at the shape of the hole in Wade’s ticket, then at the conductors. Which train was he really on — and where could he
have been between 6:02 and 6:30?”""")

SOLUTION = """
<div class="sol-head"><span class="n">47</span><span class="t">The Old Mill Claim</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The window.</b> Marcus phoned at 6:02 and was dead by 6:30 (E1): the killer was at the Old Mill lot
between those times.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Wade’s ticket.</b> The stamp says when the ticket was <b>sold</b> — 5:38 — not which train it rode
(E3). The punch is made on board, and its shape names the conductor: Wade’s hole is a <b>crescent</b>, Mr. Healy’s punch, on the <b>7:10</b>. So Wade
bought a ticket at 5:38, let the 5:40 leave without him, and boarded at 7:10. Between 6:02 and 6:30 he was nowhere on record — and the Depot is
ten minutes from the mill.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The others.</b></p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Suspect</th><th>Proof</th><th>Covers 6:02–6:30?</th></tr>
<tr><td style="width:auto"><b>Wade Conroy</b></td><td>Sold 5:38, punched on the 7:10</td><td><b>No</b></td></tr>
<tr><td style="width:auto">Simone Archambault</td><td>Hollow Pines dining room 6:00–7:30, never left</td><td>Yes</td></tr>
<tr><td style="width:auto">Gloria Delacorte</td><td>Landline call from home 6:05–6:40; 25 minutes from the mill</td><td>Yes</td></tr>
<tr><td style="width:auto">Cornelius Fairweather</td><td>On the Grange stage 5:30–7:00</td><td>Yes</td></tr></table>
<p class="small"><b>The trap.</b> Read the stamp as the train and Wade was in Carver Junction by 6:05 — and every suspect is cleared. Simone’s car
at the mill at 5:50 is a second trap: she was seated at the inn by six.</p>
<p class="small"><b>Why there is no other answer.</b> Three alibis cover the whole window; Wade’s covers none of it.</p>
<div class="verdict"><p>Wade Conroy had put up half the money for Delacorte Holdings and learned, on the morning of the auction, that Marcus meant
to buy the mill parcel in his own name and leave Wade the debts. He bought his ticket where the stationmaster would remember him, drove to the
mill, and met Marcus in his car. Then he caught the 7:10 and told the conductor what a long day it had been.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "The Old Mill", "ALIBI", 4, "Friday, August 28") + """
<div class="scene">
<p>For two hundred and thirty-seven years the land around the Old Mill has belonged to nobody in particular. This summer it belongs, on paper, to
Cornelius Fairweather, whose family claim rests on a line in the Town Charter of 1789 — and tonight, at the Grange, he is auctioning an option on
it to the highest bidder.</p>
<p>The favorite was Marcus Delacorte of Delacorte Holdings in Carver Junction, who has wanted the mill since before the surveyors came in March.
He never arrived. At 6:45 the Grange caretaker found him slumped in his car in the mill lot, struck on the temple with a tire iron.</p>
<p>The auction was postponed. Four people had reason to want Marcus out of the bidding, and four people have alibis — each on paper.</p>
<p class="you">“His partner has a railroad ticket,” says Hazel, sliding it across the table in a plastic sleeve. “Stamped by the stationmaster
two minutes before the 5:40. Tell me what’s wrong with it.”</p>
</div>
<div class="question"><p>Whose alibi for the time Marcus died does not hold — and what does that person’s paper really prove?</p></div>
<p class="small" style="text-align:left">The four: <b>Wade Conroy</b>, Marcus’s business partner; <b>Simone Archambault</b>, a rival developer from Boston;
<b>Gloria Delacorte</b>, his former wife; and <b>Cornelius Fairweather</b>, the seller.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Four papers") + f"""
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Dr. Ashby · Benny</span></div>
<p>Marcus’s phone: last outgoing call <b>6:02</b>, to the Grange — “Running late, start without me.” Dead by <b>6:30</b>. The Depot is ten minutes
from the mill by car.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Wade Conroy</span></div>
<p>“I took the 5:40 to Carver Junction. I was home by half past six.”</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span>The Depot</span></div>
<figure style="margin:0 0 3pt;float:right;width:2.6in">{rail_ticket()}</figure>
<p><b>The stationmaster:</b> “I stamp every ticket when I sell it — date and time. Two trains each evening to Carver Junction, the 5:40 and the 7:10.”
<b>The railway:</b> “Conductors punch each ticket on board, and each conductor has a punch of their own. The 5:40 tonight: Mrs. Bancroft, a
<b>star</b>. The 7:10: Mr. Healy, a <b>crescent</b>.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Simone Archambault</span></div>
<p>Her car was seen in the mill lot at 5:50 (“I wanted one more look at the river”). Hollow Pines dining-room log: seated <b>6:00</b>, paid <b>7:30</b>.
The waiter: “She never left the table.”</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Gloria Delacorte · Cornelius</span></div>
<p>Gloria: phone company record, her landline in Carver Junction, <b>6:05–6:40</b>; twenty-five minutes from the mill. Cornelius: on the Grange stage
from <b>5:30 to 7:00</b>, in front of ninety people.</p></div>
<div class="card wide"><div class="tag"><b>E6</b><span>The auction program</span></div>
<p class="typed" style="font-size:9pt">LOT 1 — An option to purchase the Old Mill parcel, 41 acres with river frontage. Appraised value: $2,000,000.
Title note: the seller’s claim (C. Fairweather) rests on clause 7 of the Town Charter of 1789, which grants the mill lands “to the heirs of Josiah
Fairweather and their assigns forever.” No other deed or record of title is known.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Wade", "Simone", "Gloria", "Cornelius", "Marcus"], start="5:30", end="7:40", row_h=44, label_every=10)}</figure>
<table class="answer" style="margin-top:6pt"><tr><th>Suspect</th><th>The paper</th><th>What it really proves</th><th>Covers 6:02–6:30?</th></tr>
""" + "".join(f'<tr><td style="height:0.42in;width:1in">{s}</td><td></td><td></td><td></td></tr>' for s in
              ["Wade", "Simone", "Gloria", "Cornelius"]) + """</table>
<div class="notes-label">The alibi that fails</div><div class="notes" style="height:0.5in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
