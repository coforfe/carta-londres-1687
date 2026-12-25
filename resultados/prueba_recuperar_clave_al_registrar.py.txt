"""Prueba 6: ¿bastan 865 signos para encontrar la tabla?

Uso:  python3 -I analisis/prueba_recuperar_clave.py . calibrar | comprobar

Un buscador automático prueba qué letra o sílaba vale cada signo hasta que el resultado se parezca lo más posible a castellano (modelo de tres unidades seguidas, ajustado
con la segunda parte del Quijote). Con textos de control, escritos con trozos de la primera parte, se sabe cuántos signos acierta. En la carta solo se mide
cuánto mejora el parecido respecto a sus mismos signos barajados: no se guarda ni se muestra ninguna lectura.

El ritmo del buscador (temperatura de 20 a 1, tres millones de pasos, dieciséis arranques) se eligió con textos de control: con uno más rápido se atascaba.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from numba import njit, prange

import cifra_comun as cc

SEED = 20280006
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_recuperar_clave"
UNIDADES = list("abcdefghijklmnopqrstuvxyz") + [c + v for c in "bcdfghjklmnpqrstvxyz" for v in "aeiou"]
V = len(UNIDADES)
NUM = {u: i for i, u in enumerate(UNIDADES)}
MUESTRAS, BARAJAS, ARRANQUES, PASOS = 12, 2, 16, 3_000_000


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
def buscar(x, m, L, p1, semilla, pasos):
    np.random.seed(semilla)
    n, V = len(x), len(p1)
    ac = np.cumsum(p1)
    val = np.empty(m, np.int64)
    for s in range(m):
        val[s] = min(V - 1, np.searchsorted(ac, np.random.random()))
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
def varios(x, m, L, p1, semilla, arranques, pasos):
    v, vals = np.empty(arranques), np.empty((arranques, m), np.int64)
    for a in prange(arranques):
        v[a], vals[a] = buscar(x, m, L, p1, semilla + a, pasos)
    return v, vals


def resolver(rng, x):
    x = cc.a_enteros(list(x))
    m = int(x.max()) + 1
    v, vals = varios(x, m, L, p1, int(rng.integers(1 << 30)), ARRANQUES, PASOS)
    return float(v.max()), vals[int(v.argmax())][x]


def ganancia(rng, x):
    v, leido = resolver(rng, x)
    return v, float(np.mean([resolver(rng, rng.permutation(x))[0] for _ in range(BARAJAS)])), leido


L, p1 = modelo()
rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for clase, n in (("S1", 865), ("S2", 865), ("S3", 865), ("S2", 5000)):
        R = []
        for _ in range(MUESTRAS):
            x, verdad = cc.control(rng, pal, clase, n)
            if n == 865:
                a, b, leido = ganancia(rng, x)
            else:
                (a, leido), b = resolver(rng, x), np.nan
            R.append([np.mean([UNIDADES[u] == t for u, t in zip(leido, verdad)]), a - b, a])
        R = np.array(R)
        filas.append([clase, n, MUESTRAS, *(round(float(q), 3) for q in np.quantile(R[:, 0], [0, 0.5, 1])),
                      *(round(float(q), 4) if q == q else "" for q in np.quantile(R[:, 1], [0, 0.5, 1]))])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "signos", "muestras", "acierto_min", "acierto_mediana", "acierto_max", "ganancia_min", "ganancia_mediana", "ganancia_max"], filas)
    c = {f[0]: f for f in filas if f[1] == 865}
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 6, "medida_principal": "ganancia: parecido a castellano del pasaje A (base y raya, lector 1) menos el de sus signos barajados",
        "acierto_mediano_en_controles_de_865": {k: c[k][4] for k in c},
        "regla": "solo se intentará una lectura, en otra prueba, si el buscador acierta de mediana el 50 % o más en los controles S2 de 865 signos",
        "banda": [min(c["S2"][6], c["S3"][6]), max(c["S2"][8], c["S3"][8])],
        "P1": "la ganancia de la carta cae dentro de la banda de los controles S2 y S3",
        "refuta": "que quede por debajo de la banda: no se comportaría como castellano escrito con una tabla de sílabas de este tipo",
        "limite": "doce controles por clase: la banda es el mínimo y el máximo, no un intervalo preciso", "ya_visto": "imágenes de todas las páginas; ninguna búsqueda hecha sobre la carta"})
else:
    x = cc.a_enteros([s for _, s in cc.pasaje_a(ROOT, "signo")])
    a, b, _ = ganancia(rng, x)
    print(f"carta: parecido {a:.4f}; barajada {b:.4f}; ganancia {a - b:.4f}")
    cc.escribir(RES / f"{PRE}.csv", ["texto", "signos", "parecido", "parecido_barajado", "ganancia"], [["pasaje A", len(x), round(a, 5), round(b, 5), round(a - b, 5)]])
