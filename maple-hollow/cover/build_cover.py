"""Full paperback wrap for Murder in Tamsin Falls (ShelfPublisher template).

Trim 8.5 x 11 in, 286 pages, white paper, spine 0.644 in, bleed 0.125 in.
Whole sheet: 17.894 x 11.25 in = back (incl. left bleed) | spine | front (incl. right bleed).

    python3 cover/build_cover.py            -> cover/Tamsin_Falls_Cover.pdf + preview PNG
    python3 cover/build_cover.py --guides   -> same, with trim / fold / safe / barcode guides drawn
"""
import sys
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent / "layout" / "fonts").as_uri()
GUIDES = "--guides" in sys.argv

BLEED, TRIM_W, TRIM_H, SPINE = 0.125, 8.5, 11.0, 0.644
SHEET_W = 2 * TRIM_W + SPINE + 2 * BLEED          # 17.894
SHEET_H = TRIM_H + 2 * BLEED                      # 11.25
BACK_W = TRIM_W + BLEED                           # 8.625: back panel incl. left bleed
SPINE_X = BACK_W
FRONT_X = BACK_W + SPINE
# Barcode zone from the template: 2.0 x 1.2 in, bottom right of the back panel. Kept empty.
BAR = dict(x=6.37, y=9.68, w=2.0, h=1.2)

LEAF = ("M12 1 L13.7 5.3 L16.4 4 L15.5 8.7 L19.6 6.8 L18.7 9.7 L22.6 10.3 L19.1 13.3 L20.2 15.2 "
        "L14.5 14.7 L13.1 17.4 L12.6 23 L11.4 23 L10.9 17.4 L9.5 14.7 L3.8 15.2 L4.9 13.3 L1.4 10.3 "
        "L5.3 9.7 L4.4 6.8 L8.5 8.7 L7.6 4 L10.3 5.3 Z")
CREAM, RED, GOLD = "#f3e8d2", "#c0392b", "#d6a64a"


def icon(kind):
    s = f'fill="none" stroke="{CREAM}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"'
    body = {
        "Logic grids": '<rect x="2.5" y="2.5" width="19" height="19"/><path d="M8.8 2.5v19M15.2 2.5v19M2.5 8.8h19M2.5 15.2h19"/>'
                       '<path d="M4.3 4.3l2.7 2.7M7 4.3l-2.7 2.7"/><circle cx="12" cy="12" r="1.6" fill="' + CREAM + '"/>',
        "Timelines": '<path d="M1.5 12h21"/><path d="M4 8v8M10 9v6M16 9v6M20.5 8v8"/><circle cx="13" cy="12" r="2.4" fill="' + CREAM + '"/>',
        "Alibis": '<circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.8 2.4"/>',
        "Maps": '<path d="M12 21.5s6.8-7 6.8-12.2a6.8 6.8 0 0 0-13.6 0C5.2 14.5 12 21.5 12 21.5z"/><circle cx="12" cy="9.3" r="2.5"/>',
        "Witnesses": '<path d="M3 4.5h18v11.5H10l-5 4v-4H3z"/><path d="M8 10.2h.01M12 10.2h.01M16 10.2h.01" stroke-width="2.6"/>',
        "Evidence": '<path d="M7 3.5h7.5L19 8v12.5H7z"/><path d="M14.5 3.5V8H19"/><path d="M9.8 12h6.4M9.8 15h6.4M9.8 18h4"/>',
    }[kind]
    return f'<svg viewBox="0 0 24 24" {s}>{body}</svg>'


def leaf(color=RED, cls="leaf"):
    return f'<svg class="{cls}" viewBox="0 0 24 24"><path d="{LEAF}" fill="{color}"/></svg>'


def brush(color=RED, cls="brush"):
    return (f'<svg class="{cls}" viewBox="0 0 400 24" preserveAspectRatio="none" fill="{color}">'
            '<path d="M3 13 C 40 8, 110 6.5, 190 7 C 270 7.5, 330 5, 397 8 L 394 11 C 360 12, 372 13.5, 330 14.5 '
            'C 260 16, 210 15, 150 16.5 C 90 18, 50 19.5, 8 18.5 C 4 17, 2 15, 3 13 Z"/>'
            '<path d="M14 20.5 C 60 20, 120 18.6, 180 18.2 L 178 19.4 C 120 20.2, 70 21.6, 16 22 Z"/>'
            '<path d="M210 5.2 C 260 4.4, 320 3.2, 380 4.4 L 376 5.4 C 320 4.8, 270 5.8, 212 6.2 Z"/>'
            '<path d="M340 15.5 C 360 15, 380 14.2, 392 13.6 L 390 14.8 C 372 15.6, 356 16.2, 342 16.6 Z"/></svg>')


def sprig(flip=False, color=CREAM):
    tr = ' transform="translate(64 0) scale(-1 1)"' if flip else ""
    leaves = "".join(
        f'<path d="M{x} 8 q 3 -5 7 -5 q -3 5 -7 5 z M{x} 8 q 3 5 7 5 q -3 -5 -7 -5 z"/>' for x in (14, 26, 38))
    return (f'<svg class="sprig" viewBox="0 0 64 16"><g{tr} fill="{color}" stroke="{color}" stroke-width="0.8">'
            f'<path d="M2 8 H 60" fill="none"/>{leaves}<path d="M56 4 L62 8 L56 12" fill="none"/></g></svg>')


def kettle(color=CREAM, cls="kettle"):
    """Crooked Kettle Press mark: a little kettle, knocked eight degrees off true."""
    return (f'<svg class="{cls}" viewBox="2 2 68 58" fill="none" stroke="{color}" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round"><g transform="rotate(-8 32 34)">'
            '<path d="M14 52 C 10 42, 13 30, 22 25 L 42 25 C 51 30, 54 42, 50 52 Z"/>'
            '<path d="M12 52 H 52"/>'
            '<path d="M22 25 C 22 19, 42 19, 42 25"/><circle cx="32" cy="17.5" r="2.4"/>'
            '<path d="M18 30 C 14 18, 50 18, 46 30" stroke-width="2"/>'
            '<path d="M48 40 C 54 38, 57 33, 60 28 L 62 30 C 59 36, 56 43, 50 46"/>'
            '<path d="M60 22 c -2.5 -3 2.5 -5.5 0 -9 M65.5 24 c -2.5 -3 2.5 -5.5 0 -9" stroke-width="1.5"/></g></svg>')


BULLETS = [
    ("50 original cases.", "Across one year in Tamsin Falls, from the Harvest Fair to the Founders’ Day Gala"),
    ("Six kinds of deduction.", "No two evenings feel alike"),
    ("Difficulty that climbs.", "Season by season, one maple leaf at a time, from a cozy warm-up to genuinely devious"),
    ("Every clue is on the page.", "No trivia, no trick knowledge, and every case checked to have exactly one answer"),
    ("Stuck? Ask Mabel.", "Two gentle hints per case, before you peek at the answer"),
    ("Full solutions.", "The reasoning laid out step by step, so you see exactly where it turned"),
]

CSS = f"""
@font-face {{ font-family: "Bask"; src: url("{FONTS}/static/LibreBaskerville-400.ttf"); font-weight: 400; }}
@font-face {{ font-family: "Bask"; src: url("{FONTS}/static/LibreBaskerville-700.ttf"); font-weight: 700; }}
@font-face {{ font-family: "Bask"; src: url("{FONTS}/static/LibreBaskerville-Italic-400.ttf"); font-style: italic; }}
@font-face {{ font-family: "Play"; src: url("{FONTS}/static/PlayfairDisplay-700.ttf"); font-weight: 700; }}
@font-face {{ font-family: "Play"; src: url("{FONTS}/static/PlayfairDisplay-Italic-400.ttf"); font-style: italic; font-weight: 400; }}
@font-face {{ font-family: "Play"; src: url("{FONTS}/static/PlayfairDisplay-Italic-700.ttf"); font-style: italic; font-weight: 700; }}
@font-face {{ font-family: "Play"; src: url("{FONTS}/static/PlayfairDisplay-Italic-900.ttf"); font-style: italic; font-weight: 900; }}
@font-face {{ font-family: "Cinz"; src: url("{FONTS}/static/Cinzel-400.ttf"); font-weight: 400; }}
@font-face {{ font-family: "Cinz"; src: url("{FONTS}/static/Cinzel-700.ttf"); font-weight: 700; }}
@font-face {{ font-family: "Cinz"; src: url("{FONTS}/static/Cinzel-900.ttf"); font-weight: 900; }}
@font-face {{ font-family: "Deco"; src: url("{FONTS}/CinzelDecorative-Black.ttf"); font-weight: 900; }}
@font-face {{ font-family: "Type"; src: url("{FONTS}/SpecialElite-Regular.ttf"); }}

@page {{ size: {SHEET_W}in {SHEET_H}in; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {SHEET_W}in; height: {SHEET_H}in; }}
body {{ position: relative; overflow: hidden; background: #0a2432; color: {CREAM};
        -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.abs {{ position: absolute; }}
.bg {{ left: 0; top: 0; width: {FRONT_X + 0.05}in; height: {SHEET_H}in; object-fit: cover; }}
.front {{ left: {FRONT_X}in; top: 0; width: {TRIM_W + BLEED}in; height: {SHEET_H}in; object-fit: cover; }}

/* ---------- back ---------- */
.back {{ left: {BLEED}in; top: {BLEED}in; width: {TRIM_W}in; height: {TRIM_H}in; }}
.kicker {{ position: absolute; left: 0.5in; right: 0.5in; top: 0.62in; text-align: center; font: 700 8.6pt "Cinz";
           letter-spacing: 0.34em; color: {GOLD}; }}
.kicker .sprig {{ width: 0.55in; height: 0.14in; vertical-align: middle; margin: 0 0.12in; }}
h1 {{ position: absolute; left: 0.5in; right: 0.5in; top: 0.92in; text-align: center;
      font: italic 900 33pt/1.08 "Play"; color: {CREAM}; text-shadow: 0 2px 6px rgba(0,0,0,.45); }}
h1 .red {{ color: #e2553f; }}
.back .brush.top {{ position: absolute; left: 2.15in; width: 4.2in; height: 0.2in; top: 2.12in; opacity: .95; }}

.blurb {{ position: absolute; left: 0.62in; top: 2.55in; width: 4.05in;
          font: 400 10.3pt/1.52 "Bask"; color: {CREAM}; hyphens: manual; }}
.blurb p {{ margin-bottom: 0.1in; }}
.blurb .lead::first-letter {{ font: 700 33pt/0.8 "Play"; float: left; margin: 0.05in 0.07in 0 0; color: #e2553f; }}
.blurb em {{ font-style: italic; }}
.blurb .shoebox {{ font: 10.5pt "Type"; letter-spacing: .02em; color: #fff7e6; white-space: nowrap; }}
.blurb .turn {{ font: italic 700 12.4pt/1.35 "Play"; color: {CREAM}; margin-top: 0.06in; }}

.pages {{ position: absolute; left: 4.95in; top: 2.45in; width: 3.2in; height: 3.9in; }}
.pages img {{ position: absolute; width: 2.5in; height: 3.235in;
              box-shadow: 0 0.04in 0.05in rgba(0,0,0,.35), 0 0.16in 0.32in rgba(0,0,0,.55); }}
.pages .p1 {{ left: 0; top: 0.05in; transform: rotate(-6deg); }}
.pages .p2 {{ left: 0.6in; top: 0.36in; transform: rotate(4deg); }}
.pages .clip {{ position: absolute; left: 1.36in; top: 0.16in; width: 0.36in; height: 0.62in; transform: rotate(4deg); }}
.pages .cap {{ position: absolute; left: 0.1in; top: 3.72in; width: 3.1in; text-align: center;
               font: italic 8.6pt/1.3 "Bask"; color: #cdbfa5; }}

.inside {{ position: absolute; left: 0.62in; right: 0.62in; top: 6.74in; }}
.inside .hd {{ text-align: center; font: 700 9.6pt "Cinz"; letter-spacing: .3em; color: {GOLD}; }}
.inside .hd .sprig {{ width: 0.62in; height: 0.15in; vertical-align: middle; margin: 0 0.14in; }}
.types {{ display: flex; justify-content: space-between; margin: 0.15in 0.12in 0.04in; }}
.types div {{ width: 1.02in; text-align: center; font: 700 7.2pt "Cinz"; letter-spacing: .12em; color: {CREAM}; }}
.types svg {{ display: block; width: 0.36in; height: 0.36in; margin: 0 auto 0.06in; }}
.rule {{ height: 1px; background: linear-gradient(90deg, transparent, rgba(214,166,74,.7), transparent); margin: 0.13in 0 0.15in; }}
.feat {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 0.34in; row-gap: 0.11in; }}
.feat div {{ position: relative; padding-left: 0.25in; font: 400 8.9pt/1.42 "Bask"; color: #e9dec7; }}
.feat b {{ font: 700 9.2pt "Bask"; color: {CREAM}; }}
.feat .leaf {{ position: absolute; left: 0; top: 0.02in; width: 0.15in; height: 0.15in; }}

.tag {{ position: absolute; left: 0.62in; top: 9.6in; width: 5.3in; }}
.tag .l1 {{ font: italic 700 15.5pt/1.15 "Play"; color: {CREAM}; }}
.tag .l1 b {{ font-weight: 900; color: #e2553f; }}
.tag .brush {{ display: block; width: 3.6in; height: 0.13in; margin: 0.05in 0 0.15in; }}
.imprint {{ display: flex; align-items: center; gap: 0.1in; }}
.imprint .kettle {{ width: 0.5in; height: 0.47in; }}
.imprint .nm {{ font: 700 8.4pt/1.25 "Cinz"; letter-spacing: .2em; color: {CREAM}; }}
.imprint .nm small {{ display: block; font: 400 6.8pt "Cinz"; letter-spacing: .26em; color: #bfb197; }}
.imprint .cat {{ margin-left: 0.22in; padding-left: 0.18in; border-left: 1px solid rgba(214,166,74,.55);
                 font: 700 7.2pt/1.5 "Cinz"; letter-spacing: .2em; color: #bfb197; }}

/* ---------- spine ---------- */
.spine {{ left: {SPINE_X}in; top: 0; width: {SPINE}in; height: {SHEET_H}in; }}
.spine .run {{ position: absolute; left: 50%; top: 50%; width: 9.6in; height: {SPINE}in;
               transform: translate(-50%, -50%) rotate(90deg); display: flex; align-items: center; justify-content: center; }}
.spine .t {{ font: 900 19pt "Deco"; letter-spacing: .02em; color: {CREAM}; white-space: nowrap; }}
.spine .t .in {{ font: 700 11pt "Cinz"; letter-spacing: .2em; color: #e2553f; margin: 0 0.1in; vertical-align: 0.04in; }}
.spine .leaf {{ width: 0.17in; height: 0.17in; margin: 0 0.24in; }}
.spine .a {{ font: 700 10.5pt "Cinz"; letter-spacing: .24em; color: {CREAM}; white-space: nowrap; }}
.spine .num {{ position: absolute; left: 0; width: {SPINE}in; top: 0.62in; text-align: center; font: 900 17pt "Deco"; color: #e2553f; }}
.spine .num small {{ display: block; font: 700 5.4pt "Cinz"; letter-spacing: .18em; color: {CREAM}; margin-top: -0.02in; }}
.spine .leaf.foot {{ position: absolute; left: {(SPINE - 0.24) / 2}in; bottom: 0.62in; width: 0.24in; height: 0.24in; margin: 0; }}

/* ---------- front additions ---------- */
.author {{ left: {FRONT_X + 4.25 + 0.137 - 1.75}in; width: 3.5in; height: 0.5in; top: 10.2in; }}
.author svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.author span {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
                font: 700 16pt "Cinz"; letter-spacing: .22em; padding-left: .22em; color: {CREAM}; }}

/* ---------- guides (proof only) ---------- */
.g {{ position: absolute; pointer-events: none; }}
"""


def plaque_svg(w=370, h=56):
    """Banner in the style of the front cover's series plaque: notched corners, double cream rule."""
    def notched(inset, r):
        x0, y0, x1, y1 = inset, inset, w - inset, h - inset
        return (f"M{x0 + r} {y0} H{x1 - r} A{r} {r} 0 0 0 {x1} {y0 + r} V{y1 - r} A{r} {r} 0 0 0 {x1 - r} {y1} "
                f"H{x0 + r} A{r} {r} 0 0 0 {x0} {y1 - r} V{y0 + r} A{r} {r} 0 0 0 {x0 + r} {y0} Z")
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none">'
            f'<path d="{notched(1.5, 9)}" fill="#0b1d29" fill-opacity=".93" stroke="{CREAM}" stroke-width="2.2"/>'
            f'<path d="{notched(6, 7)}" fill="none" stroke="{CREAM}" stroke-width="0.9"/>'
            f'<circle cx="24" cy="{h / 2}" r="2.2" fill="{CREAM}"/><circle cx="{w - 24}" cy="{h / 2}" r="2.2" fill="{CREAM}"/>'
            '</svg>')


def guides():
    out = []
    line = lambda **k: out.append('<div class="g" style="' + ";".join(f"{a.replace('_', '-')}:{v}" for a, v in k.items()) + '"></div>')
    # trim
    line(left=f"{BLEED}in", top=f"{BLEED}in", width=f"{SHEET_W - 2 * BLEED}in", height=f"{TRIM_H}in", border="1px solid #ff00ff")
    # spine folds
    for x in (SPINE_X, FRONT_X):
        line(left=f"{x}in", top="0", width="0", height=f"{SHEET_H}in", border_left="1px dashed #00e5ff")
    # safe areas (0.125 in inside trim and folds)
    for x0, x1 in ((BLEED + .125, SPINE_X - .125), (FRONT_X + .125, SHEET_W - BLEED - .125)):
        line(left=f"{x0}in", top=f"{BLEED + .125}in", width=f"{x1 - x0}in", height=f"{TRIM_H - .25}in", border="1px dotted #7cff00")
    line(left=f"{BAR['x']}in", top=f"{BAR['y']}in", width=f"{BAR['w']}in", height=f"{BAR['h']}in", border="1px solid #ffeb3b",
         background="rgba(255,235,59,.18)")
    return "\n".join(out)


def html():
    types = "".join(f"<div>{icon(k)}{k}</div>" for k in ("Logic grids", "Timelines", "Alibis", "Maps", "Witnesses", "Evidence"))
    feats = "".join(f"<div>{leaf()}<b>{a}</b> {b}.</div>" for a, b in BULLETS)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<img class="abs bg" src="assets/bg_back.jpg">
<img class="abs front" src="assets/front.jpg">

<div class="abs back">
  <div class="kicker">{sprig()}A Tamsin Falls Casebook{sprig(True)}</div>
  <h1>Everyone agreed it was peaceful.<br><span class="red">Winnie’s notes disagree.</span></h1>
  {brush(cls="brush top")}

  <div class="blurb">
    <p class="lead">Tamsin Falls, pop. 2,317: one traffic light, one diner, one covered bridge, and far more murders
    than a town this size should ever allow.</p>
    <p>You’ve come to settle the estate of your great-aunt Winnie, town clerk for forty-one years, author of the Gazette’s
    Sunday crossword, who died last Halloween in her armchair. You inherit her house, her disapproving orange
    cat, and a shoebox labeled <span class="shoebox">THINGS THAT DON’T ADD UP</span>.</p>
    <p>Within a week, Chief Hazel Dunmore is at your door with a case. Then another. Then forty-eight more:
    poisoned tea at the Harvest Fair pie contest, footprints in the first snow, a body on the covered bridge, a forged letter under
    a black light.</p>
    <p class="turn">Solve them all, and Winnie’s last puzzle will be waiting for you.</p>
  </div>

  <div class="pages">
    <img class="p1" src="assets/page31.jpg">
    <img class="p2" src="assets/page32.jpg">
    <div class="cap">From Case 6, “Death on the Covered Bridge.”<br>Who stood where, and who pushed Orrin Pell?</div>
  </div>

  <div class="inside">
    <div class="hd">{sprig()}Inside the Casebook{sprig(True)}</div>
    <div class="types">{types}</div>
    <div class="rule"></div>
    <div class="feat">{feats}</div>
  </div>

  <div class="tag">
    <div class="l1">50 cases. One year. <b>One hidden killer.</b></div>
    {brush()}
    <div class="imprint"><div class="nm">Lucid Page Media<small>Hamburg</small></div>
      <div class="cat">Puzzles &amp; Games<br>Mystery</div></div>
  </div>
</div>

<div class="abs spine">
  <div class="num">50<small>Cases</small></div>
  <div class="run"><span class="t">Murder<span class="in">in</span>Tamsin Falls</span>{leaf()}<span class="a">Mabel Quinnell</span></div>
  {leaf(cls="leaf foot")}
</div>

<div class="abs author">{plaque_svg()}<span>Mabel Quinnell</span></div>
{guides() if GUIDES else ""}
</body></html>"""


def main():
    import json
    import subprocess
    name = "Tamsin_Falls_Cover_guides" if GUIDES else "Tamsin_Falls_Cover"
    src = HERE / f"{name}.html"
    src.write_text(html(), encoding="utf-8")
    check = """() => {
      const ppi = 96, out = [];
      const safe = {l: %f*ppi, r: %f*ppi, t: %f*ppi, b: %f*ppi};
      const bar = {l: %f*ppi, t: %f*ppi};
      for (const el of document.querySelectorAll('.back > *, .blurb p, .feat div, .tag > *, .pages .cap')) {
        const r = el.getBoundingClientRect();
        if (r.left < safe.l - 1 || r.right > safe.r + 1 || r.top < safe.t - 1 || r.bottom > safe.b + 1)
          out.push('outside safe: ' + el.className + ' ' + JSON.stringify([r.left/ppi, r.top/ppi, r.right/ppi, r.bottom/ppi].map(v => v.toFixed(2))));
        if (r.right > bar.l && r.bottom > bar.t) out.push('in barcode zone: ' + el.className);
      }
      return out; }""" % (BLEED + .25, SPINE_X - .25, BLEED + .25, SHEET_H - BLEED - .25, BAR["x"] - .1, BAR["y"] - .1)
    js = f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const pg = await b.newPage({{viewport: {{width: {int(SHEET_W * 96)}, height: {int(SHEET_H * 96)}}}}});
  await pg.goto({json.dumps(src.as_uri())});
  await pg.waitForLoadState('networkidle');
  await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({{path: {json.dumps(str(HERE / (name + '.pdf')))}, width: '{SHEET_W}in', height: '{SHEET_H}in', printBackground: true}});
  await pg.screenshot({{path: {json.dumps(str(HERE / (name + '_preview.png')))}}});
  console.log(JSON.stringify(await pg.evaluate({check})));
  await b.close();
}})();"""
    res = subprocess.run(["node", "-e", js], capture_output=True, text=True, cwd=HERE.parent / "layout")
    if res.returncode:
        sys.exit(res.stderr)
    # Chromium rounds the sheet to whole CSS pixels: pin the boxes to the exact template size
    # (the sliver it trims is outer bleed on the front's right edge).
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    pdf = HERE / f"{name}.pdf"
    r, w = PdfReader(pdf), PdfWriter()
    for pg in r.pages:
        box = RectangleObject([0, 0, round(SHEET_W * 72, 3), round(SHEET_H * 72, 3)])
        pg.mediabox = box; pg.cropbox = box; pg.trimbox = box; pg.bleedbox = box
        w.add_page(pg)
    with open(pdf, "wb") as f:
        w.write(f)
    bad = json.loads(res.stdout.strip().splitlines()[-1])
    print("\n".join(bad) or "back: everything inside the safe area, barcode zone clear")
    print("wrote", HERE / f"{name}.pdf")


if __name__ == "__main__":
    main()
