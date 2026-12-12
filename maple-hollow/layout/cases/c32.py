from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 32, "The Golden Egg"

HINTS = ("""“Turn every leg into yards: one minute is fifty yards. Then find every route on the map that is exactly that
long.”""",
         """“A hunter who could have gone another way doesn’t have to have passed the bench. Look for the one leg where the only
route of the right length runs between the Bandstand and the Memorial.”""")

SOLUTION = """
<div class="sol-head"><span class="n">32</span><span class="t">The Golden Egg</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Minutes into yards.</b> At the marshals’ pace, each minute is 50 yards. Find every
route on the roped paths of exactly that length.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Hunter</th><th>Leg</th><th>Yards</th><th>Routes of that length</th></tr>
<tr><td style="width:auto">Ada</td><td>Church → Kettle</td><td>300</td><td>Church–Kettle</td></tr>
<tr><td></td><td>Kettle → Town Hall</td><td>250</td><td>Kettle–Memorial–Town Hall</td></tr>
<tr><td style="width:auto">Barton</td><td>Library → Town Hall</td><td>200</td><td>Library–Town Hall</td></tr>
<tr><td></td><td>Town Hall → Kettle</td><td>250</td><td>Town Hall–Memorial–Kettle</td></tr>
<tr><td style="width:auto">Coral</td><td>Church → Bandstand</td><td>200</td><td>Church–Bandstand</td></tr>
<tr><td></td><td>Bandstand → Kettle</td><td>200</td><td>Bandstand–Kettle</td></tr>
<tr><td style="width:auto">Dewey</td><td>Library → Memorial</td><td>250</td><td><b>Library–Bandstand–Memorial</b></td></tr>
<tr><td></td><td>Memorial → Elm</td><td>250</td><td>Memorial–Kettle–Elm</td></tr></table>
<div class="step"><span class="s">Step 2</span><p><b>The bench.</b> Only one leg in the whole hunt fits a route along the Bandstand–Memorial path:
Dewey’s walk from the Library to the Memorial. Every other leg has exactly one route, and none of them uses that path.</p></div>
<p class="small"><b>The traps.</b> Coral was stamped at the Bandstand, at one end of the bench path — but she left it straight for the
Kettle. Ada and Barton both passed the Memorial at the other end, but on the Kettle and Town Hall paths.</p>
<p class="small"><b>Why there is no other answer.</b> The times fix every route, and only Dewey’s passes the golden egg.</p>
<div class="verdict"><p>Dewey Pratt took the golden egg. It was a gilded silver egg made in 1911 for the first Vickery Easter hunt,
lent to the charity hunt by the mayor’s family, and Dewey — who restores old silver for a living — knew exactly what it was worth.
He slipped it into his jacket as he strolled past the bench, and dropped a gold-foil chocolate egg in its place. It was found in his
mailbox two days later, wrapped in the Gazette, with a note that said only “April Fools?”</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "The Green", "MAP", 3, "Easter Saturday") + """
<div class="scene">
<p>The children’s egg hunt on the Green is over by ten. Then come the grown-ups: a charity hunt in which teams of one race along the
roped paths from station to station, collecting a stamp from a marshal at each, while the town cheers and Gus sells coffee from a
cart.</p>
<p>This year the grand prize was the Vickery Golden Egg — a gilded silver egg from 1911, lent by the mayor’s family — set on the bench
halfway along the path between the Bandstand and the War Memorial, for the winner to collect at the finish. When the winner went for
it, the egg on the bench was chocolate wrapped in gold foil.</p>
<p>The marshal at the Memorial swears she saw the real egg glinting at a few minutes to ten, before the first heat set off. Four
hunters ran that heat, and no one else set foot on the paths until it was over: the beds are roped off and full of tulips, and nobody
cut across.</p>
<p class="you">“Nobody saw who took it,” says Hazel, “but everybody was timed. Teddy has the stamp cards.”</p>
</div>
<div class="question"><p>Which route did each hunter take on each leg — and who walked past the bench and took the golden egg?</p></div>
<p class="small" style="text-align:left">The first heat: <b>Ada Kimball</b>, <b>Barton Shaw</b>, <b>Coral Delacroix</b> and <b>Dewey Pratt</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The paths and the stamp cards") + f"""
<figure style="margin-top:0">{green_paths()}<figcaption>The roped paths of the Green · lengths in yards · not to scale</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Stamp cards · each stamp is timed by the marshal at that station</span></div>
<table class="ledger"><tr><th>Hunter</th><th>Start</th><th>Second stamp</th><th>Third stamp</th></tr>
<tr><td>Ada Kimball</td><td>Church 10:00</td><td>Kettle 10:06</td><td>Town Hall 10:11</td></tr>
<tr><td>Barton Shaw</td><td>Library 10:00</td><td>Town Hall 10:04</td><td>Kettle 10:09</td></tr>
<tr><td>Coral Delacroix</td><td>Church 10:00</td><td>Bandstand 10:04</td><td>Kettle 10:08</td></tr>
<tr><td>Dewey Pratt</td><td>Library 10:00</td><td>Memorial 10:05</td><td>Elm 10:10</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>The marshals</span></div>
<p>“Every hunter walks at the same pace — those are the rules, and we time it: <b>one minute for every fifty yards</b>, no faster, no
slower. Nobody stopped between stations.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Benny’s note</span></div>
<p>Paths only — the beds are roped. A hunter can take any route between two stations, but the time must match its length
exactly. Swapping the eggs takes no time at all.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Hunter</th><th>Leg</th><th>Minutes</th><th>Yards</th><th>Route(s) of exactly that length</th><th>Past the bench?</th></tr>
<tr><td style="width:0.9in;height:0.48in">Ada</td><td>Church → Kettle</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in"></td><td>Kettle → Town Hall</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in">Barton</td><td>Library → Town Hall</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in"></td><td>Town Hall → Kettle</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in">Coral</td><td>Church → Bandstand</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in"></td><td>Bandstand → Kettle</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in">Dewey</td><td>Library → Memorial</td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.48in"></td><td>Memorial → Elm</td><td></td><td></td><td></td><td></td></tr></table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.6in"></div>
<div class="notes-label">The thief</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
