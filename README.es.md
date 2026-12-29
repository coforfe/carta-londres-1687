# La carta de Londres de 1687: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1687).

> **Estado: la parte cifrada se lee en su mayor parte.** La tabla de signos se cerró con un pasaje y funcionó en otro que se había guardado aparte. [Aquí está la lectura comentada](lectura_carta_1687.md), con lo dudoso marcado. Falta que la revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [El texto, en español y en inglés](#la-parte-cifrada-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) ·
[Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 25 de diciembre de 2026, tras la prueba 39 y la segunda edición de la lectura (las pruebas 32 a 36 están pendientes).*

En diciembre de 1687 Pedro Ronquillo, embajador español en Londres, escribió al conde de Oropesa. Parte de la carta va en castellano corriente y parte en la
escritura cifrada que usaban las embajadas. Se conserva en la Biblioteca Nacional de España (Mss/9400, ff. 20-26v). Hemos buscado lecturas anteriores de la
parte cifrada en internet y no hemos encontrado ninguna; no se ha mirado en archivos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a ese texto del siglo XVII.

![Página de la carta: dos líneas en castellano y, a mitad de la tercera, empiezan las sílabas y los números](docs/img/resumen/1_de_claro_a_cifra.jpg)

*Folio 23r. El recuadro marca dónde se pasa de la escritura corriente a la cifra, justo después de «la entrada en Roma del marqués de Labardín». Foto: Biblioteca Nacional de
España, Mss/9400, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **Hay 1.163 signos cifrados en 91 líneas**, repartidos en siete páginas seguidas y dos pasajes separados.
- **Mezcla sílabas, números y signos sueltos**, con letra clara. Muchos llevan una raya encima, que parece formar parte del signo.
- **Se puede transcribir de forma repetible.** Dos lecturas independientes coinciden en el 98,6 % de los signos, en las 40 líneas donde se han podido comparar (prueba 1).
- **Se comporta como un texto de verdad**, escrito con una sola tabla en todo el primer pasaje: hay grupos de signos que se repiten como palabras (pruebas 3 y 5).
- **Su tabla parece de letras, sílabas de dos y bastantes palabras enteras**, muy probablemente sin sílabas de tres letras. Usa 147 signos distintos en el primer pasaje (pruebas 2 y 17).
- **Su tabla está ordenada por filas, y eso ha permitido encontrarla.** Cada serie de sílabas escritas vale otra consonante con las mismas vocales: *ba, be, bi* son *ca, ce, ci*; *ca, ce, ci* son *da, de, di* (prueba 38).
- **La tabla funciona en texto que no se usó para hacerla.** Se cerró con el primer pasaje y se comprobó una sola vez en el segundo, donde conserva el 90 % de su ventaja; una tabla falsa conserva el 43 % (prueba 39).
- **Qué cuenta la parte cifrada.** Ronquillo sospecha que habrá una rebelión en Inglaterra, no cree que el ejército obedezca al rey en las materias de religión, teme que los franceses lo inclinen a su lado y propone ganarse a la reina ([lectura comentada](lectura_carta_1687.md)).
- **Sin esa pista no salía:** en 10 de 14 controles, alguna tabla falsa sonaba mejor que la verdadera (prueba 18).
- **La raya cambia el signo** y no es una tachadura (prueba 4).
- **La carta no trae la solución escrita** en las páginas vistas.

### Lo que no sabemos

- **Qué valen con certeza diez signos que salen una vez cada uno.** Cuatro tienen un valor propuesto; cinco, solo una conjetura, y uno sigue sin leer. Tampoco sabemos si son exactas varias palabras enteras, como *holandeses* o *correspondencia*. La idea de las filas vino de la clave de otras cartas de Ronquillo, de 1675, publicada por
  [Miguel Vázquez-Prada Baillet](https://doi.org/10.5281/zenodo.25240937). Aquella clave no es la de esta carta (prueba 37), pero enseña cómo se hacían.
- **Cuánto fallan nuestras lecturas.** Las dos son del mismo modelo de Claude; falta la de una persona.

Es un proyecto hermano de las [pruebas del manuscrito Voynich](https://github.com/coforfe/voynich-decipherment-tests) y del
[Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), con el mismo método: controles, predicciones selladas antes de comprobarlas y procedencia de
cada archivo externo.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Jacobo II, católico, reinaba en un país protestante y favorecía a los suyos con un ejército a sus órdenes. España, muy debilitada, necesitaba que Inglaterra no se uniera a la Francia de Luis XIV. A finales de 1688 la Revolución Gloriosa echó a Jacobo del trono.

**Qué preocupaba.** Si estallaba una revuelta, el rey inglés podía caer en brazos de Francia. Ronquillo duda de que el ejército le obedezca en materias de religión y propone ganarse a la reina, que esperaba un hijo.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Quiter-pedro_ronquillo.jpg"><img src="docs/img/retratos/1687_pedro_ronquillo.jpg" width="110" alt="Retrato de Pedro Ronquillo"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Pedro_Ronquillo_Brice%C3%B1o">Pedro Ronquillo</a></b><br>escribe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Studio_of_Kneller_-_Mary_of_Modena.png"><img src="docs/img/retratos/1687_maria_de_modena.jpg" width="110" alt="Retrato de María de Módena"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Mar%C3%ADa_de_M%C3%B3dena">María de Módena</a></b><br>reina de Inglaterra</sub></td>
</tr>
</table>

- *Escribe:* **[Pedro Ronquillo](https://es.wikipedia.org/wiki/Pedro_Ronquillo_Brice%C3%B1o)**, embajador de Carlos II en Londres.
- *Recibe:* el **[conde de Oropesa](https://es.wikipedia.org/wiki/Manuel_Joaqu%C3%ADn_%C3%81lvarez_de_Toledo)**, que dirigía el gobierno en Madrid.
- *Se menciona a:* **[Jacobo II](https://es.wikipedia.org/wiki/Jacobo_II_de_Inglaterra)** y la reina **[María de Módena](https://es.wikipedia.org/wiki/Mar%C3%ADa_de_M%C3%B3dena)**; el **marqués Cataneo**, que influye en ella; el **[marqués de Albeville](https://en.wikipedia.org/wiki/Ignatius_White)** (en inglés), enviado inglés en La Haya; el **[marqués de Lavardin](https://es.wikipedia.org/wiki/Henri-Charles_de_Beaumanoir_de_Lavardin)**, embajador francés que entró en Roma con gente armada; y «la **[Delfina](https://es.wikipedia.org/wiki/Mar%C3%ADa_Ana_Victoria_de_Baviera)**» de Francia.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Pedro Ronquillo:** grabado de Herman Hendrik de Quiter, 1678-1679. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Quiter-pedro_ronquillo.jpg)
- **María de Módena:** taller de Godfrey Kneller, siglo XVII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Studio_of_Kneller_-_Mary_of_Modena.png)

</details>

<!-- /contexto -->

## La parte cifrada, en español y en inglés

Entre [ ], letras completadas o enmendadas. Entre ‹ ›, palabras que no son seguras; con interrogación, conjeturas. ‹…› es un signo sin leer. Lectura de un modelo de Claude, sin revisión experta.

### Primer pasaje (ff. 20v-22v)

**Español**

> A las ‹novedad›es que comprehende el papel adjunto, diré a V.E. que aunque todos los de un partido y otro se esfuerzan y aun aseguran que no habrá rebelión, he comenzado a sospecharla, porque ‹general›mente el pu[e]blo es contrario, y aquí más que en otra parte ha sido el que siempre ha mandado, así en lo malo de degollar al Rey como en lo bueno de restituir a su hijo; y como el desamor es ‹general› en todo el reino, lo será también la sedición si sucede; y no sé si para las materias de religión hallará el Rey a su ejército como en las de la inobediencia y contrarias a las leyes. Mire V.E. qué podré yo teme[r], descontentos y no pagados mis acre[e]dores.
>
> Yo no sé si el Rey llega a temer esto, así por su intrepidez como porque fuera de las materias de ‹guerra?› de la disposición de armada y ejército, en las cuales nadie tiene mano, en las demás suele padecer influencias, porque no está tan versado en ellas; y como éste es un recelo de mi discurso, no le pongo en los ‹despacho›s, conten[t]ándome con apuntar el recelo de que estas contrariedades no den sobrada mano a los franceses y sus parciales a inclinar al Rey a hacer alguna ‹negociación› con Francia, pues la desunión con su reino es el fin de los franceses y de los dos o tres primeros ministros, porque saben esto[s] que, unidos el Rey y reino, o no se harán ‹negocio›s o no serán mantenidos; y como lo justo y lo injusto se hace aquí a fuerza de dinero, [es] menester ceder a la diferencia que hay en esto entre nosotros y los franceses.
>
> Y lo que más me admira es que, siendo la desunión el ‹…› de Francia, y el mayor riesgo de que se le junte este Rey contra ellos, sean los ‹holandeses› que más fomentan la irritación del pueblo. Y yo he comenzado a tener algunas sospechas de la brevedad con que han hecho partir a ‹Holanda› al marqués de Albeville, y de la disimulación de o[t]ro caballero que ha ido con él, que no sea para pasar a Hanover; y sólo lo digo a V.E., porque nunca tengo por conveniente referir sospechas que sólo tienen ‹fundamento?› los que ofrece la imaginación; pero procuraré tener más claridad para el correo que viene.

**Inglés**

> As to the ‹news› contained in the enclosed paper, I will tell Your Excellency that, although everyone in one party and the other strives to say, and even assures us, that there will be no rebellion, I have begun to suspect one, because the people are ‹general›ly opposed, and here more than elsewhere it is they who have always ruled, both in the evil of beheading the King and in the good of restoring his son; and as disaffection is ‹general› throughout the kingdom, so too will sedition be, if it comes; and I do not know whether, in matters of religion, the King will find his army as he would in those of disobedience and contrary to the laws. Consider, Your Excellency, what I may fear, with my creditors discontented and unpaid.
>
> I do not know whether the King comes to fear this, both because of his intrepidity and because, outside matters of ‹war?›, of the disposition of navy and army, in which no one else has a hand, in the rest he is wont to be influenced, not being so well versed in them; and as this is a misgiving of my own reasoning, I do not put it in the ‹dispatch›es, contenting myself with noting the fear that these difficulties may give too free a hand to the French and their partisans to incline the King to make some ‹negotiation› with France, since disunion with his kingdom is the aim of the French and of the two or three first ministers, because they know [this]: that, with King and kingdom united, ‹business› either will not be done or will not be upheld; and as both the just and the unjust are done here by dint of money, [it is] necessary to yield to the difference that there is in this between us and the French.
>
> And what astonishes me most is that, disunion being the ‹…› of France, and the greatest risk being that this King may join with it against them, it should be the ‹Dutch› who most foment the irritation of the people. And I have begun to have some suspicions about the haste with which they have made the marquis of Albeville leave for ‹Holland›, and about the dissimulation of another gentleman who has gone with him, that it may be in order to go on to Hanover; and I say so only to Your Excellency, because I never think it fitting to report suspicions that have only such ‹basis?› as the imagination offers; but I shall try to have more clarity for the next mail.

### Segundo pasaje (ff. 23r-23v)

**Español**

> Y con esta ocasión, lo que se va mejorando la inclinación de esta Reina [h]acia nosotros; y yo quisiera que esto se atendiera, y que no perdiésemos el medio del marqués Cataneo, que la domina y la maneja muy según su genio. Y como dos correos ha dije en un recuerdo que hice para la compañía del ‹conde?› su hijo, más ‹bien?› ha de recibir el ‹Estado?› de Milán, incomparab[le]mente, de la dirección de esta Reina que puede recibir de da[ñ]o en el peso de una compañía más. Y si la nuestra quisiese con esta ocasión trabar una ‹correspondencia› familiar de las cosas de aquí, con pretexto de la religión y d[e los] accidentes del preñado, sé que lo agradeciera, y que [im]portara, porque no le falta alguna temilla sobre el modo de la Delfina.

**Inglés**

> And on this occasion, how the inclination of this Queen towards us is improving; and I should like this to be attended to, and that we should not lose the channel of the marquis Cataneo, who dominates her and manages her very much according to her temper. And as I said two mails ago, in a reminder that I wrote for the company of the ‹count?› his son, the ‹State?› of Milan stands to receive incomparably more ‹good?› from the guidance of this Queen than it can receive of harm from the burden of one more company. And if ours were willing, on this occasion, to strike up a familiar ‹correspondence› about affairs here, on the pretext of religion and of [the] accidents of the pregnancy, I know that she would be grateful for it, and that it would matter, because she is not without some little fixation about the manner of the Dauphine.

Con comentario y notas: [lectura en español](lectura_carta_1687.md) · [lectura en inglés](lectura_carta_1687.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica con homófonos y nomenclátor**, manual, de las que usaban las embajadas españolas. Cada signo representa una letra, una sílaba o una palabra entera, y casi siempre vale lo mismo. *Homófonos* quiere decir que las letras más usadas tienen varios signos, para esconder su frecuencia. El *nomenclátor* es la lista de palabras que tienen número propio.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita en ninguna parte: está **reconstruida** a partir de la propia carta. Así funciona (~~tachado~~ quiere decir que el signo lleva una raya que lo cruza):

![Línea de la carta con el valor de cada signo escrito debajo: «do a tener algunas sospechas de»](docs/img/pruebas/039_clave_ejemplo.jpg)

*Folio 22r, línea 10: «[he comenza]do a tener algunas sospechas de». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con los valores añadidos.*

**1. Sílabas: otra consonante, la misma vocal.** Se escribe la sílaba con una consonante que, en la mayoría de las filas, es la anterior del alfabeto: para decir *ca* se escribe *ba*; para *de*, *ce*; para *te*, *se*. Las casillas con «–» no salen en la carta.

| Se escribe con | a | e | i | o | u |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **b** | ca | ce | ci | co | – |
| **c** | da | de | di | do | – |
| **d** | fa | fe | fi | fo | fu |
| **f** | ga | ge | gi | go | gu |
| **g** | ha | he | hi | – | – |
| **h** | – | ye | – | yo | – |
| **<s>h</s>** | la | le | li | lo | lu |
| **l** | ra | re | ri | ro | – |
| **m** | na | ne | ni | no | nu |
| **n** | pa | pe | pi | po | pu |
| **p** | ca | que / ce | qui / ci | co | cu |
| **r** | sa | se | si | so | su |
| **s** | ta | te | ti | to | tu |
| **y** | ma | me | mi | mo | mu |
| **z** | va | ve | vi | – | vu |

La fila de la «p» vale *ca, que, qui, co, cu*, pero el secretario también la usa para *ce* y *ci*. La «c» con raya se lee al revés, con la vocal delante: <s>ca</s> es *al* y <s>ce</s> es *el*.

**2. Letras sueltas.** Los números bajos van casi en orden alfabético: 2 es *a*, <s>4</s> es *c*, <s>5</s> es *d*… hasta <s>22</s>, que es *y*.

| Letra | Signos |
|:---:|:---:|
| **a** | 2 · \+ · b · <s>2</s> |
| **b** | D · d |
| **c** | g · <s>4</s> · <s>g</s> |
| **d** | OT · <s>5</s> |
| **e** | <s>f</s> · <s>b</s> · f |
| **f** | <s>7</s> · 8 |
| **g** | <s>8</s> |
| **i** | <s>10</s> |
| **j** | <s>31</s> |
| **l** | o · ‹\#› |
| **m** | p · <s>12</s> |
| **n** | q · <s>13</s> |
| **o** | r · <s>14</s> |
| **p** | <s>15</s> |
| **r** | <s>17</s> · 18 · v |
| **s** | <s>18</s> · 19 · x |
| **t** | <s>19</s> · 20 |
| **u** | <s>20</s> |
| **x** | <s>21</s> |
| **y** | <s>22</s> · 23 |
| **z** | <s>30</s> |

**3. Grupos frecuentes, con números del 55 al 78:** 55 *ja*, 56 *je*, 58 *jo*, 59 *ju*, <s>60</s> *an*, <s>61</s> *en*, <s>62</s> *in*, <s>63</s> *on*, 64 *un*, <s>64</s> *un*, 65 *as*, 66 *es*, <s>66</s> *es*, 68 *os*, <s>69</s> *on*, 70 *lla*, 71 *lle*, 75 *cha*, 78 *cho*.

**4. Palabras enteras.** Las de tres cifras van en orden alfabético; varias dudosas se propusieron apoyándose en ese orden: <ins>A</ins> *Rey*, <ins>B</ins> *Reina*, <s>67</s> *algun*, 85 *‹general›*, 94 *‹Holanda›*, 95 *‹holandeses›*, 99 *‹guerra?›*, 108 *‹conde?›*, 112 *‹correspondencia›*, 118 *‹despacho›*, 122 *Francia*, 123 *franceses*, 125 *fuerza*, 200 *marqués*, 206 *ministro*, 207 *materia*, 210 *‹negociación›*, 212 *‹negocio›*, 215 *novedad*, 218 *ocasión*, 248 *siempre*, 249 *también*, 252 *todo*, 254 *V.E.*, din *‹fundamento?›*, <s>lo</s> *‹bien?›*, <s>zo</s> *‹Estado?›*.

**5. Signos sin valor.** ‹<s>36</s>›, <s>65</s>, ‹<s>h</s>›, ‹<s>m</s>›, <s>o</s> parecen de relleno (entre ‹ ›, los dudosos). El signo <s>72</s> sigue sin leer.

**Cuánta seguridad hay.** Entre ‹ ›, valores dudosos; con interrogación, conjeturas. La tabla se cerró con el primer pasaje y funcionó en el segundo, que estaba apartado (prueba 39). Casi todas las sílabas y las letras más usadas se apoyan en varios lugares; bastantes palabras enteras salen una sola vez y se deducen del contexto. La tabla completa, con las veces que sale cada signo y su seguridad, está en [`tabla_1687_v3.csv`](resultados/tabla_1687_v3.csv).

**Cómo se encontró.** La clave de unas cartas de Ronquillo de 1675, publicada por [Miguel Vázquez-Prada Baillet](https://doi.org/10.5281/zenodo.25240937), no sirve para esta carta (prueba 37), pero está ordenada por filas de sílabas. Se probó esa idea aquí y funcionó (prueba 38).

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### La clave y el sistema de cifrado · 25 de diciembre de 2026

![Línea de la carta con el valor de cada signo escrito debajo: «s franceses y sus parciales a inc-»](docs/img/pruebas/039_clave_franceses.jpg)

*Folio 21v, línea 10: «[a lo]s franceses y sus parciales a inc[linar]». El 123 vale una palabra entera, «franceses». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con los valores añadidos.*

- **La página explica ya la clave y el sistema** ([ver el apartado](#la-clave-y-el-sistema-de-cifrado)): es una cifra silábica con homófonos y nomenclátor.
- **No hay valores nuevos.** Es la misma tabla de la segunda edición, que hasta ahora solo estaba en un archivo de datos.

---

### El texto, en español y en inglés · 25 de diciembre de 2026

![Final de una línea de la carta con el valor de cada signo escrito debajo: «del marqués Catane-»](docs/img/pruebas/039_cataneo.jpg)

*Folio 23r, línea 6: «…del marqués Catane[o]». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con los valores añadidos.*

- **La parte cifrada está en los dos idiomas** en esta página y en la lectura comentada, [en español](lectura_carta_1687.md) y [en inglés](lectura_carta_1687.en.md).
- **Cuánto se lee.** De 530 palabras, el 94,7 % no lleva ninguna marca de duda. Si se cuentan también como dudosas las 18 que salen de signos que valen una palabra entera, deducidos solo por el contexto, queda en el 91,3 %.
- **Dos enmiendas que estaban sin marcar** ya lo están: «incomparab[le]mente» e «[im]portara».

---

### Segunda edición de la lectura y trabajos previos · 25 de diciembre de 2026

![Principio de una línea de la carta con el valor de cada signo escrito debajo: «menester ceder a»](docs/img/pruebas/039_edicion_ceder.jpg)

*Folio 22r, línea 1: «menester ceder a [la diferencia]». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** no hemos encontrado a nadie que la haya leído antes, y de los diez signos que faltaban solo uno queda sin propuesta.

- **Trabajos previos.** El catálogo [Cyphersolver](https://cyphersolver.com/solve/11988.html) la tiene como abierta (n.º 11988). Las cartas de Ronquillo que otros han leído son de 1675 a 1678.
- **Cuatro signos con valor propuesto.** *Novedad* es probable; *despacho*, *negociación* y un signo de relleno al final son dudosos.
- **Cinco conjeturas,** solo por el sentido: *guerra*, *conde*, *bien*, *Estado* y *fundamento*. No cuentan como lectura.
- **Un pasaje oscuro resuelto:** «menester ceder a la diferencia».
- **El marqués Cataneo** es, muy probablemente, Giovanni Francesco Cattaneo, que escribía desde Londres al duque de Módena, hermano de la reina ([Bravo Lozano, 2017](https://cultureandhistory.revistas.csic.es/index.php/cultureandhistory/article/view/115/391)).

**Lo que no se puede afirmar.** Que seamos los primeros: puede haber una copia descifrada en un archivo o en un libro. Ninguno de los diez signos se puede comprobar, porque cada uno sale una sola vez.

---

### Pruebas 37 a 39 y lectura · 25 de diciembre de 2026

![Dos líneas de la carta con el valor de cada signo escrito debajo: «caballero que ha ido con él, que no sea para pasar a Hanover»](docs/img/pruebas/037_039_hanover.jpg)

*Folio 22r, líneas 14 y 15: «…caballero que ha ido con él, que no sea para pasar a Hanover». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** la tabla está ordenada por filas de sílabas; con esa pista se ha encontrado, y la carta se puede leer.

- **La clave de Ronquillo de 1675 no es la de esta carta,** pero enseñó algo decisivo: sus sílabas van por filas, *ra, re, ri, ro, ru* (prueba 37).
- **La de 1687 también va por filas.** Donde se escribe *ba, be, bi, bo* hay que leer *ca, ce, ci, co*. La señal es casi ocho veces mayor que la que se pedía (prueba 38).
- **La tabla funciona donde no se había mirado.** Se cerró con el primer pasaje y se comprobó una sola vez en el segundo: conserva el 90 % de su ventaja, frente al 43 % de las tablas falsas (prueba 39).
- **Se lee.** El 95 % de los signos tiene un valor seguro y solo diez siguen sin leer. El texto, línea a línea, está en la [lectura comentada](lectura_carta_1687.md).
- **Encaja con la historia.** Nombra al marqués de Albeville, enviado inglés en La Haya, y un «preñado» que cuadra con el embarazo de la reina María de Módena, anunciado ese mismo diciembre.

**Predicciones que fallaron.** Ninguna de las selladas. Pero la prueba 38 decía que los números no van por filas, y después se ha visto que algunos sí.

**Lo que no se puede afirmar.** Que la lectura sea exacta palabra por palabra, ni que seamos los primeros en leerla. Nadie experto la ha revisado. Las pruebas 32 a 36 estaban preparadas y no se han hecho.

---

### Pruebas 22 a 31 · 25 de diciembre de 2026

![Tres líneas de cifra con tres recuadros: en rojo «yo», en azul «66» y en verde «252»](docs/img/pruebas/022_031_tres_formas.jpg)

*Folio 21r. Las tres formas de signo que hemos comparado: sílabas (rojo), números bajos (azul) y números de tres cifras (verde). Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con las marcas añadidas.*

**En una frase:** para encontrar la tabla no hace falta saber qué vale cada signo; bastaría con saber de qué clase es cada uno (letra, sílaba, palabra o nada), y eso aún no lo sabemos.

- **Saber la clase es la gran ayuda.** En textos de control, el buscador pasa de acertar el 5 % a acertar el 61 %, y el 35 % si solo se conoce la clase de la mitad de los signos (prueba 30).
- **La forma no la dice de manera sencilla.** Suponer que las sílabas escritas valen sílabas, los números bajos letras y los de tres cifras palabras no da ninguna tabla (prueba 31).
- **Hay indicios sueltos.** Las sílabas escritas se usan más como sílabas que los números (prueba 28), y los números parecen repartidos con cierto orden (prueba 27).
- **Cuatro renglones descifrados ayudarían mucho,** por ejemplo en una copia de archivo: se llegaría a unas tres cuartas partes del texto (prueba 22).
- **Una clave parecida se reconocería** casi siempre si acierta la mitad de los signos, y algo menos de la mitad de las veces si acierta una cuarta parte (pruebas 23 y 29).
- **La carta parece tener pocos signos sin valor,** porque ninguno destaca (prueba 26).

**Predicciones que fallaron.** La de la prueba 26, y parte de las de las pruebas 22, 28 y 30.

**Lo que no se puede afirmar.** Qué dice la carta, ni de qué clase es ningún signo concreto. El segundo pasaje sigue sin abrir.

---

### Pruebas 12 a 21 · 25 de diciembre de 2026

![Tres líneas de cifra; en la del centro, un recuadro rojo marca «ce» con raya y otro azul, justo al lado, «ce» sin raya](docs/img/pruebas/012_021_ce_con_y_sin_raya.jpg)

*Folio 21r. En rojo, «ce» con raya; en azul, «ce» sin ella. Son dos signos distintos, y la carta se lee mejor anotándolos por separado. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con las marcas
añadidas.*

**En una frase:** ya sabemos qué clase de tabla parece tener la carta, y también por qué cuesta tanto encontrarla con esta carta sola.

- **La tabla parece de letras, sílabas de dos y bastantes palabras enteras.** Es muy poco probable que tenga sílabas de tres letras, como «bra» o «con» (prueba 17).
- **No ha salido ninguna tabla que se sostenga,** ni con seis veces más búsqueda (pruebas 12 y 21).
- **Es lo habitual con una tabla así.** En 10 de 14 textos de control, alguna tabla falsa suena mejor que la verdadera, y solo se resuelven 3 (prueba 18).
- **Lo que más ayudaría es una pista de fuera.** Conocer una cuarta parte de la tabla permite acertar el 70 % del resto (prueba 19). Tener más cartas también debería ayudar, pero nuestro buscador aún no sabe aprovecharlas
  (prueba 20).
- **El segundo pasaje sigue sin abrir** (prueba 13).

**Corrección.** En la publicación anterior dijimos que conocer el 10 % de los signos bastaba, y que había motivos para pensar que la carta se podía resolver. Era demasiado optimista: valía para tablas más sencillas. Con tablas como la de
la carta, un 10 % da un acierto del 40 %, y un 25 %, del 70 %.

**Predicciones que fallaron.** Las de la prueba 12, y parte de las de las pruebas 14, 16 y 17.

**Lo que no se puede afirmar.** Qué dice la carta, ni que esté en castellano: gana, pero por menos de lo exigido (prueba 14). Las tablas de control son inventadas y su castellano es el del *Quijote*.

---

### Pruebas 2 a 11 · 25 de diciembre de 2026

![Folio 21r con dos recuadros rojos: el mismo grupo de cinco signos aparece en la primera línea y en la undécima](docs/img/pruebas/002_011_grupo_repetido.jpg)

*Folio 21r. El mismo grupo de cinco signos sale dos veces, como saldría una palabra o parte de una frase. No sabemos qué dice. Foto: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortada y con las marcas
añadidas.*

**En una frase:** la cifra se comporta como un texto de verdad, escrito con una tabla de sílabas compleja, y hay motivos para pensar que se puede resolver.

- **Los signos se repiten en grupos, como las palabras.** Hay 38 parejas de grupos de tres signos; por azar saldría una (prueba 3).
- **La raya cambia el signo.** «ce» y «ce» con raya son dos signos distintos. Del punto no se ve efecto (prueba 4).
- **Se usa una sola tabla** en todo el primer pasaje (prueba 5).
- **Una pequeña ayuda bastaría.** En textos de control, conocer el 10 % de los signos permite acertar el 92 % de los demás (prueba 11).

**Correcciones.** Dijimos, con la prueba 6, que 865 signos no bastan. Era demasiado fuerte: lo que no basta es nuestro primer buscador. La prueba 10 dio una tabla sencilla por encima del umbral, pero la comparación era
demasiado fácil y, al hacerla más justa, no se sostuvo.

**Predicciones que fallaron.** Parte de las pruebas 2 y 11, y la principal de las pruebas 7, 8, 9 y 10. Están todas en el informe.

**Lo que no se puede afirmar.** Qué significa ningún signo. Tampoco que la tabla sea exactamente de la clase supuesta: es la más parecida de cinco, y por poco.

---

### Prueba 1 · 25 de diciembre de 2026

![Cartilla con un ejemplo real de cada tipo de signo y su código](figuras/cartilla_signos.png)

*Los códigos con que se transcribe. El guion indica la raya y el punto, el punto. Describen la forma, no el significado. Fotos: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; recortadas y
ampliadas.*

**En una frase:** la cifra se lee bien y dos lecturas dan casi lo mismo, pero la segunda está a medias.

- **Coinciden en 502 de 509 signos.** El mínimo para seguir era el 90 %, y por azar saldría un 2 %.
- **Donde ningún lector dudó, coinciden en 498 de 499.**
- **La raya casi nunca se discute:** 99,8 % de acuerdo. No parece una tachadura.

**Lo que no salió como estaba previsto.** Un filtro de seguridad automático cortó a los lectores a mitad de trabajo y no se intentó esquivarlo. Toda la cifra tiene al menos una
lectura; 40 de las 91 líneas tienen dos. La lectura con otro modelo no se pudo hacer.

**Predicciones que fallaron.** Dos de las cuatro que se pudieron comprobar: el punto coincide algo más que el signo, no menos, y los desacuerdos no están sobre todo entre números.

**Lo que no se puede afirmar.** Que la lectura sea correcta, solo que se repite. Y nada sobre lo que dice la carta.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Coinciden dos lecturas independientes de la cifra? | **Sí, en el 98,6 % de los signos**, en las 40 líneas que tienen dos lecturas |
| 2 | ¿A qué clase de tabla se parece la cifra? | **A una de sílabas con letras repetidas, palabras y nulos**, aunque entra por poco; 147 signos distintos |
| 3 | ¿Hay grupos que se repiten como palabras? | **Sí**: 38 parejas de grupos de tres signos, cuando por azar saldría 1 |
| 4 | ¿La raya y el punto cambian el signo? | **La raya, sí**; del punto no se ve efecto |
| 5 | ¿Se usa la misma tabla de principio a fin? | **Sí**, no se ve ningún cambio en el primer pasaje |
| 6 | ¿Bastan 865 signos para encontrar la tabla? | **No con nuestro primer buscador**: acierta el 21 % en los controles. La prueba 11 indica que falla la búsqueda, no los datos |
| 7 | ¿Está ordenada la tabla? | **Hay un orden por vocales**, contra lo previsto; por consonantes no se ve claro |
| 8 | ¿Hacen papeles distintos las sílabas, los números y las letras? | **No se ve**, contra lo previsto |
| 9 | ¿Hay signos distintos que valen lo mismo? | **Sin decidir**; uno y el mismo con raya no lo parecen |
| 10 | ¿Vale la sílaba por sí misma o por un cambio sencillo? | **Nada que se sostenga**: una tabla pasó el umbral, pero no aguantó la revisión |
| 11 | ¿Qué ayudaría más, más cartas o parte de la tabla? | **Conocer el 10 % de los signos basta** para acertar el 92 % del resto, pero solo en tablas sencillas; la prueba 19 lo corrige |
| 12 | ¿Encuentra el buscador nuevo una tabla para la carta? | **No**: la nota no llega al umbral y las mejores tablas no coinciden entre sí |
| 13 | ¿Funciona esa tabla en el pasaje reservado? | **No se ha abierto**, porque la 12 no pasó |
| 14 | ¿Se parece más a castellano, italiano o latín? | **Sin decidir**: gana el castellano, por menos de lo exigido |
| 15 | ¿Se lee mejor con rayas, sin ellas o con puntos? | **Con rayas y sin puntos**, igual que en la prueba 4 |
| 16 | ¿Qué dificultad impediría resolverla? | **Las sílabas de tres letras y las palabras enteras**, que nuestro buscador no conoce |
| 17 | ¿Qué tablas dan un reparto de signos como el de la carta? | **Letras, sílabas de dos y unas 127 palabras enteras**, con mucho margen; sílabas de tres letras, muy probablemente no |
| 18 | Con una tabla como la de la carta, ¿es la verdadera la que mejor suena? | **Pocas veces**: en 10 de 14 controles gana una falsa |
| 19 | ¿Qué parte de la tabla habría que conocer para leer el resto? | **Una cuarta parte**, para acertar el 70 % de lo demás |
| 20 | ¿Cuántos signos harían falta? | **Sin respuesta firme**: con 5.000 no apareció ninguna tabla falsa mejor, pero el buscador tampoco encontró la verdadera |
| 21 | Con seis veces más búsqueda, ¿sale una tabla para la carta? | **Tampoco** |
| 22 | ¿Cuánto texto descifrado haría falta para leer el resto? | **Unos cuatro renglones ayudarían mucho**: con lo que cubren y lo que se acierta, unas tres cuartas partes del texto |
| 23 | ¿Sabríamos reconocer una clave parecida a la de la carta? | **Solo si acierta mucho**: con la mitad de los signos, el 97 % de las veces; con una cuarta parte, el 34 % |
| 24 | ¿Hay signos que prefieran el principio o el final del renglón? | **No se ve** |
| 25 | ¿Se amontonan algunos signos en ciertas partes de la carta? | **No**; se reparten como en un texto corriente |
| 26 | ¿Se pueden señalar los signos sin valor? | **Ninguno queda señalado**; quizá haya pocos |
| 27 | ¿Están los números en orden? | **Sí en conjunto**, pero sin mucho detalle: los de tres cifras son todos raros, como palabras de una lista |
| 28 | ¿Se puede saber qué clase de valor tiene cada signo? | **En parte**: 21 de 56 signos frecuentes parecen sílabas con seguridad; de los demás no se sabe |
| 29 | ¿Se reconoce mejor una clave parecida con una nota más robusta? | **Sí, algo mejor**: si acierta una cuarta parte, el 46 % de las veces |
| 30 | ¿Cuánto ayudaría saber la clase de valor de cada signo? | **Mucho**: el acierto pasa del 5 al 61 % |
| 31 | Si la forma del signo dijera su clase, ¿saldría una tabla para la carta? | **No sale**, al menos con la relación más sencilla |
| 37 | ¿Vale para esta carta la clave de Ronquillo de 1675? | **No**: es otra tabla. Aquella va por filas: *ra, re, ri, ro, ru* son números seguidos |
| 38 | ¿Va por filas la tabla de la carta, como la de 1675? | **Sí, con mucha claridad**, en las sílabas escritas. Sale una tabla provisional que da castellano seguido |
| 39 | ¿Funciona la tabla cerrada en el pasaje reservado? | **Sí**: conserva el 90 % de su ventaja y da valor al 88 % de los signos |

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Confirmar los diez signos que salen una sola vez y las palabras dudosas, si es posible con otras cartas de Ronquillo escritas con la misma tabla.
3. Cotejar nombres y hechos con fuentes históricas: el hijo de Cataneo, el viaje de Albeville y Hanover.
4. Completar la segunda lectura de las 51 líneas que solo tienen una, a ser posible con una persona, y revisar los siete desacuerdos.

## Límites

- 654 de los 1.163 signos tienen una sola lectura.
- Los dos lectores son el mismo modelo y pueden compartir errores.
- En tres páginas el margen interior corta algunos finales de línea.
- La búsqueda de lecturas anteriores se ha hecho solo en internet. No se ha verificado si existe una copia descifrada en algún archivo.
- Los controles son trozos del *Quijote* escritos con tablas inventadas; la correspondencia diplomática de 1687 puede comportarse de otra forma.
- El segundo pasaje ya se ha usado para comprobar la tabla y no puede servir de prueba otra vez. Las correcciones posteriores son edición del texto.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_1687.md`](lectura_carta_1687.md) | **Lectura comentada** de la parte cifrada, línea a línea |
| [`lectura_carta_1687.en.md`](lectura_carta_1687.en.md) | La misma lectura, en inglés |
| [`resultados/tabla_1687_v3.csv`](resultados/tabla_1687_v3.csv) | La tabla de signos, con la seguridad de cada valor |
| [`informe_carta_1687.md`](informe_carta_1687.md) | Registro de trabajo: descripción página por página, pruebas y decisiones |
| [`resultados/transcripcion_reunida.csv`](resultados/transcripcion_reunida.csv) | Los 1.163 signos, con cada lectura y su estado |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Reglas de transcripción |
| [`docs/pruebas.csv`](docs/pruebas.csv) | Índice de las pruebas |
| [`resultados/`](resultados/) | Resultados, con sus huellas en `SHA256SUMS` |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11; para los recortes, también numpy, Pillow y PyMuPDF. Las fotos no se incluyen: se descargan del visor de la BNE siguiendo
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) y se guardan en `datos/raw/`.

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/verificar_resultados.py . repetir 1
python3 -I analisis/recortar_lineas.py .
```

Los dos primeros no necesitan las fotos. Para repetir la 37 hace falta la clave de 1675, y para las pruebas 2 a 31 y 37 a 39 hacen falta los textos de control, indicados en `datos/PROCEDENCIA.md`, y la biblioteca numba; para la 28, también scikit-learn. Las lecturas en sí las hizo un modelo mirando las imágenes, así que no se repiten con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Papeles históricos*, Mss/9400, imágenes 22 a 29
  ([ficha](https://bnedigital.bne.es/bd/card?id=3b15ff3d-8865-4419-910d-b51a1308a08d)), CC BY 4.0.
- La clave de 1675 que dio la idea de las filas: Miguel Vázquez-Prada Baillet, [Zenodo](https://doi.org/10.5281/zenodo.25240937), CC BY 4.0.
- La pista de que la carta tiene una parte cifrada viene del catálogo [cyphersolver](https://github.com/dbourdeau/cyphersolver) (entrada 11988).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
