"""Prueba 14: ¿a qué lengua se parece más lo que hay debajo: castellano, italiano o latín?

Uso:  python3 -I analisis/prueba_lengua.py . calibrar | comprobar

El mismo buscador trabaja con un modelo de cada lengua, los tres del mismo tamaño. En cada una se mira cuánto mejora el texto respecto a sus signos barajados. Los controles dicen con qué frecuencia gana la lengua verdadera.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador as bu
import cifra_comun as cc

SEED = 20280014
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_lengua"
TAM, MUESTRAS = 25000, 5
boc = bu.palabras_de(ROOT, "pg21424_it_boccaccio_comento1.txt")
MODELOS = {"castellano": cc.palabras(ROOT, 2)[:TAM], "italiano": boc[:TAM], "latín": bu.palabras_de(ROOT, "pg218_latin_caesar.txt")[:TAM]}
MODELOS = {k: bu.modelo(v) for k, v in MODELOS.items()}


def mejoras(x, semilla):
    y = np.random.default_rng(semilla).permutation(x)
    return {k: float(bu.buscar(x, L, p1, semilla)[0][0] - bu.buscar(y, L, p1, semilla + 50)[0][0]) for k, (L, p1) in MODELOS.items()}


if sys.argv[2] == "calibrar":
    controles = {"castellano": cc.palabras(ROOT, 1), "italiano": boc[TAM:], "latín": bu.palabras_de(ROOT, "pg23306_latin_descartes.txt")}
    filas = []
    for j, (lengua, pal) in enumerate(controles.items()):
        for i in range(MUESTRAS):
            x = cc.a_enteros(cc.control(np.random.default_rng([SEED, j, i]), pal, "S2")[0].tolist())
            m = mejoras(x, SEED + 1000 * j + 100 * i)
            o = sorted(m, key=m.get, reverse=True)
            filas.append([lengua, i, *(round(m[k], 4) for k in MODELOS), o[0], round(m[o[0]] - m[o[1]], 4)])
            print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["lengua_verdadera", "caso", *(f"mejora_{k}" for k in MODELOS), "gana", "ventaja"], filas)
    fallos = [f[6] for f in filas if f[5] != f[0]]
    ventaja = round(max(fallos, default=0) + 0.02, 4)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 14, "medida_principal": "lengua con mayor mejora en el pasaje A y su ventaja sobre la segunda",
        "ventaja_minima": ventaja, "como_se_fija": "la mayor ventaja de una lengua equivocada en los controles, más 0,02",
        "controles": f"gana la lengua verdadera en {len(filas) - len(fallos)} de {len(filas)}; con la ventaja mínima, en {sum(f[5] == f[0] and f[6] >= ventaja for f in filas)}",
        "P1": "gana el castellano", "P2": "con la ventaja mínima o más", "lectura": "con menos ventaja, el resultado es «sin decidir»",
        "refuta": "que gane otra lengua con la ventaja mínima", "ya_visto": "pruebas 2 a 11"})
else:
    import json
    minima = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))["ventaja_minima"]
    m = mejoras(cc.a_enteros([s for _, s in cc.pasaje_a(ROOT, "signo")]), SEED)
    o = sorted(m, key=m.get, reverse=True)
    fila = [*(round(m[k], 4) for k in MODELOS), o[0], round(m[o[0]] - m[o[1]], 4), minima]
    print(*fila, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", [*(f"mejora_{k}" for k in MODELOS), "gana", "ventaja", "ventaja_minima"], [fila])
