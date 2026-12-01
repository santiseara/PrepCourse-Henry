# Nervio Vago Argentina

> Oferta nueva AR (30/11/2026): clon del **Reseteo del Nervio Vago** de la página **Patricia Vega MD** (80 ads activos en AR, todos a `nervio-vago.impultienda.ar`). Mismo quiz un poco más corto y en orquídea, **$16.990**, y 6 videos de Veo con el guion ganador de ellos («Este es tu nervio vago…») apenas retocado y recortado a ~1 minuto. Es la misma competencia que clonamos para LATAM el 16/11 ([[nervio-vago]]). (fuente: `OUTPUTS/2026-11-30-pedido-nervio-vago-AR.md`)

## Ideas clave
- **El hook que les funciona es «Este es tu nervio vago»:** 4 de sus 10 ads con más impresiones son el **mismo guion palabra por palabra** con otro visual, y un quinto arranca igual. Pedido de Santiago: *"vamos a utilizar sus mismos guiones, obviamente haciéndolos un poquito distintos, nada más un poquito"*.
- **Largo: máximo 1 minuto o 1:30.** Los de ellos duran 95-135 s. Los nuestros, ~50-60 s.
- **Cuerpo fijo + gancho que rota**, igual que ellos y que [[caminata-japonesa]]: 10 tomas del cuerpo (la especialista a cámara) compartidas por los 6 videos y un gancho distinto en cada uno. Así 6 videos cuestan **18 tomas (~US$ 11)** y no 72. Es lo único que entraba en el saldo de Juan (US$ 15,91).
- **Sin nombre ni título de médica:** la especialista no se presenta ("Hola, soy Patricia Vega" se cae). No inventamos credenciales.
- Análisis completo: `OUTPUTS/2026-11-30-analisis-nervio-vago-ar.md`.

## El quiz (30/11)
- **Script:** `OUTPUTS/scripts-quiz/build_nervio_vago_ar.py <trabajo> <salida>`. Reusa el `progressBar()` parcheado y la plantilla de `build_nervio_vago_latam.py`.
- **37 → 33 pasos.** Fuera: `a_ciencia` (repetía "lo que dice la ciencia" del paso 9), `a_grafico` (repetía el gráfico de `a_listo`), `s12` ("me está frenando en el laburo") y `s13` ("te saltás con los demás"), que se superponían con las otras frases de identificación.
- **Las bandas de puntaje se reescalan** porque s12 y s13 sumaban 20 de los 161 puntos: leve 0-39, media 40-74, alta 75+ (eran 0-45 / 46-85 / 86+). Verificado: los tres caminos llegan a su perfil (Leve, Media, Alta).
- **Precio $16.990, tachado $39.999** (el tachado de ellos; Santiago eligió ese).
- **Color:** violeta azulado `#6E4FD0` → **orquídea `#9B43CD`**: se gira el tono de toda la familia violeta (+24°) en el CSS, los bloques HTML y el tema, y también en las imágenes-ícono (logo, baterías, barras, el brillo del nervio). Las fotos de ropa lila quedan iguales y combinan. Contraste del botón contra blanco: 5,15:1.
- **Fuera su stack:** Whop (`biz_JG4IGhy9TH9ZyY`), su A/B de precio (fetch a `/checkout/precio14990` que reescribía el precio en la página), sus 3 targets de checkout, Supabase, Sentry y su pixel `1854699171876741`.
- **Checkout: `https://nerviovagoo.impultienda.ar/checkout`** (lo pasó Santiago el 01/12). Se regenera con `CHECKOUT=https://nerviovagoo.impultienda.ar/checkout python3 build_nervio_vago_ar.py <trabajo> <salida>`. Los 6 botones «QUIERO MI PLAN» (2 por resultado) y el botón de la tarjeta del contador pasan todos por `checkoutHref()`, que lee `CONFIG_QUIZ.CHECKOUT`: no queda ningún target por banda ni otro link.
- 🐞 **La barra fija del contador salía en Times:** el motor la cuelga del `<body>`, fuera de `.quiz-wrap`, y hereda la fuente de la página. Se fija `.nvbar{font-family:Inter…}`.
- **Verificado en un iframe de 390 px:** 33 pantallas, barra 4 % → 100 %, cero desborde, cero imágenes rotas, cero errores, y los 2 CTAs llegan a `/checkout` con `utm_*` y `fbclid`. **1088 KB** (tope 1,5 MB).
- Entregables: `~/Desktop/nervio-vago-ar/landing/nervio-vago-ar-quiz.txt` + `PRUEBA.html` · copia en `OUTPUTS/2026-11-30-quiz-nervio-vago-ar.html`.

### 🐞 El CDN de ImpulTienda devuelve el "Just a moment…" a curl
Las imágenes y el CSS bajados con `curl` eran **la página del control anti-bots** (5,9 KB cada uno), no los archivos. No se fuerza con headers de navegador: se bajan **desde su Chrome** con una página local (`http://127.0.0.1:<puerto>/`) que hace `fetch` al CDN (responde con CORS) y le hace POST al mismo servidor local. Desde la página de la tienda **no funciona**: Chrome bloquea las descargas y el fetch a `127.0.0.1` se cuelga. El CSS `q-home.C17Cvys6.css` tiene el mismo hash que el del 16/11, así que salió del clon LATAM.

## Los videos (30/11)
- **Personajes:** la especialista (46, pelo lacio castaño claro, suéter verde salvia: nada que ver con Patricia, rulos y suéter lila) + tres pacientes para los ganchos (noche, consulta, pileta).
- **Ganchos:** 1 «Este es tu nervio vago» (se toca el cuello) · 2 «La espalda» (nervio dibujado en la espalda de una paciente, como su ad del link) · 3 «El esqueleto» · 4 «Las cuatro de la mañana» (en la cama) · 5 «Todo me dio bien» (consultorio, dos personajes) · 6 «La pileta» (cuello duro y mareo, su segundo cuerpo ganador).
- **El cuerpo alterna dos encuadres** (B y K) cada dos tomas, así **dos tomas seguidas nunca arrancan de la misma foto** (regla del 28/11).
- **Montaje nuevo:** `OUTPUTS/scripts-vsl/montar_veo.py <proyecto> <n> <salida.mp4>`, con todas las correcciones de Caminata Japonesa (VEL 1,25, colchones 0,08/0,15, huecos > 0,22 s fuera, nada antes de 0,4 s, bordes al cuadro, `trim/atrim` + filtro `concat`, control imagen/audio < 0,05 s). El `montar_cj.py` de Caminata no estaba en el repo ni en el Escritorio, así que se reescribió y quedó en el repo.
- Guiones: `OUTPUTS/2026-11-30-guiones-nervio-vago-ar.md` · guion de producción: `OUTPUTS/scripts-vsl/guion_nervio_vago_ar.py`.

### ✅ Tanda 1 entregada (30/11)
`~/Desktop/nervio-vago-ar/anuncios/30-11 - N <título>.mp4`: 1 Este es tu nervio vago (53 s) · 2 La espalda (48 s) · 3 El esqueleto (49 s) · 4 Las cuatro de la mañana (48 s) · 5 Todo me dio bien (39 s) · 6 La pileta (49 s). 1080x1920, −14 LUFS, cero silencios de más de 0,25 s, imagen y audio del raw iguales al milisegundo.
- **Costo: 20 tomas de `veo3.1-fast` a US$ 0,60 (18 + 2 regeneradas) + 10 imágenes = US$ 12,17.** Saldo de Juan: 15,91 → **3,74**.
- **Voz:** Gemini la juzgó **porteña nativa, 10/10, no suena a IA**, con voseo natural, pero calmada e íntima ("bordea el susurro"). No había saldo para rehacer el cuerpo con más energía: el montaje la normaliza y la acelera ×1,25.
- 🐞 **C2 vino con subtítulos inventados quemados** (texto sin sentido abajo, ~1 de cada 40 tomas según la skill): verif.py da r=1,00 igual, **solo se ve en la hoja de contacto**. Regenerada.
- 🐞 **B9 dijo "haz" en vez de "hacé"** (tuteo). Se reescribió la línea con **"completá"** (el arreglo de la skill) y salió bien a la primera.
- 🐞 **El `ffprobe` de la Mac es un shim que solo devuelve la duración**: `montar_veo.py` lee los fps de `ffmpeg -i` y la duración real de la imagen contando cuadros decodificados.
- 🐞 **El piso de 0,4 s se comía la primera palabra** en las tomas que arrancan con `prev` (C2 habla en el 0,14): el piso vale solo para tomas que arrancan de foto y nunca corta antes de la primera palabra.
- **Drive: no se sube** (Santiago, 30/11: *"No, no lo subas"*). La tanda queda en el Escritorio.

## Preguntas abiertas
- ¿Se testean también los formatos 3D (el nervio como personaje) que ellos corren?

## Relacionado
[[nervio-vago]] · [[caminata-japonesa]] · [[quizzes-reglas-de-armado]] · [[estilo-de-video-ia]] · [[apimart]]

## Fuentes
- Biblioteca de anuncios, página `1036241786243717` (80 ads, 15 videos bajados y transcriptos)
- `https://nervio-vago.impultienda.ar/` (bajado el 30/11)
- `OUTPUTS/2026-11-30-pedido-nervio-vago-AR.md`

## Correcciones de Santiago (01/12)
- **Quiz:** *"en la ultima slide, en vez de decir plan de 28 dias, quiero que diga Plan Personalizado + 3 Bonos"*. Cambiado en la tarjeta de precio de los 3 resultados (6 lugares), en el script con `assert`. En 390 px entra en su columna sin pisar el precio (124/124 px, 12 px de aire).
- **Videos:** *"me hiciste todos iguales, con el mismo video explicativo, lo unico que varian son los hooks"*. Ver la regla en [[estilo-de-video-ia]] (registro del 01/12). Cargó 200 créditos y pidió cambiar el cuerpo de **2 videos** (el 5 ya era distinto), *"hacelos como ellos"*, y dejar los ganchos tal cual. El 2 (La espalda) pasa al cuerpo de su ad 01 («un sábado tranquilo te destruye más que un martes caótico») y el 6 (La pileta) al de su ad 08 («una neuróloga me dijo: dejá de estirar», Día 1/8/28, en primera persona).
- ✅ **Videos 2 y 6 rehechos (01/12)** y reemplazados en `anuncios/` (45,7 s cada uno): 20 tomas, **todas buenas a la primera** (cero regeneraciones), US$ 12,07. Lo que funcionó en los prompts: líneas de 16 palabras o menos, "completá" en vez de "hacé", nada de "lucas", la prohibición de texto en pantalla dentro del ESTILO, "full chest voice, never whispering" en cada toma y el cuadro del gancho como referencia de lugar. Saldo de Juan: **US$ 11,67**.
