"""Edición de los dos pasajes en cifra de la carta de 1687: transcripción corregida con las fotos, lectura literal y lectura normalizada.

Uso:  python3 -I analisis/edicion_1687.py .     (escribe resultados/edicion_1687.csv y resultados/tabla_1687_v2.csv)

Es edición, no prueba: se hizo después de la prueba 39, con los dos pasajes a la vista. La tabla v1 (tabla_1687.py) queda como se selló; aquí se amplía. Los archivos de los lectores no se tocan: las correcciones van en CORRIGE, con su motivo.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
import tabla_1687 as v1

# Signos que no estaban en la tabla v1 o que cambian. Segundo dato: qué seguridad tiene.
NUEVOS = {"22-": ("y", "segura"), "23": ("y", "segura"), "20-": ("u", "segura"), "p": ("m", "segura"), "55": ("ja", "probable"), "58": ("jo", "segura"), "59": ("ju", "segura"), "70": ("lla", "segura"), "8-": ("g", "probable"), "21-": ("x", "probable"),
          "g-": ("c", "probable"), "4-": ("c", "probable"), "2-": ("a", "probable"), "#": ("l", "dudosa"), "36-": ("", "dudosa"), "m-": ("", "dudosa"),
          "252": ("todo", "segura"), "254": ("V.E.", "segura"), "200": ("marqués", "segura"), "A_": ("Rey", "segura"), "B_": ("Reina", "probable"), "122": ("Francia", "probable"), "123": ("franceses", "probable"),
          "125": ("fuerza", "probable"), "206": ("ministro", "probable"), "207": ("materia", "probable"), "248": ("siempre", "probable"), "249": ("también", "probable"), "218": ("ocasión", "probable"), "85": ("general", "dudosa"), "94": ("Holanda", "dudosa"),
          "95": ("holandeses", "dudosa"), "112": ("correspondencia", "dudosa"), "212": ("negocio", "dudosa"), "210": (None, "sin leer"), "118": (None, "sin leer"), "99": (None, "sin leer"), "108": (None, "sin leer"), "215": (None, "sin leer"),
          "72-": (None, "sin leer"), "din": (None, "sin leer"), "zo-": (None, "sin leer"), "lo-": (None, "sin leer"), "h-": (None, "sin leer")}

FOTO_13 = "en la foto es un 13 con raya, distinto del 19 con raya"
CORRIGE = {("20v_06", 0): ("le", "en la foto es «le»"), ("20v_06", 12): ("18-", "cortado por el margen; se ve la raya"), ("21r_05", 8): ("10-", "en la foto es 10 con raya"), ("21r_10", 11): ("14-", "en la foto es 14 con raya"),
           ("21v_07", 11): (None, "tachado por el propio secretario, que escribe después «be»"), ("23r_05", 7): (None, "no está en la foto"), ("23r_09", 3): ("68", "en la foto es 68"), ("23v_04", 12): ("18-", "cortado por el margen"),
           ("23v_07", 10): ("2", "en la foto es 2"), ("23v_09", 1): ("g", "en la foto es «g»"),
           **{k: ("13-", FOTO_13) for k in [("21r_13", 8), ("21v_06", 8), ("21v_07", 6), ("21v_12", 0), ("21v_13", 4), ("21v_15", 8), ("21v_17", 6), ("22r_08", 3), ("22r_14", 9), ("22r_17", 2)]}}

# Ortografía y puntuación de hoy. [ ]: letras completadas o enmendadas; ‹ ›: palabra dudosa; ‹…›: sin leer.
NORMAL = """20v_01 A las ‹…›es que comprehen-
20v_02 de el papel adjunto, diré a V.E.
20v_03 que aunque todos los de un parti-
20v_04 do y otro se esfuerzan y
20v_05 aun aseguran que no habrá
20v_06 rebelión, he comenzado a sos-
20v_07 pecharla, porque ‹general›mente el pu[e]-
21r_01 blo es contrario, y aquí más
21r_02 que en otra parte ha sido el que
21r_03 siempre ha mandado, así en lo malo
21r_04 de degollar al Rey como en lo
21r_05 bueno de restituir a su hi-
21r_06 jo; y como el desamor es ‹general› en todo
21r_07 el reino, lo será también la sedición si
21r_08 sucede; y no sé si para las materias
21r_09 de religión hallará el Rey a su ejé-
21r_10 rcito como en las de la inobe-
21r_11 diencia y contrarias a la-
21r_12 s leyes. Mire V.E. qué podré yo
21r_13 teme[r], descontentos y no
21r_14 pagados mis acre[e]dores.
21r_15 Yo no sé si el Rey llega a temer es-
21r_16 to, así por su intrepidez co-
21r_17 mo porque fuera de las materias
21r_18 de ‹…› de la disposición de ar-
21r_19 mada y ejército, en las cuales na-
21v_01 die tiene mano, en las demás
21v_02 suele padecer influencias, po-
21v_03 rque no está tan versado
21v_04 en ellas; y como éste es un re-
21v_05 celo de mi discurso, no le po-
21v_06 ngo en los ‹…›s, conten[t]án-
21v_07 dome con apuntar el rece-
21v_08 lo de que estas contrarieda-
21v_09 des no den sobrada mano a lo-
21v_10 s franceses y sus parciales a inc-
21v_11 linar al Rey a hacer alguna ‹…› co-
21v_12 n Francia, pues la desunión con su rei-
21v_13 no es el fin de los franceses y de lo-
21v_14 s dos o tres primeros ministros,
21v_15 porque saben esto[s] que, uni-
21v_16 dos el Rey y reino, o no se harán
21v_17 ‹negocio›s o no serán mantenidos;
21v_18 y como lo justo y lo injus-
21v_19 to se hace aquí a fuerza de dinero, [es]
22r_01 menester que ‹…› a la difere-
22r_02 ncia que hay en esto entre nos-
22r_03 otros y los franceses. Y lo que más
22r_04 me admira es que, siendo la desu-
22r_05 nión el ‹…› de Francia, y el mayor ries-
22r_06 go de que se le junte este Rey con-
22r_07 tra ellos, sean los ‹holandeses› que má-
22r_08 s fomentan la irritación
22r_09 del pueblo. Y yo he comenza-
22r_10 do a tener algunas sospechas de
22r_11 la brevedad con que han hecho pa-
22r_12 rtir a ‹Holanda› al marqués de Albeville,
22r_13 y de la disimulación de o[t]ro
22r_14 caballero que ha ido con él, que no
22r_15 sea para pasar a Hanover;
22r_16 y sólo lo digo a V.E., porque nun-
22r_17 ca tengo por conveniente re-
22r_18 ferir sospechas que sólo tienen
22r_19 ‹…›os que ofrece la imagina-
22v_01 ción; pero procuraré tener má-
22v_02 s claridad para el correo
22v_03 que viene.
23r_01 Y con esta ocasión, lo que
23r_02 se va mejorando la incli-
23r_03 nación de esta Reina [h]acia nosot-
23r_04 ros; y yo quisiera que esto se a-
23r_05 tendiera, y que no perdiése-
23r_06 mos el medio del marqués Catane-
23r_07 o, que la domina y la maneja mu-
23r_08 y según su genio. Y como dos
23r_09 correos ha dije en un recuerdo
23r_10 que hice para la compañía del
23r_11 ‹…› su hijo, más ‹bien› ha de recibir
23v_01 el ‹Estado› de Milán, incomparable-
23v_02 mente, de la dirección de esta Reina
23v_03 que puede recibir de da[ñ]o en
23v_04 el peso de una compañía más.
23v_05 Y si la nuestra quisiese con
23v_06 esta ocasión trabar una ‹correspondencia› fami-
23v_07 liar de las cosas de aquí, con
23v_08 pretexto de la religión y d[e los]
23v_09 accidentes del preñado,
23v_10 sé que lo agradeciera, y que im-
23v_11 portara, porque no le falta
23v_12 alguna temilla sobre el modo de la
23v_13 Delfina."""


def reservado(root):
    patron, out = re.compile(r"^([a-z]{1,3}|\d{1,3}|\+|#|D|A_|B_|OT|XX)(-?)(\.?)(\??)$"), []
    for l in (Path(root) / "resultados" / "prueba_acuerdo_transcripcion_lector2.txt").read_text(encoding="utf-8").splitlines():
        if l[:3] in ("23r", "23v"):
            k, resto = l.split(":", 1)
            out += [(k.strip(), "".join(patron.match(t).groups()[:2])) for t in resto.split()]
    return sorted(out, key=lambda t: t[0])


def valor(s):
    if s in NUEVOS:
        return NUEVOS[s][0]
    return "qui/ci" if s == "pi" else "que/ce" if s == "pe" else v1.valor(s)


if __name__ == "__main__":
    ROOT = Path(sys.argv[1])
    L, orden = {}, []
    for l, s in cc.pasaje_a(ROOT) + reservado(ROOT):
        L.setdefault(l, []).append(s)
    normal = dict(f.split(" ", 1) for f in NORMAL.split("\n"))
    assert sorted(normal) == sorted(L)
    filas, cuenta, corregidos = [], {}, 0
    for l, signos in L.items():
        nuevo = [CORRIGE.get((l, i), (s,))[0] for i, s in enumerate(signos)]
        nuevo = [s for s in nuevo if s is not None]
        for s in nuevo:
            cuenta[s] = cuenta.get(s, 0) + 1
        filas.append([l, " ".join(nuevo), " ".join(f"‹{s}›" if valor(s) is None else valor(s) or "·" for s in nuevo), normal[l], "; ".join(f"signo {i + 1}: {signos[i]} → {c or 'fuera'}, {m}" for (k, i), (c, m) in CORRIGE.items() if k == l)])
    cc.escribir(ROOT / "resultados" / "edicion_1687.csv", ["línea", "signos", "lectura literal", "lectura normalizada", "correcciones de la transcripción"], filas)
    seg = lambda s: NUEVOS[s][1] if s in NUEVOS else "segura" if v1.clave_de(s) or s not in v1.DUDOSOS else "probable"
    cc.escribir(ROOT / "resultados" / "tabla_1687_v2.csv", ["signo", "valor", "seguridad", "veces"], [[s, "sin leer" if valor(s) is None else valor(s) or "(sin valor)", seg(s), cuenta[s]] for s in sorted(cuenta)])
    n = sum(cuenta.values())
    for g in ("segura", "probable", "dudosa", "sin leer"):
        k = [s for s in cuenta if seg(s) == g]
        print(g, len(k), "signos", sum(cuenta[s] for s in k), "lugares de", n)
