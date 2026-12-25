"""Cómo está hecha la clave de Ronquillo de 1675: qué clase de valor tiene cada forma de signo y si los números van por filas de cinco (ra, re, ri, ro, ru).

Uso:  python3 -I analisis/describir_clave_1675.py .

Descripción hecha después de la prueba 37, con los valores ya a la vista. No es una prueba y no dice nada de la carta de 1687.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc

ROOT = Path(sys.argv[1])
m = json.loads((ROOT / "datos/derivados/ronquillo_dic1675/clave/CLAVE_K2_2026-12-14_2045.json").read_text(encoding="utf-8"))["map"]
n = {s: int(s.rstrip("+")) for s in m if s.rstrip("+").isdigit()}
forma = lambda s: "con letras" if s[0].isalpha() else "otro" if s not in n else "número menor de 100" if n[s] < 100 else "número de 100 o más"
clase = lambda v: "nulo" if not v else "letra" if len(v) == 1 else "dos letras" if len(v) == 2 else "más largo"
c = Counter((forma(s), clase(v)) for s, v in m.items())
filas = [[f, *(c[f, k] for k in ("letra", "dos letras", "más largo", "nulo"))] for f in ("con letras", "número menor de 100", "número de 100 o más", "otro")]

# Filas de cinco números, del 10 al 79: la vocal que toca es a, e, i, o, u según el resto de dividir entre 5
dentro = [s for s in m if s in n and 10 <= n[s] < 80 and len(m[s]) == 2]
bien = [s for s in dentro if "aeiou"[n[s] % 5] in m[s]]
consonante = {}
for s in bien:
    consonante.setdefault((n[s] // 5, s.endswith("+")), []).append(m[s].replace("aeiou"[n[s] % 5], "", 1))
una = sum(Counter(v).most_common(1)[0][1] for v in consonante.values())
filas += [["números de 10 a 79 con valor de dos letras", len(dentro), "", "", ""], ["de ellos, con la vocal que toca", len(bien), "", "", ""], ["y además con la consonante de su fila", una, "", "", ""], ["filas", len(consonante), "", "", ""]]
cc.escribir(ROOT / "resultados" / "describir_clave_1675.csv", ["forma del signo", "letra", "dos letras", "más largo", "nulo"], filas)
for f in filas:
    print(*f, sep=" | ")
