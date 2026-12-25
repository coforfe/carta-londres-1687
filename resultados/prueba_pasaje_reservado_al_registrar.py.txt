"""Prueba 13: la tabla encontrada en el pasaje A, ¿funciona en el pasaje reservado?

Uso:  python3 -I analisis/prueba_pasaje_reservado.py . calibrar | comprobar

Es la prueba decisiva y solo se puede hacer una vez. Se aplica la tabla de la prueba 12, sin tocarla, a los signos de los ff. 23r y 23v, y se mira si lo que sale se parece a castellano más que repartiendo los mismos
valores entre signos igual de frecuentes. Repartirlos entre todos los signos no servía: en los controles daba por buenas 10 de 13 tablas equivocadas. Si la prueba 12 no supera su umbral, el script se detiene sin abrir el pasaje.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador as bu
import cifra_comun as cc

import csv
import json
import re

import prueba_buscar_tabla as p12

SEED = 20280013
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_pasaje_reservado"
REPARTOS, GRUPO, MINIMA = 999, 6, 1.5


def nota(b, tabla, L):
    """Parecido a castellano de b; los signos sin valor (-1) y sus vecinos no cuentan."""
    v = np.where(b >= 0, tabla[b], -1)
    j = (v[:-2] >= 0) & (v[1:-1] >= 0) & (v[2:] >= 0)
    return float(L[v[:-2][j], v[1:-1][j], v[2:][j]].mean()), int(j.sum())


def probar(rng, b, tabla, L, veces):
    """veces: cuántas sale cada signo en el pasaje A. Los valores se reparten dentro de grupos de GRUPO signos seguidos por frecuencia."""
    obs, n = nota(b, tabla, L)
    usados = np.unique(b[b >= 0])
    usados = usados[np.argsort(-veces[usados], kind="stable")]
    azar = []
    for _ in range(REPARTOS):
        t = tabla.copy()
        for i in range(0, len(usados), GRUPO):
            u = usados[i:i + GRUPO]
            t[u] = rng.permutation(t[u])
        azar.append(nota(b, t, L)[0])
    azar = np.array(azar)
    return obs, float(azar.mean()), (1 + int((azar >= obs).sum())) / (REPARTOS + 1), n


L, p1 = bu.modelo(cc.palabras(ROOT, 2))
rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    tablas = list(csv.DictReader(open(RES / f"{p12.PRE}_tablas_control.csv", encoding="utf-8")))
    aciertos = list(csv.DictReader(open(RES / f"{p12.PRE}_calibracion.csv", encoding="utf-8")))
    for f, g in zip(tablas, aciertos):
        x, _ = p12.caso(f["clase"], int(f["caso"]), pal)
        t = np.array([int(v) for v in f["tabla"].split()])
        b = np.where(x[cc.N_A:] < len(t), x[cc.N_A:], -1)
        o, a, p, n = probar(rng, b, t, L, np.bincount(x[:cc.N_A], minlength=len(t)))
        filas.append([f["clase"], f["caso"], g["acierto"], round(o, 3), round(a, 3), p, n, round(o - a, 3)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "caso", "acierto_en_la_primera_parte", "nota_reservada", "nota_repartiendo", "p", "ternas", "ventaja"], filas)
    buenas = [f for f in filas if f[2] and float(f[2]) >= 0.6]
    pasan = lambda F: sum(f[7] >= MINIMA for f in F)
    malas = [f for f in filas if not f[2] or float(f[2]) < 0.3]
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 13, "medida_principal": "ventaja: nota del pasaje B+C (298 signos, lector 2) con la tabla de la prueba 12 menos la media de 999 repartos de sus valores entre signos de frecuencia parecida",
        "ventaja_minima": MINIMA,
        "controles": f"la alcanzan {pasan(buenas)} de {len(buenas)} tablas bien resueltas (acierto del 60 % o más) y {pasan(malas)} de {len(malas)} malas o de textos barajados; la mayor de las malas, {max(f[7] for f in malas)}",
        "aviso": "el p por sí solo no vale: también sale pequeño con tablas que aciertan poco. La ventaja mínima se fijó mirando estos mismos controles",
        "condicion": "solo se abre el pasaje si la prueba 12 supera su umbral", "P1": "si se abre, la ventaja es 1,5 o más",
        "refuta": "una ventaja menor: la tabla no se usaría como lectura", "ya_visto": "imágenes de los ff. 23r y 23v y la primera línea de la cifra de 23r en la figura del README; ninguna cuenta sobre ese pasaje"})
else:
    fila12 = next(csv.DictReader(open(RES / f"{p12.PRE}.csv", encoding="utf-8")))
    if fila12["supera"] != "1":
        print("La prueba 12 no supera su umbral: no se abre el pasaje reservado.")
        cc.escribir(RES / f"{PRE}.csv", ["abierto", "nota_reservada", "nota_repartiendo", "ventaja", "p", "ternas", "signos_sin_valor"], [["no", "", "", "", "", "", ""]])
        sys.exit(0)
    T = {f["signo"]: bu.NUM[f["valor_provisional"]] for f in csv.DictReader(open(RES / f"{p12.PRE}_tabla_provisional.csv", encoding="utf-8"))}
    ids = {s: i for i, s in enumerate(sorted(T))}
    S = [re.match(r"^([a-z]{1,3}|\d{1,3}|\+|#|D|A_|B_|OT|XX)(-?)", t).group(0) for l in sorted((RES / "prueba_acuerdo_transcripcion_lector2.txt").read_text(encoding="utf-8").splitlines())
         if l[:3] in ("23r", "23v") for t in l.split(":", 1)[1].split()]
    b = np.array([ids.get(s, -1) for s in S])
    A = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    veces = np.array([A.count(s) for s in sorted(T)])
    o, a, p, n = probar(rng, b, np.array([T[s] for s in sorted(T)]), L, veces)
    fila = ["sí", round(o, 4), round(a, 4), round(o - a, 3), p, n, int((b < 0).sum())]
    print(*fila, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["abierto", "nota_reservada", "nota_repartiendo", "ventaja", "p", "ternas", "signos_sin_valor"], [fila])
