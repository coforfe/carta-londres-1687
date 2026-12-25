"""Buscador de tablas de las pruebas 12 a 16 (segunda versión). No se ejecuta solo.

Cada signo recibe una letra o una sílaba, y se cambian los valores hasta que el conjunto se parezca lo más posible a la lengua del modelo (tres unidades seguidas). Ocho copias trabajan a la
vez, unas muy libres y otras muy exigentes, y se pasan las soluciones buenas; así no se atasca como la primera versión (prueba 6). Se eligió entre cuatro variantes con seis textos de control.
"""
import hashlib
import re
import unicodedata
from pathlib import Path

import numpy as np
from numba import njit, prange

import cifra_comun as cc

UNIDADES = list("abcdefghijklmnopqrstuvxyz") + [c + v for c in "bcdfghjklmnpqrstvxyz" for v in "aeiou"]
V = len(UNIDADES)
NUM = {u: i for i, u in enumerate(UNIDADES)}
TEMPERATURAS = np.array([3, 3.7, 4.5, 5.4, 6.4, 7.6, 9, 11])
RONDAS, PASOS = 1000, 2500
HUELLAS = {"pg218_latin_caesar.txt": "84ac8411841a4d8f5f4a49b6a2cd1f466917c6a5af72916d5e0b2b1ecb2f659c",
           "pg23306_latin_descartes.txt": "d6fea49898f02970a21e45bf7eebe3527272cd30418adf628e2b850f7d7ff0ad",
           "pg21424_it_boccaccio_comento1.txt": "73e9f3de7bd6f0ccf5326e64815c9b1b7fdefede42751cc3d4547abeac5f73d5"}


def palabras_de(root, archivo):
    crudo = (Path(root) / "datos" / "referencia" / archivo).read_bytes()
    if hashlib.sha256(crudo).hexdigest() != HUELLAS[archivo]:
        raise SystemExit(f"{archivo} no es el anotado en datos/PROCEDENCIA.md")
    t = re.split(r"\*\*\* (?:START|END) OF THE PROJECT[^\n]*", crudo.decode("utf-8-sig"))[1].lower()
    return re.findall(r"[a-z]+", "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)))


def modelo(pal):
    """Logaritmo de la probabilidad de cada unidad según las dos anteriores, y frecuencia de cada unidad."""
    x = np.array([NUM[u] for u in cc.en_unidades("".join(pal)) if u in NUM])
    u1 = np.bincount(x, minlength=V) + 0.5
    p1 = u1 / u1.sum()
    b = np.zeros((V, V))
    np.add.at(b, (x[:-1], x[1:]), 1)
    p2 = (b + 5 * p1) / (b.sum(1, keepdims=True) + 5)
    t = np.zeros((V, V, V))
    np.add.at(t, (x[:-2], x[1:-1], x[2:]), 1)
    return np.log((t + 5 * p2[None]) / (t.sum(2, keepdims=True) + 5)), p1


@njit
def suma(x, val, L):
    f = 0.0
    for i in range(2, len(x)):
        f += L[val[x[i - 2]], val[x[i - 1]], val[x[i]]]
    return f


@njit
def tramo(x, m, L, ac, ini, pos, val, k, q, marca, sello, T, pasos):
    """Una copia trabaja un rato a temperatura T. Devuelve cuánto ha cambiado su nota."""
    n, V, tot = len(x), len(k), 0.0
    for _ in range(pasos):
        s = np.random.randint(m)
        a, b = val[s], min(V - 1, np.searchsorted(ac, np.random.random()))
        if a == b:
            continue
        r, d = ini[s + 1] - ini[s], 0.0
        for u in (a, b):
            if k[u] > 0:
                d += q[u] * np.log(k[u])
        for vuelta in range(2):
            if vuelta:
                val[s] = b
            sello[0] += 1
            f = 0.0
            for j in range(ini[s], ini[s + 1]):
                for i in range(max(2, pos[j]), min(n, pos[j] + 3)):
                    if marca[i] != sello[0]:
                        marca[i] = sello[0]
                        f += L[val[x[i - 2]], val[x[i - 1]], val[x[i]]]
            d += f if vuelta else -f
        k[a] -= 1
        k[b] += 1
        q[a] -= r
        q[b] += r
        for u in (a, b):
            if k[u] > 0:
                d -= q[u] * np.log(k[u])
        if d >= 0 or np.random.random() < np.exp(d / T):
            tot += d
        else:
            val[s] = a
            k[a] += 1
            k[b] -= 1
            q[a] += r
            q[b] -= r
    return tot


@njit
def uno(x, m, L, p1, semilla, Ts, rondas, pasos):
    np.random.seed(semilla)
    n, V, R, ac = len(x), len(p1), len(Ts), np.cumsum(p1)
    c = np.zeros(m + 1, np.int64)
    for i in x:
        c[i + 1] += 1
    ini = np.cumsum(c)
    pos, w = np.empty(n, np.int64), ini.copy()
    for i in range(n):
        pos[w[x[i]]] = i
        w[x[i]] += 1
    val, k, q, E = np.empty((R, m), np.int64), np.zeros((R, V), np.int64), np.zeros((R, V), np.int64), np.zeros(R)
    marca, sello = np.full(n, -1, np.int64), np.zeros(1, np.int64)
    for r in range(R):
        for s in range(m):
            v = min(V - 1, np.searchsorted(ac, np.random.random()))
            val[r, s] = v
            k[r, v] += 1
            q[r, v] += ini[s + 1] - ini[s]
        E[r] = suma(x, val[r], L)
        for u in range(V):
            if k[r, u] > 0:
                E[r] -= q[r, u] * np.log(k[r, u])
    mejor, mv = -1e18, val[0].copy()
    for _ in range(rondas):
        for r in range(R):
            E[r] += tramo(x, m, L, ac, ini, pos, val[r], k[r], q[r], marca, sello, Ts[r], pasos)
            if E[r] > mejor:
                mejor = E[r]
                mv[:] = val[r]
        for r in range(R - 1):
            if np.log(np.random.random()) < (E[r + 1] - E[r]) * (1 / Ts[r] - 1 / Ts[r + 1]):
                for arr in (val, k, q):
                    t = arr[r].copy()
                    arr[r] = arr[r + 1]
                    arr[r + 1] = t
                e = E[r]
                E[r] = E[r + 1]
                E[r + 1] = e
    k0, q0 = np.zeros(V, np.int64), np.zeros(V, np.int64)
    for s in range(m):
        k0[mv[s]] += 1
        q0[mv[s]] += ini[s + 1] - ini[s]
    for T in np.array([3.0, 2.0, 1.5, 1.0, 0.7, 0.4]):
        mejor += tramo(x, m, L, ac, ini, pos, mv, k0, q0, marca, sello, T, 60000)
    return mejor / n, mv


@njit(parallel=True)
def varios(x, m, L, p1, semilla, arranques, Ts, rondas, pasos):
    v, vals = np.empty(arranques), np.empty((arranques, m), np.int64)
    for a in prange(arranques):
        v[a], vals[a] = uno(x, m, L, p1, semilla + a, Ts, rondas, pasos)
    return v, vals


def buscar(x, L, p1, semilla, arranques=8):
    """x: enteros seguidos desde 0. Devuelve las notas por signo y las tablas de todos los arranques, de mejor a peor."""
    v, t = varios(x, int(x.max()) + 1, L, p1, semilla, arranques, TEMPERATURAS, RONDAS, PASOS)
    o = np.argsort(-v, kind="stable")
    return v[o], t[o]


def acuerdo(x, t):
    """Parte del texto que leen igual las dos mejores tablas."""
    return float((t[0][x] == t[1][x]).mean())


def verdadera(x, verdad):
    """Valor verdadero de cada signo; -1 si es una palabra entera o un nulo."""
    val = [[] for _ in range(int(x.max()) + 1)]
    for s, u in zip(x.tolist(), verdad):
        val[s].append(NUM.get(u, -1))
    return np.array([max(sorted(set(v)), key=v.count) if v else -1 for v in val])


def acierto(x, tabla, val):
    j = val[x] >= 0
    return float((tabla[x] == val[x])[j].mean())
