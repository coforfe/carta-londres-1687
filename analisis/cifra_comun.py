"""Piezas comunes de las pruebas 2 a 6: lectura del pasaje A y cartas de control inventadas.

No se ejecuta solo. Aquí «cifrar» es escribir un trozo del Quijote con una tabla de signos inventada, al modo de las embajadas del
siglo XVII, para saber qué aspecto tendría la carta si su tabla fuera de una clase u otra.

El pasaje B+C (ff. 23r y 23v) está reservado para comprobar claves: pasaje_a() no lo devuelve nunca.
"""
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

N_A = 865                       # signos del pasaje A, contados en la prueba 1
FOLIOS_A = ("20v", "21r", "21v", "22r", "22v")
ERROR = 0.015                   # signos mal leídos que se añaden a los controles, según el desacuerdo de la prueba 1
QUIJOTE = "datos/referencia/pg2000_es_quijote.txt"
SHA_QUIJOTE = "8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321"
CLASES = {"L1": "una letra, un signo", "L2": "letras, con varios signos por letra", "S1": "sílabas y letras, un signo cada una",
          "S2": "sílabas, letras repetidas, palabras y nulos", "S3": "como S2, con varios signos también por sílaba"}


def pasaje_a(root, forma="signo", lector="lector1"):
    """Lista de (línea, signo). forma: base | signo (base y raya) | todo (base, raya y punto)."""
    patron = re.compile(r"^([a-z]{1,3}|\d{1,3}|\+|#|D|A_|B_|OT|XX)(-?)(\.?)(\??)$")
    corte = {"base": 1, "signo": 2, "todo": 3}[forma]
    out = []
    for l in (Path(root) / "resultados" / f"prueba_acuerdo_transcripcion_{lector}.txt").read_text(encoding="utf-8").splitlines():
        if l[:3] in FOLIOS_A:
            k, resto = l.split(":", 1)
            out += [(k.strip(), "".join(patron.match(t).groups()[:corte])) for t in resto.split()]
    return sorted(out, key=lambda t: (FOLIOS_A.index(t[0][:3]), t[0]))    # orden estable: conserva el de la línea


def palabras(root, parte):
    """Palabras del Quijote sin tildes ni signos. parte 1: controles; parte 2: modelos de lengua. No se mezclan."""
    crudo = (Path(root) / QUIJOTE).read_bytes()
    if hashlib.sha256(crudo).hexdigest() != SHA_QUIJOTE:
        raise SystemExit("El texto de control no es el anotado en datos/PROCEDENCIA.md")
    lineas = crudo.decode("utf-8-sig").splitlines()
    fin = next(i for i, l in enumerate(lineas) if l.startswith("*** END OF THE PROJECT"))
    t = "\n".join(lineas[2858:18043] if parte == 1 else lineas[18043:fin]).lower()
    return re.findall(r"[a-z]+", "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)))


def en_unidades(letras):
    """Consonante y vocal juntas; lo demás, letra a letra."""
    return re.findall(r"[bcdfghjklmnpqrstvxyz][aeiou]|[a-z]", letras)


def control(rng, pal, clase, n=N_A, error=ERROR):
    """Un trozo de texto escrito con una tabla nueva. Devuelve (signos como enteros, unidad verdadera de cada uno)."""
    i = int(rng.integers(0, len(pal) - 6 * n))
    trozo = pal[i:i + 5 * n]
    if clase in ("L1", "L2"):
        verdad = list("".join(trozo))[:n]
        nulos = 0.0
    elif clase == "S1":
        verdad = en_unidades("".join(trozo))[:n]
        nulos = 0.0
    else:
        frecuentes = [p for p, _ in sorted(Counter(p for p in pal if len(p) > 1).items(), key=lambda t: (-t[1], t[0]))]
        lista = set(frecuentes[:int(rng.integers(20, 201))])
        verdad, resto = [], ""
        for p in trozo:
            if p in lista:
                verdad += en_unidades(resto) + ["=" + p]
                resto = ""
            else:
                resto += p
        nulos = float(rng.uniform(0, 0.06))
    if nulos:
        con = []
        for u in verdad:
            if rng.random() < nulos:
                con.append("*")
            con.append(u)
        verdad = con
    verdad = verdad[:n]
    total = int(rng.integers(50, 151))
    cuenta = Counter(verdad)
    variantes = {}
    for u in sorted(cuenta):
        if clase == "L2":
            k = max(1, round(total * cuenta[u] / n))
        elif u == "*":
            k = 4
        elif clase in ("S2", "S3") and len(u) == 1:
            k = int(rng.integers(1, 5)) if u in "aeiosnrl" else int(rng.integers(1, 3))
        elif clase == "S3" and len(u) == 2:
            k = int(rng.integers(1, 4))
        else:
            k = 1
        variantes[u] = k
    base, m = {}, 0
    for u in sorted(variantes):
        base[u] = m
        m += variantes[u]
    signos = np.array([base[u] + int(rng.integers(variantes[u])) for u in verdad])
    mal = rng.random(n) < error
    signos[mal] = rng.integers(0, m, mal.sum())
    return signos, verdad


def a_enteros(signos):
    ids = {s: i for i, s in enumerate(sorted(set(signos)))}
    return np.array([ids[s] for s in signos])


def parejas_repetidas(x, n):
    """Cuántas parejas de lugares tienen el mismo grupo de n signos seguidos."""
    m = int(x.max()) + 1
    clave = np.zeros(len(x) - n + 1, dtype=np.int64)
    for i in range(n):
        clave = clave * m + x[i:len(x) - n + 1 + i]
    c = np.unique(clave, return_counts=True)[1]
    return int((c * (c - 1) // 2).sum())


def escribir(ruta, cab, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)


def guardar_prediccion(root, pre, script, contenido):
    """Escribe la predicción y la copia de los scripts, una sola vez: después de sellar no se reescribe."""
    res = Path(root) / "resultados"
    if (res / f"{pre}_prediccion.json").exists():
        return
    contenido["sha256_cifra_comun"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (res / f"{pre}_prediccion.json").write_text(json.dumps(contenido, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (res / f"{pre}_al_registrar.py.txt").write_text(Path(script).read_text(encoding="utf-8"), encoding="utf-8")
