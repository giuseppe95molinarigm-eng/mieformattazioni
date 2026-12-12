from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 33, "From the Archives"

HINTS = ("""“A printed program says what was <i>planned</i>. A newspaper report written afterward says what <i>happened</i>. Which
of Teddy’s papers were printed after Tuesday?”""",
         """“Check every alibi against the April 24th Gazette. The ice storm moved two events — in opposite directions.”""")

SOLUTION = """
<div class="sol-head"><span class="n">33</span><span class="t">From the Archives</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>When.</b> Vernon died on the evening of Tuesday, April 22 (E1). Each suspect names an event
that night.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Plans and facts.</b> The dinner program and the basketball poster were printed weeks before
(E2, E3). Only the Gazette of Thursday, April 24 — written after the storm — reports what actually happened on Tuesday.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Suspect</th><th>Says they were at…</th><th>April 24 Gazette</th><th>Alibi</th></tr>
<tr><td style="width:auto">Ford Easton</td><td>Press dinner, Concord</td><td>postponed to the 29th — there was no dinner on Tuesday</td><td><b>false</b></td></tr>
<tr><td style="width:auto">Delbert Ruggles</td><td>basketball final</td><td>moved from Monday to Tuesday; Delbert kept the scorebook</td><td>holds</td></tr>
<tr><td style="width:auto">Petra Lomax</td><td>film premiere</td><td>opened Tuesday; Petra photographed in the line</td><td>holds</td></tr>
<tr><td style="width:auto">Lorraine Vickery</td><td>mayors’ session, Concord</td><td>she addressed it Tuesday evening</td><td>holds</td></tr></table>
<p class="small"><b>The trap.</b> The poster says the final was on Monday, so Delbert seems to be lying — but the storm moved it to Tuesday.
The program says the dinner was on Tuesday, so Ford seems to be telling the truth — but the same storm moved it a week later.</p>
<p class="small"><b>Why there is no other answer.</b> Three alibis are confirmed by reports written after the fact. Ford’s is confirmed only
by a program for a dinner that never happened.</p>
<div class="verdict"><p>Ford Easton killed Vernon Bly. When Vernon sold him the Carver Junction Courier in January, Ford said he had raised the
money himself. Vernon had since found out who had really paid — the same developer who wants the Old Mill tract — and had invited Teddy
to come and hear the whole story on Wednesday. Ford came on Tuesday instead and pushed him down his cellar stairs. He had the dinner
program in his pocket for an alibi, and never read the Gazette. “Nobody does,” he said bitterly. Teddy has the line framed.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "The Gazette office", "EVIDENCE", 3, "The last week of April") + """
<div class="scene">
<p>Vernon Bly ran the Carver Junction Courier for forty years and fought the Tamsin Falls Gazette for every one of them. In January he
sold the Courier, retired to a little house on Ridge Road and, to everyone’s astonishment, began taking Teddy Pruitt to lunch.</p>
<p>On Monday he telephoned her. “Come on Wednesday,” he said. “I have a story for you about who really bought my paper.” On Wednesday she
found him at the bottom of his cellar stairs. Dr. Ashby says he died on Tuesday evening.</p>
<p>Four people knew about the Wednesday appointment, and all four say they were somewhere else on Tuesday night. Each has a piece of paper
to prove it.</p>
<p>Teddy goes down to the Gazette’s morgue — the basement where every issue since 1887 is filed, and every clipping is indexed by name — and
comes back with an armful of folders and a smudge of ink on her nose.</p>
<p class="you">“Three of these alibis are true and one isn’t,” says Hazel. “The one who’s lying about Tuesday night is the one who was on
Ridge Road.”</p>
</div>
<div class="question"><p>Whose alibi for Tuesday, April 22, is false — and what in the archive proves it?</p></div>
<p class="small" style="text-align:left">The four: <b>Ford Easton</b>, the Courier’s new owner; <b>Delbert Ruggles</b>, its old typesetter; <b>Petra
Lomax</b>, Vernon’s former assistant editor; and <b>Mayor Lorraine Vickery</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The morgue") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Dr. Ashby · Benny</span></div>
<p>Died Tuesday evening, April 22. Tuesday’s mail opened on the hall table; Wednesday’s still in the box.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Ford Easton’s alibi</span></div>
<p>A printed program, dated March 30: “New England Press Association Spring Dinner — <b>Tuesday, April 22</b>, Concord. Speaker: Mr. Ford
Easton.” “I gave the speech and drove home at midnight.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Delbert Ruggles’s alibi</span></div>
<p>A poster from the school hall: “County Final — <b>Monday, April 21</b>, 7 p.m.” Delbert: “I kept the book at the final on Tuesday.”</p></div>
<div class="card"><div class="tag"><b>E4</b><span>Petra and the mayor</span></div>
<p>Petra: “I was at the premiere in Carver Junction, Tuesday night.” The mayor: “I was in Concord, at the mayors’ spring session.”</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>Tamsin Falls Gazette · Thursday, April 24 · clippings</span></div>
<p class="typed">ICE STORM SHUFFLES THE WEEK. Monday’s county final was put off by the ice and played Tuesday night instead. Falls won
61–58. Scorebook kept, as ever, by Delbert Ruggles.<br>
— The New England Press Association dinner, set for Tuesday in Concord, was postponed by the storm and will be held next Tuesday,
the 29th.<br>
— Long lines Tuesday night at the Carver Junction Cinema premiere (photo: Petra Lomax, center, with umbrella).<br>
— Mayor Vickery addressed the State Mayors’ spring session in Concord on Tuesday evening.</p></div>
<div class="card wide"><div class="tag"><b>E6</b><span>Also in the folder marked VICKERY, L. — travel</span></div>
<p class="typed">Gazette, last November 6: Mayor Vickery is home from the State Mayors’ Convention in Portland, Maine, where she spent
Oct. 27 through Nov. 1 and chaired the panel on rural roads.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Evidence worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Suspect</th><th>Says they were…</th><th>Their paper says…</th><th>Printed before or after Tuesday?</th><th>The April 24 Gazette says…</th><th>Alibi holds?</th></tr>
<tr><td style="height:0.7in;width:1in">Ford</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.7in">Delbert</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.7in">Petra</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.7in">Lorraine</td><td></td><td></td><td></td><td></td><td></td></tr></table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:2in"></div>
<div class="notes-label">The false alibi — the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
