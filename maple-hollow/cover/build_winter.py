"""Winter paperback wrap for Murder in Tamsin Falls, on ShelfPublisher's own template
(cover-template-9783692969367.pdf): 8.5 x 11 trim, 286 pages, White 50 lb / 74 gsm,
spine 15.24 mm (0.600 in), bleed 3.175 mm (0.125 in). Sheet 453.393 x 285.75 mm = 17.850 x 11.250 in.

The art is two text-free paintings (back, front); every word on the cover is typeset here,
in the interior's fonts, so nothing is AI lettering.

    python3 cover/prep_winter.py            # crop / upscale the paintings into cover/assets
    python3 cover/build_winter.py           # -> cover/Tamsin_Falls_Cover_Winter.pdf + preview
    python3 cover/build_winter.py --guides  # same with trim, folds, safe area and barcode field drawn
"""
import json
import pathlib
import subprocess
import sys

from build_cover import icon, brush, sprig, plaque_svg  # shared ornaments

HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent / "layout" / "fonts").as_uri()
GUIDES = "--guides" in sys.argv

BLEED, TRIM_W, TRIM_H, SPINE = 0.125, 8.5, 11.0, 0.600
SHEET_W = 2 * TRIM_W + SPINE + 2 * BLEED          # 17.850
SHEET_H = TRIM_H + 2 * BLEED                      # 11.250
SPINE_X = TRIM_W + BLEED                          # 8.625
FRONT_X = SPINE_X + SPINE                         # 9.225
SAFE = 0.25                                       # from trim and from the folds (template)
SPINE_EDGE = 0.0625                               # spine strips that can slip onto the covers
BAR = dict(x=6.27, y=9.43, w=1.75, h=1.297)       # barcode field (44.45 x 32.93 mm), measured on the template

CREAM, RED, GOLD, NAVY = "#f5efe3", "#b8352c", "#d9b45e", "#0e1a33"

SNOW = ('<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round">'
        '<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/>'
        '<path d="M9.5 3.5L12 6l2.5-2.5M9.5 20.5L12 18l2.5 2.5M3.6 10.3l3.4-.9-.9-3.4M20.4 13.7l-3.4.9.9 3.4'
        'M3.6 13.7l3.4.9-.9 3.4M20.4 10.3l-3.4-.9.9-3.4" stroke-width="1.3"/></svg>')


def snow(cls="snow", c=CREAM):
    return SNOW.format(cls=cls, c=c)


BULLETS = [
    ("50 original cases", "across one year in town"),
    ("Six kinds of deduction,", "from grids to alibis"),
    ("Difficulty that climbs", "season by season"),
    ("Every clue on the page,", "one answer each"),
    ("Stuck? Ask Mabel:", "two hints per case"),
    ("Full solutions", "explained step by step"),
]

CSS = f"""
@font-face {{ font-family: "Bask"; src: url("{FONTS}/static/LibreBaskerville-400.ttf"); font-weight: 400; }}
@font-face {{ font-family: "Bask"; src: url("{FONTS}/static/LibreBaskerville-700.ttf"); font-weight: 700; }}
@font-face {{ font-family: "Bask"; src: url("{FONTS}/static/LibreBaskerville-Italic-400.ttf"); font-style: italic; }}
@font-face {{ font-family: "Play"; src: url("{FONTS}/static/PlayfairDisplay-700.ttf"); font-weight: 700; }}
@font-face {{ font-family: "Play"; src: url("{FONTS}/static/PlayfairDisplay-900.ttf"); font-weight: 900; }}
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
body {{ position: relative; overflow: hidden; background: {NAVY}; color: {CREAM};
        -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.abs {{ position: absolute; }}
.art-back {{ left: 0; top: 0; width: {SPINE_X + 0.04}in; height: {SHEET_H}in; }}
.art-spine {{ left: {SPINE_X - 0.02}in; top: 0; width: {SPINE + 0.04}in; height: {SHEET_H}in; }}
.art-front {{ left: {FRONT_X - 0.02}in; top: 0; width: {SHEET_W - FRONT_X + 0.02}in; height: {SHEET_H}in; }}
.glow {{ text-shadow: 0 0 0.06in rgba(6,12,28,.9), 0 0.02in 0.08in rgba(6,12,28,.85); }}

/* ---------- front ---------- */
.front {{ left: {FRONT_X}in; top: 0; width: {TRIM_W + BLEED}in; height: {SHEET_H}in; }}
.front .series {{ position: absolute; left: 1.55in; width: 5.4in; top: 3.3in; height: 0.42in; }}
.front .series svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.front .series span {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
                       font: 700 11.5pt "Cinz"; letter-spacing: .2em; padding-left: .2em; color: {CREAM}; }}
.front .t1, .front .t3 {{ position: absolute; left: 0.3in; width: 7.9in; text-align: center; font-family: "Deco"; font-weight: 900;
                          color: {CREAM}; line-height: 1; white-space: nowrap; }}
.front .t1 {{ top: 3.86in; font-size: 92pt; letter-spacing: .01em; }}
.front .t3 {{ top: 5.12in; font-size: 62pt; }}
.front .brush1 {{ position: absolute; left: 1.0in; width: 6.5in; height: 0.3in; top: 5.86in; opacity: .95; }}
.front .t2 {{ position: absolute; left: 1.5in; width: 5.5in; top: 4.86in; display: flex; justify-content: center; align-items: center;
              gap: 0.16in; font: italic 700 25pt "Play"; color: {CREAM}; }}
.front .t2 .sprig {{ width: 0.75in; height: 0.19in; }}
.front .fifty {{ position: absolute; left: 1.45in; width: 5.6in; top: 6.15in; height: 0.86in; }}
.front .fifty svg.pl {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.front .fifty .in {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 0.16in; }}
.front .fifty .n {{ font: 900 46pt/1 "Play"; color: {RED}; }}
.front .fifty .w {{ font: 700 15.5pt/1.12 "Cinz"; letter-spacing: .06em; color: {NAVY}; }}
.front .author {{ position: absolute; left: 2.05in; width: 4.4in; top: 7.3in; height: 0.52in; }}
.front .author svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.front .author span {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
                       font: 700 17pt "Cinz"; letter-spacing: .24em; padding-left: .24em; color: {CREAM}; }}

/* ---------- back ---------- */
.back {{ left: {BLEED}in; top: {BLEED}in; width: {TRIM_W}in; height: {TRIM_H}in; }}
.kicker {{ position: absolute; left: 0.6in; right: 0.6in; top: 0.42in; text-align: center; font: 700 8.8pt "Cinz";
           letter-spacing: .32em; color: {GOLD}; }}
.kicker .snow {{ width: 0.15in; height: 0.15in; vertical-align: -0.02in; margin: 0 0.12in; }}
h1 {{ position: absolute; left: 0.5in; right: 0.5in; top: 0.7in; text-align: center;
      font: italic 900 29pt/1.1 "Play"; color: {CREAM}; }}
h1 .red {{ color: #e0574a; }}
.back .brush.top {{ position: absolute; left: 2.35in; width: 3.8in; height: 0.17in; top: 1.73in; }}
.blurb {{ position: absolute; left: 0.5in; top: 1.98in; width: 4.5in; font: 400 9.7pt/1.47 "Bask"; color: {CREAM}; }}
.blurb p {{ margin-bottom: 0.085in; }}
.blurb .lead::first-letter {{ font: 700 31pt/0.8 "Play"; float: left; margin: 0.05in 0.07in 0 0; color: #e0574a; }}
.blurb .shoebox {{ font: 10.2pt "Type"; color: #fffaf0; white-space: nowrap; }}
.blurb .turn {{ font: italic 700 11.5pt/1.3 "Play"; margin-top: 0.04in; }}
.pages {{ position: absolute; left: 5.15in; top: 2.02in; width: 2.85in; height: 2.75in; }}
.pages img {{ position: absolute; width: 1.82in; height: 2.355in;
              box-shadow: 0 0.03in 0.05in rgba(0,0,0,.4), 0 0.14in 0.3in rgba(0,0,0,.55); }}
.pages .p1 {{ left: 0.05in; top: 0.02in; transform: rotate(-6deg); }}
.pages .p2 {{ left: 0.78in; top: 0.24in; transform: rotate(4deg); }}
.pages .cap {{ position: absolute; left: 0; width: 2.85in; top: 2.66in; text-align: center; font: italic 8pt/1.3 "Bask"; color: #d6cdbb; }}
.inside {{ position: absolute; left: 0.5in; right: 0.5in; top: 4.68in; }}
.inside .hd {{ text-align: center; font: 700 9.4pt "Cinz"; letter-spacing: .3em; color: {GOLD}; }}
.inside .hd .snow {{ width: 0.15in; height: 0.15in; vertical-align: -0.02in; margin: 0 0.14in; }}
.types {{ display: flex; justify-content: space-between; margin: 0.12in 0.15in 0.1in; }}
.types div {{ width: 1in; text-align: center; font: 700 6.9pt "Cinz"; letter-spacing: .12em; color: {CREAM}; }}
.types svg {{ display: block; width: 0.3in; height: 0.3in; margin: 0 auto 0.05in; }}
.feat {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 0.3in; row-gap: 0.06in; margin-top: 0.13in; }}
.feat div {{ position: relative; padding-left: 0.22in; font: 400 9.2pt/1.35 "Bask"; color: #ece4d2; white-space: nowrap; }}
.feat b {{ font: 700 9.4pt "Bask"; color: {CREAM}; }}
.feat .snow {{ position: absolute; left: 0; top: 0.02in; width: 0.13in; height: 0.13in; }}
.tag {{ position: absolute; right: 0.5in; top: 8.55in; text-align: right; font: italic 700 15pt/1.2 "Play"; color: {CREAM}; }}
.tag b {{ font-weight: 900; color: #e0574a; }}
.tag .brush {{ display: block; width: 3.3in; height: 0.12in; margin: 0.04in 0 0 auto; }}
.cat {{ position: absolute; right: 0.5in; top: 9.05in; font: 700 6.8pt "Cinz"; letter-spacing: .2em; color: #cfc6b3; }}

/* ---------- spine ---------- */
.spine {{ left: {SPINE_X}in; top: 0; width: {SPINE}in; height: {SHEET_H}in; }}
.spine .run {{ position: absolute; left: 50%; top: 50%; width: 9.2in; height: {SPINE - 2 * SPINE_EDGE}in;
               transform: translate(-50%, -50%) rotate(90deg); display: flex; align-items: center; justify-content: center; }}
.spine .t {{ font: 900 17pt "Deco"; color: {CREAM}; white-space: nowrap; }}
.spine .t .in {{ font: italic 700 13pt "Play"; color: #e0574a; margin: 0 0.09in; }}
.spine .snow {{ width: 0.16in; height: 0.16in; margin: 0 0.22in; }}
.spine .a {{ font: 700 10pt "Cinz"; letter-spacing: .22em; color: {CREAM}; white-space: nowrap; }}
.spine .num {{ position: absolute; left: {SPINE_EDGE}in; width: {SPINE - 2 * SPINE_EDGE}in; top: 0.6in; text-align: center; font: 900 16pt/1 "Play"; color: #e0574a; }}
.spine .num small {{ display: block; font: 700 5.2pt "Cinz"; letter-spacing: .14em; color: {CREAM}; margin-top: 0.03in; }}
.spine .foot {{ position: absolute; left: {(SPINE - 0.2) / 2}in; bottom: 0.62in; width: 0.2in; height: 0.2in; }}

.g {{ position: absolute; pointer-events: none; }}
"""


def parchment(w=560, h=86):
    """Cream plaque like the interior's: scooped corners, double rule, cranberry edge."""
    def notched(i, r):
        x0, y0, x1, y1 = i, i, w - i, h - i
        return (f"M{x0 + r} {y0} H{x1 - r} A{r} {r} 0 0 0 {x1} {y0 + r} V{y1 - r} A{r} {r} 0 0 0 {x1 - r} {y1} "
                f"H{x0 + r} A{r} {r} 0 0 0 {x0} {y1 - r} V{y0 + r} A{r} {r} 0 0 0 {x0 + r} {y0} Z")
    return (f'<svg class="pl" viewBox="0 0 {w} {h}" preserveAspectRatio="none">'
            '<defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8f0de"/>'
            '<stop offset="1" stop-color="#eadcc0"/></linearGradient></defs>'
            f'<path d="{notched(1.5, 12)}" fill="url(#pg)" stroke="{RED}" stroke-width="3"/>'
            f'<path d="{notched(7, 9)}" fill="none" stroke="{RED}" stroke-width="1"/></svg>')


def guides():
    out = []
    def box(**k):
        out.append('<div class="g" style="' + ";".join(f"{a.replace('_', '-')}:{v}" for a, v in k.items()) + '"></div>')
    box(left=f"{BLEED}in", top=f"{BLEED}in", width=f"{SHEET_W - 2 * BLEED}in", height=f"{TRIM_H}in", border="1px solid #ff00ff")
    for x in (SPINE_X, FRONT_X):
        box(left=f"{x}in", top="0", width="0", height=f"{SHEET_H}in", border_left="1px dashed #ffd54f")
    for x in (SPINE_X + SPINE_EDGE, FRONT_X - SPINE_EDGE):
        box(left=f"{x}in", top="0", width="0", height=f"{SHEET_H}in", border_left="1px dotted #b388ff")
    for x0, x1 in ((BLEED + SAFE, SPINE_X - SAFE), (FRONT_X + SAFE, SHEET_W - BLEED - SAFE)):
        box(left=f"{x0}in", top=f"{BLEED + SAFE}in", width=f"{x1 - x0}in", height=f"{TRIM_H - 2 * SAFE}in", border="1px dashed #7cff00")
    box(left=f"{BAR['x']}in", top=f"{BAR['y']}in", width=f"{BAR['w']}in", height=f"{BAR['h']}in",
        border="1px dashed #ffeb3b", background="rgba(255,235,59,.15)")
    return "\n".join(out)


def html():
    types = "".join(f"<div>{icon(k)}{k}</div>" for k in ("Logic grids", "Timelines", "Alibis", "Maps", "Witnesses", "Evidence"))
    feats = "".join(f"<div>{snow()}<b>{a}</b> {b}</div>" for a, b in BULLETS)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<img class="abs art-back" src="assets/winter_back.jpg">
<img class="abs art-spine" src="assets/winter_spine.jpg">
<img class="abs art-front" src="assets/winter_front.jpg">

<div class="abs back">
  <div class="kicker glow">{snow()}A Tamsin Falls Casebook · Book One{snow()}</div>
  <h1 class="glow">Everyone agreed it was peaceful.<br><span class="red">Winnie’s notes disagree.</span></h1>
  {brush(cls="brush top")}
  <div class="blurb glow">
    <p class="lead">Tamsin Falls, pop. 2,317: one traffic light, one diner, one covered bridge, and far more murders
    than a town this size should ever allow.</p>
    <p>You’ve come to settle the estate of your great-aunt Winnie, town clerk for forty-one years, who died last
    Halloween in her armchair. You inherit her house, her disapproving orange cat, and a shoebox labeled
    <span class="shoebox">THINGS THAT DON’T ADD UP</span>.</p>
    <p>Then Chief Hazel Dunmore knocks with a case. Then another: footprints in the first snow, a death among the
    ice-fishing shanties, a forged letter under a black light.</p>
    <p class="turn">Solve all fifty, and Winnie’s last puzzle will be waiting for you.</p>
  </div>
  <div class="pages">
    <img class="p1" src="assets/page31.jpg"><img class="p2" src="assets/page32.jpg">
  </div>
  <div class="inside glow">
    <div class="hd">{snow()}Inside the Casebook{snow()}</div>
        <div class="feat">{feats}</div>
  </div>
  <div class="tag glow">50 cases. One year. <b>One hidden killer.</b>{brush()}</div>
</div>

<div class="abs spine">
  <div class="num glow">50<small>Cases</small></div>
  <div class="run"><span class="t glow">Murder<span class="in">in</span>Tamsin Falls</span>{snow()}<span class="a glow">Mabel Quinnell</span></div>
  {snow(cls="foot")}
</div>

<div class="abs front">
  <div class="series">{plaque_svg()}<span>A Tamsin Falls Casebook · Book One</span></div>
  <div class="t1 glow">Murder</div>
  {brush(cls="brush1")}
  <div class="t2 glow">{sprig()}in{sprig(True)}</div>
  <div class="t3 glow">Tamsin Falls</div>
  <div class="fifty">{parchment()}<div class="in"><span class="n">50</span><span class="w">Cozy Murder Mystery<br>Logic Puzzles</span></div></div>
  <div class="author">{plaque_svg()}<span>Mabel Quinnell</span></div>
</div>
{guides() if GUIDES else ""}
</body></html>"""


CHECK = """() => {
  const ppi = 96, out = [];
  const panels = [[%f, %f], [%f, %f], [%f, %f]];     // back safe, spine text strip, front safe (x ranges)
  const top = %f * ppi, bot = %f * ppi, bar = {l: %f*ppi, t: %f*ppi, r: %f*ppi, b: %f*ppi};
  const els = document.querySelectorAll('.back > *, .blurb p, .feat div, .types div, .front > *, .spine .t, .spine .a, .spine .num');
  for (const el of els) {
    const r = el.getBoundingClientRect(), cx = (r.left + r.right) / 2 / ppi;
    const p = panels.find(([a, b]) => cx > a - 0.01 && cx < b + 0.01);
    if (!p || r.left < p[0]*ppi - 1 || r.right > p[1]*ppi + 1 || r.top < top - 1 || r.bottom > bot + 1)
      out.push('outside safe area: ' + (el.className.baseVal ?? el.className) + ' ' +
               JSON.stringify([r.left, r.top, r.right, r.bottom].map(v => (v/ppi).toFixed(2))));
    if (r.right > bar.l && r.left < bar.r && r.bottom > bar.t && r.top < bar.b) out.push('in barcode field: ' + el.className);
  }
  return out; }"""


def main():
    name = "Tamsin_Falls_Cover_Winter_guides" if GUIDES else "Tamsin_Falls_Cover_Winter"
    src = HERE / f"{name}.html"
    src.write_text(html(), encoding="utf-8")
    check = CHECK % (BLEED + SAFE, SPINE_X - SAFE, SPINE_X + SPINE_EDGE, FRONT_X - SPINE_EDGE,
                     FRONT_X + SAFE, SHEET_W - BLEED - SAFE, BLEED + SAFE, SHEET_H - BLEED - SAFE,
                     BAR["x"], BAR["y"], BAR["x"] + BAR["w"], BAR["y"] + BAR["h"])
    js = f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const pg = await b.newPage({{viewport: {{width: {round(SHEET_W * 96)}, height: {round(SHEET_H * 96)}}}}});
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
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    pdf = HERE / f"{name}.pdf"
    r, w = PdfReader(pdf), PdfWriter()
    for p in r.pages:
        full = RectangleObject([0, 0, round(SHEET_W * 72, 3), round(SHEET_H * 72, 3)])
        p.mediabox = full; p.cropbox = full; p.bleedbox = full
        p.trimbox = RectangleObject([BLEED * 72, BLEED * 72, round((SHEET_W - BLEED) * 72, 3), round((SHEET_H - BLEED) * 72, 3)])
        w.add_page(p)
    with open(pdf, "wb") as f:
        w.write(f)
    bad = json.loads(res.stdout.strip().splitlines()[-1])
    print("\n".join(bad) or "all text inside the safe areas; barcode field clear")
    print("wrote", pdf)


if __name__ == "__main__":
    main()
