# Workshop Build Plans (mercado inglés) — la tanda de Plans d'Atelier, en inglés

> La **misma tanda** de [[plans-atelier-fr]], en inglés americano. Pedido de Santiago del 29/11/2026, después de Solar Studio: *"ahora vamos a hacer la que hicimos ayer de Plans, en inglés también"*. Mismo formato, mismas escenas, mismos 6 ganchos: cambia el idioma, la moneda y las unidades.

## Lo particular de este pase: el inglés es el idioma de ORIGEN
A diferencia de [[solar-studio-en]], acá el ganador (`shoptools.creativodigital.shop`, **Workshop Equipment Build Plans**, US$ 27) **ya corre en inglés y en ese mismo mercado**. Eso cambia dos cosas:
- **El material de la landing no hay que traducirlo**: las 4 páginas del plano P15 y las 6 tapas de tomo se rehicieron desde los PNG originales (`ref/ws3-*`), no desde los traducidos al francés. Lo único que se reemplaza es **la marca**.
- **El nombre no puede ser la traducción literal**, porque sería el del ganador. Santiago eligió **Workshop Build Plans** (sobre *Workshop Equipment Build Plans* y *Shop Tool Build Plans*).
- **Moneda y unidades vuelven al original**: dólares (martillo pilón a 15 000 USD, prensa de 24 t hasta 6 000 USD) y **pulgadas + milímetros**, no los milímetros solos del pase francés.

## Tanda 1 (29/11): los 6, un gancho distinto cada uno
| # | Gancho | Dur. |
|---|---|---|
| 1 | precio ancla: *A power hammer sells for fifteen thousand dollars* | 27,9 s |
| 2 | precio ancla: *A twenty-four-ton forging press costs up to six thousand dollars* | 27,1 s |
| 3 | identidad: *Your welder can build every tool in this shop* | 23,6 s |
| 4 | orden: *Stop buying your shop tools. Build them.* | 21,8 s |
| 5 | plata: *What if your shop paid you back this month?* | 19,8 s |
| 6 | historia: *Saturday morning I had a pile of steel offcuts* | 21,9 s |

- Guiones EN + ES: `OUTPUTS/2026-11-29-workshop-build-plans-en-guiones.md`. Videos: `~/Desktop/workshop-build-plans/anuncios/29-11 - N … (EN).mp4`.
- **Scripts nuevos:** `en_paginas_atelier.py` (páginas y tomos con nuestra marca) y `escenas_atelier_en.py` (tablet, grilla, placas y pastillas, con los textos sacados del JSON en vez de hardcodeados). El editor es el mismo `edit_atelier.py`; los planes salen de los franceses cambiando **voz, guion, `lang` y las palabras de los anchors**.
- **B-roll:** el mismo pool de 292 clips del pase francés, montado por symlink. No se bajó un clip nuevo.

## Lo que se aprendió acá
- ⭐ **2026-11-29 · El mockup de un pack se re-titula por código, no hace falta ChatGPT.** El pase francés mandó el PNG del hero a editar a mano; acá el título de tres líneas (*WORKSHOP / EQUIPMENT / BUILD PLANS*) se borró y se redibujó en dos con Bodoni 72 Bold, relleno plateado vertical, sombra y **1,81° de inclinación medidos sobre la raya naranja de la tapa**. En el lomo se tapó *EQUIPMENT* y se escribió *BUILD* rotado. Receta en `/tmp/mk_wbp.py`, copiada a la carpeta de la oferta.
- 🐞 **2026-11-29 · Un título apretado no se arregla moviendo píxeles.** El primer intento fue borrar la línea del medio y subir *BUILD PLANS*: las dos líneas del original **se tocan** (ninguna fila entre ellas queda limpia), así que siempre quedaba el fantasma de *EQUIPMENT*. Se midió fila por fila antes de insistir. Y el relleno de fondo: **ni franja repetida (bandea) ni inpaint+blur (el blur arrastra el brillo de la letra de arriba hacia adentro de la máscara)** — lo que funciona es el **perfil de color por columna** de una franja limpia, más ruido gaussiano de 1 px.
- 🐞 **2026-11-29 · Los arrays de zsh empiezan en 1 y eso corrió los nombres de los seis videos.** `names=("" "a" "b" …)` deja `names[1]=""`: el V1 se copió a un nombre vacío y los otros cinco salieron con el nombre del anterior. Se detectó comparando el **tamaño** de cada archivo con el del render. En una entrega, el renombrado se hace con una línea explícita por archivo.
- **La voz americana del 3.8 quedó en 145-160 Hz**, contra 162-176 del pase francés y 130-154 del ganador. Mejor que el francés, un poco más fina que ellos; el 3.1 tenía la cuota del día agotada.

## Preguntas abiertas
- Falta landing y producto en inglés con el nombre **Workshop Build Plans**.
- ¿Se corren también los dos formatos cortos de 15 s (DCO) con la pastilla de temporada? Las escenas `pastille_D/E` y `fin_D/E` ya están generadas en inglés.

## Relacionado
[[plans-atelier-fr]] · [[solar-studio-en]] · [[tesoro-del-soldador]] · [[herrero-de-finde]] · [[internacionalizacion]] · [[guiones-y-anuncios]]

## Fuentes
- `~/Desktop/plans-atelier-fr/` (tanda francesa del 28/11, material de origen).
- Pedido de Santiago del 29/11/2026.
