from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 50, "Things That Don’t Add Up"
KEY = [3, 7, 11, 14, 18, 22, 26, 29, 33, 38, 41, 45, 47]

HINTS = ("""“Start with the how. Which case told you what Winnie drank, and only that? Which told you what foxglove does — and which
told you what Winnie saw on the evening of October 30?”""",
         """“Three gardens grow foxglove. Two of their gardeners were nowhere near Bellwether Lane on October 30, and two cases prove
it. Then let the tin, the register and the Charter tell you why.”""")

SOLUTION = ["""
<div class="sol-head"><span class="n">50</span><span class="t">Things That Don’t Add Up</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">How</span><p><b>Foxglove, in her own tea.</b> Winnie drank only chamomile from her own blue tin, never a drop of anyone
else’s (Case 3). Foxglove — digitalis — looks exactly like ordinary heart failure and makes its victims see yellow halos around lights (Case 7). On the
evening of Thursday, October 30, Winnie wrote: “Halos, yellow, around every lamp tonight. Call Dr. A. in the morning” (Case 22). She died the next
night, and the certificate said heart failure. The poison could only have reached her through the tin.</p></div>
<div class="step"><span class="s">When</span><p><b>Thursday, October 30, at two.</b> Her morning cup was “as usual, felt grand”; that afternoon a visitor came
“about the house” (Cases 18 and 22). The halos began that evening. The tin was changed between the morning cup and the evening one.</p></div>
<div class="step"><span class="s">Who</span><p><b>Means and opportunity.</b> Foxglove grows in three gardens on the lane: Thistlewood, Fairweather and Vickery
(Case 26). Mabel was on the library trip to Boston from seven in the morning until ten at night (Case 29). The mayor was in Portland, Maine, from
October 27 to November 1 (Case 33). That leaves <b>Cornelius Fairweather</b>.</p></div>
<div class="step"><span class="s">Proof</span><p><b>Four independent confirmations.</b></p></div>
<table class="answer" style="margin:2pt 0 6pt"><tr><th>Cases</th><th>What they prove</th></tr>
<tr><td style="width:auto">11 + 14</td><td>Library card 0417 is Cornelius’s; card 0417 borrowed <i>Poisonous Plants of the Northern Garden</i> from Oct 20 to Nov 3 —
ten days before the visit. <b>Premeditation.</b></td></tr>
<tr><td style="width:auto">18 + 45</td><td>Winnie expected someone “about the house” on Oct 30; his own register reads “Oct. 30 · appraisal, Marsh, 14 Bellwether
Ln.” <b>The visitor was Cornelius.</b></td></tr>
<tr><td style="width:auto">45 + 50</td><td>The tin in the pantry is marked #212 — in his register, “blue tole tea tin, Victorian,” acquired Oct 28, <b>not for
sale</b>. He bought a twin of Winnie’s tin two days before, filled it, and left it in her pantry. <b>The swap.</b></td></tr>
<tr><td style="width:auto">22 + 38 + 41 + 47</td><td>“The 1789 paper glows. It shouldn’t.” Paper made before 1950 doesn’t glow, and the Charter he sold the Society
glows: <b>it is a forgery</b>. Winnie meant to “speak to the seller myself on Thursday the 30th.” And his claim to two million dollars of mill land
rests on nothing but that Charter. <b>Motive.</b></td></tr></table>
</div>""", """
<div class="sol-head"><span class="n">50</span><span class="t">Things That Don’t Add Up</span><span class="k">Solution, continued</span></div>
<div class="sol">
<p class="small"><b>Why there is no other answer.</b> Only three people had foxglove, only one of them was in Tamsin Falls on October 30, and every
other thread — the library book, the appraisal, the tin, the Charter, the mill — leads to the same man by a separate road. A reader who missed any
one of them can still reach him by the others.</p>
<div class="verdict"><p>Cornelius Fairweather forged the Town Charter of 1789 in the winter of 1997, on paper he had bleached and stained himself, and
sold it to the Historical Society for a dollar and a line in the newsletter. Clause 7 was his own invention. For more than twenty-five years nobody looked
at it twice. Then, last October, Winnie Marsh borrowed the office lamp.</p>
<p>She telephoned him on the 29th. She was kind about it — she was always kind — and she told him she would come to the shop on Thursday so
that he could explain himself before she wrote to the Board. He offered to come to her instead. “I’ve been meaning to look at your furniture
for years,” he said.</p>
<p>He had borrowed the library’s book on poisonous plants on the 20th, when the surveyors first came to the mill. He bought the blue tin on
the 28th, and filled it from his own garden. On the 30th he drank her tea, praised her highboy, and put his tin on her pantry shelf where hers had
been. He took hers home. It was found in a drawer of his desk, under the stock register, with Winnie’s chamomile still in it.</p>
<p>The state laboratory found foxglove leaves in the tin from her pantry. Cornelius did not deny it. “She would have ruined me,” he said, “and
she was eighty-one.” Hazel took his arm on the way to the car, because he was an old man and the steps were slick with frost, and did not say a word.</p>
<p>Lieutenant Kessler drove over from Carver Junction the next morning to take the file. He found it already typed, signed and on its way to the
district attorney, with a note clipped to the front in Chief Dunmore’s handwriting: <i>Solved, with help.</i></p></div>
<p class="small" style="margin-top:10pt;font-style:italic;text-align:center">Every clue in this solution was printed in the case named, on the reader’s own pages.</p>
</div>"""]


def render(P):
    page(case_header(N, TITLE, "One Year Later", "14 Bellwether Lane", "EVIDENCE", 5, "Thursday, October 30") + """
<div class="scene">
<p>A year to the day. You make tea for the people who loved Winnie: Mabel with her knitting, Gus with a pie, Teddy with her camera, Dr. Ashby and
Hazel, who came in the same car and pretended they hadn’t. Cornelius arrives last, with a seed cake and a story about Winnie and the 1978 flood.</p>
<p>At the end of the summer, Dr. Ashby said he wanted Winnie’s file reopened. Tonight he says it again. “I signed that certificate. Heart failure.
I’d sign it again from what I saw. But she telephoned the clinic on the morning of the thirty-first and asked to see me ‘about my eyes,’ and I never
got to ask her why.”</p>
<p>You go to the pantry for more cups. Ledger, who has been sitting on the top shelf all evening, chooses that moment to leave it, and Winnie’s
blue tea tin goes with him. It bounces once on the floor and rolls to Hazel’s feet. She turns it over.</p>
<p>On its base, in faded ink, someone has written a number: <b>#212</b>.</p>
<p class="you">Mabel stops knitting. “Winnie had that tin since 1961,” she says. “There was never any number on it.”</p>
</div>
<div class="question"><p>Who killed Winifred Marsh — how, when and why? Name the cases that prove each part.</p></div>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The reopened file") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>The file on Winifred Marsh</span></div>
<p>Died the night of Friday, October 31, in her armchair at 14 Bellwether Lane, aged 81. Cause: heart failure (signed N. Ashby). Cremated, at her own
wish. “There’s nothing left to test, Chief,” says Ashby. “If she was poisoned, the proof is on paper.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>The tin</span></div>
<p>Blue painted tin, Victorian, with a hinged lid — Winnie’s, as far as anyone ever knew. Half full of chamomile, a year stale. On the base, in ink:
<b>#212</b>. Dr. Ashby takes the tea to the state laboratory.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Hazel’s rules for a murder</span></div>
<p>“The <b>how</b>: what killed her, and the only way in. The <b>who</b>: who had the means and was there. The <b>why</b>. And all of it on paper, or it
doesn’t count.”</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Winnie’s shoebox · and yours</span></div>
<p class="typed" style="text-align:center">Things that don’t add up — No. 1: the paper.</p>
<p>Under it, in your own hand, a year of notes: a library card number, a diary page, a garden map, a bus sheet, a clipping, a lamp, a dead letter, a
register, an auction program.</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>◆ Hazel’s index · the cases to read again</span></div>
<p style="font-family:var(--display);font-size:13pt;text-align:center;letter-spacing:0.04em">""" + " · ".join(str(k) for k in KEY) + """</p>
<p class="small" style="margin:0">Every fact you need was printed in one of these cases, on the pages you read before you turned to the solution. Nothing
in the solutions is needed — but you may use any answer you have already found.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Back through the casebook") + """
<table class="answer" style="margin-top:4pt"><tr><th>◆ Case</th><th>What it says</th><th>What it proves</th></tr>
""" + "".join(f'<tr><td style="height:0.5in;width:0.6in;text-align:center">{k}</td><td style="width:3.2in"></td><td></td></tr>' for k in KEY) + """</table>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)

    page(cont_header(N, TITLE, "Winnie’s last week") + """
<table class="answer" style="margin-top:4pt"><tr><th>Day</th><th>Winnie</th><th>Who was where</th><th>What changed hands</th></tr>
""" + "".join(f'<tr><td style="height:0.78in;width:1in">{d}</td><td></td><td></td><td></td></tr>' for d in
              ["Mon. Oct 20", "Mon. Oct 27", "Tue. Oct 28", "Wed. Oct 29", "Thu. Oct 30 · morning", "Thu. Oct 30 · afternoon", "Thu. Oct 30 · evening", "Fri. Oct 31"]) + """</table>
<div class="notes-label">The suspects with foxglove</div>
<table class="answer"><tr><th>Garden</th><th>Where on October 30?</th><th>Proved by</th></tr>
""" + "".join(f'<tr><td style="height:0.4in;width:1.4in">{g}</td><td></td><td></td></tr>' for g in ["", "", ""]) + """</table>
""", P + 4, f"Case {N} · Worksheet")

    page(cont_header(N, TITLE, "The motive") + """
<div class="notes-label">What was “the paper”?</div><div class="notes" style="height:1.6in"></div>
<div class="notes-label">Who sold it — and what rests on it?</div><div class="notes" style="height:1.6in"></div>
<div class="notes-label">What did Winnie mean to do on Thursday the 30th?</div><div class="notes" style="height:1.6in"></div>
<div class="notes-label">What is #212?</div><div class="notes" style="height:1.2in"></div>
""", P + 5, f"Case {N} · Worksheet")

    page(cont_header(N, TITLE, "Your accusation") + """
<div class="scene" style="margin-top:0.2in"><p>Hazel has her coat on and her keys in her hand. “Tell me,” she says. “All of it. And tell me how you know.”</p></div>
<table class="answer" style="margin-top:8pt"><tr><th style="width:1.3in"></th><th>Your answer</th><th style="width:1.4in">Proved by cases</th></tr>
<tr><td style="height:0.9in"><b>Who</b></td><td></td><td></td></tr>
<tr><td style="height:0.9in"><b>How</b></td><td></td><td></td></tr>
<tr><td style="height:0.9in"><b>When</b></td><td></td><td></td></tr>
<tr><td style="height:0.9in"><b>Why</b></td><td></td><td></td></tr>
<tr><td style="height:0.9in"><b>#212</b></td><td></td><td></td></tr></table>
<p class="small" style="text-align:center;margin-top:14pt">When every line is filled in, turn to page 284. Ask Mabel, page 232, if you would like a nudge first.</p>
""", P + 6, f"Case {N} · Your accusation")

    page("""<div style="height:100%;display:flex;align-items:center;justify-content:center">
<p style="font-family:var(--display);font-style:italic;font-size:14pt;text-align:center;line-height:1.6">Ledger is sitting on the answer.<br>
<span style="font-size:11pt">(He usually is.)</span></p></div>""", P + 7, "")
