"""Fit the 2:3 front art to the 8.625 x 11.25 in front panel (trim + bleed).

The art is 4x upscaled (Real-ESRGAN x4plus, 30% Lanczos mixed back in for grain), then:
- top: 27 px (source scale) of sky mirrored above the edge, so the series banner clears the safe area;
- bottom: cropped at source row 1369 (the desk and floor plan run off the page);
- sides: 23 px mirrored on each side, almost all of it in the bleed.
"""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src = Image.open(sys.argv[1]).convert("RGB")
k = src.width // 1024                      # upscale factor
a = np.asarray(src, np.float32)
if len(sys.argv) > 3:
    # Upscalers smooth away the painted grain: mix 30% of a plain Lanczos enlargement of the
    # original back in, plus a whisper of film grain, so the art keeps its texture.
    orig = Image.open(sys.argv[3]).convert("RGB").resize(src.size, Image.LANCZOS)
    a = 0.7 * a + 0.3 * np.asarray(orig, np.float32)
    a += np.random.default_rng(3).standard_normal(a.shape[:2])[..., None] * 2.2
a = np.clip(a, 0, 255).astype(np.uint8)
top, bottom, side = 27 * k, 1369 * k, 23 * k
body = a[:bottom]
body = np.concatenate([body[1:top + 1][::-1], body], axis=0)
body = np.concatenate([body[:, 1:side + 1][:, ::-1], body, body[:, -side - 1:-1][:, ::-1]], axis=1)
h, w = body.shape[:2]
target = 8.625 / 11.25
print("ratio", w / h, "target", target)
out = Image.fromarray(body)
H = 3375 * 4 // 3                           # ~400 dpi on the printed panel
out = out.resize((round(H * target), H), Image.LANCZOS)
out.save(sys.argv[2], quality=94, subsampling=0)
print(out.size)
