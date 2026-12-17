"""Reusable Malam Misteri thumbnail composer (house style: navy vignette on the text side,
huge Inter Display Black text, one gold keyword, red glow + red underline, MM mark).
python3 mm_thumb_variant.py BASE.png OUT.png left|right "LINE1|LINE2|*GOLD*" """
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
base_p, out_p, side, spec = sys.argv[1:5]
img = Image.open(base_p).convert("RGB").resize((1280, 720), Image.LANCZOS); W, H = img.size
F = "/usr/share/fonts/opentype/inter/"; fb = F + "InterDisplay-Black.otf"
navy = Image.new("RGB", (W, H), (7, 9, 13))
v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
for x in range(W):
    r = x / (W * 0.62) if side == "left" else (W - x) / (W * 0.62)
    dv.line([(x, 0), (x, H)], fill=int(max(0, 185 * (1 - r))))
img = Image.composite(navy, img, v)
ev = Image.new("L", (W, H), 0); ImageDraw.Draw(ev).ellipse([-W * .25, -H * .35, W * 1.25, H * 1.35], fill=255)
img = Image.composite(img, Image.blend(img, navy, 0.7), ev.filter(ImageFilter.GaussianBlur(120)))
lines = [(t.strip("*"), (201, 162, 39) if t.startswith("*") else (230, 232, 234)) for t in spec.split("|")]
txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(txt)
maxw = W * 0.5; sizes = []
for t, c in lines:
    s = 190 if c != (230, 232, 234) else 150
    while dt.textlength(t, font=ImageFont.truetype(fb, s)) > maxw: s -= 4
    sizes.append(s)
heights = [dt.textbbox((0, 0), t, font=ImageFont.truetype(fb, s))[3] - dt.textbbox((0, 0), t, font=ImageFont.truetype(fb, s))[1] for (t, _), s in zip(lines, sizes)]
y = (H - (sum(heights) + 20 * (len(lines) - 1))) / 2 - 20
for (t, c), s, h in zip(lines, sizes, heights):
    f = ImageFont.truetype(fb, s); bb = dt.textbbox((0, 0), t, font=f); w = bb[2] - bb[0]
    x = 60 if side == "left" else W - 60 - w
    dt.text((x - bb[0], y - bb[1]), t, font=f, fill=c + (255,)); y += h + 20
ux0 = 60 if side == "left" else W - 360
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 230), mask=txt.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(10))
gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gl.paste((122, 15, 20, 140), mask=txt.split()[3]); gl = gl.filter(ImageFilter.GaussianBlur(28))
b = img.convert("RGBA")
for layer, off in ((gl, (0, 0)), (sh, (6, 8))):
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tmp.paste(layer, off); b = Image.alpha_composite(b, tmp)
b = Image.alpha_composite(b, txt); d = ImageDraw.Draw(b)
d.rectangle([ux0, y + 2, ux0 + 300, y + 8], fill=(122, 15, 20, 255))
fm = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 34)
mx = 60 if side == "left" else W - 300
d.text((mx, H - 70), "MM", font=fm, fill=(230, 232, 234, 200))
d.text((mx + d.textbbox((0, 0), "MM", font=fm)[2] + 14, H - 60), "MALAM MISTERI", font=ImageFont.truetype(F + "Inter-SemiBold.otf", 20), fill=(230, 232, 234, 170))
b.convert("RGB").save(out_p, optimize=True); print(out_p, os.path.getsize(out_p))
