from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 15, "Shanty Town"

HINTS = ("""“Shade every square each window can see. Remember: you can see across thin ice, you just can’t walk on it.”""",
         """“Test one suspect at a time. If they are the killer, everyone else told the truth — so every window but their own
was watching. Can they get from their door to the stovepipe?”""")

SOLUTION = """
<div class="sol-head"><span class="n">15</span><span class="t">Shanty Town</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Shade the windows.</b> No. 1 sees B1–C1. No. 2 sees the whole of column D below
it: D2, D3, D4, D5. No. 3 and No. 6 both see F3–F4. No. 5 sees B5–E5 (across the thin ice at C5). No. 4 has no window.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Look at the stovepipe square, D3.</b> Its neighbors are D2, D4 (both in No. 2’s
view), C3 (No. 4 itself) and E3 (thin ice). So nobody could reach the stovepipe without crossing Norma Kowal’s window.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Test each suspect.</b> If Gil, Roscoe, Avery or Junie were the killer, Norma would be
innocent and telling the truth — and she saw no one. So none of them can have done it. If <b>Norma</b> is the killer, her own window
doesn’t count: she steps out of her door to E1, walks E1 → E2 → D2 → D3, and every one of those squares is hidden from every
other window.</p></div>
<p class="small"><b>The trap.</b> Roscoe’s door opens onto E2, a step from the stovepipe, and he looks like the obvious suspect.
But the only way in passes through D2, right under Norma’s window. Either Norma saw him, or he wasn’t there.</p>
<p class="small"><b>Why there is no other answer.</b> Gil and Avery are boxed in by thin ice and by Nos. 1 and 5. Junie’s door
opens straight into the view of No. 3. Roscoe needs D2. Only Norma can reach D3 unseen — and only by lying.</p>
<div class="verdict"><p>Norma Kowal killed Otto Lindgren. For eleven winters Otto had won the Pike Pond derby with a pike
everybody knew he bought frozen in Carver Junction; this year Norma had caught the real thing, a thirty-one-pounder, and Otto
told the judges she had bought <i>hers</i>. At ten o’clock she pushed a burlap feed sack down his stovepipe and went back to
her window to watch the ice. Her pike still hangs over the bait shop counter, with no name on it.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Pike Pond", "MAP", 2, "Derby Saturday, mid-December") + """
<div class="scene">
<p>Once the ice on Pike Pond is eight inches thick, a little town of fishing shanties appears on it overnight: plywood huts
with stovepipes, folding chairs and a hole in the floor. On Derby Saturday they are full from dawn to noon, and so is the
bait shop.</p>
<p>Otto Lindgren never came in for the noon weigh-in. They found him in shanty No. 4, slumped over his hole in the ice, the
stove still burning. Somebody had pushed a burlap feed sack down his stovepipe from outside, and the shanty had filled with
smoke and fumes while he dozed.</p>
<p>Five other shanties were occupied all morning, and all five fishermen had reasons to dislike Otto. Each says the same
thing: “I sat at my window all morning and never saw a soul on the ice.” There are no tracks to read: the wind swept the
ice clean by eleven.</p>
<p class="you">Hazel hands you Benny’s sketch of the pond. “Whoever stuffed that pipe walked out and walked back,” she says.
“Four of them are telling the truth about their windows. One is lying. The ice will tell you which.”</p>
</div>
<div class="question"><p>Which fisherman could have reached No. 4’s stovepipe without being seen — and by what route?</p></div>
<p class="small" style="text-align:left">The fishermen were <b>Gil Ferris</b> (No. 1), <b>Norma Kowal</b> (No. 2), <b>Roscoe Tibbs</b>
(No. 3), <b>Avery Shaw</b> (No. 5) and <b>Junie Bell</b> (No. 6).</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Benny’s sketch") + f"""
<figure style="margin-top:0">{ice_grid()}<figcaption>Pike Pond on Derby Saturday · each square is about twenty paces</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Benny’s note on the shanties</span></div>
<p>Each shanty has one door and one window (No. 4 has none). From a window you can see every square straight out from it,
as far as the edge of the derby area or the next shanty. Thin-ice flags don’t block the view, but nobody would step on one.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>The derby rules</span></div>
<p>You walk on the ice square to square — no diagonals between the flags. The derby area is the grid; outside it is open
water.</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Dr. Ashby</span></div>
<p>“The pipe was blocked around ten. Getting the sack down it takes a minute, standing right behind the shanty on D3.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<p class="small" style="text-align:left;margin-top:2pt">Shade the squares each window can see. Then trace a route from a door to D3.</p>
<figure style="margin-top:0">{ice_grid()}</figure>
<table class="answer" style="margin-top:8pt"><tr><th>If the killer is…</th><th>Door opens onto</th><th>Route to D3 unseen by the other windows?</th></tr>
<tr><td style="width:1.6in">Gil (No. 1)</td><td style="width:1.2in"></td><td></td></tr>
<tr><td>Norma (No. 2)</td><td></td><td></td></tr><tr><td>Roscoe (No. 3)</td><td></td><td></td></tr>
<tr><td>Avery (No. 5)</td><td></td><td></td></tr><tr><td>Junie (No. 6)</td><td></td><td></td></tr></table>
<div class="notes-label">The killer — and the route</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
