"""Recorta las líneas en cifra de los ff. 20v a 23v a partir de los PDF de la BNE.

Uso:  python3 -I analisis/recortar_lineas.py <carpeta_proyecto>

Saca la imagen guardada en cada PDF, endereza un poco cada bloque en cifra (inclinación que hace más nítidas las líneas), localiza
las líneas por la cantidad de tinta de cada fila y guarda en datos/derivados/:
  lineas/<folio>_<línea>.png      una línea ampliada 3 veces, con regla (posición x en la imagen original)
  lineas.csv                      folio, línea, imagen, inclinación y altura de cada línea
No modifica los originales. Necesita numpy, Pillow y PyMuPDF.
"""
import csv
import io
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(sys.argv[1])
SAL = ROOT / "datos" / "derivados"
(SAL / "lineas").mkdir(parents=True, exist_ok=True)
# folio: imagen, recuadro del bloque en cifra (x0, y0, x1, y1) y número de líneas contadas a ojo
BLOQUES = {
    "20v": (23, (335, 875, 1012, 1350), 7), "21r": (23, (1270, 45, 1985, 1360), 19), "21v": (24, (335, 50, 1014, 1355), 19),
    "22r": (24, (1255, 65, 1985, 1350), 19), "22v": (25, (335, 50, 1014, 262), 3), "23r": (25, (1250, 598, 1975, 1370), 11),
    "23v": (26, (340, 55, 1012, 935), 13),
}
ESCALA, ARRIBA, ABAJO = 3, 44, 40


def imagen(n):
    d = pymupdf.open(ROOT / "datos" / "raw" / f"bne_mss9400_img0{n}.pdf")
    return Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])["image"])).convert("RGB")


def inclinar(im, k):
    """Desplaza cada columna k·x píxeles hacia arriba."""
    return im.transform(im.size, Image.AFFINE, (1, 0, 0, k, 1, 0), Image.BICUBIC, fillcolor=(235, 225, 200))


def tinta(im):
    g = np.asarray(im.convert("L"), float)
    fondo = np.asarray(im.convert("L").resize((im.width // 24, im.height // 24)).resize(im.size, Image.BICUBIC), float)
    return np.clip(fondo - g - 25, 0, 60)


def lineas(perfil, n):
    """Las n filas con más tinta separadas al menos 45 píxeles."""
    p = np.convolve(perfil, np.hanning(25) / np.hanning(25).sum(), "same")
    libres, picos = p.copy(), []
    while len(picos) < n:
        y = int(np.argmax(libres))
        picos.append(y)
        libres[max(0, y - 45):y + 46] = -1
    return sorted(picos)


filas = []
for folio, (n, (x0, y0, x1, y1), cuantas) in BLOQUES.items():
    ori = imagen(n)
    m = 60
    bloque = ori.crop((x0, y0 - m, x1, y1 + m))
    pruebas = [(np.var(tinta(inclinar(bloque, k))[m:-m].sum(1)), k) for k in np.arange(-0.05, 0.0501, 0.0025)]
    k = float(max(pruebas)[1])
    recto = inclinar(bloque, k)
    ys = lineas(tinta(recto)[m:-m].sum(1), cuantas)
    for i, y in enumerate(ys, 1):
        c = recto.crop((0, y + m - ARRIBA, recto.width, y + m + ABAJO))
        c = c.resize((c.width * ESCALA, c.height * ESCALA), Image.LANCZOS)
        hoja = Image.new("RGB", (c.width, c.height + 34), "white")
        hoja.paste(c, (0, 34))
        d = ImageDraw.Draw(hoja)
        for x in range((x0 // 50 + 1) * 50, x1, 50):
            d.line([((x - x0) * ESCALA, 24), ((x - x0) * ESCALA, 33)], fill="red", width=2)
            d.text(((x - x0) * ESCALA + 4, 4), str(x), fill="red", font_size=18)
        d.text((4, 4), f"{folio}-{i:02d}", fill="blue", font_size=20)
        hoja.save(SAL / "lineas" / f"{folio}_{i:02d}.png")
        filas.append([folio, i, n, round(k, 4), y0 + y])
    print(folio, "inclinación", round(k, 4), "alturas", [y0 + y for y in ys])
with open(SAL / "lineas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["folio", "linea", "imagen", "inclinacion", "y"])
    w.writerows(filas)
print(len(filas), "líneas")
