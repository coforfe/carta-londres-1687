"""Prueba 4: ¿la raya y el punto cambian el signo o son adorno?

Uso:  python3 -I analisis/prueba_raya_punto.py . calibrar | comprobar

Si «ce» y «ce» con raya son signos distintos, las rayas caen en su sitio y ayudan a que se repitan las parejas de signos vecinos. Si son adorno, da igual
repartirlas de otra forma entre las veces que sale la misma base. Se reparten al azar 999 veces y se cuenta cuántas igualan lo observado.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import cifra_comun as cc

SEED = 20280004
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_raya_punto"
REPARTOS, MUESTRAS = 999, 200


def probar(rng, base, marca, repartos):
    """Devuelve (observado, media al repartir, p, signos cuya base sale con y sin marca)."""
    orden = np.argsort(base, kind="stable")
    cortes = np.flatnonzero(np.diff(base[orden])) + 1
    grupos = [g for g in np.split(orden, cortes) if 0 < marca[g].sum() < len(g)]
    obs = cc.parejas_repetidas(2 * base + marca, 2)
    azar = []
    for _ in range(repartos):
        m = marca.copy()
        for g in grupos:
            m[g] = rng.permutation(m[g])
        azar.append(cc.parejas_repetidas(2 * base + m, 2))
    azar = np.array(azar)
    return obs, float(azar.mean()), (1 + int((azar >= obs).sum())) / (repartos + 1), sum(map(len, grupos))


rng = np.random.default_rng(SEED)
if sys.argv[2] == "calibrar":
    pal, filas = cc.palabras(ROOT, 1), []
    for clase in ("S2", "S3"):
        for parte in (0.2, 0.4, 0.6):
            for sentido in (True, False):
                ps, mixtos = [], []
                for _ in range(MUESTRAS):
                    x = cc.control(rng, pal, clase)[0]
                    m = int(x.max()) + 1
                    tipos = rng.permutation(m)[:int(parte * m) // 2 * 2]
                    base, marca = x.copy(), np.zeros(len(x), dtype=np.int64)
                    if sentido:                                  # dos signos distintos comparten base; la raya los separa
                        for a, b in tipos.reshape(-1, 2):
                            marca[x == b] = 1
                            base[x == b] = a
                    else:                                        # la raya se pone sin significado
                        for a in tipos[:len(tipos) // 2]:
                            q = np.flatnonzero(x == a)
                            marca[q] = rng.random(len(q)) < rng.uniform(0.2, 0.8)
                    r = probar(rng, base, marca, 199)
                    ps.append(r[2])
                    mixtos.append(r[3])
                filas.append([clase, parte, "cambia el signo" if sentido else "adorno", MUESTRAS, round(float(np.mean(mixtos))), round(float(np.mean(np.array(ps) <= 0.01)), 3)])
                print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "parte_de_signos_emparejados", "la_raya", "muestras", "signos_en_bases_mixtas", "proporcion_p_0.01"], filas)
    cc.guardar_prediccion(ROOT, PRE, __file__, {
        "prueba": 4, "medida_principal": "parejas de vecinos repetidas con la raya en su sitio frente a 999 repartos dentro de cada base; umbral p <= 0,01",
        "P1": "la raya cambia el signo: p <= 0,01", "P2": "el punto es adorno: p > 0,01",
        "lectura": "un p > 0,01 solo se interpreta como adorno si con esa cantidad de signos en bases mixtas la calibración detecta el 80 % o más; si no, es «no se puede decidir»",
        "refuta": "P1, un p > 0,01 con potencia suficiente; P2, un p <= 0,01",
        "ya_visto": "que «ce» y «ce» con raya conviven en una misma línea, y que los lectores coinciden en la raya en el 99,8 %"})
else:
    filas = []
    base = cc.a_enteros([s for _, s in cc.pasaje_a(ROOT, "base")])
    signo = [s for _, s in cc.pasaje_a(ROOT, "signo")]
    todo = [s for _, s in cc.pasaje_a(ROOT, "todo")]
    raya = np.array([s.endswith("-") for s in signo]).astype(np.int64)
    punto = np.array([s.endswith(".") for s in todo]).astype(np.int64)
    for nombre, b, m in (("raya", base, raya), ("punto", cc.a_enteros(signo), punto)):
        r = probar(rng, b, m, REPARTOS)
        filas.append([nombre, len(b), int(m.sum()), r[3], r[0], round(r[1], 2), r[2]])
        print(*filas[-1], sep=" | ")
    cc.escribir(RES / f"{PRE}.csv", ["marca", "signos", "con_marca", "signos_en_bases_mixtas", "parejas_repetidas", "media_al_repartir", "p"], filas)
