"""Diagrams for the interior (pure SVG, black & white).

Every figure is drawn on a 640-unit-wide canvas and printed at most full text width (7.05 in = 508 pt),
so 1 unit <= 0.79 pt. Rule: no label below 10.5 units (= 7.9 pt at 0.75 pt/unit). Fills: white or #dcdad6.
"""

INK = "#1c1a19"
TINT = "#dcdad6"
FONT = 'font-family="Work MH, sans-serif"'
SERIF = 'font-family="Playfair MH, serif"'


def harvest_hall():
    tables = []
    for i in range(4):
        x = 52 + i * 140
        tables.append(f'<rect x="{x}" y="118" width="116" height="46" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>'
                      f'<text x="{x + 58}" y="148" text-anchor="middle" {SERIF} font-weight="700" font-size="18">TABLE {i + 1}</text>'
                      f'<circle cx="{x + 58}" cy="186" r="10" fill="none" stroke="{INK}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    return f"""<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="3" y="3" width="634" height="244" fill="none" stroke="{INK}" stroke-width="2"/>
  <rect x="170" y="3" width="300" height="62" fill="none" stroke="{INK}" stroke-width="1.3"/>
  <text x="320" y="24" text-anchor="middle" font-size="12" letter-spacing="2" font-weight="600">STAGE</text>
  <rect x="235" y="33" width="170" height="24" fill="{INK}"/>
  <text x="320" y="50" text-anchor="middle" font-size="12" fill="#fff" font-weight="600" letter-spacing="1">JUDGE KETTLEBY</text>
  {''.join(tables)}
  <text x="320" y="222" text-anchor="middle" font-size="11.5" letter-spacing="1">Bakers stand behind their own tables (dotted circles)</text>
  <rect x="560" y="18" width="66" height="50" fill="none" stroke="{INK}" stroke-width="1.3"/>
  <text x="593" y="39" text-anchor="middle" font-size="11.5" font-weight="600">TEA URN</text><text x="593" y="56" text-anchor="middle" font-size="11.5">Gus</text>
  <rect x="14" y="18" width="66" height="50" fill="none" stroke="{INK}" stroke-width="1.3"/>
  <text x="47" y="39" text-anchor="middle" font-size="11.5" font-weight="600">CIDER</text><text x="47" y="56" text-anchor="middle" font-size="11.5">Mabel</text>
  <line x1="280" y1="247" x2="360" y2="247" stroke="#fff" stroke-width="4"/>
  <text x="320" y="241" text-anchor="middle" font-size="11">doors</text>
</svg>"""


def inn_plan():
    def room(x, y, w, h, label, sub="", shade=False, mark=False):
        fill = TINT if shade else "none"
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
        s += f'<text x="{x + w / 2}" y="{y + h / 2 - (3 if sub else -5)}" text-anchor="middle" {SERIF} font-weight="700" font-size="14">{label}</text>'
        if sub:
            s += f'<text x="{x + w / 2}" y="{y + h / 2 + 14}" text-anchor="middle" font-size="11">{sub}</text>'
        if mark:
            s += f'<path d="M{x + w / 2 - 8} {y + 12} l16 16 M{x + w / 2 + 8} {y + 12} l-16 16" stroke="{INK}" stroke-width="2.6"/>'
        return s

    def stairs(x, y, w, h):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>' +
                "".join(f'<line x1="{x}" y1="{y + k * h / 8:.1f}" x2="{x + w}" y2="{y + k * h / 8:.1f}" stroke="{INK}" stroke-width="0.7"/>' for k in range(1, 8)))

    return f"""<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <text x="150" y="14" text-anchor="middle" font-size="11.5" font-weight="700" letter-spacing="2.5">GROUND FLOOR</text>
  <text x="485" y="14" text-anchor="middle" font-size="11.5" font-weight="700" letter-spacing="2.5">SECOND FLOOR</text>
  {room(4, 40, 104, 140, "Dining Room", "chiming clock")}
  <rect x="26" y="140" width="60" height="26" rx="13" fill="none" stroke="{INK}" stroke-dasharray="3 2"/>
  <text x="56" y="158" text-anchor="middle" font-size="11">Larkins</text>
  {room(4, 180, 104, 116, "Parlor", "piano")}
  <line x1="22" y1="180" x2="90" y2="180" stroke="#fff" stroke-width="3.5"/>
  <text x="56" y="194" text-anchor="middle" font-size="10.5" font-style="italic">archway</text>
  {room(108, 40, 96, 104, "Kitchen")}
  <line x1="138" y1="40" x2="174" y2="40" stroke="#fff" stroke-width="3.5"/>
  <text x="156" y="33" text-anchor="middle" font-size="10.5">back door</text>
  <rect x="108" y="144" width="96" height="152" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <text x="156" y="282" text-anchor="middle" {SERIF} font-weight="700" font-size="13">Front Hall</text>
  {stairs(166, 152, 32, 80)}
  <text x="182" y="248" text-anchor="middle" font-size="10.5">stairs</text>
  <rect x="114" y="184" width="46" height="20" fill="{INK}"/>
  <text x="137" y="198" text-anchor="middle" font-size="10.5" fill="#fff" font-weight="600">DESK</text>
  <text x="137" y="218" text-anchor="middle" font-size="10.5">phone</text>
  <line x1="136" y1="296" x2="176" y2="296" stroke="#fff" stroke-width="3.5"/>
  <text x="156" y="314" text-anchor="middle" font-size="10.5">front door</text>
  {room(204, 40, 92, 256, "Room 2", "M. Pike")}

  {room(330, 40, 103, 132, "Room 4", "S. Arkwright")}
  {room(433, 40, 103, 132, "Room 6", "B. Quill", shade=True, mark=True)}
  {room(536, 40, 103, 132, "Room 5", "Mrs. Penn")}
  <rect x="330" y="172" width="309" height="42" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <text x="484" y="198" text-anchor="middle" font-size="11" letter-spacing="2">HALLWAY</text>
  {room(330, 214, 130, 82, "Room 7", "vacant")}
  {stairs(460, 214, 40, 82)}
  <text x="480" y="314" text-anchor="middle" font-size="10.5">stairs</text>
  {room(500, 214, 139, 82, "Linen &amp; Bath")}
</svg>"""


def sugarhouse_map():
    road = "M150 168 C 260 168, 300 104, 400 106 S 540 92, 580 84"
    return f"""<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="636" height="246" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <circle cx="88" cy="168" r="62" fill="{TINT}" stroke="{INK}" stroke-width="1"/>
  <text x="88" y="132" text-anchor="middle" font-size="11" letter-spacing="2" font-weight="700">VILLAGE</text>
  <rect x="40" y="150" width="13" height="12" fill="{INK}"/><text x="58" y="161" font-size="11">Copper Kettle</text>
  <rect x="40" y="176" width="13" height="12" fill="none" stroke="{INK}"/><text x="58" y="187" font-size="11">Library</text>
  <path d="{road}" fill="none" stroke="{INK}" stroke-width="6"/>
  <path d="{road}" fill="none" stroke="#fff" stroke-width="2.6" stroke-dasharray="7 6"/>
  <text x="300" y="86" font-size="12" font-style="italic" transform="rotate(-6 300 86)">Sugarhouse Road (dead end)</text>
  <text x="296" y="154" font-size="12" font-weight="700">10 min by car</text>
  <path d="M580 98 l0 -30 l28 -20 l28 20 l0 30 z" fill="{INK}"/>
  <rect x="600" y="34" width="16" height="12" fill="{INK}"/>
  <text x="632" y="24" text-anchor="end" {SERIF} font-weight="700" font-size="13">Vickery Sugarhouse</text>
  <rect x="420" y="18" width="44" height="26" fill="none" stroke="{INK}" stroke-width="1.4"/>
  <text x="442" y="60" text-anchor="middle" font-size="11">Brandt farm</text>
  <rect x="330" y="196" width="44" height="26" fill="none" stroke="{INK}" stroke-width="1.4"/>
  <text x="352" y="238" text-anchor="middle" font-size="11">Szymanski farm</text>
  <path d="M374 208 C 470 212, 540 200, 566 104" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="1.5 5" stroke-linecap="round"/>
  <text x="408" y="236" font-size="12" font-weight="700">12 min by snowmobile trail</text>
  <path d="M36 32 l6 -18 l6 18 l-6 -5 z" fill="{INK}"/><text x="42" y="48" text-anchor="middle" font-size="11">N</text>
</svg>"""


def town_map():
    def place(x, y, label, anchor="start", dx=10, dy=4):
        return (f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{INK}"/>'
                f'<text x="{x + (dx if anchor == "start" else -dx)}" y="{y + dy}" text-anchor="{anchor}" font-size="12">{label}</text>')
    river = "M520 150 C 490 200, 440 236, 400 262 S 250 340, 120 396"
    return f"""<svg viewBox="0 0 640 400" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="636" height="396" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <path d="M480 16 C 570 16, 634 50, 628 112 C 622 160, 560 176, 520 150 C 482 124, 430 60, 480 16 z" fill="{TINT}" stroke="{INK}" stroke-width="1.2"/>
  <text x="548" y="92" text-anchor="middle" {SERIF} font-style="italic" font-size="17">Lake Tamsin</text>
  <path d="{river}" fill="none" stroke="{TINT}" stroke-width="16"/>
  <path d="{river}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-dasharray="5 5"/>
  <text x="198" y="372" {SERIF} font-style="italic" font-size="14" transform="rotate(-22 198 372)">Tamsin River</text>
  <path d="M486 180 l14 10 M480 188 l14 10 M492 172 l14 10" stroke="{INK}" stroke-width="1.6"/>
  <text x="474" y="160" text-anchor="end" {SERIF} font-style="italic" font-size="13">the Falls</text>
  <path d="M16 200 H 470" stroke="{INK}" stroke-width="4"/>
  <text x="24" y="190" font-size="11" letter-spacing="2" font-weight="600">MAIN STREET</text>
  <rect x="226" y="118" width="124" height="72" fill="{TINT}" stroke="{INK}" stroke-width="1"/>
  <circle cx="288" cy="160" r="9" fill="#fff" stroke="{INK}" stroke-width="1.2"/>
  <text x="288" y="138" text-anchor="middle" {SERIF} font-weight="700" font-size="13">The Green</text>
  <text x="288" y="184" text-anchor="middle" font-size="10.5">Founders’ Gazebo</text>
  {place(208, 112, "Town Hall", "end")}
  {place(368, 112, "Public Library")}
  {place(368, 182, "Copper Kettle")}
  {place(208, 160, "Gazette Office", "end")}
  {place(130, 226, "Fairweather Antiques")}
  {place(296, 226, "Ashby Clinic")}
  {place(368, 248, "Harvest Hall", "end")}
  <rect x="438" y="214" width="40" height="20" fill="#fff" stroke="{INK}" stroke-width="1.6" transform="rotate(-38 458 224)"/>
  <text x="492" y="270" font-size="12">Covered Bridge</text>
  <text x="492" y="285" font-size="12">&amp; Old Mill</text>
  <path d="M16 62 H 450" stroke="{INK}" stroke-width="1.2"/>
  <path d="M16 62 H 450" stroke="{INK}" stroke-width="6" stroke-dasharray="1 9"/>
  <text x="40" y="50" font-size="11" letter-spacing="2" font-weight="600">RAILROAD TO CARVER JUNCTION</text>
  {place(160, 80, "Depot")}
  {place(300, 90, "Hollow Pines Inn")}
  <path d="M104 200 V 350" stroke="{INK}" stroke-width="2.2"/>
  <text x="96" y="330" font-size="10.5" letter-spacing="1.5" font-weight="600" transform="rotate(-90 96 330)">BELLWETHER LANE</text>
  <path d="M114 282 l12 -10 l12 10 v14 h-24 z" fill="{INK}"/>
  <text x="146" y="286" font-size="12" font-weight="700">No. 14 — Marsh House</text>
  <text x="146" y="301" font-size="11" font-style="italic">(yours now)</text>
  <path d="M470 200 C 540 206, 590 236, 620 300" fill="none" stroke="{INK}" stroke-width="2.6" stroke-dasharray="8 4"/>
  <text x="522" y="196" font-size="10.5" letter-spacing="1" font-weight="600" transform="rotate(27 522 196)">SUGARHOUSE RD</text>
  <path d="M606 330 l12 -14 l12 14 v12 h-24 z" fill="{INK}"/>
  <text x="598" y="376" text-anchor="end" font-size="12">Vickery Sugarhouse</text>
  <path d="M36 356 l6 -18 l6 18 l-6 -5 z" fill="{INK}"/><text x="42" y="372" text-anchor="middle" font-size="11">N</text>
</svg>"""


def ink_blot(x, y, w, h):
    """An irregular spill with a few drips, covering the box (x, y, w, h)."""
    import math
    pts = []
    for k in range(28):
        a = 2 * math.pi * k / 28
        r = 1 + 0.10 * math.sin(5 * a) + 0.06 * math.cos(9 * a + 1)
        pts.append((x + w / 2 + (w / 2 + 8) * r * math.cos(a), y + h / 2 + (h / 2 + 6) * r * math.sin(a)))
    d = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    drips = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>' for cx, cy, r in
                    ((x + w + 26, y + 18, 5), (x + w + 40, y + 34, 3), (x - 20, y + h - 10, 4)))
    return f'<path d="{d}" fill="{INK}"/>{drips}'


def appointment_book():
    rows = [("9:00", ""), ("10:00", ""), ("11:00", ""), ("12:00", ""), ("1:00", "Reading of the Will — Marsh estate")]
    lines = []
    for i, (t, txt) in enumerate(rows):
        y = 78 + i * 34
        lines.append(f'<line x1="40" y1="{y + 10}" x2="600" y2="{y + 10}" stroke="#8d8782" stroke-width="1"/>'
                     f'<text x="52" y="{y}" {SERIF} font-weight="700" font-size="15">{t}</text>')
        if txt:
            lines.append(f'<text x="140" y="{y}" {SERIF} font-style="italic" font-size="15">{txt}</text>')
    return f"""<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="20" y="8" width="600" height="244" fill="#fff" stroke="{INK}" stroke-width="1.6"/>
  <line x1="122" y1="46" x2="122" y2="252" stroke="#8d8782" stroke-width="1"/>
  <text x="40" y="36" font-size="11" letter-spacing="2" font-weight="700">A. T. QUIMBY, ESQ. · APPOINTMENTS</text>
  <text x="600" y="36" text-anchor="end" {SERIF} font-style="italic" font-size="14">Thursday</text>
  <line x1="40" y1="46" x2="600" y2="46" stroke="{INK}" stroke-width="1.2"/>
  {''.join(lines)}
  {ink_blot(150, 70, 320, 104)}
</svg>"""


def diner_counter(tickets=None, blank=False):
    """The Copper Kettle's counter seen from above. tickets: {stool: text} or None; blank: name lines for the worksheet."""
    stools = []
    for i in range(1, 7):
        x = 84 + (i - 1) * 76
        stools.append(f'<circle cx="{x}" cy="160" r="17" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
                      f'<text x="{x}" y="166" text-anchor="middle" {SERIF} font-weight="700" font-size="16">{i}</text>')
        if tickets is not None:
            t = tickets.get(i)
            if t:
                lines = t.split("|")
                stools.append(f'<rect x="{x - 33}" y="188" width="66" height="54" fill="#fff" stroke="{INK}" stroke-width="1"/>'
                              f'<text x="{x}" y="203" text-anchor="middle" font-size="10.5" letter-spacing="1" font-weight="600">TICKET</text>'
                              + "".join(f'<text x="{x}" y="{220 + 14 * k}" text-anchor="middle" {SERIF} font-style="italic" font-size="12.5">{ln}</text>'
                                        for k, ln in enumerate(lines)))
            else:
                stools.append(f'<text x="{x}" y="214" text-anchor="middle" {SERIF} font-style="italic" font-size="12.5">no ticket</text>')
        if blank:
            stools.append(f'<line x1="{x - 34}" y1="224" x2="{x + 34}" y2="224" stroke="{INK}" stroke-width="1"/>')
    return f"""<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="636" height="246" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <rect x="2" y="2" width="460" height="56" fill="{TINT}" stroke="{INK}" stroke-width="1"/>
  <text x="232" y="36" text-anchor="middle" font-size="11" letter-spacing="2" font-weight="600">GRILL · KITCHEN (GUS, 9:30–10:00)</text>
  <rect x="40" y="104" width="440" height="34" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>
  <text x="250" y="126" text-anchor="middle" font-size="11" letter-spacing="2" font-weight="600">COUNTER</text>
  <rect x="48" y="78" width="40" height="22" fill="{INK}"/><text x="68" y="73" text-anchor="middle" font-size="10.5" font-weight="600">REGISTER</text>
  <rect x="412" y="64" width="68" height="40" fill="#fff" stroke="{INK}" stroke-width="1.6"/>
  <text x="446" y="88" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="1">PIE CASE</text>
  <rect x="500" y="14" width="126" height="104" fill="#fff" stroke="{INK}" stroke-width="1.6"/>
  <rect x="530" y="44" width="66" height="44" fill="{TINT}" stroke="{INK}" stroke-width="1"/>
  <text x="563" y="34" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1">CORNER BOOTH</text>
  <text x="563" y="71" text-anchor="middle" {SERIF} font-style="italic" font-size="13">Walt</text>
  <path d="M500 130 H626 M500 244 V130" stroke="{INK}" stroke-width="1.2" fill="none" stroke-dasharray="5 4"/>
  <text x="563" y="160" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1">BACK HALL</text>
  <text x="563" y="177" text-anchor="middle" font-size="10.5">restrooms ·</text>
  <text x="563" y="192" text-anchor="middle" font-size="10.5">back door</text>
  <text x="14" y="200" font-size="10.5" font-weight="600" transform="rotate(-90 14 200)">FRONT DOOR (BELL)</text>
  {''.join(stools)}
</svg>"""


def river_bend(names=None):
    """Case 6: the Tamsin at the covered bridge, four fishing spots. names: {spot: name} or None (blank lines)."""
    spots = {1: (150, 70), 2: (470, 70), 3: (470, 236), 4: (150, 236)}
    marks = []
    for k, (x, y) in spots.items():
        marks.append(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
                     f'<text x="{x}" y="{y + 6}" text-anchor="middle" {SERIF} font-weight="700" font-size="16">{k}</text>')
        ly = y - 26 if k in (1, 2) else y + 36
        if names:
            marks.append(f'<text x="{x}" y="{ly}" text-anchor="middle" font-size="12">{names[k]}</text>')
        else:
            marks.append(f'<line x1="{x - 46}" y1="{ly}" x2="{x + 46}" y2="{ly}" stroke="{INK}" stroke-width="1"/>')
    def tree(x, y, r=13):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{TINT}" stroke="{INK}" stroke-width="1.2"/>'
    willows = "".join(tree(x, 196) for x in (392, 414, 436))
    alders = "".join(tree(x, 196) for x in (190, 212, 234))
    return f"""<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="636" height="296" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <rect x="2" y="110" width="636" height="70" fill="{TINT}"/>
  <path d="M2 110 H638 M2 180 H638" stroke="{INK}" stroke-width="1.4"/>
  <text x="440" y="150" {SERIF} font-style="italic" font-size="14">Tamsin River</text>
  <path d="M530 145 h52 m-8 -6 l8 6 l-8 6" stroke="{INK}" stroke-width="1.4" fill="none"/>
  <text x="440" y="168" font-size="10.5" letter-spacing="1">FLOWS EAST</text>
  <text x="20" y="26" font-size="11" font-weight="700" letter-spacing="2">NORTH BANK</text>
  <text x="20" y="288" font-size="11" font-weight="700" letter-spacing="2">SOUTH BANK</text>
  <text x="200" y="26" font-size="10.5" letter-spacing="1">UPSTREAM (WEST)</text>
  <text x="620" y="26" text-anchor="end" font-size="10.5" letter-spacing="1">DOWNSTREAM (EAST)</text>
  <rect x="300" y="92" width="40" height="106" fill="#fff" stroke="{INK}" stroke-width="2"/>
  <path d="M300 92 L320 80 L340 92" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <text x="320" y="72" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1">COVERED BRIDGE</text>
  <rect x="336" y="136" width="8" height="18" fill="{INK}"/>
  <text x="356" y="130" font-size="10.5">downstream</text><text x="356" y="144" font-size="10.5">window</text>
  <ellipse cx="200" cy="146" rx="20" ry="10" fill="#fff" stroke="{INK}" stroke-width="1.2"/>
  <text x="200" y="128" text-anchor="middle" font-size="10.5">Heron Rock</text>
  <circle cx="560" cy="84" r="20" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <path d="M560 64 V104 M540 84 H580 M546 70 L574 98 M574 70 L546 98" stroke="{INK}" stroke-width="1"/>
  <text x="588" y="80" font-size="10.5">mill</text><text x="588" y="94" font-size="10.5">wheel</text>
  {willows}<text x="414" y="226" text-anchor="middle" font-size="10.5">willows</text>
  {alders}<text x="212" y="226" text-anchor="middle" font-size="10.5">alders</text>
  {''.join(marks)}
</svg>"""


def hay_wagon(names=None, blank=False):
    """Case 9: the hay wagon from above, tractor at the top. names: {(row, side): name}."""
    seats = []
    for r in (1, 2, 3):
        for side, x in (("L", 210), ("R", 330)):
            y = 92 + (r - 1) * 62
            shade = (r, side) == (2, "R")
            seats.append(f'<rect x="{x}" y="{y}" width="100" height="44" rx="4" fill="{TINT if shade else "#fff"}" stroke="{INK}" stroke-width="1.6"/>')
            label = "LELAND" if shade else (names or {}).get((r, side), "")
            if label:
                seats.append(f'<text x="{x + 50}" y="{y + 27}" text-anchor="middle" font-size="12" font-weight="{700 if shade else 400}">{label}</text>')
            elif blank:
                seats.append(f'<line x1="{x + 12}" y1="{y + 32}" x2="{x + 88}" y2="{y + 32}" stroke="{INK}" stroke-width="1"/>')
        seats.append(f'<text x="186" y="{92 + (r - 1) * 62 + 27}" text-anchor="end" font-size="11" font-weight="700" letter-spacing="1">ROW {r}</text>')
    return f"""<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="636" height="296" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <rect x="270" y="10" width="100" height="40" rx="6" fill="{INK}"/>
  <text x="320" y="35" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1" fill="#fff">TRACTOR</text>
  <path d="M320 50 V74" stroke="{INK}" stroke-width="3"/>
  <rect x="196" y="76" width="248" height="200" fill="none" stroke="{INK}" stroke-width="2.4"/>
  <text x="560" y="40" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1">FORWARD</text>
  <path d="M560 120 V52 m-8 10 l8 -10 l8 10" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <text x="260" y="292" text-anchor="middle" font-size="11" letter-spacing="1">LEFT SIDE</text>
  <text x="380" y="292" text-anchor="middle" font-size="11" letter-spacing="1">RIGHT SIDE</text>
  <text x="470" y="180" font-size="11">Everyone faces</text><text x="470" y="195" font-size="11">forward, toward</text><text x="470" y="210" font-size="11">the tractor.</text>
  {''.join(seats)}
</svg>"""


def reading_room():
    """Case 11: five carrels along the wall, the card-catalog alcove, Mabel's desk."""
    carrels = "".join(
        f'<rect x="{60 + i * 96}" y="40" width="80" height="56" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
        f'<text x="{100 + i * 96}" y="74" text-anchor="middle" {SERIF} font-weight="700" font-size="17">{i + 1}</text>'
        for i in range(5))
    return f"""<svg viewBox="0 0 640 220" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="636" height="216" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <path d="M40 30 H540" stroke="{INK}" stroke-width="4"/>
  <text x="290" y="22" text-anchor="middle" font-size="11" letter-spacing="2" font-weight="600">WINDOW WALL · CARRELS 1–5</text>
  {carrels}
  <rect x="556" y="30" width="72" height="110" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>
  <text x="592" y="70" text-anchor="middle" font-size="11" font-weight="700">CARD</text>
  <text x="592" y="85" text-anchor="middle" font-size="11" font-weight="700">CATALOG</text>
  <text x="592" y="104" text-anchor="middle" font-size="10.5">alcove</text>
  <rect x="200" y="150" width="200" height="44" fill="{INK}"/>
  <text x="300" y="177" text-anchor="middle" font-size="11.5" font-weight="700" letter-spacing="1" fill="#fff">CIRCULATION DESK · MABEL</text>
  <text x="40" y="206" font-size="10.5">Carrels are numbered 1 to 5 from the door; “right after” means the next number up.</text>
</svg>"""
