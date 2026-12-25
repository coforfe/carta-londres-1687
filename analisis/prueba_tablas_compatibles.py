"""Prueba 17: ¿qué tablas dan un reparto de signos como el de la carta?

Uso:  python3 -I analisis/prueba_tablas_compatibles.py . calibrar | comprobar

Se fabrican 8.000 textos con tablas de toda clase y se quedan los 160 que más se parecen a la carta en siete rasgos: signos distintos, signos que salen una vez, peso del primero y de los diez primeros, probabilidad de que dos
sean iguales y grupos repetidos de 2 y de 3. Las tablas de esos textos dicen qué clases son compatibles (cálculo bayesiano aproximado).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import csv

import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280017
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_tablas_compatibles"
N, QUEDAN = 8000, 160


def rasgos(x):
    c = np.sort(np.unique(x, return_counts=True)[1])[::-1]
    n = len(x)
    return [np.log(len(c)), (c == 1).sum() / len(c), c[0] / n, c[:10].sum() / n, np.log((c * (c - 1)).sum() / (n * (n - 1))), np.sqrt(cc.parejas_repetidas(x, 2)), np.sqrt(cc.parejas_repetidas(x, 3))]


def cercanas(F, f, fuera=None):
    d = (((F - f) / F.std(0)) ** 2).sum(1)
    if fuera is not None:
        d[fuera] = np.inf
    o = np.argsort(d, kind="stable")[:QUEDAN]
    return o, float(np.sqrt(d[o].mean()))


if __name__ == "__main__":
    if sys.argv[2] == "calibrar":
        pal = cc.palabras(ROOT, 1)
        frec, rng, filas = ba.frecuentes(pal), np.random.default_rng(SEED), []
        for _ in range(N):
            m = ba.sortear_mandos(rng)
            filas.append([*m, *(round(float(v), 5) for v in rasgos(ba.texto(rng, pal, frec, m)[0]))])
        cc.escribir(RES / f"{PRE}_simuladas.csv", [*ba.MANDOS, *(f"rasgo_{i}" for i in range(1, 8))], filas)
    S = np.array([[float(v) for v in f] for f in list(csv.reader(open(RES / f"{PRE}_simuladas.csv", encoding="utf-8")))[1:]])
    T, F = S[:, :5], S[:, 5:]
    if sys.argv[2] == "calibrar":
        R = []
        for i in range(400):
            o, d = cercanas(F, F[i], i)
            q = np.quantile(T[o], [0.05, 0.5, 0.95], axis=0)
            R.append([(T[o, 0].mean() > 0.5) == (T[i, 0] == 1), max(T[o, 0].mean(), 1 - T[o, 0].mean()), *((q[0, 1:] <= T[i, 1:]) & (T[i, 1:] <= q[2, 1:])), d])
        R = np.array(R, float)
        seguro = R[:, 1] >= 0.8
        filas = [["acierta si hay sílabas de tres letras", round(R[:, 0].mean(), 3)], ["veces que lo dice con probabilidad de 0,8 o más", round(seguro.mean(), 3)], ["acierta cuando lo dice así", round(R[seguro, 0].mean(), 3)],
                 *([f"el valor verdadero cae en el intervalo del 90 %: {n}", round(R[:, 2 + k].mean(), 3)] for k, n in enumerate(ba.MANDOS[1:])), ["distancia media (percentil 99)", round(float(np.quantile(R[:, -1], 0.99)), 3)]]
        for f in filas:
            print(*f, sep=" | ")
        cc.escribir(RES / f"{PRE}_calibracion.csv", ["medida", "valor"], filas)
        cc.guardar_prediccion(ROOT, PRE, __file__, {
            "prueba": 17, "medida_principal": "probabilidad de que la tabla de la carta tenga sílabas de tres letras, y mandos de las 160 tablas más parecidas",
            "P1": "no se podrá decidir si hay sílabas de tres letras: probabilidad entre 0,2 y 0,8", "P2": "pocas variantes por letra: mediana de 2 o menos",
            "P3": "la carta no es rara: su distancia media no pasa del percentil 99 de los controles", "ya_visto": "los siete rasgos de la carta, por las pruebas 2 y 3; no se han comparado con estas tablas"})
    else:
        f = np.array(rasgos(cc.a_enteros([s for _, s in cc.pasaje_a(ROOT, "signo")])))
        o, d = cercanas(F, f)
        filas = [["probabilidad de sílabas de tres letras", round(T[o, 0].mean(), 3), "", ""], ["distancia media", round(d, 3), "", ""],
                 *([n, *(round(float(v), 3) for v in np.quantile(T[o, k + 1], [0.5, 0.05, 0.95]))] for k, n in enumerate(ba.MANDOS[1:]))]
        for g in filas:
            print(*g, sep=" | ")
        cc.escribir(RES / f"{PRE}.csv", ["medida", "valor_o_mediana", "desde_5", "hasta_95"], filas)
        cc.escribir(RES / f"{PRE}_aceptadas.csv", ba.MANDOS, [[int(v[0]), int(v[1]), int(v[2]), v[3], v[4]] for v in T[o].tolist()])
