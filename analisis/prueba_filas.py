"""Prueba 38: ¿va por filas la tabla de la carta, como la de 1675?

Uso:  python3 -I analisis/prueba_filas.py . calibrar | comprobar

En la clave de 1675 cada cinco números seguidos son una consonante con sus cinco vocales (ra, re, ri, ro, ru). Aquí se supone lo mismo de tres maneras:
  a) las sílabas escritas van por filas y conservan la vocal: si «ba» vale «ma», «be» vale «me»; «ce» y «ce» con raya son filas distintas;
  b) igual, pero las vocales pueden estar cambiadas de orden, con la misma regla en todas las filas;
  c) los números menores de 100 van por filas de cinco, como en 1675: el que acaba en 0 o 5 lleva «a», el siguiente «e»…
El buscador mueve filas enteras y deja libres los demás signos. La mejor nota de 12 búsquedas se compara con la mejor de 12 con esos mismos signos barajados entre las filas. No se toca el pasaje reservado.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import buscador_amplio as ba
import buscador_filas as bf
import cifra_comun as cc

SEED = 20280038
ROOT, RES, PRE = Path(sys.argv[1]), Path(sys.argv[1]) / "resultados", "prueba_filas"
CASOS = {"a": ("sílabas escritas, misma vocal", False, 60), "b": ("sílabas escritas, vocales en otro orden", True, 100), "c": ("números menores de 100", False, 60)}
N, UMBRAL = 12, 0.10


def filas_de(signos, caso):
    """(signo, fila, vocal) según el nombre del signo."""
    nombres, out = {}, []
    for i, s in enumerate(signos):
        m = re.fullmatch(r"([a-z])([aeiou])(-?)", s) if caso != "c" else re.fullmatch(r"([1-9]\d)(-?)", s)
        if m:
            f, v = ((m[1], m[3]), "aeiou".index(m[2])) if caso != "c" else ((int(m[1]) // 5, m[2]), int(m[1]) % 5)
            out.append((i, nombres.setdefault(f, len(nombres)), v))
    return np.array(out)


def poner_filas(x, valores, forma, rng, orden):
    """En un control, da a sus signos el lugar que tienen en la carta: cada fila, una consonante al azar entre las que más vocales tienen de las que hacen falta."""
    libres, out = {}, []
    for s in rng.permutation(len(valores)):
        u = valores[s]
        if len(u) == 2 and u[0] in ba.CON and u[1] in ba.VOC:
            libres.setdefault(u[0], {}).setdefault(ba.VOC.index(u[1]), []).append(int(s))
    for f in sorted(range(forma[:, 1].max() + 1), key=lambda f: (-(forma[:, 1] == f).sum(), f)):
        quiere = forma[forma[:, 1] == f, 2]
        c = max((c for c in ([*sorted(libres)][i] for i in rng.permutation(len(libres)))), key=lambda c: sum(bool(libres[c].get(orden[v])) for v in quiere))
        for v in quiere:
            if libres[c].get(orden[v]):
                out.append((libres[c][orden[v]].pop(), f, v))
    return np.array(out)


def medir(x, rep, M, caso, semilla, rng, barajadas):
    """Mejor nota con las filas propuestas y mejores notas de cada tanda de 12 con los signos barajados."""
    reps = [rep] * N + [bf.barajar(rep, rng) for _ in range(N * barajadas)]
    nota, val, fil, pi = bf.buscar(x, M, [semilla + a for a in range(len(reps))], reps, CASOS[caso][1], CASOS[caso][2])
    o = np.argsort(-nota[:N], kind="stable")
    return nota[o], [nota[N * (b + 1):N * (b + 2)].max() for b in range(barajadas)], val[o], fil[o], pi[o]


if __name__ == "__main__":
    ENSAYO = sys.argv[2] == "calibrar"
    A = [s for _, s in cc.pasaje_a(ROOT)]
    ids, M, filas = sorted(set(A)), bf.preparar(cc.palabras(ROOT, 2)), []
    if ENSAYO:
        for caso in CASOS:
            forma, r = filas_de(ids, caso), []
            for i, _, x, verdad, rng in ba.como_la_carta(ROOT, SEED + 500, 12):
                valores = ba.verdadera(x, verdad)
                rep = poner_filas(x, valores, forma, rng, rng.permutation(5) if CASOS[caso][1] else np.arange(5))
                nota, falsas, val, _, _ = medir(x, rep, M, caso, SEED + 1000 * i, rng, 2)
                en = np.isin(x, rep[:, 0])
                bien = np.array([M["U"][val[0][s]] == valores[s] for s in x])
                r.append([en.mean(), nota[0] - falsas[0], falsas[1] - falsas[0], bien[en].mean(), bien[~en].mean()])
            r = np.array(r)
            filas.append([CASOS[caso][0], len(forma), len(r), *r[:, 0].mean().round(2)[None], round(float((r[:, 1] > UMBRAL).mean()), 2), round(float((r[:, 2] > UMBRAL).mean()), 2),
                          round(float(np.median(r[:, 1])), 3), round(float(r[:, 2].max()), 3), round(float(np.median(r[:, 3])), 2), round(float(np.median(r[:, 4])), 2)])
            print(*filas[-1], sep=" | ", flush=True)
        cc.escribir(RES / f"{PRE}_calibracion.csv", ["filas", "signos_en_filas", "controles", "parte_del_texto", "veces_que_se_ve", "falsas_alarmas", "ventaja_mediana", "ventaja_maxima_barajando", "acierto_en_filas", "acierto_en_los_demas"], filas)
        cc.guardar_prediccion(ROOT, PRE, __file__, {
            "prueba": 38, "medida_principal": "ventaja: mejor nota de 12 búsquedas con las filas menos la mejor de 12 con los signos barajados entre las filas; hay filas si pasa de 0,10",
            "P1": "las sílabas escritas van por filas, conservando la vocal o cambiándola (caso a o b con ventaja mayor de 0,10)",
            "P2": "los números menores de 100 no se ven en filas (caso c con 0,10 o menos)",
            "si_P1_se_cumple": "sale una tabla provisional; no es una lectura hasta que se cierre y se compruebe en el pasaje reservado, que esta prueba no abre",
            "ya_visto": "los nombres de los signos de la carta y cuántas veces sale cada uno; 20 controles de ensayo y los de la calibración. No se ha hecho ninguna búsqueda por filas en la carta"})
    else:
        x, tablas = cc.a_enteros(A), []
        for c, caso in enumerate(CASOS):
            rep, rng = filas_de(ids, caso), np.random.default_rng([SEED, c])
            nota, falsas, val, fil, pi = medir(x, rep, M, caso, SEED + 1000 * c, rng, 3)
            igual = float((val[0] == val[1])[x].mean())
            filas.append([CASOS[caso][0], len(rep), round(float(np.isin(x, rep[:, 0]).mean()), 2), round(float(nota[0]), 3), round(float(nota[1]), 3), round(float(max(falsas)), 3), round(float(nota[0] - max(falsas)), 3), round(igual, 2)])
            print(*filas[-1], sep=" | ", flush=True)
            tablas += [[caso, s, A.count(s), "fila" if i in rep[:, 0] else "suelto", M["U"][val[0][i]], M["U"][val[1][i]]] for i, s in enumerate(ids)]
        cc.escribir(RES / f"{PRE}.csv", ["filas", "signos_en_filas", "parte_del_texto", "mejor_nota", "segunda_nota", "mejor_barajando", "ventaja", "acuerdo_entre_las_dos_mejores"], filas)
        cc.escribir(RES / f"{PRE}_tablas_provisionales.csv", ["caso", "signo", "veces", "tipo", "mejor_tabla", "segunda_tabla"], tablas)
