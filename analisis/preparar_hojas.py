"""Une los recortes de línea en hojas de cinco para leerlos con comodidad.

Uso:  python3 -I analisis/preparar_hojas.py <carpeta_proyecto>     (antes, analisis/recortar_lineas.py)
"""
import sys
from pathlib import Path

from PIL import Image

DER = Path(sys.argv[1]) / "datos" / "derivados"
(DER / "hojas").mkdir(exist_ok=True)
lineas = sorted((DER / "lineas").glob("[0-9]*.png"))
for i in range(0, len(lineas), 5):
    ims = [Image.open(p) for p in lineas[i:i + 5]]
    hoja = Image.new("RGB", (max(m.width for m in ims), sum(m.height + 8 for m in ims)), "black")
    y = 0
    for m in ims:
        hoja.paste(m, (0, y))
        y += m.height + 8
    hoja.save(DER / "hojas" / f"hoja_{i // 5 + 1:02d}.png")
print(-(-len(lineas) // 5), "hojas")
