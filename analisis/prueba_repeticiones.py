"""Prueba 3: ¿hay grupos de signos que se repiten como se repiten las palabras?

Uso:  python3 -I analisis/prueba_repeticiones.py . calibrar | comprobar

Cuenta las parejas de lugares con el mismo grupo de 2, 3 y 4 signos, y lo compara con los mismos signos barajados. Un texto escrito con una tabla fija
repite más que el azar; signos puestos sin texto detrás, no.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc

SEED = 20280003
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_repeticiones"
BARAJAS, MUESTRAS = 400, 200


def medir(rng, x):
    out = []
    azar = {n: [] for n in (2, 3, 4)}
    for _ in range(BARAJAS):
        y = rng.permutation(x)
        for n in azar:
            azar[n].append(cc.parejas_repetidas(y, n))
    for n in azar:
        r, a = cc.parejas_repetidas(x, n), np.array(azar[n])
        out += [r, float(a.mean()), (1 + int((a >= r).sum())) / (BARAJAS + 1)]
    largo = 1
    while cc.parejas_repetidas(x, largo + 1) and largo < 40:    # base < 2**9 y largo corto: no desborda para lo que se usa
        largo += 1
        if largo >= 6:
            break
    return out + [largo]


CAB = [f"{c}_{n}" for n in (2, 3, 4) for c in ("parejas", "azar", "p")] + ["grupo_mas_largo_hasta_6"]
rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for k in [*cc.CLASES, "barajado"]:
        R = []
        for _ in range(MUESTRAS):
            x = cc.control(rng, pal, "S2" if k == "barajado" else k)[0]
            R.append(medir(rng, rng.permutation(x) if k == "barajado" else x))
        R = np.array(R)
        razon = R[:, 3] / np.maximum(R[:, 4], 0.5)
        filas.append([k, MUESTRAS, round(float((R[:, 5] <= 0.01).mean()), 3), *(round(float(q), 2) for q in np.quantile(razon, [0.025, 0.5, 0.975])),
                      *(round(float(q), 1) for q in np.quantile(R[:, 3], [0.025, 0.5, 0.975])), float(np.median(R[:, 9]))])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "muestras", "detectado_p_0.01_grupos_de_3", "razon3_2.5", "razon3_50", "razon3_97.5", "parejas3_2.5", "parejas3_50", "parejas3_97.5",
                                                 "grupo_mas_largo_mediana"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 3, "medida_principal": "parejas de grupos de 3 signos iguales (base y raya) frente a 400 barajas; umbral p <= 0,01",
        "P1": "se repiten más que por azar, p <= 0,01", "P2": "también los grupos de 4, p <= 0,01", "P3": "la razón entre lo observado y el azar en grupos de 3 cae en la banda del 95 % de S2 o S3",
        "refuta": "p > 0,01 en grupos de 3, si la calibración lo detecta en el 90 % o más de los controles S2",
        "ya_visto": "imágenes de todas las páginas; no se han buscado repeticiones"})
else:
    filas = []
    for forma in ("signo", "base", "todo"):
        s = [t for _, t in cc.pasaje_a(ROOT, forma)]
        filas.append([forma, *(round(v, 4) for v in medir(rng, cc.a_enteros(s)))])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["forma", *CAB], filas)
    P = cc.pasaje_a(ROOT, "signo")
    grupos = {}
    for n in range(3, 9):
        for i in range(len(P) - n + 1):
            grupos.setdefault(" ".join(t for _, t in P[i:i + n]), []).append(P[i][0])
    cc.escribir(RES / f"{PRE}_grupos.csv", ["grupo", "signos", "veces", "lineas"],
                [[g, g.count(" ") + 1, len(v), " ".join(v)] for g, v in sorted(grupos.items(), key=lambda t: (-t[0].count(" "), -len(t[1]), t[0])) if len(v) > 1])
