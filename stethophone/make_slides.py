#!/usr/bin/env python3
"""Diapos 1:1 (1080x1080) — intro/fin avec texte, photos plein cadre, logo partout."""
import json, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1080
BG    = (0x0B, 0x19, 0x2C)
CYAN  = (0x2D, 0x89, 0xB8)
ICE   = (0xF4, 0xF7, 0xFA)

F = "/workspace/tuto/fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
INTER_BLACK = lambda s: font("Inter-Black.ttf", s)
INTER_XB    = lambda s: font("Inter-ExtraBold.ttf", s)
INTER_SB    = lambda s: font("Inter-SemiBold.ttf", s)
MONO_B      = lambda s: font("JetBrainsMono-Bold.ttf", s)

ASSETS = "/workspace/tuto/assets/"
OUT = "/workspace/tuto/slides/"
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))

logo_full = Image.open(ASSETS + "logo_cartouche.png").convert("RGBA")

def add_logo(img, w=96, x=36, y=36):
    h = int(logo_full.height * w / logo_full.width)
    lg = logo_full.resize((w, h), Image.LANCZOS)
    img.paste(lg, (x, y), lg)

def tracked_center(d, cy, text, fnt, fill, tracking):
    tw = sum(d.textlength(ch, font=fnt) for ch in text) + tracking * (len(text) - 1)
    x = (W - tw) / 2
    for ch in text:
        d.text((x, cy), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + tracking

def text_slide():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    add_logo(img)
    d.rectangle([0, H - 10, W, H], fill=CYAN)
    tracked_center(d, 330, "Stéthophone", INTER_BLACK(118), ICE, 2)
    tracked_center(d, 500, "DIY - Expert", INTER_XB(52), CYAN, 10)
    d.text(((W - d.textlength("François DUSSAUD", font=INTER_SB(46))) / 2, 600),
           "François DUSSAUD", font=INTER_SB(46), fill=ICE)
    d.text(((W - d.textlength("Sys69", font=MONO_B(40))) / 2, 690),
           "Sys69", font=MONO_B(40), fill=CYAN)
    return img

def photo_slide(path):
    img = Image.new("RGB", (W, H), BG)
    p = Image.open(ASSETS + path).convert("RGB")
    s = max(W / p.width, H / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    l = (p.width - W) // 2
    t = (p.height - H) // 2
    img.paste(p.crop((l, t, l + W, t + H)), (0, 0))
    add_logo(img)
    return img

slides = []
slides.append(("slide01_intro.png", 6.0, text_slide()))
photos = ["materiel.jpg", "micro.jpg", "bouteille.jpg", "goulot.jpg",
          "filetage.jpg", "airchaud.jpg", "resultat.jpg"]
for i, p in enumerate(photos, start=2):
    slides.append((f"slide{i:02d}_photo.png", 7.0, photo_slide(p)))
slides.append(("slide09_fin.png", 7.0, text_slide()))

for name, dur, im in slides:
    im.save(OUT + name)
    print("OK", name, dur)
with open(OUT + "durations.json", "w") as fh:
    json.dump([{"file": n, "dur": d} for n, d, _ in slides], fh, indent=1)
print("total:", sum(d for _, d, _ in slides), "s | slides:", len(slides))
