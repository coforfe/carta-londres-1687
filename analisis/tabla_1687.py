"""Tabla cerrada de la carta de 1687, obtenida solo con el pasaje A (ff. 20v-22v). La usa la prueba 39.

Uso:  python3 -I analisis/tabla_1687.py .     (escribe resultados/tabla_1687_v1.csv y resultados/tabla_1687_v1_pasaje_a.txt)

FILAS salen de la prueba 38, con tres cambios hechos al releer el pasaje A: la fila de la «p» (ca, que, qui, co, cu, que el buscador no podía elegir), la de la «g» (ha, he, hi) y la de la «h» (ye, yo). Las vocales que no salen en el
pasaje A se completan por la fila. SUELTOS se han fijado leyendo el contexto en el pasaje A; los que no estaban claros se quedan sin valor. Si algo cambia después de la prueba 39, va en otra versión.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc

FILAS = {"b": "c", "c": "d", "d": "f", "f": "g", "g": "h", "h": "y", "h-": "l", "l": "r", "m": "n", "n": "p", "r": "s", "s": "t", "y": "m", "z": "v"}
ESPECIALES = {"pa": "ca", "pe": "que", "pi": "qui", "po": "co", "pu": "cu", **{f"c{v}-": v + "l" for v in "aeiou"}}
SUELTOS = {
    "a": "2 + b", "as": "65", "e": "f f- 59 b-", "i": "10-", "o": "14- r", "b": "D d", "c": "g", "d": "OT 5-", "f": "7- 8", "j": "31-", "l": "o", "m": "12-", "n": "q 13-", "p": "15-", "r": "17- 18 v",
    "s": "19 18- x", "t": "19- 20", "z": "30-", "an": "60-", "en": "61-", "in": "62-", "on": "69- 63-", "un": "64 64-", "es": "66 66-", "or": "99", "os": "68", "be": "70", "je": "56", "cha": "75", "cho": "78", "lle": "71",
    "algun": "67-", "francia": "122", "franceses": "123", "fuerza": "125", "marques": "200", "materia": "207", "todo": "252", "V.E.": "254", "rey": "A_", "": "65- o-"}
SUELTOS = {s: v for v, ss in SUELTOS.items() for s in ss.split()}
DUDOSOS = {"b-", "x", "d", "20", "8", "10-", "31-", "30-", "56", "78", "99", "66-", "v", "f", "59", "122", "123", "125", "200", "A_"}


def valor(s):
    """Valor del signo (sin punto), o None si no se sabe. '' es un signo sin valor propio."""
    if s in SUELTOS:
        return SUELTOS[s]
    if s in ESPECIALES:
        return ESPECIALES[s]
    m = re.fullmatch(r"([a-z])([aeiou])(-?)", s)
    return FILAS[m[1] + m[3]] + m[2] if m and m[1] + m[3] in FILAS else None


def clave_de(s):
    """La fila a la que pertenece un signo, o None si es suelto."""
    m = re.fullmatch(r"([a-z])([aeiou])(-?)", s)
    return m[1] + m[3] if m and valor(s) is not None else None


def leer(lineas):
    """Texto línea a línea; los signos sin valor salen entre < >."""
    out = {}
    for l, s in lineas:
        v = valor(s)
        out.setdefault(l, []).append(f"<{s}>" if v is None else v or "·")
    return "\n".join(f"{l}: {' '.join(u)}" for l, u in out.items()) + "\n"


if __name__ == "__main__":
    ROOT = Path(sys.argv[1])
    A = cc.pasaje_a(ROOT)
    c = [s for _, s in A]
    todos = sorted(set(c) | set(SUELTOS) | set(ESPECIALES) | {f[0] + v + f[1:] for f in FILAS for v in "aeiou"})
    cc.escribir(ROOT / "resultados" / "tabla_1687_v1.csv", ["signo", "valor", "de donde sale", "veces en el pasaje A"],
                [[s, valor(s) if valor(s) is None or valor(s) else "(nulo)", "sin valor todavía" if valor(s) is None else "fila" if clave_de(s) else "contexto, dudoso" if s in DUDOSOS else "contexto", c.count(s)] for s in todos])
    (ROOT / "resultados" / "tabla_1687_v1_pasaje_a.txt").write_text("# Pasaje A leído con la tabla cerrada. Signos sin valor entre < >; · es un signo nulo. La transcripción junta «13-» (n) con «19-» (t).\n" + leer(A), encoding="utf-8")
    print(len({s for s in c if valor(s) is not None}), "signos de", len(set(c)), "·", sum(valor(s) is not None for s in c), "lugares de", len(c))
