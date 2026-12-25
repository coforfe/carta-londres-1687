"""Prueba 15: ¿cómo se lee mejor la carta: sin rayas, con rayas, o con rayas y puntos?

Uso:  python3 -I analisis/prueba_forma_de_anotar.py . calibrar | comprobar

Si se juntan signos que son distintos, o se separan signos que son el mismo, el buscador encuentra peor castellano. En los controles se hace a propósito: se juntan parejas de signos, como si se olvidara la raya, y se parten
otros al azar, como si el punto fuera adorno. Se mira cuánto mejora cada forma respecto a sus signos barajados.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador as bu
import cifra_comun as cc

SEED = 20280015
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_forma_de_anotar"
MUESTRAS = 8
L, p1 = bu.modelo(cc.palabras(ROOT, 2))


def mejora(x, semilla):
    x = cc.a_enteros(list(x))
    y = np.random.default_rng(semilla).permutation(x)
    return float(bu.buscar(x, L, p1, semilla, 24)[0][0] - bu.buscar(y, L, p1, semilla + 50, 8)[0][0])


if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for i in range(MUESTRAS):
        rng = np.random.default_rng([SEED, i])
        x = cc.a_enteros(cc.control(rng, pal, "S2")[0].tolist())
        m = int(x.max()) + 1
        t = rng.permutation(m)[:m // 4 // 2 * 2].reshape(-1, 2)
        junto = x.copy()
        for a, b in t:
            junto[x == b] = a
        partido = x + m * ((rng.random(len(x)) < 0.4) & np.isin(x, rng.permutation(m)[:m // 3]))
        filas.append([i, *(round(mejora(v, SEED + 100 * i), 4) for v in (junto, x, partido))])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["caso", "signos_juntados", "signos_verdaderos", "signos_partidos"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 15, "medida_principal": "mejora respecto a barajado con cada forma de anotar el pasaje A",
        "controles": f"la forma verdadera gana a la de signos juntados en {sum(f[2] > f[1] for f in filas)} de {len(filas)} y a la de signos partidos en {sum(f[2] > f[3] for f in filas)} de {len(filas)}",
        "P1": "con raya mejora más que sin raya", "P2": "con raya mejora más que con raya y punto",
        "lectura": "una comparación solo cuenta como indicio si en los controles acierta al menos 7 de 8",
        "refuta": "que gane otra forma de anotar", "ya_visto": "pruebas 2 a 11, en especial la 4"})
else:
    filas = [[forma, len(set(S)), round(mejora(cc.a_enteros(S), SEED), 4)] for forma in ("base", "signo", "todo") for S in [[s for _, s in cc.pasaje_a(ROOT, forma)]]]
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["forma", "signos_distintos", "mejora"], filas)
