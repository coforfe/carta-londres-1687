"""Prueba 26: ¿se pueden señalar los signos sin valor?

Uso:  python3 -I analisis/prueba_nulos.py . calibrar | comprobar

Un signo sin valor, metido al azar, rompe las repeticiones: al quitarlo deberían aparecer grupos repetidos nuevos. Para cada signo que sale cinco veces o más se cuentan los grupos de tres que se repiten al quitarlo, frente a
quitar el mismo número de signos en sitios al azar. En los controles se sabe cuáles son los nulos: con 60 textos se
elige la nota a partir de la cual se señala un signo, y con otros 60 se comprueba cuánto acierta.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json

import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280026
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_nulos"
PRECISION = 0.9


def notas(x, rng, veces):
    """Para cada signo frecuente, cuánto mejora la repetición al quitarlo (en desviaciones típicas)."""
    n = np.bincount(x)
    f, z = np.flatnonzero(n >= 5), []
    for s in f:
        real = cc.parejas_repetidas(x[x != s], 3)
        a = np.array([cc.parejas_repetidas(np.delete(x, rng.choice(len(x), n[s], replace=False)), 3) for _ in range(veces)])
        z.append((real - a.mean()) / max(a.std(), 1e-9))
    return f, np.array(z)


if sys.argv[2] == "calibrar":
    filas = []
    for i, mandos, x, verdad, rng in ba.como_la_carta(ROOT, SEED, 120):
        ver = ba.verdadera(x, verdad)
        f, z = notas(x, rng, 100)
        filas += [[i, "elegir" if i < 60 else "comprobar", mandos[4], int((x == s).sum()), int(ver[s] == ""), round(float(v), 4)] for s, v in zip(f, z)]
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["caso", "uso", "parte_de_nulos", "veces", "es_nulo", "mejora_al_quitarlo"], filas)

    def cuenta(uso, u):
        g = [f for f in filas if f[1] == uso]
        s = [f for f in g if f[5] >= u]
        return sum(f[4] for f in s) / max(1, len(s)), sum(f[4] for f in s) / sum(f[4] for f in g), len(s), len({f[0] for f in s})
    u = min(v for v in np.arange(1, 12, 0.1).round(1).tolist() if cuenta("elegir", v)[0] >= PRECISION)
    a, b = cuenta("elegir", u), cuenta("comprobar", u)
    for n, r in (("elegir", a), ("comprobar", b)):
        print(n, "| nota mínima", u, "| señalados que son nulos", round(r[0], 3), "| nulos que se señalan", round(r[1], 3), "| señalados", r[2], "en", r[3], "textos")
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 26, "medida_principal": "signos del pasaje A (base y raya, lector 1) cuya mejora al quitarlos llega a la nota mínima", "nota_minima": u,
        "controles": f"en 60 textos no usados para elegirla, el {100 * b[0]:.0f} % de los señalados son nulos y se señala el {100 * b[1]:.0f} % de los nulos",
        "P1": "al menos un signo llega a la nota mínima", "refuta": "que no llegue ninguno: o no hay nulos frecuentes, o no están puestos al azar",
        "lectura": "un signo señalado es candidato a no tener valor; no da ninguna lectura", "ya_visto": "prueba 17: entre 0,8 y 9,7 % de nulos; no se ha mirado qué pasa al quitar cada signo"})
else:
    u = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))["nota_minima"]
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres = sorted(set(S))
    f, z = notas(cc.a_enteros(S), np.random.default_rng(SEED), 1000)
    filas = [[nombres[f[k]], S.count(nombres[f[k]]), round(float(z[k]), 3), int(z[k] >= u)] for k in np.argsort(-z, kind="stable")]
    print("nota mínima", u, "| señalados:", sum(g[3] for g in filas), "de", len(filas))
    for g in filas[:10]:
        print(*g, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["signo", "veces", "mejora_al_quitarlo", "llega_a_la_nota_minima"], filas)
