"""Prueba 16: ¿qué clase de dificultad impediría al buscador resolver la carta?

Uso:  python3 -I analisis/prueba_dificultades.py . calibrar | comprobar

Solo textos de control. Se añade a la tabla S2 una dificultad cada vez: sílabas de tres letras, muchas más palabras enteras, muchos nulos o más errores de lectura. Sirve para saber qué se puede concluir si la carta no se resuelve.
«calibrar» solo comprueba que los textos se fabrican bien; las búsquedas se hacen en «comprobar», después de sellar la predicción.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador as bu
import cifra_comun as cc

import re
from collections import Counter

SEED = 20280016
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_dificultades"
MUESTRAS = 8
CASOS = {"ninguna": {}, "sílabas de tres letras": {"tres": True}, "400 palabras enteras": {"lista": 400}, "12 % de nulos": {"nulos": 0.12}, "6 % de errores de lectura": {"error": 0.06}}


def texto(rng, pal, frecuentes, tres=False, lista=100, nulos=0.03, error=cc.ERROR, n=cc.N_A):
    i = int(rng.integers(0, len(pal) - 6 * n))
    enteras = set(frecuentes[:lista])
    patron = r"[bcdfgpt][lr][aeiou]|[bcdfghjklmnpqrstvxyz][aeiou][nsr](?![aeiou])|[bcdfghjklmnpqrstvxyz][aeiou]|[a-z]" if tres else r"[bcdfghjklmnpqrstvxyz][aeiou]|[a-z]"
    verdad, resto = [], ""
    for p in pal[i:i + 5 * n]:
        if p in enteras:
            verdad += re.findall(patron, resto) + ["=" + p]
            resto = ""
        else:
            resto += p
    verdad = [u for v in verdad for u in (["*", v] if rng.random() < nulos else [v])][:n]
    base, m = {}, 0
    for u in sorted(set(verdad)):
        k = 4 if u == "*" else int(rng.integers(1, 5)) if u in set("aeiosnrl") else int(rng.integers(1, 3)) if len(u) == 1 else 1
        base[u] = (m, k)
        m += k
    s = np.array([base[u][0] + int(rng.integers(base[u][1])) for u in verdad])
    mal = rng.random(n) < error
    s[mal] = rng.integers(0, m, mal.sum())
    return s, verdad


pal = cc.palabras(ROOT, 1)
frecuentes = [p for p, _ in sorted(Counter(p for p in pal if len(p) > 1).items(), key=lambda t: (-t[1], t[0]))]
if sys.argv[2] == "calibrar":
    filas = []
    for j, (nombre, op) in enumerate(CASOS.items()):
        R = [texto(np.random.default_rng([SEED, j, i]), pal, frecuentes, **op) for i in range(MUESTRAS)]
        filas.append([nombre, round(float(np.median([len(set(s.tolist())) for s, _ in R]))), *(round(float(np.mean([f(u) for _, v in R for u in v])), 3)
                      for f in (lambda u: len(u) == 3 and u[0] != "=", lambda u: u[0] == "=", lambda u: u == "*"))])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["dificultad", "signos_distintos", "parte_de_tres_letras", "parte_de_palabras", "parte_de_nulos"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 16, "medida_principal": "veces, de 8, en que el buscador acierta el 60 % o más de los signos que son letra o sílaba",
        "P1": "sin dificultad añadida se resuelve al menos la mitad", "P2": "las sílabas de tres letras son lo que más estorba", "P3": "un 6 % de errores de lectura estorba menos que las otras tres",
        "ya_visto": "la calibración de la prueba 12"})
else:
    L, p1 = bu.modelo(cc.palabras(ROOT, 2))
    filas = []
    for j, (nombre, op) in enumerate(CASOS.items()):
        r = []
        for i in range(MUESTRAS):
            s, verdad = texto(np.random.default_rng([SEED, j, i]), pal, frecuentes, **op)
            x = cc.a_enteros(s.tolist())
            v, t = bu.buscar(x, L, p1, SEED + 1000 * j + 100 * i)
            r.append((bu.acierto(x, t[0], bu.verdadera(x, verdad)), float(v[0])))
        a = np.array(r)
        filas.append([nombre, MUESTRAS, int((a[:, 0] >= 0.6).sum()), round(float(np.median(a[:, 0])), 3), round(float(np.median(a[:, 1])), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}.csv", ["dificultad", "muestras", "resueltos", "acierto_mediano", "nota_mediana"], filas)
