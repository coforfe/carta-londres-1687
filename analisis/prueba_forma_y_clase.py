"""Prueba 31: si la forma del signo dijera su clase, ¿saldría una tabla para la carta?

Uso:  python3 -I analisis/prueba_forma_y_clase.py . calibrar | comprobar

Se supone que lo escrito como sílaba vale por una sílaba, los números menores de 100 por letras y los de tres cifras por palabras; letras, símbolos y lo demás quedan libres. En los controles se dan al buscador clases
verdaderas (dejando libres los nulos y uno de cada diez signos) o las mismas clases barajadas entre signos, y se ve si la nota y el acuerdo entre las dos mejores tablas distinguen los dos casos. El pasaje reservado no se abre.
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

SEED = 20280031
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_forma_y_clase"
ARRANQUES, RONDAS = 16, 400
M = ba.preparar(cc.palabras(ROOT, 2))


def probar(x, clases, semilla):
    """Mejor tabla, su nota, acuerdo con la segunda y ventaja de nota sobre las mismas clases barajadas entre signos."""
    v, t = bc.buscar(x, M, semilla, clases, ARRANQUES, RONDAS)
    rng, otras = np.random.default_rng(semilla), []
    for j in range(3):
        otras.append(float(bc.buscar(x, M, semilla + 50 * (j + 1), clases[rng.permutation(len(clases))], ARRANQUES // 2, RONDAS)[0][0]))
    return t, float(v[0]), ba.acuerdo(x, t, M), float(v[0]) - max(otras)


if sys.argv[2] == "calibrar":
    filas = []
    for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500, 20):
        ver = ba.verdadera(x, verdad)
        c = np.array([bc.clase(u) for u in ver])
        c[(c == 3) | (rng.random(len(c)) < 0.1)] = -1
        if i % 2:
            c = c[rng.permutation(len(c))]
        t, nota, ac, ven = probar(x, c, SEED + 1000 * i)
        filas.append([("verdaderas", "barajadas")[i % 2], i, round(nota, 3), round(ac, 3), round(ven, 4), round(ba.acierto(x, t[0], ver, M), 3)])
        print(*filas[-1], sep=" | ", flush=True)
    malas = [f for f in filas if f[5] < 0.4]
    u_ac, u_ven = round(max(f[3] for f in malas) + 0.05, 3), round(max(f[4] for f in malas) + 0.01, 4)
    pasa = [f for f in filas if f[3] >= u_ac or f[4] >= u_ven]
    print("umbral de acuerdo", u_ac, "| de ventaja", u_ven, "| pasan", len(pasa), "de", len(filas) - len(malas), "resueltos")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clases", "caso", "nota", "acuerdo_dos_mejores", "ventaja_sobre_barajadas", "acierto"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 31, "medida_principal": "acuerdo entre las dos mejores tablas del pasaje A y ventaja de nota sobre las mismas clases barajadas (base y raya, lector 1)", "acuerdo_minimo": u_ac, "ventaja_minima": u_ven,
        "regla": "hay señal si se llega a uno de los dos mínimos", "controles": f"pasan {len(pasa)} de los {len(filas) - len(malas)} textos bien resueltos (40 % de acierto o más) y ninguno de los {len(malas)} mal resueltos",
        "P1": "no hay señal: la forma no dice la clase tan sencillamente", "refuta": "que la haya; la tabla se comprobaría en otra prueba con el pasaje reservado", "ya_visto": "prueba 8: no se vio que las familias de signos hagan papeles distintos (p = 0,064)"})
else:
    pre = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(S)), cc.a_enteros(S)

    def por_forma(s):
        b = s.rstrip("-")
        return (0 if int(b) < 100 else 2) if b.isdigit() else 1 if re.fullmatch(r"[a-z][aeiou]", b) else -1
    c = np.array([por_forma(s) for s in nombres])
    t, nota, ac, ven = probar(x, c, SEED)
    fila = [len(x), round(nota, 3), round(ac, 3), round(ven, 4), pre["acuerdo_minimo"], pre["ventaja_minima"], int(ac >= pre["acuerdo_minimo"] or ven >= pre["ventaja_minima"])]
    print(*fila, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["signos", "nota", "acuerdo_dos_mejores", "ventaja_sobre_barajadas", "acuerdo_minimo", "ventaja_minima", "hay_senal"], [fila])
    cc.escribir(RES / f"{PRE}_tabla_provisional.csv", ["signo", "veces", "clase_supuesta", "valor_provisional"], [[s, S.count(s), int(c[i]), M["U"][t[0][i]] or "(nulo)"] for i, s in enumerate(nombres)])
