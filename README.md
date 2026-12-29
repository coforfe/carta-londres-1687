# The London letter of 1687: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1687).

> **Status: most of the enciphered part can now be read.** The table of signs was settled on one passage and worked on another that had been set aside. The annotated reading is here, [in English](lectura_carta_1687.en.md) and [in Spanish](lectura_carta_1687.md), with the doubtful parts marked. It still needs to be reviewed by a human expert.

**Go to:** [Context and people](#historical-context-and-people) · [The text, in Spanish and English](#the-enciphered-part-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) ·
[Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 25 December 2026, after test 39 and the second edition of the reading (tests 32 to 36 are pending).*

In December 1687 Pedro Ronquillo, the Spanish ambassador in London, wrote to the Count of Oropesa. Part of the letter is in ordinary Spanish and part in the
cipher writing that embassies used. It is kept at the Biblioteca Nacional de España (Mss/9400, ff. 20-26v). We looked online for earlier readings of the
enciphered part and found none; archives have not been searched.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to that seventeenth-century text.

![A page of the letter: two lines in Spanish and, halfway through the third, the syllables and numbers begin](docs/img/resumen/1_de_claro_a_cifra.jpg)

*Folio 23r. The box marks where ordinary writing gives way to cipher, just after "the entry into Rome of the marquis of Labardín". Photo: Biblioteca Nacional de España, Mss/9400,
CC BY 4.0; cropped, with the mark added.*

### What we know

- **There are 1,163 cipher signs in 91 lines**, over seven consecutive pages and two separate passages.
- **They mix syllables, numbers and single signs**, in a clear hand. Many carry a bar, which seems to be part of the sign.
- **They can be transcribed repeatably.** Two independent readings agree on 98.6% of the signs, in the 40 lines where they could be compared (test 1).
- **It behaves like real text**, written with a single table throughout the first passage: groups of signs repeat like words (tests 3 and 5).
- **Its table seems to consist of letters, two-letter syllables and a good number of whole words**, very probably without three-letter syllables. It uses 147 different signs in the first passage (tests 2 and 17).
- **Its table is arranged in rows, and that has made it possible to find it.** Each series of written syllables stands for another consonant with the same vowels: *ba, be, bi* are *ca, ce, ci*; *ca, ce, ci* are *da, de, di* (test 38).
- **The table works on text that was not used to make it.** It was settled on the first passage and checked only once on the second, where it keeps 90% of its advantage; a false table keeps 43% (test 39).
- **What the enciphered part says.** Ronquillo suspects there will be a rebellion in England, doubts that the army will obey the king in matters of religion, fears that the French will draw him to their side, and proposes winning over the queen ([annotated reading](lectura_carta_1687.en.md)).
- **Without that clue it did not come out:** in 10 of 14 controls, some false table sounded better than the true one (test 18).
- **The bar changes the sign** and is not a deletion (test 4).
- **The letter does not carry a written solution** on the pages seen.

### What we do not know

- **What ten signs, each used only once, stand for with certainty.** Four have a proposed value; five, only a conjecture; and one remains unread. Nor do we know whether several whole words, such as *holandeses* (Dutch) or *correspondencia*, are exact. The idea of the rows came from the key to other Ronquillo letters, from 1675, published by
  [Miguel Vázquez-Prada Baillet](https://doi.org/10.5281/zenodo.25240937). That key is not the one of this letter (test 37), but it shows how they were made.
- **How often our readings are wrong.** Both come from the same Claude model; a human reading is missing.

It is a sister project of the [Voynich manuscript tests](https://github.com/coforfe/voynich-decipherment-tests) and the
[Mute Book of the Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), with the same method: controls, predictions sealed before they are checked, and the provenance of
every external file.

<!-- contexto -->
## Historical context and people

**Why it was written.** James II, a Catholic, reigned over a Protestant country and favoured his fellow Catholics with an army at his command. Spain, much weakened, needed England not to join the France of Louis XIV. At the end of 1688 the Glorious Revolution drove James from the throne.

**What was worrying them.** If a revolt broke out, the English king might fall into the arms of France. Ronquillo doubts that the army will obey him in matters of religion, and proposes winning over the queen, who was expecting a child.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Quiter-pedro_ronquillo.jpg"><img src="docs/img/retratos/1687_pedro_ronquillo.jpg" width="110" alt="Portrait of Pedro Ronquillo"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Pedro_Ronquillo_Brice%C3%B1o">Pedro Ronquillo</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Studio_of_Kneller_-_Mary_of_Modena.png"><img src="docs/img/retratos/1687_maria_de_modena.jpg" width="110" alt="Portrait of Mary of Modena"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Mary_of_Modena">Mary of Modena</a></b><br>Queen of England</sub></td>
</tr>
</table>

- *Writer:* **[Pedro Ronquillo](https://es.wikipedia.org/wiki/Pedro_Ronquillo_Brice%C3%B1o)** (in Spanish), Charles II of Spain's ambassador in London.
- *Recipient:* the **[Count of Oropesa](https://en.wikipedia.org/wiki/Manuel_Joaqu%C3%ADn_%C3%81lvarez_de_Toledo)**, who led the government in Madrid.
- *Mentioned:* **[James II](https://en.wikipedia.org/wiki/James_II_of_England)** and Queen **[Mary of Modena](https://en.wikipedia.org/wiki/Mary_of_Modena)**; the **Marquis Cataneo**, who has influence over her; the **[Marquis of Albeville](https://en.wikipedia.org/wiki/Ignatius_White)**, English envoy at The Hague; the **[Marquis of Lavardin](https://en.wikipedia.org/wiki/Henri-Charles_de_Beaumanoir_of_Lavardin)**, the French ambassador who entered Rome with armed men; and “the **[Dauphine](https://en.wikipedia.org/wiki/Maria_Anna_Victoria_of_Bavaria)**” of France.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Pedro Ronquillo:** print by Herman Hendrik de Quiter, 1678-1679. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Quiter-pedro_ronquillo.jpg)
- **Mary of Modena:** studio of Godfrey Kneller, 17th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Studio_of_Kneller_-_Mary_of_Modena.png)

</details>

<!-- /contexto -->

## The enciphered part, in Spanish and English

Between [ ], letters completed or amended. Between ‹ ›, words that are not secure; with a question mark, conjectures. ‹…› is an unread sign. Read by a Claude model, without expert review.

### First passage (ff. 20v-22v)

**Spanish**

> A las ‹novedad›es que comprehende el papel adjunto, diré a V.E. que aunque todos los de un partido y otro se esfuerzan y aun aseguran que no habrá rebelión, he comenzado a sospecharla, porque ‹general›mente el pu[e]blo es contrario, y aquí más que en otra parte ha sido el que siempre ha mandado, así en lo malo de degollar al Rey como en lo bueno de restituir a su hijo; y como el desamor es ‹general› en todo el reino, lo será también la sedición si sucede; y no sé si para las materias de religión hallará el Rey a su ejército como en las de la inobediencia y contrarias a las leyes. Mire V.E. qué podré yo teme[r], descontentos y no pagados mis acre[e]dores.
>
> Yo no sé si el Rey llega a temer esto, así por su intrepidez como porque fuera de las materias de ‹guerra?› de la disposición de armada y ejército, en las cuales nadie tiene mano, en las demás suele padecer influencias, porque no está tan versado en ellas; y como éste es un recelo de mi discurso, no le pongo en los ‹despacho›s, conten[t]ándome con apuntar el recelo de que estas contrariedades no den sobrada mano a los franceses y sus parciales a inclinar al Rey a hacer alguna ‹negociación› con Francia, pues la desunión con su reino es el fin de los franceses y de los dos o tres primeros ministros, porque saben esto[s] que, unidos el Rey y reino, o no se harán ‹negocio›s o no serán mantenidos; y como lo justo y lo injusto se hace aquí a fuerza de dinero, [es] menester ceder a la diferencia que hay en esto entre nosotros y los franceses.
>
> Y lo que más me admira es que, siendo la desunión el ‹…› de Francia, y el mayor riesgo de que se le junte este Rey contra ellos, sean los ‹holandeses› que más fomentan la irritación del pueblo. Y yo he comenzado a tener algunas sospechas de la brevedad con que han hecho partir a ‹Holanda› al marqués de Albeville, y de la disimulación de o[t]ro caballero que ha ido con él, que no sea para pasar a Hanover; y sólo lo digo a V.E., porque nunca tengo por conveniente referir sospechas que sólo tienen ‹fundamento?› los que ofrece la imaginación; pero procuraré tener más claridad para el correo que viene.

**English**

> As to the ‹news› contained in the enclosed paper, I will tell Your Excellency that, although everyone in one party and the other strives to say, and even assures us, that there will be no rebellion, I have begun to suspect one, because the people are ‹general›ly opposed, and here more than elsewhere it is they who have always ruled, both in the evil of beheading the King and in the good of restoring his son; and as disaffection is ‹general› throughout the kingdom, so too will sedition be, if it comes; and I do not know whether, in matters of religion, the King will find his army as he would in those of disobedience and contrary to the laws. Consider, Your Excellency, what I may fear, with my creditors discontented and unpaid.
>
> I do not know whether the King comes to fear this, both because of his intrepidity and because, outside matters of ‹war?›, of the disposition of navy and army, in which no one else has a hand, in the rest he is wont to be influenced, not being so well versed in them; and as this is a misgiving of my own reasoning, I do not put it in the ‹dispatch›es, contenting myself with noting the fear that these difficulties may give too free a hand to the French and their partisans to incline the King to make some ‹negotiation› with France, since disunion with his kingdom is the aim of the French and of the two or three first ministers, because they know [this]: that, with King and kingdom united, ‹business› either will not be done or will not be upheld; and as both the just and the unjust are done here by dint of money, [it is] necessary to yield to the difference that there is in this between us and the French.
>
> And what astonishes me most is that, disunion being the ‹…› of France, and the greatest risk being that this King may join with it against them, it should be the ‹Dutch› who most foment the irritation of the people. And I have begun to have some suspicions about the haste with which they have made the marquis of Albeville leave for ‹Holland›, and about the dissimulation of another gentleman who has gone with him, that it may be in order to go on to Hanover; and I say so only to Your Excellency, because I never think it fitting to report suspicions that have only such ‹basis?› as the imagination offers; but I shall try to have more clarity for the next mail.

### Second passage (ff. 23r-23v)

**Spanish**

> Y con esta ocasión, lo que se va mejorando la inclinación de esta Reina [h]acia nosotros; y yo quisiera que esto se atendiera, y que no perdiésemos el medio del marqués Cataneo, que la domina y la maneja muy según su genio. Y como dos correos ha dije en un recuerdo que hice para la compañía del ‹conde?› su hijo, más ‹bien?› ha de recibir el ‹Estado?› de Milán, incomparab[le]mente, de la dirección de esta Reina que puede recibir de da[ñ]o en el peso de una compañía más. Y si la nuestra quisiese con esta ocasión trabar una ‹correspondencia› familiar de las cosas de aquí, con pretexto de la religión y d[e los] accidentes del preñado, sé que lo agradeciera, y que [im]portara, porque no le falta alguna temilla sobre el modo de la Delfina.

**English**

> And on this occasion, how the inclination of this Queen towards us is improving; and I should like this to be attended to, and that we should not lose the channel of the marquis Cataneo, who dominates her and manages her very much according to her temper. And as I said two mails ago, in a reminder that I wrote for the company of the ‹count?› his son, the ‹State?› of Milan stands to receive incomparably more ‹good?› from the guidance of this Queen than it can receive of harm from the burden of one more company. And if ours were willing, on this occasion, to strike up a familiar ‹correspondence› about affairs here, on the pretext of religion and of [the] accidents of the pregnancy, I know that she would be grateful for it, and that it would matter, because she is not without some little fixation about the manner of the Dauphine.

With commentary and notes: [reading in English](lectura_carta_1687.en.md) · [reading in Spanish](lectura_carta_1687.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **syllabic cipher with homophones and a nomenclator**, worked by hand, of the kind used by Spanish embassies. Each sign stands for a letter, a syllable or a whole word, and nearly always has the same value. *Homophones* means that the commonest letters have several signs, to hide how often they occur. The *nomenclator* is the list of words that have a number of their own.

**What the key is.** It is a table of equivalents, not a secret word. We have not found it written down anywhere: it has been **reconstructed** from the letter itself. This is how it works (~~struck through~~ means that the sign has a bar across it):

![A line of the letter with the value of each sign written underneath: "do a tener algunas sospechas de"](docs/img/pruebas/039_clave_ejemplo.jpg)

*Folio 22r, line 10: "[he comenza]do a tener algunas sospechas de" ("I have begun to have some suspicions about"). In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the values added.*

**1. Syllables: another consonant, the same vowel.** The syllable is written with a consonant that, in most rows, is the previous one in the alphabet: for *ca* one writes *ba*; for *de*, *ce*; for *te*, *se*. Cells with "–" do not occur in the letter.

| Written with | a | e | i | o | u |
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

The "p" row stands for *ca, que, qui, co, cu*, but the secretary also uses it for *ce* and *ci*. Barred "c" is read the other way round, with the vowel first: <s>ca</s> is *al* and <s>ce</s> is *el*.

**2. Single letters.** The low numbers run almost in alphabetical order: 2 is *a*, <s>4</s> is *c*, <s>5</s> is *d*… up to <s>22</s>, which is *y*.

| Letter | Signs |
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

**3. Common groups, with numbers from 55 to 78:** 55 *ja*, 56 *je*, 58 *jo*, 59 *ju*, <s>60</s> *an*, <s>61</s> *en*, <s>62</s> *in*, <s>63</s> *on*, 64 *un*, <s>64</s> *un*, 65 *as*, 66 *es*, <s>66</s> *es*, 68 *os*, <s>69</s> *on*, 70 *lla*, 71 *lle*, 75 *cha*, 78 *cho*.

**4. Whole words.** The three-figure ones are in alphabetical order (of the Spanish words); several doubtful ones were proposed with the help of that order: <ins>A</ins> *Rey*, <ins>B</ins> *Reina*, <s>67</s> *algun*, 85 *‹general›*, 94 *‹Holanda›*, 95 *‹holandeses›*, 99 *‹guerra?›*, 108 *‹conde?›*, 112 *‹correspondencia›*, 118 *‹despacho›*, 122 *Francia*, 123 *franceses*, 125 *fuerza*, 200 *marqués*, 206 *ministro*, 207 *materia*, 210 *‹negociación›*, 212 *‹negocio›*, 215 *novedad*, 218 *ocasión*, 248 *siempre*, 249 *también*, 252 *todo*, 254 *V.E.*, din *‹fundamento?›*, <s>lo</s> *‹bien?›*, <s>zo</s> *‹Estado?›*.

**5. Signs with no value.** ‹<s>36</s>›, <s>65</s>, ‹<s>h</s>›, ‹<s>m</s>›, <s>o</s> appear to be fillers (doubtful ones between ‹ ›). The sign <s>72</s> is still unread.

**How secure it is.** Between ‹ ›, doubtful values; with a question mark, conjectures. The table was settled on the first passage and worked on the second, which had been set aside (test 39). Nearly all the syllables and the commonest letters rest on several places; a good many whole words occur only once and are deduced from the context. The full table, with how often each sign occurs and how secure it is, is in [`tabla_1687_v3.csv`](resultados/tabla_1687_v3.csv) (in Spanish).

**How it was found.** The key to some letters by Ronquillo from 1675, published by [Miguel Vázquez-Prada Baillet](https://doi.org/10.5281/zenodo.25240937), does not work for this letter (test 37), but it is arranged in rows of syllables. That idea was tried here, and it worked (test 38).

<!-- /clave -->

## Recent changes and conclusions

*Newest first. Earlier sections are kept below, as they were written.*

---

### The key and the cipher system · 25 December 2026

![A line of the letter with the value of each sign written underneath: "s franceses y sus parciales a inc-"](docs/img/pruebas/039_clave_franceses.jpg)

*Folio 21v, line 10: "[a lo]s franceses y sus parciales a inc[linar]" ("to the French and their partisans to incline"). 123 stands for a whole word, "franceses". In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the values added.*

- **This page now explains the key and the system** ([see the section](#the-key-and-the-cipher-system)): it is a syllabic cipher with homophones and a nomenclator.
- **There are no new values.** It is the same table as in the second edition, which until now was only in a data file.

---

### The text, in Spanish and English · 25 December 2026

![End of a line of the letter with the value of each sign written below: "del marqués Catane-"](docs/img/pruebas/039_cataneo.jpg)

*Folio 23r, line 6: "…del marqués Catane[o]", "of the marquis Cataneo". In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the values added.*

- **The enciphered part is in both languages** on this page and in the annotated reading, [in English](lectura_carta_1687.en.md) and [in Spanish](lectura_carta_1687.md).
- **How much can be read.** Of 530 words, 94.7% carry no mark of doubt. If the 18 that come from whole-word signs worked out from context alone are also counted as doubtful, it is 91.3%.
- **Two amendments that had not been marked** now are: "incomparab[le]mente" and "[im]portara".

---

### Second edition of the reading, and earlier work · 25 December 2026

![Start of a line of the letter with the value of each sign written below: "menester ceder a"](docs/img/pruebas/039_edicion_ceder.jpg)

*Folio 22r, line 1: "menester ceder a [la diferencia]", "necessary to yield to [the difference]". In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the values added.*

**In one sentence:** we have found nobody who read it before, and of the ten missing signs only one is left without a proposal.

- **Earlier work.** The [Cyphersolver](https://cyphersolver.com/solve/11988.html) catalogue lists it as open (no. 11988). The Ronquillo letters that others have read date from 1675 to 1678.
- **Four signs with a proposed value.** *Novedad* (news) is probable; *despacho* (dispatch), *negociación* (negotiation) and a filler sign at the end are doubtful.
- **Five conjectures,** from the sense alone: *guerra* (war), *conde* (count), *bien* (good), *Estado* (State) and *fundamento* (basis). They do not count as readings.
- **One obscure passage solved:** "menester ceder a la diferencia", "necessary to yield to the difference".
- **The marquis Cataneo** is very probably Giovanni Francesco Cattaneo, who wrote from London to the Duke of Modena, the queen's brother ([Bravo Lozano, 2017](https://cultureandhistory.revistas.csic.es/index.php/cultureandhistory/article/view/115/391)).

**What cannot be claimed.** That we are the first: a deciphered copy may exist in an archive or a book. None of the ten signs can be checked, because each occurs only once.

---

### Tests 37 to 39 and the reading · 25 December 2026

![Two lines of the letter with the value of each sign written below: "caballero que ha ido con él, que no sea para pasar a Hanover"](docs/img/pruebas/037_039_hanover.jpg)

*Folio 22r, lines 14 and 15: "…a gentleman who has gone with him, may not be in order to go on to Hanover". In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the values added.*

**In one sentence:** the table is arranged in rows of syllables; with that clue it has been found, and the letter can be read.

- **The Ronquillo key of 1675 is not the one of this letter,** but it taught us something decisive: its syllables go in rows, *ra, re, ri, ro, ru* (test 37).
- **The 1687 table goes in rows too.** Where *ba, be, bi, bo* is written, one must read *ca, ce, ci, co*. The signal is almost eight times what was required (test 38).
- **The table works where nobody had looked.** It was settled on the first passage and checked only once on the second: it keeps 90% of its advantage, against 43% for false tables (test 39).
- **It can be read.** 95% of the signs have a secure value and only ten remain unread. The text, line by line, is in the [annotated reading](lectura_carta_1687.md).
- **It fits the history.** It names the marquis of Albeville, English envoy at The Hague, and a pregnancy that matches that of Queen Mary of Modena, announced that same December.

**Predictions that failed.** None of the sealed ones. But test 38 said that the numbers do not go in rows, and it was seen afterwards that some of them do.

**What cannot be claimed.** That the reading is exact word for word, or that we are the first to read it. No expert has reviewed it. Tests 32 to 36 were prepared and have not been run.

---

### Tests 22 to 31 · 25 December 2026

![Three lines of cipher with three boxes: "yo" in red, "66" in blue and "252" in green](docs/img/pruebas/022_031_tres_formas.jpg)

*Folio 21r. The three shapes of sign we compared: syllables (red), low numbers (blue) and three-digit numbers (green). Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the marks added.*

**In one sentence:** finding the table does not require knowing what each sign stands for; it would be enough to know what kind each one is (letter, syllable, word or nothing), and we do not know that yet.

- **Knowing the kind is the great help.** In control texts the search goes from getting 5% right to 61%, and to 35% if the kind is known for only half of the signs (test 30).
- **The shape does not tell it in any simple way.** Supposing that written syllables stand for syllables, low numbers for letters and three-digit numbers for words gives no table (test 31).
- **There are scattered hints.** Written syllables are used more like syllables than numbers are (test 28), and the numbers seem to have been assigned in some order (test 27).
- **Four deciphered lines would help a great deal,** for instance in an archive copy: some three quarters of the text would come within reach (test 22).
- **A similar key would be recognised** almost always if half of its signs are right, and a little less than half of the time if a quarter are (tests 23 and 29).
- **The letter seems to have few signs without value,** since none stands out (test 26).

**Predictions that failed.** That of test 26, and part of those of tests 22, 28 and 30.

**What cannot be claimed.** What the letter says, nor what kind any particular sign is. The second passage has still not been opened.

---

### Tests 12 to 21 · 25 December 2026

![Three lines of cipher; in the middle one, a red box marks "ce" with a bar and a blue one, right beside it, "ce" without it](docs/img/pruebas/012_021_ce_con_y_sin_raya.jpg)

*Folio 21r. In red, "ce" with a bar; in blue, "ce" without it. They are two different signs, and the letter reads better when they are noted separately. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the
marks added.*

**In one sentence:** we now know what kind of table the letter seems to have, and also why it is so hard to find it from this letter alone.

- **The table seems to consist of letters, two-letter syllables and a good number of whole words.** It is very unlikely to have three-letter syllables such as "bra" or "con" (test 17).
- **No table that holds up has emerged,** not even with six times more searching (tests 12 and 21).
- **That is usual with a table of this kind.** In 10 of 14 control texts, some false table sounds better than the true one, and only 3 are solved (test 18).
- **What would help most is a clue from outside.** Knowing a quarter of the table makes it possible to get 70% of the rest right (test 19). Having more letters should help too, but our search cannot yet make use of them
  (test 20).
- **The second passage has still not been opened** (test 13).

**Correction.** In the previous publication we said that knowing 10% of the signs was enough, and that there were reasons to think the letter could be solved. That was too optimistic: it held for simpler tables. With tables like the
letter's, 10% gives 40% of the rest right, and 25% gives 70%.

**Predictions that failed.** Those of test 12, and part of those of tests 14, 16 and 17.

**What cannot be claimed.** What the letter says, nor that it is in Spanish: Spanish comes first, but by less than required (test 14). The control tables are invented and their Spanish is that of *Don Quixote*.

---

### Tests 2 to 11 · 25 December 2026

![Folio 21r with two red boxes: the same group of five signs appears in the first line and in the eleventh](docs/img/pruebas/002_011_grupo_repetido.jpg)

*Folio 21r. The same group of five signs appears twice, as a word or part of a phrase would. We do not know what it says. Photo: Biblioteca Nacional de España, Mss/9400, CC BY 4.0; cropped, with the marks
added.*

**In one sentence:** the cipher behaves like real text, written with a complex syllabic table, and there are reasons to think it can be solved.

- **The signs repeat in groups, as words do.** There are 38 pairs of three-sign groups; chance would give one (test 3).
- **The bar changes the sign.** "ce" and "ce" with a bar are two different signs. The dot shows no effect (test 4).
- **A single table is used** throughout the first passage (test 5).
- **A little help would be enough.** In control texts, knowing 10% of the signs makes it possible to get 92% of the others right (test 11).

**Corrections.** With test 6 we said that 865 signs are not enough. That was too strong: what is not enough is our first search. Test 10 put one simple table above the threshold, but the comparison was too
easy and, once made fairer, it did not hold up.

**Predictions that failed.** Part of tests 2 and 11, and the main one of tests 7, 8, 9 and 10. All of them are in the report.

**What cannot be claimed.** What any sign means. Nor that the table is exactly of the kind assumed: it is the closest of five, and only just.

---

### Test 1 · 25 December 2026

![Chart with a real example of each type of sign and its code](figuras/cartilla_signos.png)

*The codes used for the transcription. A hyphen marks the bar and a full stop marks the dot. They describe the shape, not the meaning. Photos: Biblioteca Nacional de España, Mss/9400, CC BY 4.0;
cropped and enlarged.*

**In one sentence:** the cipher is legible and two readings give almost the same result, but the second is only half done.

- **They agree on 502 of 509 signs.** The minimum to go on was 90%, and chance would give 2%.
- **Where neither reader was in doubt, they agree on 498 of 499.**
- **The bar is almost never disputed:** 99.8% agreement. It does not look like a deletion.

**What did not go to plan.** An automatic safety filter stopped the readers midway, and no attempt was made to get around it. The whole cipher has at least one reading; 40 of the
91 lines have two. The reading by a different model could not be done.

**Predictions that failed.** Two of the four that could be checked: the dot agrees slightly more than the sign, not less, and the disagreements are not mostly between numbers.

**What cannot be claimed.** That the reading is correct, only that it is repeatable. And nothing about what the letter says.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Do two independent readings of the cipher agree? | **Yes, on 98.6% of the signs**, in the 40 lines that have two readings |
| 2 | What kind of table does the cipher look like? | **One of syllables with repeated letters, words and nulls**, though only just; 147 different signs |
| 3 | Are there groups that repeat like words? | **Yes**: 38 pairs of three-sign groups, when chance would give 1 |
| 4 | Do the bar and the dot change the sign? | **The bar does**; the dot shows no effect |
| 5 | Is the same table used from beginning to end? | **Yes**, no change is seen in the first passage |
| 6 | Are 865 signs enough to find the table? | **Not with our first search**: it gets 21% right in the controls. Test 11 suggests the search fails, not the data |
| 7 | Is the table ordered? | **There is an order by vowels**, against our prediction; by consonants it is not clear |
| 8 | Do syllables, numbers and letters play different roles? | **Not that we can see**, against our prediction |
| 9 | Are there different signs with the same value? | **Undecided**; a sign and the same one with a bar do not seem to be |
| 10 | Does a syllable stand for itself, or for a simple change? | **Nothing that holds up**: one table passed the threshold but did not survive review |
| 11 | What would help more, more letters or part of the table? | **Knowing 10% of the signs is enough** to get 92% of the rest right, but only with simple tables; test 19 corrects this |
| 12 | Does the new search find a table for the letter? | **No**: the score falls short of the threshold and the best tables disagree with each other |
| 13 | Does that table work on the reserved passage? | **Not opened**, because test 12 did not pass |
| 14 | Is it closer to Spanish, Italian or Latin? | **Undecided**: Spanish comes first, by less than required |
| 15 | Does it read better with bars, without them or with dots? | **With bars and without dots**, as in test 4 |
| 16 | What difficulty would prevent solving it? | **Three-letter syllables and whole words**, which our search does not know |
| 17 | Which tables give a spread of signs like that of the letter? | **Letters, two-letter syllables and some 127 whole words**, with a wide margin; three-letter syllables, very probably not |
| 18 | With a table like the letter's, does the true one sound best? | **Seldom**: a false one wins in 10 of 14 controls |
| 19 | How much of the table would have to be known to read the rest? | **A quarter**, to get 70% of the rest right |
| 20 | How many signs would be needed? | **No firm answer**: with 5,000 no better false table appeared, but the search did not find the true one either |
| 21 | With six times more searching, does a table for the letter emerge? | **No, again** |
| 22 | How much deciphered text would be needed to read the rest? | **About four lines would help a great deal**: what they cover plus what is then guessed right comes to some three quarters of the text |
| 23 | Would we recognise a key similar to that of the letter? | **Only if much of it is right**: with half the signs, 97% of the time; with a quarter, 34% |
| 24 | Do any signs prefer the beginning or the end of the line? | **None seen** |
| 25 | Do some signs cluster in certain parts of the letter? | **No**; they are spread as in an ordinary text |
| 26 | Can the signs without value be pointed out? | **None stands out**; there may be few of them |
| 27 | Are the numbers in order? | **On the whole, yes**, but without much detail: the three-digit ones are all rare, like words in a list |
| 28 | Can we tell what kind of value each sign has? | **In part**: 21 of 56 frequent signs look like syllables with confidence; the rest are not known |
| 29 | Is a similar key easier to recognise with a sturdier score? | **Yes, somewhat**: if a quarter of it is right, 46% of the time |
| 30 | How much would it help to know the kind of value of each sign? | **A great deal**: accuracy goes from 5 to 61% |
| 31 | If the shape of a sign told its kind, would a table for the letter emerge? | **It does not**, at least with the simplest relation |
| 37 | Does the 1675 Ronquillo key fit this letter? | **No**: it is another table. That one goes in rows: *ra, re, ri, ro, ru* are consecutive numbers |
| 38 | Does the table of the letter go in rows, like the 1675 one? | **Yes, very clearly**, for the written syllables. A provisional table emerges that gives running Spanish |
| 39 | Does the settled table work on the reserved passage? | **Yes**: it keeps 90% of its advantage and gives a value to 88% of the signs |

## What comes next

1. Have the reading reviewed by an expert in palaeography or in the period.
2. Confirm the ten signs that occur only once and the doubtful words, if possible with other Ronquillo letters written with the same table.
3. Check names and events against historical sources: Cataneo's son, the journey of Albeville, and Hanover.
4. Complete the second reading of the 51 lines that have only one, ideally with a human reader, and review the seven disagreements.

## Limits

- 654 of the 1,163 signs have a single reading.
- Both readers are the same model and may share errors.
- On three pages the inner margin cuts off some line endings.
- The search for earlier readings was made only online. It has not been verified whether a deciphered copy exists in some archive.
- The controls are passages of *Don Quixote* written with invented tables; diplomatic letters of 1687 may behave differently.
- The second passage has already been used to check the table and cannot serve as a test again. Later corrections are editing of the text.

## Where to read the results

The working documents are in Spanish, except the annotated reading, which is in both languages.

| File | Contents |
|:---|:---|
| [`lectura_carta_1687.en.md`](lectura_carta_1687.en.md) | **Annotated reading** of the enciphered part, in English |
| [`lectura_carta_1687.md`](lectura_carta_1687.md) | The same reading in Spanish, with the line-by-line version |
| [`resultados/tabla_1687_v3.csv`](resultados/tabla_1687_v3.csv) | The table of signs, with how secure each value is |
| [`informe_carta_1687.md`](informe_carta_1687.md) | Working record: page-by-page description, tests and decisions |
| [`resultados/transcripcion_reunida.csv`](resultados/transcripcion_reunida.csv) | The 1,163 signs, with each reading and its status |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Transcription rules |
| [`docs/pruebas.csv`](docs/pruebas.csv) | Index of the tests |
| [`resultados/`](resultados/) | Results, with their checksums in `SHA256SUMS` |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photographs: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11; for the crops, also numpy, Pillow and PyMuPDF. The photographs are not included: download them from the BNE viewer following
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) and save them in `datos/raw/`.

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/verificar_resultados.py . repetir 1
python3 -I analisis/recortar_lineas.py .
```

The first two do not need the photographs. Repeating test 37 requires the 1675 key, and tests 2 to 31 and 37 to 39 require the control texts listed in `datos/PROCEDENCIA.md` and the numba library; test 28 also needs scikit-learn. The readings themselves were made by a model looking at the images, so no script repeats them.

## Credits

- Photographs: Biblioteca Nacional de España, *Papeles históricos*, Mss/9400, images 22 to 29
  ([record](https://bnedigital.bne.es/bd/card?id=3b15ff3d-8865-4419-910d-b51a1308a08d)), CC BY 4.0.
- The 1675 key that gave the idea of the rows: Miguel Vázquez-Prada Baillet, [Zenodo](https://doi.org/10.5281/zenodo.25240937), CC BY 4.0.
- The lead that part of the letter is enciphered comes from the [cyphersolver](https://github.com/dbourdeau/cyphersolver) catalogue (entry 11988).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, text, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
