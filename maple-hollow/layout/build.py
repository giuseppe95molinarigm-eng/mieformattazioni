"""Build the interior: HTML -> PDF (8.5 x 11 in) with Playwright/Chromium.

    python3 layout/build.py            # every case written so far, at its real page number
    python3 layout/build.py --part 1   # front matter + Part One complete + its hints and solutions

Each case lives in cases/cNN.py (render(P), HINTS, SOLUTION). Page numbers are the real ones of the
finished book (see plan.py). The build fails if:
  * any page's content runs into the footer,
  * a case does not follow the 4-page rhythm  story (recto) | evidence (verso) + worksheet (recto) | notes (verso),
    i.e. if a worksheet does not face its evidence.
"""
import importlib
import json
import pathlib
import subprocess
import sys
from parts import ICONS, LEAF_PATH, leaves, brush, sprig_pair
from figures import town_map
from plan import CASES, PARTS, ASK_MABEL, SOLUTIONS, SOLUTIONS_OPENER, story_page, sol_page, hint_page, part_of
from kit import page, pages, roles

HERE = pathlib.Path(__file__).parent
ONLY_PART = int(sys.argv[sys.argv.index("--part") + 1]) if "--part" in sys.argv else None
written = sorted(int(p.stem[1:]) for p in (HERE / "cases").glob("c[0-9][0-9].py"))
if ONLY_PART:
    a, b = PARTS[ONLY_PART - 1][4], PARTS[ONLY_PART - 1][5]
    written = [n for n in written if a <= n <= b]
modules = {n: importlib.import_module(f"cases.c{n:02d}") for n in written}
OUT_HTML = HERE / "interior.html"
OUT_PDF = HERE.parent / "samples" / (f"Tamsin_Falls_Part{ONLY_PART}.pdf" if ONLY_PART else "Tamsin_Falls_Interior.pdf")


def big_leaf():
    return f'<svg class="big-leaf" viewBox="0 0 24 24"><path d="{LEAF_PATH}" fill="#1c1a19"/></svg>'


# ================================================================== FRONT MATTER
page(f"""
<div class="title-page">
  <div class="banner plaque">A Tamsin Falls Casebook · Book One</div>
  <div class="murder">Murder</div>
  {sprig_pair("in", "sprig-line in")}
  <div class="town">Tamsin Falls</div>
  {brush(cls="brush title-brush")}
  <div class="sub-plaque plaque"><span class="fifty">50</span><span class="words">Cozy Murder Mystery<br>Logic Puzzles</span></div>
  <div class="tagline">50 cases. One year.<br><b>One hidden killer.</b></div>
  <div class="series">Mabel Quinnell</div>
</div>""", 1, "")

page("""
<div class="copyright">
<p><b>Murder in Tamsin Falls</b><br>50 Cozy Murder Mystery Logic Puzzles<br>A Tamsin Falls Casebook, Book One</p>
<p class="imprint-head"><b>Imprint</b></p>
<p><img src="lpm_logo.png" alt="Lucid Page Media" style="width:0.85in;height:auto;display:block"></p>
<p>Lucid Page Media<br>(an imprint of Orbita Media GmbH)<br>Ericusspitze 4<br>20457 Hamburg<br>Germany</p>
<p>Website: https://lucidpagemedia.com<br>Contact: contact@lucidpagemedia.com</p>
<p>1st Edition<br>Copyright © 2026 Mabel Quinnell<br>ISBN: 978-3-69296-936-7</p>
<p>All rights reserved. No part of this publication may be reproduced, in whole or in part, without the publisher’s prior written permission.</p>
<p>This is a work of fiction. Tamsin Falls, its residents and its many, many murders are products of the author’s
imagination. Any resemblance to real people, places or casseroles is coincidental.</p>
<p>The cover image was created using generative artificial intelligence.</p>
<p>Every case in this book has been independently checked to have exactly one solution.</p>
<p>Interior set in Libre Baskerville, Playfair Display, Cinzel and Work Sans (SIL Open Font License) and Special Elite (Apache License 2.0).</p>
</div>""", 2, "")

# ---- contents
ICON_SMALL = {k: v for k, v in ICONS.items()}
toc_parts = []
for _, num, name, season, a, b, divider in PARTS:
    rows = []
    for no, title, typ, diff in CASES[a - 1:b]:
        lv = f'<span class="inline-leaves" style="white-space:nowrap">{leaves(min(diff, 4)) if diff <= 4 else leaves(4)}</span>'
        rows.append(f'<div><span class="n">{no}</span><span>{title}</span>{ICON_SMALL[typ]}<span class="pg">{story_page(no)}</span></div>')
    head = f'<div class="toc-part"><span>Part {num} · {name}</span><span>{season} · {"leaf " * 0}{leaves(min(b // 13 + 1, 4)) if False else ""}</span></div>'
    toc_parts.append(head + f'<div class="toc">{"".join(rows)}</div>')
page(f"""
<div class="cont-head"><span><b>Contents</b></span><span>&nbsp;</span></div>
<div class="toc" style="grid-template-columns:1fr 1fr;margin-bottom:6pt">
<div><span class="n"></span><span>Welcome to Tamsin Falls</span><span></span><span class="pg">4</span></div>
<div><span class="n"></span><span>How to Investigate</span><span></span><span class="pg">6</span></div>
<div><span class="n"></span><span>Who’s Who</span><span></span><span class="pg">5</span></div>
<div><span class="n"></span><span>Winnie’s Shoebox</span><span></span><span class="pg">7</span></div>
</div>
{''.join(toc_parts)}
<div class="toc" style="grid-template-columns:1fr 1fr;margin-top:8pt">
<div><span class="n"></span><span><b>Ask Mabel</b> — hints</span><span></span><span class="pg">{ASK_MABEL}</span></div>
<div><span class="n"></span><span><b>Case Files Closed</b> — solutions</span><span></span><span class="pg">{SOLUTIONS_OPENER}</span></div>
</div>
""", 3, "Contents")

page(f"""
<div class="cont-head"><span><b>Welcome to Tamsin Falls</b></span><span>Pop. 2,317</span></div>
<p>Tamsin Falls sits in a fold of the northern hills where the Tamsin River tumbles over a ledge of granite, catches its
breath, and turns an old mill wheel. The town has one traffic light (which nobody obeys), one diner (which everybody visits), a weekly newspaper that
prints the police log on page one, and a sugarhouse that has been boiling sap every March since before the Revolution — or
so the Vickery family says.</p>
<p>Your great-aunt, Winifred “Winnie” Marsh, was town clerk here for forty-one years and wrote the Gazette’s Sunday
crossword for thirty. She died last Halloween in her armchair at 14 Bellwether Lane. Heart failure, said the certificate.</p>
<p>She left you her house, her disapproving orange cat, Ledger, and a shoebox of notes labeled, in her neat clerk’s hand,
<i>THINGS THAT DON’T ADD UP</i>. She also left you a habit — learned over twenty summers of doing her crosswords at her kitchen
table — of noticing what doesn’t fit.</p>
<figure style="margin-top:10pt">{town_map()}<figcaption>Tamsin Falls and its surroundings (not to scale)</figcaption></figure>
""", 4, "Welcome")

page("""
<div class="cont-head"><span><b>Who’s Who</b></span><span>The people you’ll keep running into</span></div>
<div class="suspects" style="font-size:9.8pt;gap:9pt 16pt">
<div><b>Chief Hazel Dunmore</b><br>Runs a three-person police department out of the Town Hall basement. Believes in
timetables, not hunches. Has eaten the same breakfast at Gus’s counter for eleven years and insists it means nothing.</div>
<div><b>Officer Benny Castellanos</b><br>Her deputy. Sets his watch by the WTFH time signal every evening — in Tamsin Falls,
those six radio pips are practically a sacrament. Writes everything down. <i>Benny’s notes are always true.</i></div>
<div><b>Mabel Thistlewood</b><br>Retired librarian, keeper of the town weather log, Winnie’s best friend for sixty years.
Grows the most dangerous garden in the county and finds that funny.</div>
<div><b>Gus Ferraro</b><br>Owner of the Copper Kettle. “A receipt is a promise.” Has strong opinions about raisins, and about
the Chief, which he keeps to himself.</div>
<div><b>Teddy Pruitt</b><br>Editor, reporter, photographer and delivery driver of the <i>Tamsin Falls Gazette</i>. Never off the
record. Has never once lost an argument with the mayor, by her own count.</div>
<div><b>Dr. Nathan Ashby</b><br>Town doctor and county medical examiner. Keeps a birding log timed to the minute. He signed
Winnie’s death certificate, and it bothers him more than he lets on.</div>
<div><b>Mayor Lorraine Vickery</b><br>Heir to the Vickery Sugarhouse and the Vickery wing of Town Hall. Polished, ambitious,
and very keen to see the Old Mill land “brought into the twenty-first century.”</div>
<div><b>Cornelius Fairweather</b><br>Antiques dealer and Historical Society treasurer. Tells unforgivable puns. Has been
feuding with Prudence Hale over a grandfather clock since 1994.</div>
<div><b>Det. Lt. Roy Kessler</b><br>State Police. Drives in from Carver Junction whenever a case gets “serious,” and thinks
amateurs belong in book clubs.</div>
<div><b>Ledger</b><br>Winnie’s orange tom, now yours. Disapproves of everyone equally. Will sit on whatever you are reading.</div>
<div style="grid-column:1/-1"><b>And you</b><br>The newcomer at 14 Bellwether Lane, with a shoebox of Winnie’s notes and her
knack for lists.</div>
</div>
""", 5, "Who’s Who")

page(f"""
<div class="cont-head"><span><b>Before You Begin</b></span><span>How to investigate</span></div>
<p>Every case in this book can be solved with the pages in front of you and a pencil. No chemistry degree, no trivia, no
guessing what the author had in mind. If a fact matters, someone in Tamsin Falls says it out loud — usually Dr. Ashby.
And every case has been checked to have exactly one solution.</p>
<h3 class="line">The house rules</h3>
<ol class="clues">
<li><b>Read the scene, then the Question.</b> The Question tells you exactly what a complete answer looks like.</li>
<li><b>Trust the record.</b> Receipts, logs, tickets, phone records, <i>Benny’s notes</i>, and the words of people who are
not suspects are true.</li>
<li><b>Don’t trust every clock.</b> When a clock or watch is wrong, the case always gives you a way to find out by how much.</li>
<li><b>Suspects may lie</b> — unless the case tells you which parts of their stories you can believe.</li>
<li><b>Turn the page once.</b> Each case opens with the scene. Turn the page and the evidence sits on the left, the worksheet
on the right — no flipping back and forth.</li>
<li><b>Stuck?</b> <i>Ask Mabel</i> (page {ASK_MABEL}) gives two gentle nudges per case. <b>Done?</b> <i>Case Files Closed</i>
(page {SOLUTIONS}) walks through every solution and shows why every other suspect is ruled out.</li>
</ol>
<h3 class="line">Reading the case headers</h3>
<div class="legend">
  <div>{ICONS['GRID']}<span><b>Logic Grid</b>Match people to things, places and times.</span></div>
  <div>{ICONS['TIMELINE']}<span><b>Timeline</b>Put events in order and pin down the minutes.</span></div>
  <div>{ICONS['ALIBI']}<span><b>Alibi</b>Who was confirmed where — and when?</span></div>
  <div>{ICONS['MAP']}<span><b>Map</b>Positions, paths and lines of sight.</span></div>
  <div>{ICONS['WITNESS']}<span><b>Witness</b>Some statements are true, some are not.</span></div>
  <div>{ICONS['EVIDENCE']}<span><b>Evidence</b>Follow a chain of objects and records.</span></div>
</div>
<table class="answer" style="margin-top:4pt"><tr><th>Difficulty</th><th>Roughly</th><th>Where</th></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(1)}</td><td>10 minutes</td><td>Autumn</td></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(2)}</td><td>20 minutes</td><td>Winter</td></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(3)}</td><td>30–40 minutes</td><td>Sugaring season</td></tr>
<tr><td class="inline-leaves" style="font-weight:400">{leaves(4)}</td><td>60 minutes or more</td><td>Summer &amp; the finale</td></tr></table>
""", 6, "How to investigate")

page("""
<div class="cont-head"><span><b>Winnie’s Shoebox</b></span><span>Things that don’t add up</span></div>
<p>Some details in these pages have nothing to do with the case at hand. Your great-aunt would have noticed them anyway.
When something strikes you as odd — a name, a date, an object that turns up twice — write it down here. When you reach
Case 50, you’ll be sent back to the cases where the important ones appeared. Readers who kept the shoebox will find
they have already done half the work.</p>
<table class="shoebox" style="margin-top:8pt"><tr><th>Case</th><th>What doesn’t add up?</th></tr>
""" + "<tr><td></td><td></td></tr>" * 19 + "</table>", 7, "Winnie’s Shoebox")

page("""<div style="height:100%;display:flex;align-items:center;justify-content:center">
<p style="font-family:var(--display);font-style:italic;font-size:16pt;text-align:center">For W. M.,<br>who noticed everything.</p></div>""",
     8, "")

PART_INTRO = {1: """
<div class="cont-head"><span><b>Autumn in Tamsin Falls</b></span><span>Part One</span></div>
<div class="scene" style="margin-top:0.6in">
<p>September comes in gold and goes out red. You spend the first week opening Winnie’s windows and the second learning which
of her neighbors bring casseroles and which bring questions. Ledger spends both weeks sitting on whatever you are trying
to read.</p>
<p>It is Chief Dunmore who knocks first, hat in her hands and a case file under her arm. “Winnie used to look these over for
me,” she says. “Unofficially. Twenty summers of her crosswords — you’ve picked up the habit. I can tell.”</p>
<p>By Halloween, the <i>Gazette</i> has added a small box to its front page: DAYS WITHOUT A MURDER. It never gets past nine.</p>
<p>And in the shoebox on Winnie’s desk, under a bundle of old ballots, you find a single index card in her hand, dated the
day before she died:</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:14pt 0">Things that don’t add up — No. 1: the paper.</p>
<p>There is no No. 2.</p>
</div>""", 2: """
<div class="cont-head"><span><b>Winter in Tamsin Falls</b></span><span>Part Two</span></div>
<div class="scene" style="margin-top:0.6in">
<p>The first snow comes in December and the last of it goes some time in April, and in between Tamsin Falls turns inward.
The Copper Kettle steams up by seven. The Gazette prints the plow schedule on page one, under the police log. Ledger
discovers the radiator in Winnie’s study and is not seen again until March.</p>
<p>Lieutenant Roy Kessler of the State Police discovers Tamsin Falls too. He drives over from Carver Junction whenever a case
makes the county paper, arrests the first person who looks guilty and drives home before the roads ice up. Hazel lets him.
Then she brings the file to your kitchen table.</p>
<p>You notice that she has started taking her coffee at Gus’s counter instead of in a booth. You notice that Gus has started
keeping the end stool free. You say nothing. You are, after all, a guest in this town.</p>
<p>And you keep Winnie’s card on the corner of the desk, where you can see it while you work:</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:14pt 0">No. 1: the paper.</p>
<p>Which paper? There are forty boxes of them in the attic.</p>
</div>""", 3: """
<div class="cont-head"><span><b>Sugaring Season in Tamsin Falls</b></span><span>Part Three</span></div>
<div class="scene" style="margin-top:0.6in">
<p>In March the sap runs, and so does everything else. The snowbanks go gray, the dirt roads turn to pudding, and every maple
on Bellwether Lane wears a tin bucket like a hat. The sugarhouses steam day and night, and the whole valley smells of
woodsmoke and syrup.</p>
<p>Spring brings strangers, too: surveyors in clean boots, a man from Carver Junction who wants to see the Old Mill, a
lawyer’s letter to the Select Board about “the Charter question”. Nobody will tell you what the Charter question is.
Everybody has an opinion about it.</p>
<p>You have started a second card of your own, under Winnie’s. A library book. A diary page. A glowing sheet of paper that
shouldn’t glow. You don’t yet know what they add up to.</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:14pt 0">No. 1: the paper. No. 2: ?</p>
<p>Ledger, who has come out from behind the radiator at last, sits on the card. It is, you think, a fair comment.</p>
</div>""", 4: """
<div class="cont-head"><span><b>Summer in Tamsin Falls</b></span><span>Part Four</span></div>
<div class="scene" style="margin-top:0.6in">
<p>Summer comes all at once, the way it does in the hills: one week the lake is too cold to look at, the next it is full of
canoes, children and the Yacht Club’s eleven members arguing about the wind. The Green fills up with strangers in sun hats.
The Copper Kettle sells more iced tea than coffee, and Gus takes it personally.</p>
<p>Dr. Ashby spends his evenings on Heron Point with his birding log. Teddy spends hers following the mayor. Hazel has
started sitting at Gus’s counter on Sundays too, which the whole town has noticed and nobody mentions.</p>
<p>And the Charter question will not go away. There are surveyors at the Old Mill again, and a date for an auction, and a
lawyer from Carver Junction who stops you on the post office steps to ask whether your great-aunt ever “said anything about
the old papers.”</p>
<p>You tell him the truth: she left you a shoebox. You do not tell him what is in it.</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:14pt 0">Things that don’t add up.</p>
<p>By the end of the summer, you think, you will know what Winnie meant. You are right — though not in the way you expect.</p>
</div>""", 5: """
<div class="cont-head"><span><b>One Year Later</b></span><span>Part Five</span></div>
<div class="scene" style="margin-top:0.6in">
<p>The leaves are turning again on Bellwether Lane. A year ago you came here to sell a house. You have not sold it. You have
learned which neighbors bring casseroles and which bring questions, and that the answer, in Tamsin Falls, is usually both.</p>
<p>You have also learned to read a timetable, a ledger, a stamp on a ticket and the ice in a glass. You have learned that
everybody lies about something, and that paper, mostly, doesn’t.</p>
<p>Winnie learned all of that long before you. She noticed one thing that didn’t add up, and wrote it on a card, and the
next night she was dead.</p>
<p>This last case is hers. Everything you need is already in this book, in cases you have solved. Hazel will tell you which
ones. The rest is up to you.</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:14pt 0">No. 1: the paper.</p>
</div>"""}



# ================================================================== PARTS AND CASES
NUMBER_WORD = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}
for no, word, name, season, a, b, divider in PARTS:
    if not any(a <= n <= b for n in written):
        continue
    page(f"""<div class="part-page"><div class="pn plaque">Part {word}</div><h2>{name}</h2>
{brush(cls="brush part-brush")}{sprig_pair(f"{season} · Cases {a}–{b}" if a != b else f"{season} · Case {a}", "sprig-line cases")}{big_leaf()}</div>""",
         divider, "")
    if no in PART_INTRO:
        page(PART_INTRO[no], divider + 1, f"Part {word}")
    for n in written:
        if a <= n <= b:
            modules[n].render(story_page(n))

# ================================================================== ASK MABEL
for hp in sorted({hint_page(n) for n in written}):
    body = ['<div class="cont-head"><span><b>Ask Mabel</b></span><span>Hints</span></div>']
    if hp == ASK_MABEL:
        body.append('<p class="small" style="font-style:italic">Mabel never gives the answer away. Read one nudge at a time, '
                    'and cover the next with your hand.</p>')
    for n in written:
        if hint_page(n) == hp:
            h1, h2 = modules[n].HINTS
            title = next(c[1] for c in CASES if c[0] == n)
            body.append(f'<div class="hint-case">Case {n} · {title}</div>'
                        f'<div class="hint"><span class="h">Nudge 1</span><p>{h1}</p></div>'
                        f'<div class="hint"><span class="h">Nudge 2</span><p>{h2}</p></div>')
    page("".join(body), hp, "Ask Mabel")

# ================================================================== SOLUTIONS
page(f"""<div class="part-page"><div class="pn plaque">The Answers</div><h2>Case Files Closed</h2>
{brush(cls="brush part-brush")}{sprig_pair("One solution per page · read only your own", "sprig-line cases")}{big_leaf()}</div>""",
     SOLUTIONS_OPENER, "")
for n in written:
    sol = modules[n].SOLUTION
    for k, part in enumerate(sol if isinstance(sol, list) else [sol]):
        page(part, sol_page(n) + k, "Solutions")

if 50 in written:
    page("""
<div class="cont-head"><span><b>Epilogue</b></span><span>The first snow</span></div>
<div class="scene" style="margin-top:0.5in">
<p>The first snow comes early this year, on the second Saturday of November. You watch it from Winnie’s kitchen window — your kitchen
window — with Ledger on the sill and a cup of chamomile from a new tin, bought at the pharmacy, with a price sticker still on the bottom.</p>
<p>The Historical Society has taken the Charter down. The Old Mill belongs, once again, to nobody in particular, and the surveyors have gone home
to Carver Junction. Teddy’s front page has run the same headline three weeks in a row, and the mayor has not once complained.</p>
<p>Hazel came by on Tuesday with a casserole she claimed Gus had made. Gus came by on Wednesday and said he hadn’t. Mabel says that is the most
romantic thing that has happened in Tamsin Falls since 1974, and that you are not to interfere.</p>
<p>In the shoebox on the desk, Winnie’s card still says <i>No. 1: the paper.</i> Under it, in your own hand, you have written <i>Added up.</i></p>
<p>And this morning, in the mail, a letter came from a lawyer in Carver Junction about a house on Lake Tamsin that nobody has lived in since
1952, and a will that nobody can find. “Your great-aunt,” he writes, “was always so good with this sort of thing.”</p>
<p>Ledger sits on it.</p>
<p class="typed" style="text-align:center;font-size:12pt;margin:20pt 0 0">The end of Book One.</p>
</div>""", sol_page(50) + 2, "Epilogue")
    page("", sol_page(50) + 3, "")      # last page stays blank: the printer prints its production code there

# ------------------------------------------------------------------ structural check: worksheets face their evidence
by_case = {}
for case, role, n in roles:
    by_case.setdefault(case, {})[role] = n
for case, r in by_case.items():
    assert r["story"] == story_page(case) and r["story"] % 2 == 1, f"Case {case}: story must open on its recto, got {r['story']}"
    assert r["evidence"] == r["story"] + 1, f"Case {case}: evidence must be the verso after the story"
    assert r["worksheet"] == r["evidence"] + 1, f"Case {case}: worksheet must face the evidence"
    assert r["notes"] == r["worksheet"] + 1, f"Case {case}: notes page must follow the worksheet"
nums = [n for n, _ in pages]
assert len(nums) == len(set(nums)), "two pieces landed on the same page number"

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Murder in Tamsin Falls — Interior proof</title>
<link rel="stylesheet" href="book.css"></head><body>
{''.join(h for _, h in sorted(pages))}
</body></html>"""
OUT_HTML.write_text(html, encoding="utf-8")
OUT_PDF.parent.mkdir(exist_ok=True)

res = subprocess.run(["node", "-e", f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{OUT_HTML.resolve()}', {{waitUntil: 'networkidle'}});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({{path: '{OUT_PDF.resolve()}', preferCSSPageSize: true, printBackground: true}});
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map(pg => {{
    const folio = pg.querySelector('.folio');
    const limit = (folio ? folio.getBoundingClientRect().top : pg.getBoundingClientRect().bottom) - 4;
    let max = 0; pg.querySelectorAll(':scope > *:not(.folio):not(.copyright)').forEach(el => {{ max = Math.max(max, el.getBoundingClientRect().bottom); }});
    return {{n: pg.dataset.n, over: Math.round(max - limit)}};
  }}).filter(x => x.over > 0));
  console.log(JSON.stringify(over));
  await b.close();
}})();
"""], check=True, capture_output=True, text=True)
over = json.loads(res.stdout.strip().splitlines()[-1])
print("wrote", OUT_PDF, f"({len(pages)} pages; cases: {', '.join(map(str, written))})")
if over:
    print("PAGES RUNNING INTO THE FOOTER:", over)
    sys.exit(1)
print("layout check passed: no overflow; every worksheet faces its evidence")
