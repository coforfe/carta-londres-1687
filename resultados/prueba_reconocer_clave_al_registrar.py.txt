"""Prueba 23: ¿sabríamos reconocer una clave parecida a la de la carta?

Uso:  python3 -I analisis/prueba_reconocer_clave.py . calibrar | comprobar

Antes de pensar en la clave de 1675 hay que saber si nos daríamos cuenta de que sirve. A cada texto de control se le aplica una clave que acierta el 0, 5, 10, 25 o 50 % de los signos y falla en los demás. La clave se
«reconoce» si su nota supera a la de 199 repartos al azar de sus mismos valores (p <= 0,01). Solo controles. «calibrar» ensaya con pocos textos.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280023
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_reconocer_clave"
ENSAYO = sys.argv[2] == "calibrar"
M = ba.preparar(cc.palabras(ROOT, 2))


def nota(x, t):
    k, q = np.bincount(t, minlength=len(M["U"])), np.bincount(t[x], minlength=len(M["U"]))
    return ba.total(x, t, k, q, M["P"], M["lon"], M["cod"], ba.POT) / len(x)


filas = []
for parte in (0.0, 0.05, 0.1, 0.25, 0.5):
    p = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 4 if ENSAYO else 100):
        t = np.array([M["num"].get(u, M["num"]["e"]) for u in ba.verdadera(x, verdad)])
        falla = rng.permutation(len(t))[round(parte * len(t)):]
        clave = t.copy()
        clave[falla] = t[rng.permutation(falla)]
        n0 = nota(x, clave)
        p.append((1 + sum(nota(x, clave[rng.permutation(len(t))]) >= n0 for _ in range(199))) / 200)
    p = np.array(p)
    filas.append([parte, len(p), round(float((p <= 0.01).mean()), 3), round(float(np.median(p)), 3)])
    print(*filas[-1], sep=" | ", flush=True)
CAB = ["parte_de_la_clave_que_acierta", "muestras", "veces_que_se_reconoce", "p_mediana"]
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", len(filas)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 23, "medida_principal": "de 100 controles por caso, en cuántos se reconoce la clave (p <= 0,01)",
        "P1": "con un 25 % de aciertos se reconoce en menos de la mitad de los casos; con un 50 %, en el 80 % o más", "P2": "una clave que no acierta nada se da por buena en el 3 % o menos", "ya_visto": "ensayo con 4 textos por caso"})
else:
    cc.escribir(RES / f"{PRE}.csv", CAB, filas)
