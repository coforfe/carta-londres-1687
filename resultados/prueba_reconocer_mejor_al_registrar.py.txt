"""Prueba 29: ¿se reconoce mejor una clave parecida con una nota más robusta?

Uso:  python3 -I analisis/prueba_reconocer_mejor.py . calibrar | comprobar

La nota de la prueba 23 se hunde por los signos equivocados. Esta suma dos cosas: si cada valor sale tanto como en castellano, y los enlaces entre valores vecinos que son mejores de lo esperado; los malos no restan. La clave
se reconoce si supera a 199 repartos de sus mismos valores (p <= 0,01). Solo controles, con tablas como la de la carta.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

from numba import njit, prange

SEED = 20280029
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_reconocer_mejor"
M = ba.preparar(cc.palabras(ROOT, 2))
LP = np.log(M["p1"])
PESO = 2.0                      # elegido con otros 150 controles, en ensayos previos


@njit(parallel=True)
def medidas(x, claves, P, lp, lon, cod, POT):
    o = np.zeros((len(claves), 2))
    for a in prange(len(claves)):
        for i in range(len(x)):
            u = claves[a][x[i]]
            o[a, 0] += lp[u]
            o[a, 1] += max(P[ba.contexto(x, claves[a], i, lon, cod, POT), u] - lp[u], 0)
    return o


def p_de(x, clave, rng, veces=199):
    o = medidas(x, np.array([clave] + [clave[rng.permutation(len(clave))] for _ in range(veces)]), M["P"], LP, M["lon"], M["cod"], ba.POT)
    s = ((o - o[1:].mean(0)) / o[1:].std(0)) @ np.array([PESO, 1.0])
    return (1 + int((s[1:] >= s[0]).sum())) / (veces + 1)


if __name__ == "__main__":
    ENSAYO, filas = sys.argv[2] == "calibrar", []
    for parte in (0.0, 0.25) if ENSAYO else (0.0, 0.1, 0.15, 0.25, 0.35, 0.5):
        p = []
        for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500 * ENSAYO, 50 if ENSAYO else 200):
            t = np.array([M["num"].get(u, M["num"]["e"]) for u in ba.verdadera(x, verdad)])
            falla = rng.permutation(len(t))[round(parte * len(t)):]
            clave = t.copy()
            clave[falla] = t[rng.permutation(falla)]
            p.append(p_de(x, clave, rng))
        p = np.array(p)
        filas.append([parte, len(p), round(float((p <= 0.01).mean()), 3), round(float(np.median(p)), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}{'_calibracion' if ENSAYO else ''}.csv", ["parte_que_acierta", "muestras", "veces_que_se_reconoce", "p_mediana"], filas)
    if ENSAYO:
        cc.guardar_prediccion(ROOT, PRE, __file__, {
            "prueba": 29, "medida_principal": "de 200 controles por caso, en cuántos se reconoce la clave (p <= 0,01)",
            "P1": "con un 25 % de aciertos se reconoce en el 40 % de los casos o más (prueba 23: 34 %)", "P2": "una clave que no acierta nada pasa en el 3 % o menos",
            "ya_visto": "150 controles de ensayo, con los que se eligió la nota entre 18: 52 % con el 25 % de aciertos; y los de la calibración"})
