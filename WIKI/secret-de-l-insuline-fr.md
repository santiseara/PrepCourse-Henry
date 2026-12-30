# Le Secret de l’Insuline (FR)

> Secreto de la Insulina en francés, 16,90 €. Quiz de 28 pantallas terminado el 30/12/2026. Tienda creada con el quiz en vivo; 8 ebooks provisorios de la IA de Impul listos y pospagos activos. Palabra clave: **INSULINE FR**.

## Ideas clave
- Origen: `insulina-latam.impultienda.ar` (no está en el panel de Santiago). Mismo motor React, diseño y animaciones; sin su rastreador ni su CDN.
- Entrega: `~/Desktop/secret-insuline-fr/landing/secret-insuline-quiz.txt` (~850 KB, imágenes adentro). Scripts: `OUTPUTS/scripts-quiz/secret-insuline-fr/`.
- El checkout es `/checkout`; el precio en euros está en `QUIZ_CONFIG`. En Impul se carga en US$.

## Tienda (30/12/2026)
- ✅ `secret-insuline-fr.impultienda.ar` «🇫🇷 (SI) Le Secret de l’Insuline», creada a mano en francés. Quiz en vivo: 28 pantallas, 0 imágenes rotas, botones a `/checkout`.
- ✅ Checkout: bloque propio (`checkout-arriba.html`), botón «Payer», 30 días, sin teléfono ni barra de compradores. Precio 17,90 sin tachado.
- ✅ Principal + 3 bonos (*Les astuces pour tenir*, *40 desserts plus légers*, *20 smoothies du matin*) generados con la IA de Impul, estilo Editorial. **Provisorios:** Santiago los reemplaza por el producto definitivo. Textos: `descripciones-ebooks.json`.
- El quiz promete una **aplicación**: los ebooks no la cumplen, tiene que venir con el producto definitivo.
- `le-secret-de-l-insuline.impultienda.ar` está ocupado: ya hay una versión francesa en vivo, «Plan 3 Ingrédients», a US$ 19,90.
- Falta (de Santiago): cobro (Multidivisa; hasta entonces dice «AR$ 18»), pixel y dominio.

## Pospagos (30/12/2026)
- Control de los 8 ebooks: francés con «vous», numeración completa (21 días, 30 trucos, 40 postres, 20 smoothies, 40 pedidos, 15 recetas, 14 cenas, 28 días), sin promesas médicas ni de kilos.
- Flojo: *Menus Complets* (US$ 59,90) no trae gramos por plato y sus listas de compras van por góndola, sin cantidades. *Ventre Confort*: los platos tardan 30-40 min. Varios postres y smoothies suman la chía sin remojo previo.
- UP2, UP3, UP4 y DS2 se corrigieron para prometer sólo lo que trae cada libro. **Regla: releer el ebook generado antes de dar por buena la página que lo vende.**
- Funnel `296a231d…` «Disparar siempre», 4 UP en TSL + 4 DS con ruleta, precios internacionales de siempre. **ACTIVO** (se prendió solo al terminar los ebooks). Página de gracias en francés. Demo recorrida rechazando todo.

| N.º | Producto | UP US$ | DS US$ |
|---|---|---|---|
| 1 | L’Assistante Menus (40 pedidos para copiar en una IA) | 59,90 | 35,90 |
| 2 | Ventre Confort (15 recetas de 5 minutos, panza hinchada) | 39,90 | 23,90 |
| 3 | Soirées Légères (14 cenas y rutina de noche) | 20,90 | 14,90 |
| 4 | Menus Complets 3 Ingrédients (28 días) | 59,90 | 29,90 |

- Sin «valor normal» en la línea legal: esos productos nunca se vendieron a otro precio, y en Francia el monto se muestra convertido.
- Textos y armador: `ups.py`, `descripciones-upsells.json`.
- Aprendizaje: con ebooks en cola, «Generar todos» queda bloqueado; se lanza cada uno con *Generar con IA → Editorial → Generar*.

## Qué cambia respecto del original
- Afuera: «cambian el Ozempic», «hace lo mismo», médica, noticia falsa, 87,4 %, +12.847 mujeres, kilos en 21 días, diagnósticos inventados, testimonios inventados, cupos falsos.
- En su lugar: recetas con fibras, dato Obépi-Roche 2020 (47,3 %), ritmo de 0,5 kg por semana, IMC real, tope de peso deseado en IMC 20 y aviso médico.

## Preguntas abiertas
- ¿Hay testimonios reales para la pantalla 26?
- La receta prometida en el quiz es avena, chía y manzana: el producto tiene que coincidir.

## Relacionado
[[secreto-de-la-insulina]] · [[quizzes-reglas-de-armado]]
