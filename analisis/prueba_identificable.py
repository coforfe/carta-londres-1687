"""Prueba 18: con una tabla como la de la carta, ¿es la verdadera la que mejor suena?

Uso:  python3 -I analisis/prueba_identificable.py . calibrar | comprobar

Solo textos de control, con tablas sacadas de la prueba 17. Trabajan los dos buscadores, el sencillo y el amplio. Si una tabla falsa puntúa mejor que la verdadera, buscar más no sirve: faltan datos.
«calibrar» solo ensaya que el script funciona; las búsquedas se hacen en «comprobar», después de sellar la predicción y de tener la prueba 17.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import buscador as bu

SEED = 20280018
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_identificable"
ENSAYO = sys.argv[2] == "calibrar"
p2 = cc.palabras(ROOT, 2)
M, (L, p1) = ba.preparar(p2), bu.modelo(p2)
filas = []
for i, mandos, x, verdad, _ in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 1 if ENSAYO else 14):
    ver = ba.verdadera(x, verdad)
    v, t = ba.buscar(x, M, SEED + 100 * i, 8, 5 if ENSAYO else 500)
    w, u = bu.buscar(x, L, p1, SEED + 100 * i, 8) if not ENSAYO else (np.zeros(1), np.zeros((1, int(x.max()) + 1), int))
    nv = ba.nota_de(x, ver, M)
    filas.append([i, *mandos, int(x.max()) + 1, round(ba.acierto(x, t[0], ver, M), 3), round(float(v[0]), 3), round(nv, 3), int(nv >= v[0] - 0.02), round(ba.acuerdo(x, t, M), 3),
                  round(bu.acierto(x, u[0], bu.verdadera(x, verdad)), 3), round(float(w[0]), 3)])
    print(*filas[-1], sep=" | ", flush=True)
CAB = ["caso", *ba.MANDOS, "signos_distintos", "acierto_amplio", "nota_encontrada", "nota_verdadera", "la_verdadera_no_pierde", "acuerdo_amplio", "acierto_sencillo", "nota_sencillo"]
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", len(filas)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 18, "medida_principal": "de 14 controles como la carta, en cuántos la tabla verdadera iguala o supera a la encontrada (margen 0,02) y qué acierto mediano logra el mejor de los dos buscadores",
        "P1": "en más de la mitad gana una tabla falsa", "P2": "el acierto mediano del mejor buscador no llega al 50 %",
        "ya_visto": "ensayos previos con tablas que tienen sílabas de tres letras: la verdadera siempre perdía"})
else:
    cc.escribir(RES / f"{PRE}.csv", CAB, filas)
    print("la verdadera no pierde:", sum(f[10] for f in filas), "de", len(filas), "| acierto mediano, el mejor de los dos:", round(float(np.median([max(f[7], f[12]) for f in filas])), 3))
