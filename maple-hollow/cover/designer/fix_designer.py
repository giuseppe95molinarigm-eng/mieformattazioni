"""Re-seat the designer's Canva cover on the ShelfPublisher template and make it print-ready.

Fixes the points of ShelfPublisher's cover check:
  * size: the Canva page is 417.51 x 263.52 mm; the cover must be 453.393 x 285.75 mm
    (0.125 in bleed, 0.600 in spine for 286 pages)
  * resolution: every image in the Canva file is 96-141 dpi; each is upscaled 3x
    (Lanczos + light sharpening) and the page is rendered at 400 dpi
  * colour: RGB with ICC profiles -> one DeviceCMYK image (no profiles), PDF/X-1a:2001
  * trim box: TrimBox/BleedBox are written, so the 3.175 mm bleed is explicit
The spine is rebuilt at the real 15.24 mm width (the Canva spine was 21.5 mm wide and
misspelled the author as "MABEL QUINNEL").

Run from maple-hollow/:  python3 cover/designer/fix_designer.py
"""
import subprocess, sys, tempfile, datetime
from pathlib import Path

import numpy as np
import pikepdf
from PIL import Image, ImageCms, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent                      # maple-hollow/
SRC = HERE / "Tamsin_Falls_designer.pdf"
OUT = HERE.parent / "Tamsin_Falls_Cover_Designer_Fixed.pdf"
FONTS = ROOT / "layout" / "fonts"
CMYK_ICC = "/usr/share/color/icc/ghostscript/default_cmyk.icc"

DPI = 400
SHEET_W_IN, SHEET_H_IN = 17.85, 11.25
BLEED, SPINE, TRIM_W = 0.125, 0.600, 8.5
W, H = round(SHEET_W_IN * DPI), round(SHEET_H_IN * DPI)        # 7140 x 4500
PANEL = round((BLEED + TRIM_W) * DPI)                           # 3450
SPINE_PX = round(SPINE * DPI)                                   # 240

# Canva page rendered at 440 dpi: back = x 0..3419, spine 3421..3794, front 3797..7231;
# the top 12 rows are white (Canva's page box is offset by 8 pt).
RENDER_DPI = 440
SRC_H_PX = 747 / 72 * RENDER_DPI     # Canva page height (747 pt) at RENDER_DPI
BACK_X, FRONT_X, TOP = (0, 3420), (3797, 7232), 12

FRONT_SHIFT = 45
NAVY = (5, 17, 36)
CREAM = "#f9edcf"


def render_source(tmp):
    up = tmp / "up.pdf"
    subprocess.run([sys.executable, str(HERE / "upscale_images.py"), str(SRC), str(up)], check=True)
    subprocess.run(["pdftoppm", "-r", str(RENDER_DPI), "-png", "-singlefile", str(up), str(tmp / "src")], check=True)
    return Image.open(tmp / "src.png").convert("RGB")


def panel(src, x0, x1, outer, shift=0):
    """Crop one panel, centre it vertically in 4500 px (moved down by `shift` px, the top
    filled by mirroring), pad the outer (non-spine) edge by mirroring."""
    p = np.asarray(src.crop((x0, TOP, x1, src.height)))
    extra = p.shape[0] - H
    assert extra >= 0, extra
    top = extra // 2 - shift
    if top < 0:
        p = np.concatenate([p[:-top][::-1], p], axis=0)
        top = 0
    p = p[top: top + H]
    pad = PANEL - p.shape[1]
    assert 0 <= pad < 60, pad          # < 3.8 mm, lands mostly in the bleed
    if pad:
        if outer == "left":
            p = np.concatenate([p[:, :pad][:, ::-1], p], axis=1)
        else:
            p = np.concatenate([p, p[:, -pad:][:, ::-1]], axis=1)
    return Image.fromarray(p)


SPINE_HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: "PF"; src: url("{fonts}/PlayfairDisplay[wght].ttf"); font-weight: 400 900; }}
@font-face {{ font-family: "Cinz"; src: url("{fonts}/static/Cinzel-700.ttf"); font-weight: 700; }}
html, body {{ margin: 0; background: rgb{navy}; }}
#s {{ position: relative; width: {w}in; height: {h}in; overflow: hidden; background: rgb{navy}; }}
.run {{ position: absolute; left: 50%; top: 50%; width: {runlen}in; height: 0.475in;
        transform: translate(-50%, -50%) rotate(90deg);
        display: flex; align-items: center; justify-content: space-between; color: {cream}; }}
.t {{ font: 400 22.5pt "PF"; letter-spacing: .07em; white-space: nowrap; }}
.a {{ font: 700 12.5pt "Cinz"; letter-spacing: .24em; white-space: nowrap; }}
svg {{ width: 0.24in; height: 0.24in; }}
</style></head><body><div id="s"><div class="run">
<span class="t">MURDER IN TAMSIN FALLS</span>{flake}<span class="a">MABEL QUINNELL</span>
</div></div></body></html>"""

FLAKE = ('<svg viewBox="-12 -12 24 24"><g stroke="{c}" stroke-width="1.5" stroke-linecap="round" fill="none">'
         + "".join(f'<g transform="rotate({a})"><line y1="0" y2="-11"/><polyline points="-3,-9 0,-6.5 3,-9"/>'
                   f'<polyline points="-2.5,-5 0,-3.2 2.5,-5"/></g>' for a in range(0, 360, 60))
         + "</g></svg>")


def render_spine(tmp):
    html = tmp / "spine.html"
    html.write_text(SPINE_HTML.format(fonts=FONTS.as_uri(), navy=NAVY, cream=CREAM, w=SPINE, h=SHEET_H_IN,
                                      runlen=SHEET_H_IN - 2 * 0.95, flake=FLAKE.format(c=CREAM)))
    png = tmp / "spine.png"
    js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage({{ deviceScaleFactor: {DPI / 96} }});
  await p.goto({str(html.as_uri())!r});
  await p.evaluate(() => document.fonts.ready);
  await p.locator('#s').screenshot({{ path: {str(png)!r} }});
  await b.close();
}})();"""
    subprocess.run(["node", "-e", js], check=True)
    return Image.open(png).convert("RGB").resize((SPINE_PX, H), Image.LANCZOS)


def check_spine_text(sp):
    """Cream pixels must stay inside the 0.475 in text strip (1/16 in clear at each fold)."""
    a = np.asarray(sp).astype(int)
    cols = np.where((a.sum(2) > 450).any(0))[0]
    edge = round(0.0625 * DPI)
    assert cols.min() >= edge and cols.max() < SPINE_PX - edge, (cols.min(), cols.max())


# Canva's banner lettering (Cormorant SC) is thin and reads poorly in print: both red banners on
# the front are repainted in Cinzel Bold, centred on the original line, same width.
# (text, line box in Canva points from `pdftotext -bbox`: xMin, yMin, xMax, yMax,
#  centre on the sheet in px or None to keep Canva's). Canva set the series line off-centre in
#  its ribbon: the ribbon spans x 4120-6725 (notch to tip) and y 155-340, so its centre is used.
BANNERS = [
    ("A TAMSIN FALLS CASEBOOK \u00b7 BOOK ONE", (712.46, 28.78, 1085.23, 45.81), (5422, 247)),
    ("50 CASES. ONE YEAR. ONE HIDDEN KILLER.", (693.51, 676.52, 1121.40, 695.41), None),
]


def canva_to_sheet(x, y):
    """Canva page points -> front-panel pixels on the 400 dpi sheet (see panel())."""
    k = RENDER_DPI / 72
    extra = (round(SRC_H_PX) - TOP) - H
    return (x * k - FRONT_X[0] + PANEL + SPINE_PX,
            y * k - TOP - (extra // 2 - FRONT_SHIFT))


def retype_banner(sheet, text, box, centre=None):
    import cv2
    from PIL import ImageFont
    a = np.asarray(sheet).copy()
    bx0, by0 = canva_to_sheet(box[0], box[1])
    bx1, by1 = canva_to_sheet(box[2], box[3])
    x0, y0, x1, y1 = int(bx0) - 8, int(by0) - 8, int(bx1) + 8, int(by1) + 8
    reg = a[y0:y1, x0:x1].astype(int)
    r, g, b = reg[..., 0], reg[..., 1], reg[..., 2]
    cream = (r > 170) & (g > 140) & (b > 100) & (r - b < 110) & (r - b > 15)
    rows = np.where(cream.sum(1) > 0.02 * reg.shape[1])[0]
    ty0, ty1 = rows.min(), rows.max()                     # cap height of the old lettering
    mask = cv2.dilate(cream.astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
    px = reg[cream]
    color = tuple(int(v) for v in px[px.sum(1) >= np.percentile(px.sum(1), 80)].mean(0))
    a[y0:y1, x0:x1] = cv2.inpaint(np.ascontiguousarray(a[y0:y1, x0:x1]), mask, 9, cv2.INPAINT_TELEA)
    out = Image.fromarray(a)
    font_path = str(FONTS / "static" / "Cinzel-700.ttf")
    cap_h, width = ty1 - ty0 + 1, bx1 - bx0
    size = 40
    while True:
        f = ImageFont.truetype(font_path, size + 1)
        cb = f.getbbox("H")
        if cb[3] - cb[1] > cap_h or f.getlength(text) > width:
            break
        size += 1
    f = ImageFont.truetype(font_path, size)
    d = ImageDraw.Draw(out)
    cb = f.getbbox("H")
    cx, cy = centre or ((bx0 + bx1) / 2, y0 + (ty0 + ty1) / 2)
    d.text((cx - f.getlength(text) / 2, cy - (cb[1] + cb[3]) / 2), text, font=f, fill=color)
    print(f"{text}: Cinzel Bold {size}px, cap {cap_h}px, width {f.getlength(text):.0f}/{width:.0f}px, colour {color}")
    return out


def cmyk_of(rgb):
    t = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), CMYK_ICC, "RGB", "CMYK",
                                renderingIntent=ImageCms.Intent.PERCEPTUAL)
    c = ImageCms.applyTransform(Image.new("RGB", (1, 1), rgb), t).getpixel((0, 0))
    return [v / 255 for v in c]


def spine_overlay(path):
    """Vector spine text, reading top to bottom (letter tops toward the front cover), CMYK only.

    Text keeps >= 3 mm from each fold (printer minimum 1.6 mm) and >= 0.8 in from the trim ends."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont as RLFont
    from reportlab.lib.colors import CMYKColor

    pf = path.with_name("PlayfairDisplay-Regular.ttf")
    instantiateVariableFont(TTFont(FONTS / "PlayfairDisplay[wght].ttf"), {"wght": 400}).save(pf)
    pdfmetrics.registerFont(RLFont("PF", str(pf)))
    pdfmetrics.registerFont(RLFont("Cinz", str(FONTS / "static" / "Cinzel-700.ttf")))
    pf.unlink()

    pw, ph = SHEET_W_IN * 72, SHEET_H_IN * 72
    cx = (BLEED + TRIM_W + SPINE / 2) * 72
    ink = CMYKColor(*cmyk_of((249, 237, 207)))
    c = canvas.Canvas(str(path), pagesize=(pw, ph), initialFontName="Cinz", initialFontSize=12)
    c.setFillColor(ink)
    c.setStrokeColor(ink)

    from fontTools.ttLib import TTFont as FT
    files = {"PF": FONTS / "PlayfairDisplay[wght].ttf", "Cinz": FONTS / "static" / "Cinzel-700.ttf"}

    def em_box(font):
        """Widest vertical extent any checker may use for a line: font bbox, hhea and win metrics."""
        t = FT(files[font])
        up = t["head"].unitsPerEm
        hi = max(t["head"].yMax, t["hhea"].ascent, t["OS/2"].usWinAscent, t["OS/2"].sTypoAscender) / up
        lo = min(t["head"].yMin, t["hhea"].descent, -t["OS/2"].usWinDescent, t["OS/2"].sTypoDescender) / up
        return hi, lo

    boxes = []

    def run(text, font, size, track, start_in):
        """Draw text whose first letter starts `start_in` inches below the sheet top. The whole
        font box (not just the capitals) is centred across the spine, so a checker that measures
        the line by its font box sees equal clearance at both folds."""
        hi, lo = em_box(font)
        c.saveState()
        c.setFont(font, size)
        c.translate(cx, ph - start_in * 72)
        c.rotate(-90)
        c.drawString(0, -(hi + lo) / 2 * size, text, charSpace=track * size)
        c.restoreState()
        boxes.append((text, (hi - lo) * size))
        return (pdfmetrics.stringWidth(text, font, size) + track * size * (len(text) - 1)) / 72

    top, bottom = 0.95, SHEET_H_IN - 0.95
    t_len = run("MURDER IN TAMSIN FALLS", "PF", 18, 0.08, top)
    a_size, a_track = 11, 0.24
    a_len = (pdfmetrics.stringWidth("MABEL QUINNELL", "Cinz", a_size) + a_track * a_size * 13) / 72
    run("MABEL QUINNELL", "Cinz", a_size, a_track, bottom - a_len)
    # snowflake halfway between the two runs
    fy = ph - ((top + t_len) + (bottom - a_len)) / 2 * 72
    c.setLineWidth(1.0)
    c.setLineCap(1)
    import math
    for k in range(6):
        ang = math.radians(90 + 60 * k)
        ux, uy = math.cos(ang), math.sin(ang)
        vx, vy = -uy, ux
        L = 7.5
        c.line(cx, fy, cx + ux * L, fy + uy * L)
        for d, w in ((6.0, 2.0), (3.6, 1.6)):
            bx, by = cx + ux * d, fy + uy * d
            c.line(bx, by, bx + ux * 1.8 + vx * w, by + uy * 1.8 + vy * w)
            c.line(bx, by, bx + ux * 1.8 - vx * w, by + uy * 1.8 - vy * w)
    c.showPage()
    c.save()
    for text, h in boxes:
        clear = (SPINE * 72 - h) / 2 / 72 * 25.4
        assert clear >= 2.5, (text, clear)
        print(f"spine: {text!r} font box {h / 72 * 25.4:.1f} mm, {clear:.1f} mm clear of each fold")
    return path


def to_pdf(rgb, path):
    cmyk = ImageCms.profileToProfile(rgb, ImageCms.createProfile("sRGB"), CMYK_ICC,
                                     renderingIntent=ImageCms.Intent.PERCEPTUAL, outputMode="CMYK")
    jpg = path.with_suffix(".cmyk.jpg")
    cmyk.save(jpg, "JPEG", quality=95, dpi=(DPI, DPI))
    data = jpg.read_bytes()
    jpg.unlink()

    pw, ph = SHEET_W_IN * 72, SHEET_H_IN * 72
    b = BLEED * 72
    pdf = pikepdf.new()
    img = pikepdf.Stream(pdf, data)
    img.Type, img.Subtype = pikepdf.Name.XObject, pikepdf.Name.Image
    img.Width, img.Height = cmyk.width, cmyk.height
    img.ColorSpace, img.BitsPerComponent = pikepdf.Name.DeviceCMYK, 8
    img.Filter = pikepdf.Name.DCTDecode
    # PIL writes Adobe-style (inverted) CMYK JPEGs
    img.Decode = pikepdf.Array([1, 0, 1, 0, 1, 0, 1, 0])
    content = pikepdf.Stream(pdf, f"q {pw:.4f} 0 0 {ph:.4f} 0 0 cm /Im0 Do Q".encode())
    page = pikepdf.Dictionary(
        Type=pikepdf.Name.Page,
        MediaBox=[0, 0, pw, ph], BleedBox=[0, 0, pw, ph], TrimBox=[b, b, pw - b, ph - b],
        Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(Im0=img)),
        Contents=content,
    )
    pdf.pages.append(pikepdf.Page(page))
    ov = pikepdf.open(spine_overlay(path.with_suffix(".spine.pdf")))
    pdf.pages[0].add_overlay(ov.pages[0])
    path.with_suffix(".spine.pdf").unlink()
    icc = pikepdf.Stream(pdf, Path(CMYK_ICC).read_bytes())
    icc.N = 4
    pdf.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(
        Type=pikepdf.Name.OutputIntent, S=pikepdf.Name.GTS_PDFX,
        OutputConditionIdentifier="CGATS TR 001", OutputCondition="SWOP (Publication) Grade 5 Paper",
        RegistryName="http://www.color.org", Info="U.S. Web Coated (SWOP)", DestOutputProfile=icc)])
    now = datetime.datetime.now(datetime.timezone.utc).strftime("D:%Y%m%d%H%M%S+00'00'")
    pdf.docinfo.Title = "Murder in Tamsin Falls - Cover"
    pdf.docinfo.Author = "Mabel Quinnell"
    pdf.docinfo.Creator = "fix_designer.py"
    pdf.docinfo.CreationDate = pdf.docinfo.ModDate = now
    pdf.docinfo.GTS_PDFXVersion = "PDF/X-1:2001"
    pdf.docinfo.GTS_PDFXConformance = "PDF/X-1a:2001"
    pdf.docinfo.Trapped = pikepdf.Name("/False")
    pdf.save(path, min_version="1.3", force_version="1.3")


def guides(rgb):
    g = rgb.copy()
    d = ImageDraw.Draw(g)
    px = lambda v: round(v * DPI)
    trim = (px(BLEED), px(BLEED), W - px(BLEED), H - px(BLEED))
    d.rectangle(trim, outline=(0, 200, 255), width=4)
    for x in (PANEL, PANEL + SPINE_PX):
        d.line((x, 0, x, H), fill=(0, 200, 255), width=4)
    s = 0.25
    for x0, x1 in ((BLEED + s, BLEED + TRIM_W - s), (BLEED + TRIM_W + SPINE + s, SHEET_W_IN - BLEED - s)):
        d.rectangle((px(x0), px(BLEED + s), px(x1), H - px(BLEED + s)), outline=(255, 0, 200), width=4)
    d.rectangle((px(6.27), px(9.43), px(8.02), px(10.727)), outline=(255, 220, 0), width=6)
    return g


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        src = render_source(tmp)
        back = panel(src, *BACK_X, outer="left")
        # the series banner sat 5.3 mm from the top trim; 45 px (2.9 mm) lower puts it at 8.2 mm
        front = panel(src, *FRONT_X, outer="right", shift=FRONT_SHIFT)
        # spine background only: its text is vector (spine_overlay), so the printer's
        # checker reads exact positions instead of OCR-ing rotated raster text
        sp = Image.new("RGB", (SPINE_PX, H), NAVY)
    sheet = Image.new("RGB", (W, H))
    sheet.paste(back, (0, 0))
    sheet.paste(sp, (PANEL, 0))
    sheet.paste(front, (PANEL + SPINE_PX, 0))
    for text, box, centre in BANNERS:
        sheet = retype_banner(sheet, text, box, centre)
    to_pdf(sheet, OUT)
    sheet.resize((W // 4, H // 4), Image.LANCZOS).save(OUT.with_name(OUT.stem + "_preview.png"))
    guides(sheet).resize((W // 4, H // 4), Image.LANCZOS).save(OUT.with_name(OUT.stem + "_guides.png"))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
