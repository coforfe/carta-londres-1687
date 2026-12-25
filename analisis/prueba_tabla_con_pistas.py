"""Prueba 34: con la pista del uso, ¿sale una tabla estable para la carta?

Uso:  python3 -I analisis/prueba_tabla_con_pistas.py . calibrar | comprobar

La señal es que las dos mejores tablas de búsquedas independientes lean igual buena parte del texto. El mínimo se elige con controles. El pasaje reservado no se abre.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import json

import buscador_pistas as bp
import pistas_uso as pu

SEED = 20280034
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_tabla_con_pistas"
M, (modelo, base) = ba.preparar(cc.palabras(ROOT, 2)), pu.ensenar(ROOT, SEED + 900)


def probar(x, semilla):
    v, t = bp.buscar(x, M, semilla, 5 * pu.pistas(x, modelo, base), 16, 400)
    return t, float(v[0]), ba.acuerdo(x, t, M)


if sys.argv[2] == "calibrar":
    filas = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED, 24):
        if i >= 18:
            x = rng.permutation(x)
        t, nota, ac = probar(x, SEED + 100 * i)
        filas.append(["barajado" if i >= 18 else "texto", i, round(nota, 3), round(ac, 3), "" if i >= 18 else round(ba.acierto(x, t[0], ba.verdadera(x, verdad), M), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    malas = [f for f in filas if f[4] == "" or f[4] < 0.4]
    u, buenas = round(max(f[3] for f in malas) + 0.05, 3), [f for f in filas if f[4] != "" and f[4] >= 0.4]
    print("mínimo", u, "| lo alcanzan", sum(f[3] >= u for f in buenas), "de", len(buenas), "bien resueltos")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "caso", "nota", "acuerdo_dos_mejores", "acierto"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 34, "medida_principal": "parte del pasaje A que leen igual las dos mejores tablas (base y raya, lector 1)", "acuerdo_minimo": u,
        "controles": f"de 18 textos se resuelven {len(buenas)} (40 % de acierto o más) y llegan al mínimo {sum(f[3] >= u for f in buenas)}; de los demás y los barajados, ninguno",
        "P1": "la carta no llega al mínimo", "refuta": "que llegue; la tabla se comprobaría en otra prueba con el pasaje reservado", "ya_visto": "pruebas 12, 21 y 31, sin tabla"})
else:
    u = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))["acuerdo_minimo"]
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(S)), cc.a_enteros(S)
    t, nota, ac = probar(x, SEED)
    fila = [len(x), round(nota, 3), round(ac, 3), u, int(ac >= u)]
    print(*fila, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["signos", "nota", "acuerdo_dos_mejores", "acuerdo_minimo", "llega"], [fila])
    cc.escribir(RES / f"{PRE}_tabla_provisional.csv", ["signo", "veces", "valor_provisional"], [[s, S.count(s), M["U"][t[0][i]] or "(nulo)"] for i, s in enumerate(nombres)])
