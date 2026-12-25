"""Prueba 11: ¿qué ayudaría más, más cartas o conocer una parte de la tabla?

Uso:  python3 -I analisis/prueba_que_ayudaria.py . calibrar | comprobar

Solo textos de control de la clase S2, la más parecida a la carta; la carta no se toca. El mismo buscador de la prueba 6 trabaja en dos situaciones: con más texto, o con 865 signos y una parte de los
signos ya conocida (como si otra carta de Ronquillo hubiera usado una tabla parecida). Se mide cuántos signos de los no conocidos acierta.

«calibrar» solo comprueba que el buscador respeta lo conocido. Las situaciones se ejecutan en «comprobar», después de sellar la predicción.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from numba import njit, prange

import cifra_comun as cc

SEED = 20280011
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_que_ayudaria"
UNIDADES = list("abcdefghijklmnopqrstuvxyz") + [c + v for c in "bcdfghjklmnpqrstvxyz" for v in "aeiou"]
V = len(UNIDADES)
NUM = {u: i for i, u in enumerate(UNIDADES)}
MUESTRAS, ARRANQUES, PASOS = 16, 16, 3_000_000


def modelo():
    x = np.array([NUM[u] for u in cc.en_unidades("".join(cc.palabras(ROOT, 2))) if u in NUM])
    u1 = np.bincount(x, minlength=V) + 0.5
    p1 = u1 / u1.sum()
    b = np.zeros((V, V))
    np.add.at(b, (x[:-1], x[1:]), 1)
    p2 = (b + 5 * p1) / (b.sum(1, keepdims=True) + 5)
    t = np.zeros((V, V, V))
    np.add.at(t, (x[:-2], x[1:-1], x[2:]), 1)
    p3 = (t + 5 * p2[None]) / (t.sum(2, keepdims=True) + 5)
    return np.log(p3), p1


@njit
def buscar(x, m, L, p1, semilla, pasos, sabido):
    np.random.seed(semilla)
    n, V = len(x), len(p1)
    ac = np.cumsum(p1)
    val = np.empty(m, np.int64)
    for s in range(m):
        val[s] = sabido[s] if sabido[s] >= 0 else min(V - 1, np.searchsorted(ac, np.random.random()))
    cuenta = np.zeros(m + 1, np.int64)
    for i in x:
        cuenta[i + 1] += 1
    ini = np.cumsum(cuenta)
    pos, w = np.empty(n, np.int64), ini.copy()
    for i in range(n):
        pos[w[x[i]]] = i
        w[x[i]] += 1
    k = np.zeros(V, np.int64)              # signos que comparten unidad y veces que sale
    q = np.zeros(V, np.int64)
    for s in range(m):
        k[val[s]] += 1
        q[val[s]] += ini[s + 1] - ini[s]
    marca = np.full(n, -1, np.int64)

    def coste(u):
        return -q[u] * np.log(k[u]) if k[u] > 0 else 0.0

    total = 0.0
    for i in range(2, n):
        total += L[val[x[i - 2]], val[x[i - 1]], val[x[i]]]
    for u in range(V):
        total += coste(u)
    mejor, mval = total, val.copy()
    for paso in range(pasos):
        T = 20.0 * (1.0 / 20.0) ** (paso / pasos)
        s = np.random.randint(m)
        if sabido[s] >= 0:
            continue
        a, b = val[s], min(V - 1, np.searchsorted(ac, np.random.random()))
        if a == b:
            continue
        r = ini[s + 1] - ini[s]
        d = -coste(a) - coste(b)
        for vuelta in range(2):
            val[s] = a if vuelta == 0 else b
            f = 0.0
            for j in range(ini[s], ini[s + 1]):
                for i in range(max(2, pos[j]), min(n, pos[j] + 3)):
                    if marca[i] != 2 * paso + vuelta:
                        marca[i] = 2 * paso + vuelta
                        f += L[val[x[i - 2]], val[x[i - 1]], val[x[i]]]
            d += f if vuelta else -f
        k[a] -= 1; k[b] += 1; q[a] -= r; q[b] += r
        d += coste(a) + coste(b)
        if d >= 0 or np.random.random() < np.exp(d / T):
            total += d
            if total > mejor:
                mejor = total
                mval[:] = val
        else:
            val[s] = a
            k[a] += 1; k[b] -= 1; q[a] += r; q[b] -= r
    return mejor / n, mval


@njit(parallel=True)
def varios(x, m, L, p1, semilla, arranques, pasos, sabido):
    v, vals = np.empty(arranques), np.empty((arranques, m), np.int64)
    for a in prange(arranques):
        v[a], vals[a] = buscar(x, m, L, p1, semilla + a, pasos, sabido)
    return v, vals


def acierto(rng, pal, n, parte):
    """Proporción de aciertos entre los signos de letra o sílaba no conocidos."""
    x, verdad = cc.control(rng, pal, "S2", n)
    x = cc.a_enteros(x.tolist())
    m = int(x.max()) + 1
    val = [[] for _ in range(m)]
    for s, u in zip(x.tolist(), verdad):
        val[s].append(NUM.get(u, -1))
    val = np.array([max(sorted(set(v)), key=v.count) for v in val])
    legibles = rng.permutation(np.flatnonzero(val >= 0))
    sabido = np.full(m, -1, np.int64)
    dados = legibles[:round(parte * len(legibles))]
    sabido[dados] = val[dados]
    v, vals = varios(x, m, L, p1, int(rng.integers(1 << 30)), ARRANQUES, PASOS, sabido)
    leido = vals[int(v.argmax())]
    if parte == 1:
        return float((leido[legibles] == val[legibles]).mean())
    juzgar = (val[x] >= 0) & (sabido[x] < 0)
    return float((leido[x] == val[x])[juzgar].mean())


L, p1 = modelo()
rng = np.random.default_rng(SEED)
pal = cc.palabras(ROOT, 1)
if sys.argv[2] == "calibrar":
    r = [acierto(rng, pal, 865, 1) for _ in range(3)]
    print("todo conocido:", r)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["situacion", "muestras", "acierto_min"], [["todo conocido", 3, min(r)]])
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 11, "medida_principal": "acierto mediano entre los signos no conocidos, 16 controles S2 por situación",
        "P1": "con una cuarta parte de los signos conocida, el acierto mediano llega al 50 %",
        "P2": "conocer una cuarta parte ayuda más que tener 3.000 signos en lugar de 865",
        "refuta": "P1, menos del 50 %; P2, que 3.000 signos den un acierto mediano igual o mayor",
        "ya_visto": "prueba 6: 21 % con 865 signos y 73 % con 5.000 en controles S2, midiendo sobre todos los signos"})
else:
    filas = []
    for n, parte in ((865, 0), (865, 0.1), (865, 0.25), (865, 0.5), (1500, 0), (3000, 0)):
        R = [acierto(rng, pal, n, parte) for _ in range(MUESTRAS)]
        filas.append([n, parte, MUESTRAS, *(round(float(q), 3) for q in np.quantile(R, [0, 0.25, 0.5, 0.75, 1])), round(float(np.mean(np.array(R) >= 0.5)), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}.csv", ["signos", "parte_conocida", "muestras", "acierto_min", "acierto_25", "acierto_mediana", "acierto_75", "acierto_max", "veces_que_llega_al_50"], filas)
