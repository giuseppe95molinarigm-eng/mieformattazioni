"""Strip the AI-rendered lettering off the Canva back cover, keeping the leaves and the lake scene.

The text zone (top 44.5% of the back art) is rebuilt from its own dark sky by normalized convolution
(a smooth fill from the surrounding background) plus matched grain; the maple leaves in the two top
corners are kept. The old 'Inside you'll find' panel stays underneath: the new vector panel covers it.

    python3 cover/canva_back_clean.py cover/canva/Cover_Canva_original.pdf cover/assets/canva_back_clean.jpg
"""
import subprocess, sys, tempfile, pathlib
import numpy as np
from PIL import Image, ImageChops, ImageFilter

src, out = sys.argv[1], sys.argv[2]
tmp = pathlib.Path(tempfile.mkdtemp())
subprocess.run(["pdfimages", "-j", src, str(tmp / "im")], check=True)
back = [p for p in tmp.glob("im-*.jpg") if Image.open(p).size == (2634, 3433)][0]
# Canva writes Adobe (inverted) CMYK JPEGs
img = ImageChops.invert(Image.open(back)).convert("RGB")
a = np.asarray(img, np.float32)
H, W = a.shape[:2]
r, g, b = a[..., 0], a[..., 1], a[..., 2]
L = a.mean(2)

zone = np.zeros((H, W), bool)
zone[int(0.010 * H):int(0.446 * H)] = True

yy, xx = np.mgrid[0:H, 0:W]
corner = ((xx < 0.21 * W) & (yy < 0.22 * H)) | ((xx > 0.78 * W) & (yy < 0.24 * H))
leafy = (r - g > 45) & (r > 80)                          # red and orange leaves
branch = (r - b > 18) & (g < 0.72 * r) & (L < 110) & (L > 20)   # brown twigs; gold lettering has g close to r
grow = lambda m, n: np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(n)), np.float32) / 255
keep = np.maximum(grow(corner & leafy & (g < 0.72 * r), 7), grow(corner & branch, 3))
keep = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255

# smooth sky from the plain background only
bg = (L < 70) & ~(corner & leafy)
k = 8
small = lambda x: np.asarray(Image.fromarray(x).resize((W // k, H // k), Image.BOX), np.float32)
def blur(x, s):
    import cv2
    return cv2.GaussianBlur(np.ascontiguousarray(x, np.float32), (0, 0), s)
mask_s = small((bg * 255).astype(np.uint8)) / 255
fill = np.zeros_like(a)
den = blur(mask_s.astype(np.float32), 18)
for c in range(3):
    num = blur((small(a[..., c].astype(np.uint8)) * mask_s).astype(np.float32), 18)
    ch = num / np.maximum(den, 1e-3)
    import cv2
    fill[..., c] = cv2.resize(ch, (W, H), interpolation=cv2.INTER_CUBIC)

# grain measured on a plain patch of the original sky
patch = a[int(0.25 * H):int(0.40 * H), int(0.005 * W):int(0.05 * W)]
sd = float((patch - np.asarray(Image.fromarray(patch.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)).std())
rng = np.random.default_rng(11)
grain = np.asarray(Image.fromarray(rng.normal(128, 40, (H, W)).clip(0, 255).astype(np.uint8))
                   .filter(ImageFilter.GaussianBlur(0.8)), np.float32) - 128
fill += grain[..., None] * (sd / max(grain.std(), 1e-3))

# feather the zone's lower edge into the original (it sits on plain sky above the panel)
w = zone.astype(np.float32)
w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32) / 255
w = w * (1 - keep)
res = a * (1 - w[..., None]) + fill * w[..., None]
Image.fromarray(res.clip(0, 255).astype(np.uint8)).save(out, quality=94, subsampling=0, dpi=(300, 300))
print("grain sd", round(sd, 2), "->", out)
