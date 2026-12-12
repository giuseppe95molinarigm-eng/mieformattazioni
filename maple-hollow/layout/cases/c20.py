from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 20, "Carolers at the Door"

HINTS = ("""“You can only be sure a caroler was there when you can hear their solo. Mark each caroler’s solos, then look
at the stretches in between.”""",
         """“A long gap isn’t enough. Mr. Voss was on the telephone until 7:55 — nobody could kill him before then. Who could
reach Hemlock Lane after 7:55, spend six minutes inside, and still be back for their next solo?”""")

SOLUTION = """
<div class="sol-head"><span class="n">20</span><span class="t">Carolers at the Door</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The window.</b> Mr. Voss was on the phone until 7:55 (E3) and found dead at 8:40.
The killer was inside his house for at least 6 minutes in between.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>When is each caroler pinned down?</b> At the Voss doorstep (7:30–7:32), at each of
their solos (the whole stop, arrival + 6 minutes), and at the church at 8:45.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Test every gap.</b> Leave the group, walk to Hemlock Lane, wait if need be until
7:55, spend 6 minutes, walk to the next solo.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Caroler</th><th>Best gap</th><th>Could they do it?</th></tr>
<tr><td style="width:auto">Gloria</td><td>Pruitt 7:44 → Whitcomb 7:58</td><td>No: 14 minutes; the trip needs 6 + 6 + 12 = 24</td></tr>
<tr><td style="width:auto">Wilbur</td><td>doorstep 7:32 → Abernathy 7:48</td><td>No: Mr. Voss is on the phone until 7:55</td></tr>
<tr><td style="width:auto">Henny</td><td>doorstep 7:32 → Kearns 8:08</td><td>No: start 7:55, done 8:01, 10 min walk = 8:11, too late</td></tr>
<tr><td style="width:auto">Lucy</td><td>Abernathy 7:54 → Ostrowski 8:18</td><td><b>Yes</b>: Hemlock Lane 8:03, inside to 8:09, Ostrowski 8:17</td></tr>
<tr><td style="width:auto">Jonah</td><td>doorstep 7:32 → Abernathy 7:48</td><td>No: Mr. Voss is on the phone until 7:55</td></tr></table>
<p class="small"><b>The trap.</b> Henny has the fewest solos and a gap of thirty-six minutes, longer than anyone’s. But for
twenty-three of those minutes Mr. Voss was alive and talking to his sister in Vermont.</p>
<p class="small"><b>Why there is no other answer.</b> Every other gap is either too short for the walk there and back, or ends
before Mr. Voss put the phone down. Only Lucy’s gap fits after 7:55.</p>
<div class="verdict"><p>Lucy Amsel killed Harold Voss. For forty years he had owned the land under her flower shop and for
forty years he had raised the rent at Christmas; this year’s letter said she had until New Year’s to go. After her solo at
the Abernathys’ she slipped away from the back of the group, walked into his kitchen without knocking and struck him with
the brass bell from his own front hall. She was back in time to sing the second verse of “Good King Wenceslas” at the
Ostrowskis’. Mrs. Fenwick says she has never sung better.</p></div>
</div>"""

TAPE = [("Pruitt house", "7:38", "Gloria · Lucy", 6), ("Abernathy house", "7:48", "Lucy · Jonah · Wilbur", 9),
        ("Whitcomb house", "7:58", "Wilbur · Gloria", 12), ("Kearns house", "8:08", "Henny · Jonah · Wilbur", 10),
        ("Ostrowski house", "8:18", "Wilbur · Gloria · Lucy", 8), ("Thorne house", "8:28", "Henny · Wilbur · Jonah", 7)]


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Hemlock Lane", "ALIBI", 2, "Christmas Eve") + """
<div class="scene">
<p>On Christmas Eve the First Congregational choir goes door to door with lanterns, and Mrs. Fenwick, the choir director, tapes
every note on a cassette recorder in her coat pocket so she can tell them afterward exactly where they went flat.</p>
<p>Their first stop, as always, was Harold Voss on Hemlock Lane. As always, he opened the door, said “No,” and shut it. The
whole choir was on his doorstep at the time, and Teddy Pruitt has a photograph to prove it.</p>
<p>At 8:40 his daughter arrived with a pie and found him on his kitchen floor, struck down with the heavy brass bell from his
own front hall.</p>
<p>Five carolers had reason to hate him. Each says they never left the group. The choir walked and sang in a tight bunch
in the dark, with scarves over their faces; nobody can say for certain who was beside them at any moment.</p>
<p class="you">Mrs. Fenwick rewinds the tape. “I can’t pick one voice out of the chorus,” she says. “But I know every one of my
soloists. If you hear the solo, the singer was there.”</p>
</div>
<div class="question"><p>Which caroler could have left the group, killed Harold Voss and come back in time for their next solo?</p></div>
<p class="small" style="text-align:left">The carolers were <b>Gloria Bain</b>, <b>Wilbur Sykes</b>, <b>Henny Lacroix</b>, <b>Lucy Amsel</b>,
the florist, and <b>Jonah Ferrell</b>. Mrs. Fenwick and Teddy, who walked with them, are not suspects.</p>
""", P, f"Case {N}", (N, "story"))

    rows = "".join(f"<tr><td>{h}</td><td>{a}</td><td>{s}</td><td>{d} min</td></tr>" for h, a, s, d in TAPE)
    page(cont_header(N, TITLE, "The tape") + f"""
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Mrs. Fenwick’s tape · times from each household</span></div>
<table class="ledger"><tr><th>Stop</th><th>Arrived</th><th>Solos on the tape</th><th>Walk to the Voss house</th></tr>
<tr><td>Voss house</td><td>7:30</td><td>doorstep only, 7:30–7:32 — all five present (photo)</td><td>—</td></tr>
{rows}
<tr><td>Church hall</td><td>8:45</td><td>cocoa — all five present</td><td>9 min</td></tr></table></div>
<div class="card"><div class="tag"><b>E2</b><span>Mrs. Fenwick</span></div>
<p>“We sing two carols at every house: six minutes from the moment we arrive. A solo can come anywhere in them, so a
soloist was there the whole six minutes.”</p></div>
<div class="card"><div class="tag"><b>E3</b><span>Telephone exchange log</span></div>
<p>Call from Harold Voss’s home phone to his sister in Vermont: <b>7:40 to 7:55</b>. She confirms it was Harold, “complaining
about carolers.”</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Dr. Ashby and Benny</span></div>
<p>The killer was inside the Voss house for <b>at least 6 minutes</b>: the kitchen was searched, and the bell was wiped and put
back on its hook. The walking times in E1 are the quickest ways through the back yards, in the snow.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Alibi worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Voss", "Gloria", "Wilbur", "Henny", "Lucy", "Jonah"], start="7:30", end="8:50", row_h=42, label_every=10)}</figure>
<p class="small" style="text-align:left">Shade each caroler’s solo stops (arrival + 6 minutes). Mark Mr. Voss’s phone call on the top row.</p>
<table class="answer" style="margin-top:6pt"><tr><th>Caroler</th><th>Longest gap</th><th>Walk there + 6 min + walk back</th><th>Fits after 7:55?</th></tr>
<tr><td style="width:1.1in">Gloria</td><td></td><td></td><td></td></tr><tr><td>Wilbur</td><td></td><td></td><td></td></tr>
<tr><td>Henny</td><td></td><td></td><td></td></tr><tr><td>Lucy</td><td></td><td></td><td></td></tr><tr><td>Jonah</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
