# -*- coding: utf-8 -*-
"""Converte _fonte/originais em WebP responsivo em site/img. Uso: python _fonte/imagens.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
ORIG = RAIZ / "_fonte" / "originais"
IMG = RAIZ / "site" / "img"
IMG.mkdir(parents=True, exist_ok=True)

def abrir(nome):
    return ImageOps.exif_transpose(Image.open(ORIG / nome)).convert("RGB")

def salvar(nome, im, larguras):
    for w in sorted({min(w, im.width) for w in larguras}):
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(IMG / f"{nome}-{w}.webp", "WEBP", quality=76, method=6)

# geradas por IA (ilustrativas)
for nome, arq in [("porta-noite", 1), ("fechadura-digital", 2), ("copia-chave", 3), ("fechadura", 4),
                  ("chave-codificada", 5), ("abertura-carro", 6)]:
    salvar(nome, abrir(f"jschaveiro-ia-{arq}.png"), [480, 960, 1536])

# fotos reais do cliente
lc = abrir("real-loja-carro.jpg")
salvar("loja-carro", lc, [480, 960, 1600])
loja = abrir("real-loja.jpg")              # retrato -> recorte 4:3 no quiosque
salvar("loja", loja.crop((0, 600, 900, 1275)), [480, 900])
carro = abrir("real-carro.jpg")
salvar("carro", carro.crop((0, 90, 640, 570)), [480, 640])

# imagem de compartilhamento 1200x630
og = ImageOps.fit(abrir("jschaveiro-ia-1.png"), (1200, 630), Image.LANCZOS)
d = ImageDraw.Draw(og)
F = "C:/Windows/Fonts/"
g = ImageFont.truetype(F + "seguibl.ttf", 76)
m = ImageFont.truetype(F + "segoeuib.ttf", 38)
d.text((60, 160), "JS Chaveiro", font=g, fill="#ffffff")
d.text((60, 255), "Niterói 24 horas", font=ImageFont.truetype(F + "seguibl.ttf", 54), fill="#ffc91a")
d.text((60, 360), "Residencial • Automotivo", font=m, fill="#d5dbea")
d.text((60, 460), "WhatsApp (21) 97019-0911", font=m, fill="#ffffff")
og.save(IMG / "og.jpg", quality=82, optimize=True, progressive=True)

# ícone
ic = Image.new("RGB", (180, 180), "#ffc91a")
d = ImageDraw.Draw(ic)
d.text((90, 92), "JS", font=ImageFont.truetype(F + "ariblk.ttf", 84), fill="#d81f26", anchor="mm")
ic.save(RAIZ / "site" / "apple-touch-icon.png", optimize=True)
print("ok")
