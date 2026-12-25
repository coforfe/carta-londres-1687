"""Prueba 2: ¿a qué clase de tabla se parece la cifra?

Uso:  python3 -I analisis/prueba_clase_clave.py . calibrar | comprobar

Cinco clases de tabla (ver CLASES en cifra_comun.py), con tamaños sorteados. De cada trozo de 865 signos se miden cinco rasgos: signos distintos,
signos que salen una vez, peso del más usado, peso de los diez más usados y probabilidad de que dos signos al azar sean iguales. La carta se asigna a la clase
más cercana, o a ninguna si queda fuera de todas.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc

SEED = 20280002
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_clase_clave"
RASGOS = ["distintos", "una_vez", "peso_primero", "peso_diez", "coincidencia"]
MUESTRAS = 400


def rasgos(x):
    c = np.sort(np.unique(x, return_counts=True)[1])[::-1]
    n = c.sum()
    return np.array([np.log(len(c)), (c == 1).sum() / len(c), c[0] / n, c[:10].sum() / n, np.log((c * (c - 1)).sum() / (n * (n - 1)))])


def modelos():
    rng, pal = np.random.default_rng(SEED), cc.palabras(ROOT, 1)
    X = {k: np.array([rasgos(cc.control(rng, pal, k)[0]) for _ in range(2 * MUESTRAS)]) for k in cc.CLASES}
    M = {}
    for k in cc.CLASES:
        A = X[k][:MUESTRAS]
        S = np.cov(A.T) + 1e-6 * np.eye(5)
        M[k] = (A.mean(0), np.linalg.inv(S), np.linalg.slogdet(S)[1])
    corte = {k: float(np.quantile([d2(M, k, v) for v in X[k][MUESTRAS:]], 0.995)) for k in cc.CLASES}
    return X, M, corte


def d2(M, k, v):
    return float((v - M[k][0]) @ M[k][1] @ (v - M[k][0]))


def clasificar(M, corte, v):
    if all(d2(M, k, v) > corte[k] for k in M):
        return "ninguna"
    return min((k for k in M if d2(M, k, v) <= corte[k]), key=lambda k: d2(M, k, v) + M[k][2])


X, M, corte = modelos()
if sys.argv[2] == "calibrar":
    filas = []
    for k in cc.CLASES:
        r = [clasificar(M, corte, v) for v in X[k][MUESTRAS:]]
        filas.append([k, cc.CLASES[k], *(round(r.count(j) / len(r), 3) for j in [*cc.CLASES, "ninguna"]),
                      *(round(float(q), 1) for q in np.quantile(np.exp(X[k][:, 0]), [0.025, 0.5, 0.975]))])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "descripcion", *(f"asignada_{j}" for j in [*cc.CLASES, "ninguna"]), "distintos_2.5", "distintos_50", "distintos_97.5"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 2, "medida_principal": "clase asignada al pasaje A con base y raya, lector 1",
        "P1": "la clase asignada es silábica: S1, S2 o S3", "P2": "dentro de ellas, S2 o S3 (con varios signos por letra), no S1",
        "P3": "hay entre 110 y 190 signos distintos", "P4": "sin contar la raya la clase asignada sigue siendo silábica",
        "refuta": "que salga L1, L2 o ninguna",
        "ya_visto": "imágenes de todas las páginas y la cartilla; nadie ha contado los signos distintos ni sus frecuencias"})
else:
    filas = []
    for forma in ("signo", "base", "todo"):
        x = cc.a_enteros([s for _, s in cc.pasaje_a(ROOT, forma)])
        v = rasgos(x)
        filas.append([forma, len(x), round(float(np.exp(v[0]))), *(round(float(t), 4) for t in (v[1], v[2], v[3], np.exp(v[4]))), clasificar(M, corte, v),
                      *(round(d2(M, k, v) / corte[k], 2) for k in cc.CLASES)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["forma", "signos", *RASGOS, "clase", *(f"distancia_{k}_entre_corte" for k in cc.CLASES)], filas)
