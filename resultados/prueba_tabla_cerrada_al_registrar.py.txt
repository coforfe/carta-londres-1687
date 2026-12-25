"""Prueba 39: ¿funciona la tabla cerrada en el pasaje reservado (ff. 23r-23v), que no se usó para hacerla?

Uso:  python3 -I analisis/prueba_tabla_cerrada.py . calibrar | comprobar

La nota de un pasaje es cuánto más probable es en castellano cada valor detrás de los anteriores que suelto, de media por signo con valor (así no cuentan las frecuencias, que una tabla falsa también imita). Se compara con 999 tablas barajadas (las filas cambian de consonante entre sí, y los sueltos de valor entre sí). La medida
principal es la parte de esa ventaja que se conserva al pasar al pasaje reservado: 1 si la tabla funciona igual que en el A, cerca de 0 si solo se había ajustado a él. «comprobar» abre el pasaje reservado, una sola vez.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from numba import njit

import buscador_amplio as ba
import buscador_filas as bf
import cifra_comun as cc
import tabla_1687 as tabla
from prueba_clave_1675 import INI, modelo
from prueba_filas import filas_de, poner_filas

SEED = 20280039
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_tabla_cerrada"
N_B, SUELO, UMBRAL = 298, -5.0, 0.6


@njit
def nota(x, val, T, lon, cod, INI, suelo):
    a, n = 0.0, 0
    for i in range(len(x)):
        u = val[x[i]]
        if u < 0:
            continue
        k, l, j = 0, 0, i - 1
        while l < 3 and j >= 0 and val[x[j]] >= 0:
            v = val[x[j]]
            k += cod[v] * 26**l
            l += lon[v]
            j -= 1
        l = min(l, 3)
        a += max(T[INI[l] + k % 26**l, u] - T[0, u], suelo)
        n += 1
    return a / max(n, 1)


def conserva(xa, xb, val, fila, tabla_de, M, rng, veces=999):
    """val: valor de cada signo (-1 si no se sabe). fila[s]: (fila, vocal) o (-1, 0). tabla_de[f]: los cinco valores de la fila f."""
    f = lambda x, v: nota(x, v, M["T"], M["lon"], M["cod"], INI, SUELO)
    en, sueltos = np.flatnonzero(fila[:, 0] >= 0), np.flatnonzero((fila[:, 0] < 0) & (val >= 0))
    falsas = np.zeros((veces, 2))
    for r in range(veces):
        v, p = val.copy(), rng.permutation(len(tabla_de))
        v[en] = tabla_de[p[fila[en, 0]], fila[en, 1]]
        v[sueltos] = val[rng.permutation(sueltos)]
        falsas[r] = f(xa, v), f(xb, v)
    a, b = f(xa, val), f(xb, val)
    return (b - falsas[:, 1].mean()) / (a - falsas[:, 0].mean()), (1 + int((falsas[:, 1] >= b).sum())) / (veces + 1), a, b, falsas.mean(0)


def reservado():
    """Los signos del pasaje reservado, con las mismas reglas que pasaje_a (base y raya). Solo lo llama «comprobar»."""
    patron, out = re.compile(r"^([a-z]{1,3}|\d{1,3}|\+|#|D|A_|B_|OT|XX)(-?)(\.?)(\??)$"), []
    for l in (RES / "prueba_acuerdo_transcripcion_lector2.txt").read_text(encoding="utf-8").splitlines():
        if l[:3] in ("23r", "23v"):
            k, resto = l.split(":", 1)
            out += [(k.strip(), "".join(patron.match(t).groups()[:2])) for t in resto.split()]
    return sorted(out, key=lambda t: t[0])


if __name__ == "__main__":
    A, pal = cc.pasaje_a(ROOT), cc.palabras(ROOT, 2)
    if sys.argv[2] == "calibrar":
        M, B, forma, filas = modelo(pal), bf.preparar(pal), filas_de(sorted({s for _, s in A}), "a"), []
        M = {**M, **{k: v for k, v in modelo(pal, set(B["U"])).items()}}
        num = np.array([M["num"][u] for u in B["U"]])
        for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED, 20, cc.N_A + N_B):
            xa, xb, m = x[:cc.N_A], x[cc.N_A:], int(x.max()) + 1
            esta = np.isin(np.arange(m), xa)
            ya = np.full(m, -1)
            ya[esta] = np.arange(esta.sum())
            rep = poner_filas(x, ba.verdadera(x, verdad), forma, rng, np.arange(5))
            rep = rep[esta[rep[:, 0]]]
            for clase, r in (("tabla con las filas buenas", rep), ("tabla ajustada con filas falsas", bf.barajar(rep, rng))):
                q = r.copy()
                q[:, 0] = ya[r[:, 0]]
                _, val, fil, _ = [z[int(np.argmax(o[0]))] for o in [bf.buscar(ya[xa], B, [SEED + 100 * i + a for a in range(12)], [q] * 12)] for z in o]
                v, fila = np.full(m, -1), np.full((m, 2), [-1, 0])
                v[esta] = num[val]
                fila[r[:, 0]] = r[:, 1:]
                g, p, *_ = conserva(xa, xb, v, fila, num[B["RV"][fil]], M, rng, 199)
                filas.append([clase, i, round(g, 3), p])
        for clase in sorted({f[0] for f in filas}):
            g = np.array([f[2] for f in filas if f[0] == clase])
            print(clase, "| conserva: mediana", round(float(np.median(g)), 2), "mínimo", g.min(), "máximo", g.max(), "| pasan de", UMBRAL, ":", round(float((g > UMBRAL).mean()), 2))
        cc.escribir(RES / f"{PRE}_calibracion.csv", ["clase", "control", "parte_que_conserva", "p"], filas)
        huella = lambda n: hashlib.sha256((ROOT / n).read_bytes()).hexdigest()
        cc.guardar_prediccion(ROOT, PRE, __file__, {
            "prueba": 39, "medida_principal": "parte de la ventaja sobre 999 tablas barajadas que se conserva al pasar del pasaje A al reservado; la tabla funciona si pasa de 0,6 y p <= 0,01",
            "P1": "la tabla funciona en el pasaje reservado", "P2": "tienen valor en la tabla el 85 % o más de los signos del pasaje reservado",
            "si_P1_falla": "la tabla se retira y lo leído en el pasaje A no se presenta como lectura",
            "tabla_cerrada": "analisis/tabla_1687.py", "sha256_tabla_1687_py": huella("analisis/tabla_1687.py"), "sha256_tabla_1687_v1_csv": huella("resultados/tabla_1687_v1.csv"),
            "aviso": "la transcripción del pasaje reservado no se corrige antes; puede juntar signos parecidos, como 13 y 19 con raya",
            "ya_visto": "todo el pasaje A; del reservado, que tiene 24 líneas y 298 signos y qué trata el texto en claro que lo rodea. Lo transcribió un lector independiente en la prueba 1"})
    else:
        hecho = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))["sha256_tabla_1687_py"]
        if hecho != hashlib.sha256((ROOT / "analisis/tabla_1687.py").read_bytes()).hexdigest():
            sys.exit("La tabla no es la sellada")
        R = reservado()
        a, b = [s for _, s in A], [s for _, s in R]
        ids = sorted(set(a) | set(b))
        V = [tabla.valor(s) for s in ids]
        M = modelo(pal, {v for v in V if v and v != "V.E."})
        val = np.array([-1 if v is None or v == "V.E." else M["num"][v] for v in V])
        nombres = [*tabla.FILAS, "p", "c-"]
        linea = lambda f: [M["num"].get(tabla.valor(f[0] + v + f[1:]), -1) for v in "aeiou"]
        T5 = np.array([linea(f) for f in nombres])
        fila = np.array([(nombres.index(tabla.clave_de(s)), "aeiou".index(s[1])) if tabla.clave_de(s) else (-1, 0) for s in ids])
        ia, ib = np.array([ids.index(s) for s in a]), np.array([ids.index(s) for s in b])
        g, p, na, nb, fa = conserva(ia, ib, val, fila, T5, M, np.random.default_rng([SEED, 1]))
        con = [tabla.valor(s) is not None for s in b]
        filas = [["parte de la ventaja que se conserva", round(g, 3)], ["p en el pasaje reservado", p], ["nota pasaje A", round(na, 3)], ["barajando, pasaje A", round(fa[0], 3)], ["nota pasaje reservado", round(nb, 3)], ["barajando, pasaje reservado", round(fa[1], 3)],
                 ["signos del pasaje reservado", len(b)], ["con valor en la tabla", sum(con)], ["parte con valor", round(sum(con) / len(b), 3)]]
        cc.escribir(RES / f"{PRE}.csv", ["medida", "valor"], filas)
        (RES / f"{PRE}_pasaje_reservado.txt").write_text("# Pasaje reservado leído con la tabla cerrada antes de abrirlo. Signos sin valor entre < >; · es un signo nulo. Transcripción sin corregir.\n" + tabla.leer(R), encoding="utf-8")
        for f in filas:
            print(*f, sep=" | ")
