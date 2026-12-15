"""Fit the two winter paintings (1024 x 1536, from ChatGPT) to the cover panels.

Each panel is trim + bleed: 8.625 x 11.25 in (ratio 0.7667). The paintings are 2:3, so each is
cropped top and bottom and widened by 19 px (source scale) of mirrored edge per side, nearly all
of it inside the bleed. Input may be the original or a 4x upscale (Real-ESRGAN x4plus); with
an upscale, 30% of a plain Lanczos enlargement is mixed back in to keep the brush grain.

    python3 cover/prep_winter.py
"""
import pathlib
import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
SCR = pathlib.Path("/tmp/claude-0/s/072394030980/scratchpad/winter")
CROP = {"front": (30, 1416), "back": (120, 1505)}      # source rows kept
PAD = 19
OUT_H = 4500                                             # 400 dpi on the 11.25 in panel

for name, (top, bottom) in CROP.items():
    src = Image.open(HERE / "winter" / f"{name}_in.png").convert("RGB")
    up = SCR / f"{name}_x4.png"
    if up.exists():
        big = Image.open(up).convert("RGB")
        k = big.width // src.width
        a = 0.7 * np.asarray(big, np.float32) + 0.3 * np.asarray(src.resize(big.size, Image.LANCZOS), np.float32)
        a += np.random.default_rng(5).standard_normal(a.shape[:2])[..., None] * 2.0
        a = a.clip(0, 255).astype(np.uint8)
    else:
        k, a = 1, np.asarray(src)
    a = a[top * k:bottom * k]
    p = PAD * k
    a = np.concatenate([a[:, 1:p + 1][:, ::-1], a, a[:, -p - 1:-1][:, ::-1]], axis=1)
    h, w = a.shape[:2]
    out = Image.fromarray(a).resize((round(OUT_H * 8.625 / 11.25), OUT_H), Image.LANCZOS)
    out.save(HERE / "assets" / f"winter_{name}.jpg", quality=94, subsampling=0, dpi=(400, 400))
    print(name, "upscaled" if k > 1 else "ORIGINAL (no upscale yet)", "ratio", round(w / h, 4), "->", out.size)

# spine: a strip of the back's empty sky, so the colour and brushwork match
back = Image.open(HERE / "winter" / "back_in.png").convert("RGB")
back.crop((470, 260, 560, 780)).resize((180, 3375), Image.BICUBIC).save(HERE / "assets" / "winter_spine.jpg", quality=94)
