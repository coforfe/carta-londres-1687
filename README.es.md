# La carta de Londres de 1687: un estudio reproducible

[English](README.md) · **Español**

> **Estado: transcrita una vez toda la parte cifrada, y casi la mitad dos veces.** Nada está leído ni descifrado.

**Ir a:** [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) ·
[Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 25 de diciembre de 2026, tras la prueba 1.*

En diciembre de 1687 Pedro Ronquillo, embajador español en Londres, escribió al conde de Oropesa. Parte de la carta va en castellano corriente y parte en la
escritura cifrada que usaban las embajadas. Se conserva en la Biblioteca Nacional de España (Mss/9400, ff. 20-26v). No conocemos ninguna lectura publicada de la
parte cifrada, aunque la búsqueda no ha sido exhaustiva.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a ese texto del siglo XVII.

![Página de la carta: dos líneas en castellano y, a mitad de la tercera, empiezan las sílabas y los números](docs/img/resumen/1_de_claro_a_cifra.jpg)

*Folio 23r. El recuadro marca dónde se pasa de la escritura corriente a la cifra, justo después de «la entrada en Roma del marqués de Labardín». Foto: Biblioteca Nacional de
España, Mss/9400, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **Hay 1.163 signos cifrados en 91 líneas**, repartidos en siete páginas seguidas y dos pasajes separados.
- **Mezcla sílabas, números y signos sueltos**, con letra clara. Muchos llevan una raya encima, que parece formar parte del signo.
- **Se puede transcribir de forma repetible.** Dos lecturas independientes coinciden en el 98,6 % de los signos, en las 40 líneas donde se han podido comparar (prueba 1).
- **La carta no trae la solución escrita** en las páginas vistas.

### Lo que no sabemos

- **Qué dice.** No se ha probado ninguna clave.
- **Si sirve la clave de otras cartas de Ronquillo** de 1675, publicada por otro investigador.
- **Cuánto fallan nuestras lecturas.** Las dos son del mismo modelo de Claude; falta la de una persona.

Es un proyecto hermano de las [pruebas del manuscrito Voynich](https://github.com/coforfe/voynich-decipherment-tests) y del
[Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), con el mismo método: controles, predicciones selladas antes de comprobarlas y procedencia de
cada archivo externo.

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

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
| 6 | ¿Bastan 865 signos para encontrar la tabla? | **No, si es de las complejas**: en los controles se acierta el 21 % |

## Lo siguiente

1. Completar la segunda lectura de las 51 líneas que solo tienen una, a ser posible con una persona.
2. Corregir el protocolo, al que le falta el código de una letra, y revisar los siete desacuerdos.
3. Preparar la primera tanda de pruebas sobre el primer pasaje. El segundo queda reservado para comprobar cualquier clave.

## Límites

- 654 de los 1.163 signos tienen una sola lectura.
- Los dos lectores son el mismo modelo y pueden compartir errores.
- En tres páginas el margen interior corta algunos finales de línea.
- No se ha verificado si existe una copia descifrada en algún archivo, ni si alguien la ha leído ya.
- Aquí no se proponen lecturas de palabras sueltas. Una lectura solo contará si la misma clave funciona en el pasaje que no se usó para obtenerla.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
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

Los dos primeros no necesitan las fotos. Las lecturas en sí las hizo un modelo mirando las imágenes, así que no se repiten con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Papeles históricos*, Mss/9400, imágenes 22 a 29
  ([ficha](https://bnedigital.bne.es/bd/card?id=3b15ff3d-8865-4419-910d-b51a1308a08d)), CC BY 4.0.
- La pista de que la carta tiene una parte cifrada viene del catálogo [cyphersolver](https://github.com/dbourdeau/cyphersolver) (entrada 11988).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
