"""Builds the locally-made E002 cards (no AI credits), reusing the E001 card helpers:
009 sting (copy of E001 sting), 014 KISAH BENAR / LAKONAN SEMULA disclaimer, 043 end card.
1920x1080 PNG into EPISODE_002/IMAGES/SCENES/."""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from mm_e001_cards import bg, moon, wordmark, ctext, label, font, W, H, BLACK, RED, WHITE, GOLD
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "EPISODE_002", "IMAGES", "SCENES")
E1 = os.path.join(HERE, "..", "..", "EPISODE_001", "IMAGES", "SCENES")
GREY = (180, 185, 192)

def sting():
    shutil.copy(os.path.join(E1, "MM_E001_SC_007.png"), os.path.join(OUT, "MM_E002_SC_009.png"))

def disclaimer():
    img = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(img)
    ctext(d, 330, "KISAH BENAR", font("InterDisplay-Bold.otf", 110), WHITE, spacing=18)
    d.rectangle([W / 2 - 220, 480, W / 2 + 220, 485], fill=RED)
    ctext(d, 520, "LAKONAN SEMULA", font("InterDisplay-Bold.otf", 52), GOLD, spacing=10)
    f = font("InterDisplay-Medium.otf", 40)
    for i, s in enumerate(["Adegan ialah lakonan semula berdasarkan keterangan", "di mahkamah dan laporan media.",
                           "Tiada wajah sebenar digunakan."]):
        ctext(d, 615 + i * 54, s, f, GREY)
    img.save(os.path.join(OUT, "MM_E002_SC_014.png"))

def endcard():
    img = bg(13, 0.12); moon(img, W // 2, 150, 60); wordmark(img, 240, 88)
    d = ImageDraw.Draw(img)
    ctext(d, 400, "Ingatan buat mangsa.", font("InterDisplay-MediumItalic.otf", 56), GOLD)
    f = font("Inter-Medium.otf", 26)
    ctext(d, 492, "Sumber: Al Jazeera · The Star · Borneo Post · FMT · Malaysiakini · AP · NPR · CBS · PBS Frontline · CNN", f, GREY)
    # lower ~45% left clear for YouTube end-screen elements (video + subscribe)
    img.save(os.path.join(OUT, "MM_E002_SC_043.png"))

if __name__ == "__main__":
    sting(); disclaimer(); endcard(); print("cards written to", os.path.abspath(OUT))
