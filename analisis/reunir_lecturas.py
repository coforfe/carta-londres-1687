"""Reúne las lecturas en una tabla, signo a signo, sin decidir los desacuerdos.

Uso:  python3 -I analisis/reunir_lecturas.py <carpeta_proyecto>

Escribe resultados/transcripcion_reunida.csv con el estado de cada signo:
  dos iguales     dos lecturas con la misma base y raya
  dos distintas   dos lecturas que no coinciden (pendiente de revisar sobre la imagen)
  una sola        solo hay una lectura de esa línea
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
# Se reutilizan leer() y alinear() de la prueba 1 sin ejecutar su parte principal
codigo = (ROOT / "analisis" / "prueba_acuerdo_transcripcion.py").read_text(encoding="utf-8").split('if sys.argv[2] == "calibrar":')[0]
m = {"__name__": "prueba1"}
exec(compile(codigo, "prueba1", "exec"), m)
A, B = (m["leer"](RES / f"prueba_acuerdo_transcripcion_{l}.txt") for l in ("lector1", "lector2"))
txt = lambda s: "".join(s[:3]) if s else ""
filas, estado, por_linea = [], Counter(), Counter()
for folio, n in m["FOLIOS"].items():
    for i in range(1, n + 1):
        k = f"{folio}_{i:02d}"
        a, b = A.get(k), B.get(k)
        if a and b:
            pares = [(a[x] if x is not None else None, b[y] if y is not None else None) for x, y in m["alinear"](a, b)]
        else:
            pares = [(s, None) for s in a] if a else [(None, s) for s in b]
        for o, (x, y) in enumerate(pares, 1):
            e = "una sola" if not (a and b) else "dos iguales" if x and y and x[:2] == y[:2] else "dos distintas"
            estado[e] += 1
            duda = int(any(s and s[3] for s in (x, y)))
            filas.append([k, "A" if folio in ("20v", "21r", "21v", "22r", "22v") else "B+C", o, txt(x), txt(y), e, duda])
with open(RES / "transcripcion_reunida.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["linea", "pasaje", "orden", "lector1", "lector2", "estado", "duda"])
    w.writerows(filas)
print(len(filas), "signos;", dict(estado), "; por pasaje:", dict(Counter(r[1] for r in filas)), "; con duda:", sum(r[6] for r in filas))
