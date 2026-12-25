"""Prueba 9: ¿hay signos distintos que valen lo mismo? ¿Lo son un signo y el mismo con raya?

Uso:  python3 -I analisis/prueba_equivalentes.py . calibrar | comprobar

Dos signos que valen lo mismo aparecen con los mismos vecinos. Para cada pareja se mide cuánto comparten los vecinos de antes y de después, dando más peso a los vecinos raros, y se compara con
el texto barajado. Los controles dicen qué parte de las diez parejas mejores son de verdad equivalentes.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc
import tabla_comun as tc

SEED = 20280009
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_equivalentes"
MINIMO = 4                       # veces que debe salir un signo para compararlo


def parecidos(x):
    """Matriz de parecido entre signos por sus vecinos (coseno con peso), y los signos comparados."""
    m, n = int(x.max()) + 1, len(x)
    c = np.bincount(x, minlength=m)
    A = np.zeros((m, 2 * m))
    np.add.at(A, (x[1:], x[:-1]), 1)
    np.add.at(A, (x[:-1], m + x[1:]), 1)
    W = np.sqrt(A) * np.tile(np.log(n / np.maximum(c, 1)), 2)
    q = np.flatnonzero(c >= MINIMO)
    W = W[q] / np.maximum(np.linalg.norm(W[q], axis=1, keepdims=True), 1e-9)
    return W @ W.T, q


def diez(x):
    S, q = parecidos(x)
    i, j = np.triu_indices(len(q), 1)
    o = np.argsort(-S[i, j], kind="stable")[:10]
    return float(S[i, j][o].mean()), [(int(q[i[k]]), int(q[j[k]]), float(S[i[k], j[k]])) for k in o]


rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for clase in ("S1", "S2", "S3"):
        exceso, ciertas = [], []
        for _ in range(200):
            x, verdad = cc.control(rng, pal, clase)
            val = {}
            for s, u in zip(x.tolist(), verdad):
                val.setdefault(s, []).append(u)
            val = {s: max(sorted(set(v)), key=v.count) for s, v in val.items()}
            v, D = diez(x)
            exceso.append(v - np.mean([diez(rng.permutation(x))[0] for _ in range(10)]))
            ciertas.append(np.mean([val[a] == val[b] for a, b, _ in D]))
        filas.append([clase, 200, *(round(float(q), 4) for q in np.quantile(exceso, [0.025, 0.5, 0.975])), round(float(np.mean(ciertas)), 3)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "muestras", "exceso_2.5", "exceso_50", "exceso_97.5", "parejas_ciertas_entre_las_diez"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 9, "medida_principal": "parecido medio de las diez mejores parejas menos el de 200 barajas; umbral p <= 0,01",
        "P1": "hay signos con vecinos más parecidos que por azar, p <= 0,01",
        "P2": "un signo y el mismo con raya no son equivalentes: sus parejas no se parecen más que las demás, p > 0,01",
        "lectura": "las parejas solo se proponen como equivalentes si en los controles S2 o S3 acierta al menos la mitad de las diez mejores",
        "refuta": "P1, p > 0,01; P2, p <= 0,01", "ya_visto": "las pruebas 2 a 6 y la lista de grupos repetidos"})
else:
    P = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(P)), cc.a_enteros(P)
    v, D = diez(x)
    azar = np.array([diez(rng.permutation(x))[0] for _ in range(200)])
    S, q = parecidos(x)
    lugar = {nombres[s]: i for i, s in enumerate(q)}
    pares = [(lugar[s], lugar[s + "-"]) for s in sorted(lugar) if s + "-" in lugar]
    obs = float(np.mean([S[a, b] for a, b in pares]))
    otros = np.array([np.mean([S[a, b] for a, b in zip([p[0] for p in pares], rng.permutation([p[1] for p in pares]))]) for _ in range(999)])
    filas = [["diez mejores parejas", 10, round(v, 4), round(float(azar.mean()), 4), (1 + int((azar >= v).sum())) / 201],
             ["un signo y el mismo con raya", len(pares), round(obs, 4), round(float(otros.mean()), 4), (1 + int((otros >= obs).sum())) / 1000]]
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["medida", "parejas", "parecido", "de_comparacion", "p"], filas)
    cc.escribir(RES / f"{PRE}_parejas.csv", ["signo_1", "signo_2", "parecido"], [[nombres[a], nombres[b], round(s, 4)] for a, b, s in D])
    print([(nombres[a], nombres[b], round(s, 2)) for a, b, s in D])
