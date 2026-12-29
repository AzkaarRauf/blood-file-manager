"""Draws the app icon, a blood-red folder with a drop on it: `python assets/make_icon.py` (needs Pillow)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).parent
BIG = 2048  # drawn once at this size, on a 64-unit grid, then scaled down
U = BIG / 64

BACK = ((0x8F, 0x14, 0x24), (0x6B, 0x0C, 0x19))
FRONT = ((0xF2, 0x4B, 0x55), (0xB8, 0x18, 0x2C))
DROP = ((0xFF, 0xFF, 0xFF), (0xFF, 0xDD, 0xDD))


def fill(img, mask, y0, y1, colors):
    """Paints `mask` with a top-to-bottom gradient between `y0` and `y1`."""
    top, bottom = colors
    strip = Image.new("RGB", (1, BIG))
    for y in range(BIG):
        t = min(max((y / U - y0) / (y1 - y0), 0), 1)
        strip.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    img.paste(strip.resize((BIG, BIG)), (0, 0), mask)


def rounded(mask, x0, y0, x1, y1, r):
    ImageDraw.Draw(mask).rounded_rectangle([x0 * U, y0 * U, x1 * U, y1 * U], r * U, fill=255)


def drop(mask, cx, tip, cy, r):
    """A circle at (`cx`, `cy`) drawn up to a point at height `tip`, with slightly hollow sides."""
    d = cy - tip
    a = math.asin(r / d)  # where the tangent from the tip meets the circle
    tx, ty = r * math.cos(a), cy - r * math.sin(a)
    side = []
    for i in range(65):
        t = i / 64
        # Bezier from tip to tangent point; the control point sits on the tangent, pulled inwards.
        qx, qy = tx * 0.42, tip + (ty - tip) * 0.52
        side.append((2 * t * (1 - t) * qx + t * t * tx, (1 - t) ** 2 * tip + 2 * t * (1 - t) * qy + t * t * ty))
    pts = [(cx + x, y) for x, y in side] + [(cx - x, y) for x, y in reversed(side)]
    pen = ImageDraw.Draw(mask)
    pen.polygon([(x * U, y * U) for x, y in pts], fill=255)
    pen.ellipse([(cx - r) * U, (cy - r) * U, (cx + r) * U, (cy + r) * U], fill=255)


def draw(small):
    img = Image.new("RGBA", (BIG, BIG))
    layer = lambda: Image.new("L", (BIG, BIG))
    m = layer()
    rounded(m, 4, 8, 32, 30, 6)
    rounded(m, 4, 14, 60, 50, 6)
    fill(img, m, 8, 34, BACK)
    m = layer()
    rounded(m, 4, 21, 60, 57, 7)
    fill(img, m, 21, 57, FRONT)
    m = layer()
    # Small sizes get a larger drop so it survives the scaling.
    if small:
        drop(m, 32, 23, 42.5, 9.5)
    else:
        drop(m, 32, 25.5, 42.5, 8)
    fill(img, m, 26, 52, DROP)
    return img


large, small = draw(False), draw(True)
sizes = [256, 128, 64, 48, 40, 32, 24, 20, 16]
frames = [(small if s <= 32 else large).resize((s, s), Image.LANCZOS) for s in sizes]
frames[0].save(HERE / "files.ico", sizes=[(s, s) for s in sizes], append_images=frames[1:])
frames[0].save(HERE / "logo.png")
