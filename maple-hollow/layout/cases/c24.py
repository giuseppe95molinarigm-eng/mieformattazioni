from parts import *  # noqa: F401,F403
from figures import *  # noqa: F401,F403
from kit import page, notes_page

N, TITLE = 24, "Frozen Assets"

HINTS = ("""“The killer had to be in four places at four times: the key cabinet at 6:09, the vault at 6:12 and 6:20, and
the cabinet again at 6:24. Check each suspect against the records — only the records.”""",
         """“Grant and Bernadette swear they were together. If you believe them, nobody could have done it. What does house
rule 4 say about the word of a suspect?”""")

SOLUTION = """
<div class="sol-head"><span class="n">24</span><span class="t">Frozen Assets</span><span class="k">Solution</span></div>
<div class="sol">
<div class="step"><span class="s">Step 1</span><p><b>What the killer had to do.</b> Take Key B from the cabinet at 6:09, be at the
vault when it opened at 6:12 and when it was locked from outside at 6:20, and put the key back at 6:24 (E1, E2).</p></div>
<div class="step"><span class="s">Step 2</span><p><b>Test each suspect against the records.</b></p></div>
<table class="answer" style="margin:2pt 0 8pt"><tr><th>Suspect</th><th>Record</th><th>Could they do it?</th></tr>
<tr><td style="width:auto">Mercedes Ruiz</td><td>drive-up camera 6:08–6:26</td><td>No — at the window the whole time</td></tr>
<tr><td style="width:auto">Bernadette Kemp</td><td>break-room phone 6:08–6:22</td><td>No — on the phone at 6:09 and 6:12</td></tr>
<tr><td style="width:auto">Lena Park</td><td>out the front door 6:10 · bus 6:15</td><td>No — on the bus by 6:15, and never came back in</td></tr>
<tr><td style="width:auto">Duncan Fyfe</td><td>checkpoints 6:07 · 6:13 · 6:19 · 6:25</td><td>No — vault 6:12 to parking lot 6:13 takes 3 min</td></tr>
<tr><td style="width:auto">Grant Pell</td><td>none — only Bernadette’s word</td><td><b>Yes</b></td></tr></table>
<p class="small"><b>The trap.</b> Grant and Bernadette give each other an alibi. Believe it and every suspect is cleared, which
can’t be right. A suspect’s word proves nothing (house rule 4). Bernadette’s phone call proves where <i>she</i> was, not that Grant
was with her.</p>
<p class="small"><b>Why there is no other answer.</b> Four of the five are pinned down by records that leave no room for the four
stops. Only Grant is free from 6:09 to 6:24.</p>
<div class="verdict"><p>Grant Pell killed Horace Gilchrist. The assistant manager had been moving money from dormant accounts
for two years — old Vickery cousins, a sea captain’s estate — and on Friday Horace had found the first of them. At six
Horace asked Grant to open the vault with him and “go through a few things.” Grant took Key B, went in with him, struck him with
a sack of rolled quarters and locked the door on him. Bernadette had agreed to say they were together. She hadn’t known
why. She does now.</p></div>
</div>"""


def render(P):
    page(case_header(N, TITLE, "Winter · Snowbound", "Tamsin Falls Savings", "ALIBI", 2, "A Friday in February") + """
<div class="scene">
<p>The vault at Tamsin Falls Savings is older than the bank building around it, and it needs two keys turned at once: Key A,
which never leaves the manager’s watch chain, and Key B, which lives in a locked cabinet in the back office. The cabinet
stamps the time every time its door opens.</p>
<p>On Friday evening the night cleaner found the vault locked with its light on inside. When Key B and the spare Key A were
fetched and the door swung open, Horace Gilchrist, the manager, was on the floor between the safe-deposit drawers, struck
down with a canvas sack of rolled quarters.</p>
<p>The vault’s time lock shows it opened at 6:12 and was locked again at 6:20. Horace, inside, could not have locked it:
it only locks from the outside, with both keys. His own Key A was still on his chain. His spare had been in the cabinet with
Key B.</p>
<p>Five members of staff were still in the building after six. All five deny going near the vault.</p>
<p class="you">“Lieutenant Kessler says it was the night cleaner,” Hazel says. “The cleaner arrived at seven, and the bus driver
can prove it. Let’s see what the bank’s own records say.”</p>
</div>
<div class="question"><p>Which member of staff took Key B, opened the vault with Mr. Gilchrist and locked him in?</p></div>
<p class="small" style="text-align:left">The five were <b>Mercedes Ruiz</b>, head teller; <b>Grant Pell</b>, assistant manager;
<b>Bernadette Kemp</b>, loan officer; <b>Lena Park</b>, teller; and <b>Duncan Fyfe</b>, the security guard.</p>
""", P, f"Case {N}", (N, "story"))

    page(cont_header(N, TITLE, "The bank’s records") + """
<div class="evidence">
<div class="card"><div class="tag"><b>E1</b><span>Key cabinet log</span></div>
<p class="typed">Fri. — door opened 6:09 (Key B and spare Key A out)<br>door opened 6:24 (Key B back · spare A back)</p>
<p>The code panel is broken: the log shows times, not names.</p></div>
<div class="card"><div class="tag"><b>E2</b><span>Vault time lock</span></div>
<p class="typed">OPEN 6:12 · LOCKED 6:20</p>
<p>Locking needs both keys turned from <b>outside</b> the door.</p></div>
<div class="card wide"><div class="tag"><b>E3</b><span>The records</span></div>
<p><b>Ruiz:</b> on the drive-up window camera without a break from 6:08 to 6:26. <b>Kemp:</b> call from the break-room phone to a
customer, 6:08 to 6:22 (exchange log; the customer confirms her voice). <b>Park:</b> the front-door alarm log shows her leaving at
6:10 and nobody re-entering; the bus driver picked her up at 6:15. <b>Fyfe:</b> keycard checkpoints on his rounds — lobby 6:07,
parking lot 6:13, roof door 6:19, lobby 6:25.</p></div>
<div class="card wide"><div class="tag"><b>E4</b><span>Grant Pell and Bernadette Kemp</span></div>
<p>Grant: “I was in the break room with Bernadette from five past six until half past. Ask her.” Bernadette: “Grant was with me
the whole time. He was sitting right there while I was on the phone.”</p></div>
<div class="card wide"><div class="tag"><b>E5</b><span>Benny’s walking times</span></div>
<p>Key cabinet, vault, break room and lobby: <b>1 minute</b> between any two. Drive-up window: 1 min from the lobby, 2 from the vault or
cabinet. Parking lot: 2 min from the lobby, 3 from the vault or cabinet. Roof door: 3 from the lobby, 4 from the vault or cabinet.
Bus stop: 4 from the lobby.</p></div>
</div>
""", P + 1, f"Case {N} · Evidence", (N, "evidence"))

    page(cont_header(N, TITLE, "Alibi worksheet") + f"""
<figure style="margin-top:0">{timeline_svg(["Key B", "Ruiz", "Pell", "Kemp", "Park", "Fyfe"], start="6:00", end="6:30", row_h=42, label_every=2)}</figure>
<p class="small" style="text-align:left">Mark the four stops the killer had to make on the top row: cabinet 6:09, vault 6:12, vault 6:20, cabinet 6:24.</p>
<table class="answer" style="margin-top:6pt"><tr><th>Suspect</th><th>Confirmed by a record</th><th>Could they make all four stops?</th></tr>
<tr><td style="width:1.2in">Ruiz</td><td></td><td></td></tr><tr><td>Pell</td><td></td><td></td></tr><tr><td>Kemp</td><td></td><td></td></tr>
<tr><td>Park</td><td></td><td></td></tr><tr><td>Fyfe</td><td></td><td></td></tr></table>
<div class="notes-label">The killer</div><div class="notes" style="height:0.34in"></div>
""", P + 2, f"Case {N} · Worksheet", (N, "worksheet"))
    notes_page(N, P + 3)
