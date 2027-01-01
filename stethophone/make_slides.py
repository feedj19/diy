#!/usr/bin/env python3
"""Génère les diapos du tutoriel Stéthophone (charte Sys69)."""
import json
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG     = (0x0B, 0x19, 0x2C)   # Bleu nuit Sys69
CYAN   = (0x2D, 0x89, 0xB8)   # Bleu cyan
STEEL  = (0x1B, 0x6B, 0x93)   # Bleu acier
ICE    = (0xF4, 0xF7, 0xFA)   # Bleu glace
SLATE  = (0x1E, 0x29, 0x3B)   # Ardoise foncée

F = "/workspace/tuto/fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
INTER_BLACK = lambda s: font("Inter-Black.ttf", s)
INTER_XB    = lambda s: font("Inter-ExtraBold.ttf", s)
INTER_SB    = lambda s: font("Inter-SemiBold.ttf", s)
INTER_R     = lambda s: font("Inter-Regular.ttf", s)
PLEX_R      = lambda s: font("IBMPlexSans-Regular.ttf", s)
PLEX_SB     = lambda s: font("IBMPlexSans-SemiBold.ttf", s)
PLEX_B      = lambda s: font("IBMPlexSans-Bold.ttf", s)
MONO_R      = lambda s: font("JetBrainsMono-Regular.ttf", s)
MONO_B      = lambda s: font("JetBrainsMono-Bold.ttf", s)

ASSETS = "/workspace/tuto/assets/"
OUT = "/workspace/tuto/slides/"

logo_full = Image.open(ASSETS + "logo_cartouche.png").convert("RGBA")

def logo_at(draw_img, x, y, w):
    h = int(logo_full.height * w / logo_full.width)
    draw_img.paste(logo_full.resize((w, h), Image.LANCZOS), (x, y), logo_full.resize((w, h), Image.LANCZOS))
    return h

def tracked(d, xy, text, fnt, fill, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + tracking

def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def new_slide():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)

def chrome(d, num, total=10):
    """Logo en haut à gauche + pied de page commun à toutes les diapos."""
    logo_at(d._image if hasattr(d, "_image") else None, 0, 0, 0) if False else None
    return d

def add_logo(img, w=112, x=48, y=44):
    h = int(logo_full.height * w / logo_full.width)
    lg = logo_full.resize((w, h), Image.LANCZOS)
    img.paste(lg, (x, y), lg)

def footer(d, num, total=10):
    d.line([(48, H - 64), (W - 48, H - 64)], fill=CYAN, width=2)
    d.text((48, H - 52), "Stéthophone — DIY expert · François DUSSAUD", font=PLEX_R(22), fill=CYAN)
    right = f"SYS69 @sys69   {num:02d}/{total:02d}"
    d.text((W - 48 - d.textlength(right, font=MONO_R(20)), H - 52), right, font=MONO_R(20), fill=CYAN)

def kicker_title(d, num_txt, title, y=210, max_w=700):
    f = INTER_BLACK(76)
    lines = wrap(d, title, f, max_w)
    th = len(lines) * 84
    d.rectangle([210, y, 222, y + 52 + th], fill=CYAN)
    tracked(d, (246, y), num_txt, INTER_XB(40), CYAN, 6)
    ty = y + 52
    for ln in lines:
        d.text((246, ty), ln, font=f, fill=ICE)
        ty += 84

def body_lines(d, lines, x=246, y=430, max_w=640, size=34, gap=18, color=ICE, fnt=None):
    fnt = fnt or PLEX_R
    f = fnt(size)
    for ln in lines:
        for wln in wrap(d, ln, f, max_w):
            d.text((x, y), wln, font=f, fill=color)
            y += size + 10
        y += gap
    return y

def photo_panel(img, d, path, box, radius=26, border=True):
    """Colle une photo dans un cadre à coins arrondis (cover)."""
    x0, y0, x1, y1 = box
    pw, ph = x1 - x0, y1 - y0
    ph_img = Image.open(ASSETS + path).convert("RGB")
    s = max(pw / ph_img.width, ph / ph_img.height)
    nw, nh = int(ph_img.width * s), int(ph_img.height * s)
    ph_img = ph_img.resize((nw, nh), Image.LANCZOS)
    left = (nw - pw) // 2
    top = (nh - ph) // 2
    ph_img = ph_img.crop((left, top, left + pw, top + ph))
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], radius=radius, fill=255)
    img.paste(ph_img, (x0, y0), mask)
    if border:
        ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1 - 1, y1 - 1], radius=radius, outline=CYAN, width=3)

slides = []

# ---------- Diapo 1 : Titre ----------
img, d = new_slide()
add_logo(img)
d.rectangle([0, H - 14, W, H], fill=CYAN)
tracked(d, (210, 250), "DIY — EXPERT", INTER_XB(46), CYAN, 14)
d.text((206, 330), "Stéthophone", font=INTER_BLACK(168), fill=ICE)
d.text((212, 540), "François DUSSAUD", font=INTER_SB(64), fill=CYAN)
d.text((212, 640), "Fabriquez un combiné téléphonique", font=PLEX_R(40), fill=ICE)
d.text((212, 696), "à partir d'un stéthoscope.", font=PLEX_R(40), fill=ICE)
d.text((212, 830), "SYS69 · @sys69", font=MONO_B(26), fill=STEEL)
footer(d, 1)
slides.append(("slide01_titre.png", 7.0, img))

# ---------- Diapo 2 : Le principe ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "LE PRINCIPE", "Stéthoscope + smartphone", max_w=1600)
body_lines(d, [
    "Un stéthoscope, un smartphone, une feuille d'aluminium :",
    "le pavillon du stéthoscope canalise le son, la feuille",
    "d'aluminium fait office de micro, et le plastique",
    "thermoformé fixe l'ensemble sur le téléphone.",
], y=440, size=36)
d.rounded_rectangle([246, 700, 1100, 780], radius=16, outline=CYAN, width=2)
d.text((272, 718), "Objectif : un combiné DIY, 100 % local, zéro cloud.", font=PLEX_SB(30), fill=ICE)
footer(d, 2)
slides.append(("slide02_principe.png", 8.0, img))

# ---------- Diapo 3 : Matériaux ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "ÉTAPE 01", "Matériaux & outils")
body_lines(d, [
    "Pistolet à air chaud 300 W",
    "Papier aluminium",
    "Bouteille en plastique + bouchon",
    "Ruban adhésif, cutter",
    "Stéthoscope",
], y=440, size=34)
photo_panel(img, d, "materiel.jpg", (960, 240, 1872, 950))
footer(d, 3)
slides.append(("slide03_materiel.png", 8.0, img))

# ---------- Diapo 4 : Le micro ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "ÉTAPE 02", "Le micro en aluminium")
body_lines(d, [
    "Enveloppez l'embout dans du papier",
    "aluminium froissé : il capte les",
    "vibrations et fait office de micro.",
    "Posez l'ensemble à plat, bien tassé.",
], y=440, size=36)
photo_panel(img, d, "micro.jpg", (960, 240, 1872, 950))
footer(d, 4)
slides.append(("slide04_micro.png", 8.0, img))

# ---------- Diapo 5 : La bouteille ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "ÉTAPE 03", "Préparer la bouteille")
body_lines(d, [
    "Coupez le goulot au cutter.",
    "Écrasez le plastique pour aplatir",
    "le col et ajuster le diamètre.",
], y=440, size=36)
photo_panel(img, d, "filetage.jpg", (960, 240, 1872, 590))
photo_panel(img, d, "goulot.jpg", (960, 620, 1872, 950))
footer(d, 5)
slides.append(("slide05_bouteille.png", 8.0, img))

# ---------- Diapo 6 : Air chaud ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "ÉTAPE 04", "Thermoformer au pistolet")
body_lines(d, [
    "Chauffez le film plastique au pistolet",
    "à air chaud (300 W) pour le tendre",
    "autour de l'emballage.",
    "Attention : buse brûlante !",
], y=440, size=36)
photo_panel(img, d, "airchaud.jpg", (960, 240, 1872, 950))
footer(d, 6)
slides.append(("slide06_airchaud.png", 8.0, img))

# ---------- Diapo 7 : Assemblage ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "ÉTAPE 05", "Assemblage sur le smartphone")
body_lines(d, [
    "Posez le smartphone sur la feuille",
    "d'aluminium, écran vers le haut.",
    "Repliez les bords pour enfermer",
    "le bas du téléphone dans le film.",
], y=440, size=36)
photo_panel(img, d, "assemblage.jpg", (960, 240, 1872, 950))
footer(d, 7)
slides.append(("slide07_assemblage.png", 8.0, img))

# ---------- Diapo 8 : Résultat ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "ÉTAPE 06", "Résultat : le Stéthophone")
body_lines(d, [
    "Le combiné est terminé : le stéthoscope",
    "se branche sur le bas du téléphone,",
    "le micro aluminium est en place.",
    "Testez l'appel !",
], y=440, size=36)
photo_panel(img, d, "resultat.jpg", (960, 240, 1872, 950))
footer(d, 8)
slides.append(("slide08_resultat.png", 9.0, img))

# ---------- Diapo 9 : Récap ----------
img, d = new_slide()
add_logo(img)
kicker_title(d, "RÉCAP", "Les 6 étapes en un coup d'œil")
steps = [
    ("01", "Rassembler matériaux & outils"),
    ("02", "Confectionner le micro en aluminium"),
    ("03", "Préparer la bouteille plastique"),
    ("04", "Thermoformer le film au pistolet à air chaud"),
    ("05", "Assembler l'ensemble sur le smartphone"),
    ("06", "Tester le Stéthophone terminé"),
]
y = 420
for n, s in steps:
    d.text((246, y), n, font=MONO_B(40), fill=CYAN)
    d.text((330, y + 2), s, font=PLEX_R(38), fill=ICE)
    y += 92
footer(d, 9)
slides.append(("slide09_recap.png", 9.0, img))

# ---------- Diapo 10 : Crédits ----------
img, d = new_slide()
add_logo(img)
d.rectangle([0, H - 14, W, H], fill=CYAN)
tracked(d, (210, 240), "DIY — EXPERT", INTER_XB(40), CYAN, 12)
d.text((206, 310), "Stéthophone", font=INTER_BLACK(120), fill=ICE)
d.text((212, 470), "François DUSSAUD", font=INTER_SB(56), fill=CYAN)
d.text((212, 580), "« Valoriser la data pour mobiliser vos collaborateurs", font=PLEX_R(34), fill=ICE)
d.text((212, 628), "et accélérer votre croissance » — slogan Sys69", font=PLEX_R(34), fill=ICE)
d.text((212, 740), "frdrussaud@gmail.com", font=MONO_B(32), fill=CYAN)
d.text((212, 830), "SYS69 · @sys69 · sys69.fr", font=MONO_R(26), fill=STEEL)
footer(d, 10)
slides.append(("slide10_credits.png", 9.0, img))

for name, dur, im in slides:
    im.save(OUT + name)
    print("OK", name, dur)

with open("/workspace/tuto/slides/durations.json", "w") as fh:
    json.dump([{"file": n, "dur": d} for n, d, _ in slides], fh, indent=1)
print("total duree:", sum(d for _, d, _ in slides), "s")
