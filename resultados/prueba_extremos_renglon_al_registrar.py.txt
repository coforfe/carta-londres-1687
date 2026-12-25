"""Prueba 24: ¿hay signos que prefieran el principio o el final del renglón?

Uso:  python3 -I analisis/prueba_extremos_renglon.py . calibrar | comprobar

Si el escribano rellenaba los renglones con signos sin valor, o empezaba cada uno a su manera, esos signos se amontonarían en los extremos. Se cuenta cuántas parejas de renglones empiezan (o acaban) con el mismo signo y se
compara con cortar el mismo texto por otros sitios, con renglones de las mismas longitudes. Pasaje A, lector 1, base y raya.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280024
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_extremos_renglon"
LINEAS = [k for k, _ in cc.pasaje_a(ROOT, "signo")]
LARGOS = np.array([LINEAS.count(k) for k in dict.fromkeys(LINEAS)])


def parejas(v):
    c = np.unique(v, return_counts=True)[1]
    return int((c * (c - 1) // 2).sum())


def medir(x, rng, veces):
    """p de los principios y p de los finales."""
    def dos(largos, giro):
        y, fin = np.roll(x, giro), np.cumsum(largos)
        return parejas(y[fin - largos]), parejas(y[fin - 1])
    real = dos(LARGOS, 0)
    azar = np.array([dos(rng.permutation(LARGOS), int(rng.integers(len(x)))) for _ in range(veces)])
    return real, azar.mean(0), [(1 + int((azar[:, j] >= real[j]).sum())) / (veces + 1) for j in (0, 1)]


if sys.argv[2] == "calibrar":
    filas = []
    for relleno in (0.0, 0.1, 0.2, 0.3):
        P = []
        for i, _, x, _, rng in ba.como_la_carta(ROOT, SEED, 100):
            x, fin = x.copy(), np.cumsum(LARGOS) - 1
            toca = fin[rng.random(len(fin)) < relleno]
            x[toca] = int(x.max()) + 1 + rng.integers(0, 4, len(toca))
            P.append(medir(x, rng, 199)[2])
        P = np.array(P)
        filas.append([relleno, len(P), round(float((P[:, 0] <= 0.01).mean()), 3), round(float((P[:, 1] <= 0.01).mean()), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["parte_de_finales_con_relleno", "muestras", "detecta_en_principios", "detecta_en_finales"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 24, "medida_principal": "parejas de renglones con el mismo primer signo y con el mismo último signo, frente a 9.999 cortes al azar", "umbral": "p <= 0,01 en cada extremo",
        "P1": "no hay preferencia en ninguno de los dos extremos", "refuta": "p <= 0,01 en alguno", "ya_visto": "longitudes de los renglones; no se ha mirado qué signos ocupan los extremos",
        "limite": "en los vueltos el margen tapa algunos finales"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    real, media, p = medir(cc.a_enteros(S), np.random.default_rng(SEED), 9999)
    fin = np.cumsum(LARGOS)
    filas = []
    for j, (nombre, lug) in enumerate((("principio", fin - LARGOS), ("final", fin - 1))):
        v = [S[k] for k in lug]
        top = sorted(set(v), key=lambda s: (-v.count(s), s))[:5]
        filas.append([nombre, len(v), real[j], round(float(media[j]), 1), p[j], " ".join(f"{s}({v.count(s)})" for s in top)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["extremo", "renglones", "parejas_iguales", "esperadas", "p", "signos_mas_frecuentes"], filas)
