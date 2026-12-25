"""Prueba 20: con una tabla como la de la carta, ¿cuántos signos harían falta para que la verdadera fuera la que mejor suena?

Uso:  python3 -I analisis/prueba_cuantos_signos.py . calibrar | comprobar

Controles a la medida de la carta (prueba 17) con 2.000 y 5.000 signos, es decir, con varias cartas escritas con la misma tabla. «calibrar» solo ensaya que el script funciona.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280020
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_cuantos_signos"
ENSAYO = sys.argv[2] == "calibrar"
M = ba.preparar(cc.palabras(ROOT, 2))
filas = []
for n in ((1000,) if ENSAYO else (2000, 5000)):
    for i, _, x, verdad, _ in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 1 if ENSAYO else 8, n):
        ver = ba.verdadera(x, verdad)
        v, t = ba.buscar(x, M, SEED + 100 * i, 8, 5 if ENSAYO else 400)
        nv = ba.nota_de(x, ver, M)
        filas.append([n, i, int(x.max()) + 1, round(ba.acierto(x, t[0], ver, M), 3), round(float(v[0]), 3), round(nv, 3), int(nv >= v[0] - 0.02)])
        print(*filas[-1], sep=" | ", flush=True)
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", len(filas)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 20, "medida_principal": "de 8 controles como la carta, en cuántos la tabla verdadera iguala o supera a la encontrada (margen 0,02), con 2.000 y con 5.000 signos",
        "P1": "con 5.000 signos, en 6 o más", "P2": "con 2.000, en menos que con 5.000",
        "lectura": "que la verdadera gane no significa que el buscador la encuentre; por eso se da también el acierto", "ya_visto": "dos ensayos con 5.000 signos en los que ganaba la verdadera"})
else:
    cc.escribir(RES / f"{PRE}.csv", ["signos", "caso", "signos_distintos", "acierto", "nota_encontrada", "nota_verdadera", "la_verdadera_no_pierde"], filas)
