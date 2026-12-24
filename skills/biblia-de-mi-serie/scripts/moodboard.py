#!/usr/bin/env python3
"""Junta las imágenes de mi-serie/moodboard/ en una sola hoja y saca sus colores principales.

Uso:  python3 moodboard.py mi-serie        (necesita Pillow: python3 -m pip install pillow)
Deja: mi-serie/moodboard/_hoja.jpg (para mirarlas todas juntas) y dice los 6 colores que más se repiten.
Las imágenes son inspiración privada: no se suben a Higgsfield ni se copian.
"""
import sys
from pathlib import Path
try:
    from PIL import Image, ImageDraw, ImageOps
except ImportError:
    sys.exit("Falta Pillow. Instálalo con:  python3 -m pip install pillow")

carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else "mi-serie") / "moodboard"
carpeta.mkdir(parents=True, exist_ok=True)
fotos, malas = [], []
for f in sorted(carpeta.iterdir()):
    if f.name.startswith(("_", ".")) or not f.is_file():
        continue
    try:
        with Image.open(f) as im:
            fotos.append((f.name, ImageOps.exif_transpose(im).convert("RGB")))
    except Exception:
        malas.append(f.name)
if malas:
    print("No pude abrir (guárdalas como JPG o PNG):", ", ".join(malas))
if not fotos:
    sys.exit(f"No hay imágenes en {carpeta}. Guarda ahí de 9 a 12.")
L, COLS = 360, 4
filas = -(-len(fotos) // COLS)
hoja = Image.new("RGB", (COLS * L, filas * L + 120), "#111111")
mini = Image.new("RGB", (len(fotos) * 60, 60))
for i, (_, im) in enumerate(fotos):
    hoja.paste(ImageOps.pad(im, (L - 8, L - 8), color="#111111"), ((i % COLS) * L + 4, (i // COLS) * L + 4))
    mini.paste(ImageOps.fit(im, (60, 60)), (i * 60, 0))
q = mini.quantize(6, method=Image.Quantize.MEDIANCUT)
pal, tot = q.getpalette(), mini.width * mini.height
colores = [(n / tot, tuple(pal[c * 3:c * 3 + 3])) for n, c in sorted(q.getcolors(), reverse=True)]
d = ImageDraw.Draw(hoja)
for i, (_, rgb) in enumerate(colores):
    w = COLS * L / len(colores)
    d.rectangle((i * w, filas * L + 8, (i + 1) * w, filas * L + 120), fill=rgb)
hoja.save(carpeta / "_hoja.jpg", quality=88)
print(f"{len(fotos)} imágenes" + ("" if 9 <= len(fotos) <= 12 else " (lo ideal son de 9 a 12)"))
print("Colores:", " · ".join(f"#{r:02X}{g:02X}{b:02X} {p:.0%}" for p, (r, g, b) in colores))
print("Hoja:", carpeta / "_hoja.jpg")
