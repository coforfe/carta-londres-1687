"""Prueba 5: ¿se usa la misma tabla de principio a fin del pasaje A?

Uso:  python3 -I analisis/prueba_misma_tabla.py . calibrar | comprobar

Parte el pasaje por todos los puntos entre el 20 y el 80 % y mide cuánto cambian las frecuencias de los signos entre un lado y otro. El cambio mayor se compara
con el de textos de control escritos con una sola tabla, donde las diferencias vienen solo del tema.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc

SEED = 20280005
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_misma_tabla"
MUESTRAS, PASO = 400, 13


def cambio(x):
    """Mayor diferencia de frecuencias entre los dos lados de un corte, y dónde. Los signos raros (menos de 5) van juntos."""
    c = np.bincount(x)
    y = np.where(c[x] >= 5, x, len(c))
    _, y = np.unique(y, return_inverse=True)
    T, n, mejor = np.bincount(y), len(y), (-9.0, 0)
    for k in range(int(0.2 * n), int(0.8 * n), PASO):
        A = np.bincount(y[:k], minlength=len(T))
        Ea = T * k / n
        chi = ((A - Ea) ** 2 / Ea + (A - Ea) ** 2 / (T - Ea)).sum()
        mejor = max(mejor, ((chi - len(T) + 1) / np.sqrt(2 * (len(T) - 1)), k))
    return mejor


rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    R = {}
    for clase in ("S1", "S2", "S3"):
        for parte in (0.0, 0.3, 1.0):
            v = []
            for _ in range(MUESTRAS):
                x = cc.control(rng, pal, clase)[0]
                m, k = int(x.max()) + 1, int(rng.uniform(0.3, 0.7) * len(x))
                if parte:                                        # desde k, una parte de los signos cambia de valor
                    t = rng.permutation(m)[:max(2, int(parte * m))]
                    tabla = np.arange(m)
                    tabla[t] = np.roll(t, 1)
                    x[k:] = tabla[x[k:]]
                v.append(cambio(x)[0])
            R[clase, parte] = np.array(v)
    umbral = float(max(np.quantile(R[c, 0.0], 0.99) for c in ("S1", "S2", "S3")))
    for (clase, parte), v in R.items():
        filas.append([clase, parte, MUESTRAS, *(round(float(q), 2) for q in np.quantile(v, [0.025, 0.5, 0.975])), round(float((v > umbral).mean()), 3), round(umbral, 4)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "parte_que_cambia", "muestras", "cambio_2.5", "cambio_50", "cambio_97.5", "detectado", "umbral"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 5, "medida_principal": "mayor cambio de frecuencias en el pasaje A (base y raya, lector 1) frente al umbral de los controles con una sola tabla",
        "umbral": round(umbral, 4), "P1": "el cambio no supera el umbral: una sola tabla", "refuta": "que lo supere",
        "limite": "un cambio de solo una parte de los signos se detecta peor; ver la calibración", "ya_visto": "imágenes de todas las páginas; no se han comparado frecuencias entre folios"})
else:
    import csv
    umbral = float(next(csv.DictReader(open(RES / f"{PRE}_calibracion.csv", encoding="utf-8")))["umbral"])
    filas = []
    for forma in ("signo", "base", "todo"):
        P = cc.pasaje_a(ROOT, forma)
        z, k = cambio(cc.a_enteros([s for _, s in P]))
        filas.append([forma, round(float(z), 3), umbral, int(z > umbral), P[k][0]])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["forma", "cambio", "umbral", "supera", "linea_del_cambio_mayor"], filas)
