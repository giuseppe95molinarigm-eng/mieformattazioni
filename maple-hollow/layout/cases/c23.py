from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 23, "Sweeping Accusations"

HINTS = ("""“Clue 4 leaves only three places for Buck and Ozzie, and clue 2 rules one of them out. Try the other two.”""",
         """“If Buck is on A, clue 7 puts the tea on B. Follow the drinks and see whether Ingrid can still stand next to the
coffee.”""")

SOLUTION = """
<div class="sol-head"><span class="n">23</span><span class="t">Sweeping Accusations</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Buck and Ozzie.</b> Clue 4: Ozzie is two sheets right of Buck — A/C, B/D or C/E.
Clue 2: someone (Florence) is right of Ozzie, so Ozzie isn’t on E. That leaves Buck A/Ozzie C or Buck B/Ozzie D.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Buck on A fails.</b> Clue 7 puts the tea on B. Clue 3 puts the broth next to it,
on A or C, and clue 1 (cocoa left of the broth) rules out A: broth on C, cocoa on A. Ingrid would be on B (clue 6 and clue 2 leave
her nowhere else), and clue 5 needs the coffee beside her — but A and C are taken.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>So Buck is on B and Ozzie on D.</b> Florence is right of Ozzie: <b>E</b>. Ingrid is
left of Nell: Ingrid A, Nell C.</p></div>
<div class="step"><span class="s">Step 4</span><p><b>The thermoses.</b> Clue 5: coffee next to Ingrid, so on B. Clue 7: tea on A or C;
clue 3 puts the broth next to the tea, which rules out A (B is coffee). Tea on C, broth on D, cocoa on A (clue 1), and the
<b>cider on E</b>.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Sheet</th><th>Curler</th><th>Thermos</th></tr>
<tr><td>A</td><td>Ingrid</td><td>cocoa</td></tr><tr><td>B</td><td>Buck</td><td>coffee</td></tr><tr><td>C</td><td>Nell</td><td>tea</td></tr>
<tr><td>D</td><td>Ozzie</td><td>broth</td></tr><tr><td>E</td><td>Florence</td><td>cider</td></tr></table>
<p class="small"><b>Why there is no other answer.</b> The seven clues allow one arrangement. Florence is on sheet E, beside the
compressor-room door, and the cider by the door is hers: two separate roads to the same curler.</p>
<div class="verdict"><p>Florence Dube killed Lars Engstrom. Lars had run the curling club for twenty-two years and had
just told Florence, in front of the whole bonspiel committee, that her rink would never play in the State Championship while
he was alive. During the fourth end, while everyone watched Buck’s famous double takeout, she followed Lars into the compressor
room with a spare stone. She was back on the ice in time to sweep. Her thermos, it turned out, had a crack in it.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Tamsin Falls Curling Club", "GRID", 2, "Bonspiel Saturday, late January") + """
<div class="scene">
<p>The Tamsin Falls Curling Club has five sheets of ice, one clubhouse window steamed up with cocoa, and a bonspiel every
January that the whole town watches from behind the glass. Lars Engstrom, the club president, ran it with a stopwatch and
a megaphone.</p>
<p>During the fourth end, Lars went into the compressor room behind the far sheet to check on a noise. When he didn’t come
out, the ice-maker went in after him and found him on the floor, struck down with a forty-two-pound curling stone.</p>
<p>Five curlers were playing singles that afternoon, one on each sheet, each with a thermos at the end of the ice. Benny
spent the fifth end in the clubhouse taking down what the spectators remembered. They remembered a great deal about the
curling and almost nothing about who stood where.</p>
<p class="you">Hazel taps the glass. “Nobody could cross the ice to that door without two hundred people seeing them. Whoever
went in was already standing beside it. Tell me who was on which sheet.”</p>
</div>
<div class="question"><p>Which sheet did each curler play, and what was in each thermos? Who went into the compressor room?</p></div>
<p class="small" style="text-align:left">The curlers were <b>Ingrid Halvorsen</b>, <b>Buck Tremblay</b>, <b>Nell Garvey</b>, <b>Ozzie Marr</b>
and <b>Florence Dube</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "What the spectators saw") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>Sheets A to E run left to right as you look out of the clubhouse window. The compressor-room door is behind
<b>sheet E</b>. Only the curler on E could get to it without crossing the ice in full view.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Dr. Ashby</span></div>
<p>“There’s a puddle of <b>cider</b> on the floor inside the door, still warm. Somebody brought a thermos in with them and it
leaked.”</p></div>
</div>
<p class="small" style="text-align:left;margin-top:8pt">The five thermoses held <b>cocoa</b>, <b>coffee</b>, <b>tea</b>, <b>broth</b> and
<b>cider</b>. “Next to” means on the neighboring sheet; “left” and “right” are as seen from the clubhouse window.</p>
<h3 class="line">The spectators</h3>
<ol class="clues">
<li>The cocoa was somewhere to the left of the broth.</li>
<li>Ozzie played somewhere to the left of Florence.</li>
<li>The tea and the broth were on neighboring sheets.</li>
<li>Ozzie played two sheets to the right of Buck. <span class="aside">(“They yelled at each other across Nell the whole time.”)</span></li>
<li>Ingrid played next to the coffee.</li>
<li>Ingrid played somewhere to the left of Nell.</li>
<li>Buck played next to the tea.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Curlers", ["Ingrid", "Buck", "Nell", "Ozzie", "Florence"],
                 [("Sheet", ["Sheet A", "Sheet B", "Sheet C", "Sheet D", "Sheet E"]),
                  ("Thermos", ["Cocoa", "Coffee", "Tea", "Broth", "Cider"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Sheet</th><th>Curler</th><th>Thermos</th></tr>
<tr><td>A</td><td></td><td></td></tr><tr><td>B</td><td></td><td></td></tr><tr><td>C</td><td></td><td></td></tr>
<tr><td>D</td><td></td><td></td></tr><tr><td>E</td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
