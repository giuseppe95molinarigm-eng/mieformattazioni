from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 21, "Midnight at Town Hall"

HINTS = ("""“Look hard at Teddy’s print before you trust it. What’s wrong with the clock — and with the sign over the
door?”""",
         """“The print is a mirror image. The streak that goes to the podium and back starts on the right of the print — so
on which wall of the real hall? Then place the five guests with the four clues.”""")

SOLUTION = """
<div class="sol-head"><span class="n">21</span><span class="t">Midnight at Town Hall</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>The print is backwards.</b> The clock’s 3 is on the left and the EXIT sign reads
the wrong way: Teddy printed the negative flipped. Left and right are swapped; top and bottom are not.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>The killer’s streak.</b> Only one streak goes to the podium and comes back. It
starts on the right of the print, which is the <b>west</b> wall of the hall: the <b>punch bowl</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>Place the guests.</b> Clues 3 and 4: Monty and Vera stood next to the stage, so
at the piano and the punch bowl. Clue 2: Gwen stood next to the coat rack — at the windows or the punch bowl — so at the
<b>windows</b>. Rollo and Hattie take the stage and the coat rack. If Monty were at the punch bowl, he would be next to both the
stage and the coat rack, and so next to Rollo, against clue 1. So <b>Monty is at the piano</b>, <b>Vera at the punch bowl</b>, and
since the piano is next to the stage, Rollo is at the <b>coat rack</b> and Hattie on the <b>stage</b>.</p></div>
<p class="small"><b>The trap.</b> Read the print the right way round and the streak seems to start by the windows — at Gwen,
who was only taking a step back from a draft.</p>
<p class="small"><b>Why there is no other answer.</b> The four clues allow just one arrangement, and only one streak reaches
the podium.</p>
<div class="verdict"><p>Vera Sutcliffe killed Clement Haskell. Clement was about to read the year’s accounts at midnight,
as he did every year, and this year the accounts would have shown that the Historical Society’s roof fund — which Vera
chaired — had been paying for her new car. When the lights went down for the countdown, she crossed the dark hall in
eleven steps, struck him with the commemorative gavel and was back at the punch bowl by “Happy New Year.” She never thought
about the glow necklace around her neck.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Town Hall", "MAP", 2, "New Year’s Eve") + """
<div class="scene">
<p>At the Town Hall New Year’s party, the lights go off for the last two minutes of the year. It is a tradition nobody can
explain, from 1931, and everyone loves it: two hundred people in the dark, glow necklaces bobbing, the countdown shouted
from the stage.</p>
<p>When the lights came back on at 12:01, Clement Haskell, the town treasurer, was lying beside the podium in the middle of
the hall, struck down with the commemorative gavel he was about to bang for the new year.</p>
<p>Teddy Pruitt had set the <i>Gazette</i>’s camera on a tripod in the balcony for a two-minute exposure, hoping for a pretty
picture of the necklaces. She got one. Every glow necklace drew its own line across the dark: wherever its wearer went,
the necklace left a streak.</p>
<p>Five guests had quarreled with Mr. Haskell that night, and each was standing by a different landmark round the walls of
the hall when the lights went out. Each says they never moved.</p>
<p class="you">Teddy, white-faced, hands you a print still damp from the darkroom. “I did it in a hurry,” she says. “Somebody
walked to that podium and back.”</p>
</div>
<div class="question"><p>Where did each of the five guests stand — and who crossed the hall to the podium in the dark?</p></div>
<p class="small" style="text-align:left">The five were <b>Vera Sutcliffe</b>, of the Historical Society; <b>Monty Kerr</b>, the church
pianist; <b>Gwen Albee</b>, the treasurer’s deputy; <b>Rollo Briggs</b>, the caterer; and <b>Hattie Moon</b>, who led the countdown.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The hall and the print") + f"""
<figure style="margin:0 auto;width:80%">{town_hall_plan()}<figcaption>Benny’s plan of the main hall (north at the top)</figcaption></figure>
<figure style="margin:2pt auto 0;width:80%">{long_exposure()}<figcaption>Teddy’s print: two minutes of glow necklaces, 11:59 to 12:01</figcaption></figure>
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>The five landmarks round the walls, in order: stage, piano, windows, coat rack, punch bowl, and back to the stage. “Next to”
means the landmark on either side. The clock over the stage is an ordinary clock. The podium dot is Mr. Haskell’s necklace.</p></div>
</div>
<ol class="clues" style="margin:4pt 0 0">
<li>Monty did not stand next to Rollo.</li>
<li>Gwen stood next to the coat rack.</li>
<li>Monty stood next to the stage.</li>
<li>Vera stood next to the stage.</li>
</ol>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{simple_grid("Guest", ["Vera", "Monty", "Gwen", "Rollo", "Hattie"], "Landmark",
                                        ["Stage", "Piano", "Windows", "Coat rack", "Punch bowl"], cell="0.62in")}</div>
<div class="card wide" style="margin-top:12pt"><div class="tag"><b>Think</b><span>Reading the print</span></div>
<p style="line-height:2.2">What gives the print away: ______________________________.<br>
The streak to the podium starts on the ________ of the print = the ________ wall of the hall = the ________________.</p></div>
<table class="answer" style="margin-top:10pt"><tr><th>Landmark</th><th>Guest</th></tr>
<tr><td style="width:1.6in">Stage</td><td></td></tr><tr><td>Piano</td><td></td></tr><tr><td>Windows</td><td></td></tr>
<tr><td>Coat rack</td><td></td></tr><tr><td>Punch bowl</td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
