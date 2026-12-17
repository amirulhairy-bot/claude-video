"""Builds the locally-made E001 cards (no AI credits): 007 sting card, 015 FAKTA card,
016 DRAMATISASI card, 039 end card. 1920x1080 PNG into EPISODE_001/IMAGES/SCENES/.
Fonts: Inter Display (installed). Swap for Cinzel/Montserrat once available."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_001", "IMAGES", "SCENES")
W, H = 1920, 1080
NAVY, BLACK, RED, WHITE, GOLD = (14, 26, 43), (7, 9, 13), (122, 15, 20), (230, 232, 234), (201, 162, 39)
F = "/usr/share/fonts/opentype/inter/"
def font(name, size): return ImageFont.truetype(F + name, size)

def bg(seed=1, fog=0.10):
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    base = np.array(NAVY) * (1 - y) * 0.9 + np.array(BLACK) * y
    img = np.broadcast_to(base[:, None, :] if base.ndim == 2 else base, (H, W, 3)).astype(float).copy()
    vig = 1 - 0.55 * np.clip(x ** 2 + (y * 2 - 1) ** 2, 0, 1)[..., None]
    img *= vig
    rng = np.random.default_rng(seed)
    n = Image.fromarray((rng.random((H // 16, W // 16)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    img += np.asarray(n, float)[..., None] / 255 * 255 * fog
    img += rng.normal(0, 3, (H, W, 1))  # grain
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

def ctext(d, y, s, f, fill, spacing=0):
    w = d.textlength(s, font=f) + spacing * (len(s) - 1)
    x = (W - w) / 2
    if spacing:
        for ch in s: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + spacing
    else: d.text((x, y), s, font=f, fill=fill)

def moon(img, cx, cy, r):
    m = Image.new("L", img.size, 0); d = ImageDraw.Draw(m)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    d.ellipse([cx - r + r * 0.45, cy - r - r * 0.15, cx + r + r * 0.45, cy + r - r * 0.15], fill=0)
    glow = m.filter(ImageFilter.GaussianBlur(28))
    img.paste(Image.new("RGB", img.size, (200, 205, 215)), (0, 0), glow.point(lambda v: v * 0.35))
    img.paste(Image.new("RGB", img.size, WHITE), (0, 0), m)

def wordmark(img, y, size=120):
    d = ImageDraw.Draw(img)
    ctext(d, y, "MALAM MISTERI", font("InterDisplay-Bold.otf", size), WHITE, spacing=size // 6)
    d.rectangle([W / 2 - 160, y + size * 1.35, W / 2 + 160, y + size * 1.35 + 5], fill=RED)

def label(d, x, y, s):
    f = font("Inter-Bold.otf", 34); w = d.textlength(s, font=f)
    d.rectangle([x, y, x + w + 40, y + 58], fill=RED); d.text((x + 20, y + 9), s, font=f, fill=WHITE)

def sting():
    img = bg(7, 0.14); moon(img, W // 2, 330, 120); wordmark(img, 560)
    ctext(ImageDraw.Draw(img), 780, "Setiap Malam Ada Ceritanya", font("InterDisplay-MediumItalic.otf", 46), (180, 185, 192))
    img.save(os.path.join(ROOT, "MM_E001_SC_007.png"))

def fakta():
    img = bg(3, 0.06); d = ImageDraw.Draw(img); label(d, 160, 150, "FAKTA")
    ctext(d, 215, "2015", font("InterDisplay-Bold.otf", 150), GOLD)
    lines = ["Polis daerah Bentong menafikan pernah menerima", "laporan kemalangan akibat gangguan hantu.", "",
             "Punca sebenar menurut polis:", "pemanduan laju dan jalan yang berliku."]
    f = font("InterDisplay-Medium.otf", 54)
    for i, s in enumerate(lines): ctext(d, 410 + i * 68, s, f, WHITE if i != 3 else (180, 185, 192))
    d.text((330, 163), "Sumber: Berita Harian, Disember 2015 (parafrasa)", font=font("Inter-Medium.otf", 30), fill=(150, 155, 162))
    img.save(os.path.join(ROOT, "MM_E001_SC_015.png"))

def dramatisasi():
    img = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(img)
    ctext(d, 450, "DRAMATISASI", font("InterDisplay-Bold.otf", 110), WHITE, spacing=18)
    d.rectangle([W / 2 - 220, 600, W / 2 + 220, 605], fill=RED)
    ctext(d, 640, "Watak dan peristiwa dalam kisah ini adalah rekaan.", font("InterDisplay-Medium.otf", 46), (180, 185, 192))
    img.save(os.path.join(ROOT, "MM_E001_SC_016.png"))

def endcard():
    img = bg(11, 0.12); moon(img, W // 2, 180, 70); wordmark(img, 290, 96)
    d = ImageDraw.Draw(img)
    ctext(d, 460, "Pandu dengan selamat. Rehat bila mengantuk.", font("InterDisplay-Medium.otf", 50), GOLD)
    # lower ~45% left clear for YouTube end-screen elements (video + subscribe)
    img.save(os.path.join(ROOT, "MM_E001_SC_039.png"))

if __name__ == "__main__":
    sting(); fakta(); dramatisasi(); endcard(); print("cards written to", os.path.abspath(ROOT))
