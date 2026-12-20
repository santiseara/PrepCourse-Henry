# My Little Book (cuento personalizado, EN)

> Clon en inglés de «Mi Cuentito» (página 1045141158674057): un libro infantil donde el nieto es el protagonista, con su nombre, su pelo y sus ojos. Se cobra **US$ 17**. Primera tanda de 10 videos armada el 16/12/2026. Palabra clave: **MY LITTLE BOOK** (Santiago también le dice «la de los viejos»).

## Ideas clave
- El que compra es el **abuelo o la abuela**, no el padre. El dolor: regalan y el nieto ni lo mira.
- **Molde:** nunca sé qué regalarle → más juguetes y pantallas no dejan nada → un libro donde el héroe es él → «Abuela, ¿ese soy yo?» → ahora lo pide todas las noches → Learn More. Sin precio.
- Dos formatos: voz en off con sus visuales (animación 3D y escenas reales) y abuelo a cámara con el libro en la mano.

## Detalles / notas
### Tanda 1 (16/12/2026)
| # | Anuncio | Formato | Original |
|---|---|---|---|
| 1 | La abuela que recuerdan (navideño) | voz en off | 018 |
| 2 | El comienzo de una historia | voz en off | 016 |
| 3 | Nieta de menos de diez (se ve un arbolito) | voz en off | 023 |
| 4 | No abrió mi regalo (navideño) | voz en off | 066 |
| 5 | Los padres te lo van a agradecer | voz en off | 035 |
| 6 | Abuela, mirá esto | avatar | 000 |
| 7 | Abuelo, leémelo otra vez | avatar | 001 |
| 8 | Tres cosas que nunca le regales | avatar | 014 |
| 9 | Ahora tiene dos | avatar | 015 |
| 10 | Un regalo que nadie más tiene (navideño) | avatar | 005 |

- Finales: `~/Desktop/my-little-book/anuncios/`. Drive: *Ebook My Little Book (INGLES) / Videos terminados*.
- Los de avatar llevan la pastilla «Dramatization».
- Banco para reemplazar los navideños: 033 Valentina, 040 tres nietos, 049 carta del nieto, 044 Isabela, 060 hermana mayor, 026 abuela libro azul, 041 papá.

### Lecciones del montaje
- **Tapar los subtítulos ajenos:** se borra la caja y el subtítulo propio va en una caja encima, del mismo ancho o más. Si no hay caja encima, el borrado se nota.
- **Traducir la tapa del libro en movimiento:** `tapas_mlb.py` sigue la tapa cuadro a cuadro y pega «My Little Book» con la misma perspectiva.
- **`loudnorm` se come los últimos 3 segundos** si el relleno va después. Orden: `apad` → `loudnorm` → `atrim`. `edit_mlb.py` frena si el audio sale corto.
- **Videos en paralelo, temporales propios:** con el mismo `/tmp/k.wav`, un video se llevó la frase del otro.
- **Transcribir siempre el MP4 final**, no la voz suelta: los dos errores de arriba no se veían en las hojas de contacto.

## Preguntas abiertas
- Falta producto (cómo se arma y entrega el libro personalizado), landing, tienda, cobro y pixel.
- Quedaron nombres en español en las tapas: Sofía, Benja, Mateo, Valentina, Lucía.

## Relacionado
[[guiones-y-anuncios]] · [[vsl-reglas-de-armado]] · [[santa-biblia]]

## Fuentes
- OUTPUTS/2026-12-16-guiones-my-little-book-EN.md
- OUTPUTS/2026-12-16-estado-my-little-book.md
