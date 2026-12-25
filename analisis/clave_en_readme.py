"""Escribe el apartado «La clave y el sistema» de los dos README a partir de resultados/tabla_1687_v3.csv, para que no haya copias a mano.

Uso:  python3 -I analisis/clave_en_readme.py .            (reescribe lo que hay entre las marcas <!-- clave --> de cada README)
      python3 -I analisis/clave_en_readme.py . figura     (además rehace las figuras docs/img/pruebas/039_clave_*.jpg; necesita los recortes)
"""
import csv, re, sys
from collections import defaultdict
from pathlib import Path

R = Path(sys.argv[1])
T = list(csv.DictReader(open(R / "resultados/tabla_1687_v3.csv", encoding="utf-8")))
FILAS = [("b", "c"), ("c", "d"), ("d", "f"), ("f", "g"), ("g", "h"), ("h", "y"), ("h-", "l"), ("l", "r"), ("m", "n"), ("n", "p"), ("p", None), ("r", "s"), ("s", "t"), ("y", "m"), ("z", "v")]
celda, resto = {}, []
for r in T:
    m = re.fullmatch(r"([a-z])([aeiou])(-?)", r["signo"])
    fila = m and m[1] + m[3]
    if m and fila in dict(FILAS):
        celda[fila, m[2]] = r["valor"]
        c = dict(FILAS)[fila]
        assert c is None or r["valor"] == c + m[2], r          # todas las sílabas siguen su fila
    elif not (fila == "c-"):
        resto.append(r)
    else:
        assert r["valor"] == m[2] + "l", r

def ver(s):            # la raya se escribe como tal; las mayúsculas subrayadas, con <ins>
    s = re.sub(r"^([AB])_$", r"<ins>\1</ins>", s).replace("#", "\\#").replace("+", "\\+")
    return re.sub(r"^(.+)-$", r"<s>\1</s>", s)
def marca(r):
    v = r["valor"].rstrip("?")
    return f"‹{v}?›" if r["seguridad"] == "conjetura" else f"‹{v}›" if r["seguridad"] == "dudosa" else v

letras, grupos, palabras, nulos, sin = defaultdict(list), [], [], [], []
for r in resto:
    v = r["valor"]
    if v == "sin leer": sin.append(r)
    elif v == "(sin valor)": nulos.append(r)
    elif len(v) == 1: letras[v].append(r)
    elif re.fullmatch(r"\d\d-?", r["signo"]) and len(v) <= 3 and v.islower(): grupos.append(r)
    else: palabras.append(r)
num = lambda r: int(re.match(r"\d+", r["signo"])[0]) if r["signo"][0].isdigit() else -1 if r["signo"][1:] == "_" else 999
assert sum(map(len, letras.values())) + len(grupos) + len(palabras) + len(nulos) + len(sin) == len(resto)

def tablas(es):
    o = []
    o += ["| " + ("Se escribe con" if es else "Written with") + " | a | e | i | o | u |", "|:---:|:---:|:---:|:---:|:---:|:---:|"]
    nom = lambda f: (f"**<s>{f[0]}</s>**" if f.endswith("-") else f"**{f}**")
    for f, _ in FILAS: o.append(f"| {nom(f)} | " + " | ".join(celda.get((f, v), "–").replace("/", " / ") for v in "aeiou") + " |")
    A = "\n".join(o)
    seg = {"segura": 0, "probable": 1, "dudosa": 2, "conjetura": 3}
    B = "\n".join(["| " + ("Letra | Signos" if es else "Letter | Signs") + " |", "|:---:|:---:|"] +
        [f"| **{v}** | " + " · ".join(("‹%s›" if r["seguridad"] == "dudosa" else "%s") % ver(r["signo"]) for r in sorted(letras[v], key=lambda r: (seg[r["seguridad"]], -int(r["veces"])))) + " |" for v in sorted(letras)])
    C = ", ".join(f"{ver(r['signo'])} *{r['valor']}*" for r in sorted(grupos, key=num))
    D = ", ".join(f"{ver(r['signo'])} *{marca(r)}*" for r in sorted(palabras, key=num))
    return A, B, C, D, ", ".join(("‹%s›" if r["seguridad"] == "dudosa" else "%s") % ver(r["signo"]) for r in nulos), ver(sin[0]["signo"])

def texto(es):
    A, B, C, D, N, S = tablas(es)
    if es: return f"""## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica con homófonos y nomenclátor**, manual, de las que usaban las embajadas españolas. Cada signo representa una letra, una sílaba o una palabra entera, y casi siempre vale lo mismo. *Homófonos* quiere decir que las letras más usadas tienen varios signos, para esconder su frecuencia. El *nomenclátor* es la lista de palabras que tienen número propio.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita en ninguna parte: está **reconstruida** a partir de la propia carta. Así funciona (~~tachado~~ quiere decir que el signo lleva una raya que lo cruza):

![Línea de la carta con el valor de cada signo escrito debajo: «do a tener algunas sospechas de»](docs/img/pruebas/039_clave_ejemplo.jpg)

*Folio 22r, línea 10: «[he comenza]do a tener algunas sospechas de». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con los valores añadidos.*

**1. Sílabas: otra consonante, la misma vocal.** Se escribe la sílaba con una consonante que, en la mayoría de las filas, es la anterior del alfabeto: para decir *ca* se escribe *ba*; para *de*, *ce*; para *te*, *se*. Las casillas con «–» no salen en la carta.

{A}

La fila de la «p» vale *ca, que, qui, co, cu*, pero el secretario también la usa para *ce* y *ci*. La «c» con raya se lee al revés, con la vocal delante: <s>ca</s> es *al* y <s>ce</s> es *el*.

**2. Letras sueltas.** Los números bajos van casi en orden alfabético: 2 es *a*, <s>4</s> es *c*, <s>5</s> es *d*… hasta <s>22</s>, que es *y*.

{B}

**3. Grupos frecuentes, con números del 55 al 78:** {C}.

**4. Palabras enteras.** Las de tres cifras van en orden alfabético; varias dudosas se propusieron apoyándose en ese orden: {D}.

**5. Signos sin valor.** {N} parecen de relleno (entre ‹ ›, los dudosos). El signo {S} sigue sin leer.

**Cuánta seguridad hay.** Entre ‹ ›, valores dudosos; con interrogación, conjeturas. La tabla se cerró con el primer pasaje y funcionó en el segundo, que estaba apartado (prueba 39). Casi todas las sílabas y las letras más usadas se apoyan en varios lugares; bastantes palabras enteras salen una sola vez y se deducen del contexto. La tabla completa, con las veces que sale cada signo y su seguridad, está en [`tabla_1687_v3.csv`](resultados/tabla_1687_v3.csv).

**Cómo se encontró.** La clave de unas cartas de Ronquillo de 1675, publicada por [Miguel Vázquez-Prada Baillet](https://doi.org/10.5281/zenodo.25240937), no sirve para esta carta (prueba 37), pero está ordenada por filas de sílabas. Se probó esa idea aquí y funcionó (prueba 38).
"""
    return f"""## The key and the cipher system

**What system it is.** A **syllabic cipher with homophones and a nomenclator**, worked by hand, of the kind used by Spanish embassies. Each sign stands for a letter, a syllable or a whole word, and nearly always has the same value. *Homophones* means that the commonest letters have several signs, to hide how often they occur. The *nomenclator* is the list of words that have a number of their own.

**What the key is.** It is a table of equivalents, not a secret word. We have not found it written down anywhere: it has been **reconstructed** from the letter itself. This is how it works (~~struck through~~ means that the sign has a bar across it):

![A line of the letter with the value of each sign written underneath: "do a tener algunas sospechas de"](docs/img/pruebas/039_clave_ejemplo.jpg)

*Folio 22r, line 10: "[he comenza]do a tener algunas sospechas de" ("I have begun to have some suspicions about"). In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the values added.*

**1. Syllables: another consonant, the same vowel.** The syllable is written with a consonant that, in most rows, is the previous one in the alphabet: for *ca* one writes *ba*; for *de*, *ce*; for *te*, *se*. Cells with "–" do not occur in the letter.

{A}

The "p" row stands for *ca, que, qui, co, cu*, but the secretary also uses it for *ce* and *ci*. Barred "c" is read the other way round, with the vowel first: <s>ca</s> is *al* and <s>ce</s> is *el*.

**2. Single letters.** The low numbers run almost in alphabetical order: 2 is *a*, <s>4</s> is *c*, <s>5</s> is *d*… up to <s>22</s>, which is *y*.

{B}

**3. Common groups, with numbers from 55 to 78:** {C}.

**4. Whole words.** The three-figure ones are in alphabetical order (of the Spanish words); several doubtful ones were proposed with the help of that order: {D}.

**5. Signs with no value.** {N} appear to be fillers (doubtful ones between ‹ ›). The sign {S} is still unread.

**How secure it is.** Between ‹ ›, doubtful values; with a question mark, conjectures. The table was settled on the first passage and worked on the second, which had been set aside (test 39). Nearly all the syllables and the commonest letters rest on several places; a good many whole words occur only once and are deduced from the context. The full table, with how often each sign occurs and how secure it is, is in [`tabla_1687_v3.csv`](resultados/tabla_1687_v3.csv) (in Spanish).

**How it was found.** The key to some letters by Ronquillo from 1675, published by [Miguel Vázquez-Prada Baillet](https://doi.org/10.5281/zenodo.25240937), does not work for this letter (test 37), but it is arranged in rows of syllables. That idea was tried here, and it worked (test 38).
"""

for f, es in (("README.es.md", True), ("README.md", False)):
    p = R / f; t = p.read_text(encoding="utf-8")
    nuevo, n = re.subn(r"(<!-- clave -->\n).*?(\n<!-- /clave -->)", lambda m: m[1] + texto(es) + m[2], t, flags=re.S)
    assert n == 1, f
    p.write_text(nuevo, encoding="utf-8"); print(f, "escrito")

if "figura" in sys.argv[2:]:
    from PIL import Image, ImageDraw, ImageFont
    valor = {r["signo"]: r["valor"] for r in T}
    F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 48)
    def dibuja(linea, caja, signos, xs, sale):
        im = Image.open(R / f"datos/derivados/lineas/{linea}.png").convert("RGB").crop(caja)
        W = Image.new("RGB", (im.width, im.height + 90), "white"); W.paste(im, (0, 0)); d = ImageDraw.Draw(W); S = signos.split()
        assert len(S) == len(xs)
        for x, s in zip(xs, S): d.text((x - caja[0], im.height + 45), valor[s], fill=(170, 20, 20), font=F, anchor="mm")
        W.save(R / "docs/img/pruebas" / sale, quality=90); print(sale, W.size)
    dibuja("22r_10", (90, 95, 2130, 235), "co 2 se me 17- 67- + 18- ro 19 ne 75 18- ce", [174, 335, 497, 648, 828, 974, 1100, 1230, 1376, 1524, 1674, 1810, 1948, 2062], "039_clave_ejemplo.jpg")
    dibuja("21v_10", (85, 95, 2000, 265), "19 123 22- ru 18- na 17- bi ca- 66 + 62- g", [142, 306, 483, 652, 818, 985, 1158, 1325, 1456, 1604, 1714, 1840, 1962], "039_clave_franceses.jpg")
