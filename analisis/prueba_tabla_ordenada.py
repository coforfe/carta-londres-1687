"""Prueba 7: ¿está ordenada la tabla? ¿Las sílabas escritas con la misma consonante, o la misma vocal, van juntas también en la clave?

Uso:  python3 -I analisis/prueba_tabla_ordenada.py . calibrar | comprobar

En castellano unas consonantes y unas vocales se usan mucho más que otras. Si la tabla sigue un orden (toda la fila «ba be bi bo bu» vale por otra fila completa), las
filas y columnas de lo escrito heredan esas diferencias. Si cada sílaba se repartió suelta, no. Se compara con las mismas cuentas cambiadas de casilla.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc
import tabla_comun as tc

SEED = 20280007
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_tabla_ordenada"


def probar(rng, signos, repartos=999):
    """p de filas (consonantes) y de columnas (vocales); solo consonantes que aparecen en el texto."""
    C = np.zeros((len(tc.CONS), 5))
    for s in signos:
        if tc.es_silaba(s):
            C[tc.CONS.index(s[0]), tc.VOC.index(s[1])] += 1
    C = np.sqrt(C[C.sum(1) > 0])                 # la raíz evita que mande una sola sílaba muy usada
    est = lambda M: ((M.sum(-1) ** 2).sum(-1), (M.sum(-2) ** 2).sum(-1))
    A = rng.permuted(np.repeat(C.reshape(1, -1), repartos, 0), axis=1).reshape(repartos, *C.shape)
    return [(1 + int((a >= o - 1e-9).sum())) / (repartos + 1) for o, a in zip(est(C), est(A))] + [len(C), int((C > 0).sum()), int(round((C ** 2).sum()))]


rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for tabla in ("ordenada", "suelta"):
        for n in (19, 14, 9):
            R = np.array([probar(rng, tc.formas(rng, *cc.control(rng, pal, "S2"), tabla, n), 499) for _ in range(300)])
            filas.append([tabla, n, 300, round(float(np.median(R[:, 4]))), *(round(float((R[:, i] <= 0.01).mean()), 3) for i in (0, 1)), round(float((R[:, :2].min(1) <= 0.005).mean()), 3)])
            print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["tabla", "consonantes_escritas_con_silabas", "muestras", "signos_silaba", "detecta_consonantes", "detecta_vocales", "detecta_alguna"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 7, "medida_principal": "el menor de los dos p (consonantes, vocales) en las sílabas sin raya del pasaje A; umbral 0,005",
        "P1": "la tabla no está ordenada: ninguno de los dos p llega a 0,005", "refuta": "que alguno llegue: la tabla seguiría un orden por consonantes o por vocales",
        "secundaria": "lo mismo con las sílabas con raya, sin predicción",
        "ya_visto": "las pruebas 2 a 6 y la lista de grupos repetidos; no se han contado las sílabas por consonante ni por vocal"})
else:
    P, filas = [s for _, s in cc.pasaje_a(ROOT, "signo")], []
    for nombre, S in (("sin raya", P), ("con raya", [s[:-1] if s.endswith("-") else "0" for s in P])):
        filas.append([nombre, *probar(rng, S)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["silabas", "p_consonantes", "p_vocales", "consonantes", "silabas_distintas", "signos"], filas)
