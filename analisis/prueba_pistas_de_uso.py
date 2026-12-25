"""Prueba 33: ¿ayuda al buscador lo que el uso dice de cada signo?

Uso:  python3 -I analisis/prueba_pistas_de_uso.py . calibrar | comprobar

El modelo de uso da una pista floja sobre la clase de cada signo. Se comparan las mismas búsquedas sin pista y con ella. Solo controles, con tablas como la de la carta. «calibrar» solo ensaya que el script funciona.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import buscador_pistas as bp
import pistas_uso as pu

SEED = 20280033
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_pistas_de_uso"
ENSAYO = sys.argv[2] == "calibrar"
M, (modelo, base) = ba.preparar(cc.palabras(ROOT, 2)), pu.ensenar(ROOT, SEED + 900, 50 if ENSAYO else 500)
filas = []
for i, mandos, x, verdad, _ in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 1 if ENSAYO else 16):
    ver, L = ba.verdadera(x, verdad), pu.pistas(x, modelo, base)
    a = [ba.acierto(x, bp.buscar(x, M, SEED + 100 * i, w * L, 8, 5 if ENSAYO else 300)[1][0], ver, M) for w in (0, 5)]
    filas.append([i, *mandos, *(round(v, 3) for v in a)])
    print(*filas[-1], sep=" | ", flush=True)
if ENSAYO:
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["ensayo", "filas"], [["funciona", len(filas)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 33, "medida_principal": "acierto mediano en 16 controles, sin pista y con ella", "P1": "con la pista mejora en 12 controles o más", "P2": "aun así, la mediana no llega al 40 %",
        "ya_visto": "seis ensayos con el mismo peso: de 1 a 17 % sin pista y de 11 a 34 % con ella"})
else:
    cc.escribir(RES / f"{PRE}.csv", ["caso", *ba.MANDOS, "acierto_sin_pista", "acierto_con_pista"], filas)
    print("medianas:", np.median([f[-2:] for f in filas], axis=0), "| mejora en", sum(f[-1] > f[-2] for f in filas), "de", len(filas))
