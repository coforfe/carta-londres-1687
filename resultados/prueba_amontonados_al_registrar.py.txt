"""Prueba 25: ¿se amontonan algunos signos en ciertas partes de la carta?

Uso:  python3 -I analisis/prueba_amontonados.py . calibrar | comprobar

Las letras y sílabas salen por todas partes; los nombres y las palabras de un asunto, solo donde se habla de él. Se parte el pasaje A en diez trozos iguales y se mira, en cada signo que sale cinco veces o más, si se reparte
peor que al azar. El total se compara con textos de control como la carta, que ya llevan el amontonamiento normal del castellano.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

SEED = 20280025
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_amontonados"
TROZOS = 10


def medir(x, rng, veces):
    """Exceso medio de amontonamiento, y p de cada signo frecuente."""
    m, tr = int(x.max()) + 1, np.arange(len(x)) * TROZOS // len(x)

    def reparto(y):
        return (np.bincount(y * TROZOS + tr, minlength=m * TROZOS).reshape(m, TROZOS) ** 2).sum(1)
    n = np.bincount(x, minlength=m)
    f = np.flatnonzero(n >= 5)
    real, azar = reparto(x)[f], np.array([reparto(rng.permutation(x))[f] for _ in range(veces)])
    z = (real - azar.mean(0)) / azar.std(0)
    return float(z.mean()), f, z, (1 + (azar >= real).sum(0)) / (veces + 1)


if sys.argv[2] == "calibrar":
    filas = []
    for i, mandos, x, _, rng in ba.como_la_carta(ROOT, SEED, 200):
        z, f, _, p = medir(x, rng, 199)
        filas.append([i, len(f), round(z, 4), int((p <= 0.01).sum())])
    Z = np.array([f[2] for f in filas])
    azar = [medir(rng.permutation(x), rng, 199)[0] for _, _, x, _, rng in ba.como_la_carta(ROOT, SEED + 500, 50)]
    print("controles: mediana, 1 % y 99 %:", np.quantile(Z, [0.5, 0.01, 0.99]).round(3), "| barajados, mediana:", round(float(np.median(azar)), 3), "| signos con p <= 0,01, mediana:", np.median([f[3] for f in filas]))
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["caso", "signos_frecuentes", "amontonamiento", "signos_amontonados"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 25, "medida_principal": "amontonamiento medio de los signos que salen 5 veces o más", "limites_normales": [round(float(v), 4) for v in np.quantile(Z, [0.01, 0.99])],
        "P1": "la carta está dentro de lo normal en 200 textos de control", "P2": "dos signos o menos se amontonan con p <= 0,01", "refuta": "P1: quedar fuera de los límites",
        "lectura": "los signos amontonados son candidatos a nombres o palabras, no lecturas", "ya_visto": "no se ha mirado cómo se reparten los signos por páginas"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres = sorted(set(S))
    z, f, zs, p = medir(cc.a_enteros(S), np.random.default_rng(SEED), 9999)
    print("amontonamiento medio:", round(z, 4), "| signos frecuentes:", len(f), "| con p <= 0,01:", int((p <= 0.01).sum()))
    o = np.argsort(p, kind="stable")
    filas = [["(media)", len(f), round(z, 4), ""], *([nombres[f[k]], S.count(nombres[f[k]]), round(float(zs[k]), 3), round(float(p[k]), 4)] for k in o)]
    for g in filas[1:9]:
        print(*g, sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["signo", "veces", "amontonamiento", "p"], filas)
