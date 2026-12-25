"""Lo que el uso de un signo dice de su clase de valor, para las pruebas 32 a 34. No se ejecuta solo. Usa scikit-learn.

Sigue el modelo de la prueba 28, con cuatro clases (letra, sílaba, palabra, nulo) y signos que salen tres veces o más.
"""
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

import buscador_amplio as ba
from buscador_clases import clase

CLASES, MINIMO = ["letra", "sílaba", "palabra", "nulo"], 3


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


def ensenar(root, semilla, cuantos=500):
    """Modelo entrenado con textos de control, y parte de cada clase entre los signos frecuentes."""
    X, y = [], []
    for _, _, x, verdad, _ in ba.como_la_carta(root, semilla, cuantos):
        ver = ba.verdadera(x, verdad)
        f, r = rasgos(x)
        X.append(r)
        y += [clase(ver[s]) for s in f]
    y = np.array(y)
    m = HistGradientBoostingClassifier(max_iter=150, learning_rate=0.06, max_leaf_nodes=15, random_state=semilla % 2 ** 31, early_stopping=False).fit(np.vstack(X), y)
    return m, np.bincount(y, minlength=4) / len(y)


def pistas(x, modelo, base):
    """Una fila por signo: cuánto más probable es cada clase de lo normal, en logaritmo. Ceros si sale poco."""
    f, r = rasgos(x)
    L = np.zeros((int(x.max()) + 1, 4))
    L[f] = np.log(modelo.predict_proba(r) + 1e-3) - np.log(base + 1e-3)
    return L
