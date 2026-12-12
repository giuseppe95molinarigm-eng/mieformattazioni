from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 13, "First Snow"

HINTS = ("""“Snow is a clock. Prints made while it was still falling are softened; prints made after it stopped are crisp.
When did Mr. Rook walk onto the Green?”""",
         """“Two trails reach the bandstand. Only one of them could have been made while Mr. Rook was standing there. Then
match that trail to a pair of boots — the tread alone won’t do it.”""")

SOLUTION = """
<div class="sol-head"><span class="n">13</span><span class="t">First Snow</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Read the snow.</b> The snow fell from 9:00 to 10:00 (E1). Softened prints were
made while it fell; crisp prints were made after 10:00. Mr. Rook’s own trail V is crisp, so he reached the bandstand after
10:00. Whoever killed him was there after 10:00 too, and left crisp prints.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Which trails reach the bandstand?</b> Only C and D (E2). C is softened: it was
made before 10:00, before Mr. Rook arrived. D is crisp, and it goes to the steps and away again.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Whose boots made D?</b> D is a lug sole, size 9. Two suspects wear lug soles,
but Hector’s are size 12 (trail C). Only <b>Fitz Durand</b> wears lug soles in size 9.</p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Trail</th><th>Tread · size</th><th>Made</th><th>Bandstand?</th><th>Owner</th></tr>
<tr><td>A</td><td>chevron · 8</td><td>9–10</td><td>no</td><td style="width:auto">Mae</td></tr>
<tr><td>B</td><td>waffle · 11</td><td>after 10</td><td>no</td><td style="width:auto">Lyman</td></tr>
<tr><td>C</td><td>lug · 12</td><td>9–10</td><td>yes</td><td style="width:auto">Hector</td></tr>
<tr><td>D</td><td>lug · 9</td><td>after 10</td><td>yes</td><td style="width:auto">Fitz</td></tr>
<tr><td>E</td><td>smooth · 7</td><td>after 10</td><td>no — 15 ft away</td><td style="width:auto">Abigail</td></tr></table>
<p class="small"><b>The trap.</b> Hector’s trail goes right up the bandstand steps, and he wears lug soles. But his prints are
softened: he left the cocoa at 9:30, half an hour before Mr. Rook set foot on the Green.</p>
<p class="small"><b>Why there is no other answer.</b> Every trail matches exactly one pair of boots. A, B and E never touch the
bandstand; C was made before the victim arrived. Only D remains, and only Fitz could have made it.</p>
<div class="verdict"><p>Fitz Durand killed Desmond Rook. Desmond had written “condemned” on the town’s only hardware store —
Fitz’s — over a cracked chimney. Fitz asked to meet him at the bandstand to talk it over, lost his temper, and pushed him down
the icy steps. He walked home by Mill Road, sure that the snow would cover his tracks. It had stopped an hour before.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "The Green", "MAP", 2, "The first Friday in December") + """
<div class="scene">
<p>The first snow of the winter came down on Tamsin Falls like a held breath: one quiet hour, then nothing. By morning
the Green was a clean white page — except for the footprints, and except for Desmond Rook, the town building inspector,
lying at the foot of the bandstand steps.</p>
<p>Gus found him at 6:30 on his way to open the Copper Kettle. Dr. Ashby says Mr. Rook died from a fall down the icy steps,
some time between 10:30 and midnight, and that the bruises on his chest say he did not fall alone.</p>
<p>Benny got to the Green before anyone could spoil it. He photographed every trail, measured every print, and then went
around town and looked at the boots of everyone Mr. Rook had crossed this year. Five people had a reason to want him gone,
and every one of them admits to crossing the Green last night. Nobody else did.</p>
<p class="you">Hazel stamps her feet on the Town Hall steps. “The snow did half our work for us,” she says. “It fell, and then it
stopped, and it remembers who walked on it and when. You do the other half.”</p>
</div>
<div class="question"><p>Which trail belongs to the killer — and whose boots made it?</p></div>
<p class="small" style="text-align:left">The five are <b>Abigail Thorne</b>, the church organist; <b>Hector Lindqvist</b>, Mr. Rook’s
neighbor; <b>Mae Ostrowski</b>, who runs the yarn shop; <b>Fitz Durand</b>, of Durand Hardware; and <b>Lyman Pratt</b>, a builder.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Benny’s survey") + f"""
<figure style="margin-top:0">{snowy_green()}<figcaption>The Green at dawn, from Benny’s photographs (not to scale)</figcaption></figure>
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Mabel’s weather log</span></div>
<p>Snow began <b>9:00 p.m.</b>, stopped <b>10:00 p.m.</b> sharp. Clear and still after. “Prints made while it fell are softened and
half-filled. Prints made after ten are crisp to the edges.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s note on the trails</span></div>
<p>Six trails, each made by one person. Only C, D and V reach the bandstand steps. E passes 15 feet away. Trails cross, but nobody stepped in anybody else’s prints.</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span>Benny’s print casts</span></div>
<p>A: chevron sole, size 8 · B: waffle sole, size 11 · C: lug sole, size 12 · D: lug sole, size 9 · E: smooth sole, size 7</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>The suspects’ boots, looked at by Benny</span></div>
<p>Abigail: smooth-soled galoshes, size 7 · Hector: lug-soled work boots, size 12 · Mae: chevron-soled duck boots, size 8 ·
Fitz: lug-soled hunting boots, size 9 · Lyman: waffle-soled boots, size 11. Nobody owns a second pair.</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>Hector Lindqvist</span></div>
<p>“All right, yes, I went up to the bandstand. Desmond asked me to leave him a thermos of cocoa there for his walk home. I
left it at half past nine and went straight back to bed.” The thermos was found on the top step, full and cold.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>Trail</th><th>Tread &amp; size</th><th>Crisp or softened?</th>
<th>Made when?</th><th>Reaches bandstand?</th><th>Whose boots?</th></tr>
<tr><td style="width:0.6in;height:0.5in">A</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.5in">B</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.5in">C</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.5in">D</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.5in">E</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.5in">V</td><td></td><td></td><td></td><td></td><td>Desmond Rook</td></tr></table>
<div class="card wide" style="margin-top:12pt"><div class="tag"><b>Think</b><span>When was Mr. Rook at the bandstand?</span></div>
<p style="line-height:2.2">His trail is ____________, so he arrived ____________ 10:00. The killer’s trail must be ____________.</p></div>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:2.2in"></div>
<div class="notes-label">The killer’s trail — and the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
