"""Prueba 1: ¿coinciden tres lecturas independientes de la cifra?

Uso:
  python3 -I analisis/prueba_acuerdo_transcripcion.py . calibrar     # control con errores conocidos y predicción
  python3 -I analisis/prueba_acuerdo_transcripcion.py . comprobar    # compara las lecturas reales

Alinea los signos de cada línea (coste mínimo) y mide en cuántos coinciden dos lectores. Un signo que solo ve uno cuenta como
desacuerdo. «Signo» es la base con su raya; el punto se mide aparte.
"""
import csv
import itertools
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

SEED = 20280001
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
PRE = "prueba_acuerdo_transcripcion"
LECTORES = ("lector1", "lector2", "lector3")
UMBRAL = 0.90
FOLIOS = {"20v": 7, "21r": 19, "21v": 19, "22r": 19, "22v": 3, "23r": 11, "23v": 13}
SIGNO = re.compile(r"^([a-z]{1,3}|\d{1,3}|\+|#|D|A_|B_|OT|XX)(-?)(\.?)(\??)$")
MEDIDAS = {"base": lambda s: s[0], "raya": lambda s: s[1], "signo (base y raya)": lambda s: s[:2], "punto": lambda s: s[2]}


def leer(ruta):
    out = {}
    for l in ruta.read_text(encoding="utf-8").splitlines():
        if l.strip():
            clave, resto = l.split(":", 1)
            signos = []
            for t in resto.split():
                m = SIGNO.match(t)
                if not m:
                    sys.exit(f"{ruta.name}, {clave}: signo mal escrito «{t}»")
                signos.append(m.groups())
            out[clave.strip()] = signos
    esperadas = {f"{f}_{i:02d}" for f, n in FOLIOS.items() for i in range(1, n + 1)}
    if set(out) != esperadas:
        sys.exit(f"{ruta.name}: faltan o sobran líneas {sorted(set(out) ^ esperadas)}")
    return {k: out[k] for k in sorted(out)}


def alinear(a, b):
    """Pares (i, j) de menor coste; None si el signo falta en una lectura."""
    coste = lambda x, y: 0.0 if x[:2] == y[:2] else 0.5 if x[0] == y[0] else 1.0
    n, m, H = len(a), len(b), 0.8
    c = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if i or j:
                c[i][j] = min(c[i - 1][j - 1] + coste(a[i - 1], b[j - 1]) if i and j else 9e9,
                              c[i - 1][j] + H if i else 9e9, c[i][j - 1] + H if j else 9e9)
    pares, i, j = [], n, m
    while i or j:
        if i and j and abs(c[i][j] - c[i - 1][j - 1] - coste(a[i - 1], b[j - 1])) < 1e-9:
            i, j = i - 1, j - 1
            pares.append((i, j))
        elif i and abs(c[i][j] - c[i - 1][j] - H) < 1e-9:
            i -= 1
            pares.append((i, None))
        else:
            j -= 1
            pares.append((None, j))
    return pares[::-1]


def comparar(ra, rb):
    pares = []
    for k in ra:
        pares += [(k, i, j, ra[k][i] if i is not None else None, rb[k][j] if j is not None else None) for i, j in alinear(ra[k], rb[k])]
    ambos = [(p[3], p[4]) for p in pares if p[3] and p[4]]
    return pares, {m: sum(f(x) == f(y) for x, y in ambos) / len(pares) for m, f in MEDIDAS.items()}


def escribir(nombre, cab, filas):
    with open(RES / nombre, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)


if sys.argv[2] == "calibrar":
    rng = random.Random(SEED)
    bases = [c + v for c in "bcdfghlmnpqrstyz" for v in "aeiou"] + [str(n) for n in range(2, 100)]
    filas = []
    for error in (0.0, 0.05, 0.10, 0.20):
        real, leida, buenos, total = {}, {}, 0, 0
        for f, n in FOLIOS.items():
            for i in range(1, n + 1):
                k = f"{f}_{i:02d}"
                real[k] = [(rng.choice(bases), rng.choice(("", "", "-")), rng.choice(("", ".")), "") for _ in range(13)]
                leida[k] = []
                for s in real[k]:
                    total += 1
                    u = rng.random()
                    if u < error * 0.8:
                        leida[k].append((rng.choice([b for b in bases if b != s[0]]), s[1], s[2], ""))
                    elif u < error:
                        pass
                    else:
                        leida[k].append(s)
                        buenos += 1
        medido = comparar(real, leida)[1]["signo (base y raya)"]
        filas.append([error, round(buenos / total, 4), round(medido, 4)])
        print(f"errores {error:.0%}: acuerdo verdadero {buenos / total:.1%}, medido {medido:.1%}")
    RES.mkdir(exist_ok=True)
    escribir(f"{PRE}_calibracion.csv", ["errores", "acuerdo_verdadero", "acuerdo_medido"], filas)
    json.dump({
        "prueba": 1, "medida_principal": "signo (base y raya), lector 1 con lector 2", "umbral_para_seguir": UMBRAL,
        "P1": "lector 1 y lector 2 (mismo modelo, orden inverso) coinciden en el signo entre el 94 y el 99 %",
        "P2": "el punto coincide menos que el signo",
        "P3": "lector 3 (otro modelo) coincide con cada uno en el 85 % o más, y menos que ellos entre sí",
        "P4": "donde ni lector 1 ni lector 2 dudan, coinciden en el signo en el 97 % o más",
        "P5": "los desacuerdos de base mas frecuentes seran entre numeros (4 y 9, 3, 5, 7 y 9), no entre silabas",
        "ya_visto": "quien fija la prediccion habia mirado todas las paginas y contado unos 1.162 signos en 91 lineas",
    }, open(RES / f"{PRE}_prediccion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8"), encoding="utf-8")
else:
    R = {l: leer(RES / f"{PRE}_{l}.txt") for l in LECTORES}
    filas, conf, difs = [], Counter(), []
    for l in LECTORES:
        print(l, sum(map(len, R[l].values())), "signos;", sum(s[3] == "?" for v in R[l].values() for s in v), "con duda")
    rng = random.Random(SEED)
    for a, b in itertools.combinations(LECTORES, 2):
        pares, ac = comparar(R[a], R[b])
        ambos = [(x, y) for *_, x, y in pares if x and y]
        seguros = [(x, y) for x, y in ambos if not x[3] and not y[3]]
        dudosos = [(x, y) for x, y in ambos if x[3] or y[3]]
        xs, ys = [x for x, _ in ambos], [y for _, y in ambos]
        rng.shuffle(ys)
        azar = {m: sum(f(x) == f(y) for x, y in zip(xs, ys)) / len(ambos) for m, f in MEDIDAS.items()}
        for m in MEDIDAS:
            filas.append([a, b, m, len(pares), len(pares) - len(ambos), round(ac[m], 4), round(azar[m], 4)])
        ig = lambda P: (sum(x[:2] == y[:2] for x, y in P), len(P))
        filas.append([a, b, "signo, sin duda de ninguno", ig(seguros)[1], 0, round(ig(seguros)[0] / max(1, ig(seguros)[1]), 4), ""])
        filas.append([a, b, "signo, con duda de alguno", ig(dudosos)[1], 0, round(ig(dudosos)[0] / max(1, ig(dudosos)[1]), 4), ""])
        for k, i, j, x, y in pares:
            tx, ty = ("".join(s[:2]) if s else "(falta)" for s in (x, y))
            if tx != ty:
                difs.append([a, b, k, "" if i is None else i + 1, "" if j is None else j + 1, tx, ty])
                conf[(a, b, *sorted((tx, ty)))] += 1
    escribir(f"{PRE}.csv", ["lector_a", "lector_b", "medida", "signos", "solo_en_uno", "acuerdo", "azar"], filas)
    escribir(f"{PRE}_diferencias.csv", ["lector_a", "lector_b", "linea", "orden_a", "orden_b", "a", "b"], difs)
    escribir(f"{PRE}_confusiones.csv", ["lector_a", "lector_b", "signo1", "signo2", "veces"],
             [[*k, v] for k, v in sorted(conf.items(), key=lambda t: (t[0][:2], -t[1], t[0]))])
    for f in filas:
        print(*f, sep=" | ")
