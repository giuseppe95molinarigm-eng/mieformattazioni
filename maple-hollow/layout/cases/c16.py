from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 16, "All Is Calm"

HINTS = ("""“Clues 2 and 4 make a chain of three scenes in a row: the Innkeeper, then Rufus, then Ivy. Who can the Innkeeper
be?”""",
         """“The killer had to be off stage during Scene 2 and wearing something that sheds straw. Solve the grid first; the
answer falls out at the end.”""")

SOLUTION = """
<div class="sol-head"><span class="n">16</span><span class="t">All Is Calm</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>Two chains.</b> Clues 2 and 4: the Innkeeper, Rufus and Ivy entered in three
scenes in a row. Clue 1: Dorothea and Clementine entered in two scenes in a row.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Who is the Innkeeper?</b> Not Rufus or Ivy. Not Dorothea: Clementine follows her
directly, but Rufus would have to. If it were Clementine, the order would be Dorothea, Clementine, Rufus, Ivy with Barnaby at one
end; then clue 3 puts Barnaby fifth and Ivy is the Shepherd, and clue 5 fails (Donkey and Wise Man would have to be among scenes 1,
3 and 5). So <b>Barnaby is the Innkeeper</b>.</p></div>
<div class="step"><span class="s">Step 3</span><p><b>The order.</b> Barnaby–Rufus–Ivy and Dorothea–Clementine. Clue 3 says someone
entered right before Barnaby, so he can’t be first: the order is <b>Dorothea 1, Clementine 2, Barnaby 3, Rufus 4, Ivy 5</b>,
and Clementine is the Shepherd.</p></div>
<div class="step"><span class="s">Step 4</span><p><b>The last costumes.</b> Dorothea, Rufus and Ivy wear the Angel, Donkey and Wise
Man. Clue 5 needs the Donkey right before the Wise Man: <b>Rufus is the Donkey</b>, Ivy the Wise Man, Dorothea the Angel.</p></div>
<div class="step"><span class="s">Step 5</span><p><b>The killer.</b> The rope was untied during Scene 2, so the killer had not yet
entered: Barnaby, Rufus or Ivy. The straw on the ladder came from the Donkey or the Shepherd. Only <b>Rufus</b> is both.</p></div>
<p class="small"><b>Why there is no other answer.</b> The five clues allow only one arrangement. Clementine sheds straw too,
but she was on stage, in full view, from Scene 2 on.</p>
<div class="verdict"><p>Rufus Gage killed Lionel Ashcroft. For thirty Christmases Lionel had narrated the pageant and for
thirty Christmases he had cast Rufus as the back end of something. This year he had put Rufus in the whole donkey and told him
it was a promotion. While the angel sang in Scene 2, Rufus climbed the ladder in his hooves and untied the sandbag over the
narrator’s lectern. The show went on. Everyone agreed it was the best donkey in years.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "First Congregational Church", "GRID", 2, "The Sunday before Christmas") + """
<div class="scene">
<p>The Tamsin Falls Christmas Pageant has had the same script since 1961, the same manger since 1974 and the same narrator,
Lionel Ashcroft, for thirty years. Lionel read every line from a lectern at the side of the stage in a voice like warm
molasses, and he decided who played what. Nobody ever argued — out loud.</p>
<p>This year, in the hush after Scene 5, a sandbag fell from the fly gallery and struck Lionel at his lectern. Dr. Ashby,
who was playing a sheep in the front row with his grandchildren, reached him first. It was too late.</p>
<p>Benny climbed the ladder in the wings. The rope that held the sandbag had been untied from its cleat and tied again with a
slipknot that would give way within a few scenes. There was fresh straw on the rungs. The old caretaker swears the rope was
tight before the show and that he watched the ladder from the start of Scene 3 to the end.</p>
<p class="you">Hazel looks over the cast, still in costume, still in a daze. “Five actors,” she says. “Five costumes, five
entrances. The director’s clipboard will tell you the rest.”</p>
</div>
<div class="question"><p>Who untied the sandbag rope? Give each actor’s costume and the scene they entered in.</p></div>
<p class="small" style="text-align:left">The five actors were <b>Dorothea Quill</b>, <b>Rufus Gage</b>, <b>Clementine Oduya</b>,
<b>Barnaby Tate</b> and <b>Ivy Lund</b>.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The director’s clipboard") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>The director</span></div>
<p>“Five scenes, and one actor makes an entrance in each. Once you’re on, you stay on, to the very end. I’d have seen anyone
slip off — so would two hundred parents.”</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Benny’s note</span></div>
<p>The slipknot was tied during <b>Scene 2</b> — the caretaker watched the ladder from Scene 3 on. Straw on the rungs.
Only the Donkey and the Shepherd costumes shed straw.</p></div>
</div>
<h3 class="line">The clipboard</h3>
<ol class="clues">
<li>Dorothea entered in the scene right before Clementine’s.</li>
<li>Rufus entered in the scene right after the Innkeeper’s. <span class="aside">(“He always trod on the Innkeeper’s heels.”)</span></li>
<li>Barnaby entered in the scene right after the Shepherd’s.</li>
<li>Rufus entered in the scene right before Ivy’s.</li>
<li>The Donkey entered in the scene right before the Wise Man’s.</li>
</ol>
<p class="small" style="text-align:left;margin-top:8pt">The costumes were the <b>Angel</b>, the <b>Donkey</b>, the <b>Shepherd</b>,
the <b>Innkeeper</b> and the <b>Wise Man</b>.</p>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Worksheet") + f"""
<div style="margin-top:4pt">{logic_grid("Actors", ["Dorothea", "Rufus", "Clementine", "Barnaby", "Ivy"],
                 [("Costume", ["Angel", "Donkey", "Shepherd", "Innkeeper", "Wise Man"]),
                  ("Entrance", ["Scene 1", "Scene 2", "Scene 3", "Scene 4", "Scene 5"])])}</div>
<table class="answer" style="margin-top:12pt"><tr><th>Scene</th><th>Actor</th><th>Costume</th><th>On stage during Scene 2?</th></tr>
<tr><td>1</td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td></tr><tr><td>3</td><td></td><td></td><td></td></tr>
<tr><td>4</td><td></td><td></td><td></td></tr><tr><td>5</td><td></td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
