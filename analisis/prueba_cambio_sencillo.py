"""Prueba 10: ¿vale cada sílaba por sí misma, o por otra con un cambio sencillo?

Uso:  python3 -I analisis/prueba_cambio_sencillo.py . calibrar | comprobar

Se prueban 4.560 tablas sencillas: las consonantes corridas en el alfabeto, hacia delante o al revés, y las vocales en cualquiera de sus 120 órdenes. Una de ellas es dejar la sílaba como está. Para cada tabla se mira
si las parejas de sílabas seguidas parecen castellano. La mejor se compara con la mejor que sale al cambiar las sílabas de casilla al azar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc
import tabla_comun as tc

from itertools import permutations

SEED = 20280010
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_cambio_sencillo"
NC, NCEL = len(tc.CONS), 5 * len(tc.CONS)
CEL = {c + v: 5 * i + j for i, c in enumerate(tc.CONS) for j, v in enumerate(tc.VOC)}
TABLAS, NOMBRES = [], []
for sentido in (1, -1):
    for k in range(NC):
        pc = np.array([(sentido * i + k) % NC for i in range(NC)])
        for pv in permutations(range(5)):
            TABLAS.append((5 * pc[:, None] + np.array(pv)[None]).ravel())
            NOMBRES.append((sentido, k, "".join(tc.VOC[v] for v in pv)))
TABLAS = np.array(TABLAS)


def modelo():
    x = [CEL.get(u, -1) for u in cc.en_unidades("".join(cc.palabras(ROOT, 2)))]
    B, u1 = np.zeros((NCEL, NCEL)), np.bincount([v for v in x if v >= 0], minlength=NCEL) + 0.5
    for a, b in zip(x, x[1:]):
        if a >= 0 and b >= 0:
            B[a, b] += 1
    p1 = u1 / u1.sum()
    return np.log(p1), np.log((B + 5 * p1) / (B.sum(1, keepdims=True) + 5)) - np.log(p1)


def puntuar(signos, repartos, rng):
    """Mejor puntuación entre las tablas sencillas y p frente a casillas cambiadas al azar."""
    x = np.array([CEL.get(s, -1) for s in signos])
    solo = np.bincount(x[x >= 0], minlength=NCEL)
    u = np.flatnonzero(solo)
    j = np.flatnonzero((x[:-1] >= 0) & (x[1:] >= 0))
    pares, veces = np.unique(np.stack([x[j], x[j + 1]], 1), axis=0, return_counts=True)

    def notas(cambio):
        T = TABLAS[:, cambio]
        return L1[T[:, u]] @ solo[u] + L2[T[:, pares[:, 0]], T[:, pares[:, 1]]] @ veces

    N = notas(np.arange(NCEL))
    azar = np.array([notas(rng.permutation(NCEL)).max() for _ in range(repartos)])
    return N, (1 + int((azar >= N.max() - 1e-9).sum())) / (repartos + 1), float(azar.mean()), len(j)


L1, L2 = modelo()
rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for tabla, n in (("igual", 19), ("corrida", 19), ("corrida", 9), ("ordenada", 19), ("suelta", 19)):
        ps = [puntuar(tc.formas(rng, *cc.control(rng, pal, "S2"), tabla, n), 99, rng)[1] for _ in range(60)]
        filas.append([tabla, n, 60, round(float((np.array(ps) <= 0.01).mean()), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["tabla", "consonantes_escritas_con_silabas", "muestras", "proporcion_p_0.01"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 10, "medida_principal": "mejor de las 4.560 tablas sencillas sobre las sílabas sin raya del pasaje A, frente a 499 cambios de casilla; umbral p <= 0,01",
        "P1": "ninguna tabla sencilla funciona: p > 0,01", "refuta": "p <= 0,01; en ese caso la tabla ganadora se comprobaría en otra prueba con el pasaje reservado",
        "ya_visto": "las pruebas 2 a 6 y la lista de grupos repetidos; ninguna tabla probada"})
else:
    N, p, media, pares = puntuar([s for _, s in cc.pasaje_a(ROOT, "signo")], 499, rng)
    igual = NOMBRES.index((1, 0, tc.VOC))
    filas = [["mejor tabla sencilla", str(NOMBRES[int(N.argmax())]).replace(",", ""), round(float(N.max()), 2), round(media, 2), p, pares],
             ["cada sílaba por sí misma", "", round(float(N[igual]), 2), "", round(float((N >= N[igual]).mean()), 4), pares]]
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["medida", "tabla", "nota", "media_al_azar", "p_o_puesto_relativo", "parejas_de_silabas"], filas)
