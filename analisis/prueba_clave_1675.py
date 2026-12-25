"""Prueba 37: ¿vale para esta carta la clave de Ronquillo de 1675?

Uso:  python3 -I analisis/prueba_clave_1675.py . calibrar | comprobar

La clave de 1675 (Vázquez-Prada Baillet, Zenodo 10.5281/zenodo.25240937, CC BY 4.0) comparte 43 nombres de signo con el pasaje A: 267 de sus 865 signos. Los otros quedan sin valor. La nota suma dos cosas: si cada valor
sale tanto como en castellano, y los enlaces entre signos conocidos que van seguidos cuando son mejores de lo esperado; los malos no restan (como en la prueba 29). Se compara con 999 repartos de esos mismos valores entre los 43 signos.
«calibrar» no lee ningún valor de la clave, solo qué signos tiene. El pasaje reservado no se toca.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from numba import njit

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280037
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_clave_1675"
CLAVE = ROOT / "datos/derivados/ronquillo_dic1675/clave/CLAVE_K2_2026-12-14_2045.json"
PESO = 2.0                      # el de la prueba 29
INI = np.array([0, 1, 27, 703])


def modelo(pal, extra=()):
    """El modelo de buscador_amplio, con los valores que le falten, y sus versiones con menos letras de contexto (cuando el signo anterior no se conoce)."""
    U = ba.inventario(pal, nword=250)
    U = U[:-1] + sorted(set(extra) - set(U)) + [""]
    P, _, lon, cod = ba.modelo(pal, U)
    x = np.frombuffer("".join(pal).encode(), dtype=np.uint8).astype(int) - 97
    n3 = np.bincount(x[:-2] * 676 + x[1:-1] * 26 + x[2:], minlength=17576) + 1e-3
    p = np.exp(P.astype(float))
    w = n3[:, None] * p
    T = [np.log(w.reshape(-1, 26**o, len(U)).sum(0) / n3.reshape(-1, 26**o).sum(0)[:, None]) for o in (0, 1, 2)] + [np.log(p)]
    return {"num": {u: i for i, u in enumerate(U)}, "T": np.concatenate(T), "lon": lon, "cod": cod}


@njit
def nota(x, val, T, lon, cod, INI):
    """Suma de rarezas y suma de enlaces buenos de los signos con valor (val >= 0)."""
    a, b = 0.0, 0.0
    for i in range(len(x)):
        u = val[x[i]]
        if u < 0:
            continue
        k, l, j = 0, 0, i - 1
        while l < 3 and j >= 0 and val[x[j]] >= 0:
            v = val[x[j]]
            k += cod[v] * 26**l
            l += lon[v]
            j -= 1
        l = min(l, 3)
        a += T[0, u]
        b += max(T[INI[l] + k % 26**l, u] - T[0, u], 0.0)
    return a, b


def p_de(x, S, v, M, rng, veces):
    """Parte de los repartos de los valores v entre los signos S que puntúan tanto o más que el propuesto; y cuánto se separa."""
    o = np.zeros((veces + 1, 2))
    for r in range(veces + 1):
        val = np.full(int(x.max()) + 1, -1)
        val[S] = v if r == 0 else v[rng.permutation(len(v))]
        o[r] = nota(x, val, M["T"], M["lon"], M["cod"], INI)
    s = ((o - o[1:].mean(0)) / np.maximum(o[1:].std(0), 1e-9)) @ np.array([PESO, 1.0])
    return (1 + int((s[1:] >= s[0]).sum())) / (veces + 1), float((s[0] - s[1:].mean()) / s[1:].std())


def comunes(signos, clave, sin_raya=False):
    """Signo de la carta -> signo de 1675. Allí la raya se escribe «+». Con sin_raya, si falta el signo exacto se admite el mismo con la raya cambiada."""
    out = {}
    for s in sorted(set(signos)):
        n = s.replace("-", "+") if len(s) > 1 else s
        otro = n[:-1] if n.endswith("+") and len(n) > 1 else n + "+"
        if n in clave:
            out[s] = n
        elif sin_raya and otro in clave:
            out[s] = otro
    return out


def elegir(x, perfil, rng):
    """En un control, signos que salen tantas veces como los 43 de la carta."""
    c, libres, S = np.bincount(x), list(rng.permutation(int(x.max()) + 1)), []
    for p in perfil:
        S.append(min(libres, key=lambda z: abs(c[z] - p)))
        libres.remove(S[-1])
    return np.array(S)


def escribir_con(clave, pal, rng, n):
    """Un trozo del Quijote escrito con la propia clave de 1675: palabra entera si la tiene; si no, el trozo más largo posible."""
    signos = {}
    for s in sorted(clave):
        if clave[s]:
            signos.setdefault(clave[s], []).append(s)
    out, i = [], int(rng.integers(0, len(pal) - 6 * n))
    for p in pal[i:i + 5 * n]:
        while p:
            t = p if p in signos else next((p[:k] for k in (3, 2, 1) if p[:k] in signos), None)
            if t:
                out.append(signos[t][int(rng.integers(len(signos[t])))])
            p = p[len(t) if t else 1:]
    return out[:n]


if __name__ == "__main__":
    ENSAYO = sys.argv[2] == "calibrar"
    A = [s for _, s in cc.pasaje_a(ROOT)]
    veces, pal = Counter(A), cc.palabras(ROOT, 2)
    clave = json.loads(CLAVE.read_text(encoding="utf-8"))["map"]
    if ENSAYO:
        clave = dict.fromkeys(clave)              # solo los nombres: los valores se tiran aquí
        com, M, filas = comunes(A, clave), modelo(pal), []
        perfil = sorted((veces[s] for s in com), reverse=True)
        print(len(com), "signos comunes;", sum(perfil), "de", len(A))
        for parte in (1.0, 0.75, 0.5, 0.25, 0.0):
            p = []
            for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED, 300):
                t = np.array([M["num"].get(u, M["num"]["e"]) for u in ba.verdadera(x, verdad)])
                S = elegir(x, perfil, rng)
                v, mal = t[S].copy(), rng.permutation(len(S))[round(parte * len(S)):]
                v[mal] = t[rng.integers(0, len(t), len(mal))]
                p.append(p_de(x, S, v, M, rng, 199)[0])
            p = np.array(p)
            filas.append([parte, len(p), round(float((p <= 0.01).mean()), 3), round(float(np.median(p)), 3)])
            print(*filas[-1], sep=" | ", flush=True)
        cc.escribir(RES / f"{PRE}_calibracion.csv", ["parte_de_valores_iguales", "controles", "veces_que_se_reconoce", "p_mediana"], filas)
        cc.guardar_prediccion(ROOT, PRE, __file__, {
            "prueba": 37, "medida_principal": "p de los 43 valores de 1675 en el pasaje A frente a 999 repartos de los mismos valores; se reconoce si p <= 0,01",
            "P1": "no se reconoce: es otra tabla (en 1675 hay sobre todo números y aquí sobre todo sílabas)",
            "P2": "control con la propia clave: textos del Quijote escritos con ella se reconocen, mirando solo los 43 signos, en el 80 % o más; si no, un «no» en la carta no diría nada",
            "secundaria": "lo mismo admitiendo el signo con la raya cambiada cuando falta el exacto; se informa, no decide",
            "si_P1_falla": "no se da ninguna lectura: se prepara otra prueba que complete la tabla y solo después se abre el pasaje reservado",
            "ya_visto": "qué signos tiene la clave y de qué largo son sus valores (101 de dos letras, 30 de una, 4 vacíos, 47 más largos), sin saber cuál es de cuál; 120 controles de ensayo y los de la calibración"})
    else:
        M, x, ids = modelo(pal, set(clave.values())), cc.a_enteros(A), sorted(set(A))
        filas, pal1 = [], cc.palabras(ROOT, 1)
        for k, nombre in enumerate(("signo exacto", "con la raya cambiada si falta el exacto")):
            com = comunes(A, clave, bool(k))
            S, v = np.array([ids.index(s) for s in com]), np.array([M["num"][clave[t]] for t in com.values()])
            p, z = p_de(x, S, v, M, np.random.default_rng([SEED, 1, k]), 999)
            filas.append(["carta, " + nombre, len(com), sum(veces[s] for s in com), 1, p, round(z, 2), ""])
        usados, ps, tapa = sorted(set(comunes(A, clave).values())), [], []
        for i in range(300):
            rng = np.random.default_rng([SEED, 2, i])
            y = escribir_con(clave, pal1, rng, len(A))
            idy = sorted(set(y))
            hay = [s for s in usados if s in idy]
            ps.append(p_de(cc.a_enteros(y), np.array([idy.index(s) for s in hay]), np.array([M["num"][clave[s]] for s in hay]), M, rng, 199)[0])
            tapa.append(sum(s in hay for s in y))
        filas.append(["control: Quijote escrito con la clave de 1675", len(usados), round(float(np.mean(tapa))), 300, round(float(np.median(ps)), 3), "", round(float((np.array(ps) <= 0.01).mean()), 3)])
        cc.escribir(RES / f"{PRE}.csv", ["texto", "signos_con_valor", "lugares_del_texto", "textos", "p (mediana en los controles)", "separacion", "veces_que_se_reconoce"], filas)
        for f in filas:
            print(*f, sep=" | ")
