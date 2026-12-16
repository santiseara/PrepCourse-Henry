# Santa Biblia (Mapa de la Biblia Católica)

> Oferta clonada de la página «Santa Biblia» (mapasantabiblia.com): guía que explica los 73 libros de la Biblia católica uno por uno. Primera tanda de 10 videos en **español neutro** entregada el 16/12/2026. Palabra clave: **SANTA BIBLIA**.

## Ideas clave
- El competidor tiene **396 anuncios activos**. La Biblioteca no muestra ventas: los ganadores se dedujeron por versiones, duplicados, antigüedad, países y etiquetas UTM.
- Historias más fuertes: Cordero (49 ads), 7 libros (31), Apocalipsis (23), Yo soy (14), Macabeos (14). Las que corren también en inglés: Cordero, Apocalipsis, Magdalena y Reyes Magos.
- **Molde:** dato que contradice lo que creías → libro y capítulo → la escena en presente → cruce con Jesús o la misa → «Sin contexto, esta historia se lee y se pasa de largo» → el Mapa → «Toca más información». Sin precio.
- Frase madre de ellos: «No te faltó fe ni disciplina: te faltó el mapa».

## Detalles / notas
### Tanda 1 (16/12/2026)
| # | Historia | Voz |
|---|---|---|
| 1 | Cordero, ni un hueso | mujer |
| 2 | Reyes Magos, no dice tres | hombre |
| 3 | Apocalipsis termina en boda | mujer |
| 4 | Magdalena | hombre |
| 5 | 7 libros más | hombre |
| 6 | El centurión en la misa | hombre |
| 7 | Yo soy | mujer |
| 8 | Moisés sin cuernos | hombre |
| 9 | El pez y la moneda | hombre |
| 10 | Rezar por los difuntos | mujer |

- Finales en 1080x1920: `~/Desktop/santa-biblia/anuncios/`. Copias de 720x1280 en Drive: *Ebook Santa Biblia (ESPAÑOL NEUTRO) / Videos terminados*.
- Visual: clips de TikTok + grabados de Doré y pinturas de **dominio público animados** (zoom, polvo, luz), que es lo mismo que usan ellos.
- Editor: `OUTPUTS/scripts-vsl/edit_biblia.py` con `planes_biblia.py` (cada toma va atada a la palabra en la que entra).

### Lecciones del montaje
- El cartel del gancho no puede tapar lo que el gancho promete (pasó con los cuernos de Moisés): `gancho_y=1030` lo baja.
- Unir con el filtro `concat` y contar cuadros: el demuxer perdía cuadros y adelantaba la imagen a la voz.
- Descartar clips con texto en inglés sobreimpreso, marcas de agua y anacronismos (el Domo de la Roca en tiempos de Jesús).
- Fraunces no trae el signo «×»: escribir «por».

## Preguntas abiertas
- Falta crear producto propio, landing, tienda, precio, cobro y pixel.
- El acento neutro de las voces lo tiene que confirmar Santiago de oído.
- Banco de la próxima tanda: Última Cena en la carta de Pablo, Ana, Elías, llaves de Pedro, David, Mateo 25, Jonás, Zaqueo.

## Relacionado
[[guiones-y-anuncios]] · [[como-trabajar-con-santiago]]

## Fuentes
- OUTPUTS/2026-12-16-analisis-ads-santa-biblia.md
- OUTPUTS/2026-12-16-guiones-santa-biblia.md
- OUTPUTS/2026-12-16-descripcion-ads-santa-biblia.md
