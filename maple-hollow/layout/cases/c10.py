from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 10, "Stop the Presses"

HINTS = ("""“1,340 copies at twenty a minute is sixty-seven minutes of printing. But was the press printing every minute
since nine o’clock?”""",
         """“Add the jam. Then, for each suspect, ask: could they stand in the pressroom at that very minute and still be
where the records put them?”""")

SOLUTION = """
<div class="sol-head"><span class="n">10</span><span class="t">Stop the Presses</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The counter.</b> 1,340 copies at 20 a minute is 67 minutes of printing.
But the press stood still for 8 minutes while Orville cleared the jam (9:30 to 9:38). So it stopped 67 + 8 = 75 minutes
after 9:00: <b>Orville died at 10:15</b>.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Test each suspect at 10:15.</b> To be in the pressroom at 10:15, a suspect
must be able to walk from there to every place the records put them.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Suspect</th><th>Confirmed</th><th>In the pressroom at 10:15?</th></tr>
<tr><td style="width:auto">Vernon</td><td>boarding at the depot, 10:10 (6 min away)</td><td>No — on the train</td></tr>
<tr><td style="width:auto">Lorna</td><td>Kettle 10:05 · phone at home 10:20 (10 min away)</td><td>No — 5 minutes to get home</td></tr>
<tr><td style="width:auto">Mitch</td><td>Sunoco 9:58 · Carver Junction 10:30 (25 min away)</td><td>No — 15 minutes to drive 25</td></tr>
<tr><td style="width:auto">Henrietta</td><td>Town Hall 10:08 (3 min away)</td><td><b>Yes</b> — there by 10:11</td></tr></table>
<p class="small"><b>The trap.</b> Forget the jam and the press seems to have stopped at 10:07. At 10:07 Henrietta was still
on her feet at Town Meeting, and the only suspect who could be in the pressroom is Lorna, two minutes from her coffee
receipt.</p>
<p class="small"><b>Why there is no other answer.</b> At 10:15, three of the four are ruled out by records they couldn’t
have faked; only Henrietta could have been there.</p>
<div class="verdict"><p>Henrietta Moss killed Orville Platt. She had written 412 letters to the editor in eleven years and Teddy
had printed every one, until this week’s, which accused the mayor of being “a lizard in pearls.” Teddy said no. Henrietta
walked from Town Meeting to the Gazette to set the type herself, and Orville stood in her way. The 1,340 copies were
pulped. Her letter has still never been printed.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Autumn · The Leaves Fall", "The Gazette Office", "TIMELINE", 1, "A Wednesday night in November") + """
<div class="scene">
<p>The <i>Tamsin Falls Gazette</i> is printed every Wednesday night on a press older than anyone who works there. Orville Platt
had run it for thirty years. He spoke to it, swore at it and fed it like a horse, and it never once let him down — until
the night it caught him.</p>
<p>Teddy Pruitt started the run herself at nine o’clock sharp, then left for Town Meeting to cover the budget vote. When she
came back at 10:40, the press was silent. Orville lay against it with a bruise on his temple; as he fell, he had hit the
big red stop bar, and the press had stopped with him.</p>
<p>“Twenty copies a minute,” Teddy says, wiping her eyes. “It says so on the plate and it has never done a copy more or less.
The counter only counts while it’s printing. Orville wrote down every jam in his log — he always did.”</p>
<p class="you">The Chief taps the press counter: 1,340. “Four people had a reason to want Orville out of the way tonight, and all
four were within walking distance. The counter gives you the minute he died. The records give you where everyone
was. Only one of them could have been in this pressroom at that minute.”</p>
</div>
<div class="question"><p>At what time did Orville Platt die — and which suspect could have been in the pressroom at that
minute?</p></div>
<p class="small" style="text-align:left">The suspects are <b>Vernon Bly</b>, who owns the rival <i>Carver Junction Courier</i>;
<b>Lorna Quist</b>, the Gazette’s ad saleswoman; <b>Mitch Delaney</b>, its delivery driver; and <b>Henrietta Moss</b>, its most
frequent writer of letters to the editor.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The records") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>The press</span></div>
<p>Run started <b>9:00</b> (Teddy). Prints exactly <b>20 copies a minute</b>; the counter counts only while printing. Counter when
found: <b>1,340</b>. The press stopped the moment Orville fell against the stop bar.</p></div>
<div class="card wide"><div class="tag"><b>E2</b><span>Orville’s pressroom log, in his hand</span></div>
<p class="typed">9:30 — JAM, page 4 roller. Press stopped.<br>9:38 — cleared, restarted. Tore my good sleeve.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Depot · ticket punched at boarding</span></div>
<p>Vernon Bly boarded the train to Carver Junction at <b>10:10</b>. It left at 10:12.</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Copper Kettle receipt</span></div>
<p>Coffee to go, <b>10:05</b>, Lorna Quist.</p></div>
<div class="card"><div class="tag"><b>E5</b><span>Telephone exchange log</span></div>
<p>Call from Lorna Quist’s home phone to her sister, <b>10:20</b>. Her sister confirms it was Lorna.</p></div>
<div class="card"><div class="tag"><b>E6</b><span>Sunoco pump receipt · newsstand log</span></div>
<p>Mitch Delaney bought gas at <b>9:58</b>; he dropped the first bundles at the Carver Junction newsstand at <b>10:30</b>.</p></div>
<div class="card wide"><div class="tag"><b>E7</b><span>Town Meeting minutes · taken by the town clerk</span></div>
<p>“10:08 — Mrs. H. Moss rose to object to the budget, the moderator, and the moderator’s tie. Ruled out of order.”
Teddy saw her leave right afterward.</p></div>
<div class="card wide"><div class="tag"><b>E8</b><span>Benny’s walking times from the Gazette</span></div>
<p>Copper Kettle <b>2 min</b> · Town Hall <b>3 min</b> · Sunoco <b>5 min</b> · Depot <b>6 min</b> · Lorna’s house <b>10 min</b> ·
Carver Junction newsstand <b>25 min</b> by truck. Nobody can do any of them faster.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + f"""
<div class="card wide" style="margin-bottom:8pt"><div class="tag"><b>Calc</b><span>When did the press stop?</span></div>
<p style="line-height:2.2">Copies ÷ 20 = ______ minutes of printing &nbsp;+&nbsp; ______ minutes stopped &nbsp;=&nbsp; ______ minutes after 9:00
&nbsp;→&nbsp; Orville died at ______</p></div>
<figure style="margin-top:0">{timeline_svg(["Press", "Vernon", "Lorna", "Mitch", "Henrietta"], start="9:55", end="10:35", row_h=46, label_every=5)}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>Suspect</th><th>In the pressroom at the time of death? Why?</th></tr>
<tr><td style="width:1.3in">Vernon</td><td></td></tr><tr><td>Lorna</td><td></td></tr><tr><td>Mitch</td><td></td></tr>
<tr><td>Henrietta</td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
