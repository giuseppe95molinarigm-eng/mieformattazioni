"""Hand-drawn-style diagrams for the sample cases (pure SVG, grayscale)."""

INK = "#1c1a19"
FONT = 'font-family="Work MH, sans-serif"'
SERIF = 'font-family="Playfair MH, serif"'


def harvest_hall():
    tables = []
    for i in range(4):
        x = 70 + i * 140
        tables.append(f'<rect x="{x}" y="128" width="110" height="46" fill="#ecebe8" stroke="{INK}" stroke-width="1.4"/>'
                      f'<text x="{x + 55}" y="157" text-anchor="middle" {SERIF} font-weight="700" font-size="17">TABLE {i + 1}</text>'
                      f'<circle cx="{x + 55}" cy="196" r="9" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="2 2"/>')
    return f"""<svg viewBox="0 0 680 250" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="4" y="4" width="672" height="242" fill="none" stroke="{INK}" stroke-width="2"/>
  <rect x="190" y="4" width="300" height="56" fill="none" stroke="{INK}" stroke-width="1.2"/>
  <text x="340" y="24" text-anchor="middle" font-size="10" letter-spacing="2">STAGE</text>
  <rect x="270" y="32" width="140" height="20" fill="{INK}"/>
  <text x="340" y="46" text-anchor="middle" font-size="10" fill="#fff" letter-spacing="1">JUDGE KETTLEBY</text>
  {''.join(tables)}
  <text x="340" y="232" text-anchor="middle" font-size="9.5" letter-spacing="1.5">BAKERS STAND BEHIND THEIR TABLES (DOTTED CIRCLES)</text>
  <rect x="604" y="70" width="58" height="40" fill="none" stroke="{INK}" stroke-width="1.2"/>
  <text x="633" y="87" text-anchor="middle" font-size="9">TEA</text><text x="633" y="100" text-anchor="middle" font-size="9">URN · GUS</text>
  <rect x="18" y="70" width="58" height="40" fill="none" stroke="{INK}" stroke-width="1.2"/>
  <text x="47" y="87" text-anchor="middle" font-size="9">CIDER</text><text x="47" y="100" text-anchor="middle" font-size="9">MABEL</text>
  <path d="M300 246 v-10 M380 246 v-10" stroke="{INK}" stroke-width="1.2"/>
  <text x="340" y="244" text-anchor="middle" font-size="8">DOORS</text>
</svg>"""


def inn_plan():
    def room(x, y, w, h, label, sub="", shade=False, mark=False):
        fill = "#ecebe8" if shade else "none"
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
        s += f'<text x="{x + w / 2}" y="{y + h / 2 - (4 if sub else -4)}" text-anchor="middle" {SERIF} font-weight="700" font-size="13">{label}</text>'
        if sub:
            s += f'<text x="{x + w / 2}" y="{y + h / 2 + 12}" text-anchor="middle" font-size="9">{sub}</text>'
        if mark:
            s += f'<path d="M{x + w / 2 - 8} {y + 14} l16 16 M{x + w / 2 + 8} {y + 14} l-16 16" stroke="{INK}" stroke-width="2.4"/>'
        return s

    stairs = lambda x, y, w, h: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' +
                                 "".join(f'<line x1="{x}" y1="{y + k * h / 8}" x2="{x + w}" y2="{y + k * h / 8}" stroke="{INK}" stroke-width="0.6"/>' for k in range(1, 8)))
    g = f"""<svg viewBox="0 0 700 300" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <text x="160" y="14" text-anchor="middle" font-size="10" font-weight="700" letter-spacing="2.5">GROUND FLOOR</text>
  <text x="530" y="14" text-anchor="middle" font-size="10" font-weight="700" letter-spacing="2.5">SECOND FLOOR</text>
  {room(10, 24, 110, 130, "Dining Room", "chiming clock")}
  <rect x="38" y="104" width="44" height="26" rx="13" fill="none" stroke="{INK}" stroke-dasharray="3 2"/>
  <text x="60" y="121" text-anchor="middle" font-size="8">Larkins</text>
  {room(10, 154, 110, 116, "Parlor", "piano")}
  <line x1="30" y1="154" x2="100" y2="154" stroke="#fff" stroke-width="3"/>
  <text x="65" y="158" text-anchor="middle" font-size="7.5" font-style="italic">wide archway</text>
  {room(120, 24, 100, 100, "Kitchen")}
  <line x1="150" y1="24" x2="185" y2="24" stroke="#fff" stroke-width="3"/>
  <text x="168" y="20" text-anchor="middle" font-size="7.5">back door</text>
  <rect x="120" y="124" width="100" height="146" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <text x="170" y="250" text-anchor="middle" {SERIF} font-weight="700" font-size="12">Front Hall</text>
  {stairs(180, 132, 32, 78)}
  <text x="196" y="224" text-anchor="middle" font-size="8">stairs up</text>
  <rect x="128" y="176" width="40" height="18" fill="{INK}"/>
  <text x="148" y="189" text-anchor="middle" font-size="8.5" fill="#fff">DESK</text>
  <text x="148" y="206" text-anchor="middle" font-size="7.5">phone</text>
  <line x1="150" y1="270" x2="190" y2="270" stroke="#fff" stroke-width="3"/>
  <text x="170" y="284" text-anchor="middle" font-size="8">front door</text>
  {room(220, 24, 100, 246, "Room 2", "M. Pike")}

  {room(360, 24, 110, 130, "Room 4", "S. Arkwright")}
  {room(470, 24, 110, 130, "Room 6", "B. Quill", shade=True, mark=True)}
  {room(580, 24, 110, 130, "Room 5", "Mrs. Penn")}
  <rect x="360" y="154" width="330" height="40" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <text x="525" y="179" text-anchor="middle" font-size="9" letter-spacing="2">HALLWAY</text>
  {room(360, 194, 140, 76, "Room 7", "vacant")}
  {stairs(500, 194, 40, 76)}
  <text x="520" y="286" text-anchor="middle" font-size="8">stairs down</text>
  {room(540, 194, 150, 76, "Linen &amp; Bath")}
</svg>"""
    return g


def sugarhouse_map():
    return f"""<svg viewBox="0 0 700 230" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="696" height="226" fill="none" stroke="{INK}" stroke-width="1.4"/>
  <!-- village -->
  <circle cx="90" cy="150" r="58" fill="#ecebe8" stroke="{INK}" stroke-width="1"/>
  <text x="90" y="118" text-anchor="middle" font-size="9" letter-spacing="2" font-weight="700">VILLAGE</text>
  <rect x="58" y="134" width="14" height="12" fill="{INK}"/><text x="78" y="144" font-size="9">Copper Kettle</text>
  <rect x="58" y="160" width="14" height="12" fill="none" stroke="{INK}"/><text x="78" y="170" font-size="9">Library</text>
  <!-- road -->
  <path d="M148 150 C 260 150, 300 90, 400 92 S 560 80, 612 70" fill="none" stroke="{INK}" stroke-width="5"/>
  <path d="M148 150 C 260 150, 300 90, 400 92 S 560 80, 612 70" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="7 6"/>
  <text x="330" y="80" font-size="10" font-style="italic" transform="rotate(-6 330 80)">Sugarhouse Road (dead end)</text>
  <text x="300" y="140" font-size="9.5" font-weight="700">10 min by car</text>
  <!-- sugarhouse -->
  <path d="M612 82 l0 -26 l26 -18 l26 18 l0 26 z" fill="{INK}"/>
  <rect x="630" y="26" width="16" height="10" fill="{INK}"/>
  <text x="638" y="100" text-anchor="middle" {SERIF} font-weight="700" font-size="12">Vickery</text>
  <text x="638" y="114" text-anchor="middle" {SERIF} font-weight="700" font-size="12">Sugarhouse</text>
  <!-- grange -->
  <rect x="500" y="22" width="40" height="26" fill="none" stroke="{INK}" stroke-width="1.4"/>
  <text x="520" y="18" text-anchor="middle" font-size="9">Grange farm</text>
  <!-- szymanski -->
  <rect x="360" y="178" width="40" height="26" fill="none" stroke="{INK}" stroke-width="1.4"/>
  <text x="380" y="220" text-anchor="middle" font-size="9">Szymanski farm</text>
  <path d="M400 190 C 500 200, 590 180, 614 86" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="1 4" stroke-linecap="round"/>
  <text x="480" y="208" font-size="9.5" font-weight="700">12 min by snowmobile trail</text>
  <!-- compass -->
  <path d="M40 40 l6 -18 l6 18 l-6 -5 z" fill="{INK}"/><text x="46" y="54" text-anchor="middle" font-size="9">N</text>
</svg>"""


def town_map():
    def place(x, y, label, anchor="start", dx=9, dy=4):
        return (f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{INK}"/>'
                f'<text x="{x + (dx if anchor == "start" else -dx)}" y="{y + dy}" text-anchor="{anchor}" font-size="10.5">{label}</text>')
    return f"""<svg viewBox="0 0 700 380" xmlns="http://www.w3.org/2000/svg" {FONT}>
  <rect x="2" y="2" width="696" height="376" fill="none" stroke="{INK}" stroke-width="1.6"/>
  <!-- lake -->
  <path d="M520 20 C 610 20, 690 60, 680 120 C 672 170, 600 180, 560 150 C 520 120, 470 60, 520 20 z" fill="#e3e1de" stroke="{INK}" stroke-width="1.2"/>
  <text x="590" y="95" text-anchor="middle" {SERIF} font-style="italic" font-size="15">Lake Tamsin</text>
  <!-- river -->
  <path d="M560 150 C 520 210, 430 220, 380 250 S 250 330, 120 376" fill="none" stroke="#b9b3ad" stroke-width="14"/>
  <path d="M560 150 C 520 210, 430 220, 380 250 S 250 330, 120 376" fill="none" stroke="{INK}" stroke-width="0.8" stroke-dasharray="5 5"/>
  <text x="196" y="356" {SERIF} font-style="italic" font-size="13" transform="rotate(-22 196 356)">Tamsin River</text>
  <!-- main street -->
  <path d="M20 200 H 470" stroke="{INK}" stroke-width="4"/>
  <text x="40" y="192" font-size="9" letter-spacing="2">MAIN STREET</text>
  <!-- green -->
  <rect x="230" y="120" width="120" height="70" fill="#ecebe8" stroke="{INK}" stroke-width="1"/>
  <circle cx="290" cy="155" r="9" fill="none" stroke="{INK}" stroke-width="1.2"/>
  <text x="290" y="137" text-anchor="middle" {SERIF} font-weight="700" font-size="12">The Green</text>
  <text x="290" y="180" text-anchor="middle" font-size="8.5">Founders' Gazebo</text>
  {place(210, 110, "Town Hall", "end")}
  {place(370, 110, "Public Library")}
  {place(370, 180, "Copper Kettle Diner")}
  {place(210, 180, "Gazette Office", "end")}
  {place(130, 225, "Fairweather Antiques")}
  {place(300, 225, "Ashby Clinic")}
  {place(430, 225, "Harvest Hall")}
  <!-- bridge -->
  <rect x="352" y="252" width="40" height="18" fill="#fff" stroke="{INK}" stroke-width="1.6" transform="rotate(-28 372 261)"/>
  <text x="404" y="290" font-size="10.5">Covered Bridge &amp; Old Mill</text>
  <!-- rail -->
  <path d="M20 60 H 480" stroke="{INK}" stroke-width="1.2"/>
  <path d="M20 60 H 480" stroke="{INK}" stroke-width="6" stroke-dasharray="1 9"/>
  <text x="60" y="50" font-size="9" letter-spacing="2">RAILROAD TO CARVER FALLS</text>
  {place(160, 75, "Depot")}
  <!-- inn -->
  {place(470, 140, "Hollow Pines Inn", "end")}
  <!-- larkspur -->
  <path d="M110 200 V 330" stroke="{INK}" stroke-width="2"/>
  <text x="102" y="300" font-size="9" letter-spacing="1.5" transform="rotate(-90 102 300)">LARKSPUR LANE</text>
  <path d="M118 272 l12 -10 l12 10 v14 h-24 z" fill="{INK}"/>
  <text x="150" y="276" font-size="10.5" font-weight="700">No. 14 — Marsh House</text>
  <text x="150" y="289" font-size="9.5" font-style="italic">(yours now)</text>
  <!-- sugarhouse road -->
  <path d="M470 200 C 560 210, 620 250, 680 300" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="8 4"/>
  <text x="560" y="250" font-size="9" letter-spacing="1" transform="rotate(26 560 250)">SUGARHOUSE ROAD</text>
  <path d="M664 330 l12 -14 l12 14 v12 h-24 z" fill="{INK}"/>
  <text x="660" y="362" text-anchor="end" font-size="10.5">Vickery Sugarhouse</text>
  <path d="M40 330 l6 -18 l6 18 l-6 -5 z" fill="{INK}"/><text x="46" y="344" text-anchor="middle" font-size="9">N</text>
</svg>"""
