from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 45, "The Ledger"

HINTS = ("""“Cornelius says Emil wrote every line as it happened, and ‘closed’ was always the last line of the day. Read Tuesday
again, line by line.”""",
         """“The job book gives item numbers, not names. Cornelius’s register turns numbers into buyers. Whose item does the odd
line cover — and where was that person on Wednesday afternoon?”""")

SOLUTION = """
<div class="sol-head"><span class="n">45</span><span class="t">The Ledger</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The false line.</b> Emil wrote each line as it happened and always ended the day with “closed”
(E3). On Tuesday, “4:00 — #215 collected, paid” comes <b>after</b> “6:00 closed”, and its time runs backward. Emil didn’t write it.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>When he died.</b> His last genuine line is Wednesday 2:00. He phoned his sister at 2:40 (E4).
There is no “closed” on Wednesday, and nothing after. He died on <b>Wednesday between 2:43 and 6:00</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Whose line?</b> The register (E2) turns #215 into the mahogany tea caddy sold to <b>H. Danforth</b> —
the man who says he collected it on Tuesday at four. His car was ticketed outside No. 9 Mill Street at 3:20 on Wednesday, inside the window.</p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Item</th><th>Buyer</th><th>Wednesday, 2:43–6:00</th></tr>
<tr><td style="width:auto">#209</td><td>M. Gorski</td><td>Rummage table, 1–6 (Rev. Hale)</td></tr>
<tr><td style="width:auto">#210</td><td>P. Lindqvist</td><td>Copper Kettle counter, 1:45–6:15 (Gus)</td></tr>
<tr><td style="width:auto">#211</td><td>J. Thibodeau</td><td>In hospital from 2:30</td></tr>
<tr><td style="width:auto">#213</td><td>R. Sheffield</td><td>On the 1:15 train to Boston</td></tr>
<tr><td style="width:auto">#214</td><td>E. Corcoran</td><td>Bridge at home, 2–6, three guests</td></tr>
<tr><td style="width:auto"><b>#215</b></td><td><b>H. Danforth</b></td><td><b>Ticketed on Mill Street, 3:20</b></td></tr></table>
<p class="small"><b>The trap.</b> The last name in the book belongs to J. Thibodeau, who came at 2:00 — but Emil was alive on the phone at 2:40,
and by then Mr. Thibodeau was in a hospital gown in Carver Junction.</p>
<p class="small"><b>Why there is no other answer.</b> Only one line is false, it covers only one item, and only that item’s buyer was free — and
on Mill Street — while Emil died.</p>
<div class="verdict"><p>Harlan Danforth, a dealer from Carver Junction, had bought the “Federal” tea caddy from Fairweather’s to resell for nine
thousand dollars. Emil, cleaning it, found the veneer was new and said he would put it in writing. Danforth came on Wednesday afternoon, took the
caddy, and pushed Emil against the edge of his workbench. Then he turned back a page and wrote himself into Tuesday — after “closed.”</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Summer · Lakeside", "Mill Street", "TIMELINE", 4, "Saturday, August 22") + """
<div class="scene">
<p>For twenty-six years Emil Hartzell restored whatever Fairweather Antiques sold — clocks, mirrors, tea caddies, the occasional
grandfather — in a workshop at No. 9 Mill Street that smelled of shellac and pipe smoke. On Saturday morning Cornelius Fairweather came by for
an order and found the door unlocked and Emil on the floor beside his bench.</p>
<p>Dr. Ashby can only say that he died some time on Wednesday or Thursday. The heat has seen to that.</p>
<p>But Emil kept a job book: a line for every job and every visitor, in the same brown ink, for twenty-six years. Customers bought from
Cornelius and collected from Emil, and the book names every collection by item number.</p>
<p class="you">Cornelius, gray-faced, brings his own stock register down from the shop. “Every number in Emil’s book is in mine,” he says.
“Whoever came last, I can tell you who they are.”</p>
</div>
<div class="question"><p>Which line in the job book is false, when did Emil die — and who killed him?</p></div>
<p class="small" style="text-align:left">The buyers are named only in the register. Each says they collected their item while Emil was alive
and well.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Two books") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Emil’s job book · this week</span></div>
<table class="ledger" style="font-size:9pt">
<tr><th colspan="2">Mon. 17</th></tr><tr><td>9:00</td><td>opened</td></tr><tr><td>11:00</td><td>#209 handle resoldered</td></tr>
<tr><td>4:00</td><td>#209 collected, paid</td></tr><tr><td>6:00</td><td>closed</td></tr>
<tr><th colspan="2">Tues. 18</th></tr><tr><td>9:00</td><td>opened</td></tr><tr><td>10:30</td><td>#213 cleaned, regulated</td></tr>
<tr><td>3:00</td><td>#210 collected, paid</td></tr><tr><td>6:00</td><td>closed</td></tr><tr><td>4:00</td><td>#215 collected, paid</td></tr>
<tr><th colspan="2">Wed. 19</th></tr><tr><td>9:00</td><td>opened</td></tr><tr><td>10:00</td><td>#213 collected, paid</td></tr>
<tr><td>2:00</td><td>#211 collected, paid</td></tr>
<tr><th colspan="2">Thurs. 20 · Fri. 21</th></tr><tr><td></td><td>(blank)</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>Fairweather’s stock register</span></div>
<table class="ledger" style="font-size:8.6pt"><tr><th>No.</th><th>Acquired · item</th><th>Sold to</th></tr>
<tr><td>#208</td><td>Oct. 27 · walnut writing slope</td><td>A. Whitlock</td></tr>
<tr><td>#209</td><td>Oct. 27 · pewter tankard</td><td>M. Gorski</td></tr>
<tr><td>#210</td><td>Oct. 28 · gilt pier mirror</td><td>P. Lindqvist</td></tr>
<tr><td>#211</td><td>Oct. 28 · brass candlesticks, pair</td><td>J. Thibodeau</td></tr>
<tr><td>#212</td><td colspan="2">Oct. 28 · acquired for stock — not for sale: blue tole tea tin, Victorian</td></tr>
<tr><td>#213</td><td>Oct. 29 · brass ship’s clock</td><td>R. Sheffield</td></tr>
<tr><td>#214</td><td>Oct. 29 · sampler, 1830</td><td>E. Corcoran</td></tr>
<tr><td></td><td colspan="2">Oct. 30 · appraisal, Marsh, 14 Bellwether Ln.</td></tr>
<tr><td>#215</td><td>Oct. 31 · mahogany tea caddy</td><td>H. Danforth</td></tr>
<tr><td>#216</td><td>Oct. 31 · Seth Thomas shelf clock</td><td>in stock</td></tr></table></div>
<div class="card"><div class="tag"><b>E3</b><span>Cornelius</span></div>
<p>“Emil wrote each line the moment it happened, in order. He opened at nine, and the last line of every working day was ‘closed’ — he never
once forgot it.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Phone record · Emil’s line</span></div>
<p>Wednesday, 2:40–2:43 p.m., to his sister in Vermont. “He rang to wish me happy birthday. He sounded fine.”</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>The buyers on Wednesday afternoon · Benny</span></div>
<p>M. Gorski: rummage table at church, 1 to 6 (Rev. Hale). · P. Lindqvist: at the Copper Kettle counter, 1:45 to 6:15 (Gus). · J. Thibodeau: “I
collected at two; I left at ten past.” Admitted to Carver Junction Hospital at 2:30 for oral surgery and kept overnight. · R. Sheffield: on the
1:15 train to Boston, stamped ticket. · E. Corcoran: bridge at home, 2 to 6, three guests; came for her sampler Thursday at 10 and got no answer.
· H. Danforth: “I collected my caddy on Tuesday at four. I haven’t been near Mill Street since.” A parking ticket, issued to his car outside No. 9
Mill Street, Wednesday, <b>3:20 p.m.</b></p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Mon.", "Tues.", "Wed.", "Thurs."], start="9:00", end="18:00", row_h=40, label_every=60)}</figure>
<table class="answer" style="margin-top:6pt"><tr><th>Item</th><th>Buyer (register)</th><th>Collected (job book)</th><th>Wednesday afternoon</th><th>Free 2:43–6?</th></tr>
""" + "".join(f'<tr><td style="height:0.36in;width:0.7in">{i}</td><td></td><td></td><td></td><td></td></tr>' for i in
              ["#209", "#210", "#211", "#213", "#214", "#215"]) + """</table>
<div class="notes-label">The false line · when Emil died · the killer</div><div class="notes" style="height:1.0in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
