"""Prueba 30: ¿cuánto ayudaría saber la clase de valor de cada signo?

Uso:  python3 -I analisis/prueba_saber_la_clase.py . calibrar | comprobar

No qué vale cada signo, sino si vale por una letra, una sílaba, una palabra o nada. Se da esa pista al buscador para una parte de los signos, y también con errores. Solo controles, con tablas como la de la carta.
«calibrar» solo ensaya que el script funciona.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import buscador_clases as bc

SEED = 20280030
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_saber_la_clase"
ENSAYO = sys.argv[2] == "calibrar"
M = ba.preparar(cc.palabras(ROOT, 2))
CASOS = [(0.0, 0.0), (0.5, 0.0), (0.75, 0.0), (1.0, 0.0), (1.0, 0.1), (1.0, 0.2)]          # parte de los signos con clase, y parte de esas clases que están mal
filas = []
for sabida, mal in CASOS[3:4] if ENSAYO else CASOS:
    R = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 1 if ENSAYO else 12):
        ver = ba.verdadera(x, verdad)
        c = np.array([bc.clase(u) for u in ver])
        m = len(c)
        falsa = rng.permutation(m)[:round(mal * m)]
        c[falsa] = (c[falsa] + rng.integers(1, 3, len(falsa))) % 3
        c[rng.permutation(m)[round(sabida * m):]] = -1
        _, t = bc.buscar(x, M, SEED + 100 * i, c, 8, 5 if ENSAYO else 300)
        R.append(ba.acierto(x, t[0], ver, M))
    filas.append([sabida, mal, len(R), *(round(float(v), 3) for v in np.quantile(R, [0.5, 0, 1]))])
    print(*filas[-1], sep=" | ", flush=True)
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", len(filas)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 30, "medida_principal": "acierto mediano en 12 controles por caso", "P1": "con todas las clases sabidas llega al 50 %", "P2": "con la mitad no llega al 25 %",
        "P3": "con un 10 % de clases equivocadas baja, pero sigue por encima del 25 %", "ya_visto": "cinco ensayos: 44 a 73 % con todas en cuatro de ellos y 29 % en el otro; 5 a 23 % con un tercio"})
else:
    cc.escribir(RES / f"{PRE}.csv", ["parte_con_clase", "clases_equivocadas", "muestras", "acierto_mediana", "acierto_min", "acierto_max"], filas)
