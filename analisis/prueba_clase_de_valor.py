"""Prueba 28: ¿se puede saber qué clase de valor tiene cada signo?

Uso:  python3 -I analisis/prueba_clase_de_valor.py . calibrar | comprobar

Un modelo aprende con 500 textos de control a distinguir si un signo vale por una vocal, una consonante, una sílaba, una palabra o nada, mirando solo cómo se usa: cuánto sale, con cuántos vecinos distintos, si forma parte de
grupos repetidos y si se amontona. Se comprueba con otros 150 textos y después se aplica a los signos de la carta que salen cinco veces o más. Usa scikit-learn.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import json

from sklearn.ensemble import HistGradientBoostingClassifier

SEED = 20280028
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_clase_de_valor"
CLASES, SEGURO, MINIMO = ["vocal", "consonante", "sílaba", "palabra", "nulo"], 0.8, 5


def clase(u):
    return 4 if u == "" else (0 if u in "aeiou" else 1) if len(u) == 1 else 2 if len(u) == 2 and u[0] in ba.CON and u[1] in ba.VOC else 3


def rasgos(x):
    """Signos frecuentes y doce rasgos de uso de cada uno."""
    N, m = len(x), int(x.max()) + 1
    n = np.bincount(x, minlength=m)
    f = np.flatnonzero(n >= MINIMO)
    ln, rep = np.log(n), []
    for k in (2, 3):
        g = np.zeros(N - k + 1, np.int64)
        for j in range(k):
            g = g * m + x[j:N - k + 1 + j]
        _, inv, c = np.unique(g, return_inverse=True, return_counts=True)
        r = np.zeros(N, bool)
        for j in range(k):
            r[np.flatnonzero(c[inv.ravel()] > 1) + j] = True
        rep.append(r)
    R = []
    for s in f:
        i = np.flatnonzero(x == s)
        a, b = x[i[i > 0] - 1], x[i[i < N - 1] + 1]
        ca, cb = np.unique(a, return_counts=True)[1], np.unique(b, return_counts=True)[1]
        R.append([np.log(n[s] / N), (n > n[s]).mean(), len(ca) / len(a), len(cb) / len(b), (ca ** 2).sum() / len(a) ** 2, (cb ** 2).sum() / len(b) ** 2, ln[a].mean(), ln[b].mean(),
                  rep[0][i].mean(), rep[1][i].mean(), np.diff(i).std() / np.diff(i).mean(), (np.diff(i) == 1).mean()])
    return f, np.array(R)


def juntar(semilla, cuantos):
    X, y = [], []
    for _, _, x, verdad, _ in ba.como_la_carta(ROOT, semilla, cuantos):
        ver = ba.verdadera(x, verdad)
        f, r = rasgos(x)
        X.append(r)
        y += [clase(ver[s]) for s in f]
    return np.vstack(X), np.array(y)


modelo = HistGradientBoostingClassifier(max_iter=150, learning_rate=0.06, max_leaf_nodes=15, random_state=SEED, early_stopping=False).fit(*juntar(SEED, 500))
if sys.argv[2] == "calibrar":
    X, y = juntar(SEED + 500, 150)
    p = modelo.predict_proba(X)
    d, seg = p.argmax(1), p.max(1) >= SEGURO
    filas = [["todos", len(y), round(float((d == y).mean()), 3), round(float(np.bincount(y).max() / len(y)), 3)], ["seguros", int(seg.sum()), round(float((d == y)[seg].mean()), 3) if seg.any() else "", ""]]
    filas += [[CLASES[k], int((y == k).sum()), round(float((d == y)[y == k].mean()), 3), round(float((d == y)[d == k].mean()), 3) if (d == k).any() else ""] for k in range(5)]
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["signos", "cuantos", "aciertos", "diciendo_siempre_lo_mas_comun_o_precision"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 28, "medida_principal": "signos frecuentes del pasaje A con una clase dicha con probabilidad de 0,8 o más",
        "controles": f"acierta el {100 * filas[0][2]:.0f} % de los signos (diciendo siempre lo más común, el {100 * filas[0][3]:.0f} %) y, cuando está seguro, el {100 * (filas[1][2] or 0):.0f} %; está seguro en el {100 * seg.mean():.0f} %",
        "P1": "la mayoría de los signos seguros serán sílabas", "P2": "las formas escritas como sílaba y los números no se distinguirán: diferencia menor de 0,15 en la probabilidad media de ser sílaba",
        "lectura": "dice de qué clase es un signo, no qué vale", "ya_visto": "cuántas veces sale cada signo"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(S)), cc.a_enteros(S)
    f, r = rasgos(x)
    p = modelo.predict_proba(r)
    filas = [[nombres[s], S.count(nombres[s]), CLASES[p[k].argmax()], *(round(float(v), 3) for v in p[k]), int(p[k].max() >= SEGURO)] for k, s in enumerate(f)]
    filas.sort(key=lambda g: (-g[1], g[0]))
    sil = np.array([nombres[s].rstrip("-")[-1] in ba.VOC and len(nombres[s].rstrip("-")) == 2 for s in f])
    num = np.array([nombres[s][0].isdigit() for s in f])
    print("seguros:", [g[:3] for g in filas if g[-1]], "| por clase:", {c: sum(g[2] == c for g in filas) for c in CLASES})
    print("probabilidad media de ser sílaba: escritos como sílaba", round(float(p[sil, 2].mean()), 3), "| números", round(float(p[num, 2].mean()), 3))
    cc.escribir(RES / f"{PRE}.csv", ["signo", "veces", "clase_mas_probable", *(f"p_{c}" for c in CLASES), "seguro"], filas)
