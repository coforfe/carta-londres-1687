"""Prueba 27: ¿están los números en orden?

Uso:  python3 -I analisis/prueba_numeros_en_orden.py . calibrar | comprobar

En muchas tablas de la época los números se repartían seguidos: varios para la «a», los siguientes para la «b», y luego las palabras por orden alfabético. Entonces dos números vecinos se usan con frecuencia parecida. Si se
repartieron a voleo, no. Se mide la diferencia de uso entre cada número y el siguiente, frente a barajar los usos entre los mismos números.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import re

SEED = 20280027
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_numeros_en_orden"


def probar(c, rng, veces):
    """c: usos de cada número, puestos por orden. p de que los vecinos se parezcan tanto."""
    c = np.log(np.asarray(c, float))
    azar = rng.permuted(np.repeat(c[None], veces, 0), axis=1)
    real = np.abs(np.diff(c)).sum()
    return float(real), float(np.abs(np.diff(azar, axis=1)).sum(1).mean()), (1 + int((np.abs(np.diff(azar, axis=1)).sum(1) <= real + 1e-9).sum())) / (veces + 1)


if sys.argv[2] == "calibrar":
    P = {"seguidos": [], "a voleo": []}
    cuantos = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED, 200):
        ver, n = ba.verdadera(x, verdad), np.bincount(x)
        # letras primero, por orden y con sus variantes juntas; después las palabras; al final los nulos. Las sílabas de dos se escriben con sílabas
        s = sorted((s for s in range(len(ver)) if not (len(ver[s]) == 2 and ver[s][0] in ba.CON and ver[s][1] in ba.VOC)), key=lambda s: (ver[s] == "", len(ver[s]) > 1, ver[s], s))
        cuantos.append(len(s))
        P["seguidos"].append(probar(n[s], rng, 999)[2])
        P["a voleo"].append(probar(n[rng.permutation(s)], rng, 999)[2])
    filas = [[k, len(p), int(np.median(cuantos)), round(float((np.array(p) <= 0.01).mean()), 3), round(float(np.median(p)), 3)] for k, p in P.items()]
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["reparto", "muestras", "numeros_mediana", "veces_con_p_001", "p_mediana"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 27, "medida_principal": "parecido de uso entre números vecinos (con su raya) en el pasaje A, frente a 9.999 barajados", "umbral": "p <= 0,01",
        "P1": "los números están en orden", "refuta": "p > 0,01",
        "ya_visto": "la lista de usos de cada número; se había notado que 17, 18, 19 y 22, con raya, se usan mucho y que los de tres cifras son raros. No es una predicción a ciegas",
        "secundaria": "lo mismo solo con los números menores de 100, sin predicción"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo") if re.match(r"\d", s)]
    orden = sorted(set(S), key=lambda s: (int(s.rstrip("-")), s.endswith("-")))
    rng, filas = np.random.default_rng(SEED), []
    for nombre, o in (("todos", orden), ("menores de 100", [s for s in orden if int(s.rstrip("-")) < 100]), ("menores de 100 sin raya", [s for s in orden if int(s.rstrip("-")) < 100 and s[-1] != "-"]),
                      ("menores de 100 con raya", [s for s in orden if int(s.rstrip("-")) < 100 and s[-1] == "-"])):
        r = probar([S.count(s) for s in o], rng, 9999)
        filas.append([nombre, len(o), round(r[0], 3), round(r[1], 3), r[2]])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["numeros", "distintos", "diferencia_entre_vecinos", "esperada", "p"], filas)
