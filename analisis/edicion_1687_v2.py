"""Segunda edición de los dos pasajes en cifra de la carta de 1687: propone valor para los signos que quedaron sin leer.

Uso:  python3 -I analisis/edicion_1687_v2.py .     (escribe resultados/edicion_1687_v2.csv y resultados/tabla_1687_v3.csv)

Es edición, no prueba. Parte de edicion_1687.py, que no se toca. Categorías nuevas o cambiadas:
  probable   un contexto claro y, si es palabra, encaja en el orden alfabético de sus vecinas
  dudosa     cabe otra palabra
  (Corregido el mismo día: 23v.01 y 23v.10 tenían dos enmiendas sin marcar, «lo» por «le» y «en» por «im».)
  conjetura  propuesta solo por el sentido; no cuenta como lectura (en el texto va con interrogación)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cifra_comun as cc
import edicion_1687 as e1
import tabla_1687 as v1

# signo: (valor, seguridad, motivo)
CAMBIOS = {
    "215": ("novedad", "probable", "va seguido de «es» y detrás de «A las»; por orden cae entre 212 (negocio) y 218 (ocasión)"),
    "118": ("despacho", "dudosa", "«no le pongo en los …s»; por orden cae entre 112 (correspondencia) y 122 (Francia)"),
    "210": ("negociación", "dudosa", "«hacer alguna … con Francia»; por orden cae entre 207 (materia) y 212 (negocio)"),
    "h-": ("", "dudosa", "signo de relleno al final del pasaje, como los tres que cierran el pasaje A en 22v.03"),
    "99": ("guerra", "conjetura", "solo por el sentido; no sigue el orden alfabético (va detrás de 95, holandeses)"),
    "108": ("conde", "conjetura", "«la compañía del … su hijo»; por orden iría antes de 112 (correspondencia), pero cabe otro título o un nombre"),
    "lo-": ("bien", "conjetura", "solo por el sentido"),
    "zo-": ("Estado", "conjetura", "«el … de Milán»; solo por el sentido"),
    "din": ("fundamento", "conjetura", "«sólo tienen … los que ofrece la imaginación»; solo por el sentido"),
}
NORMAL = {
    "20v_01": "A las ‹novedad›es que comprehen-", "21r_18": "de ‹guerra?› de la disposición de ar-", "21v_06": "ngo en los ‹despacho›s, conten[t]án-",
    "21v_11": "linar al Rey a hacer alguna ‹negociación› co-", "22r_01": "menester ceder a la difere-", "22r_19": "‹fundamento?› los que ofrece la imagina-",
    "23r_11": "‹conde?› su hijo, más ‹bien?› ha de recibir", "23v_01": "el ‹Estado?› de Milán, incomparab[le]-", "23v_10": "sé que lo agradeciera, y que [im]-",
}


def valor(s):
    return CAMBIOS[s][0] if s in CAMBIOS else e1.valor(s)


def seguridad(s):
    if s in CAMBIOS:
        return CAMBIOS[s][1]
    if s in e1.NUEVOS:
        return e1.NUEVOS[s][1]
    return "segura" if v1.clave_de(s) or s not in v1.DUDOSOS else "probable"


if __name__ == "__main__":
    ROOT = Path(sys.argv[1])
    L = {}
    for l, s in cc.pasaje_a(ROOT) + e1.reservado(ROOT):
        L.setdefault(l, []).append(s)
    normal = {**dict(f.split(" ", 1) for f in e1.NORMAL.split("\n")), **NORMAL}
    assert sorted(normal) == sorted(L)
    filas, cuenta = [], {}
    for l, signos in L.items():
        nuevo = [e1.CORRIGE.get((l, i), (s,))[0] for i, s in enumerate(signos)]
        nuevo = [s for s in nuevo if s is not None]
        for s in nuevo:
            cuenta[s] = cuenta.get(s, 0) + 1
        literal = " ".join(f"‹{s}›" if valor(s) is None or seguridad(s) == "conjetura" else valor(s) or "·" for s in nuevo)
        filas.append([l, " ".join(nuevo), literal, normal[l]])
    cc.escribir(ROOT / "resultados" / "edicion_1687_v2.csv", ["línea", "signos", "lectura literal", "lectura normalizada"], filas)
    cc.escribir(ROOT / "resultados" / "tabla_1687_v3.csv", ["signo", "valor", "seguridad", "veces", "motivo del cambio"],
                [[s, "sin leer" if valor(s) is None else (valor(s) or "(sin valor)") + ("?" if seguridad(s) == "conjetura" else ""), seguridad(s), cuenta[s], CAMBIOS[s][2] if s in CAMBIOS else ""] for s in sorted(cuenta)])
    n = sum(cuenta.values())
    for g in ("segura", "probable", "dudosa", "conjetura", "sin leer"):
        k = [s for s in cuenta if seguridad(s) == g]
        print(g, len(k), "signos", sum(cuenta[s] for s in k), "lugares de", n)
