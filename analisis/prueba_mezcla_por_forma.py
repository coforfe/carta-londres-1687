"""Prueba 32: ¿qué mezcla de clases esconde cada forma de signo?

Uso:  python3 -I analisis/prueba_mezcla_por_forma.py . calibrar | comprobar

La prueba 28 miraba los signos uno a uno. Aquí se pregunta por grupos: de los signos escritos como sílaba, ¿qué parte vale por una sílaba? ¿Y de los números? Se corrige lo que dice el modelo de uso para que el grupo tenga
su propia proporción. En los controles, los grupos se forman al azar o con más sílabas en uno que en otro.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import cifra_comun as cc

import re

import pistas_uso as pu
from buscador_clases import clase

SEED = 20280032
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_mezcla_por_forma"
modelo, base = pu.ensenar(ROOT, SEED)


def mezcla(p):
    """Proporción de cada clase en un grupo de signos (algoritmo EM sobre las probabilidades del modelo)."""
    g = base.copy()
    for _ in range(200):
        q = p * (g / base)
        q /= q.sum(1, keepdims=True)
        g = (q.sum(0) + 4 * base) / (len(q) + 4)          # cuatro signos de peso hacia lo normal, para que no se vaya a los extremos
    return g


def comparar(rng, p, a, b, veces=999):
    """Parte de sílabas en a y en b, y p de que la diferencia sea tan grande repartiendo los signos al azar."""
    d = lambda u, v: mezcla(p[u])[1] - mezcla(p[v])[1]
    real, j = d(a, b), np.concatenate([a, b])
    azar = [abs(d(k[:len(a)], k[len(a):])) for k in (rng.permutation(j) for _ in range(veces))]
    return mezcla(p[a])[1], mezcla(p[b])[1], (1 + sum(z >= abs(real) - 1e-12 for z in azar)) / (veces + 1)


if sys.argv[2] == "calibrar":
    filas = []
    for nombre, pa in (("iguales", None), ("80 % y 40 % de sílabas", 0.8)):
        R = []
        for _, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500, 60):
            ver = ba.verdadera(x, verdad)
            f, r = pu.rasgos(x)
            c, p = np.array([clase(ver[s]) for s in f]), modelo.predict_proba(r)
            o = rng.permutation(len(f))
            if pa:                                       # los grupos se llenan con más o menos sílabas verdaderas
                si, no = [k for k in o if c[k] == 1], [k for k in o if c[k] != 1]
                a = np.array(si[:28] + no[:7])
                b = np.array(si[28:36] + no[7:19])
            else:
                a, b = o[:35], o[35:55]
            u, v, pv = comparar(rng, p, a, b, 199)
            R.append([abs(u - (c[a] == 1).mean()), abs(v - (c[b] == 1).mean()), pv <= 0.05])
        R = np.array(R, float)
        filas.append([nombre, len(R), *(round(float(v), 3) for v in R.mean(0))])
        print(*filas[-1], sep=" | ", flush=True)
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["grupos", "muestras", "error_medio_grupo_a", "error_medio_grupo_b", "veces_con_p_005"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 32, "medida_principal": "parte de sílabas entre los signos escritos como sílaba sin raya, frente a los números menores de 100 (signos que salen 3 veces o más)", "umbral": "p <= 0,05",
        "controles": "con un 80 % de sílabas en un grupo y un 40 % en el otro, la diferencia se detecta solo una de cada cuatro veces: un «no» dirá poco",
        "P1": "no quedará claro: p > 0,05", "refuta": "p <= 0,05", "secundaria": "la mezcla en los demás grupos, sin predicción",
        "ya_visto": "prueba 28, que ya daba una diferencia en la misma dirección: no es una predicción a ciegas"})
else:
    S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    nombres, x = sorted(set(S)), cc.a_enteros(S)
    f, r = pu.rasgos(x)
    p, rng = modelo.predict_proba(r), np.random.default_rng(SEED)
    es = lambda s: re.fullmatch(r"[a-z][aeiou]-?", s) is not None
    G = {"sílaba escrita sin raya": lambda s: es(s) and s[-1] != "-", "número menor de 100": lambda s: s[0].isdigit() and int(s.rstrip("-")) < 100, "sílaba escrita con raya": lambda s: es(s) and s[-1] == "-",
         "número menor de 100 sin raya": lambda s: s.isdigit() and int(s) < 100, "número menor de 100 con raya": lambda s: s[0].isdigit() and s[-1] == "-", "letra o símbolo": lambda s: not es(s) and not s[0].isdigit()}
    I = {g: np.array([k for k, s in enumerate(f) if t(nombres[s])]) for g, t in G.items()}
    filas = [[g, len(i), *(round(float(v), 3) for v in mezcla(p[i]))] for g, i in I.items()]
    u, v, pv = comparar(rng, p, I["sílaba escrita sin raya"], I["número menor de 100"])
    for g in filas:
        print(*g, sep=" | ")
    print("p de la diferencia:", pv)
    cc.escribir(RES / f"{PRE}.csv", ["grupo", "signos", *(f"parte_{c}" for c in pu.CLASES)], [*filas, ["(p de la diferencia entre los dos primeros)", "", pv, "", "", ""]])
