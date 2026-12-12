from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 26, "The Garden Club Map"

HINTS = ("""“First the plant: which entry in Dr. Ashby’s table matches Mrs. Bellamy’s symptoms exactly — nothing missing,
nothing extra? Then find it on the map.”""",
         """“Sybil’s garden faces Cordelia’s. Only one pair of unnamed plots face each other. Then try Cordelia on each side of
the lane and see where Ethel can go.”""")

SOLUTION = """
<div class="sol-head"><span class="n">26</span><span class="t">The Garden Club Map</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The plant.</b> Mrs. Bellamy had nausea and a slow, uneven heartbeat, and nothing
else: no yellow halos (so not foxglove), no tingling lips (not monkshood or delphinium). Only <b>lily of the valley</b> matches
exactly.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The garden.</b> Lily of the valley grows in one bed in Tamsin Falls: <b>plot 6</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Whose plot?</b> Clue 3: Sybil faces Cordelia. The facing pairs are 1–5, 2–6, 3–7
and 4–8, and only 1–5 are both unnamed: Sybil and Cordelia are on plots 1 and 5. Clue 1: Ethel is east of Cordelia on her side.
If Cordelia were on 5, Ethel would be on 6 or 8, leaving plot 3 alone on the north side for Viola or Nettie — but clue 2 needs them
on the same side. So <b>Cordelia is on 1</b>, Sybil on 5 and Ethel on 3. Viola and Nettie share 6 and 8, Viola to the east: <b>Nettie
on 6</b>, Viola on 8.</p></div>
<p class="small"><b>The trap.</b> Mabel’s garden is famous for being the most dangerous in the county, and foxglove — the plant
everyone thinks of — grows in three gardens on the lane. But Mrs. Bellamy saw no halos. The poison was lily of the valley.</p>
<p class="small"><b>Why there is no other answer.</b> One plant matches the symptoms, one plot grows it, and the three clues allow just
one way to fill the plots.</p>
<div class="verdict"><p>Nettie Rourke killed Hortense Bellamy. Hortense had judged the Garden Club’s Best Bed ribbon for fourteen
years and had never once looked twice at Nettie’s shady corner of ferns. This spring she announced that the club would
plant a parking lot of a garden — gravel and geraniums — on the strip beside Nettie’s, and that the ferns would have to go. Nettie
brought a jam jar of water from her lily-of-the-valley bed to the April meeting and emptied it into the president’s teapot.
Mabel, reading the report, said only: “Amateurs always forget the halos.”</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Sugaring Season · Mud &amp; Maple", "The Bellamy house", "MAP", 3, "The first Tuesday in April") + """
<div class="scene">
<p>The Tamsin Falls Garden Club meets on the first Tuesday of every month in the front parlor of its president, Hortense Bellamy,
who serves Earl Grey, oatmeal cookies and opinions in that order. In April the members bring their seed catalogs and their
grievances.</p>
<p>By nine o’clock that night Hortense was very sick. By morning she was dead. Dr. Ashby found that someone had put water from a
vase of lily of the valley — or something like it — into the teapot. Only Hortense drank tea; the others had coffee.</p>
<p>“Every bed in this town is on the club’s map,” says Mabel, who is on the committee and drew it. “Every plant, every garden. We
did it for the summer tour.” Five members were in the parlor that night, and none of them will say which garden is theirs:
Lieutenant Kessler told them not to say anything without a lawyer.</p>
<p class="you">“Then the map will have to say it for them,” says Hazel, unfolding it on the parlor table. Mabel’s own name is
on it, in large letters. “Yes, dear,” says Mabel. “I grow foxglove. Half the lane does.”</p>
</div>
<div class="question"><p>Which plant poisoned Hortense Bellamy, in which plot does it grow, and which member’s garden is it?
Give every member’s plot.</p></div>
<p class="small" style="text-align:left">The five members in the parlor were <b>Cordelia Weems</b>, <b>Ethel Brodsky</b>, <b>Sybil Hargrove</b>,
<b>Viola Dunbar</b> and <b>Nettie Rourke</b>. Each has one of the unnamed plots on the map.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The map and the doctor") + f"""
<figure style="margin-top:0">{garden_club_map()}<figcaption>The Garden Club’s tour map of Bellwether Lane · plot 1 faces plot 5, 2 faces 6, and so on</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Dr. Ashby · symptoms and plants</span></div>
<p>Mrs. Bellamy: <b>nausea</b> within the hour, then a <b>slow, uneven heartbeat</b>. Nothing else — I asked about her eyesight
and her lips particularly.</p>
<table class="ledger"><tr><th>Plant</th><th>What it does</th></tr>
<tr><td>Foxglove</td><td>nausea · slow, uneven heartbeat · yellow halos around lights</td></tr>
<tr><td>Monkshood</td><td>tingling, numb lips · racing heart</td></tr>
<tr><td>Lily of the valley</td><td>nausea · slow, uneven heartbeat</td></tr>
<tr><td>Daffodil bulbs</td><td>nausea · vomiting</td></tr>
<tr><td>Delphinium</td><td>tingling lips · nausea</td></tr>
<tr><td>Rhubarb leaves</td><td>burning mouth</td></tr>
<tr><td>Bleeding heart</td><td>trembling</td></tr></table></div>
</div>
<ol class="clues" style="margin:4pt 0 0">
<li>Ethel’s garden is on the same side of the lane as Cordelia’s, somewhere to the east of it.</li>
<li>Viola’s garden is on the same side of the lane as Nettie’s, somewhere to the east of it.</li>
<li>Sybil’s garden faces Cordelia’s across the lane.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{simple_grid("Member", ["Cordelia", "Ethel", "Sybil", "Viola", "Nettie"], "Plot",
                                        ["Plot 1", "Plot 3", "Plot 5", "Plot 6", "Plot 8"], cell="0.62in")}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Plant</th><th>Matches the symptoms?</th><th>Grows in plot(s)</th></tr>
<tr><td style="width:1.6in">Foxglove</td><td></td><td></td></tr><tr><td>Monkshood</td><td></td><td></td></tr>
<tr><td>Lily of the valley</td><td></td><td></td></tr><tr><td>Delphinium</td><td></td><td></td></tr><tr><td>Others</td><td></td><td></td></tr></table>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:1.2in"></div>
<div class="notes-label">The plant, the plot — and the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
