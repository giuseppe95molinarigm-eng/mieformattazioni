from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 14, "Overdue Notice"

HINTS = ("""“A fine is a calendar in disguise. Five cents for every day the library was open — so which days don’t count?”""",
         """“Count Leon’s fine forward from November 28th and skip the Sundays. Where was the bookmobile on the day you land on?
Now try Celia’s the same way — her hospital record can’t lie.”""")

SOLUTION = """
<div class="sol-head"><span class="n">14</span><span class="t">Overdue Notice</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Turn fines into dates.</b> A fine is 5¢ for each day the library was
<i>open</i> after the due date (E2). Sundays and Thanksgiving (Nov 27) don’t count. The book drop was frozen (E3), so each
return date is a day the borrower stood there in person.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Borrower</th><th>Due · fine</th><th>Counting open days</th><th>Returned</th><th>Claimed away</th></tr>
<tr><td style="width:auto">Fran</td><td>Nov 24 · 40¢</td><td>8 days, skipping Nov 27 and 30</td><td>Thu Dec 4, desk</td><td>Dec 5–12 ✓</td></tr>
<tr><td style="width:auto">Walt</td><td>Nov 29 · 30¢</td><td>6 days, skipping Nov 30</td><td>Sat Dec 6, desk</td><td>Dec 8–12 ✓</td></tr>
<tr><td style="width:auto">Celia</td><td>Dec 1 · 40¢</td><td>8 days, skipping Dec 7</td><td>Wed Dec 10, desk</td><td>Dec 6–9 ✓</td></tr>
<tr><td style="width:auto">Leon</td><td>Nov 28 · 45¢</td><td>9 days, skipping Nov 30 and Dec 7</td><td><b>Tue Dec 9, bookmobile</b></td><td>Dec 8–10 ✗</td></tr></table>
<div class="step"><span class="s">Step 2</span><p><b>Leon’s story falls apart.</b> Leon says the bookmobile sat in a Carver Junction
garage from the 8th to the 10th. But a book was handed back at the bookmobile’s Green stop on Tuesday the 9th — the stop
that runs from 1 to 3, right outside Mr. Penhallow’s door, inside the hours Dr. Ashby gives for the death.</p></div>
<p class="small"><b>The trap.</b> Count every day, Sundays included, and Celia seems to return her book on December 9th —
while her hospital record has her in a bed in Carver Junction. Records don’t lie, so the counting must be wrong. The same
mistake puts Leon’s return on Sunday the 7th, when the library and the bookmobile were both closed.</p>
<p class="small"><b>Why there is no other answer.</b> Fran, Walt and Celia are placed away from town on December 9th by
records — a bus ticket, a camp register, a hospital chart — and their returns all fall outside those dates. Only Leon was on
the Green that afternoon, and only Leon lied about it.</p>
<div class="verdict"><p>Leon Sprague killed Arthur Penhallow. Arthur, a library trustee, had spent the autumn adding up the
bookmobile’s mileage and found three years of trips to towns that had never seen it. On Tuesday Leon parked at the Green as
usual, stamped a few returns, and crossed the street to ask Arthur to keep quiet. Arthur said no. Leon hit him with his own
snow shovel and went back to stamping books. Mabel, who never misses a fine, caught him by five cents at a time.</p></div>
</div>"""

CAL_DAYS = [(11, d) for d in range(24, 31)] + [(12, d) for d in range(1, 15)]


def calendar():
    cells, row = [], []
    for i, (m, d) in enumerate(CAL_DAYS):
        closed = i % 7 == 6 or (m, d) == (11, 27)
        lab = ("Nov " if m == 11 else "Dec ") + str(d)
        extra = "<br><small>Thanksgiving</small>" if (m, d) == (11, 27) else ""
        row.append(f'<td style="height:0.62in;vertical-align:top;text-align:left;padding:3pt 4pt;'
                   f'{"background:#dcdad6;" if closed else ""}">{lab}{extra}</td>')
        if i % 7 == 6:
            cells.append("<tr>" + "".join(row) + "</tr>"); row = []
    head = "".join(f"<th>{d}</th>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    return f'<table class="answer" style="table-layout:fixed">{head and "<tr>" + head + "</tr>"}{"".join(cells)}</table>'


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Tamsin Falls Public Library", "TIMELINE", 2, "The second week of December") + """
<div class="scene">
<p>Arthur Penhallow was found on Tuesday evening in his front hall on the Green, his own snow shovel on the floor beside
him. Dr. Ashby puts his death between noon and four that afternoon. Arthur was a library trustee, a stickler and a
bachelor, and he had made four people very uncomfortable that autumn.</p>
<p>All four say they were nowhere near the Green on Tuesday. Three of them can prove it. The fourth, Leon Sprague, who
drives the county bookmobile, says the bookmobile broke an axle on Monday and sat in a Carver Junction garage until
Wednesday, “and me with it, eating vending-machine crackers.”</p>
<p>Mabel Thistlewood retired from the library six years ago, but she still keeps its overdue list, because nobody else
can be trusted to. She brings her binder to the Chief’s office and sets it on the desk with a thump.</p>
<p>“Every one of those four returned a late book this month,” she says. “None of them noticed what a fine is. A fine
is a date, Hazel. You only have to count.”</p>
<p class="you">Hazel slides the binder across to you. “Count, then.”</p>
</div>
<div class="question"><p>Whose story is broken by the overdue list — and what proves they were on the Green on Tuesday,
December 9th?</p></div>
<p class="small" style="text-align:left">The four are <b>Fran Duquette</b>, Arthur’s niece and heir; <b>Walt Ormsby</b>, his
neighbor, with whom he shared a disputed hedge; <b>Celia Marchetti</b>, his tenant; and <b>Leon Sprague</b>, the bookmobile
driver.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Mabel’s binder") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Overdue list · this December · in Mabel’s hand</span></div>
<table class="ledger"><tr><th>Card</th><th>Borrower</th><th>Due</th><th>Fine paid</th><th>Returned at</th></tr>
<tr><td>0288</td><td>F. Duquette</td><td>Mon Nov 24</td><td>40¢</td><td>front desk</td></tr>
<tr><td>0905</td><td>W. Ormsby</td><td>Sat Nov 29</td><td>30¢</td><td>front desk</td></tr>
<tr><td>0613</td><td>C. Marchetti</td><td>Mon Dec 1</td><td>40¢</td><td>front desk</td></tr>
<tr><td>0150</td><td>L. Sprague</td><td>Fri Nov 28</td><td>45¢</td><td>bookmobile, Green stop</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>Fines · posted at the desk</span></div>
<p>5¢ for each day the library is <b>open</b> after the due date. Closed Sundays and Thanksgiving Day. No fines are charged on
days we are closed. The bookmobile keeps the same days and fines.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Benny’s note</span></div>
<p>Book drop frozen shut since Nov 20. Every return this month was handed over in person, and the fine was paid on the
spot.</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Bookmobile timetable</span></div>
<p>The Green · <b>Tuesdays, 1 to 3 p.m.</b>, outside No. 6 — Mr. Penhallow’s house. Other stops are in the hill towns.</p></div>
<div class="card"><div class="tag"><b>E5</b><span>The records</span></div>
<p>Fran: bus to Boston Dec 5, back Dec 12 (tickets). Walt: Pike Pond camp register, Dec 8–12. Celia: Carver Junction hospital,
admitted Dec 6, discharged the evening of Dec 9.</p></div>
<div class="card wide"><div class="tag"><b>E6</b><span>Tucked inside the binder’s front cover</span></div>
<p>An older sheet, never filed. “That one’s from the autumn Winnie died,” Mabel says. “I couldn’t bring myself to put it away.”</p>
<table class="ledger"><tr><th>Card</th><th>Book</th><th>Out</th><th>Back</th></tr>
<tr><td>0702</td><td><i>Weather Lore of New England</i></td><td>Oct 2</td><td>Oct 30</td></tr>
<tr><td>0233</td><td><i>A Field Guide to Mushrooms</i></td><td>Oct 6</td><td>Oct 22</td></tr>
<tr><td>0417</td><td><i>Poisonous Plants of the Northern Garden</i></td><td>Oct 20</td><td>Nov 3</td></tr>
<tr><td>0561</td><td><i>Knitting for the Long Winter</i></td><td>Oct 14</td><td>Nov 1</td></tr></table></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Timeline worksheet") + f"""
<p class="small" style="text-align:left;margin-top:2pt">Shaded days: library closed, no fines. Count each fine forward from its due date.</p>
{calendar()}
<table class="answer" style="margin-top:10pt"><tr><th>Borrower</th><th>Days fined</th><th>Returned on</th><th>Claimed away</th><th>Story holds?</th></tr>
<tr><td style="width:1.2in">Fran</td><td></td><td></td><td>Dec 5–12</td><td></td></tr>
<tr><td>Walt</td><td></td><td></td><td>Dec 8–12</td><td></td></tr>
<tr><td>Celia</td><td></td><td></td><td>Dec 6–9</td><td></td></tr>
<tr><td>Leon</td><td></td><td></td><td>Dec 8–10</td><td></td></tr></table>
<div class="notes-label">The broken story — and the proof</div><div class="notes" style="height:0.9in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
