from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 25, "Six More Weeks"

HINTS = ("""“Notice that Lorraine’s statement is true exactly when Phineas’s is. Those two stand or fall together.”""",
         """“Try each of the four as the killer and count the false statements. You want exactly two.”""")

SOLUTION = """
<div class="sol-head"><span class="n">25</span><span class="t">Six More Weeks</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>A pair.</b> Lorraine says Phineas is telling the truth. So if Phineas tells the
truth, so does Lorraine; if he lies, so does she. The two of them are both honest or both liars.</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Try each suspect as the killer.</b></p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>If the killer is…</th><th>Phineas</th><th>Marigold</th><th>Toby</th><th>Lorraine</th><th>Liars</th></tr>
<tr><td style="width:auto">Phineas</td><td>false</td><td>false</td><td>false</td><td>false</td><td>4</td></tr>
<tr><td style="width:auto">Marigold</td><td>true</td><td>false</td><td>false</td><td>true</td><td><b>2</b></td></tr>
<tr><td style="width:auto">Toby</td><td>true</td><td>true</td><td>false</td><td>true</td><td>1</td></tr>
<tr><td style="width:auto">Lorraine</td><td>true</td><td>false</td><td>true</td><td>true</td><td>1</td></tr></table>
<div class="step"><span class="s">Step 3</span><p>Only one choice gives exactly two liars: <b>Marigold</b>. She and Toby lied; Phineas
and Lorraine told the truth.</p></div>
<p class="small"><b>The trap.</b> Toby and Marigold accuse each other’s friends with great confidence, and Lieutenant Kessler
arrested the mayor on Toby’s word. But a confident accusation is only one statement, and it can be false.</p>
<p class="small"><b>Why there is no other answer.</b> Each suspect leads to a different number of liars, and only Marigold leads to
two.</p>
<div class="verdict"><p>Marigold Frye killed Ernest Wolcott. For nine years Ernest had held up Tamsin Tom on the second of
February and announced six more weeks of winter, and for nine years Marigold’s Spring Fling had been snowed out. She had
bribed him with a pie to see an early spring this year; he ate the pie and saw his shadow anyway. She struck him with the
brass tube the proclamation is kept in. Tamsin Tom has retired to the Thistlewood garden, where Mabel says he predicts
nothing at all.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Gobbler’s Knob, behind the Grange", "WITNESS", 2, "Groundhog Day") + """
<div class="scene">
<p>Tamsin Falls has its own groundhog, a portly animal called Tamsin Tom, and its own Groundhog Day: a little stage behind the
Grange Hall, a crowd in mittens, a man in a top hat who “speaks Groundhogese,” and a keeper, Ernest Wolcott, who lifts Tom out
of his hutch at 7:25 sharp.</p>
<p>This year, at 7:25, the hutch door opened and nobody lifted anything out. Ernest was lying behind the stage curtain, struck
down with the brass tube that holds the proclamation scroll. Tamsin Tom was asleep in his lap.</p>
<p>Only four people had been behind the curtain that morning, and only one of them could have done it. Lieutenant Kessler
arrived from Carver Junction, listened to one statement, arrested the mayor and drove off with her.</p>
<p>Hazel sent Benny after him. Then she sat down on the edge of the stage with the other three statements.</p>
<p class="you">“Two of these four are lying,” she says. “I’d bet my badge on it. The other two are telling the truth. That’s all I
know, and I think it’s enough.”</p>
</div>
<div class="question"><p>Which two are lying — and who killed Ernest Wolcott?</p></div>
<p class="small" style="text-align:left">The four behind the curtain were <b>Phineas Crabtree</b>, the man in the top hat; <b>Marigold
Frye</b>, who runs the Spring Fling; <b>Toby Kincaid</b>, the Grange caretaker; and <b>Mayor Lorraine Vickery</b>, who reads the
proclamation.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "Statements") + """
<div class="evidence">
<div class="card wide"><div class="tag"><b>E1</b><span>Benny’s note</span></div>
<p>Four people behind the curtain between 7:00 and 7:25, and nobody else. One of them killed Ernest. Each gave one statement.
Exactly <b>two</b> of the statements are false.</p></div>
<div class="card"><div class="tag"><b>Phineas</b><span>Phineas Crabtree</span></div>
<p>“I didn’t do it. I was talking to Tom the whole time, and Tom will tell you so.”</p></div>
<div class="card"><div class="tag"><b>Marigold</b><span>Marigold Frye</span></div>
<p>“Toby did it. He never liked Ernest.”</p></div>
<div class="card"><div class="tag"><b>Toby</b><span>Toby Kincaid</span></div>
<p>“The mayor did it. I saw her go behind the curtain with the scroll.”</p></div>
<div class="card"><div class="tag"><b>Lorraine</b><span>Mayor Lorraine Vickery</span></div>
<p>“Phineas is telling the truth. He was talking to that animal for twenty minutes. I timed him.”</p></div>
<div class="card wide"><div class="tag"><b>E2</b><span>Dr. Ashby</span></div>
<p>“The phrase ‘Tom will tell you so’ is not, strictly speaking, evidence. But it doesn’t change whether Phineas did it or not. Treat
each statement simply as true or false.”</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Witness worksheet") + """
<table class="answer" style="margin-top:6pt"><tr><th>If the killer is…</th><th>Phineas</th><th>Marigold</th><th>Toby</th><th>Lorraine</th><th>How many false?</th></tr>
<tr><td style="height:0.7in;width:1.3in">Phineas</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.7in">Marigold</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.7in">Toby</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td style="height:0.7in">Lorraine</td><td></td><td></td><td></td><td></td><td></td></tr></table>
<p class="small" style="text-align:left;margin-top:6pt">Write T or F under each witness. Remember: Lorraine’s statement is about Phineas.</p>
<div class="notes-label">Your reasoning</div><div class="notes" style="height:2.4in"></div>
<div class="notes-label">The liars — and the killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
