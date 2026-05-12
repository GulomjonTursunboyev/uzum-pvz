#!/usr/bin/env python3
"""PWA ikonkalarni yaratish (192, 512, maskable + favicon)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).parent.parent
ICONS_DIR = ROOT / "icons"
ICONS_DIR.mkdir(parents=True, exist_ok=True)

PURPLE_DARK = (107, 44, 145)
PURPLE = (139, 63, 174)
PINK = (255, 107, 157)
WHITE = (255, 255, 255)

def gradient_bg(size, c1=PURPLE_DARK, c2=PINK):
    """Linear gradient (diagonal) fon."""
    img = Image.new("RGB", (size, size), c1)
    px = img.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * size)
            r = int(c1[0] + (c2[0] - c1[0]) * t)
            g = int(c1[1] + (c2[1] - c1[1]) * t)
            b = int(c1[2] + (c2[2] - c1[2]) * t)
            px[x, y] = (r, g, b)
    return img

def draw_hex_logo(size, padding_ratio=0.18, maskable=False):
    """Olti burchak + U harfi ikonka."""
    # Maskable: 80% safe zone (markazda)
    if maskable:
        padding_ratio = 0.30  # ko'proq joy fon uchun

    bg = gradient_bg(size)
    draw = ImageDraw.Draw(bg, "RGBA")

    # Markazlashgan hexagon (oq) — Uzum hex grid'ga ishora
    cx, cy = size // 2, size // 2
    r = int(size * (0.5 - padding_ratio))
    import math
    pts = []
    for i in range(6):
        ang = math.pi / 3 * i - math.pi / 2
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))

    # Oq hex stroke
    draw.polygon(pts, fill=(255, 255, 255, 235))

    # Ichida 🍇 emoji o'rniga "U" harfini chizamiz (yirik, qalin)
    inner_r = int(r * 0.62)
    # Uzum 'U' shakli — yarim doira + ikki vertikal chiziq
    # U ning chap va o'ng tomonlari
    stroke_w = int(r * 0.18)
    bx_left = cx - inner_r // 2
    bx_right = cx + inner_r // 2
    by_top = cy - inner_r // 2
    by_bot = cy + inner_r // 2

    # Vertikal chiziqlar
    draw.rectangle([bx_left - stroke_w//2, by_top, bx_left + stroke_w//2, by_bot + stroke_w//4], fill=PURPLE_DARK)
    draw.rectangle([bx_right - stroke_w//2, by_top, bx_right + stroke_w//2, by_bot + stroke_w//4], fill=PURPLE_DARK)
    # Pastki yarim doira
    arc_bbox = [bx_left - stroke_w//2, by_bot - inner_r//2, bx_right + stroke_w//2, by_bot + stroke_w//2 + inner_r//4]
    draw.pieslice(arc_bbox, 0, 180, fill=PURPLE_DARK)
    # Ichidan kesib qilamiz
    inner_arc = [bx_left + stroke_w//2, by_bot - inner_r//2 + stroke_w, bx_right - stroke_w//2, by_bot + stroke_w//2 + inner_r//4 - stroke_w]
    draw.pieslice(inner_arc, 0, 180, fill=(255, 255, 255, 235))

    return bg

def main():
    print("🎨 PWA ikonkalarni yaratish...")
    sizes = {
        "icon-192.png": (192, False),
        "icon-512.png": (512, False),
        "icon-192-maskable.png": (192, True),
        "icon-512-maskable.png": (512, True),
        "apple-touch-icon.png": (180, False),
        "favicon-32.png": (32, False),
        "favicon-16.png": (16, False),
    }
    for name, (size, maskable) in sizes.items():
        img = draw_hex_logo(size, maskable=maskable)
        out = ICONS_DIR / name
        img.save(out, "PNG", optimize=True)
        kb = out.stat().st_size / 1024
        print(f"   ✅ {name:30s}  ({size}x{size}, {'maskable' if maskable else 'standart'})  {kb:.1f} KB")

    # favicon.ico (multi-size)
    ico_img = Image.open(ICONS_DIR / "favicon-32.png")
    ico_img.save(ROOT / "favicon.ico", "ICO", sizes=[(16,16), (32,32), (48,48)])
    print(f"   ✅ favicon.ico (root)")

    print(f"\n📁 Saqlandi: {ICONS_DIR}")

if __name__ == "__main__":
    main()
