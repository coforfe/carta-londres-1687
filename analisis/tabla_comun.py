"""Piezas comunes de las pruebas 7 a 10: controles cuyos signos tienen aspecto de sílaba, número o letra, como en la carta.

No se ejecuta solo. Parte de los controles S2 de cifra_comun.py y da a cada signo una forma visible, según cómo esté hecha la tabla.
"""
import numpy as np

import cifra_comun as cc

CONS = "bcdfghjlmnpqrstvxyz"
VOC = "aeiou"


def es_silaba(s):
    return len(s) == 2 and s[0] in CONS and s[1] in VOC


def formas(rng, signos, verdad, tabla, filas=len(CONS)):
    """Da forma visible a los signos. Las sílabas verdaderas se escriben con sílabas; lo demás, con números y letras.

    tabla: 'suelta' (cada sílaba, al azar), 'ordenada' (consonantes por consonantes y vocales por vocales), 'corrida' (consonantes
    desplazadas en el alfabeto y vocales cambiadas) o 'igual'. filas: cuántas consonantes verdaderas se escriben con sílabas; el resto, con números."""
    valor = {}
    for s, u in zip(signos.tolist(), verdad):
        valor.setdefault(s, u)
    escritas = set(rng.permutation(list(CONS))[:filas].tolist())
    pc = dict(zip(CONS, rng.permutation(list(CONS)).tolist()))
    pv = dict(zip(VOC, rng.permutation(list(VOC)).tolist()))
    if tabla == "igual":
        pc, pv = dict(zip(CONS, CONS)), dict(zip(VOC, VOC))
    if tabla == "corrida":
        k = int(rng.integers(1, len(CONS)))
        pc = {c: CONS[(i + k) % len(CONS)] for i, c in enumerate(CONS)}
    celdas = [c + v for c in CONS for v in VOC]
    suelta = dict(zip(celdas, rng.permutation(celdas).tolist()))
    forma, usadas, otro = {}, set(), 2
    for s in sorted(valor):
        u, f = valor[s], None
        if es_silaba(u) and u[0] in escritas:
            f = suelta[u] if tabla == "suelta" else pc[u[0]] + pv[u[1]]
            if f in usadas:
                f = None
        if f is None:
            f, otro = str(otro), otro + 1
        usadas.add(f)
        forma[s] = f
    return [forma[s] for s in signos.tolist()]
