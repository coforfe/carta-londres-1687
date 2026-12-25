# Procedencia de los datos

Descargados el 2026-12-25. No modificar ni sobrescribir: si se actualizan, guardar con otro nombre.

## Biblioteca Nacional de España, Mss/9400, imágenes 22 a 29

- **Obra:** «Papeles históricos», s. XVII, 208 h., signatura MSS/9400, identificador corto 0140043026. El visor tiene 212 imágenes.
- **Ficha:** https://bnedigital.bne.es/bd/card?id=3b15ff3d-8865-4419-910d-b51a1308a08d
- **Derechos** (leídos en la ficha y en el visor el 2026-12-25): «Obra en dominio público. CC BY 4.0 o equivalente. Atribución a la
  Biblioteca Nacional de España»; uso gratuito, sin autorización previa. https://creativecommons.org/licenses/by/4.0/deed.es
- **Permiso de descarga:** la persona usuaria autorizó estas ocho imágenes y ninguna más.
- **URL de cada archivo** (N es el número de imagen):
  `https://bnedigital.bne.es/bd/es/pdf?id=3b15ff3d-8865-4419-910d-b51a1308a08d&page=N&attachment=Papeles%20hist%C3%B3ricos.pdf`
- **Cómo:** botón «Descargar», opción «PDF de esta página», de una en una. La descarga por línea de comandos fue rechazada (error 403) y no se
  intentó esquivar. El servidor llama igual a todos los archivos (`Papeles-historicos.pdf`); aquí solo se ha cambiado el nombre.

| Archivo | Imagen | Folios (izq. / dcha.) | Bytes | Dimensiones (px) | Hora | SHA-256 |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| `bne_mss9400_img022.pdf` | 22 | 19v / 20r | 375.797 | 2064 × 1478 | 01:19 | `b3afeb20b6b84a7b9f14a44a0385958c6d98c65ed6a90266436d6bdc59a5ab60` |
| `bne_mss9400_img023.pdf` | 23 | 20v / 21r | 331.940 | 2029 × 1478 | 01:20 | `57e58cad199f5277d227d4db10c817e239a390d7b2db420a331f9ff97891ea9d` |
| `bne_mss9400_img024.pdf` | 24 | 21v / 22r | 324.248 | 2029 × 1478 | 01:22 | `27cd33e0bd0961a488777af74555ef3563053fa1ab6964883ef63d9d6418f968` |
| `bne_mss9400_img025.pdf` | 25 | 22v / 23r | 342.922 | 2029 × 1478 | 01:23 | `fb22aa00d67669245bed013614cd4de97f874080352bd00ccfce1849c35c289f` |
| `bne_mss9400_img026.pdf` | 26 | 23v / 24r | 367.898 | 2013 × 1478 | 01:22 | `0752e78666adb558fb9c1dfc6197a9dfd6fa103f1cb499b40bd78cacaacfdb9f` |
| `bne_mss9400_img027.pdf` | 27 | 24v / 25r | 312.322 | 2013 × 1478 | 01:23 | `eb6eb7022a3969da08945f0227d15db026965f1c93d654c86be14844934e805a` |
| `bne_mss9400_img028.pdf` | 28 | 25v / 26r | 299.005 | 2013 × 1478 | 01:23 | `1d8b042885612ac178a44b46a08c6fd259a2fdefcaa7b4a1c2cdf9689016c478` |
| `bne_mss9400_img029.pdf` | 29 | 26v / 27r | 304.221 | 2013 × 1478 | 01:23 | `07a78c4fd6a64d11118e46661ab5207c07a2918a511a30089e36dfd928cd8ecd` |

**Comprobado:** los ocho abren, tienen una sola página con una sola imagen JPEG en color, y son las páginas esperadas (foliación a tinta 20 a 27
visible en los rectos). Las dimensiones son las de la imagen guardada dentro del PDF. El f. 19v se deduce de la foliación.

**Resolución:** el visor ofrece también JPEG. Se comparó en la imagen 22: mide 2580 × 1847, pero es la misma imagen ampliada 1,25 veces (correlación
0,995 con la del PDF). No aporta detalle, y no se conserva. El PDF muestra la marca «© Biblioteca Nacional de España» como capa superpuesta: no está
dentro de la imagen.

El servidor puede generar cada PDF en el momento: otra descarga podría tener una huella distinta (NO VERIFICADO).

## Texto de control

| Archivo | Origen | Contenido | SHA-256 |
|:---|:---|:---|:---|
| `referencia/pg2000_es_quijote.txt` | https://www.gutenberg.org/cache/epub/2000/pg2000.txt; copiado del proyecto del Libro Mudo el 2026-12-25, sin descarga nueva | Cervantes, *Don Quijote* (1605-1615). Dominio público; el archivo lleva los términos de Project Gutenberg | `8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321` |

Se usa desde la prueba 2 para fabricar cartas de control: la primera parte, para los controles; la segunda, para los modelos de lengua. No va a git; para
repetir las calibraciones hay que descargarlo y guardarlo en `datos/referencia/`.

Para la prueba 14 se copiaron también del Libro Mudo, el 2026-12-25 y sin descarga nueva, tres textos de Project Gutenberg (dominio público, con sus términos):

| Archivo | Origen | Contenido | SHA-256 |
|:---|:---|:---|:---|
| `referencia/pg218_latin_caesar.txt` | https://www.gutenberg.org/cache/epub/218/pg218.txt | César, *De Bello Gallico* I-IV, latín | `84ac8411841a4d8f5f4a49b6a2cd1f466917c6a5af72916d5e0b2b1ecb2f659c` |
| `referencia/pg23306_latin_descartes.txt` | https://www.gutenberg.org/cache/epub/23306/pg23306.txt | Descartes, *Meditationes de prima philosophia*, latín | `d6fea49898f02970a21e45bf7eebe3527272cd30418adf628e2b850f7d7ff0ad` |
| `referencia/pg21424_it_boccaccio_comento1.txt` | https://www.gutenberg.org/ebooks/21424.txt.utf-8 | Boccaccio, *Il Comento alla Divina Commedia*, vol. 1, italiano | `73e9f3de7bd6f0ccf5326e64815c9b1b7fdefede42751cc3d4547abeac5f73d5` |

## Clave de las cartas de Ronquillo de 1675 (Zenodo)

- **Obra:** Miguel Vázquez-Prada Baillet, *Pedro Ronquillo to the Marqués de los Balbases, London, December 1675: transcription, key and reading of five cipher pieces*, versión 1.0.1, 2026-12-15.
  DOI [10.5281/zenodo.25240937](https://doi.org/10.5281/zenodo.25240937). Originales: Archivo Histórico Nacional, Diversos-Colecciones 155, N.13.
- **Derechos:** CC BY 4.0, según la ficha de Zenodo leída el 2026-12-25.
- **Permiso de descarga:** autorizada por la persona usuaria el 2026-12-25. Es el único archivo de la ficha.
- **URL:** `https://zenodo.org/api/records/25240937/files/ronquillo_dic1675_v1.0.1.zip/content`

| Archivo | Bytes | MD5 (igual al de Zenodo) | SHA-256 |
|:---|:---:|:---:|:---|
| `raw/ronquillo_dic1675_v1.0.1.zip` | 900.374 | `d1a915f3926f7ab7f8655c08de1e3918` | `fe34fc4017bfbb277d2adfdc53bd55e4d8233501d94d4e57af992da4ea0be259` |

- Extraídos en `derivados/ronquillo_dic1675/`, sin cambios: claves K1 y K2, reglas de lectura y documentos de presentación. No se ha ejecutado ningún programa del paquete.
- **NO VERIFICADO:** la clave la recuperaron agentes de IA (Claude) dirigidos por el autor, según la propia ficha, y ningún experto la ha revisado todavía. El autor declara que tiene valor el 97 % de los signos de aquellas cartas y que K2 no se
  ha probado en una carta nueva.
