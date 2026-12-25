"""Prueba 22: ¿cuánto texto descifrado haría falta para leer el resto?

Uso:  python3 -I analisis/prueba_texto_conocido.py . calibrar | comprobar

Si apareciera la solución de un trozo de la carta (una copia de archivo, una frase segura), ¿bastaría? Se da al buscador el valor de todos los signos de un trozo seguido de 13, 50, 100 o 200 signos (13 son un renglón).
Solo textos de control, con tablas como la de la carta (prueba 17). «calibrar» solo ensaya que el script funciona.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280022
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_texto_conocido"
ENSAYO = sys.argv[2] == "calibrar"
M = ba.preparar(cc.palabras(ROOT, 2))
filas = []
for largo in ((50,) if ENSAYO else (13, 50, 100, 200)):
    R = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 1 if ENSAYO else 10):
        ver = ba.verdadera(x, verdad)
        t = np.array([M["num"].get(u, -1) for u in ver])
        a = int(rng.integers(0, len(x) - largo))
        vistos = np.unique(x[a:a + largo])
        sabido = np.full(len(t), -1, np.int64)
        sabido[vistos] = t[vistos]
        _, u = ba.buscar(x, M, SEED + 100 * i, 8, 5 if ENSAYO else 300, sabido)
        R.append([len(vistos) / len(t), float(np.isin(x, vistos).mean()), ba.acierto(x, u[0], ver, M, sabido)])
    R = np.array(R)
    filas.append([largo, len(R), *(round(float(v), 3) for v in np.median(R, axis=0)), round(float(R[:, 2].min()), 3), round(float(R[:, 2].max()), 3)])
    print(*filas[-1], sep=" | ", flush=True)
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", len(filas)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 22, "medida_principal": "acierto mediano en los signos que no salen en el trozo conocido, 10 controles como la carta por longitud",
        "P1": "con un renglón (13 signos) no llega al 25 %", "P2": "con 100 signos (unos ocho renglones) llega al 50 %", "ya_visto": "prueba 19: con el 25 % de los signos conocido, 70 % de acierto"})
else:
    cc.escribir(RES / f"{PRE}.csv", ["signos_del_trozo", "muestras", "parte_de_la_tabla_conocida", "parte_del_texto_que_cubre", "acierto_mediana_en_el_resto", "acierto_min", "acierto_max"], filas)
