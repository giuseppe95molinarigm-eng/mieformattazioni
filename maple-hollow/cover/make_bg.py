"""Painted dark-teal background for back + spine, matched to the front art."""
import numpy as np
from PIL import Image, ImageFilter
W, H = 2800, 3375
rng = np.random.default_rng(7)
def blurred(scale, sigma):
    a = rng.standard_normal((H // scale + 2, W // scale + 2)).astype(np.float32)
    im = Image.fromarray(((a - a.min()) / (a.max() - a.min()) * 255).astype(np.uint8))
    im = im.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(sigma))
    x = np.asarray(im, np.float32) / 255
    return (x - x.mean()) / (x.std() + 1e-6)
mott = 0.55 * blurred(60, 40) + 0.3 * blurred(16, 10) + 0.15 * blurred(4, 2)
# horizontal dry-brush streaks
s = rng.standard_normal((H, W // 40 + 2)).astype(np.float32)
st = np.asarray(Image.fromarray(((s - s.min()) / (s.max() - s.min()) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
                .filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
st = (st - st.mean()) / st.std()
grain = rng.standard_normal((H, W)).astype(np.float32)
base = np.array([10, 36, 50], np.float32)          # ~ #0a2432, the front's sky/table navy
hi = np.array([30, 62, 74], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cx, cy = W * 0.5, H * 0.42
r = np.sqrt(((xx - cx) / W) ** 2 + ((yy - cy) / H) ** 2)
glow = np.clip(1 - r * 1.6, 0, 1) ** 1.5           # soft lamplight in the middle
t = np.clip(0.28 + 0.42 * glow + 0.10 * mott + 0.035 * st, 0, 1)[..., None]
img = base * (1 - t) + hi * t
img *= (1 - 0.45 * np.clip(r - 0.35, 0, 1))[..., None]   # vignette
img += grain[..., None] * 3.2
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save("assets/bg_back.jpg", quality=93)
