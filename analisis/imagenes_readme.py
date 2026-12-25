"""Imágenes de los README, sacadas de las fotos ya guardadas y sin texto dentro.

Uso:  python3 -I analisis/imagenes_readme.py <carpeta_proyecto>
"""
import io
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(sys.argv[1])


def pagina(n, caja, salida, marcas=(), ancho=1400):
    d = pymupdf.open(ROOT / "datos" / "raw" / f"bne_mss9400_img0{n}.pdf")
    im = Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])["image"])).convert("RGB").crop(caja)
    k = ancho / im.width
    im = im.resize((ancho, round(im.height * k)), Image.LANCZOS)
    dib = ImageDraw.Draw(im)
    for x0, y0, x1, y1, color in marcas:
        dib.rectangle([(x0 - caja[0]) * k, (y0 - caja[1]) * k, (x1 - caja[0]) * k, (y1 - caja[1]) * k], outline=color, width=4)
    ruta = ROOT / salida
    ruta.parent.mkdir(parents=True, exist_ok=True)
    im.save(ruta, quality=88, optimize=True)
    print(salida, im.size)


AZUL = (30, 90, 190)
VERDE = (30, 125, 60)
pagina(25, (1200, 440, 1975, 985), "docs/img/resumen/1_de_claro_a_cifra.jpg", [(1436, 598, 1950, 662, AZUL)])
ROJO = (190, 40, 40)
pagina(23, (1270, 45, 1985, 830), "docs/img/pruebas/002_011_grupo_repetido.jpg", [(1470, 60, 1694, 116, ROJO), (1546, 740, 1794, 794, ROJO)])
pagina(23, (1290, 325, 1985, 505), "docs/img/pruebas/012_021_ce_con_y_sin_raya.jpg", [(1524, 396, 1564, 432, ROJO), (1574, 396, 1614, 432, AZUL)])
pagina(23, (1290, 375, 1985, 585), "docs/img/pruebas/022_031_tres_formas.jpg", [(1674, 398, 1720, 438, ROJO), (1780, 396, 1816, 428, AZUL), (1914, 400, 1966, 430, VERDE)])
