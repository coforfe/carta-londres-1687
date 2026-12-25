"""Prueba 35: ¿hay otra relación entre la forma de un signo y su clase?

Uso:  python3 -I analisis/prueba_otras_relaciones.py . calibrar | comprobar

La prueba 31 descartó la relación más sencilla. Aquí se prueban siete más flojas, que solo dicen la clase de una parte de los signos y dejan libres los demás. Una relación vale si el buscador llega con ella a una nota mejor que
con las mismas clases repartidas entre signos igual de frecuentes. En los controles se conoce la clase de unas cuantas sílabas, verdaderas o repartidas. El pasaje reservado no se abre.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import json
import re

import buscador_clases as bc

SEED = 20280035
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_otras_relaciones"
M, GRUPO, REPARTOS = ba.preparar(cc.palabras(ROOT, 2)), 8, 4


def repartir(rng, c, n):
    """Las mismas clases, cambiadas entre signos de frecuencia parecida."""
    o, d = np.argsort(-n, kind="stable"), c.copy()
    for i in range(0, len(o), GRUPO):
        d[o[i:i + GRUPO]] = c[rng.permutation(o[i:i + GRUPO])]
    return d


def ventaja(x, c, semilla):
    rng, n = np.random.default_rng(semilla), np.bincount(x)
    v, t = bc.buscar(x, M, semilla, c, 8, 300)
    otras = [float(bc.buscar(x, M, semilla + 10 * (j + 1), repartir(rng, c, n), 8, 300)[0][0]) for j in range(REPARTOS)]
    return float(v[0]) - max(otras), float(v[0]), ba.acuerdo(x, t, M), t


if sys.argv[2] == "calibrar":
    filas = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500, 16):
        ver = ba.verdadera(x, verdad)
        c = np.array([1 if bc.clase(u) == 1 and rng.random() < 0.85 else -1 for u in ver])        # se sabe que son sílabas el 85 % de las que lo son
        if i % 2:
            c = repartir(rng, c, np.bincount(x))
        ven, nota, ac, t = ventaja(x, c, SEED + 1000 * i)
        filas.append([("verdaderas", "repartidas")[i % 2], i, round(ven, 4), round(nota, 3), round(ac, 3), round(ba.acierto(x, t[0], ver, M), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    u = round(max(f[2] for f in filas if f[0] == "repartidas") + 0.02, 4)
    print("mínimo", u, "| lo alcanzan", sum(f[2] >= u for f in filas), "de 8")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clases", "caso", "ventaja", "nota", "acuerdo_dos_mejores", "acierto"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 35, "medida_principal": "ventaja de nota de cada una de las siete relaciones sobre cuatro repartos de las mismas clases entre signos de frecuencia parecida", "ventaja_minima": u,
        "controles": f"llegan al mínimo {sum(f[2] >= u for f in filas)} de 8 textos con clases verdaderas y ninguno de 8 con clases repartidas",
        "P1": "ninguna relación llega al mínimo", "P2": "la mejor de las siete será una en que las sílabas escritas valen por sílabas", "refuta": "P1: que alguna llegue", "ya_visto": "pruebas 28 y 31"})
else:
    u = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))["ventaja_minima"]
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(S)), cc.a_enteros(S)
    sil = lambda s: re.fullmatch(r"[a-z][aeiou]-?", s) is not None
    num = lambda s: s[0].isdigit()
    raya = lambda s: s[-1] == "-"
    H = {"sílaba escrita sin raya = sílaba": lambda s: 1 if sil(s) and not raya(s) else -1, "toda sílaba escrita = sílaba": lambda s: 1 if sil(s) else -1,
         "número menor de 100 = letra": lambda s: 0 if num(s) and int(s.rstrip("-")) < 100 else -1, "número = sílaba": lambda s: 1 if num(s) else -1, "toda sílaba escrita = letra": lambda s: 0 if sil(s) else -1,
         "con raya = letra": lambda s: 0 if raya(s) else -1, "con raya = sílaba": lambda s: 1 if raya(s) else -1}
    filas = []
    for k, (h, g) in enumerate(H.items()):
        c = np.array([g(s) for s in nombres])
        ven, nota, ac, _ = ventaja(x, c, SEED + 1000 * k)
        filas.append([h, int((c >= 0).sum()), round(ven, 4), round(nota, 3), round(ac, 3), u, int(ven >= u)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}.csv", ["relacion", "signos_con_clase", "ventaja", "nota", "acuerdo_dos_mejores", "ventaja_minima", "llega"], filas)
