"""Prueba 21: con seis veces más búsqueda, ¿sale una tabla para la carta?

Uso:  python3 -I analisis/prueba_mas_esfuerzo.py . calibrar | comprobar

La prueba 12 pudo fallar por mala suerte: el buscador sencillo resuelve la mitad de los controles. Aquí trabaja con 48 arranques y el doble de pasos. En los controles se repiten los casos S2 que la prueba 12 dejó sin
resolver, para ver si el esfuerzo extra los arregla. El umbral de nota es el mismo. El pasaje reservado no se abre en esta prueba.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import csv
import json

import numpy as np

import buscador as bu
import cifra_comun as cc
import prueba_buscar_tabla as p12

SEED = 20280021
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_mas_esfuerzo"
ARRANQUES, RONDAS = 48, 2000
UMBRAL = json.loads((RES / f"{p12.PRE}_prediccion.json").read_text(encoding="utf-8"))["umbral"]
L, p1 = bu.modelo(cc.palabras(ROOT, 2))


def buscar(x, semilla):
    v, t = bu.varios(x, int(x.max()) + 1, L, p1, semilla, ARRANQUES, bu.TEMPERATURAS, RONDAS, bu.PASOS)
    o = np.argsort(-v, kind="stable")
    return v[o], t[o]


if sys.argv[2] == "calibrar":
    antes = [f for f in csv.DictReader(open(RES / f"{p12.PRE}_calibracion.csv", encoding="utf-8")) if (f["clase"] == "S2" and float(f["acierto"]) < 0.5) or (f["clase"], f["caso"]) == ("barajado", "1")]
    pal, filas = cc.palabras(ROOT, 1), []
    for f in antes:
        x, verdad = p12.caso(f["clase"], int(f["caso"]), pal)
        a = x[:cc.N_A]
        v, t = buscar(a, SEED + 100 * int(f["caso"]))
        ok = "" if f["clase"] == "barajado" else round(bu.acierto(a, t[0], bu.verdadera(a, verdad[:cc.N_A])), 3)
        filas.append([f["clase"], f["caso"], f["signos_distintos"], f["nota"], f["acierto"], round(float(v[0]), 4), ok, round(bu.acuerdo(a, t), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "caso", "signos_distintos", "nota_prueba_12", "acierto_prueba_12", "nota", "acierto", "acuerdo_dos_mejores"], filas)
    textos = [f for f in filas if f[0] == "S2"]
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 21, "medida_principal": "nota de la mejor tabla del pasaje A (base y raya, lector 1) con 48 arranques y 2.000 rondas", "umbral": UMBRAL,
        "controles": f"de {len(textos)} textos S2 que la prueba 12 no resolvió, ahora aciertan el 60 % o más {sum(f[6] >= 0.6 for f in textos)}; el barajado {'no ' if filas[-1][5] <= UMBRAL else ''}supera el umbral",
        "P1": "la carta tampoco supera el umbral", "refuta": "que lo supere; la tabla se comprobaría en otra prueba con el pasaje reservado",
        "lectura": "si no lo supera, apunta a que la tabla no es de letras y sílabas de dos", "ya_visto": "pruebas 2 a 16; en la 12 la carta dio -4,41"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(S)), cc.a_enteros(S)
    v, t = buscar(x, SEED)
    fila = [len(x), round(float(v[0]), 4), UMBRAL, int(v[0] > UMBRAL), round(bu.acuerdo(x, t), 3)]
    print(*fila, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["signos", "nota", "umbral", "supera", "acuerdo_dos_mejores"], [fila])
    cc.escribir(RES / f"{PRE}_tabla_provisional.csv", ["signo", "veces", "valor_provisional"], [[s, int((x == i).sum()), bu.UNIDADES[t[0][i]]] for i, s in enumerate(nombres)])
