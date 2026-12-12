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


def _prints(pts, filled, step=13, off=4.5):
    """Footprints along a polyline: alternating left/right ovals, filled = crisp, hollow = softened."""
    import math
    out, k = [], 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        ang = math.degrees(math.atan2(uy, ux)) + 90
        t = 0.0
        while t < L:
            s = off if k % 2 else -off
            cx, cy = x1 + ux * t - uy * s, y1 + uy * t + ux * s
            style = f'fill="{INK}"' if filled else f'fill="#fff" stroke="{INK}" stroke-width="1"'
            out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="2.4" ry="4" transform="rotate({ang:.0f} {cx:.1f} {cy:.1f})" {style}/>')
            t += step; k += 1
    return "".join(out)


def snowy_green():
    """Case 13: the Green after the first snow, with five trails (A-E) and the victim's (V)."""
    trails = {
        "A": ([(110, 44), (330, 92), (540, 44)], False, (330, 84)),
        "B": ([(64, 112), (220, 246), (576, 256)], True, (150, 196)),
        "C": ([(250, 296), (300, 196)], False, (258, 262)),
        "C2": ([(312, 198), (296, 296)], False, None),
        "D": ([(576, 84), (344, 160)], True, (470, 112)),
        "D2": ([(296, 166), (64, 214)], True, (200, 168)),
        "E": ([(64, 284), (330, 228), (470, 44)], True, (100, 262)),
        "V": ([(420, 296), (336, 192)], True, (436, 276)),
    }
    body, labs = [], []
    for k, (pts, filled, lab) in trails.items():
        body.append(_prints(pts, filled))
        if lab:
            labs.append(f'<circle cx="{lab[0]}" cy="{lab[1]}" r="10" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
                        f'<text x="{lab[0]}" y="{lab[1] + 4}" text-anchor="middle" font-size="11.5" font-weight="700">{k[0]}</text>')
    return f"""<svg viewBox="0 0 640 380" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="60" y="40" width="520" height="260" fill="#fff" stroke="{INK}" stroke-width="2"/>
  <text x="320" y="24" text-anchor="middle" font-size="11" letter-spacing="1.5">CHURCH ST · CHURCH (NW) · COPPER KETTLE (NE)</text>
  <text x="320" y="322" text-anchor="middle" font-size="11" letter-spacing="1.5">MAIN STREET</text>
  <text x="40" y="170" text-anchor="middle" font-size="11" letter-spacing="1.5" transform="rotate(-90 40 170)">LIBRARY · MILL RD</text>
  <text x="604" y="170" text-anchor="middle" font-size="11" letter-spacing="1.5" transform="rotate(90 604 170)">BELLWETHER LN · INN</text>
  <text x="64" y="316" font-size="10.5">Town Hall corner</text>
  {''.join(body)}{''.join(labs)}
  <polygon points="309,153 331,153 346,168 346,190 331,205 309,205 294,190 294,168" fill="{TINT}" stroke="{INK}" stroke-width="1.8"/>
  <text x="320" y="183" text-anchor="middle" font-size="10.5" font-weight="700">BAND-</text>
  <text x="320" y="195" text-anchor="middle" font-size="10.5" font-weight="700">STAND</text>

  <g transform="translate(70 344)">
    <ellipse cx="6" cy="6" rx="2.4" ry="4" fill="{INK}"/><ellipse cx="14" cy="10" rx="2.4" ry="4" fill="{INK}"/>
    <text x="26" y="12" font-size="11">crisp prints</text>
    <ellipse cx="136" cy="6" rx="2.4" ry="4" fill="#fff" stroke="{INK}"/><ellipse cx="144" cy="10" rx="2.4" ry="4" fill="#fff" stroke="{INK}"/>
    <text x="156" y="12" font-size="11">softened, half-filled prints</text>
    <text x="360" y="12" font-size="11">V = the victim’s own trail</text>
  </g>
</svg>"""


def ice_grid(blank=False):
    """Case 15: the shanties on Pike Pond. 6 x 5 squares; window = thick bar, door = white notch with arrow."""
    S, X0, Y0 = 70, 110, 30
    shanties = {1: (0, 0, "E", "S"), 2: (3, 0, "S", "E"), 3: (5, 1, "S", "W"), 4: (2, 2, None, "N"),
                5: (0, 4, "E", "N"), 6: (5, 4, "N", "W")}
    thin = [(1, 2), (4, 2), (2, 4)]
    out = []
    for c in range(6):
        out.append(f'<text x="{X0 + c * S + S / 2}" y="{Y0 - 8}" text-anchor="middle" font-size="12" font-weight="700">{"ABCDEF"[c]}</text>')
    for r in range(5):
        out.append(f'<text x="{X0 - 12}" y="{Y0 + r * S + S / 2 + 4}" text-anchor="end" font-size="12" font-weight="700">{r + 1}</text>')
    for c in range(6):
        for r in range(5):
            out.append(f'<rect x="{X0 + c * S}" y="{Y0 + r * S}" width="{S}" height="{S}" fill="#fff" stroke="{INK}" stroke-width="0.8"/>')
    for c, r in thin:
        x, y = X0 + c * S, Y0 + r * S
        out.append(f'<path d="M{x + 22} {y + 56} V{y + 14} l24 8 l-24 8" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>'
                   f'<text x="{x + S / 2}" y="{y + 66}" text-anchor="middle" font-size="10.5">thin ice</text>')
    px, py = X0 + 3 * S, Y0 + 2 * S
    out.append(f'<circle cx="{px + S / 2}" cy="{py + S / 2 - 6}" r="9" fill="none" stroke="{INK}" stroke-width="2"/>'
               f'<text x="{px + S / 2}" y="{py + S / 2 + 20}" text-anchor="middle" font-size="10.5">stovepipe</text>')
    side = {"N": (0, 0, 1, 0), "S": (0, 1, 1, 1), "W": (0, 0, 0, 1), "E": (1, 0, 1, 1)}
    for n, (c, r, w, d) in shanties.items():
        x, y = X0 + c * S + 8, Y0 + r * S + 8
        k = S - 16
        out.append(f'<rect x="{x}" y="{y}" width="{k}" height="{k}" fill="{INK if n != 4 else TINT}" stroke="{INK}" stroke-width="2"/>')
        out.append(f'<text x="{x + k / 2}" y="{y + k / 2 + 8}" text-anchor="middle" font-size="22" font-weight="700" fill="{"#fff" if n != 4 else INK}">{n}</text>')
        if w:
            a, b, c2, d2 = side[w]
            out.append(f'<line x1="{x + a * k}" y1="{y + b * k}" x2="{x + c2 * k}" y2="{y + d2 * k}" stroke="#fff" stroke-width="5"/>'
                       f'<line x1="{x + a * k}" y1="{y + b * k}" x2="{x + c2 * k}" y2="{y + d2 * k}" stroke="{INK}" stroke-width="5" stroke-dasharray="3 3"/>')
        a, b, c2, d2 = side[d]
        mx, my = x + (a + c2) / 2 * k, y + (b + d2) / 2 * k
        horiz = d in "NS"
        out.append(f'<rect x="{mx - (9 if horiz else 3)}" y="{my - (3 if horiz else 9)}" width="{18 if horiz else 6}" height="{6 if horiz else 18}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
    legend = (f'<g transform="translate({X0} {Y0 + 5 * S + 22})" font-size="11">'
              f'<rect x="0" y="-9" width="22" height="12" fill="{INK}"/><text x="30" y="1">shanty</text>'
              f'<line x1="100" y1="-3" x2="128" y2="-3" stroke="{INK}" stroke-width="5" stroke-dasharray="3 3"/><text x="136" y="1">window</text>'
              f'<rect x="206" y="-6" width="18" height="6" fill="#fff" stroke="{INK}"/><text x="232" y="1">door</text>'
              f'<text x="290" y="1">No. 4 (the victim’s) has no window</text></g>')
    return f'<svg viewBox="0 0 640 410" xmlns="http://www.w3.org/2000/svg" {FONT}>{"".join(out)}{legend}</svg>'


def town_hall_plan():
    """Case 21: the Town Hall main hall, as it really is (north at top)."""
    return f"""<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="40" y="20" width="560" height="260" fill="#fff" stroke="{INK}" stroke-width="2.4"/>
  <rect x="200" y="20" width="240" height="44" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>
  <text x="320" y="48" text-anchor="middle" font-size="12" font-weight="700" letter-spacing="1">STAGE</text>
  <circle cx="320" cy="10" r="0" />
  <rect x="510" y="34" width="74" height="40" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.6"/>
  <text x="547" y="58" text-anchor="middle" font-size="11.5" font-weight="700">PIANO</text>
  {''.join(f'<rect x="594" y="{y}" width="10" height="34" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' for y in (110, 160, 210))}
  <text x="578" y="180" text-anchor="end" font-size="11.5" font-weight="700">WINDOWS</text>
  <rect x="380" y="270" width="70" height="14" fill="#fff" stroke="{INK}" stroke-width="1.6"/>
  <text x="415" y="262" text-anchor="middle" font-size="11" font-weight="700">DOOR</text>
  <text x="510" y="262" text-anchor="middle" font-size="11.5" font-weight="700">COAT RACK</text>
  <circle cx="470" cy="250" r="6" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <ellipse cx="86" cy="170" rx="30" ry="18" fill="#fff" stroke="{INK}" stroke-width="1.6"/>
  <text x="130" y="174" font-size="11.5" font-weight="700">PUNCH BOWL</text>
  <rect x="304" y="160" width="32" height="26" fill="{INK}"/>
  <text x="320" y="204" text-anchor="middle" font-size="11.5" font-weight="700">PODIUM</text>
  <text x="320" y="218" text-anchor="middle" font-size="10.5">(Mr. Haskell)</text>
  <circle cx="320" cy="86" r="12" fill="#fff" stroke="{INK}" stroke-width="1.4"/>
  <path d="M320 86 V78 M320 86 h6" stroke="{INK}" stroke-width="1.4"/>
  <text x="340" y="90" font-size="10.5">clock</text>
  <text x="320" y="298" text-anchor="middle" font-size="10.5" letter-spacing="1">SOUTH · MAIN STREET</text>
</svg>"""


def long_exposure():
    """Case 21: Teddy's two-minute exposure, printed MIRRORED (the clock and the EXIT sign read backwards)."""
    W = 640
    mx = lambda x: W - x          # mirror helper: true x -> printed x
    streak = lambda d, w=2.6: f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    # true positions: piano (547,54) windows (570,175) coat rack (470,250) punch bowl (86,170) stage (320,44) podium (320,173)
    paths = [
        streak(f"M{mx(96)} 168 C {mx(150)} 150, {mx(250)} 150, {mx(317)} 172 C {mx(250)} 196, {mx(160)} 196, {mx(100)} 176"),  # punch bowl -> podium -> back
        streak(f"M{mx(540)} 56 q 6 4 12 0 q 6 -4 10 2", 2.2),          # piano: swaying at the keys
        streak(f"M{mx(566)} 170 l -18 12 l 6 10", 2.2),                  # windows: a step or two
        streak(f"M{mx(470)} 246 q -8 -10 -2 -16", 2.2),                  # coat rack
        streak(f"M{mx(312)} 42 h 18", 2.2),                              # stage
    ]
    dot = f'<circle cx="{mx(320)}" cy="173" r="3.4" fill="#fff"/>'
    g = 'fill="#a8a29c"'
    clock = (f'<g transform="translate({mx(320)} 92) scale(-1 1)"><circle r="20" fill="none" stroke="#a8a29c" stroke-width="1.6"/>'
             f'<text y="-8" text-anchor="middle" font-size="11" {g}>12</text><text x="13" y="4" text-anchor="middle" font-size="11" {g}>3</text>'
             f'<text x="-13" y="4" text-anchor="middle" font-size="11" {g}>9</text><text y="17" text-anchor="middle" font-size="11" {g}>6</text>'
             f'<path d="M0 0 V-11 M0 0 h8" stroke="#a8a29c" stroke-width="1.6"/></g>')
    exit_sign = (f'<g transform="translate({mx(415)} 262) scale(-1 1)"><rect x="-22" y="-11" width="44" height="15" fill="none" stroke="#a8a29c"/>'
                 f'<text y="0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#a8a29c" letter-spacing="1">EXIT</text></g>')
    return f"""<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="40" y="20" width="560" height="260" fill="{INK}"/>
  <rect x="{mx(440)}" y="20" width="240" height="44" fill="none" stroke="#5a5550" stroke-width="1"/>
  {clock}{exit_sign}{''.join(paths)}{dot}
  <rect x="40" y="20" width="560" height="260" fill="none" stroke="{INK}" stroke-width="2.4"/>
</svg>"""


def garden_club_map():
    """Case 26: the Garden Club's map of Bellwether Lane (plots 1-4 north side, 5-8 south side)."""
    PLOTS = {1: ("", ["roses", "delphinium"]), 2: ("Thistlewood", ["foxglove", "monkshood", "rhubarb"]),
             3: ("", ["tulips", "peonies"]), 4: ("Fairweather", ["foxglove", "boxwood"]),
             5: ("", ["daffodils", "hosta"]), 6: ("", ["lily of the valley", "ferns"]),
             7: ("Vickery", ["foxglove", "lilac"]), 8: ("", ["iris", "bleeding heart"])}
    out = []
    for n, (owner, plants) in PLOTS.items():
        c, south = (n - 1) % 4, n > 4
        x, y = 30 + c * 150, 196 if south else 22
        out.append(f'<rect x="{x}" y="{y}" width="140" height="118" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
                   f'<circle cx="{x + 18}" cy="{y + 18}" r="12" fill="{INK}"/>'
                   f'<text x="{x + 18}" y="{y + 23}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">{n}</text>'
                   f'<text x="{x + 38}" y="{y + 23}" font-size="11.5" font-weight="700">{owner.upper() if owner else "— ? —"}</text>')
        for k, pl in enumerate(plants):
            out.append(f'<text x="{x + 12}" y="{y + 52 + k * 20}" font-size="11.5">✿ {pl}</text>')
    return f"""<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="20" y="148" width="600" height="40" fill="{TINT}"/>
  <text x="320" y="173" text-anchor="middle" font-size="12" font-weight="700" letter-spacing="3">BELLWETHER LANE</text>
  <text x="30" y="172" font-size="11">← WEST</text><text x="610" y="172" text-anchor="end" font-size="11">EAST →</text>
  {''.join(out)}
</svg>"""


def green_paths():
    """Case 32: the roped paths of the Green for the egg hunt (not to scale; lengths in yards)."""
    N = {"Church": (90, 50), "Kettle": (540, 50), "Library": (90, 200), "Bandstand": (270, 150),
         "Memorial": (430, 175), "Town Hall": (300, 305), "Elm": (590, 255)}
    E = [("Church", "Library", 150), ("Church", "Bandstand", 200), ("Library", "Bandstand", 100), ("Library", "Town Hall", 200),
         ("Bandstand", "Memorial", 150), ("Bandstand", "Kettle", 200), ("Kettle", "Memorial", 100), ("Memorial", "Town Hall", 150),
         ("Kettle", "Elm", 150), ("Elm", "Town Hall", 250), ("Church", "Kettle", 300)]
    out = []
    for a, b, d in E:
        (x1, y1), (x2, y2) = N[a], N[b]
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2.2"/>')
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if {a, b} == {"Bandstand", "Memorial"}:
            out.append(f'<rect x="{mx - 16}" y="{my + 6}" width="32" height="7" fill="{INK}"/>'
                       f'<ellipse cx="{mx}" cy="{my - 4}" rx="7" ry="9" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>'
                       f'<text x="{mx}" y="{my + 28}" text-anchor="middle" font-size="10.5">bench · golden egg</text>')
            my -= 22
        out.append(f'<rect x="{mx - 18}" y="{my - 9}" width="36" height="16" rx="3" fill="#fff"/>'
                   f'<text x="{mx}" y="{my + 3}" text-anchor="middle" font-size="11" font-weight="700">{d}</text>')
    for n, (x, y) in N.items():
        out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>')
        ty = y - 14 if n in ("Church", "Kettle", "Bandstand") else y + 24
        tx = x - 34 if n == "Bandstand" else x + 30 if n == "Memorial" else x
        out.append(f'<text x="{tx}" y="{ty}" text-anchor="middle" font-size="11.5" font-weight="700" letter-spacing="0.5">{n.upper()}</text>')
    return f'<svg viewBox="0 0 640 335" xmlns="http://www.w3.org/2000/svg" {FONT}>{"".join(out)}</svg>'


def ball_field():
    """Case 37: the diamond at Tolliver Field, the first-base dugout and Benny's string."""
    H, F, S, T = (320, 300), (430, 190), (320, 80), (210, 190)     # home, first, second, third
    base = lambda p, lab, dx=0, dy=0: (f'<rect x="{p[0] - 8}" y="{p[1] - 8}" width="16" height="16" fill="#fff" stroke="{INK}" stroke-width="1.6" transform="rotate(45 {p[0]} {p[1]})"/>'
                                       f'<text x="{p[0] + dx}" y="{p[1] + dy}" text-anchor="middle" font-size="11" font-weight="700">{lab}</text>')
    # dugout: a long box beside the first-base line, behind a fence with one gap at its home-plate end
    return f"""<svg viewBox="0 0 640 360" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <path d="M320 300 L80 60 A340 340 0 0 1 560 60 Z" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="3 4"/>
  <polygon points="{H[0]},{H[1]} {F[0]},{F[1]} {S[0]},{S[1]} {T[0]},{T[1]}" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>
  <circle cx="320" cy="190" r="10" fill="#fff" stroke="{INK}" stroke-width="1.4"/>
  {base(H, "HOME", 0, 26)}{base(F, "1ST", 28, 4)}{base(S, "2ND", 0, -14)}{base(T, "3RD", -30, 4)}
  <text x="320" y="214" text-anchor="middle" font-size="10.5">mound</text>
  <rect x="420" y="296" width="190" height="34" fill="#fff" stroke="{INK}" stroke-width="2"/>
  <text x="515" y="349" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1">KETTLES’ DUGOUT</text>
  <line x1="442" y1="294" x2="610" y2="294" stroke="{INK}" stroke-width="3"/>
  <text x="560" y="288" text-anchor="middle" font-size="10.5">chain-link fence</text>
  <text x="426" y="284" text-anchor="middle" font-size="10.5" font-weight="700">gap</text>
  <circle cx="470" cy="313" r="6" fill="{INK}"/>
  <text x="482" y="317" font-size="10.5">coach’s seat</text>
  <line x1="470" y1="313" x2="{T[0]}" y2="{T[1]}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="7 4"/>
  <text x="18" y="350" font-size="10.5">- - -  Benny’s string: from the coach’s seat, out through the gap</text>
</svg>"""


def lake_walk():
    """Case 39: the Lake Walk, straight along the shore from the boat launch (barge just off it) to the point."""
    x = lambda ft: 40 + ft * 560 / 5500
    ticks = "".join(f'<line x1="{x(f):.1f}" y1="96" x2="{x(f):.1f}" y2="104" stroke="{INK}" stroke-width="1"/>'
                    f'<text x="{x(f):.1f}" y="118" text-anchor="middle" font-size="9.5">{f:,}</text>' for f in range(0, 5501, 550))
    bl = {"Orrin": 1650, "Dwight": 2750, "Celeste": 3300, "Reggie": 3850, "Mavis": 4950}
    blankets = "".join(f'<rect x="{x(f) - 9:.1f}" y="70" width="18" height="12" fill="{TINT}" stroke="{INK}" stroke-width="1.2"/>'
                       f'<text x="{x(f):.1f}" y="62" text-anchor="middle" font-size="10.5" font-weight="700">{n}</text>' for n, f in bl.items())
    v = x(3520)
    return f"""<svg viewBox="0 0 640 150" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <path d="M10 30 Q 200 18 330 26 T 630 22" fill="none" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>
  <text x="630" y="14" text-anchor="end" font-size="10" font-style="italic">Lake Tamsin</text>
  <rect x="{x(0) - 16:.1f}" y="30" width="32" height="12" fill="{INK}"/><text x="{x(0) + 22:.1f}" y="40" font-size="10.5" font-weight="700">barge</text>
  <line x1="{x(0):.1f}" y1="100" x2="{x(5500):.1f}" y2="100" stroke="{INK}" stroke-width="2.4"/>
  {ticks}{blankets}
  <path d="M{v - 5:.1f} 83 l10 10 m0 -10 l-10 10" stroke="{INK}" stroke-width="2"/>
  <text x="{v:.1f}" y="140" text-anchor="middle" font-size="10" font-style="italic">Ned (3,520 ft)</text>
  <line x1="{v:.1f}" y1="125" x2="{v:.1f}" y2="96" stroke="{INK}" stroke-width="0.7" stroke-dasharray="2 2"/>
  <text x="{x(0) - 4:.1f}" y="140" font-size="9.5" font-style="italic">boat launch · feet along the Walk</text>
</svg>"""


def regatta_map():
    """Case 40: the regatta course on Lake Tamsin, on a 100-yard grid (north is up)."""
    s, ox, oy = 25, 170, 312
    X = lambda gx: ox + gx * s
    Y = lambda gy: oy - gy * s
    grid = "".join(f'<line x1="{X(i)}" y1="{Y(0)}" x2="{X(i)}" y2="{Y(12)}" stroke="#bdbab5" stroke-width="0.6"/>' for i in range(13))
    grid += "".join(f'<line x1="{X(0)}" y1="{Y(j)}" x2="{X(12)}" y2="{Y(j)}" stroke="#bdbab5" stroke-width="0.6"/>' for j in range(13))
    nums = "".join(f'<text x="{X(i)}" y="{Y(0) + 13}" text-anchor="middle" font-size="9">{i}</text>' for i in range(0, 13, 2))
    nums += "".join(f'<text x="{X(0) - 8}" y="{Y(j) + 3}" text-anchor="end" font-size="9">{j}</text>' for j in range(0, 13, 2))
    P = {"F": (10, 2), "A": (2, 2), "B": (2, 8), "C": (10, 8), "D": (4, 11)}
    legs = [("F", "A"), ("A", "B"), ("B", "C"), ("C", "D"), ("D", "F")]
    def arrow(a, b):
        (x0, y0), (x1, y1) = P[a], P[b]
        mx, my = X(x0 + 0.7 * (x1 - x0)), Y(y0 + 0.7 * (y1 - y0))
        import math
        ang = math.degrees(math.atan2(Y(y1) - Y(y0), X(x1) - X(x0)))
        return (f'<line x1="{X(x0)}" y1="{Y(y0)}" x2="{X(x1)}" y2="{Y(y1)}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 3"/>'
                f'<path d="M-6 -4 L4 0 L-6 4 Z" fill="{INK}" transform="translate({mx + 0:.1f} {my:.1f}) rotate({ang:.1f}) translate(-14 0)"/>')
    out = "".join(arrow(a, b) for a, b in legs)
    lab = {"F": ("START / FINISH", 10, 16), "A": ("A", -12, 4), "B": ("B", -12, 4), "C": ("C", 12, 4), "D": ("D", 0, -10)}
    buoys = "".join(f'<circle cx="{X(x)}" cy="{Y(y)}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                    f'<text x="{X(x) + lab[k][1]}" y="{Y(y) + lab[k][2]}" text-anchor="{"start" if k == "F" else "middle"}" font-size="11" font-weight="700">{lab[k][0]}</text>'
                    for k, (x, y) in P.items())
    crib = f'<rect x="{X(6) - 5}" y="{Y(8) - 5}" width="10" height="10" fill="{TINT}" stroke="{INK}" stroke-width="1.4" transform="rotate(45 {X(6)} {Y(8)})"/>'
    crib += f'<text x="{X(6) + 8}" y="{Y(8) - 8}" font-size="10" font-style="italic">old crib</text>'
    return f"""<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" {FONT}>
  {grid}{nums}{out}{buoys}{crib}
  <text x="{X(12) + 16}" y="{Y(12) + 4}" font-size="10.5" font-weight="700">N ↑</text>
  <text x="{X(12) + 16}" y="{Y(10)}" font-size="10">one square</text><text x="{X(12) + 16}" y="{Y(10) + 13}" font-size="10">= 100 yards</text>
  <text x="{X(0) - 26}" y="{Y(12) + 4}" text-anchor="end" font-size="10" font-style="italic">Heron Point</text>
  <text x="{X(0) - 26}" y="{Y(12) + 17}" text-anchor="end" font-size="10" font-style="italic">(Dr. Ashby)</text>
</svg>"""


def parlor_map():
    """Case 46: The Scoop, from above. Three booths in a row along the north wall, high-backed benches back to back."""
    out = []
    for i, x0 in enumerate([90, 246, 402], start=1):
        # west bench, table, east bench
        out.append(f'<rect x="{x0}" y="40" width="26" height="90" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>')
        out.append(f'<rect x="{x0 + 40}" y="50" width="70" height="70" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
        out.append(f'<rect x="{x0 + 124}" y="40" width="26" height="90" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>')
        out.append(f'<text x="{x0 + 75}" y="90" text-anchor="middle" font-size="12" font-weight="700">Booth {i}</text>')
        out.append(f'<text x="{x0 + 13}" y="148" text-anchor="middle" font-size="10.5" font-weight="700">{i}W</text>')
        out.append(f'<text x="{x0 + 137}" y="148" text-anchor="middle" font-size="10.5" font-weight="700">{i}E</text>')
    # high backs where benches meet
    for xb in [243, 399]:
        out.append(f'<line x1="{xb}" y1="36" x2="{xb}" y2="134" stroke="{INK}" stroke-width="5"/>')
    stools = "".join(f'<circle cx="{x}" cy="232" r="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
                     f'<text x="{x}" y="236" text-anchor="middle" font-size="10.5" font-weight="700">{n}</text>'
                     for n, x in zip(range(1, 5), [190, 270, 350, 430]))
    victim = '<path d="M377 78 l12 12 m0 -12 l-12 12" stroke="#1c1a19" stroke-width="2.2"/>'
    return f"""<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <line x1="40" y1="34" x2="610" y2="34" stroke="{INK}" stroke-width="3"/>
  <text x="325" y="24" text-anchor="middle" font-size="10" font-style="italic">north wall · windows</text>
  {''.join(out)}{victim}
  <text x="300" y="185" text-anchor="middle" font-size="10" font-style="italic">aisle</text>
  <rect x="150" y="252" width="320" height="26" fill="{TINT}" stroke="{INK}" stroke-width="1.6"/>
  <text x="310" y="270" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1">COUNTER</text>
  {stools}
  <rect x="560" y="200" width="40" height="8" fill="{INK}"/><text x="580" y="222" text-anchor="middle" font-size="10">door</text>
  <text x="40" y="200" font-size="10">▮ high bench backs,</text><text x="40" y="214" font-size="10">shoulder height</text>
  <text x="40" y="232" font-size="10">✕ Mr. Whitby, on 2E</text>
</svg>"""


def rail_ticket():
    """Case 47: Wade Conroy's ticket, front, actual size-ish: printed stub, the stationmaster's date stamp, one punched hole."""
    return f"""<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="6" y="6" width="308" height="118" rx="6" fill="#fff" stroke="{INK}" stroke-width="1.8"/>
  <line x1="236" y1="6" x2="236" y2="124" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>
  <text x="20" y="30" font-size="10.5" font-weight="700" letter-spacing="1">TAMSIN VALLEY RAIL</text>
  <text x="20" y="50" font-size="13" font-family="Playfair MH, serif" font-weight="700">Tamsin Falls → Carver Junction</text>
  <text x="20" y="68" font-size="10">One way · any evening train this date · Adult</text>
  <g transform="rotate(-8 120 98)"><rect x="40" y="80" width="150" height="32" rx="4" fill="none" stroke="#6b6560" stroke-width="1.6"/>
  <text x="115" y="94" text-anchor="middle" font-size="9" fill="#6b6560" letter-spacing="1">TAMSIN FALLS DEPOT</text>
  <text x="115" y="107" text-anchor="middle" font-size="11" font-weight="700" fill="#6b6560">AUG 28 · 5:38 PM</text></g>
  <path d="M275 50 a20 20 0 1 0 0 34 a15 15 0 1 1 0 -34 z" fill="{INK}"/>
  <text x="275" y="110" text-anchor="middle" font-size="9">conductor</text>
</svg>"""
