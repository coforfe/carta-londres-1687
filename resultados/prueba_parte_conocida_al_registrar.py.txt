"""Prueba 19: con una tabla como la de la carta, ¿qué parte habría que conocer para leer el resto?

Uso:  python3 -I analisis/prueba_parte_conocida.py . calibrar | comprobar

Repite la pregunta de la prueba 11 con controles a la medida de la carta (prueba 17). Sirve para saber qué valdría la clave de 1675 si coincidiera en parte.
«calibrar» solo ensaya que el script funciona.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280019
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_parte_conocida"
ENSAYO = sys.argv[2] == "calibrar"
M = ba.preparar(cc.palabras(ROOT, 2))
R = {}
for parte in ((0.25,) if ENSAYO else (0.1, 0.25, 0.5)):
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 1 if ENSAYO else 12):
        ver = ba.verdadera(x, verdad)
        t = np.array([M["num"].get(u, -1) for u in ver])
        sabido = np.full(len(t), -1, np.int64)
        d = rng.permutation(np.flatnonzero(t >= 0))[:round(parte * len(t))]
        sabido[d] = t[d]
        _, u = ba.buscar(x, M, SEED + 100 * i, 8, 5 if ENSAYO else 300, sabido)
        R.setdefault(parte, []).append(ba.acierto(x, u[0], ver, M, sabido))
    print(parte, [round(a, 2) for a in R[parte]], flush=True)
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", 1]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 19, "medida_principal": "acierto mediano en lo no conocido, 12 controles como la carta por situación",
        "P1": "con el 10 % conocido no llega al 50 %", "P2": "con el 25 % conocido llega al 50 %",
        "ya_visto": "ensayos previos con sílabas de tres letras: 8 a 21 % con el 10 % conocido y 38 a 55 % con el 25 %"})
else:
    cc.escribir(RES / f"{PRE}.csv", ["parte_conocida", "muestras", "acierto_min", "acierto_mediana", "acierto_max"], [[p, len(a), *(round(float(q), 3) for q in np.quantile(a, [0, 0.5, 1]))] for p, a in R.items()])
