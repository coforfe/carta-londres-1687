# The London letter of 1687: a reproducible study

**English** · [Español](README.es.md)

> **Status: the enciphered part has been transcribed and eleven tests have been run.** A good deal is known about how the table of signs is built, but nothing has been read or deciphered.

**Go to:** [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) ·
[Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 25 December 2026, after test 11.*

In December 1687 Pedro Ronquillo, the Spanish ambassador in London, wrote to the Count of Oropesa. Part of the letter is in ordinary Spanish and part in the
cipher writing that embassies used. It is kept at the Biblioteca Nacional de España (Mss/9400, ff. 20-26v). We know of no published reading of the enciphered
part, although our search was not exhaustive.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to that seventeenth-century text.

![A page of the letter: two lines in Spanish and, halfway through the third, the syllables and numbers begin](docs/img/resumen/1_de_claro_a_cifra.jpg)

*Folio 23r. The box marks where ordinary writing gives way to cipher, just after "the entry into Rome of the marquis of Labardín". Photo: Biblioteca Nacional de España, Mss/9400,
CC BY 4.0; cropped, with the mark added.*

### What we know

- **There are 1,163 cipher signs in 91 lines**, over seven consecutive pages and two separate passages.
- **They mix syllables, numbers and single signs**, in a clear hand. Many carry a bar, which seems to be part of the sign.
- **They can be transcribed repeatably.** Two independent readings agree on 98.6% of the signs, in the 40 lines where they could be compared (test 1).
- **It behaves like real text**, written with a single table throughout the first passage: groups of signs repeat like words (tests 3 and 5).
- **It looks like a complex syllabic table**, with repeated letters, words and nulls. It uses 147 different signs in the first passage (test 2).
- **The bar changes the sign** and is not a deletion (test 4).
- **The shape of a sign does not tell what it is for:** syllables and numbers do not seem to play different roles (test 8).
- **The letter does not carry a written solution** on the pages seen.

### What we do not know

- **What it says.** No table tried gives a reading that holds up.
- **Whether the key to other Ronquillo letters** from 1675, published by another researcher, works here. In control texts,
  knowing one tenth of the signs is enough to find almost all the others (test 11).
- **How often our readings are wrong.** Both come from the same Claude model; a human reading is missing.

It is a sister project of the [Voynich manuscript tests](https://github.com/coforfe/voynich-decipherment-tests) and the
[Mute Book of the Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), with the same method: controls, predictions sealed before they are checked, and the provenance of
every external file.

## Recent changes and conclusions

*Newest first. Earlier sections are kept below, as they were written.*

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
| 11 | What would help more, more letters or part of the table? | **Knowing 10% of the signs is enough** to get 92% of the rest right in the controls |
| 12 | Does the new search find a table for the letter? | **No**: the score falls short of the threshold and the best tables disagree with each other |
| 13 | Does that table work on the reserved passage? | **Not opened**, because test 12 did not pass |
| 14 | Is it closer to Spanish, Italian or Latin? | **Undecided**: Spanish comes first, by less than required |
| 15 | Does it read better with bars, without them or with dots? | **With bars and without dots**, as in test 4 |
| 16 | What difficulty would prevent solving it? | **Three-letter syllables and whole words**, which our search does not know |

## What comes next

1. Improve the search until it solves the control texts without help. Only then will it be applied to the first passage.
2. Check any resulting table on the second passage, which is still set aside.
3. Complete the second reading of the 51 lines that have only one, ideally with a human reader, and review the seven disagreements.

## Limits

- 654 of the 1,163 signs have a single reading.
- Both readers are the same model and may share errors.
- On three pages the inner margin cuts off some line endings.
- It has not been verified whether a deciphered copy exists in some archive, or whether anyone has already read the letter.
- The controls are passages of *Don Quixote* written with invented tables; diplomatic letters of 1687 may behave differently.
- No readings of isolated words are proposed here. A reading will only count if the same key works on the passage that was not used to obtain it.

## Where to read the results

The working documents are in Spanish.

| File | Contents |
|:---|:---|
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

The first two do not need the photographs. Repeating tests 2 to 11 requires the control text listed in `datos/PROCEDENCIA.md` and the numba library. The readings themselves were made by a model looking at the images, so no script repeats them.

## Credits

- Photographs: Biblioteca Nacional de España, *Papeles históricos*, Mss/9400, images 22 to 29
  ([record](https://bnedigital.bne.es/bd/card?id=3b15ff3d-8865-4419-910d-b51a1308a08d)), CC BY 4.0.
- The lead that part of the letter is enciphered comes from the [cyphersolver](https://github.com/dbourdeau/cyphersolver) catalogue (entry 11988).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, text, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
