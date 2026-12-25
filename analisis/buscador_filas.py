"""Buscador de la prueba 38: el de buscador_amplio.py, pero hay signos que van por filas. No se ejecuta solo.

Una fila son hasta cinco signos (uno por vocal) que valen una misma consonante o grupo con las cinco vocales: si «ba» vale «ma», «be» vale «me». El buscador cambia filas enteras, intercambia dos filas, y cambia uno a uno los signos sueltos.
Si se le pide, también busca qué vocal corresponde a cada vocal escrita, la misma regla para todas las filas.
"""
import numpy as np
from numba import njit, prange

import buscador_amplio as ba
from buscador_amplio import POT, contexto, total

TEMPERATURAS = np.array([3, 3.7, 4.5, 5.4, 6.4, 7.6, 9, 11, 14, 18.])
OPCIONES = [""] + list(ba.CON) + ["ch", "ll", "qu"] + ba.GRU            # delante de la vocal
DETRAS = ["n", "s", "l", "r"]                                            # detrás: an, en, in, on, un


def preparar(pal):
    """Modelo de lengua con todos los valores que puede tomar una fila. RV[opción, vocal] = valor."""
    U = ba.inventario(pal, nword=250)[:-1]
    filas = [[c + v for v in ba.VOC] for c in OPCIONES] + [[v + c for v in ba.VOC] for c in DETRAS]
    U += [u for u in dict.fromkeys(sum(filas, [])) if u not in set(U)] + [""]
    P, p1, lon, cod = ba.modelo(pal, U)
    num = {u: i for i, u in enumerate(U)}
    return {"U": U, "P": P, "p1": p1, "lon": lon, "cod": cod, "num": num, "RV": np.array([[num[u] for u in f] for f in filas])}


@njit
def mover(L, B, nL, x, P, ini, pos, val, k, q, marca, sello, lista, T, lon, cod, POT):
    """Prueba a dar a los signos L los valores B. Devuelve si se acepta."""
    n, d, nl = len(x), 0.0, 0
    sello[0] += 1
    for z in range(nL):
        for j in range(ini[L[z]], ini[L[z] + 1]):
            for i in range(pos[j], min(n, pos[j] + 5)):
                if marca[i] != sello[0]:
                    marca[i] = sello[0]
                    lista[nl] = i
                    nl += 1
    for z in range(nl):
        d -= P[contexto(x, val, lista[z], lon, cod, POT), val[x[lista[z]]]]
    for vuelta in range(2):
        for z in range(nL):
            s = L[z]
            a, b, r = val[s], B[z], ini[s + 1] - ini[s]
            if a != b:
                for u in (a, b):
                    if k[u] > 0:
                        d += q[u] * np.log(k[u])
                k[a] -= 1
                k[b] += 1
                q[a] -= r
                q[b] += r
                for u in (a, b):
                    if k[u] > 0:
                        d -= q[u] * np.log(k[u])
                val[s], B[z] = b, a                # B guarda el valor de antes, por si hay que volver
        if vuelta == 1:
            return False
        for z in range(nl):
            d += P[contexto(x, val, lista[z], lon, cod, POT), val[x[lista[z]]]]
        if d >= 0 or np.random.random() < np.exp(d / T):
            return True
    return False


@njit
def tramo(x, P, ac, ini, pos, val, fil, pi, k, q, marca, sello, lista, T, pasos, lon, cod, POT, RV, mie, nmi, libres, busca_pi):
    F, L, B = len(nmi), np.empty(len(k), np.int64), np.empty(len(k), np.int64)
    for _ in range(pasos):
        z, n = np.random.random(), 0
        if z < 0.45 and len(libres):                                     # un signo suelto
            L[0], B[0] = libres[np.random.randint(len(libres))], min(len(k) - 1, np.searchsorted(ac, np.random.random()))
            if val[L[0]] != B[0]:
                mover(L, B, 1, x, P, ini, pos, val, k, q, marca, sello, lista, T, lon, cod, POT)
        elif busca_pi and z > 0.98:                                      # dos vocales, en todas las filas
            a, b = np.random.randint(5), np.random.randint(5)
            pi[a], pi[b] = pi[b], pi[a]
            for f in range(F):
                for j in range(nmi[f]):
                    L[n], B[n] = mie[f, j, 0], RV[fil[f], pi[mie[f, j, 1]]]
                    n += 1
            if a != b and not mover(L, B, n, x, P, ini, pos, val, k, q, marca, sello, lista, T, lon, cod, POT):
                pi[a], pi[b] = pi[b], pi[a]
        else:                                                            # una fila, o dos que se cambian
            f, g = np.random.randint(F), np.random.randint(F)
            of, og = fil[f], fil[g]
            if z < 0.85:
                g, nf, ng = f, np.random.randint(len(RV)), 0
            else:
                nf, ng = og, of
            if nf == of:
                continue
            for j in range(nmi[f]):
                L[n], B[n] = mie[f, j, 0], RV[nf, pi[mie[f, j, 1]]]
                n += 1
            if g != f:
                for j in range(nmi[g]):
                    L[n], B[n] = mie[g, j, 0], RV[ng, pi[mie[g, j, 1]]]
                    n += 1
            if mover(L, B, n, x, P, ini, pos, val, k, q, marca, sello, lista, T, lon, cod, POT):
                fil[f] = nf
                if g != f:
                    fil[g] = ng


@njit
def uno(x, m, P, p1, sem, Ts, rondas, pasos, lon, cod, POT, RV, mie, nmi, libres, busca_pi):
    np.random.seed(sem)
    n, V, R, F, ac = len(x), len(p1), len(Ts), len(nmi), np.cumsum(p1)
    c = np.zeros(m + 1, np.int64)
    for i in x:
        c[i + 1] += 1
    ini = np.cumsum(c)
    pos, w = np.empty(n, np.int64), ini.copy()
    for i in range(n):
        pos[w[x[i]]] = i
        w[x[i]] += 1
    val, fil, pi = np.empty((R, m), np.int64), np.empty((R, F), np.int64), np.empty((R, 5), np.int64)
    k, q, E = np.zeros((R, V), np.int64), np.zeros((R, V), np.int64), np.zeros(R)
    marca, sello, lista = np.full(n, -1, np.int64), np.zeros(1, np.int64), np.empty(n, np.int64)
    for r in range(R):
        pi[r] = np.random.permutation(5) if busca_pi else np.arange(5)
        for s in libres:
            val[r, s] = min(V - 1, np.searchsorted(ac, np.random.random()))
        for f in range(F):
            fil[r, f] = np.random.randint(len(RV))
            for j in range(nmi[f]):
                val[r, mie[f, j, 0]] = RV[fil[r, f], pi[r, mie[f, j, 1]]]
        for s in range(m):
            k[r, val[r, s]] += 1
            q[r, val[r, s]] += ini[s + 1] - ini[s]
    mejor, mv, mf, mp = -1e18, val[0].copy(), fil[0].copy(), pi[0].copy()
    for _ in range(rondas):
        for r in range(R):
            tramo(x, P, ac, ini, pos, val[r], fil[r], pi[r], k[r], q[r], marca, sello, lista, Ts[r], pasos, lon, cod, POT, RV, mie, nmi, libres, busca_pi)
            E[r] = total(x, val[r], k[r], q[r], P, lon, cod, POT)
            if E[r] > mejor:
                mejor = E[r]
                mv[:], mf[:], mp[:] = val[r], fil[r], pi[r]
        for r in range(R - 1):
            if np.log(np.random.random()) < (E[r + 1] - E[r]) * (1 / Ts[r] - 1 / Ts[r + 1]):
                for arr in (val, k, q, fil, pi):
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
    for T in np.array([2.0, 1.2, 0.7, 0.4]):
        tramo(x, P, ac, ini, pos, mv, mf, mp, k0, q0, marca, sello, lista, T, 10000, lon, cod, POT, RV, mie, nmi, libres, busca_pi)
    return total(x, mv, k0, q0, P, lon, cod, POT) / n, mv, mf, mp


@njit(parallel=True)
def varios(x, m, P, p1, sem, A, Ts, rondas, pasos, lon, cod, POT, RV, mie, nmi, libres, busca_pi):
    nF = len(nmi[0])
    v, vals, fils, pis = np.empty(A), np.empty((A, m), np.int64), np.empty((A, nF), np.int64), np.empty((A, 5), np.int64)
    for a in prange(A):
        v[a], vals[a], fils[a], pis[a] = uno(x, m, P, p1, sem[a], Ts, rondas, pasos, lon, cod, POT, RV, mie[a], nmi[a], libres, busca_pi)
    return v, vals, fils, pis


def buscar(x, M, semillas, repartos, busca_pi=False, rondas=60, pasos=1500):
    """repartos: por cada búsqueda, matriz (signo, fila, vocal) con los signos que van en filas. Todas a la vez, una por núcleo."""
    m, nF = int(x.max()) + 1, 1 + max(int(r[:, 1].max()) for r in repartos)
    mie, nmi = np.zeros((len(repartos), nF, 5, 2), np.int64), np.zeros((len(repartos), nF), np.int64)
    for a, rep in enumerate(repartos):
        for s, f, v in rep:
            mie[a, f, nmi[a, f]] = s, v
            nmi[a, f] += 1
    libres = np.array(sorted(set(range(m)) - set(repartos[0][:, 0].tolist())), np.int64)
    return varios(x, m, M["P"], M["p1"], np.array(semillas), len(repartos), TEMPERATURAS, rondas, pasos, M["lon"], M["cod"], POT, M["RV"], mie, nmi, libres, busca_pi)


def barajar(rep, rng):
    """Los mismos signos y los mismos huecos, repartidos al azar."""
    out = rep.copy()
    out[:, 0] = rep[rng.permutation(len(rep)), 0]
    return out
