"""Re-seat the Canva cover on the exact ShelfPublisher template: 17.894 x 11.25 in
(8.5 x 11, 286 pages, white paper, spine 0.644 in, bleed 0.125 in).

The three CMYK JPEGs from Canva (back, spine, front) are reused byte for byte; only their
placement changes, and the template's guide layer (hidden under the art) is dropped.

    python3 cover/fit_canva.py cover/canva/Cover_Canva_original.pdf cover/Tamsin_Falls_Cover_Canva.pdf
"""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject, DecodedStreamObject, NameObject, DictionaryObject

PT = 72
BLEED, TRIM_W, TRIM_H, SPINE = 0.125, 8.5, 11.0, 0.644
W, H = (2 * TRIM_W + SPINE + 2 * BLEED) * PT, (TRIM_H + 2 * BLEED) * PT
FOLD_L, FOLD_R = (TRIM_W + BLEED) * PT, (TRIM_W + BLEED + SPINE) * PT

r = PdfReader(sys.argv[1])
page = r.pages[0]
xo = page["/Resources"]["/XObject"]
back, front, spine = xo["/R38"].get_object(), xo["/R35"].get_object(), xo["/R40"].get_object()
assert (back["/Width"], front["/Width"], spine["/Width"]) == (2634, 2607, 200)

# Sizes exactly as Canva placed them (points)
bw, bh = 631.5, 823.5        # back art, overhangs every edge
fw, fh = 625.5, 810.0        # front art
sw, sh = 47.25, 810.0        # spine art (0.656 in, a hair wider than the 0.644 in spine)

ops = []
def place(name, x, y, w, h, clip):
    cx, cy, cw, ch = clip
    ops.append(f"q {cx:.3f} {cy:.3f} {cw:.3f} {ch:.3f} re W n {w:.3f} 0 0 {h:.3f} {x:.3f} {y:.3f} cm /{name} Do Q")

# front: right edge on the sheet edge; the spine covers its first few points
place("Front", W - fw, 0, fw, fh, (FOLD_L, 0, W - FOLD_L, H))
# back: Canva's horizontal position kept, raised 0.86 pt so it reaches the top edge
place("Back", -5.154, H - bh, bw, bh, (0, 0, FOLD_L + 2, H))
# spine: centred on the template's spine
place("Spine", (FOLD_L + FOLD_R) / 2 - sw / 2, 0, sw, sh, (0, 0, W, H))

w = PdfWriter()
new = w.add_blank_page(W, H)
res = DictionaryObject()
xobjs = DictionaryObject()
xobjs[NameObject("/Back")] = w._add_object(back)
xobjs[NameObject("/Front")] = w._add_object(front)
xobjs[NameObject("/Spine")] = w._add_object(spine)
res[NameObject("/XObject")] = xobjs
new[NameObject("/Resources")] = res
cs = DecodedStreamObject()
cs.set_data(("\n".join(ops)).encode())
new[NameObject("/Contents")] = w._add_object(cs)
box = RectangleObject([0, 0, round(W, 3), round(H, 3)])
new.mediabox = box; new.cropbox = box; new.bleedbox = box
new.trimbox = RectangleObject([BLEED * PT, BLEED * PT, round(W - BLEED * PT, 3), round(H - BLEED * PT, 3)])
w.compress_identical_objects()
with open(sys.argv[2], "wb") as f:
    w.write(f)
print("sheet", round(W, 3), "x", round(H, 3), "pt =", round(W / PT, 3), "x", round(H / PT, 3), "in; spine", FOLD_L, "-", round(FOLD_R, 3))
