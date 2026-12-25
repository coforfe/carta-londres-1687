"""Revisión de la prueba 10, hecha después de ver su resultado: ¿aguanta con una comparación más justa?

Uso:  python3 -I analisis/prueba_cambio_sencillo_revision.py .

La prueba 10 cambiaba las sílabas a cualquier casilla, también a las que la carta no usa («xu», «qe»). Aquí solo se cambian entre las que aparecen. Además se separan dos cosas:
la frecuencia de cada sílaba y el orden en que se siguen.
"""
import sys
from pathlib import Path

codigo = (Path(sys.argv[1]) / "analisis" / "prueba_cambio_sencillo.py").read_text(encoding="utf-8").split('if sys.argv[2] == "calibrar":')[0]
exec(compile(codigo.replace("__file__", repr(str(Path(__file__).resolve()))), "prueba10", "exec"))

rng = np.random.default_rng(SEED)
S = [s for _, s in cc.pasaje_a(ROOT, "signo")]
x = np.array([CEL.get(s, -1) for s in S])
solo = np.bincount(x[x >= 0], minlength=NCEL)
u = np.flatnonzero(solo)
j = np.flatnonzero((x[:-1] >= 0) & (x[1:] >= 0))
pares, veces = np.unique(np.stack([x[j], x[j + 1]], 1), axis=0, return_counts=True)
igual = NOMBRES.index((1, 0, tc.VOC))


def medidas(cambio):
    T = TABLAS[:, cambio]
    f, o = L1[T[:, u]] @ solo[u], L2[T[:, pares[:, 0]], T[:, pares[:, 1]]] @ veces
    return [(f + o).max(), o.max(), (f + o)[igual], f[igual], o[igual]]


obs, azar = medidas(np.arange(NCEL)), []
for _ in range(999):
    g = np.arange(NCEL)
    g[u] = rng.permutation(u)
    azar.append(medidas(g))
azar = np.array(azar)
filas = [[n, round(float(o), 2), round(float(a.mean()), 2), (1 + int((a >= o - 1e-9).sum())) / 1000]
         for n, o, a in zip(["mejor tabla: frecuencia y orden", "mejor tabla: solo orden", "sílaba por sí misma: frecuencia y orden", "sílaba por sí misma: solo frecuencia",
                             "sílaba por sí misma: solo orden"], obs, azar.T)]
for f in filas:
    print(*f, sep=" | ")
cc.escribir(RES / f"{PRE}_revision.csv", ["medida", "nota", "media_al_azar", "p"], filas)
cuentas = [[c, *(int(solo[5 * i + k]) for k in range(5)), int(solo[5 * i:5 * i + 5].sum())] for i, c in enumerate(tc.CONS)]
cc.escribir(RES / f"{PRE}_silabas.csv", ["consonante", *tc.VOC, "total"], cuentas)
