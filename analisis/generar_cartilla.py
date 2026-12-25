"""Dibuja figuras/cartilla_signos.png: ejemplos reales de cada clase de signo y de las parejas que se confunden.

Uso:  python3 -I analisis/generar_cartilla.py <carpeta_proyecto>     (antes, analisis/recortar_lineas.py)
"""
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(sys.argv[1])
LIN = ROOT / "datos" / "derivados" / "lineas"
X0 = {"20v": 335, "21r": 1270, "21v": 335, "22r": 1255, "22v": 335, "23r": 1250, "23v": 340}
AN, AL, COLS = 210, 236, 8
celdas = list(csv.DictReader(open(ROOT / "analisis" / "cartilla.csv", encoding="utf-8")))
filas = -(-len(celdas) // COLS)
hoja = Image.new("RGB", (COLS * AN, filas * (AL + 40)), "white")
d = ImageDraw.Draw(hoja)
for i, c in enumerate(celdas):
    im = Image.open(LIN / f"{c['linea']}.png")
    cx = (int(c["x"]) - X0[c["linea"][:3]]) * 3
    r = im.crop((cx - AN // 2 + 4, 34, cx + AN // 2 - 4, 34 + AL - 4))
    x, y = i % COLS * AN, i // COLS * (AL + 40)
    hoja.paste(r, (x + 4, y + 38))
    d.text((x + 8, y + 6), c["codigo"], fill="black", font_size=26)
hoja.save(ROOT / "figuras" / "cartilla_signos.png", optimize=True)
print(len(celdas), "ejemplos")
