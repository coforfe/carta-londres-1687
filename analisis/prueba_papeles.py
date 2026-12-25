"""Prueba 8: ¿hacen papeles distintos las sílabas, los números y las letras sueltas?

Uso:  python3 -I analisis/prueba_papeles.py . calibrar | comprobar

Si cada familia de signos sirve para algo distinto (sílabas para sílabas, números para palabras o letras), en el texto se siguen unas a otras con un orden propio. Se mide ese orden y se
compara con repartir las familias entre los signos al azar, respetando cuántos signos y de qué frecuencia tiene cada una.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc
import tabla_comun as tc

SEED = 20280008
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_papeles"
FAMILIAS = ["sílaba", "número", "letra o figura"]


def familia(s):
    s = s.rstrip("-.")
    return 1 if s.isdigit() else 0 if len(s) > 1 and s.isalpha() and s.islower() else 2


def orden(f):
    T = np.zeros((3, 3))
    np.add.at(T, (f[:-1], f[1:]), 1)
    E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum()
    return float(((T - E) ** 2 / np.maximum(E, 1e-9)).sum()), T, E


def probar(rng, x, fam, repartos):
    """x: signos como enteros; fam: familia de cada signo. Se baraja dentro de grupos de cuatro signos de frecuencia parecida."""
    c = np.bincount(x, minlength=len(fam))
    rango = np.lexsort((rng.random(len(fam)), -c))
    obs, T, E = orden(fam[x])
    azar = []
    for _ in range(repartos):
        g = fam.copy()
        for i in range(0, len(rango), 4):
            b = rango[i:i + 4]
            g[b] = rng.permutation(g[b])
        azar.append(orden(g[x])[0])
    azar = np.array(azar)
    return obs, float(azar.mean()), (1 + int((azar >= obs).sum())) / (repartos + 1), T, E


rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for papel in ("propio", "al azar"):
        ps = []
        for _ in range(200):
            x, verdad = cc.control(rng, pal, "S2")
            m = int(x.max()) + 1
            fam = np.full(m, 2)
            for s, u in zip(x.tolist(), verdad):
                fam[s] = 0 if len(u) == 2 and u[0] != "=" else 1 if u[0] in "=*" else 2
            if papel == "al azar":
                fam = rng.permutation(fam)
            ps.append(probar(rng, x, fam, 199)[2])
        filas.append([papel, 200, round(float((np.array(ps) <= 0.01).mean()), 3)])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["papel_de_las_familias", "muestras", "proporcion_p_0.01"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 8, "medida_principal": "orden entre familias seguidas en el pasaje A (base y raya) frente a 999 repartos; umbral p <= 0,01",
        "P1": "las familias hacen papeles distintos: p <= 0,01", "refuta": "p > 0,01, si los controles lo detectan el 80 % o más",
        "ya_visto": "las pruebas 2 a 6 y la lista de grupos repetidos; no se ha contado qué familia sigue a cuál"})
else:
    P = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres = sorted(set(P))
    fam = np.array([familia(s) for s in nombres])
    x = cc.a_enteros(P)
    obs, media, p, T, E = probar(rng, x, fam, 999)
    print(obs, media, p)
    cc.escribir(RES / f"{PRE}.csv", ["signos", "orden", "media_al_repartir", "p"], [[len(x), round(obs, 3), round(media, 3), p]])
    filas = [[FAMILIAS[i], int((fam == i).sum()), int((fam[x] == i).sum()), *(f"{int(T[i, j])} ({E[i, j]:.0f})" for j in range(3))] for i in range(3)]
    for f in filas:
        print(*f, sep=" | ")
    cc.escribir(RES / f"{PRE}_tabla.csv", ["familia", "signos_distintos", "veces", *(f"seguida_de_{f}_(esperadas)" for f in FAMILIAS)], filas)
