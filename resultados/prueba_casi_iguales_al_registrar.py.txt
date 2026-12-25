"""Prueba 36: los grupos casi iguales, ¿señalan signos que valen lo mismo?

Uso:  python3 -I analisis/prueba_casi_iguales.py . calibrar | comprobar

Si la misma palabra se escribió dos veces con variantes distintas, quedan dos grupos iguales salvo en un signo. Se buscan parejas de grupos con el mismo contexto (tres signos en común alrededor) y distinto signo en medio.
En los controles se sabe cuántas de esas parejas de signos valen de verdad lo mismo.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

from collections import Counter

SEED = 20280036
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_casi_iguales"
CONTEXTOS = ((-2, -1, 1), (-1, 1, 2), (-3, -2, -1), (1, 2, 3))


def parejas(x):
    """Parejas de signos distintos y en cuántos sitios comparten contexto."""
    n, c = len(x), Counter()
    for ctx in CONTEXTOS:
        d = {}
        for i in range(max(0, -min(ctx)), n - max(0, max(ctx))):
            d.setdefault(tuple(int(x[i + k]) for k in ctx), set()).add(i)
        for sitios in d.values():
            v = sorted(sitios)
            for a in range(len(v)):
                for b in range(a):
                    if x[v[a]] != x[v[b]]:
                        c[(v[b], v[a])] += 1
    p = Counter()
    for a, b in c:
        p[tuple(sorted((int(x[a]), int(x[b]))))] += 1
    return p


if sys.argv[2] == "calibrar":
    R, azar = [], []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED, 200):
        ver, n = ba.verdadera(x, verdad), np.bincount(x) / len(x)
        for (a, b), k in parejas(x).items():
            R.append([i, k, int(ver[a] == ver[b])])
        v = np.array(ver)
        azar.append(sum(n[v == u].sum() ** 2 - (n[v == u] ** 2).sum() for u in sorted(set(ver))) / (1 - (n ** 2).sum()))
    R = np.array(R)
    filas = [[f"{k} o más" if k > 1 else "todas", int((R[:, 1] >= k).sum()), round(float((R[:, 1] >= k).sum() / 200), 2), round(float(R[R[:, 1] >= k, 2].mean()), 3) if (R[:, 1] >= k).any() else ""] for k in (1, 2, 3)]
    filas.append(["dos signos al azar", "", "", round(float(np.mean(azar)), 3)])
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["sitios_en_comun", "parejas", "parejas_por_texto", "valen_lo_mismo"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 36, "medida_principal": "parejas de signos del pasaje A que comparten contexto en dos sitios o más (base y raya, lector 1)",
        "controles": f"las parejas con un sitio en común valen lo mismo el {100 * filas[0][3]:.0f} % de las veces; con dos o más, el {100 * (filas[1][3] or 0):.0f} %; dos signos al azar, el {100 * filas[3][3]:.0f} %",
        "P1": "habrá al menos una pareja con dos sitios en común o más", "lectura": "son candidatas a valer lo mismo, no una lectura", "ya_visto": "lista de grupos repetidos de la prueba 3 y prueba 9"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres = sorted(set(S))
    p = parejas(cc.a_enteros(S))
    filas = [[nombres[a], nombres[b], S.count(nombres[a]), S.count(nombres[b]), k] for (a, b), k in sorted(p.items(), key=lambda t: (-t[1], t[0]))]
    print("parejas:", len(filas), "| con dos sitios o más:", sum(f[4] >= 2 for f in filas))
    for f in filas[:12]:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["signo_1", "signo_2", "veces_1", "veces_2", "sitios_en_comun"], filas)
