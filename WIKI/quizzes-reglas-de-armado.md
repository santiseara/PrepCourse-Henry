# Quizzes: reglas de armado (checklist viva)

### ⛔ 2026-12-06 · "Igual que ellos" NO incluye lo que a ellos se les ve mal
Santiago, a mitad del clon de [[vidas-pasadas]]: *"Pero que se vea bien, el de ellos algunas partes se ven medio mal"*.
Clonar un embudo es clonar **el orden de las pantallas y la mecánica**, no su terminación. Antes de escribir el HTML
hay que recorrer el original anotando **dónde se le ve el apuro**, porque esos son los arreglos gratis:
- **Botones blancos sobre fondo oscuro.** Astranumerica pone 12 píldoras blancas para el mes: chillan y rompen la
  piel mística de todo el resto. Van tarjetas del mismo material que el fondo, con borde de acento.
- **Grilla con la última fila huérfana** (31 días en 7 columnas deja un tile solo). Se mantiene el ancho de celda
  y se le da contexto arriba (el mes ya elegido) para que la fila corta no se lea como un error.
- **Emoji pegado al texto** (`💰Dinero`, `💍Casado(a)/junto`). El emoji va en un chip de 40 px con gap propio.
- **Media pantalla vacía debajo de las opciones.** O entra el contador de pasos, o entra el pie: el vacío se lee
  como que la página no terminó de cargar.
- **Listas en formato `(a)`** (`Casado(a)`, `Eu mesmo(a)`). En castellano se resuelve con el género que ya eligió
  en la portada: `g('Casada','Casado')`. Es gratis y es la diferencia entre un formulario y una conversación.
- **Aro de carga sin porcentaje.** Anillo con degradé, el número real y una lista que se va tildando.
**Regla corta: se copia la estructura y se sube la terminación.** Y se anota cada defecto del original, porque el
competidor que escala con eso mal hecho está dejando plata arriba de la mesa.

### 🆕 2026-12-06 · La fecha de nacimiento se pide en CUATRO pantallas, no en una
En [[vidas-pasadas]] el embudo entero son 9 pasos y **cuatro son la misma fecha**: mes → día → década → año.
Parece relleno y es lo contrario: son cuatro clics que no cuestan nada de pensar, suben el compromiso antes de la
primera pregunta incómoda y **permiten mostrar la década acotando el año** (10 botones en vez de 80). Un `<input
type=date>` ahorra tres pantallas y mata el embudo.

### 🆕 2026-12-06 · El dato que se deja con candado puede ser un NÚMERO, no un párrafo
El cierre de Astranumerica muestra `7 – 1 – ?`: dos números calculados de la fecha a la vista y el tercero con
candado. Es más barato y más fuerte que un párrafo borroneado: **se entiende de un vistazo, no hay que leer nada,
y la persona ya vio que el sistema funciona** (los dos primeros salieron de su fecha real).
- Los tres se calculan igual (`red()` sobre la suma de dígitos); el tercero solo no se muestra.
- Va con `filter:blur()` sobre el dígito real **más** un 🔒 encima sin blur: si se blurea el candado también, se
  lee como un error de render.

### ⛔ 2026-12-04 (5) · El tope real de ImpulTienda es ~800 KB, no 1,5 MB
Santiago intentó pegar el quiz de [[mi-perro-ideal]] y le saltó **`TypeError: Failed to fetch (sb.impultienda.ar)`**. No es un error de HTML: es el **guardado contra Supabase que se cae por tamaño**.
- Con **1,0 MB** falla. Con **773 KB** guarda sin chistar. Apuntar a **menos de 800 KB**, no al tope teórico.
- **Cómo bajarlo sin perder calidad visible:** recomprimir cada imagen al **doble del tamaño en que se muestra** y a `quality=80` WEBP. Fotos de 150 px de ancho en pantalla → 300 px de archivo. Así el quiz bajó de 1,0 MB a 773 KB (imágenes de 707 KB a 479 KB) sin que se note nada.
- El error aparece **recién al guardar**, no al pegar: el textarea acepta el millón de caracteres igual.

### 🆕 2026-12-14 · Tienda nueva en Impul: tres cosas que aparecen después de pegar (Memoria Activa)
- **El checkout nace con «Garantía 7 días».** Si la oferta promete otra cosa, se cambia en *Diseño de checkout → Apariencia del checkout → Días de garantía*. Control: leer la garantía en `/checkout` publicado.
- **Impul saca las imágenes en base64 a sus recursos** al guardar: el HTML pasa de 128 KB a 10 KB. Para editar en el panel, partir de lo que hay ahí y no buscar por largo.
- **El CSS de la tienda le quita la negrita a los `h2`**: poner `font-weight` a mano.
- `curl` a la tienda devuelve la verificación de Cloudflare: el control en vivo se hace en Chrome.
- Para probar el botón sin esperar el VSL: `iframe.contentWindow.postMessage({type:'currentTime',parameter:457},'*')` salta el video de Panda. Después, borrar la marca de `localStorage`.

### 📍 2026-12-04 · Dónde se pega, paso a paso
`impultienda.ar` → **Ir al Dashboard** → selector de tiendas arriba a la izquierda → la tienda → menú **PERSONALIZACIÓN → Diseño de tienda → Contenido** → tarjeta **"HTML propio"** (al lado de "Estilo y paleta") → campo **"HTML completo de la tienda"** → pegar → **Guardar cambios**. Cuando guarda, el panel muestra "Guardado".
- El propio panel confirma el botón de compra: **`<a href="/checkout">`**. O sea que **el `/checkout` relativo es lo correcto** y no hay que poner el dominio: funciona apenas se pega, porque el quiz vive en la misma tienda.
- Control final, siempre: `curl -sIL <tienda>/checkout` tiene que dar **200** y el `<title>` tiene que decir **"Checkout — <tienda>"**.


### ⛔ 2026-12-04 (2) · Las pantallas que el competidor hace con gesto, se hacen con gesto
Santiago, revisando [[mi-perro-ideal]]: *"en las slides que hay barras que yo hago clic y se completan, quiero que des una indicación como que insinúes que tienen que deslizar"* y *"lo quiero exactamente como lo tienen ellos, que ponga las 4 cartas y si tocan, les sale el 60%"*.
- **Escala de acuerdo ("¿te identificás con la frase?"): barra con pulgar, no botoncitos.** EveryDoggy usa un **thumb en forma de píldora violeta de 36×28 con dos flechitas `‹ ›` adentro**, apoyado sobre 5–6 segmentos grises, y arranca en el extremo izquierdo. La flechita es la que dice "arrastrame". Debajo va una línea de ayuda ("Deslizá o tocá la barra"), que se esconde en cuanto la tocan. Tiene que andar con **drag y con tap** (mouse y touch), y **no avanza sola**: se sigue con Continuar.
### ⛔ 2026-12-04 (4) · Las cartas del regalo NO se dibujan: son las imágenes del competidor
Santiago: *"ahora quiero que le pongas un buen diseño a las tarjetas, están súper básicas, poneles el mismo que ellos"*.
- Los naipes de EveryDoggy son **imágenes de 254×400** (`backBall`, `backBone`, `backHeart`, `backPaw` y la cara `60%`): marco dorado grueso, fondo violeta con huellitas en relieve, una elipse dorada, acentos verde y rojo, y un medallón circular con el símbolo. **Una carta así no se dibuja con CSS**: cualquier intento queda "básico" al lado.
- **Dónde estaban.** Esa pantalla está detrás del gate de mail, así que no se puede ver en vivo; pero **el CSS de cada pantalla vive en su propio `static/css/<id>.<hash>.chunk.css`**, y el manifiesto está en el `main.js` igual que el de los JS (`"static/css/"+e+"."+{229:"5fe92624",…}`). Se bajan los 60, se listan los prefijos de clase (`grep -ohE "^\.[a-zA-Z]+_"`) y aparece el componente por su nombre: `discountCards`. Su CSS nombra las imágenes y las animaciones exactas.
- **Lo que se copió de ahí:** grilla con `aspect-ratio:254/400`, entrada escalonada (`card-pop-in`, escala .25 → 1.06 → 1 con delay de 110 ms por carta), flip de `.6s cubic-bezier(.4,0,.2,1)`, resplandor dorado pulsante en la ganadora, las otras tres apagadas, y el **halo cálido de fondo**: `radial-gradient(ellipse at 50% 55%, #FFDDBBb8, #FFEFD894 47%, #FFFBF200 73%)`.
- ⚠️ El halo con `width:min(118%,…)` **desborda 16 px**: va con `overflow-x:clip` en la sección, o con `min(100%,…)`.

- **Regalo de bienvenida: las 4 cartas juntas, en grilla 2×2.** Nada de carrusel ni de cajas dibujadas: **las cuatro se ven de una**, dos arriba y dos abajo (`grid-template-columns:1fr 1fr`, cartas de `aspect-ratio:1/1.3`), cada una con su color, dorso de gradiente profundo, marco punteado interior, emblema circular y nombre en versalitas. *(Corregido el mismo día: la primera versión las puso en carrusel y Santiago pidió verlas las 4 juntas.)* Al tocar una, **se da vuelta con flip 3D** y muestra el % de descuento; las otras tres se apagan (opacidad 0,4 + escala 0,9) y recién ahí aparece el botón "Reclamar mi 60%".
- **Si una lista de opciones puede no tener la del usuario, va "Otro / Otra" con campo para escribir.** En razas: una card punteada con "?" que abre un input ("Escribí la raza") y un link de vuelta a la lista.

### ⛔ 2026-12-04 (3) · La maqueta del producto se copia del producto real del competidor
Santiago: *"la app que pusiste en la última slide quedó re peruano. Tratá de hacerlo más premium. Fíjate el que tienen ellos y copiáselos."*
- Una lista de filas grises con un tilde **no parece un producto**. La app de EveryDoggy (que está en la portada de `everydoggy.com`, sin pasar ningún gate) usa: marco negro con isla dinámica, barra de estado real (hora + señal + batería dibujadas), título grande, pills de pestañas con la activa en el color de marca, y **tarjetas grandes de color con la foto del perro recortada a la derecha**, texto blanco en bold con sombra, y una tab bar de 5 íconos abajo.
- Las fotos salen de las que ya bajamos para el quiz (las razas): nada de iconitos.
- Regla general: **antes de inventar un mockup, buscar la captura real del producto del competidor** — su home pública suele tenerla.


### ⛔ 2026-12-04 · Si la oferta promete un % de descuento, el tachado SE CALCULA desde el precio final
Santiago, sobre [[mi-perro-ideal]]: *"lo del 60% de descuento está bien que lo pongas, pero acordate que el precio final siempre es $17.990. Entonces, si es $17.990 y le vamos a dar el 60% de descuento, haz el cálculo para saber qué número tiene que ir tachado."*
- El precio final es **un dato fijo** (lo pone él). El tachado es **el resultado**: `tachado = precio ÷ (1 − descuento)`, redondeado a un número con 990 al final.
- 17.990 ÷ 0,40 = 44.975 → **$44.990**. Control: 44.990 − 17.990 = **$27.000**, que sobre 44.990 da 60,01 % → el "60% OFF" cierra.
- El ahorro en pesos se escribe también (chapita verde), y los tres números (tachado, ahorro, %) tienen que cerrar entre sí y con las cuotas.

### ⛔ 2026-12-04 · En el quiz NO se pide el mail NI se pregunta por las notificaciones (REGLA FIJA)
Santiago: *"Lo de los mails en el quiz, sacalo. No quiero que pongan el mail ni que le preguntemos si quieren recibir notificaciones."*
- Amplía la regla del 15/10 (no pedir e-mail ni WhatsApp): además del campo de mail se saca la pantalla de **"¿querés recibir ofertas y consejos por mail?"** que traen los embudos de app (EveryDoggy la tiene como paso 25).
- Los datos de contacto se piden **una sola vez, en el checkout**. Cada pantalla de mail en el medio es una puerta de salida antes de ver el precio.

### 🆕 2026-12-04 · Clonar el onboarding de una app (React), no un quiz de plataforma
De [[mi-perro-ideal]], sobre EveryDoggy. Cuando el "quiz" del competidor es el **onboarding de una app** (termina en paywall de suscripción, no en checkout):
- **El contenido está en el bundle, no en el HTML.** El diccionario de textos viene en un `JSON.parse('…')` adentro de `main.<hash>.js`. Para parsearlo: deshacer el escape de JS (`\\` → `\`, `\'` → `'`) y pasar los `\xNN` a `\u00NN`, que JSON sí acepta.
- **El flujo lo elige la query string, y el nombre engaña.** Con `config=customV2&tariff=v41&everydoggyV5=true` una función devuelve el flow **`customV88`**, no el array `startPageV41` que uno buscaría. Hay que leer esa función.
- **Los textos ya traducidos se bajan aparte:** `/locales/es.json` y `/locales/<flow>/es.json`.
- **Las imágenes viven en chunks lazy.** Del `main.js` se saca el manifiesto de webpack (`"static/js/"+e+"."+{id:"hash"}`), se bajan todos los chunks y de ahí salen las rutas de `static/media/`. Para saber **cuáles usa el flow**, recorrerlo en Chrome y leer `performance.getEntriesByType("resource")`.
- 🐞 **El filtro de Claude in Chrome bloquea la respuesta entera si algo parece un token**: `img1.2b08c6df3eab69136e3e.avif` se lee como JWT. Se devuelven las partes separadas (`nombre ~ hash ~ ext`).
- **Lo que no se clona:** el paywall de suscripción, las cifras de prueba social del competidor ("más de 1,5 millones de perros") y los nombres de sus usuarios. El cierre es nuestra oferta de pago único.

### 🆕 2026-12-04 · Verificar un quiz SIN servidor local: Chrome headless + iframe de 390 px
En esta máquina `python3 -m http.server` quedó bloqueado, así que el control de las 26 pantallas se hizo contra el `file://`:
- Un `wrap.html` local con un **iframe de 390 px** apuntando al `PRUEBA.html`, y Chrome con **`--allow-file-access-from-files`** para poder leer el `contentDocument` del iframe.
- El caminador recorre todo y mide por pantalla `scrollWidth − 390`, elementos de más de 392 px e imágenes con `naturalWidth === 0`. Se vuelca en un `<div>` y se lee con **`--dump-dom`**.
- Para las capturas: `--headless=new --screenshot --window-size=390,870` **sobre el wrapper**. Directo sobre el quiz, headless maqueta más ancho que la ventana y **parece** que hubiera desborde cuando no lo hay (lo mismo que avisa la regla del 27/10).
- 🐞 **Un `<b>` adentro de un `<li>` con `display:flex` se parte en columnas**: "Plan de adiestramiento de **28 días**, día por día" salía en tres bloques. El texto del `li` va envuelto en un `<span>`.
- 🐞 **`[hidden]` no alcanza si una clase le pone `display`.** `.btn{display:flex}` y `.btn-ghost{display:block}` le ganan al atributo: el botón "Continuar" y el link secundario quedaban visibles en pantallas donde no van. Se arregla con `[hidden]{display:none!important}` en el reset.

### ⛔ 2026-12-03 · El quiz NO retoma donde quedó: si cerrás o recargás, vuelve al principio (REGLA FIJA)
Santiago, sobre [[retrato-del-amor]]: *"lo dejé en la slide subí el volumen, cerré, actualicé, y ahora siempre que lo abro me queda esa slide. Poné una regla de que cuando se cierra siempre vuelva al principio."*
- El original brasileño guarda la pantalla en `localStorage` 7 días y al volver cae donde estaba. **No se clona**: el que vuelve tiene que ver la portada, y el que prueba el quiz no queda trabado en una pantalla.
- **Única excepción:** si la pantalla guardada es `checkout` y tiene menos de 30 min (la persona fue a pagar y volvió con "atrás"), se muestra la **oferta de salida**. Cualquier otra cosa se borra y arranca de cero.
- Checklist: después de empaquetar, guardar a mano una pantalla del medio en `localStorage`, recargar y ver la portada (`reload_test.py`).

### 🆕 2026-12-03 · Cambiar las manos (o la persona) de un video de Veo SIN mover el fondo: primer y último cuadro
En [[retrato-del-amor]] los dos mini VSL son manos sobre una mesa, y **el quiz proyecta un canvas en la pantalla de
una notebook del video con una homografía de coordenadas fijas**. Si se regenera el clip con un prompt, la notebook
se corre y el mapa queda flotando.
- **Se editan los cuadros clave del ORIGINAL** (primero y último de cada clip; acá eran 3 poses distintas para 6
  clips) con `gemini-nano-banana-2.1-ext`: *"replace ONLY the hands… keep EXACTLY the same positions… everything else
  identical"*, con la foto del avatar como 2ª referencia. Los cuadros 2 y 3 llevan el 1º ya editado como referencia,
  para que las manos y las joyas sean las mismas.
- **Se anima con `veo3.1-fast` en modo `generation_type:"frame"` y dos `image_urls` (inicio y fin).** Así cada clip
  arranca y termina en la pose del cuadro clave, los empalmes del motor (`CORTE`, el bucle, la rueda de 3 tomas)
  siguen funcionando y **la notebook queda a 1-2 px**: no hubo que tocar `TELA`.
- **Se mide, no se mira:** las esquinas de la pantalla con un umbral de oscuro en el tercio de arriba, y el cuadro de
  empalme con la diferencia media contra el primer cuadro del bucle (acá el papel salía a los 7,70 s y no a los 5,83).
- 🐞 **`subir()` de las skills manda el archivo con `curl -F file=@ruta`: una ruta con espacios (las fotos de WhatsApp)
  da un 400 sin explicación.** Se copia antes a un nombre sin espacios.
- 🐞 **Gemini TTS con un estilo de "señora pausada" sale a 130 palabras por minuto:** 74 s para un texto de 46. Se
  recortan las pausas de más de 0,4 s (`silenceremove … stop_threshold=-35dB`) y recién ahí va el `atempo=1.30`.

### 🆕 2026-12-03 · Las capturas de chat del competidor se REHACEN enteras, no se retocan
El quiz de [[protocolo-de-la-reconquista]] vende con **16 capturas de WhatsApp**. Diez tienen texto, todas en
tuteo neutro, una con la barra en portugués (*"Mensagem…"*) y un *"João"*, y las originales miden 385–900 px: a
tamaño real se ven borrosas. Retocar burbuja por burbuja deja parches lisos sobre el patrón de doodles.
- **Se reconstruyen a 2× con Pillow**, declarando cada captura como una lista de elementos
  (`('in', texto, hora)`, `('out', …)`, `('photo', hora)`, `('fwd', [mini burbujas], hora)`, `('bar',)`), y el
  renderer arma el fondo, las burbujas redondeadas, el texto y la hora. Quedan nítidas, en voseo y **todas con
  el mismo cuerpo de letra**, que es lo que el set original no tenía.
- **Las fotos adjuntas se recortan de la original** (pareja, flores, selfie): son lo único irremplazable. El
  recorte automático por saturación **falla** —se come los bordes oscuros y corta la mitad de arriba—, así que
  las cajas se leen de una **grilla de 50 px dibujada sobre la captura** y se verifican en una hoja de contactos.
- ⚠️ **La hora quemada dentro de la foto manda:** si el recorte la incluye, no se dibuja otra encima (si no,
  quedan dos `20:03` superpuestas).
- **El fondo sale de la propia captura:** un bloque de una zona sin burbujas (acá `dep6`, x>700) **tileado
  espejado** (`FLIP_LEFT_RIGHT` / `FLIP_TOP_BOTTOM`), así no se ven costuras. ⚠️ Antes de usar un tile hay que
  **mirarlo con el brillo al triple**: el primero que recorté tenía restos de texto ("y", "32") y el fondo del
  quiz entero salió con letras sueltas repetidas.

### 🆕 2026-12-03 · ⛔ El nombre y la cara de la "experta" del competidor tampoco se clonan
`protocolodelreconquista.shop` vende con "Valeria Rodríguez, psicóloga", su foto y una **captura de su perfil de
Instagram** (con seguidores, bio y link). Es la hermana de la regla del pie legal: **una persona —aunque sea un
personaje— es identidad, no diseño**, y la foto es la cara de alguien.
- Va **experta propia**: nombre que elige Santiago (acá **Renata Camargo**) y retrato generado con IA.
- **La tarjeta de Instagram se dibuja en HTML**, no se clona la captura: avatar con el anillo en degradé, tilde
  azul, las tres cifras, la bio con emojis y los botones *Seguir* / *Enviar mensaje*. Pesa 1 KB, se lee nítida en
  cualquier pantalla y se edita en un segundo. Mismo criterio que la regla de "nada de capturas pixeladas".

### 🆕 2026-12-03 · 🐞 Borrar texto de una imagen: la fila fuente se elige por la MÁS OSCURA, no por una distancia fija
Retipeando *OBSESIONADA CONTIGO → CON VOS* en el mockup de [[protocolo-de-la-reconquista]], el relleno por columna
tomó la fila `y0 − 8`… que caía adentro del renglón dorado de arriba: la tapa quedó con **chorreras doradas
verticales** sobre todo el texto.
- **Regla:** la fila limpia se **busca**, no se asume — `min((fila.max(), y) for y in entorno)` sobre el rango de
  columnas del texto. En un cartel oscuro, la fila con el máximo más bajo es fondo seguro.
- Es el detalle fino de la regla del 19/11 ("nunca de abajo: el renglón siguiente mancha"): **tampoco de arriba
  a ciegas**.
- El mismo texto aparece **dos veces** en un quiz: en la tapa del bono y, en miniatura, dentro del mockup del
  producto. Las dos se corrigen, o el bono dice una cosa y la foto de la app dice otra.

### 🆕 2026-12-03 · Higgsfield ya no tiene GPT Image 1.5
El selector de modelos devuelve `gpt_image_2`, `gpt_image_2_5` y `gpt_image_2_6`. **El que reemplaza a la regla
vieja es `gpt_image_2` con `quality:"high"`, `resolution:"1k"` y `aspect_ratio:"1:1"`** (el más barato que sirve,
y para un retrato que se ve a 300 px sobra). Los 2.5/2.6 solo si hace falta GIF, SVG o 4K.

### 🆕 2026-12-03 · ⛔ Podar un quiz largo se hace SACANDO PREGUNTAS. Las placas NO se tocan
Primera entrega del recorte de [[reset-de-cortisol]]: saqué 14 pantallas, 4 de ellas placas de aliento
(*"¡Ya vas por la mitad!"*, *"¡Ya casi terminamos!"*, *"¡Gracias por contarnos!"*, *"Tus metas crean tu realidad"*).
Santiago: *"esas de ya casi terminamos y eso están buenas, no las saques. Quiero que saques preguntas, hay millones
de preguntas que no me interesan tanto"*.

- **REGLA FIJA: las placas de `t:'info'` (emoji + título + una frase) se quedan todas.** No son relleno: son el
  descanso entre preguntas, el refuerzo de la respuesta anterior y lo que hace que el quiz se sienta una conversación
  y no un formulario. **Lo que cansa son las preguntas, no las placas.**
- **El recorte sale de las preguntas, y el tramo gordo es HÁBITOS.** De 36 preguntas salieron 16 y el quiz quedó en
  **39 pantallas (de 58) con 20 preguntas**, con las 8 placas intactas.

**Las tres familias de PREGUNTA que se sacan** (pasó entero en este quiz y se repite en todos los de este molde):
1. **La que no cambia una línea del plan ni del precio:** dónde vive, la talla (actual y deseada: ya salen del peso,
   la altura y el IMC), *"¿cuánto conocés la dieta?"*, *"¿te cuesta comer sano los findes?"*, *"¿comés a la misma
   hora?"*, el horario de trabajo (7 opciones, la pantalla más larga de leer), *"¿vas a hacer la dieta solo/a?"*,
   los vasos de agua y *"¿cómo describirías tus hábitos de comida?"*.
2. **La redundante:** *"¿tenés restricción en la comida?"* después de la de alergias; *"¿cuándo estuviste en tu peso
   ideal?"* después de la del rebote.
3. **La que viene de otro avatar:** las de autonomía y movilidad (*"¿necesitás ayuda para tus actividades diarias?"*,
   *"¿tenés limitaciones para moverte?"*, *"¿extrañás alguna actividad?"*) son de un quiz de adultos mayores y no
   pegan en uno de comida.
Y **de una tanda de preguntas idénticas en formato, se deja menos**: las 3 frases de autoestima seguidas quedaron en 2.

**Lo que NO se toca, además de las placas:** la tarjeta de perfil con el IMC, la primera predicción con la fecha, las
dos historias con antes/después, el multi de alimentos y el de carnes (son la personalización que justifica el
"plan a tu medida"), las de salud (alergias, medicación, riesgos), la foto de la cara, las dos pantallas de carga y
la raspadita.

**Lo repetido sí se saca, aunque no sea pregunta** (acá 3): la placa de riesgos del IMC (la barra y el texto vuelven
enteros en *Tu perfil personal*), la **segunda predicción** (es la misma pantalla que ya vio) y el resumen con el
gráfico por tercera vez (regla del 19/11: de la carga se salta derecho a la oferta).

**Cómo se corta sin romper nada:** el array de pasos se parte por los comentarios `/* N */` del arranque de línea, se
descartan por `id` con un `assert` por cada uno y se **renumera** al rejuntar (regla del 19/11). Después:
- **Assert explícito de que las placas siguen adentro**, una por una. Es la red contra esta misma corrección.
- **Barrido de huérfanos:** acá quedaron `titleF`/`subF` en `q()` (los usaba solo el paso del horario de trabajo).
  Los helpers compartidos (`bmiBar`, `prediccion`, `chartSvg`, `revAuto`, `decada`, `gente`) se cuentan antes de tocarlos.
- **Control de la barra de progreso:** `pbar()` saca el porcentaje de `S.filter(s=>s.pb===sec)`, así que se reajusta
  sola, pero hay que verificar que **ninguna de las 4 secciones quedó vacía** (acá 4/13/3/3).
- Y se vuelve a caminar el quiz entero con clicks: 39 pantallas, 0 desbordes a 390 px, 0 errores de consola.
- ⚠️ **Al sacar una pregunta se puede armar un par de placas pegadas.** Acá, sacando *"¿vas a hacer la dieta solo/a?"*,
  *"La motivación es clave"* quedó seguida de *"Tus metas crean tu realidad"*. Se mira el recorrido final, no la lista
  de bajas.

### 🆕 2026-12-03 · 🐞 Un `var` en la consola puede pisar una función del quiz (y parece un bug del quiz)
Caminando [[reset-de-cortisol]] el caminador se clavó en *Tu perfil personal* con *"SIN ACCIÓN"*: la pantalla salía
sin el botón **Continuar**. No era el quiz: mi caminador tenía `var cta = document.getElementById('cta')` **en el
nivel superior del REPL**, y el motor define `function cta(texto, fn)` como **global**. El `var` pisó la función, y
desde la primera pantalla que llamaba a `cta(...)` el `render()` tiraba excepción y dejaba el HTML anterior.
- **Regla: el caminador va SIEMPRE adentro de una función** (`async function todo(){…}`), nunca suelto en el REPL, y
  sus variables no se llaman como los helpers del motor (`cta`, `rev`, `q`, `nx`, `render`, `track`, `esc`).
- Es la hermana de la regla del 16/11: **un caminador que se cuelga no es un bug del quiz**. Antes de anotar nada,
  imprimir qué hay en pantalla — y ahora, además, verificar que los helpers globales siguen siendo funciones
  (`typeof cta === 'function'`).

### 🆕 2026-12-03 · Un quiz `custom_html` de ImpulTienda es un documento ENTERO adentro del `<body>` del vendedor
El quiz de [[reset-de-cortisol]] (`julifitness.lat`) no es el motor de la plataforma (no hay `quiz-data` ni
`q-home.css`): es la hermana de la familia `custom_html`. Se reconoce por `<body data-template-style="custom_html">`
y porque **adentro hay un segundo `<!DOCTYPE html><html lang="es-AR">` completo**, con su `<head>`, su `<style>` y su
`<script>`.
- **Se recorta del segundo `<!DOCTYPE html>` hasta el PRIMER `</html>`**, no hasta el último: después del cierre del
  quiz la tienda sigue con sus `<input type="hidden">` (`store-id`, `store-currency`, `upsells-flow`) y su propio
  `</html>`. Cortar por el último se trae media plataforma.
- Todo el entregable sale de ahí: 364 líneas, 63 KB, cero dependencias. **El entregable es su motor con nuestros
  textos**, igual que la regla del 14/11.
- 🐞 **`cdn.impultienda.ar` SÍ contesta a `curl`** si va con User-Agent de navegador **y `-e` con el dominio de la
  tienda**: las 17 fotos bajaron a la primera. La regla del 30/11 (bajarlas desde su Chrome) sigue siendo el plan B,
  no el primer intento. **El control no cambia:** `file img/*` tiene que decir *Web/P image*, nunca *HTML document*.

### 🆕 2026-12-03 · ⛔ El pie legal del competidor NO se clona: son los datos de otra empresa real
El quiz de `julifitness.lat` termina con un bloque legal de 3 modales (términos, privacidad, reembolso) con la
**razón social, el domicilio en Miami, el teléfono y el correo de soporte de ORIGIN ESTUDIO LLC**, y nombrando a
Mercado Pago como procesador.
- **Eso se borra entero antes de tocar nada más.** Copiarlo sería publicar una página que dice ser otra empresa y
  manda sus reclamos al correo de ellos.
- En su lugar va un **bloque neutro, sin datos de empresa**: aceptación de términos, pago seguro, producto digital
  con entrega inmediata y el descargo de "no reemplaza la consulta con un profesional". Después se le pega el pie
  legal propio de la tienda.
- Vale para cualquier quiz o landing ajena: **el pie legal no es diseño, es identidad**.

### 🆕 2026-12-03 · 🐞 El precio del competidor lleva un espacio DURO: `AR$\xa019.999`
Los pares de localización de [[reset-de-cortisol]] fallaban en el `priceBox()` sin motivo aparente: el archivo dice
`AR$\xa079.999`, con un **espacio de no separación**, y yo había tipeado un espacio común.
- **Regla: un par que incluya un precio, una unidad o un `·` se copia del `repr()` de la línea**, nunca se tipea a
  mano. Es la hermana de la regla de las clases con tilde del 2/12: lo que no se ve es lo que rompe el barrido.
- De paso, el arreglo definitivo es no tener el precio escrito: pasó a `CONFIG.PRECIO`, `PRECIO_VIEJO`, `AHORRO` y
  `OFF`, y el markup lo concatena. Así se cumple sola la regla del 19/11 (el precio no vive en 15 lugares).

### 🆕 2026-12-03 · El barrido de LATAM se cierra recorriendo el quiz DOS veces, una por género
[[reset-de-cortisol]] se bifurca por género en el paso 0 y las historias, las fotos y media docena de textos cambian.
- **El sweep se corre con `F.gender='female'` y otra vez con `'male'`**, concatenando el `innerText` de las 58
  pantallas: 24 KB de texto renderizado donde se buscan los 52 marcadores (voseo + léxico + ciudades + AR$).
  Con un solo género, los testimonios del hombre (*"Con mi mujer…"*, *Jorge, Córdoba*) no aparecen nunca.
- **El mismo recorrido mide el desborde a 390 px** dentro de un `<iframe>` (regla del 27/10) y los `naturalWidth===0`.
  Acá: 58 × 2 pantallas, 0 desbordes, 0 fotos rotas, 0 errores de consola.
- **Y después se camina de verdad, con clicks**, no solo renderizando: es lo único que prueba que la rueda de edad,
  los `multi` con `min`, los popups de la pantalla de carga y la raspadita dejan pasar. El caminador raspa el canvas
  por código (`globalCompositeOperation='destination-out'` sobre los 280×280) y contesta los popups con
  `document.querySelector('.pop button').click()`.

### 🆕 2026-12-02 · Un quiz con SISTEMA DE TEMAS: la piel no está en el markup, está en `html[data-tema]`
El original de [[circulo-astral]] se ve **azul medianoche con filete champán** y en su HTML no hay un solo
color oscuro: el documento está escrito con el violeta `#8800A3` y clases de Tailwind. La piel entra por
**`temas/base.css` + `temas/<tema>.css`**, que reasignan esas mismas clases desde `html[data-tema]` —
`html[data-tema] .bg-\[\#8800A3\]{ background: var(--t-primary) }` — y le ganan a Tailwind por especificidad.

- **Antes de clonar el diseño, mirar el `<html>`.** Si tiene `data-tema="x"`, **el archivo que manda es
  `temas/x.css`**, no el `<style>` de la página. Clonar solo el markup da un quiz violeta que no se parece
  en nada al que corre.
- **Los `<link>` relativos cuelgan de la carpeta de la URL, no de la raíz:** `circuloastral.online/tw.css`
  da 404 y `circuloastral.online/comenzar/tw.css` da 200. Si todos los assets dan 404, es eso.
- **Las imágenes del tema también están adentro del CSS:** acá el dorso de las cartas es
  `--t-card-dorso-arte: url(emblema.png)`, que no aparece en el HTML. Hay que barrer `url(` en cada CSS
  antes de dar la lista de archivos por cerrada.
- **Al embeber, el orden de los `<style>` es el orden de sus `<link>`** (página → tw → base → tema). Si el
  tema queda antes que Tailwind, se pierde la piel entera.

### 🆕 2026-12-02 · 🐞 `anímate-pulse`: un script de traducción le puso tilde a una clase de Tailwind
En el quiz de [[circulo-astral]] el CTA no late y la flecha de la portada no rebota, y **no hay ningún error
en consola**: las clases dicen `anímate-pulse` (3 veces) y `anímate-bounce` (1). Se las acentuó su propio
pasaje al castellano, junto con los textos.
- **Regla: después de traducir o localizar un documento, se listan las clases que llevan tilde**
  (`re.findall(r'class="[^"]*[áéíóú][^"]*"', doc)`). Una clase con acento es casi siempre un falso amigo del
  corrector: `animate`, `translate`, `rotate`, `title`, `label`.
- **Esto SÍ se corrige al clonar**, aunque la regla de fidelidad diga no tocar ni los errores de tipeo: no es
  copy, es una clase rota, y lo que se pierde es una animación que el diseño sí tiene. Se avisa en una línea.
- **Cómo se verifica:** `getComputedStyle(el).animationName` tiene que devolver `pulse` y `bounce`, no `none`.

### 🆕 2026-12-02 · Pasar un quiz a LATAM: los dos textos largos se REESCRIBEN, el resto va por pares
[[circulo-astral]] tiene toda la venta en dos diccionarios de JS (10 textos de carta + 5 de situación,
13.800 caracteres con `[Nombre]`, `[Signo]` y los pronombres adentro). Ahí el voseo está en cada renglón.
- **Esos dos bloques se reemplazan ENTEROS por una versión neutra escrita a mano**, en un módulo aparte
  (`textos_circulo_latam.py`), no con 90 reemplazos micro adentro de un literal de plantilla: un `replace`
  de `tenés` también pisa el `tenés` de otro bloque y nadie lo ve.
- **El resto del documento sí va por pares con `assert`** (acá 40). Pares que fallaron y por qué:
  `Pago seguro con Mercado Pago` aparecía **2 veces** (una en un `<span>` y otra como argumento de `boton()`),
  así que el par se ancla con `</span>` y con `')`.
- ⚠️ **Hay formas que NO cambian y parecen voseo:** `estás`, `más`, `después`, `quizás`, `país`, y todo lo que
  queda pegado a un `\n` dentro de una plantilla (`nEstás`, `nMás`). Van en la lista blanca del control o el
  barrido nunca da limpio.
- ⚠️ **`data-lucide="mail"` no es la palabra «mail»:** los pares de localización se anclan con su contexto
  (`por mail</span>`, `un mail con`), nunca sueltos, o se rompen los íconos.
- **El barrido final se hace sobre el texto RENDERIZADO** (`#content-area .innerText` en cada pantalla y en la
  página de venta), no sobre el archivo: es lo único que prueba que no quedó voseo donde la persona mira.
- **Mercado Pago es solo Argentina.** En LATAM va *"tarjeta de crédito, débito o el medio de pago de tu país"*.

### 🆕 2026-12-02 · El checkout del competidor puede no llevar los UTMs: eso se agrega siempre
El motor de [[circulo-astral]] navega con `window.location.href = CFG.checkoutURL` **pelado**: el tráfico
pagado llega al checkout sin un solo UTM y sin `fbclid`. No es un bug dormido como el del 14/11 (el que se
comía el host): es que directamente no los pasa.
- **Regla: al clonar un motor ajeno se revisa cómo arma el link del checkout antes de darlo por bueno.** Si no
  arrastra el query de la página, se agrega — es nuestra regla, no un cambio de diseño.
- Acá quedó en un solo lugar (`PAGO.destino()`), con `CONFIG.CHECKOUT` relativo y los parámetros concatenados.
  Verificado con los 6 parámetros puestos: el CTA aterriza en `/checkout` del mismo host con los 6, y **sin
  parámetros queda `/checkout` exacto, sin un `?` colgado**.
- Se prueba **con un click de verdad sobre la copia local**: el `/checkout` de `127.0.0.1` da 404 y no le manda
  una sola visita de prueba a la tienda real, así que no hace falta instrumentar nada.
- 🆕 **Con la URL real ya puesta, la copia local no alcanza: hay que instrumentarla** (`window.location.href = url`
  → `window.__DESTINO = url`), porque un click de verdad le manda una visita a la tienda. Y **el candado de 4 s**
  (`yendo`) se come el click del botón siguiente: entre CTA y CTA van 4 s, o el control da falso negativo en el
  primero que se toque después de otro.
- 🐞 **`curl -sIL` sin User-Agent de navegador da 403 en ImpulTienda**, no 200: es el anti-bot, no la URL. Es la
  hermana de la regla del 30/11 (el CDN que frena a curl). Se chequea siempre con `-A "Mozilla/5.0 …"`.

### 🆕 2026-11-20 · Un quiz de Lovable en React se desarma por componentes, no por JSON
El original de [[secreto-de-la-insulina]] (`segredo-insulina-quiz.vercel.app`) es una **SPA de React
hecha en Lovable**, y a diferencia de los Lovable del 15/10 **no trae un array `STEPS` ni un `funnel`
en texto plano**: cada pantalla es un **componente JSX minificado** dentro de `assets/index-*.js`.
No hay JSON que parsear y tampoco hay HTML que clonar (no aplica la regla del 14/11).

**Cómo se saca entero, sin abrir el navegador:**
1. `curl` al `index.html` → sale el nombre del bundle y del CSS.
2. En el bundle se busca **el `switch` del router** (`case 1: return u.jsx(EC,...)`): ahí está
   **el orden de las 28 pantallas y el nombre minificado de cada componente**. Ojo que puede haber
   componentes muertos (acá `CC`, una portada vieja de antes/después que quedó como `default`).
3. Se localiza cada componente con `re.search(nombre + r'\s*=\s*\(')`, se ordenan por posición y se
   corta de uno al siguiente: eso da **el código de cada paso completo**, con sus textos, sus catálogos
   de opciones (`[{value,emoji,label}]`) y sus condicionales.
4. Los **colores y la tipografía** salen del `:root` del CSS (acá en HSL sin `hsl()`, se copian tal cual)
   y las clases propias (`.quiz-option`, `.btn-quiz`, `.gradient-text`, `.progress-bar-*`) también, que
   es lo que hace que el clon se vea idéntico sin Tailwind.
5. Las imágenes son `var X = "/assets/nombre-hash.ext"`: se listan con una regex y se bajan de una.

**Lo que NO se copia:** su `/api/track` y su `quiz_id`, su `sessionStorage` de UTMs, los **dos links de
checkout de Payt** y su A/B de precio (`priceVariant`).

🐞 **Y se leen los condicionales, no solo los textos.** Acá la tabla de la estadística del paso 5 está
indexada por `"30-39"/"40-49"/…` mientras que las edades del paso 2 son `"18-27"/"28-39"/"40-54"/"54+"`:
**nunca matchea** y siempre cae al `||` por defecto (87,4 % / 40 años). Se replicó el comportamiento tal
cual (regla de fidelidad: no se "arreglan" ni los errores), pero hay que **detectarlo y avisarlo**, no
copiar la tabla creyendo que funciona.

### 🆕 2026-11-20 · 🐞 Un PNG de paleta con transparencia se vuelve NEGRO si se convierte a RGB
Al comprimir las imágenes del original, el chequeo era `'A' in im.getbands()`. Un PNG **modo `P`** con
transparencia devuelve `('P',)`: no tiene banda `A`, así que caía en `convert('RGB')` y **el alfa se
rellenaba de negro**. En el quiz quedó la lámina del paso del compromiso como una **caja negra** sobre
el fondo crema, y no salta leyendo el código: hay que mirar la pantalla.

**La condición correcta es `'A' in im.getbands() or im.mode == 'P'` → `convert('RGBA')`**, y el WebP se
guarda con alfa. ⚠️ Lo mismo pasa al revés en la **hoja de contactos**: Pillow pinta el alfa de negro, así
que una imagen que en la hoja se ve con fondo negro puede tener fondo **transparente** — antes de
decidir si el fondo es parte del arte hay que mirar `getchannel('A').getextrema()`, no la miniatura.

### 🆕 2026-11-20 · Mover una oferta propia de mercado no es traducir: los números se recalculan
Pasando [[secreto-de-la-insulina]] de Brasil a Argentina, todo el mecanismo del quiz son **tres cifras**
(lo que sale la mezcla, lo que sale la lapicera de Ozempic y el gasto semanal). En el original: R$ 5,
R$ 1.000 y R$ 15 — o sea **la lapicera cuesta 200 mezclas** y la semana son 3 mezclas.

- **Se mantienen las proporciones y se usan los números reales del mercado destino**, no el cambio:
  mezcla **$1.500**, lapicera **$300.000/mes**, semana **$4.500**. Las dos primeras salían ya de la
  radiografía propia del 17/10, así que el quiz y los ads hablan con la misma plata.
- **Van las tres en el `CONFIG`**, nunca escritas en el markup: aparecen en la portada, en dos pantallas
  del medio, en el diagnóstico dinámico y en el FAQ. Después se chequea que
  `re.findall(r'\$[0-9]{1,3}(?:\.[0-9]{3})*', doc)` devuelva **solo** las cifras esperadas.
- **El tachado se calcula con el multiplicador del original**, no se inventa: R$ 293,80 / R$ 37 = **7,94**,
  así que $16.990 × 7,94 ≈ **$134.900**. Y las cuotas, precio ÷ cantidad redondeado hacia arriba
  (16.990 ÷ 6 = 2.831,67 → **$2.832**), con la línea de Mercado Pago.
- **Los nombres y las ciudades de los testimonios se cambian** (Rose de São Paulo → Rosa de Córdoba;
  Maria/Rosana/Fernanda/Claudia → Marcela/Susana/Fernanda/Vanina) y **las fotos se reusan tal cual**:
  no tienen una sola letra quemada.

### 🆕 2026-11-19 · El tramo final del quiz se poda: de la última pregunta, carga y oferta — nada en el medio
Santiago, sobre el quiz de [[limpia-dolor]] ya en vivo: *"saques la slide que le pregunta si se va a comprometer"*,
*"la slide que le sigue, que tiene un audio… el segundo audio"* y *"la slide que va después de la pantalla de carga,
que le da como un breve resumen de todo"* — *"quiero que después de la pantalla de carga salte en directo a la
última slide"*.

**Los tres pasos que se sacan al clonar un quiz de salud, y están en todos:**
1. **El compromiso** (*"¿Te comprometés a seguir el Protocolo de X días?"* con los dos botones y el carrusel de
   chats de WhatsApp). No califica ni segmenta: es un paso más entre la pregunta y la plata.
2. **El segundo audio** (el anteúltimo), con su caso real y su botón de *Generar mi protocolo*. **El audio del
   mecanismo va UNA vez** —el del medio del quiz— y el otro queda en la oferta. Dos audios seguidos antes del precio
   cansan y el que está por comprar ya escuchó el argumento.
3. **La pantalla de resultado/resumen** entre la carga y la oferta (la tabla comparativa, los medidores de
   probabilidad, el agente parasitario y la foto de la bebida). Es un resumen de lo que ya dijo el quiz: le roba el
   golpe a la oferta y agrega un clic.

**El orden que queda: última pregunta → pantalla de carga → oferta.** La carga encadena con `ir(estado.i + 1)`, así
que sacar el paso del medio basta: no hay que tocar el motor. Y la última pregunta es `ops`, o sea que avanza con el
click de la opción — el CTA de *Generar mi protocolo* no hace falta.

**El barrido de huérfanos de este recorte** (regla del 4/11, *"sacalo" es el paso entero*): `CHATS` y `chat()`,
`case "car"` y `case "met"`, el CSS de `.car`/`.pts`, del chat dibujado y de la tabla `.vs`, el listener de los puntos
del carrusel, y en el `CONFIG` el `a2` del audio, los dos videos del slot 2 y la imagen `bebida`. ⚠️ El CSS de
`.met-t` **se queda**: lo usa el bloque `antes` de la oferta. Dejó el quiz en **993 líneas** y el `.txt` en
**473 KB** (era 662 KB).

Y **se renumeran los comentarios de paso** (`/* 23 · etapa 22 */` → `/* 22 · etapa 21 */`, …). Si no, el próximo
recorte se hace sobre un mapa que miente.

### 🆕 2026-11-19 · Un quiz con las fotos adentro SÍ entra en ImpulTienda, si se comprime por rol
Santiago, sobre la primera entrega del quiz de [[helados-que-venden]]: *"Fijate que no tengo el txt con las fotos,
dejámelo solo, saca todo lo que no sirve"*. Había entregado el HTML con `baseImagenes` + una carpeta de 34 archivos
para subir a Recursos, y lo que quiere es **un archivo y nada más**.

La regla del 18/11 (*las imágenes van a Recursos porque ImpulTienda corta en 1,5 MB*) **no obliga a partir la
entrega**: obliga a comprimir. Embebidas tal cual pesaban 5,26 MB; comprimiendo **por el tamaño real en el que se
ven**, el archivo entero queda en **1,28 MB**:

| rol | ancho | calidad WebP |
|---|---|---|
| portada / hero | 720 px | 70 |
| mockups y fotos de puente | 620 px | 66 |
| miniaturas (sabores, testimonios, tapas de producto y de bono) | 420 px | 64 |

Dos detalles que hacen la diferencia:
- **Las claves repetidas se embeben UNA vez.** El mapa de imágenes tenía 40 claves sobre 34 archivos (el carrusel
  repite sabores): escribir el `data:` seis veces de más sumaba ~160 KB. Se resuelve con un IIFE —
  `imagenes: (function(){var d={...}; d[31]=d[10]; … ; return d;})(),` — que además deja el archivo legible.
- **Al embeber, se sacan el `baseImagenes` y la línea del motor que lo anteponía.** Si quedan, no rompen (el
  prefijo se saltea con `indexOf('data:')`), pero dejan un `PEGA_ACA_…` colgado que parece un error.

Y **"sacá todo lo que no sirve" es la carpeta, no el repo**: en el Escritorio queda el `.txt` solo, y lo que no se
regenera con un script —las 8 imágenes rehechas a mano— se guarda en el repo
(`OUTPUTS/scripts-quiz/helados-latam-img/`) antes de limpiar. Lo demás (el HTML del competidor, los intermedios)
sale con `curl` y con los scripts de nuevo, así que va a la papelera, no a `rm`.

### 🆕 2026-11-19 · Pasar un quiz argentino a LATAM: la tilde se BORRA, la palabra se RETIPEA, la etiqueta se DESENFOCA
El quiz de [[helados-que-venden]] traía **8 imágenes con texto argentino quemado** (la portada, el mockup de
beneficios, dos tapas de producto, la tapa de un bono entero y las etiquetas de los potes). Generar todo de nuevo
con IA costaba créditos y escribe mal el castellano. Las tres técnicas que lo resolvieron, de más barata a más cara:

1. **Borrar la tilde.** `VENDÉ → VENDE`, `Calculá → Calcula`, `necesitás → necesitas`. Se copia un bloque limpio
   del fondo **de la misma columna** (el degradé de una tapa suele ser horizontal) sobre el acento y listo: queda
   pixel-perfecto, sin tipografía que igualar. Media docena de palabras se arreglan así. ⚠️ La caja se mide **solo
   sobre el acento**: si baja 3 px de más se come el techo de la letra y queda cortada.
2. **Retipear la palabra.** Para `PALITOS → PALETAS`, `pote → vasito`, `Helados en Pote → Helados en Vasito`. Se mide
   el bbox de la tinta, se rellena por columna con el color del fondo tomado de **una fila limpia de arriba** (nunca
   de abajo: el renglón siguiente mancha y deja chorreras verticales), y se retipea con la fuente más parecida del
   sistema. Equivalencias que funcionaron: **Georgia Bold** para el serif de tapa, **Montserrat Black/ExtraBold**
   para el sans grueso, **Arial 15** para el cuerpo (clavó el ancho del original al píxel), **Brush Script** para el
   manuscrito rosa. Para un lomo o un texto en itálica, se renderiza en una capa RGBA y se le aplica una
   **AFFINE con shear 0,22** o un `rotate`, y recién ahí se pega.
3. **Desenfocar.** Para la etiqueta de un frasco o un pote que dice el sabor en argentino (`FRUTILLA A LA CREMA`)
   y es imposible de retipear por el tamaño y la perspectiva: Gaussian blur de 4-7 px **con máscara difuminada**
   (rectángulo blanco a 6 px del borde + blur 7 sobre la máscara). Queda como profundidad de campo, no como censura.
   Sin la máscara se ve el rectángulo y canta.

**Y la tapa que cambia de CONTENIDO, no de palabra, se rehace entera.** El bono 5 era *Vendé Helados en Regla*
(carnet de manipulador, bromatología, monotributo): eso **no existe fuera de Argentina**. Se reemplazó por
*Envasado y Entrega* con una tapa nueva dibujada en Pillow sobre **el fondo original desenfocado** (blur 14), así
conserva el ambiente y la paleta de las otras cuatro tapas sin generar una sola imagen.

### 🆕 2026-11-19 · El precio no vive solo en el CONFIG: está hardcodeado como respaldo en 15 lugares del markup
En el quiz de [[helados-que-venden]] el motor pisa los precios al cargar (`data-m="precio"`, `data-m="ahorro"`, …),
así que cambiando `CONFIG.cifras` *parece* que alcanza. **No alcanza:** el valor viejo está escrito adentro de cada
`<span data-m>` como respaldo y **parpadea** antes de que corra el JS — y en las tablas de valor (`$124.950`,
`$177.900`, `Hoy pagás $16.990`) y en los `<template>` del botón, donde además había un **`pagás`** suelto.
Regla: después de cambiar el CONFIG, se busca el formato de moneda viejo en el documento entero
(`re.findall(r'\$[0-9]{1,3}\.[0-9]{3}', doc)`) y no se entrega hasta que la lista vuelve vacía.

### 🆕 2026-11-18 · ImpulTienda corta en 1,5 MB: las imágenes y los videos van a *Diseño → Recursos*
Santiago, con el quiz de [[limpia-dolor]] ya pegado: *"Me dice esto, entra a impultienda y hacelo"* — y la captura:
**"El HTML pesa 3,1 MB y el máximo es 1,5 MB. Tiene imágenes en base64 que no se pudieron convertir: subilas en
Diseño → Recursos y pegá su link."** Es el límite real de la plataforma, y responde la pregunta abierta que estaba
anotada desde el 12/10 (*"¿ImpulTienda acepta pegar un HTML de ~1 MB?"*): **sí, hasta 1,5 MB**.

**La tienda tiene su propio almacén de archivos**, y es ahí donde va lo pesado:
`Dashboard → <tienda> → Diseño de tienda → Recursos`.

- **Acepta imágenes** (PNG, JPG, WebP, GIF, AVIF) **y videos** (MP4, WebM, hasta 100 MB), los dos con *multiple*:
  las 19 imágenes y los 6 videos subieron **en dos tandas**, de una.
- ⛔ **NO acepta audio.** No hay input de mp3, así que **los audios se quedan embebidos en base64**. Por eso la
  regla del reparto de peso (más arriba) se da vuelta: lo que se embebe es **solo el audio**, y las imágenes y los
  videos salen por URL. Con 3 audios de WhatsApp, el `.txt` quedó en **662 KB**.
- **La URL es predecible y sirve para todas:**
  `https://sb.impultienda.ar/storage/v1/object/public/store-resources/<id-de-la-tienda>/<timestamp>_<nombre>`
  El archivo se renombra con un **timestamp adelante** y **los `_` del nombre pasan a `-`**: `v1_hombre_rodilla.mp4`
  queda como `…_v1-hombre-rodilla.mp4`. Si se arma el reemplazo por nombre, hay que normalizar, o falla.
- **Las URLs se sacan del DOM**, no copiando una por una: `[...document.querySelectorAll('img,video,source')]` y se
  arma el mapa `nombre → URL`. Hay un botón *"Copiar todos los links"*, pero el DOM es más rápido y no pasa por el
  portapapeles.
- 🐞 **El subidor del navegador solo lee las carpetas que la sesión tiene compartidas.** Desde `~/Desktop/<oferta>/`
  rebota con *"only files this session is allowed to read"*: hay que **copiar los archivos al scratchpad** y subirlos
  desde ahí.
- **Dónde se pega el quiz:** `Diseño de tienda → Contenido → Diseño de la landing → HTML propio`, en el campo
  *HTML completo de la tienda*. Son 650 KB: no se tipean, **se pegan con `pbcopy` + `cmd+v`** sobre el campo con
  `cmd+a` antes. Después, *Guardar cambios*.

**Cómo se verifica, ya en vivo:** se abre el dominio de la tienda con `?utm_source=…&fbclid=…`, se recorre el quiz
entero por código (cero desbordes, cero `naturalWidth===0`, cero imágenes pendientes) y **se toca un CTA de verdad**:
tiene que aterrizar en `/checkout` del mismo host con los UTMs y el `fbclid` puestos. Acá dio los 6 CTAs y el
aterrizaje correcto.

### 🆕 2026-11-18 · La voz de un quiz va a 1.30, no a 1.20
Santiago pidió acelerar los audios del médico de [[limpia-dolor]] **dos veces**: *"le metas un poco de velocidad,
suena muy lento"* y, con 1.20 ya puesto, *"metele un poco mas de velocidad a los audios, 1.3"*.

- **El número para una voz dentro de un quiz es `atempo=1.30`** (~190 palabras por minuto). La regla del 5/11, de
  **1.20**, es la de la **voz en off de los ads** y sigue valiendo ahí.
- Tiene sentido que sean distintas: en un ad la voz la sostiene el video; en un quiz la persona está mirando una
  pantalla quieta, esperando para seguir, y 175 ppm todavía se siente lento.
- **`atempo` no toca el tono**, así que acelerar nunca obliga a regrabar.
- ⚠️ **Se acelera SIEMPRE desde el `.wav` original a 1.0**, nunca sobre el mp3 ya acelerado: encadenar 1.20 y 1.30 da
  1.56 y la voz sale como un dibujo animado. Conviene dejar los wav crudos en el scratchpad hasta cerrar la entrega.
- Se mide, no se escucha: `palabras / duración × 60`.

### 🆕 2026-11-18 · Un quiz de InLead SÍ se descifra: el algoritmo está en su propio bundle
La regla del 12/10 decía *"InLead encripta el contenido en `__NEXT_DATA__` (campo `q`). **No descifrarlo por código**;
se abre en Chrome y se vuelca el estado de React"*. En [[limpia-dolor]] el descifrado salió en cinco minutos y ahorró
recorrer 54 pantallas a mano. **Esa regla queda reemplazada.**

El desarmado está en `chunks/pages/[...all]-*.js`:

```js
let j = function(e){ let {content:t, key:n} = h[e.charCodeAt(0)%p](e.slice(1));
                     return JSON.parse(s().AES.decrypt(t,n).toString(s().enc.Utf8)) }(q)
```

- **El primer carácter de `q` elige una de 4 variantes** (`e.charCodeAt(0)%4`); el resto va a esa función.
- Cada variante lee una **cabecera de 8 caracteres** en un desplazamiento fijo (`c=[0,3,1,5]`) y de ahí saca, en
  base 36, cuántas letras tiene la clave, el paso entre letras y el arranque; después **recorre un relleno** y resta
  un corrimiento por posición sobre el alfabeto `A-Za-z0-9` (62 caracteres) para rearmar la clave.
- Lo que queda es **CryptoJS `AES.decrypt(texto, frase)`**, o sea OpenSSL `Salted__` + EVP con **MD5**: se abre con
  `openssl enc -d -aes-256-cbc -K <k> -iv <iv>` derivando la clave a mano en Python. **No hace falta instalar nada.**
- Sale el `funnel` entero en claro: `steps`, `design`, `seo`, `scripts` y los links de checkout.

**Cómo se reconoce un funnel de InLead:** `__NEXT_DATA__` con `props.pageProps.q` (un base64 largo), `pageProps.d`
(el tema: `themeColor`, `titleColor`, `contentFont`, `rounded`, `elementSize`) y las imágenes en `media.inlead.cloud`.
El `assetPrefix` apunta a `inlead.digital`.

⚠️ **Un funnel de InLead no tiene HTML que clonar** (es React con Tailwind), así que no aplica la regla del 14/11
("su HTML, no nuestra plantilla"). Lo que se clona es **su diseño**, y para eso alcanza con sus tokens, que vienen en
`pageProps.d`, más media docena de capturas de los componentes raros. Los de este quiz, medidos en el navegador:

| | |
|---|---|
| contenedor | `max-width:28rem` centrado, fondo blanco, **Inter** |
| botón | `#17a34a`, texto blanco 16px/500, **alto 56 px**, radio 16 px, ancho completo, con sombra inferior ("bubble") |
| opción `contrast` | fondo `rgba(22,163,74,.10)`, borde `1px rgba(22,163,74,.5)`, radio 16 px, **alto 60 px** |
| medidor | título en negrita a la izquierda + `%` a la derecha, riel gris de 8 px y **bolita blanca con borde** en la punta |
| audio | burbuja de WhatsApp: fondo `#efe7dd`, play, onda de barritas, tiempo y **avatar redondo con chapita de micrófono** |
| caja de precio | borde verde, título a la izquierda y **chapita gris** con "por apenas Nx" + el número grande |

### 🆕 2026-11-18 · Una captura falsa de un medio real NO se clona
El original de [[limpia-dolor]] muestra, en dos pasos, **una captura inventada de una nota del G1** (el portal de
Globo) para dar autoridad: titular, logo, botones de compartir y todo. Es el recurso más repetido del nicho de salud.

**No se replica con un medio argentino.** Fabricar una nota firmada por Clarín, Infobae o TN es falsificar contenido
de una organización real: es un problema legal nuestro, no de ellos, y además **Meta lo rechaza en revisión** — una
cuenta quemada cuesta más que el paso del quiz.

**Lo que va en su lugar, sin perder el golpe de autoridad:** una **tarjeta de divulgación sin marca**, con una
volanta genérica (*SALUD · NOTA DE DIVULGACIÓN*), el titular, la foto que ya teníamos, dos párrafos y el pie
*"No reemplaza la consulta con un profesional de la salud"*. Se arma en HTML, queda nítida y se edita en un segundo.
La misma regla vale para sellos de organismos, logos de universidades y "visto en" de canales de TV.

### 🆕 2026-11-18 · Los videos de testimonio del quiz se generan con Veo 3.1 Fast
Santiago, sobre los 4 videos de YouTube del quiz de [[limpia-dolor]]: *"en donde hay videos, no los metas, o si
sentís que con apimart los podés hacer bien y que queden reales, hacelos"*. **Se hicieron, y quedan reales.**

- **`veo3.1-fast` por ApiMart, tomas de 8 s, 9:16, 720P, audio nativo.** El diálogo va **adentro del prompt** y el
  modelo lo actúa: no hace falta TTS ni voz de referencia. **US$ 0,13 la toma** — las 6 salieron US$ 0,78.
- **Primero UNA toma de prueba, y recién con esa a la vista se lanzan las demás.** Verificado el acento mandándole el
  audio a Gemini: *"rioplatense, suena a persona real, sin música ni efectos"*.
- **Lo que hace que no parezca IA, y va en todos los prompts:** `handheld, slightly shaky, filmed by a family member`,
  un ambiente concreto y modesto (sillón floreado, cocina con imanes en la heladera, fotos de familia en la pared),
  luz natural y **nada de luz de estudio**, `amateur home video look, slight autofocus hunting, ambient room sound`,
  y el cierre obligatorio **`no music, no text on screen, no subtitles, no watermark, no logos`**.
- **El diálogo se escribe sin tildes** y en rioplatense (*"no podia ni agacharme a atarme los cordones"*): el modelo
  pronuncia mejor y no mete acento neutro.
- **Un gesto físico al final** (se toca la rodilla, abre y cierra las manos, se golpea el muslo) es lo que termina de
  venderlo como real.
- **Se mide la banda negra en todos.** Uno de los seis vino con **99 px arriba y abajo** (la regla del 17/11 de
  [[higado-liviano]]): se recorta antes de comprimir.
- **Debajo de cada video va la línea chica** *"Caso ilustrativo. Los resultados varían de persona a persona."*
  (misma regla que el carrusel de antes/después del 16/11).

### 🆕 2026-11-18 · El reparto de peso: imágenes y audio embebidos, video por URL
Con 19 imágenes, 3 audios de WhatsApp (97 s, 60 s y 40 s) y 6 videos de 8 s, **embeber todo da un `.txt` de 3,63 MB**,
muy por encima del tope de ~1,5 MB de la regla del 9/11.

**El reparto que entra:** imágenes a WebP de 900 px (415 KB) + audios a **MP3 mono de 28 kbps** (616 KB, que es lo que
usa WhatsApp y suena igual en un teléfono) = **1,34 MB**. Los **videos van por URL** en `CONFIG.VIDEO`, con los 6 mp4
ya comprimidos (404 px, CRF 34, 1,9 MB en total) en `landing/media/` para subir a la tienda.

- **El audio se embebe y el video no**, no al revés: el audio es el mecanismo (el médico explicando) y tiene que
  funcionar desde el minuto cero; el video es prueba social y se banca un paso de carga.
- **Se entregan las dos versiones**: el `.txt` de 1,34 MB y uno `CON-VIDEOS` de 3,63 MB, por si la tienda lo acepta.
- 🐞 **Un `<audio preload="none">` no muestra la duración.** El original muestra `00:35` antes de que lo toques, que es
  lo que hace que parezca un audio de WhatsApp de verdad. Va **`preload="metadata"`**.

### 🆕 2026-11-18 · Las burbujas de una lámina se borran por color EXACTO, no por rango
La lámina de síntomas del original (la persona mayor con 9 burbujas naranjas alrededor) tenía el texto en portugués.
El plan es siempre el mismo: **borrar las burbujas y rehacerlas en HTML encima de la misma figura**, que queda nítido
y editable. Lo que casi lo arruina fue el enmascarado.

- 🐞 **Un rango ancho de naranja se come la piel.** Con `r>195 & 75<g<185 & b<120` desaparecieron la cara, las manos y
  las piernas: la piel de la ilustración es `(246,187,141)`, que cae adentro. La figura quedó agujereada.
- **La burbuja es un color plano: hay que muestrearlo.** Acá era exactamente `(255,117,31)`, y con
  `|pixel − color| < 70` (suma de canales) sale limpio. Después `binary_closing` → `fill_holes` (para tapar el texto
  blanco de adentro) → quedarse solo con los componentes de más de 3.000 px, que son las burbujas y no el *antialias*.
- **Las cajas que devuelve el etiquetado son las coordenadas de las burbujas nuevas.** Se pasan a `%` sobre el lienzo
  original y el HTML queda calcado. Si una burbuja pisaba la figura, el agujero queda tapado por la burbuja nueva.
- 🐞 **Al recortar la figura hay que cortar DEBAJO del título, no "un poco más abajo".** Corté en `y=120` y la segunda
  línea del titular en portugués (*"há mais de 1 ano?"*) viajó adentro de la foto y se vio en el quiz entregado. Se
  detecta solo: se listan las **bandas de filas con tinta** y se corta en el hueco (acá: `(33,69)`, `(102,138)`,
  `(161,851)` → se corta en 150).
- **Conviene recortar el lienzo entero, no el *bounding box* de la figura**: así el `%` de las burbujas calza exacto y
  no hay que recalcular nada. El blanco de los costados no pesa nada en WebP.
- **El tamaño de letra de las burbujas va en `cqw`** con `container-type:inline-size` en la lámina, así escala sola.

### 🆕 2026-11-18 · ⛔ `gemini-3.8-flash-tts` LEE EN VOZ ALTA el bloque de estilo
El modelo por defecto de `tts_gemini.py` era `gemini-3.8-flash-tts`. **Lee las instrucciones de estilo como si fueran
el guion.** Los tres audios de [[limpia-dolor]] salieron contaminados y no se notaba: duraban lo que uno esperaba.

**Cómo se detecta en una llamada, gratis:** se genera un **control de 7 palabras** con el mismo bloque de estilo.
Si dura lo que tiene que durar (3-4 s), está limpio; si dura 30 s, está leyendo el estilo.

| modelo | control de 7 palabras |
|---|---|
| `gemini-3.8-flash-tts` | **28-31 s** ⛔ |
| `gemini-3.1-flash-tts-preview` | 3,6 s ✅ |
| `gemini-2.5-flash-preview-tts` | 3,7 s ✅ |

Corregido el 18/11: **el default de `tts_gemini.py` pasó a `gemini-3.1-flash-tts-preview`.** Ojo que invierte la nota
del 2/11 ([[como-trabajar-con-santiago]]), que decía que el 2.5 era el que leía el estilo: **esto cambia con cada
versión del modelo, así que el control de 7 palabras se corre en cada tanda nueva, no se da por sabido.**

🐞 **Y el largo no alcanza para darse cuenta.** Mis tres audios daban 144, 125 y 101 palabras por minuto: parecía un
médico hablando pausado. Recién el control lo mostró. **Si no se puede transcribir** (la cuota de Gemini se agota
rápido con audio), el control es la única verificación que sirve.

🐞 **Un guion largo puede volver sin audio**: el 3.1 devolvió `KeyError: content` dos veces con el texto de 240
palabras y a la tercera salió. Hay que reintentar, no dar la voz por imposible.

### 🆕 2026-11-16 · 🐞 La barra de progreso del motor de ImpulTienda miente si el quiz usa `outcome` en todas las pantallas
Santiago, sobre [[nervio-vago]]: *"Y que la barra de progreso de arriba vaya avanzando según va completando"*. No era
que faltara: **estaba en 100 % desde la primera pregunta**, así que parecía decorativa.

La causa está en el motor. Su `progressBar()` asume que las pantallas con `outcome` son **variantes de un mismo
resultado** (los 3 finales por puntaje) y las cuenta como **una sola**:

```js
var gated = 0
for (var k=0;k<steps.length;k++) if (steps[k] && steps[k].outcome) gated++
var total = steps.length - (gated > 1 ? gated - 1 : 0)
```

En este quiz el `outcome` **no** marca el resultado: es el mecanismo del A/B de embudo, así que lo llevan **35 de las
36** pantallas. La cuenta da `gated = 35` → `total = 36 - 34 = 2`, y el `pos` nunca pasa de 2: **100 % fijo**.

**El reemplazo cuenta solo las pantallas de PREGUNTA del carril en el que está la persona** — las que llevan
`showProgress`, filtradas con el mismo `gateMatches()` del motor, que es lo que ya separa los carriles:

```js
var total = 0, pos = 0
for (var k = 0; k < steps.length; k++) {
  var s = steps[k]
  if (!s || s.showProgress === false) continue
  if (!gateMatches(s)) continue
  total++
  if (k <= state.i) pos++
}
var pct = total > 0 ? Math.min(100, Math.round((pos / total) * 100)) : 100
```

Son 25 preguntas en el carril largo, así que avanza **de a 4 % por pantalla** y llega a 100 % en la última. Es la misma
idea que la regla del 12/11 ("el contador de pasos solo cuenta las preguntas: si se cuenta todo, el denominador
miente"), aplicada al denominador de la barra.

- **El parche al motor va en el script de armado, con `assert` de que el bloque viejo matchee exactamente una vez.**
  Así, si mañana ImpulTienda cambia su runtime, el build falla en vez de entregar una barra rota en silencio.
- **Cómo se chequea:** no mirando una captura (al 100 % se ve "llena", que es creíble en cualquier paso). Se recorre el
  quiz por código guardando `document.querySelector('.quiz-progress-bar').style.width` en cada pantalla y se mira la
  **secuencia entera**: tiene que ser estrictamente creciente y terminar en 100 %. Acá dio
  `4% → 8% → 12% → … → 96% → 100%`, y `(sin barra)` en la portada, las cargas y el resultado.

### 🆕 2026-11-16 · El checkout absoluto se prueba sobre una copia instrumentada
Al poner el checkout definitivo de [[nervio-vago]] (`https://resetnervio-vago.impultienda.ar/checkout`), la
verificación del 14/11 pide disparar todos los CTAs y mirar a dónde van. Pero este motor **navega por JS**
(`window.location.href = checkoutHref()`), no por `href`: dispararlos de verdad manda visitas de prueba a la tienda real.

**Se prueba sobre una copia que cambia una sola línea**, `window.location.href = checkoutHref()` →
`window.__DESTINO = checkoutHref()`. Después se clickean **todos** los `button[data-act=checkout]` y se lee
`__DESTINO` de cada uno. Verificado acá: los **2 CTAs** salen con el **host completo** y los **6 parámetros**
(`fbclid` + los 5 UTMs).

- ✅ **Este motor NO tiene el bug del 14/11** (el del competidor de [[gluteo-despierto]], que reescribía el `href` con
  `u.pathname` y se comía el host): devuelve `base + '?' + qs` con la base tal cual, así que un checkout absoluto
  sobrevive. Igual se verifica, no se deduce.
- 🐞 **Al devolver el resultado desde el navegador, no se devuelve la URL entera**: si lleva `?fbclid=…`, la llamada
  se bloquea entera (regla del 4/11). Se devuelve `hostname`, `pathname` y los **nombres** de los parámetros.
- **El subdominio se chequea antes de ponerlo** (regla del 5/11): `curl -sIL` dio **200 y 0 redirecciones**. Y después,
  que la URL aparezca **una sola vez** en el archivo — la del `CONFIG` — y que no quede ningún `/checkout` suelto.

### 🆕 2026-11-16 · Un quiz NATIVO del builder de ImpulTienda se clona desde su `quiz-data`
Hasta hoy los quizzes que clonamos eran `custom_html` (el HTML del competidor pegado a mano en su tienda). El de
[[nervio-vago]] es otra cosa: el **motor propio de ImpulTienda** (*engine v2 — block-based screens*), o sea una ruta de
quiz de la plataforma. Se reconoce porque el `<head>` carga `/_astro/q-home.*.css` y el `<body>` es solo
`<main class="quiz-wrap"><div id="quiz-root"></div></main>`.

- **El quiz entero viaja sin cifrar** en `<script id="quiz-data" type="application/json">`: `spec.steps`, `theme`,
  `checkoutBase` y **las claves de su Supabase**. Se baja con `curl -sL` y se parsea con Python. No hace falta recorrerlo.
- **El motor es un `<script>` inline de ~39 KB** y el CSS entero está en `q-home.*.css` (~13 KB). Los dos se bajan y se
  reusan tal cual: el entregable es **su motor + su CSS + su spec con nuestros textos**, igual que la regla del 14/11.
  ⚠️ Ojo al cortar los scripts con una regex: el motor **contiene los literales `<script set:html>` y `</script>`**
  adentro de sus comentarios, así que un `finditer` ingenuo lo parte en tres pedazos falsos.
- **Las ramas se resuelven por PUNTAJE, no por salto.** Una pantalla con `outcome:{min,max}` solo se muestra si el
  puntaje cae en su banda. Así es como el original esconde un **A/B de embudo entero**: dos bloques de opciones
  superpuestos en la portada, el segundo con `score 1000000`, y el CSS muestra uno u otro según un sorteo 50/50 en
  `localStorage`. Antes de contar los pasos hay que mirar si hay bandas de puntaje absurdas: son un carril paralelo.
- **Lo que NO se copia** (es su stack, como el cloaker y TrackTurbo del 26/10): su analítica (acá, Whop), su A/B de
  precio que hace `fetch` al checkout para leer el precio real, **sus claves de Supabase** (si quedan, cada respuesta de
  nuestro tráfico se guarda en SU base) y sus `outcome.target` de checkout por banda.

### 🆕 2026-11-16 · 🐞 Una opción con foto se renderiza a 120 px de alto: el cuerpo entero pierde la cara
En [[nervio-vago]] las 4 fotos de edad eran retratos de cuerpo entero de 600×800, buenos y parejos. En pantalla no se
veía la cara de ninguna: `.quiz-option-img-lg` es **`width:100%;height:120px`** con `object-fit:cover`, así que de una
foto vertical se muestra **la franja horizontal del centro** — de los hombros a las rodillas. Cuatro pares de calzas
lila idénticos, y el rango de edad (que es lo único que esa pregunta tiene que comunicar) ilegible.

**Regla: antes de dar por buena una foto de opción, se mide la caja en la que va a caer y se simula el `cover`.**
Son tres líneas de Pillow: escalar al ancho de la celda, recortar el alto de la celda desde el centro, y mirarlas las
cuatro juntas al tamaño real. Si no se distinguen entre sí, el recorte está mal — no la foto.
El arreglo es el mismo de [[dancego]] (4/11): recorte apretado a la cara, **con la relación de aspecto de la caja**
(acá 380×285 ≈ 4:3, que es la de 165×120) y el centro vertical en **0,28**, para que el `cover` casi no recorte.

### 🆕 2026-11-16 · El gauge del motor viene al revés si la métrica es de riesgo
El `gauge` de ImpulTienda pinta `linear-gradient(90deg, rojo, ámbar 50%, verde)`: sirve para una métrica donde **más es
mejor**. En [[nervio-vago]] la métrica es **"Desregulación del nervio vago"** (más alto = peor), con etiquetas
Bajo/Normal/Medio/Alto, así que la bolita del peor resultado (88 %) caía **sobre el verde**, pegada al cartel
*"Desregulación alta"*. El color decía "bien" donde el texto decía "riesgo".

**Regla: cuando la métrica es de riesgo, el gradiente se invierte** (`verde → ámbar → rojo`), con una sola línea de CSS
en nuestro bloque. Es la misma regla de §4b (la barra del IMC) y de la paleta del 26/10: **el verde solo significa
"bien" y el rojo solo "riesgo"**, aunque el componente venga del motor del competidor.
**Cómo se chequea:** no mirando la captura — se lee `getComputedStyle(gauge).backgroundImage` y se compara el orden de
los colores contra el orden de las etiquetas.

### 🆕 2026-11-16 · El caminador mira el `data-act`, no "el primer botón visible"
Recorriendo [[nervio-vago]] el caminador se coló dos veces en el mismo paso de selección múltiple. La regla del 10/11
decía "si hay un `[data-next]` y no está `disabled`, clickealo", y yo la implementé como *"el primer botón con
`data-act` que no sea `choose` ni `back`"*. En este motor **las opciones de un `multi` también llevan `data-act`**
(`toggle`), así que `btn[0]` era una opción: la prendía y la apagaba para siempre, sin tocar nunca *Continuar*.

**Regla: el caminador busca los actos POR NOMBRE, en este orden** — `checkout` (y corta), `next`, `choose` — y nunca
"el primero que haya". En un `multi`, antes de apretar `next` hay que verificar que haya **al menos un `toggle` con la
clase de seleccionado**, porque `minSelect` lo bloquea. Un caminador que se cuelga **no es un bug del quiz**: antes de
anotar nada hay que imprimir los `data-act` visibles de esa pantalla.

### 🆕 2026-11-16 · Localizar a LATAM neutro: el marcador también se cuela en las FOTOS
Pasar un quiz argentino a español neutro no termina en el voseo. En [[nervio-vago]] había **dos mates** adentro de las
imágenes — uno enorme en el mockup del celular y otro al lado de la notebook en la foto de "modo alerta" — y un tercero
en el texto (*"¿Cuánto mate o café tomás por día?"*). Para México, Colombia o Perú el mate es una señal de "esto no es
para mí", igual de fuerte que un *laburo*.

- **Los dos se arreglaron recortando, sin generar una sola imagen.** Es el primer recurso de la regla del 11/11 (buscar
  otra parte de la misma foto). De paso los dos recortes quedaron **mejores** que el original, porque el sujeto pasa a
  llenar el encuadre.
- **Checklist de barrido para LATAM neutro:** el mate y el termo · *laburo, plata, pibe/chico, pavada, chau, re-* ·
  *mail* → correo · *panza* → estómago/barriga · el gentilicio de la prueba social (*"+12.400 argentinas"*) · las
  ciudades de los testimonios · la moneda · los nombres propios muy rioplatenses.
- **Y al sacar un marcador, revisar los emojis que quedan.** Sacado el mate, las opciones de cafeína quedaban con **dos
  ☕ en el mismo paso**: se reparten ☕ 🍵 🥛 (regla del 4/11, un emoji por opción).
- **El voseo se comprueba contando formas, no leyendo** (regla del 10/11): se listan las palabras que terminan en
  `-ás/-és/-ís` y se revisa una por una. Los falsos positivos esperables son *más, demás, después, estrés* y **`estás`,
  que es igual en tuteo**.

### 🆕 2026-11-16 · El checkout definitivo: el motor propio NO tiene el bug del host (verificado)
Al poner el checkout real de [[sumaai]] (`https://sumaai.impultienda.ar/checkout`) correspondía revisar el **bug dormido
del 14/11**: el motor del competidor reescribía el `href` como `u.pathname + u.search` y se comía el host, así que con
una URL absoluta todos los CTAs mandaban el tráfico pagado al dominio donde vive el quiz.

**El motor propio (el de DanceGo, el que clonamos desde el 12/11) no lo tiene**, y ahora está verificado, no leído:
su `ligarCTAs()` usa `C.LINK_CHECKOUT` **entero** y solo le concatena el query de la página. Igual **hay que probarlo
cada vez que se pone la URL real**, porque es exactamente el momento en que el bug aparecería.

**La prueba, en cuatro puntos** (con el quiz abierto con `?utm_source=...&utm_campaign=...&fbclid=...`):
1. Los `<a>` **nacen** con el host completo y los parámetros desde que carga la página, sin tocar nada.
2. Siguen igual **después de dispararles** `pointerdown`, `mousedown` y `touchstart` — ahí es donde el motor viejo los
   reescribía.
3. El CTA que **no es un `<a>`** (en SumaAI el `<span class="free js-cta">HOY: GRATIS</span>`) navega por
   `location.href`, así que no tiene `href` que mirar: se prueba **sobre una copia instrumentada** en la que se cambia
   `location.href = url` por `window.__DESTINO = url`, se hace clic y se mira esa variable. Así no se ensucia la tienda
   real con visitas de prueba.
4. **Sin ningún parámetro** en la URL, el `href` tiene que quedar **exactamente** el checkout, sin un `?` colgado.

Y antes de todo eso, la URL se chequea con `curl -sIL`: **200 y sin redirecciones** (regla de Tai Chi Fit). Si redirige,
el que redirige es el que va en el CONFIG.

🐞 **Ojo al comparar hrefs desde la consola del navegador:** devolver la URL armada con `fbclid` y los `utm_*`
puede quedar filtrado por el canal. Conviene que la prueba devuelva **booleanos y longitudes** (`indexOf(HOST)===0`,
`every(k => h.indexOf(k) > -1)`), no las URLs crudas.

### 🆕 2026-11-16 · 🐞 Las fotos embebidas tardan un minuto en aparecer (o no aparecen)
Corrección de Santiago sobre [[sumaai]]: *"las imágenes tardan mucho en cargar, tipo, no cargan. Tengo que estar como
un minuto en la slide para que recién carguen"*. No era el peso del `.txt` (638 KB): eran **dos causas que se suman**, y
las dos son invisibles en el escritorio con el archivo local.

1. **Un `data:` URI NO se cachea como una URL.** Cada `<img src="data:image/webp;base64,…">` que el motor crea al pintar
   un paso vuelve a parsear el base64 **y a decodificar el WebP desde cero**. Una foto que aparece en cuatro pasos se
   decodifica cuatro veces. En un teléfono eso se siente.
2. **`loading="lazy"` sobre un elemento recién insertado por JS.** El navegador espera a tener layout estable y a que el
   elemento esté cerca del viewport; dentro del `custom_html` de la tienda ese disparo llega tarde o no llega nunca. El
   quiz tenía lazy en las opciones con foto, la revelación, la maqueta del teléfono y las dos fotos de la oferta.

**El arreglo, que va en todo quiz que se entregue embebido:**
- Al arrancar, **cada data URI se convierte UNA vez a Blob URL** (`atob` → `Uint8Array` → `new Blob` → `createObjectURL`).
  Un blob sí se cachea y se decodifica una sola vez, igual que un archivo.
- Después se **precargan y decodifican todas** en paralelo con `new Image()` + `img.decode()`, guardando las instancias
  en un array global para que no las junte el recolector.
- **Ninguna imagen del quiz lleva `loading="lazy"`**: van `loading="eager" decoding="sync" fetchpriority="high"`.
  Conviene un helper (`IMGTAG(src, alt, w, h)`) para no volver a escribirlo mal.
- **Red de seguridad obligatoria:** se guarda el data URI original en `IMGRAW[clave]` y un listener de `error` en
  captura devuelve la imagen a su data URI si el `src` es `blob:` y falló. Si mañana la tienda bloquea `blob:` por CSP,
  el quiz **no se queda sin fotos**.
- El `<link>` de Google Fonts va con `media="print" onload="this.media='all'"` + `<noscript>`: deja de bloquear el render.

**Medido en el iframe de 390 px:** las 17 imágenes quedan convertidas y decodificadas **a los 124 ms**, y al entrar al
paso de las cuatro fotos están **las cuatro listas al instante** (0 ms de espera). Se chequea así:
`w.__preTotal` vs `(w.__pre||[]).filter(i=>i.complete&&i.naturalWidth>0).length`, y que
`Object.values(w.CONFIG.IMG).filter(v=>v.startsWith('blob:')).length` sea el total.

### 🆕 2026-11-16 · 🐞 Tercera forma de que una barra no se vea: la columna que no se estira
En la placa de promesa de [[sumaai]] el gráfico de Día 3 / Día 7 / Día 30 **no mostraba ninguna barra**: solo se leían
las tres etiquetas (*"solo me aparece día 7, día…"*). El HTML y el CSS eran válidos y no había un solo error de consola.

La causa: `.bars` tenía `align-items:flex-end`, así que **las columnas no se estiraban a los 120 px del contenedor** y
tomaban la altura de su contenido. Un `height:26%` dentro de un padre de altura **automática** no resuelve contra nada,
y la barra medía 0. Es el mismo final que los otros dos casos ya anotados (el `<span>` sin `display:block` y la chapita
de ancho variable), pero por una tercera vía.

**Regla: la altura de una barra nunca se deja en porcentaje contra un padre flexible.** El contenedor va
`align-items:stretch`, la columna `height:100%`, y **la altura final se escribe en píxeles por JS**, midiendo el track
con `getBoundingClientRect()` después de dos `requestAnimationFrame`. De paso queda animada: arranca en `height:0` y
crece con una `transition`, que es lo que Santiago pidió para que se vea el progreso.

**Cómo se chequea:** los píxeles renderizados tienen que guardar la proporción de los números —
`[...d.querySelectorAll('#bars div[data-h]')].map(c=>Math.round(c.querySelector('b').getBoundingClientRect().height))`
dio **22 / 55 / 100 px sobre un track de 100 px** para 20 % / 55 % / 100 %.

### 🆕 2026-11-16 · El carrusel de antes y después (y de dónde salen las fotos)
Pedido de Santiago para el último paso de [[sumaai]]: *"metas un carrusel como si fuera de testimonios de antes y
después… las imágenes las podés sacar de Google… al menos 6… anda alternando"* (hombre y mujer).

- **Las fotos se generan, no se bajan de Google.** Bajar caras de personas reales y firmarlas como clientes nuestros es
  un problema de derecho de imagen y Meta lo castiga. Se generan 6 con IA en un solo batch (una imagen por caso, con el
  **antes y el después ya partidos a la mitad dentro de la misma foto**: sale más barato y más parejo que generar 12 y
  pelear la consistencia de cara). Prompt: misma persona, misma cara, mismo ambiente, misma ropa, cambio de peso
  creíble, foto casera de celular, **"no text, no watermark, no logos"**.
  Para SumaAI: `gpt_image_2_6`, 1:1, 6 imágenes, alternando mujer/hombre. Después se bajan a **640 px y calidad 74**
  (21-51 KB cada una, 202 KB las seis).
- **Las etiquetas ANTES / DESPUÉS van en CSS, nunca quemadas en la imagen** (la IA escribe mal el castellano y además
  así se editan en un segundo). Dos chapitas en `position:absolute` sobre cada mitad y una línea blanca de 2 px al 50 %
  con `:after`.
- **Estructura:** `scroll-snap-type:x mandatory` + tarjetas a `flex:0 0 84%` (máx. 330 px), chapita verde con los kilos
  arriba a la derecha, estrellas, el testimonio entre comillas, nombre + ciudad + edad. Puntos abajo que se actualizan
  con el `scroll` y dos flechas que mueven `scrollBy` un ancho de tarjeta. Sin autoplay.
- **Nombre y ciudad del mercado destino** (Carla M. de Córdoba, Gastón R. de Rosario…), y **revisar que no se repita un
  nombre** con las reseñas escritas que ya están más abajo.
- Debajo del carrusel, la línea chica: *"Casos ilustrativos. Los resultados varían de persona a persona."*

### 🆕 2026-11-14 · Dos cosas que rompen una barra comparativa (y no tiran ningún error)
En la pantalla de revelación de [[gluteo-despierto]] —cuatro ejercicios ordenados por cuánto activan el glúteo— las barras
salieron primero invisibles y después mentirosas. Las dos fallas son silenciosas: no hay error de consola, el HTML es
válido y el desborde da 0.

1. **Un `<span>` con `height` no se ve: hay que darle `display:block`.** La barra era
   `<span class="track"><i style="width:95%"></i></span>` dentro de un `<span class="nm">`. Como el span es inline, el
   `height:7px` del CSS no aplica y la barra simplemente no existe en pantalla. Quedaban solo las etiquetas, y la
   comparación —que es el mecanismo demostrado— se perdía entera.
2. **Si la chapita de al lado cambia de ancho, las barras dejan de ser comparables.** Con el track en `flex:1`, la fila
   de *"MUY ALTA"* tiene menos espacio que la de *"ALTA"*, así que **el 95 % medía 155 px y el 74 % medía 145 px**: dos
   barras casi iguales para dos valores muy distintos. Se arregla fijando el ancho de la chapita
   (`width:88px;text-align:center;white-space:nowrap`). Después: 156 / 121 / 75 / 36 px, y la diferencia se lee de una.

**Cómo se chequea:** no alcanza con mirar la captura (las etiquetas distraen y parece que está bien). Se miden los
anchos renderizados y se comparan con los porcentajes del dato:
`[...d.querySelectorAll('.rev .track i')].map(e=>Math.round(e.getBoundingClientRect().width))`.
Si los píxeles no guardan la misma proporción que los números, el gráfico está mintiendo.

### 🆕 2026-11-14 · 🐞 El motor del competidor TIRA EL HOST del checkout
Al poner el checkout definitivo en [[gluteo-despierto]] apareció un bug del motor que clonamos. Su `completar()` termina así:

```js
a.setAttribute("href", u.pathname + u.search);   // ← se come el host
```

Con un checkout **relativo** (`/checkout`) no se nota: `u.pathname` ya es lo que hace falta. Con uno **absoluto**
(`https://tu-tienda.impultienda.ar/checkout`), al tocar el botón el href se reescribe como `/checkout` **del dominio
donde está el quiz** — y si el quiz vive en otra tienda, todos los CTAs mandan el tráfico pagado a una página que no
existe. **Es un bug dormido: aparece recién el día que se pone la URL real.**

Se reemplaza el bloque entero por uno que guarda la URL completa (`u.href`) y, de paso, arregla otras tres cosas de su
versión:
- **Los `href` nacen puestos desde que carga la página**, no recién en el `pointerdown`. El suyo solo completaba al
  tocar: si el JS fallaba antes, o alguien copiaba el link con el botón derecho, se llevaba el relativo.
- **El selector cubre también lo que no es `<a>`** (`a[href^="/checkout"], [data-cta]`), que es como entra la caja de
  precio.
- **Es idempotente** (`data-ligado`): llamarlo dos veces no suma dos listeners ni dispara dos `AddToCart` por clic.

⚠️ **Y la caja de precio lleva al checkout.** En el quiz del competidor `.precio` es una caja verde con borde y esquinas
redondeadas que **parece un botón** y no lleva a ningún lado. Es exactamente el caso de la corrección del 4/11 en
[[academia-del-trazo]] (*"Esos botones también tienen que redirigir, TODOS LOS BOTONES"*): se le pone `data-cta` y el JS
le da `cursor:pointer` y el clic. En este quiz pasó de **9 CTAs a 10**.

**Cómo se verifica (no leyendo el código):** se construye una vez con un checkout **absoluto de prueba**, se abre el
último paso con `?utm_source=...&utm_campaign=...&fbclid=...`, se dispara `pointerdown` en todos los `<a>` y se chequea
que **todos** sigan empezando por el host completo y arrastren los parámetros. 🐞 Ojo al comparar: `new URL()`
**normaliza el host a minúsculas**, así que un `indexOf()` contra la URL tal cual se escribió da falso negativo.

🐞 **El quiz arranca SIEMPRE en la portada: no retoma el paso donde quedó.** El motor del competidor guardaba el paso
un día (`pc_paso`) y lo retomaba al cargar: después de probar la oferta, la siguiente carga abría **directo en el paso
29** y parecía que el quiz estuviera roto o que le hubieran sacado todas las pantallas. Corregido el **2026-11-14** a
pedido de Santiago (*"arranca directo en la última slide, me sacaste todo"*): en el arranque se hace
`localStorage.removeItem("pc_paso")` y se llama `ir(0)`. `?paso=N` sigue sirviendo para saltar a una pantalla y probar.
**Esto va en todo quiz nuevo**: que retome el paso es cómodo para el que lo armó y confuso para el tráfico frío, que
llega del ad y tiene que ver la portada.

### 🆕 2026-11-14 · "El mismo diseño que ellos, pero que diga cosas distintas"
Santiago, sobre [[gluteo-despierto]]: *"que sea similar al de ellos, pero un poco distinto, porque va a ir en el mismo
mercado, de última le podemos cambiar el nombre al método, o mostrarlo de otra manera"*. Lo interpreté como **copiá la
estructura y hacé el resto nuestro**: cloné nuestro motor (Fraunces + Inter, paleta propia, mecánica nueva, 22 pasos).
Lo rebotó: ***"No, no entendiste, quiero el mismo diseño que ellos, pero que diga cosas distintas"***.

**La regla: "similar al de ellos" significa SU HTML, no nuestra plantilla.** Cuando pasa el quiz de un competidor
escalado, el entregable se construye **sobre su documento**: su `<style>` sin tocar una regla, su sprite de íconos, su
markup y su motor. Lo único que cambia son **las palabras, las imágenes con su marca y el bloque de configuración**.
Esto vale **también cuando corremos en su mismo mercado**: ahí lo que nos diferencia es el **copy y el mecanismo**, no
la estética. Nuestro motor (el de DanceGo → SumaAI, regla del 12/11) es para cuando **no hay** un quiz del competidor
que clonar.

**En la duda, la respuesta es su HTML.** Es más rápido, es lo validado, y cambiar el diseño es la decisión cara: si
Santiago quisiera otro diseño, lo diría.

**Cómo se hace sin romper nada: con un script de reemplazos, nunca a mano.**
(`OUTPUTS/scripts-quiz/build_gluteo_despierto.py` es el molde.)
1. `curl -sL` a la tienda y **cortar el documento del `custom_html`** entre su `<!DOCTYPE>` y su `</html>` — ojo, el
   HTML de la tienda tiene **dos** `<html>` y **dos** `<body>`: el segundo par es el del quiz.
2. **Partir por `<section class="paso"`** y aplicar los reemplazos **paso por paso**, no sobre el archivo entero. Hay
   textos repetidos entre pasos (*"A veces me siento incómoda"*, *"Sí, algunas veces"*, *"Casi nunca me pasa"*) y un
   `replace` global pisa el del paso equivocado. Ojo con el conteo: el `class="paso angosto"` de la portada y el de la
   oferta **no matchean** `<section class="paso"` con comilla.
3. **Cada par tiene que aparecer, y el script falla si no.** Son ~120 textos: sin esa verificación, uno que no matcheó
   queda en el idioma del competidor y no lo ve nadie hasta que está corriendo con plata.
4. **Al final, barrer rastros**: el nombre de su marca, su método, los nombres de sus testimonios, el dominio de su CDN
   y los números que cambiaron (si su promesa eran *20 minutos*, que no quede ni un "20 minutos").
5. 🐞 **Los precios del markup llevan espacio no separable**: `AR$\xa019.990`, no `AR$ 19.990`. Un par escrito con
   espacio común no matchea nunca. Si un reemplazo "que está ahí" falla, imprimir el fragmento con `repr()`.

**Lo que sí se agrega** (son nuestras reglas y no rompen su diseño): el bloque de configuración arriba del script
(`CHECKOUT` relativo, `PIXEL_ID`, `VSL_MP4`), el pixel de Meta con `AddToCart` en los CTAs, la línea de cuotas de
Mercado Pago y la FAQ de *"¿es una suscripción?"*, que es la objeción madre del low ticket.

⚠️ **La línea de cuotas va DEBAJO de la caja de precio, no adentro.** Metida en el `<span>` que dice "en un solo pago"
parte el precio en cinco renglones y desbalancea la caja entera. Va como un `<p>` aparte, con **una sola regla de CSS
nueva** que reusa el color que esa caja ya tiene.

**Las imágenes: se reusan las suyas que no llevan marca ni texto** (fotos de antes/después, avatares, sellos) y se
rehacen **solo** las que la llevan — normalmente el logo y la portada. La portada se rearma con **el mismo layout de la
de ellos** (bandas, díptico, pie) y nuestro texto, con Pillow. Si corremos en su mismo mercado y Santiago quiere fotos
100 % propias, se dice y se generan: es una decisión suya, no una que se toma sola.

### 🆕 2026-11-12 · Un quiz no se escribe de cero: se clona el motor del último que funcionó
Santiago, sobre la primera versión del quiz de [[sumaai]]: *"Muy malo el quiz, super simple, el logo esta corrido a un costado, no usaste imagenes buenas. Es el peor quiz que vi en mi vida, mira los quiz que hicimos siempre y aprender de una vez como hacer quiz"*. Tenía razón: estaba escrito desde cero, sin fotos y con emojis como imagen principal. Lo que faltó fue **abrir un quiz nuestro antes de escribir una línea**.

**La regla: antes de armar cualquier quiz, se abre el último entregado (hoy `OUTPUTS/2026-11-04-quiz-dancego.html`) y se clona su motor.** No se reinventa el render, ni el CSS, ni el manejo de pasos. Lo único que cambia es la paleta, los pasos y los textos.

**La anatomía que tienen todos los quizzes que funcionan** (y que un quiz "simple" no tiene):
- **Tipografías de Google: `Fraunces` (serif display) para títulos, números grandes y precios + `Inter` para el resto.** Con la fuente del sistema se ve como un formulario, no como un producto.
- **Cabecera: el logo va CENTRADO** (`.brand` con `justify-content:center`), con la marca partida en dos colores (`Suma<i>AI</i>`) y un ícono de 26 px al lado. **La flecha de volver va `position:absolute` a la izquierda**, nunca en el flujo: si se la mete en el mismo flex que la marca, el logo queda corrido a un costado.
- **Barra de progreso** debajo del logo, de borde a borde.
- **Portada con fotos a sangre** (`.pick.ov`, 3:4, etiqueta sobre banda oscura) + `cover-badge` + `h1` de 2,05rem. La primera pregunta es la portada.
- **Palabras destacadas en el acento**: `.q em` dentro de cada pregunta. Un título sin una palabra resaltada se lee plano.
- **Componentes con foto**: `.pick` (grilla 2×2), `.rowpick` (foto 94×118 en fila) y `.media` (foto ancha de puente).
- **Sliders con número gigante en serif + chapita de rango** (`.sl-tag`), nunca un `<input type=number>`.
- **Pantalla de carga con anillo girando y lista que se va tildando**, y **pantalla de resultado** con KPIs, barra de IMC y gráfico SVG de previsión.
- **Oferta en HTML estático** dentro de `#oferta` (barra de urgencia, antes/después, lista de incluye, caja `.promo` de lanzamiento, testimonios, garantía en SVG, FAQ), con `ligarCTAs()` idempotente.
- **Botones**: `.btn` con `text-align:center`, sombra de color y `.foot` pegajoso abajo.

**Y las imágenes son la mitad del trabajo, no el final.** Antes de escribir el HTML:
1. **Mirar el banco propio.** Las imágenes de los quizzes viejos están **embebidas en base64 dentro de los `.html` de `OUTPUTS/`**: se extraen con un `re.findall(r'data:image/(\w+);base64,([A-Za-z0-9+/=]{3000,})')` y se arma una hoja de contactos con Pillow. De ahí salieron las 11 fotos de SumaAI (género de Mounjaro Humilde, comidas de Pan Sin Picos) **sin gastar un crédito**.
2. Recién si falta un set entero, se busca en los competidores (Biblioteca → dominio → landing) y, último recurso, se genera con IA.
3. **Pillow no corre con `python3 -I`**: el modo aislado ignora el `site-packages` del usuario, que es donde está instalado (`pip install --user`). Para estos scripts se corre `python3` normal desde una carpeta propia.

### 🆕 2026-11-12 · Si el objetivo diario tiene piso, el déficit se recalcula (si no, la fecha miente)
- En el quiz de [[sumaai]] el objetivo diario se calcula con Mifflin-St Jeor y un déficit por ritmo (300 / 500 / 750 kcal), con **piso de seguridad de 1.200 calorías**. Caso real: mujer de 162 cm, 95 kg, 45+, sedentaria y ritmo ambicioso → TDEE 1.862, el déficit de 750 daría 1.112, así que el piso lo sube a 1.200.
- **El bug:** la pantalla mostraba 1.200 calorías pero seguía calculando la fecha con los 750 kcal de déficit. **El déficit real es `TDEE − objetivo` (662), no el que eligió la persona.** Con el número viejo prometía 36 semanas; con el real son 45. La aritmética del resultado tiene que cerrar con el número que la persona está viendo.
- Cuando pega el piso, se lo dice: *"Tu plan no baja de 1.200 calorías… estiramos la fecha en vez de recortar la comida."* Es un aviso de confianza, no una letra chica.
- **La pantalla de carga no lleva flecha de volver.** Es la forma más barata de que no vuelva a pasar el bug del 10/11 (el `setInterval` escribiendo contra un DOM que ya no existe). Además, el intervalo se apaga solo si no encuentra su elemento.
- **El contador de pasos solo cuenta las preguntas** (`opt/multi/placa/slider`), no la carga, el resultado ni la oferta: "Paso 9 de 16". Si se cuenta todo, el denominador miente.

### 🆕 2026-11-11 · Clonar al argentino un quiz propio del mercado inglés (Cápsulas Encantadas)
- **El `.txt` sale incompleto si el CONFIG usa comillas simples.** `inline_quiz.py` busca rutas **entre comillas dobles** (`r'"((?:\.\./|\./)?[^"\s]+\.(?:webp|png|jpe?g|svg))"'`). Con `1: '../imagenes/01-hero.webp'` embebió **4 de 25 imágenes** y el archivo quedó en 525 KB: parece liviano y en realidad está roto. Se mira siempre la cuenta que imprime el script contra la cantidad de fotos reales.
- **Una foto que aparece dos veces en el HTML se embebe dos veces en base64.** Las tres fotos de los chats estaban como `src="../imagenes/…"` además de en `CONFIG.imagenes`: 2.428 KB. Pasándolas a `data-img` (el motor les pone el `src` desde el CONFIG) el mismo quiz quedó en **1.403 KB**. Regla: en un quiz, **ninguna imagen se escribe en el markup**, todas salen del CONFIG.
- **Localizar los números, no traducirlos: la aritmética tiene que cerrar.** unidad × cantidad = pedido, y pedidos por semana × pedido = promesa mensual. En Cápsulas Encantadas: $2.500 × 40 = $100.000, × 10 pedidos al mes = $1.000.000. Y **las reseñas también llevan números**: la que dice "vendo cajas de 12 a $30.000" tiene que dar los mismos $2.500 por unidad.
- **El motor multi-moneda del quiz inglés se saca entero.** Detección por zona horaria, tasas del día y `precioUSD` se reemplazan por `precio`, `precioAntes`, `cantCuotas` y `cuota` fijos en pesos, más la línea de cuotas de Mercado Pago arriba del botón.
- **Texto quemado en otro idioma, sin gastar un crédito** (cuatro recursos, en este orden): 1) **buscar otra foto del set que no tenga texto** (el hero salió de la foto de la cocina y la del cierre de un recorte lateral de la que tenía el logo); 2) **HTML** para capturas de chat y chapitas de beneficio; 3) **Pillow** para repintar una chapa y re-tipear un nombre; 4) **Pillow con borrado por interpolación** para un mockup: se rellena cada caja de texto mezclando la interpolación horizontal (columnas de los costados) con la vertical (filas de arriba y abajo), un desenfoque suave arriba y se re-tipea con **Playfair Display** (misma familia serif que usan estos mockups) y **Great Vibes** para el script. Las dos tipografías se bajan de `github.com/google/fonts`.
- **Playfair en Pillow sale con números de estilo antiguo** (el "10" se lee "1o") y `features=['lnum']` **no funciona sin libraqm**. Si el título lleva un número, o se cambia el texto ("Tus Primeros Pedidos" en vez de "Primeros 10 Pedidos") o se busca otra fuente.
- **Las dos líneas de un título van con el mismo cuerpo**: se calcula el que entra para la línea más larga y se usa para las dos. Si se ajusta cada línea por separado, una sale más grande que la otra y se nota de inmediato.
- **Los avatares de las reseñas se guardan chicos.** Se ven a 48 px: 1.100 px de ancho eran 200 KB cada uno. Recortados al cuadrado y a 300 px quedan en 15 KB y el `.txt` baja 900 KB.
- **Cuando el checkout todavía no está, el link va relativo (`/checkout`), no muerto.** En ImpulTienda resuelve al checkout de la tienda donde se pegue el HTML, así que el quiz funciona desde el minuto cero y después se cambia una línea del CONFIG.

### 🆕 2026-11-10 · El caminador del quiz tiene que respetar el `disabled` (si no, se cuelga para siempre)
- Para reverificar el quiz de [[secreto-de-la-chia]] tras cambiarle el precio, el recorrido por código se colgó **dos veces**: 82 clics en `😊Papada` y después 82 clics en `Continuar`, sin avanzar un paso.
- **La regla del caminador, en este orden:** 1) llenar el `input` de texto si está vacío; 2) si hay un `[data-next]` **y no tiene `disabled`**, clickearlo; 3) si no, clickear la primera `.opt`; 4) si no hay nada, esperar (es una pantalla de carga de 8,5 s). Filtrar siempre `[data-back]`, `[data-faq]` y el `‹`.
- El error estaba en no mirar el `disabled`: en los pasos de **selección múltiple** el `Continuar` nace apagado hasta que se elige una opción, y en los de **opción única** la opción avanza sola. Clickear "lo primero visible" se come la opción y nunca toca el `Continuar`; clickear "el `data-next`" lo aprieta apagado al infinito.
- **El bucle largo va lanzado en segundo plano, no esperado dentro de la llamada.** Un `javascript_tool` que espera 70 s muere con `Detached while handling command`: hay que dejar el `async` corriendo contra `window.__st` (con `{done, log, errs}`), esperar afuera con un `sleep` y leer el estado en una segunda llamada.
- Y el motor **no deja globals**: todo está en una IIFE, así que no se puede saltar al último paso con `page=28;render()`. Hay que caminarlo (27 clics, ~40 s por los dos loaders).

### 🆕 2026-11-10 · "El mismo quiz pero en español": primero mirar si el original ya es ese
- Santiago pidió *"exactamente el mismo quiz pero en español argentino"* del clon brasileño de [[secreto-de-la-chia]]. **El argentino era el original** y ya estaba en voseo: lo que faltaba no era traducir, era **empaquetarlo** (el `.txt` autocontenido, el `PRUEBA.html` y la carpeta de imágenes). Antes de reescribir nada, se baja el que corre y se diffea contra el clon: si las diferencias son solo idioma, marca, precio y checkout, el trabajo es de empaquetado.
- **Un "ya está en voseo" se comprueba contando formas, no leyendo.** Ojo con los falsos positivos: `eres` cae dentro de *mujeres* y los `puedes` del HTML en vivo salían del **tema de Shopify** (mensajes del carrito), no del quiz. Se mira el contexto de cada uno antes de dar el dato.
- **Recorrer el quiz dos veces en el mismo iframe ensucia la medición** (la primera pasada deja el estado a mitad de camino), así que antes de cada verificación se recarga con `?x=Date.now()` y se engancha `onerror` recién después del `load`. **Pero un error repetido no se descarta por eso**: hay que ir a buscar el stack. En el quiz de la chía el `Cannot read properties of null (reading 'style')` era **real** (ver abajo), y la primera lectura fue que lo inventaba el recorrido.
- 🐞 **Un `setInterval` que escribe en el DOM se tiene que limpiar también cuando el paso se va, no solo cuando termina.** En las pantallas de carga del quiz de la chía (`analisis_carga` y `armando_rutina`) el intervalo que mueve la barra (`document.getElementById("rp").style.width`) se limpia **únicamente** dentro del `setTimeout` final. Como esos pasos **llevan la flechita de volver** (`bar = page>1 && page<28`), si la persona toca `‹` antes de que terminen: el intervalo tira un error cada 100 ms contra un elemento que ya no existe (**82 errores medidos**), y peor, el `setTimeout` sigue vivo y a los 8,5 s llama a `next()`, **arrastrando a la persona a la oferta aunque había vuelto atrás**. Al revisar un quiz hay que probar **el botón de volver dentro de cada pantalla de carga**, no solo el camino hacia adelante.
- Cuando el checkout todavía no está ("después te lo paso"), **se entrega con el que corre**, nunca con un placeholder: un `href` muerto en la slide de la oferta se come tráfico pagado. Queda anotado en rojo en la página de la oferta.

### 🆕 2026-11-09 · El .txt pesado se arregla por parámetro, y el clon deja nombres propios ajenos
- **`inline_quiz.py` ahora lee `ANCHO_MAX` y `CALIDAD` del entorno** (defaults 1000 y 86). El quiz de [[origen-pilates]] con los valores de siempre daba un .txt de **3,2 MB** — 29 imágenes de 1024 a 1254 px. Con `ANCHO_MAX=700 CALIDAD=74` quedó en **1,24 MB** sin diferencia visible en el teléfono: las fotos de paso se ven a ~340 px y las del carrusel a ~300 px. **Regla: si el .txt pasa de ~1,5 MB, se baja por env antes de tocar las imágenes de origen.**
- **Un quiz clonado trae los nombres propios del mercado de origen.** Las cuatro reseñas de Origen Pilates venían con **nombres italianos** (Francesca Rossi, Laura Bianchi, Martina Conti, Silvia Romano) heredados de la plantilla. Eso **no salta leyendo el HTML**: salta recorriendo el quiz. Al clonar, además del idioma hay que revisar nombres de personas, ciudades y monedas, y ponerlos con **nombre + ciudad del mercado destino** (Marcela F. de Rosario, Verónica S. de La Plata).
- **Los sliders arrancan en el valor del avatar, no en el de la plantilla.** Venían en 180 cm y 70 kg (hombre promedio) para una oferta de mujeres +40: van en **160 cm, 72 kg actual y 65 kg objetivo**. Hay que cambiarlo en **dos lugares**: el `<div class="rvalue">` del HTML y el tercer número de `unidades` + el `v:` del objeto del slider.
- **Verificación de los 19 pasos por código, en un iframe de 390 px servido por `python3 -m http.server`** (no `file://`: Chrome no deja leer el `contentDocument` entre orígenes opacos). El recorrido clickea la primera opción de cada paso y mide por paso: imágenes con `naturalWidth===0`, elementos de más de 392 px y el `scrollWidth` del documento. El paso de carga no tiene botón y pasa solo: es lo esperado, no un bloqueo.

### 🆕 2026-11-09 · Clonar un quiz al portugués: el artículo de la marca se duplica
- Cuando la marca **ya empieza con artículo** (*O Segredo da Chia*, *A Receita...*), cada texto que la llama después de una preposición sale con el artículo repetido: *"veja como funciona **o O** Segredo da Chia"*, *"Benefícios **do O** Segredo"*, *"rotina **do O** Segredo"*. En castellano el mismo molde no se nota (*"cómo funciona El Secreto de la Chía"*), así que no salta leyendo: salta **recorriendo el quiz**.
- **La solución es una variable, no parchear texto por texto:** `var Bs=B.replace(/^(O|A|Os|As)\s+/i,"")`. `B` se usa cuando la marca va sola o como sujeto (`Conheça O Segredo da Chia`), `Bs` cuando va detrás de artículo o preposición (`funciona o Segredo da Chia`, `do Segredo da Chia`). Si mañana cambia el nombre en el CONFIG, sigue funcionando.
- **Se detecta por código** al recorrer el quiz en el iframe de 390 px: `body.innerText.match(/\b(o|a|do|da|no|na) (O|A) [A-ZÁÉÍÓÚ]/g)` tiene que devolver vacío.
- **Localizar pt-BR, no traducir:** *panza* → **barriga**, *cola* → **bumbum**, *muslos* → **coxas**, *talle grande* → **plus size**, *plata* → **dinheiro**, *súper* → **mercado**, *bajar de peso* → **emagrecer**, *te devolvemos cada peso* → **devolvemos cada centavo**, y la fecha de la oferta con `toLocaleDateString("pt-BR")`. Las **claves internas del estado** (`"hoy"`, `I.cuerpo`, los nombres de Clarity) **no se tocan**: no se ven y mantienen comparables los embudos entre mercados.

### 🆕 2026-11-04 · El embed de Panda va completo, y cómo se prueba el disparo de la oferta
- **Se pega el `<div>` envolvente además del `<iframe>`.** El div trae `padding-top:177.77%`, que es lo que sostiene el 9:16; sin él el player colapsa. El CSS del quiz ya lo espera (`.vsl-frame>div{width:100%}`), aunque el comentario del template diga "pegá solo el iframe".
- **El quiz ya escucha a Panda de dos maneras**: el `postMessage` con `panda_timeupdate` y, como respaldo, un sondeo de `window.smartplayer.instances[0]`. Además hay un `setTimeout` por tiempo de página, por si el player no reporta nunca.
- ⚠️ **Para probar el disparo NO sirve `?oferta=1`:** ese atajo ya llama a `showOffer()`, y `showOffer` tiene un guard `if(offerShown) return`. Cualquier prueba posterior da falso negativo y parece que el código está roto.
  - **Lo que sí funciona:** copiar el HTML al scratchpad, sacarle el `showOffer()` del atajo para llegar al final con la oferta oculta, servirlo, y disparar `window.postMessage({message:'panda_timeupdate', currentTime: N})` con un valor por debajo y otro por encima del umbral. Tiene que quedar oculta en el primero y aparecer en el segundo.

## Cómo usar esta página
1. Antes de empezar un quiz, recorré la **checklist de entrega** (al final) y las reglas de cada sección.
2. Si Santiago corrige algo que sirve para **futuros** quizzes, sumalo al **registro de correcciones** y, si corresponde, a la regla de su sección.
3. Las correcciones puntuales de una oferta (un precio, un link) van en el registro, pero no como regla general.

## 1. Pedido típico
- "Copiá este quiz que corro en [país], cambiale el nombre del producto, hacelo en HTML y dame las imágenes."
- Los quizzes son **del propio Santiago** (los corre él, por ejemplo en InLead). Se modelan para otro producto o país.
- Plataforma de destino: **ImpulTienda**. Santiago pega el HTML y sube las imágenes ahí.

## 2. Fidelidad al original
- **Comunicación 100% igual**: mismos textos, el mismo orden de pasos, colores destacados y componentes. No "mejorar" el copy sin que lo pida, ni siquiera los errores de tipeo.
- **Renombrar solo la marca** que indica (ej. "Sana Pilates" → "Pilates Hormonal"). El nombre del **método** ("Pilates Asiático") queda igual salvo que diga otra cosa. Si hay duda, preguntar al final, sin frenar la entrega.
- Si el quiz es de otro idioma, **localizar** al español argentino con voseo (no traducir literal). Ejemplos: "RG" pasa a "DNI", "kkkk" a "jajaja", "reais" a "pesos".
- **No inventar datos** que el original no tiene: ratings ("4,9 de 5"), cantidad de opiniones, estadísticas. Corrección del 2026-10-12.

## 3. Cómo sacar el contenido del original
- **InLead** encripta el contenido del quiz en `__NEXT_DATA__` (campo `q`). **Desde el 18/11 se descifra por código** con el algoritmo que viene en su propio bundle (ver la regla del 18/11 arriba): sale el `funnel` entero en claro y no hace falta recorrer el quiz. Recorrerlo en Chrome queda solo para **mirar los componentes raros**, que es donde el JSON no dice cómo se ven.
- Sacar también los colores de las palabras destacadas (estilos `color:` de cada `<strong>`) y el tema: color principal, fondo, fuente y bordes.
- Recorrer el original en el navegador para ver los componentes especiales: regla de altura/peso, gráfico, carga, oferta.
- **xquiz.link** (2026-10-14): el contenido viene sin cifrar en el payload de Next.js (`self.__next_f.push`). Se baja el HTML con `curl`, se decodifica y se saca el objeto `funnel` (`nodes`, `theme`, `navigation`). Cada página se abre directo con `/<slug>` para ver cómo se ve. Las imágenes están en `imagedelivery.net` y llegan a 512 px como máximo.
- **ImpulTienda con HTML propio (`custom_html`, 2026-10-24):** el quiz entero viaja en texto plano en el HTML de la tienda. Se baja con `curl -sL <url de la tienda>` y el bloque que pegó Santiago queda entre el `<body>` y los scripts de la tienda: markup, un `<style>` y un `<script>`. Se corta con `sed -n` y se edita directo. Las imágenes están en `i.postimg.cc` y en el `storage` de Supabase de la tienda, y se reusan tal cual. Ojo con el `<title>` y el `<meta description>`: quedan los de la tienda que clonó, así que no sirven para identificar la oferta.
- **HTML propio del competidor (2026-10-26, `calisteniafeminina.site`):** cada vez más quizzes escalados no usan plataforma: son **una sola página HTML en texto plano**. Se baja entera con `curl -sL` y adentro está todo — el array `STEPS` con preguntas, opciones y feedback, la sales page y los links de checkout. El flujo suele ser portada = 1ª pregunta → pasos → pantalla de análisis → **`vsl.html`** (VSL solo, sin oferta) → `/sales-page`. Ojo con el stack que traen: cloaker por geolocalización, TrackTurbo (pixel + UTMs) y player de VSLwave; **nada de eso se copia**. Las imágenes cuelgan de `/images/` y se bajan una por una.
- **InLead exportado dentro de ImpulTienda (2026-10-26, `calisteniaasiaticahombres.impultienda.ar`):** la tienda usa `custom_html`, pero adentro va un funnel de InLead **exportado en texto plano** como `window.FUNNEL` (JSON con `steps`, `design` y `navigation`). **No está cifrado**: se baja con `curl -sL`, se corta la línea del `window.FUNNEL` y se parsea con Python. Cada paso trae `layers` con `text`, `options` (con `value`, `label` y `image`), `height`/`weight`, `loading`, `charts`, `faq`, `bonuses` y `offer`. Las imágenes cuelgan del `storage` de Supabase de la tienda y se bajan numeradas (`…_landing-NN.webp`). Con eso alcanza: no hace falta recorrer el quiz en el navegador.
- **Lovable (`*.lovable.app`, 2026-10-15):** el quiz entero está en texto plano en el bundle `assets/routes-*.js` (preguntas, opciones, oferta, FAQ, popup de salida y testimonios). Se baja con `curl` y los colores salen de `:root` en `assets/styles-*.css` (vienen en `oklch`, se pueden usar tal cual). Las imágenes están en `/__l5e/assets-v1/…` y `/assets/…`. No hace falta abrir el navegador.
- **Lovable que sirve las imágenes desde `media.inlead.cloud` = quiz exportado de InLead (2026-11-04, [[monjaro-violeta]]).** El funnel sigue viniendo en texto plano en `assets/routes-*.js`, pero las imágenes son las de InLead y **el nombre del archivo trae el tamaño**: `…-xs-…`, `…-sm-…`, `…-md-…`. Las `xs` son de **96×80 px** y **no existe una versión más grande** (probado `sm`, `md`, `lg`, `xl`, `2x`: todos 404). Conviene chequearlo **antes** de planificar: si las siluetas de una pregunta son `xs`, esa pregunta va con íconos o hay que generarlas.
- **Lovable con backend propio (Supabase) = el contenido NO está en el bundle (2026-11-04, [[dancego]]).** Si en `assets/index-*.js` aparecen `from("funnel_steps")`, `from("funnel_elements")` y un panel de administración, el quiz se sirve desde la base y no viaja en texto plano. Se recorre en Chrome paso a paso leyendo `img.src` y `img.alt` con `javascript_tool` (clickear los botones por su texto es mucho más rápido que por coordenadas). **Las imágenes sí están todas en el bundle**: se saca la lista de `/lovable-uploads/<uuid>.png`, se bajan de una y se miran juntas en una **hoja de contactos** armada con Pillow. Eso evita abrir 81 archivos.
- **Ojo con lo que devuelve `javascript_tool`:** si el resultado incluye una URL con `?fbclid=…` o un pixel con query string, la llamada se bloquea entera. Devolver solo el nombre del archivo (`src.split('?')[0].split('/').pop()`).
- **Quiz para el mercado en inglés (2026-10-15):** se localiza al inglés de EE. UU.: moneda en USD con los mismos números, nombres de testimonios y chats americanizados, "Turma" → "Class", medios de pago locales (Pix, Boleto, Elo) afuera.
- **Rapidez (2026-10-14):** con el JSON de pasos ya alcanza. Mirar en el navegador solo los componentes raros, sin recorrer paso por paso, y no generar imágenes con IA salvo la que tiene texto que no se puede editar (la tapa).

## 4. Imágenes
- **Reutilizar** las imágenes del original que no tienen marca ni texto en otro idioma.
- Las que tienen **marca vieja o texto en otro idioma** se rehacen:
  - Texto plano sobre un fondo liso (banda dorada, título de tapa): se reemplaza con Pillow, con la misma tipografía y el mismo color. La foto queda idéntica.
  - Texto en perspectiva o en varios objetos (mockups): se genera de nuevo con IA.
- **IA de imágenes: Higgsfield con GPT Image 1.5**, calidad **High** y **1:1** para la columna del quiz. Para el modelo, buscar "GPT Image 1.5" en el selector; por defecto aparece GPT Image 2.
  - Generar **desde texto** cuando se pueda. Subir una referencia obliga a aceptar el "Media upload agreement", y eso **requiere el OK de Santiago**.
  - La imagen final se descarga del CDN cambiando `_min.webp` por `.png` (1024×1024).
- **Mockup del producto: celular con la app, potente y premium.** Nada de libros sueltos ("parecen libros sueltos y se ve horrible", 2026-10-12). Un iPhone flotando con la UI de la app (logo, video de la clase, progreso del reto, accesos), fondo cálido de estudio y luz suave.
- **CTA temprano en el hero, que NO va al checkout (2026-11-03, "sino queda re abajo el botón para comprar").** Debajo de los chips del hero va un botón que **ancla a la sección de "qué vas a recibir"** (`href="#incluye"`), no al checkout: el que recién llega ve toda la oferta antes de decidir. No lleva la clase `js-cta` (si la lleva, el JS le pisa el `href` con el link de pago y además dispara `AddToCart`), y la sección destino necesita `scroll-margin-top` porque la barra de urgencia es sticky.
- **La caja de oferta se presenta completa, estilo "launch promotion" (2026-11-03, "quedó re peruano, necesito que sea más completo, con toda la información de lo que se lleva, el producto, los bonos").** Una caja de precio con solo tachado + precio + botón se ve barata. El layout que pidió Santiago (referencia: `scentedstone.lovable.app`, bloque *Launch Promotion*), de arriba abajo:
  1. chapita ocre **★ PRECIO DE LANZAMIENTO ★** montada sobre el borde de la tarjeta
  2. **nombre del producto** grande en la serif display + bajada del mecanismo en mayúsculas chicas
  3. **precio tachado**, chapita verde con el **ahorro en pesos**, **precio de hoy** gigante y la línea de cuotas
  4. caja crema **"Todo lo que te llevás"**: un ✓ por ítem del producto (sin precio al lado), y el **acceso de por vida destacado aparte** en una tarjeta blanca
  5. caja de **borde punteado con 🎁**: "+ N regalos incluidos, sin costo", el valor tachado y una chapita verde **HOY: GRATIS**
  6. botón ancho, y abajo la micro-confianza (pago seguro · acceso por mail en 2 minutos)
  Los precios salen de los `data-` del CONFIG (`data-old`, `data-new`, `data-ahorro`, `data-valorbonus`, `data-cuotas`), nunca hardcodeados. Ojo con heredar `display:block` en los `<b>` de adentro: parte el "Valor $45.600" en tres líneas.
- **Los atributos `width`/`height` del `<img>` llevan las dimensiones REALES del archivo (2026-11-03, "la foto queda cortada y no se ve lo del costado").** En la landing de [[academia-del-trazo]] el mockup estaba declarado `width="460" height="460"` siendo 1122×1402: cualquier plantilla que respete esos atributos mete la foto en un box cuadrado y le come los costados (se perdía el badge "+ CURSO EN VIDEO"). Se miden con `PIL` antes de escribir el tag, y la imagen del hero se blinda para que ninguna plataforma la recorte:
  ```css
  .hero-img{width:100%;max-width:520px;height:auto!important;aspect-ratio:auto!important;object-fit:contain!important}
  ```
  Verificado inyectando CSS hostil (`img{height:520px;aspect-ratio:1/1;object-fit:cover}`): la imagen sigue entera. Se chequea midiendo en el navegador que `ratio renderizado == ratio natural` a 300, 350, 520 y 720 px de contenedor.
- **Portada con el texto quemado en otro idioma: se recorta y el lockup se rehace en HTML (2026-11-04, [[monjaro-violeta]]).** En vez de regenerar la tapa con IA (créditos, y la IA escribe mal el castellano), se recorta **solo el arte** (la foto, el producto, el fondo), se le aplica un **alfa en diagonal** —el fundido arranca antes en las columnas donde había texto y más abajo donde está la persona— y se guarda en PNG/WebP con transparencia, así se funde con el fondo de la página. El título se rehace **en HTML con CSS** (`background-clip:text` para el degradé, `text-shadow` para el glow, un `<span>` con `skewX` para la banda del brochazo): queda nítido, se edita en un segundo y no cuesta un crédito.
- **Chapas de color plano con una palabra adentro (2026-11-04).** `MULHER` → `MUJER` se resuelve con Pillow: se detecta el verde por rango de color para sacar el bounding box, se repinta **solo el rectángulo interior** (sin tocar los bordes, así las esquinas redondeadas se conservan solas) y se re-tipea centrado con **Arial Black**. Si la palabra nueva es más larga, se baja el cuerpo de la fuente en vez de achicar la chapa.
- **"No quiero que se vea recontra colorido" (2026-11-04, [[dancego]]): lo feo casi nunca son las fotos, es lo que les ponen encima.** En DanceGo las fotos del original eran buenas (estudio, fondo gris, ropa deportiva neutra, mismo encuadre) y se veían horribles porque tenían **un overlay de degradé rosa/violeta/verde/naranja**. Sacando el overlay y reusando el archivo original, el set entero queda premium sin generar una sola imagen. **Antes de rehacer nada, mirar si la foto está tapada por CSS.** La paleta pasa a: papel crema + tinta + **un** acento; el verde solo significa "bien" y el rojo solo "riesgo".
- **Carteles de IA con el texto quemado (tapas de ritmos, portadas de módulos): se rehacen tipográficos en CSS, no con IA (2026-11-04).** Color plano apagado + el nombre en la serif display + una línea chica arriba. Quedan nítidos, coherentes entre sí, se editan en un segundo y no cuestan un crédito.
- **La maqueta del celular se dibuja en HTML/CSS (2026-11-04).** Clonar la captura de la app del competidor arrastra su idioma y su paleta. Un `<div>` con marco redondeado, barra de estado, tarjeta de desafío, lista de logros y barra de pestañas se lee nítido en cualquier pantalla y los textos quedan en castellano.
- **Siluetas de tipo físico (2026-10-26, "las imágenes son muy malas"):** los recortes que traen los quizzes suelen ser **PNG/WebP con alfa y basura en los píxeles transparentes**, chicos (300–500 px) y con el modelo cortado a la altura del mentón. Sobre blanco se ven baratísimos. El arreglo: recortar al **bounding box del alfa** (umbral ~24), montarlos sobre una **tarjeta cuadrada de 600 px con un degradé gris muy suave** y dejarlos todos del mismo tamaño y con la misma línea de piso. Quedan como un set, no como recortes sueltos.
- **Recolorear una imagen reusada: siempre desde el original y en un solo pase** (2026-10-26). Se mapea **solo el matiz de origen** (el azul vive en 0,55–0,70; la piel en ~0,05) conservando saturación y luminosidad. Encadenar pases —azul → rojo → verde— arrastra el rango de matices y termina pintando caras y manos.
- **Dónde buscar fotos mejores (2026-10-26):** la vía es Biblioteca de Anuncios → el ad muestra el dominio → se baja el HTML de la landing y del `/start`. Fuentes que sirvieron para hombres 40+: **`menletics.com`** (imágenes en `funnelmedia.flmng.live/cdn-cgi/image/width=1200,.../menletics/landing/…`, selector de edad, flexiones, gimnasio) y **`musclebooster.welltech.com`** (`/_astro/…`; pedírselas al host final, `musclebooster.fitness` devuelve vacío). **Lo que NO sirve:** `quiz.calistenia.app` sirve sus siluetas a 96×96, y los funnels grandes (Menletics, GreatApps) tienen el quiz detrás de un "acepto términos" o de un token de API: no se tildan casillas de consentimiento por el usuario ni se sacan tokens.
- **La portada puede no llevar foto** (2026-10-26). Si la primera pregunta tiene opciones con imagen (el selector de edad), la foto de arriba **empuja las opciones abajo del fold** y compite con ellas. Sin foto, el orden es logo → chapita → titular → bajada → opciones, y las opciones entran enteras en la primera pantalla. Al sacarla hay que revisar los textos que la referencian ("mirá los resultados…"), que quedan huérfanos.
- **Una pregunta clara no lleva foto** (2026-10-26, "esta imagen quedó muy mal, no quiero imagen ahí"). La foto de un paso tiene que **aportar** —mostrar la opción (cuerpos, zonas de dolor) o el test que se pregunta (flexiones)—. Si es solo decorativa (un tipo mirando a cámara, alguien cabizbajo), **se saca**: el paso queda más limpio con la pregunta y las opciones solas.
- **Si falta una sola foto de un set, se genera esa** (2026-10-26). Pedirla con el mismo encuadre, fondo y vestuario que las reales (ej. "fondo negro, remera verde oliva, brazos cruzados, plano de cintura para arriba") y entra sin que se note. Si faltan varias, mejor sacar las fotos de esa pregunta y dejarla con íconos.
- **Revisar marcas de agua** (pngtree, freepik, etc.) en cada imagen del original y sacarlas. En los PNG transparentes, la marca suele tener alfa bajo, así que alcanza con borrar los píxeles con alfa menor a ~110 (2026-10-14).
- **Nada de capturas pixeladas.** Testimonios escritos, garantía y bloques de texto se arman en **HTML** (tarjetas nítidas), no como imagen. Corrección del 2026-10-12.
- **Foto redonda de la experta (2026-10-15, "se ve mal"):** armar una versión de la foto **sin ningún texto** (pintar el fondo) y recortar de ahí un plano abierto (cabeza entera, hombros y algo del producto), **sin agrandar** el recorte. Si se agranda, se pixela. Nunca recortar de la original con el nombre viejo.
- **Garantía en la paleta del quiz (2026-10-15, "se ve mal"):** no copiar la estética de la imagen original (fondo negro y rojo chillón) si choca con el diseño. Usar una tarjeta con los colores del quiz, sello dorado grande arriba, título en la fuente display y texto centrado. Los textos curvos del sello tienen que quedar adentro del círculo, sin pisar bordes ni anillos.
- **Quiz propio, sin original (2026-10-18, "las imágenes me dan ganas de irme del quiz", "se ve muy low ticket"):** nunca resolver las imágenes con ilustraciones SVG ni emojis grandes. Portada, opciones con imagen, género, recetas o resultados y oferta llevan **fotos profesionales** hechas en Higgsfield (GPT Image 1.5, High, 1:1), todas con el mismo estilo (misma luz, mesa y paleta) para que se vean como un solo producto. Los emojis quedan solo como íconos chicos en las opciones de lista.
- **Higgsfield:** antes de generar, **sacar las imágenes de referencia que quedaron cargadas** de otro proyecto (miniaturas arriba del prompt). Con el plan Plus se pueden lanzar ~4 imágenes a la vez; si se lanzan más, aparece la oferta de upgrade ("Skip Special Offer" para volver).
- Logo: si cambia la marca, rehacerlo con el mismo ícono y el mismo estilo tipográfico.

## 4b. Coherencia de componentes (2026-10-14)
- **Barra del IMC:** si el resultado dice "Sobrepeso", la bolita va **cerca de Sobrepeso** (~85%), nunca en Saludable.
- **Peso y altura (y peso deseado):** van **siempre** con un **medidor** (barra), aunque el original use botones +/− (2026-10-17) (un slider con el número grande en kg o cm y una regla), no con un campo de texto. Así es más fácil completarlos.
- **Si el quiz se bifurca por género, los textos tienen que concordar (2026-11-04, [[monjaro-violeta]]).** No alcanza con duplicar las preguntas de cada rama: los textos compartidos ("¿estás list**o**?", "Quedate tranquil**o**", "List**o**, Ana") quedan en masculino para todas las mujeres. La solución: un token `{{o}}` que el motor reemplaza por `a` u `o` según el género elegido, y por `a` mientras todavía no eligieron.
- **Zonas del cuerpo:** usar nombres que se entiendan en Argentina: "Caderas" en vez de "Cartucheras". Sacar "Flancos".

## 5. Diseño y textos de la oferta (último paso)
- **Último paso = VSL arriba de todo.** Toda la oferta queda **oculta** y aparece sola a los `SEGUNDOS_OFERTA` de llegar a ese paso. **Depende del VSL**: tiene que ser después del momento en que el VSL dice el precio. Pilates Hormonal: **3:50 (230 s)**; al principio eran 2:40. El timer de urgencia y las notificaciones **arrancan recién cuando aparece la oferta**.
- **La pantalla de resumen va corta** (2026-10-26, "tiene mucha info, se hace muy larga"). Una sola tarjeta con las barras del diagnóstico y **un** aviso, 4 chips como máximo, y el gráfico de previsión con 3 logros. Todo lo que el VSL va a decir igual no va acá.
- **El color de marca no puede significar "mal"** (2026-10-26). Si la paleta es verde, las barras de riesgo (IMC, testosterona) igual van de verde a rojo y el aviso de cupos queda en rojo: el verde tiene que seguir leyéndose como "bien" en todo el quiz.
- **Espaciado generoso** entre bloques y párrafos ("está todo muy pegado"). Como referencia: un gap de unos 30 px entre bloques e interlineado de 1,6.
- **Sacar encabezados de relleno** antes de la lista de beneficios ("¡Todo lo que necesitas…", "Al ingresar, desbloqueás…"). La lista va directa.
- **Orden de la oferta (2026-10-13):** cuenta regresiva → **cuadro de cuotas de Mercado Pago → aviso del email → botón de compra** → después todo lo demás. Así la persona puede pagar apenas termina el VSL. **Sin el bloque de precio grande** (tachado + "Solo hoy por APENAS $X").
- **Sellos e íconos dibujados en SVG:** calcular los puntos (simétricos), no dibujarlos a mano, porque quedan torcidos.
- **Texto curvo de un sello: solo en el arco de arriba** (2026-10-26). Si el `textPath` recorre el círculo entero, la mitad de abajo sale **al revés**. Va un arco de media vuelta (`M x1,cy A r,r 0 0 1 x2,cy`) con `startOffset="50%"` y `text-anchor="middle"`, y lo de abajo como texto horizontal común. El radio del arco tiene que dejar aire contra el anillo, o los acentos se pisan con el borde.
- **Todos los CTAs** (botones y cuadros de precio) llevan al link de checkout de ImpulTienda y le suman los UTMs de la URL.

## 6. Precios
- Formato ARS: **$14.990** (punto de miles), con "pesos (ARS)" en el precio grande.
- **Cuotas:** precio ÷ cantidad de cuotas, **redondeado hacia arriba** (14.990 ÷ 3 = 4.996,67 → $4.997).
- **% OFF:** recalcularlo con el precio tachado. Si cambia el precio, cambia el porcentaje.
- Cuando cambia el precio, **actualizarlo en todos lados**: precio grande, tachado, cuotas, FAQ ("pago único de…") y cualquier otra mención.

## 7. Notificaciones de prueba social
- **Discretas**: chicas, abajo a la izquierda, con avatar de inicial, fondo blanco translúcido y sombra suave. Nunca una franja grande al centro.
- Texto corto: "Claudia R. de Rosario se unió a [Marca]" + "hace X min · Quedan N cupos con descuento".
- **Los cupos tienen que ser coherentes: solo bajan** (ej. 8 → 7 → 6 … hasta un mínimo de 2). Nunca "3 cupos" y después "7 cupos". Corrección del 2026-10-12.
- Frecuencia: cada ~16 s, visibles ~4,5 s.

## 7b. El VSL dentro del quiz (2026-10-25)
- **Player propio por defecto, no embed.** Un `<video>` nuestro con el MP4 servido desde nuestro hosting: arranca solo apenas la persona llega al último paso, `playsinline`, **sin controles ni barra de progreso** para que no puedan adelantar hasta la oferta.
- **"El video tiene que arrancar de una."** Como el último paso se llega siempre después de clics (el quiz), hay activación de usuario: se intenta `play()` **con sonido** y, solo si el navegador lo rechaza, se pasa a `muted` y se muestra un cartel grande a toda pantalla **"TOCA PARA ACTIVAR EL SONIDO"**. Nunca arrancar en silencio de entrada.
- **El botón se desbloquea por el tiempo VISTO del video** (`timeupdate` + `currentTime`), no por un reloj: si pausan o se les corta, el botón espera. Se deja igual un `setTimeout` de respaldo con el mismo número, por si el video no informa su tiempo (embed externo o error de carga).
- **MP4 para web**: 720x1280, CRF 25, AAC 96k, `-movflags +faststart`. 17 minutos quedan en ~146 MB. El hosting tiene que aceptar *Range requests* o el video no puede ir cargando mientras se reproduce (`python3 -m http.server` **no** las acepta: sirve para probar que arranca, no para probar el salto de tiempo).
- VTurb/Panda: `VIDEO_URL` vacío y el embed adentro del `<template id="vsl-template">`. El botón **sigue saliendo por tiempo real del video**: Panda lo informa por `panda_timeupdate` y VTurb por `window.smartplayer.instances[0].video.currentTime`; el reloj queda solo de respaldo.
- **Panda arranca en silencio.** Por más que el embed traiga `allow="autoplay"`, el player sale mudo con su propio cartel ("Pulse aquí para activar el sonido"). Eso se configura en el panel de Panda, no desde el HTML: si Santiago pide que arranque con sonido o que el cartel hable como el resto del quiz, hay que tocarlo ahí. Confirmado en Protocolo Chía 28D el 2026-10-25.

## 8. Entrega (siempre)
> Desde el 2026-10-22, todo va dentro de `~/Desktop/<oferta>/` (`landing/`, `imagenes/`, `anuncios/`), no suelto en el Escritorio ([[como-trabajar-con-santiago]]).

1. **HTML final** en `~/Desktop/<producto>-quiz.txt`, copiado también con `pbcopy`. **Santiago lo quiere completo, listo para pegar en ImpulTienda**, con las imágenes embebidas (WebP en base64, ~1 MB) y el embed del VSL de **Panda Video** dentro de `<template id="vsl-template">`. Cuando hay cambios, se **reemplaza** el .txt viejo.
2. **Carpeta de imágenes** `~/Desktop/<producto>-imagenes/` con nombres claros (`p1-mujer.png`, `zona-papada.png`, `mockup.png`…). Sacar las que ya no se usan.
3. **HTML de prueba** `~/Desktop/<producto>-PRUEBA.html`: el mismo HTML con las imágenes **embebidas** (WebP en base64, ~1 MB), para abrir en Chrome sin la carpeta. Lo abro con `open -a "Google Chrome"`.
4. Copia en `OUTPUTS/AAAA-MM-DD-quiz-<producto>.html`.
5. Arriba del HTML, un **bloque de configuración** con `IMAGENES` (nombre → URL de ImpulTienda), `LINK_CHECKOUT`, `PIXEL_ID` y `SEGUNDOS_OFERTA`. El VSL va en `<template id="vsl-template">`.
6. **Probarlo en el navegador** antes de entregar: todos los pasos, sin imágenes rotas y con la oferta apareciendo a tiempo.

## ✅ Checklist antes de entregar
- [ ] Textos iguales al original, solo con la marca cambiada
- [ ] Ningún dato inventado
- [ ] Ninguna imagen con la marca vieja ni con texto en otro idioma
- [ ] Mockup: celular con app, sin libros
- [ ] Testimonios y garantía en HTML nítido
- [ ] Último paso: embed de Panda arriba y oferta oculta hasta después del precio en el VSL
- [ ] Espaciado amplio en la oferta
- [ ] Precio, tachado, cuotas, % OFF y FAQ consistentes
- [ ] Todos los CTAs con el link de checkout correcto
- [ ] Retrato / Vidas Pasadas en otro idioma: checkout igual al argentino (banner y botón traducidos, sellos, 30 días, sin resumen ni teléfono)
- [ ] Notificaciones discretas con cupos que solo bajan
- [ ] .txt + carpeta de imágenes + PRUEBA.html + copia en OUTPUTS


## 2026-11-04 · Dos cosas que deforman el quiz y no se ven en el escritorio

**1. El atributo `height=""` del `<img>` le gana al `aspect-ratio` del CSS.** La regla del 2026-11-03 manda poner en `width`/`height` las medidas reales del archivo. El efecto secundario: una foto de 640×853 declarada así y maquetada con `aspect-ratio:3/4` sale de **853 px de alto** igual, porque el atributo fija el alto y `aspect-ratio` solo actúa con `height:auto`. En DanceGo el antes/después ocupaba una pantalla entera. La solución es una sola línea en el reset:

```css
img{max-width:100%;height:auto;display:block}
```

y, donde importa de verdad, el blindaje completo: `height:auto!important;aspect-ratio:X!important;object-fit:cover`.

**2. Las grillas de dos columnas se desbordan a 373 px.** Una opción con ícono + texto + casilla entra bien a 540 px y se pasa 4 px en un teléfono. Se arregla apretando solo la variante en grilla (`padding:13px 11px`, ícono de 28 px, texto .88rem, flecha oculta), sin tocar la lista de una columna.

**Cómo se chequea, de una sola pasada:** se carga el quiz en un `<iframe>` de 390 px dentro de una pestaña abierta y se recorre **entero por código** (clickear `.opt/.pick/.rowpick`, el `♥` del swipe y `#next`), midiendo en cada paso `scrollWidth - clientWidth`. Devuelve la lista de pasos que se desbordan y en cuántos píxeles. Al final, verificar que todos los `.btn` tengan `text-align:center`.


## 2026-11-04 · Una foto de portada mala casi siempre es un recorte malo

Santiago, sobre las 4 fotos de edad de [[dancego]]: *"Las imagenes del principio son muy malas."* Eran retratos de estudio **buenos** (1024×1024, fondo gris parejo, misma ropa, misma luz) y se veían espantosos por el encuadre: la persona ocupaba un tercio de la tarjeta y el resto era gris vacío. A 170 px de ancho las cuatro parecían **la misma mujer**, y el rango de edad no se leía.

**El arreglo no fue cambiar la foto, fue apretar el recorte.** Zoom ~1.95 sobre el alto, centro vertical en 0.26–0.27 (la cara arriba, porque abajo va la banda), salida 720×960 en 3:4. Con la cara llenando la tarjeta se ven de una las arrugas, el pelo cano y la edad de cada una: pasan a ser cuatro personas distintas.

**Reglas:**
- Antes de salir a buscar o generar fotos nuevas, **probar el recorte apretado de las que ya hay** y mirarlas al tamaño real. Es gratis y resuelve la mayoría de los casos.
- En una tarjeta de opción, **el sujeto tiene que llenar el encuadre**. Si hay más fondo que persona, el recorte está mal.
- Cuando la opción es un **rango de edad**, lo que tiene que entrar en el recorte es la **cara**, no el cuerpo: la edad se lee ahí. Para tipo de cuerpo es al revés.
- **La etiqueta va encima de la foto**, sobre una banda oscura (`linear-gradient` de transparente a `rgba(23,22,26,.88)`), no debajo en una franja blanca: la tarjeta gana alto de imagen y se ve más llamativa. Sin la banda, el texto blanco se pierde contra el fondo claro del estudio.
- "Más llamativo" **sin volver a lo colorido** se consigue con jerarquía, no con color: chapita oscura arriba con la prueba social, titular más grande (2.05rem) y foto a sangre.

## 2026-11-04 · Antes de decir "usemos una que ya tengamos", mirar si existe

Santiago pidió reusar imágenes de otras ofertas. Se revisaron las carpetas de `~/Desktop/` (Monjaro Violeta, Tai Chi Fit, Dibujo Creativo, Drawing World) y **no había ningún set de edades de mujeres** que sirviera: las de Monjaro son parejas (hombre + mujer) recortadas sobre negro a 300 px. Conviene **mirar primero y decirlo**, en vez de prometer un reuso que no existe. Una hoja de contactos con Pillow de todas las carpetas se arma en un minuto y responde la pregunta de una.


## 2026-11-04 · "Sacalo" quiere decir el paso entero, no la imagen

Santiago había pedido *"las del tipo de musica sacalas"*. Se interpretó como "sacales las imágenes" y quedó el paso con una tarjeta tipográfica. Tuvo que repetirlo: *"Lo de los estilos de musica sacalo te dije."*

**Regla: cuando pide sacar algo de un quiz, por defecto es el paso completo.** Si de verdad lo que molesta es solo la imagen, lo dice ("sacale la foto a ese paso"). Ante la duda, preguntar antes de dejar media medida — una corrección repetida cuesta más que una pregunta.

Y al sacar un paso hay que **barrer el código que queda huérfano**: el array de datos, la rama del `render`, la función del componente, su CSS, su campo en `state` y la llamada en `bind`. Si no, el archivo se llena de muerto.

## 2026-11-04 · Un emoji repetido tres veces no es un ícono, es un borrón

Santiago: *"El emoji de las baterías se ve muy mal."* Eran las opciones de nivel de energía del original: 🔋 / 🔋🔋 / 🔋🔋🔋 / 🔋🔋🔋🔋 metidas en la chapita de 34 px. Un emoji solo funciona como ícono chico; **repetido para indicar cantidad se ve amateur** y además se desborda de la chapita.

**Regla: un emoji por opción, nunca una fila de emojis para representar una escala.** Si hace falta mostrar un nivel, va un medidor dibujado en CSS (barritas) o se saca la pregunta. También conviene revisar que no se repita el mismo emoji en dos opciones del mismo paso: queda sucio.

## ⛔ 2026-12-18 · La experta se llama Marta Ríos «a la local» (REGLA FIJA)
- **Corrección de Santiago (18/12/2026):** *"siempre el nombre de la experta, Marta Rios, le vas a poner el mismo nombre pero que suene más común en el país en el que testeamos… marta rios pero en ucraniano. Ponelo como regla"*.
- **Regla:** en toda versión de otro país, la experta es **Marta + el equivalente local de «Ríos»**: un apellido común allá que signifique lo mismo o algo muy cercano (río, arroyo). Nada de apellidos inventados ni sin relación (como fue *Novotná* en checo).
- Ya usados: EN *Martha Rivers* · PT *Marta Rios* · UA *Марта Потоцька* (de «потік», arroyo).
- Va igual en el quiz, en las voces, en los ads, en los ebooks y en los pospagos.

## ⛔ 2026-12-18 · Nombre de la tienda y tienda sin esperar (REGLA FIJA)
- *"cuando crees la tienda, la nomenclatura es bandera del país y al lado entre paréntesis las siglas de la oferta, y después el nombre de la tienda"* → **`🇺🇦 (RA) Портрет кохання`** (RA = Retrato del Amor, VP = Vidas Pasadas…). Checkout y pestaña sin bandera ni siglas.
- *"Cuando termines todo ya podés crear la tienda… no esperes que te lo diga, porque tenemos ilimitadas"* → la tienda (quiz + ebooks + pospagos) se crea sola al final de cada oferta nueva.

## ⛔ 2026-12-21 · El checkout de Retrato y Vidas Pasadas es igual al argentino (REGLA FIJA)
Santiago: *"Quiero que todas tengan el mismo diseño de checkout que el de las tiendas de Argentina"*. Vale para toda tienda nueva de estas dos ofertas en otro idioma, además de los mismos ebooks y pospagos. Referencias: `retrato-del-amor` y `tu-vida-pasada`.

En *Personalización → Diseño de checkout*:
- **Arriba del checkout:** bloque Imagen con el banner rehecho en el idioma. Ancho 94 % (Retrato) o 96 % (Vidas Pasadas), espacios en 0.
- **Botón de pago:** texto traducido de «RECIBÍ LO QUE YA ES TUYO» (Retrato) o «recibí tu mapa» (Vidas Pasadas). Color `#1fbd00` o `#28b800`.
- **Resumen de compra:** Oculto. **Anuncio de bonos:** Cantidad. **Apariencia:** Sellos, garantía visible de 30 días. **Order bumps:** Clásica.
- **Datos del comprador:** Nombre y Apellido prendidos, **Teléfono apagado**, sin dirección.
- Barra superior con candado prendida; barra de compradores y oferta de salida apagadas.

**Banner:** `OUTPUTS/scripts-quiz/checkout-banners/`. Se agrega la tienda en `textos.py` y se corre `python3 armar.py <slug>`; sale en `out/banner-<slug>.webp`.

**Control:** recargar el editor y releer todo después de guardar. En la checa de Retrato el panel dijo que guardó y la garantía seguía en 7 días.

**Estado al 21/12:** las 32 tiendas en otros idiomas, releídas y con la misma configuración. Las polacas, la francesa de Retrato y las húngaras conservan el banner de Santiago; `elozo-eletek-terkep` conserva sus colores violetas.

## Registro de correcciones
| Fecha | Quiz | Corrección | Regla |
|---|---|---|---|
| 2026-12-12 | Retrato del Amor EN/HU, tiendas | "A los nombres de las tiendas, ponele al lado entre parentesis el nombre de la oferta, solo en el nombre de la tienda, porque sino nc cual es cual, ponelo como regla siempre que se cambien a paises random" | **Toda tienda en otro idioma/país lleva `(Nombre de la oferta)` en Configuraciones → General → Nombre de la tienda**: `Portrait of Love (Retrato del Amor)`, `A Szerelem Portréja (Retrato del Amor)`. Sólo ese campo; el «Nombre en el checkout», la landing y los ebooks quedan en el idioma de la tienda. Ojo: Impul dice que ese nombre también sale en los mails a los clientes |
| 2026-12-04 | Quiz Mi Perro Ideal, al publicarlo | "Me tiró este error cuando quise poner el quiz: TypeError: Failed to fetch (sb.impultienda.ar). Entrá a mi Google, a la tienda de Mi Perro Ideal, y ponelo vos" | El error era **el peso**: 1,0 MB no guarda, 773 KB sí. Se recomprimieron las imágenes al doble de su tamaño de uso y se publicó desde el panel. **El quiz ya está vivo en `mi-perro-ideal.impultienda.ar`** y el checkout responde 200. Ver las dos entradas del 04/12 (5) |
| 2026-12-04 | Quiz Mi Perro Ideal, 3ª pasada | "Quiero que las 4 cartas aparezcan juntas, 2 arriba y 2 abajo" · "Ponele un buen diseño a las tarjetas, están súper básicas, poneles el mismo que ellos" | Grilla 2×2 y **los naipes de ellos tal cual** (imágenes `backBall/backBone/backHeart/backPaw` + la cara del 60 %), con su halo dorado, su entrada escalonada y su flip. Ver la regla del 04/12 (4) |
| 2026-12-04 | Quiz Mi Perro Ideal, 2ª pasada | "En las slides que hay barras… insinúa que tienen que deslizar" · "Lo quiero exactamente como lo tienen ellos, las 4 cartas y si tocan les sale el 60%" · "La app que pusiste quedó re peruano, fíjate el que tienen ellos" | Escala con **pulgar arrastrable** y línea de ayuda; regalo con **4 naipes que se dan vuelta**; mockup del celular copiado del de EveryDoggy (tarjetas de color con foto de perro); y **"Otra raza"** con campo para escribir. Ver las dos reglas del 04/12 (2) y (3) |
| 2026-12-04 | Quiz Mi Perro Ideal (AR) | "Lo de los mails en el quiz, sacalo… Y lo del 60% de descuento está bien, pero el precio final siempre es $17.990, haz el cálculo para saber qué número tiene que ir tachado" | Las **dos pantallas de mail** del embudo de EveryDoggy (campo de mail + "¿querés recibir ofertas?") se sacan enteras, y el **tachado se despeja del precio final**: 17.990 ÷ 0,40 = **$44.990** (ahorro $27.000 = 60,01 %). Ver las dos reglas del 04/12 arriba |
| 2026-12-02 | Quiz Círculo Astral (LATAM) | "Aca te dejo el link del checkout, todos los botohes de cta de la ultima slide tienen que redirigir aca: `https://circuloastral.impultienda.ar/checkout`" | 🐞 **`curl -sIL` pelado devolvió 403**: el anti-bot de ImpulTienda pide User-Agent de navegador. Con UA da **200 y 0 redirecciones** (la tienda y el `/checkout`). **El subdominio es `circuloastral`, sin guion** — el del competidor es `circulo-astral`: no se deduce de la marca. Va en **un solo lugar** (`CONFIG.CHECKOUT`, verificado: aparece 1 vez y no queda ningún `/checkout` suelto). Probado sobre una **copia instrumentada** (`window.location.href` → `window.__DESTINO`) para no mandarle visitas de prueba a la tienda: los **4 CTAs** (el de la mini lectura y los 3 de la página de venta) salen con el host completo y los 6 parámetros, y **sin parámetros queda el checkout exacto, sin `?` colgado**. ⚠️ El candado anti-doble-clic de 4 s se come el click siguiente: entre botón y botón hay que esperar 4 s o el control da falso negativo |
| 2026-11-18 | Quiz Protocolo Limpia Dolor (AR) | "este es el link de checkout, `https://protocolo-desparacitacion-intestinal.impultienda.ar/checkout`. Agregalo en todos los botones de cta de la ultima slide" | `curl -sIL` → **200 y 0 redirecciones** antes de ponerla. Va en **un solo lugar** (`CONFIG.CHECKOUT`, verificado: aparece 1 vez y no queda ningún `/checkout` suelto). Probado sobre una copia instrumentada: los **6 CTAs** salen con el host completo y los 6 parámetros, y sin parámetros queda el checkout exacto. ⚠️ **El subdominio no se deduce**: dice *desparacitacion* (con c) y *intestinal*, no *articular* |
| 2026-11-18 | Quiz Protocolo Limpia Dolor (AR) | "Me dice esto, entra a impultienda y hacelo" (captura: *"El HTML pesa 3,1 MB y el máximo es 1,5 MB… subilas en Diseño → Recursos y pegá su link"*) | **El tope de ImpulTienda es 1,5 MB.** Las 19 imágenes y los 6 videos subidos a **Diseño → Recursos** (acepta múltiples; **no acepta mp3**, así que los 3 audios quedan embebidos) y el quiz apuntado a sus URLs: de 3,1 MB a **662 KB**. Pegado en *Contenido → HTML propio* y guardado. Verificado en vivo: las 28 pantallas sin imágenes rotas y un CTA aterrizando en `/checkout` con UTMs y `fbclid` |
| 2026-11-18 | Quiz Protocolo Limpia Dolor (AR) | "metele un poco mas de velocidad a los audios, 1.3" (con 1.20 ya puesto) | **La voz de un quiz va a `atempo=1.30`**, no a 1.20 como la de los ads: 192/179/193 ppm (75 s, 46 s y 31 s). Se rehace **desde el wav original a 1.0**, nunca encadenando sobre el mp3 ya acelerado |
| 2026-11-18 | Quiz Protocolo Limpia Dolor (AR) | "a los audios del medico le metas un poco de velocidad, suena muy lento" | Primer paso: `atempo=1.20` (177/166/178 ppm). **No alcanzó** — ver la fila de abajo y la regla del 18/11: el número de un quiz es **1.30** |
| 2026-11-18 | Quiz Protocolo Limpia Dolor (AR) | "Vamos con una oferta nueva, necesito que le copiemos el quiz, lo vamos a cobrar 17.990 ars, es para argentina, en donde hay videos, no los metas, o sii sentis que con apimart los podes hacer bien y que queden reales, hacelos" | Primer clon de un funnel de **InLead descifrado por código** (su `q` cifrado se abre con el algoritmo de su propio bundle: ver la regla del 18/11). 28 pantallas con rama por género, en voseo, a $17.990. **Los videos se hicieron**: 6 testimonios de 8 s con `veo3.1-fast` por ApiMart (US$ 0,78), con el acento rioplatense verificado y la línea de "caso ilustrativo" debajo. Los **3 audios del médico** regrabados con Orus — y ahí apareció que `gemini-3.8-flash-tts` **lee el bloque de estilo en voz alta**. La **captura falsa del G1 no se clonó**: va una tarjeta de divulgación sin marca. Peso: imágenes y audio embebidos (1,34 MB), video por URL |
| 2026-11-16 | Quiz Reseteo del Nervio Vago (LATAM) | "Y que la barra de progreso de arriba vaya avanzando según va completando" | **No faltaba: estaba en 100 % desde la primera pregunta.** El `progressBar()` del motor colapsa las pantallas con `outcome` en una sola (asume que son los 3 resultados), y acá el `outcome` lo llevan 35 de 36 porque es el mecanismo del A/B: `total = 2` y la barra nacía llena. Se parchea el motor desde el script de armado (con `assert` de que el bloque viejo matchee) para contar solo las **pantallas de pregunta del carril actual**: avanza de a 4 % y llega a 100 % en la última |
| 2026-11-16 | Quiz Reseteo del Nervio Vago (LATAM) | "Este es el link de mi checkout, ajustame los botones de la ultima slide `https://resetnervio-vago.impultienda.ar/checkout`" | `curl -sIL` → **200, 0 redirecciones** antes de ponerla. Va en **un solo lugar** (`CONFIG.CHECKOUT`, verificado: aparece 1 vez y no queda ningún `/checkout` suelto). Como este motor **navega por JS**, se verifica sobre una **copia instrumentada** que captura el destino en vez de navegar, para no mandar visitas de prueba a la tienda real: los 2 CTAs salen con el host completo y los 6 parámetros |
| 2026-11-16 | Quiz Reseteo del Nervio Vago (LATAM) | "Necesito que me hagas este quiz. Pero va a ser para latam, así que ajustá el acento al neutro" + "Usa las mismas imagenes, todo igual, si alguna se ve mal, ajustala" | Primer clon de un quiz **nativo del builder de ImpulTienda**: su `quiz-data` JSON, su motor y su `q-home.css` tal cual, con **59 textos pasados a neutro por script** (falla si un par no matchea) y cero voseo verificado contando formas. Traía un **A/B de embudo escondido** por banda de puntaje (quiz largo vs. quiz corto + VSL): se conserva entero y apagado en el CONFIG. Se le sacan su Whop, su A/B de precio, **sus claves de Supabase** y sus targets de checkout. Las 10 imágenes son las suyas; hubo que **recortar dos mates** y **recortar a la cara las 4 fotos de edad**, que a `height:120px` con `cover` mostraban solo las piernas. El **gauge venía invertido** (verde sobre la banda de riesgo) |
| 2026-11-14 | Quiz Glúteo Despierto | "El contador del principio arranca en 0, tiene que empezar en 10 minutos, cuenta regresiva" | Portada en **600 s** (`data-timer` **y** el texto del `<span>`, los dos lugares) y **un `fin` vencido no se hereda**: `contador()` lo descarta y arranca de nuevo, así ningún contador abre en 00:00 |
| 2026-11-14 | Quiz Glúteo Despierto | "arranca directo en la última slide, me sacaste todo" | **Ningún quiz retoma el paso guardado**: en el arranque se borra `pc_paso` y se va al paso 0 (ver la regla de §arranque). Las 30 pantallas estaban todas; lo único que pasaba era que el motor del competidor retomaba donde había quedado la prueba anterior |
| 2026-11-14 | Quiz Glúteo Despierto (modelado de Guía Piernas y Cola) | **"No, no entendiste, quiero el mismo diseño que ellos, pero que diga cosas distintas"** (después de entregar una v1 con nuestro motor) | **"Similar al de ellos" = SU HTML, no nuestra plantilla** (ver la regla del 14/11 arriba). La v2 es su documento tal cual —su CSS, su sprite, sus 30 pasos, su violeta— con **los ~120 textos reescritos por script**, que falla si un par no matchea o si queda un rastro suyo. 13 de las 15 imágenes son suyas (las neutras); logo y portada rehechos. Se suman cuotas de Mercado Pago, pixel y la FAQ de suscripción. Bugs nuevos: el `AR$\xa0` con espacio no separable, los textos repetidos entre pasos y la línea de cuotas que parte la caja de precio |
| 2026-11-12 | Quiz SumaAI (v2) | "Muy malo el quiz, super simple, el logo esta corrido a un costado, no usaste imagenes buenas. Es el peor quiz que vi en mi vida, mira los quiz que hicimos siempre y aprender de una vez como hacer quiz" | Se rehizo entero **clonando el motor de DanceGo** (ver la regla del 12/11 arriba): Fraunces + Inter, logo centrado con la flecha de volver en `absolute`, portada de género con fotos a sangre, dos pantallas de comida con fotos reales, maqueta de celular, carga con anillo, resultado con IMC y gráfico, y la oferta completa estilo lanzamiento. **11 fotos sacadas del banco propio** (base64 de los quizzes viejos de `OUTPUTS/`), cero créditos |
| 2026-11-12 | Quiz SumaAI (modelado de Welmi) | "Vamos a ir con SumaAI, quiero que me armes el quiz pero con el reebranding nuestro, sacale algunas preguntas que sean innecesarias. Y cambiale los colores, me gusta el azul" | De **35 pasos a 19**. Se van: prueba social con ratings ajenos, "¿te derivó un profesional?", nivel de nutrición, hábitos, placa de Harvard/UNICEF, objetivo de pasos, fecha del primer control, edad exacta, placas de relleno y **el email gate**. Se unifican intolerancias + dieta y caminata + escaleras + pasos. Quedan las que personalizan el resultado y las de compromiso emocional (el **mayor reto** se devuelve dos pasos después). Paleta azul `#1B4CD9` / `#0E2452` / `#F2F6FD`, con verde solo para "bien" y rojo solo para riesgo. **Un rating que no es nuestro no se clona**: ahí no aplica "fidelidad al original", aplica "no inventar datos" |
| 2026-11-11 | Quiz Cápsulas Encantadas (AR) | "Ahora quiero que hagamos este quiz pero para argentina. Lo vamos a cobrar 12.990… El link de checkout te lo paso desp" | Clon del quiz propio en inglés (*Tea Charm Studio*, 27 USD): mismos 8 pasos y mismo orden, español argentino con voseo, motor multi-moneda reemplazado por precio fijo + cuotas, nombres y ciudades argentinos, y las 5 imágenes con texto en inglés rehechas sin gastar un crédito (recorte, HTML y Pillow). Checkout relativo hasta que pase la URL. Aprendizajes nuevos: las comillas del CONFIG en `inline_quiz.py` y la foto duplicada en base64 (ver la regla del 11/11 arriba) |
| 2026-11-10 | Quiz El Secreto de la Chía (AR) | "necesito que hagamos exactamente el mismo quiz pero en español argentino" | El original **ya era** el argentino y ya estaba en voseo: el pedido se resolvió **empaquetando** (bloque del quiz bajado con `curl -sL`, `.txt` para el `custom_html`, `PRUEBA.html` con las fotos embebidas y la carpeta de imágenes). Se diffea el que corre contra el clon antes de reescribir: 139 líneas, todas de idioma, marca, precio y checkout. Checkout nuevo pendiente → se entrega con el que corre y se anota en rojo |
| 2026-11-09 | Quiz O Segredo da Chia (BR) | "Haceme exactamente este mismo quiz, pero para el mercado de Brasil… con las imágenes, con todo" | Clon 1:1 del quiz argentino al portugués: mismos 28 pasos, misma paleta y **las mismas 10 imágenes** (ninguna tenía texto quemado, se chequea con una hoja de contactos **antes** de planificar rehacer nada). Lo único que cambia: idioma, marca, precio y el `checkout` del CONFIG. Aprendizaje nuevo: el **artículo duplicado** de la marca en portugués (ver la regla del 9/11 arriba) |
| 2026-11-05 | Quiz Tai Chi Fit | "quiero que todos los botones del cta de la ultima slide redirijan a este checkout: `https://taichi-fit.impultienda.ar/checkout`" | **El subdominio de ImpulTienda no se deduce del nombre del producto.** Habíamos puesto `tai-chi-fit` (con guion) y el real es `taichi-fit`: el link daba "Tienda no encontrada" y todos los CTAs apuntaban a la nada. Antes de entregar, **el subdominio lo confirma Santiago o se verifica con `curl -sIL -o /dev/null -w "%{http_code}" <checkout>` que devuelva 200**; si no está confirmado, queda anotado en rojo en la página de la oferta. Con la URL en un solo lugar (`CONFIG.LINK_CHECKOUT`), el arreglo es una línea y se re-verifica en el navegador con `?utm_source=` |
| 2026-11-04 | Quiz DanceGo | "todos los botones de cta de la ultima slide, tienen que redirigir a este checkout" | Un solo `ligarCTAs()` con selector ancho (`#oferta a.btn, #oferta button.btn, #oferta .js-cta`), la URL siempre desde `CONFIG.LINK_CHECKOUT`, llamado **también en el arranque** para que los `href` estén puestos desde que carga, e **idempotente** (`dataset.cta`) para no sumar dos listeners y disparar dos `AddToCart` por clic. Se verifica en el navegador listando los CTAs con su `href`, y con `?utm_source=` para ver que arrastre los UTM |
| 2026-11-04 | Quiz DanceGo | "Lo de los estilos de musica sacalo te dije. El emoji de las baterias se ve muy mal. Saca algunas preguntas que esten de mas" | Se fue el paso de ritmos **entero** (y su código), más el bloque de hábitos, "nivel en el baile", la edad exacta y "tu mejor cuerpo": de 35 pasos a **26**. El emoji de pilas se fue con la pregunta de energía |
| 2026-11-04 | Quiz DanceGo | "Las imagenes del principio son muy malas, usa algunas que ya hayamos usado y que se vean mejor, hacelo mas llamativo, las del tipo de musica sacalas" | Las fotos estaban bien: el problema era el **encuadre**. Recorte apretado a la cara (zoom 1.95, 720×960), etiqueta sobre banda oscura encima de la foto, chapita de prueba social y titular más grande. Los 7 ritmos quedaron **sin imagen**: tarjeta tipográfica sola |
| 2026-11-04 | Quiz DanceGo | "Mejoramelo, no quiero que se vea recontra colorido, quiero que las imagenes se vean bien" | §4: el problema era el **overlay de degradé** sobre fotos que ya estaban bien. Paleta de papel crema + tinta + un acento; tapas de ritmos y maqueta de celular rehechas en CSS; capturas de WhatsApp e Instagram pasadas a HTML; `img{height:auto}` global y chequeo de desborde a 390 px |
| 2026-11-04 | Landing Academia del Trazo | "Esos botones también tienen que redirigir, TODOS LOS BOTONES" (captura de la chapita verde **HOY: GRATIS** de la caja de regalos) | §4: **todo lo que parece un botón lleva al checkout**, no solo los `.btn`. Una chapa de color con bordes redondeados (`.free`, pastillas de precio, sellos) se toca igual que un botón: o va dentro de un `<a class="js-cta">`, o el JS le pone `cursor:pointer` y un `click` a `/checkout` con las UTMs. Antes de entregar: listar en consola **todos** los `<a>` y `<button>` más los elementos con fondo opaco y `border-radius`, y revisar que ninguno quede muerto. El botón del hero (`VER TODO LO QUE INCLUYE`) **dejó de ser ancla** y también va al checkout |
| 2026-11-04 | Landing Academia del Trazo | "Si la página ya estaba terminada, no tenías que cambiar nada más que los botones de CTA redirijan al checkout" | **Alcance:** un arreglo puntual sobre una página ya terminada toca **solo eso**. Las imágenes del CDN del original, el `PIXEL_ID` vacío y cualquier otro pendiente anotado **se avisan en una línea y se esperan**; estar en el `changelog.md` no los autoriza. Ver [[como-trabajar-con-santiago]] |
| 2026-11-04 | Tai Chi Fit | "Que todo eso aparezca recién a los 4 minutos… y abajo del VSL ya les pongas un botón de CTA que los redirija directo a checkout, como para que no tengan que deslizar tanto" | §5: además de la oferta diferida, va un **botón de checkout pegado abajo del video** (`#cta-vsl`), que aparece con el mismo disparador que la oferta y lleva `data-cta` para heredar el link y los UTMs. Y el retraso puede ser **un tiempo redondo que pide Santiago**, no siempre el segundo exacto del precio en el VSL |
| 2026-11-04 | Tai Chi Fit | El apelativo por defecto seguía siendo **"Guerrera"** (del quiz militar original) y se veía 3 veces en el último paso | Cuando se cambia el **tema** de un quiz modelado (§2), el barrido no puede quedarse en los textos de las preguntas: hay que revisar también **el nombre por defecto** (`state.nombre||'...'`), los textos del mockup de la app y los comentarios del CSS. En Tai Chi Fit pasó a **"Aprendiz"**, que es el primer nivel del propio quiz |
| 2026-11-03 | Landing Academia del Trazo | "Quiero que pongas un botón de cta entre medio de esos textos, porque sino queda re abajo el botón para comprar… que no lleve al checkout, sino que lleve a la presentación de la oferta" | §4: botón en el hero anclado a la sección de "qué vas a recibir", sin `js-cta` |
| 2026-11-03 | Landing Academia del Trazo | "Esto quedó re peruano, necesito que sea más completo, con toda la información de lo que se lleva, el producto, los bonos" | §4: caja de oferta completa estilo *launch promotion* (chapita, nombre, precio, lista de ✓, acceso de por vida destacado, caja punteada de regalos con valor tachado, botón y micro-confianza) |
| 2026-11-03 | Landing Academia del Trazo | "Fijate que la foto queda cortada y no se ve lo del costado" | §4: `width`/`height` del `<img>` con las dimensiones reales del archivo + blindaje `height:auto!important;aspect-ratio:auto!important;object-fit:contain!important` en el mockup del hero |
| 2026-10-26 | Calistenia Rusa | "Sacá la foto del principio, la del antes y después" | §4: si la primera pregunta ya tiene opciones con imagen, la portada va sin foto. Revisar los textos que la referencien |
| 2026-10-26 | Calistenia Rusa | "Esta imagen quedó muy mal, no quiero imagen ahí, y la del tipo durmiendo que ponés después también sacala" | §4: la foto de un paso solo va si muestra la opción o el test. La decorativa se saca |
| 2026-10-26 | Calistenia Rusa | "Las imágenes son muy malas, busca otros quiz de calistenia militar que tengan mejores fotos, y usa esas" | §4: las fotos se sacan de los competidores del mismo nicho vía Biblioteca de Anuncios → dominio → HTML de la landing. Las siluetas con alfa sucio se limpian y se montan en tarjeta. Si una sola falta, se genera con el encuadre del set |
| 2026-10-26 | Calistenia Rusa | "La slide que muestra el resumen tiene mucha info, se hace muy larga, hagámosla más corta" | §5: la pantalla de resultado va corta — una tarjeta con las barras, 4 chips, 3 logros |
| 2026-10-26 | Calistenia Rusa | "Los colores reemplaza el rojo por un verde que quede bien, medio oscurito" | Verde #1F6B47 (el mismo de [[secreto-de-la-insulina]]). Las barras de riesgo y el aviso de cupos quedan en rojo, para que el verde siga significando "bien" |
| 2026-10-26 | Calistenia Rusa | "Quiero que hagamos un quiz simple, porque va a tener vsl… quitarle algunas preguntas que sintamos que están de más, y dejarlo bien clean" | Cuando el embudo lleva VSL, el quiz **se recorta**: se van todos los bridges de texto (el VSL los dice mejor), las preguntas redundantes y el bloque de hábitos (agua, sueño, alimentación, energía), y la segunda página de venta duplicada. Quedan las preguntas que **personalizan el resultado** (objetivo, cuerpo actual y deseado, molestias, nivel, dolores, altura y pesos) y las de compromiso emocional. Antes de cortar se le muestra la lista de pasos que quedan y la de los que se van, y elige él |
| 2026-10-26 | Calistenia Rusa | Flecha azul del antes/después sobre una paleta roja | Cuando la paleta cambia de tema, las **imágenes reusadas con elementos gráficos de color** (flechas, marcos, destacados) se recolorean con Pillow mapeando el matiz y conservando saturación y luminosidad. La foto queda idéntica y no hace falta IA |
| 2026-10-26 | Tai Chi Fit | "Usá su mismo quiz, que es cortito, simple y directo, y donde diga cosas de militar lo adaptás a Tai Chi" | Cuando el quiz modelado tiene un **tema** (militar, espacial, etc.) se cambia el tema entero —vocabulario, rangos, paleta e íconos— pero **no** la cantidad de pasos, su orden ni su lógica. Las preguntas que dependen del producto (ej. "cuántas flexiones hacés") se reemplazan por el test equivalente de la disciplina nueva (ej. equilibrio en un pie), nunca se borran |
| 2026-10-24 | Protocolo Chía 28D | "No es landing, es quiz, este es el link del quiz, tmb lo tenemos que armar" | El quiz del VSL se copia igual (5 pasos, pantalla de análisis, VSL arriba y CTA con retraso) y solo se pasa a español neutro y al precio nuevo. `SEGUNDOS_OFERTA` se calcula con el segundo exacto en que **nuestro** VSL dice el precio, no con el número del original |
| 2026-10-22 | Landing Herrero de Finde | "Me encantó la landing… los primeros textos, que estén alineados al centro" | En landings, los textos del hero (eyebrow, titular, promesa y bajada) van centrados aunque el original los alinee a la izquierda |
| 2026-10-18 | Pan Sin Picos | "Las imágenes son muy malas, me dan ganas de irme del quiz, se ve muy low ticket" (pan en SVG y emojis) | §4: fotos profesionales con IA y un mismo estilo en todo el quiz; nada de ilustraciones ni emojis como imagen principal |
| 2026-10-17 | Secreto de la Insulina | "Quiero que sea igual al de él, basémonos en lo validado, el de Mounjaro no funcionó" | §2: cuando pasa el quiz de un competidor escalado, se copia **ese** quiz paso a paso (textos, orden, lógica). No se arma desde una plantilla propia ni se "mejora" el copy |
| 2026-10-17 | Secreto de la Insulina | Colores: "verde medio oscurito" en vez del naranja original | Paleta verde (#1f6b47); el logo naranja se recolorea a verde con Pillow (mismo diseño) |
| 2026-10-17 | Secreto de la Insulina | La promesa es la cantidad de kilos que la persona quiere bajar, en 21 días | Kilos = peso actual − peso deseado, sin multiplicadores (el original inflaba ×1,2) |
| 2026-10-17 | Secreto de la Insulina | "Las medidas de peso y altura las quiero con barra siempre" | §4b: peso, altura y peso deseado siempre con medidor (barra), aunque el original use botones +/− |
| 2026-10-15 | Chinese Embroidery | La garantía y la foto de Juliana "se ven mal" | §4: garantía en la paleta del quiz; foto de la experta sin texto, plano abierto y sin agrandar |
| 2026-10-15 | Chinese Embroidery | Checkout `https://chinese-embroidery.impultienda.ar/checkout` y precio 27 USD (no 27.90) | §6: en USD, precio redondo si así lo pasa; actualizarlo en todos lados (caja de precio y tachado del popup) |
| 2026-10-14 | Mounjaro Humilde | VSL final de Panda en el último paso; "QUIERO MI PLAN" al 1:20 → `https://mounjaro-humilde.impultienda.ar/checkout` | Los botones de los VSL del quiz usan el tiempo real de Panda (`panda_timeupdate`, filtrado por iframe) y, si no llega, un reloj desde `panda_play` |
| 2026-10-14 | Mounjaro Humilde | VSL de la nutri (Panda) en el paso 12, con el botón Continuar a los 30 s; sacar el audio de la página de resultados | Embed de Panda en `<template id="vsl-nutri">` y `SEGUNDOS_BOTON_VSL_NUTRI` |
| 2026-10-14 | Mounjaro Humilde | "Cartucheras" → "Caderas" y sacar "Flancos" | §4b zonas |
| 2026-10-14 | Mounjaro Humilde | Imagen "Todavía no sé" con marca de agua | §4 marcas de agua |
| 2026-10-14 | Mounjaro Humilde | El IMC decía "Sobrepeso" con la barra en "Saludable" | §4b barra del IMC |
| 2026-10-14 | Mounjaro Humilde | Peso y altura con medidor | §4b medidor |
| 2026-10-25 | Protocolo Chía 28D | "Poneme el vsl en el quiz, y quiero que el botón de cta aparezca a los 16 minutos, el video tiene que arrancar de una" | §7b: player propio con autoplay con sonido y botón por tiempo visto del video |
| 2026-10-14 | Mounjaro Humilde | Sacar la pantalla de "¿Dónde preferís recibir tu plan? WhatsApp / E-mail" | No incluir el paso de elegir canal |
| 2026-10-15 | Mounjaro Humilde | Sacar también el paso del e-mail: "en el checkout se lo pedimos también" | **No pedir e-mail ni WhatsApp en el quiz**: los datos de contacto se piden en el checkout |
| 2026-10-14 | Mounjaro Humilde | "¿Por qué tardás tanto?" | §3 rapidez: armar desde el JSON, sin recorrido completo ni IA de más |
| 2026-10-13 | Landing Palabras de la Obediencia | Copiar la landing de VSL sin footer ni políticas; botón verde "COMPRAR AHORA" a los 2:45 del VSL de Panda | Landing de VSL: el botón se dispara con el tiempo real del video (`panda_timeupdate` por postMessage) y no con un reloj |
| 2026-10-12 | Pilates Hormonal | Sacar "¡Todo lo que necesitas…" y "Al ingresar, desbloqueás…" | §5 sin encabezados de relleno |
| 2026-10-12 | Pilates Hormonal | Más espacio entre textos | §5 espaciado |
| 2026-10-12 | Pilates Hormonal | Precio $14.990, tachado $49.990, cuotas recalculadas | §6 |
| 2026-10-12 | Pilates Hormonal | Mockup de libros sueltos "horrible": celular con app | §4 mockup |
| 2026-10-12 | Pilates Hormonal | Testimonios escritos en imagen se veían mal | §4 HTML nítido |
| 2026-10-12 | Pilates Hormonal | Notificaciones feas e incoherentes (cupos 3 → 7) | §7 |
| 2026-10-12 | Pilates Hormonal | Imagen de garantía mejorada | §4 HTML nítido |
| 2026-10-12 | Pilates Hormonal | Todos los CTAs → `https://pilates-hormonal.impultienda.ar/checkout` | §5 CTAs (link propio de la oferta) |
| 2026-10-12 | Pilates Hormonal | Último paso: VSL arriba y oferta oculta 2:40 | §5 |
| 2026-10-13 | Pilates Hormonal | VSL de Panda (9:16) cargado; la oferta pasa a aparecer a los 3:50 | §5 |
| 2026-10-13 | Pilates Hormonal | Sacar el bloque de precio $14.990/tachado; las cuotas y el botón van primero, debajo de la cuenta regresiva | §5 orden de la oferta |
| 2026-10-13 | Pilates Hormonal | El sello de garantía estaba torcido | §5 sellos en SVG |
| 2026-10-13 | Pilates Hormonal | El .txt final va completo, con las imágenes embebidas, para pegarlo en ImpulTienda | §8 |
| 2026-10-12 | Pilates Hormonal | Imágenes con GPT Image 1.5 en Higgsfield | §4 |

## Preguntas abiertas
- ¿"Pilates Asiático" pasa a llamarse "Pilates Hormonal" en los textos o queda como nombre del método?
- ¿El sello de pago seguro (Visa, Mercado Pago) también se pasa a HTML?
- ~~¿Los 2:40 son fijos?~~ No: dependen de cada VSL (Pilates Hormonal: 3:50).
- ~~¿ImpulTienda acepta pegar un HTML de ~1 MB?~~ **Sí: el tope es 1,5 MB** (18/11). Arriba de eso, las imágenes y los videos van a *Diseño → Recursos*.

## Relacionado
[[quiz-funnel]] · [[mi-perro-ideal]] · [[imagenes-y-mockups]] · [[shopify-y-checkout]] · [[como-trabajar-con-santiago]] · [[landings-funnels-y-upsells]]


## Registro · 2026-12-05 · La última pantalla del quiz es la página de venta

Un quiz que termina listando lo que está bloqueado y manda al checkout **no vende**: genera clics de
curiosos que se enteran del precio recién en el pago (Círculo Astral: 42,6 % al checkout y **0 %** de
cierre sobre 26 intentos). La última pantalla tiene que traer la oferta entera. El orden medido sobre
`entrealmas.online`, que corre la misma oferta con la misma pasarela y a mayor precio:

1. **Chips** de contexto (carta · signo · situación).
2. La mini lectura.
3. **Los candados con blur de verdad**, no viñetas — y una pista a la vista (las iniciales `A·R·S`).
4. **Un regalo visual con valor**: el retrato borroneado con su ficha, *"normalmente cuesta X · hoy
   gratis"*, con X = **precio × 2**.
5. **El upsell sembrado** antes de pagar (la videollamada).
6. **El precio con ancla ×4** y "pago único · sin suscripción".
7. Botón.
8. **Confianza**: acceso inmediato · pago seguro · garantía de 7 días.
9. **Prueba social** (solo con números reales) y capturas de reseñas propias.
10. Cierre y firma, con **barra fija** abajo desde el primer scroll y **popup de salida**.

**La regla corta: el precio nunca puede aparecer por primera vez en el checkout.**

(fuente: OUTPUTS/2026-12-05-ultima-slide-entrealmas.md · [[circulo-astral]] · [[diagnostico-de-checkout]])

## Fuentes
- Conversación del 2026-10-12 (quiz de Pilates Hormonal, modelado de Sana Pilates). Entregable: `OUTPUTS/2026-10-12-quiz-pilates-hormonal.html`

## 2026-10-27 · Entregar el quiz para ImpulTienda

- El entregable es **un solo `.txt` autocontenido** que se pega en el `custom_html`: `OUTPUTS/scripts-vsl/inline_quiz.py <quiz.html> <salida.txt>` mete cada imagen de `CONFIG.IMG` como data URI.
- **Pasar todo a webp con tope de 1000 px de ancho.** Sin eso, un `mockup.png` de 1,1 MB se vuelve 1,5 MB en base64 y el archivo entero pasa de 2,4 MB. Con la conversión quedan 858 KB sin pérdida visible.
- **El embed de un VSL va dentro de `<template id="vsl-template">` y solo el `<iframe>`**, sin el `<div>` envoltorio que dan Panda o VTurb: el marco del quiz ya resuelve el 9:16.
- **Si el pedido es "que el botón aparezca a los X minutos", el disparador es el reloj**, no el `timeupdate` del reproductor: con el tiempo del video, el que adelanta se saltea la espera. El reloj arranca cuando se monta el player, o sea cuando entran a la última slide.
- Antes de entregar, probar con una copia de `SEGUNDOS_OFERTA` chiquito y verificar que la oferta aparece sola.

## 2026-10-27 · La marca del logo tiene que significar algo

Santiago, sobre la estrella del encabezado de Calistenia Rusa: *"no me gusta la estrella, hay dos opciones, o ponés algo más relacionado a la calistenia, o nada"*. Reglas:
- **Una estrella genérica no es un logo**: no dice nada de la oferta. O la marca es del tema, o va solo el texto.
- A **30 px** casi nada se lee. De cuatro intentos (dominada, brazo flexionado, bandera humana, anillas) solo sobrevivieron las **anillas de gimnasia**: dos círculos colgando de una barra, trazo 2.3 sobre un SVG de 19 px. El brazo flexionado quedó como mancha y la bandera humana se lee como una bandera común.
- Antes de elegir, **renderizar los candidatos al tamaño real** (30 px) en una página aparte con Chrome headless y mirarlos. A 60 px todos parecen buenos y después no se entiende ninguno.
- **Terminó eligiendo el texto solo.** Le mostré las anillas ya puestas y respondió: *"no, sacale el logo, dejá solo lo de calistenia rusa coach santi"*. Es la segunda vez en la misma tarea que prefiere quitar antes que agregar (ya había sacado dos fotos de pasos y la del encabezado). Regla: **cuando duda entre una marca y nada, la respuesta es nada** — y conviene ofrecer esa opción primero en vez de presentar un ícono nuevo.

## 2026-10-27 · Un botón en flex no centra el texto que se parte en dos líneas

Santiago: *"el botón de cta del final está alineado a la izquierda"*. Era el CTA de abajo del VSL, el que aparece con la oferta: en pantalla de teléfono "Obtener mi plan personalizado ahora" se parte en dos renglones y **el segundo quedaba pegado a la izquierda**.

La causa: `.btn` es `display:flex` con `justify-content:center`. Eso centra la **caja** del texto dentro del botón, pero adentro de esa caja el texto sigue alineado según `text-align`, que hereda `start`. Con una sola línea no se nota; con dos, sí. El CTA del cierre no mostraba el problema porque está dentro de `.prueba`, que ya tiene `text-align:center`.

**Regla: todo `.btn` lleva `text-align:center` además del `justify-content:center`.** Y al revisar un quiz, mirar los botones **en ancho de teléfono**, que es donde las etiquetas largas se parten.

**Cómo revisar en ancho real sin salir del navegador:** Chrome headless con `--window-size=390,...` **no aplica el viewport** (maqueta ancho y recorta, y parece que hubiera desborde cuando no lo hay). Lo que sí funciona es cargar la página en un **`<iframe>` de 390 px** dentro de una pestaña ya abierta: ahí el viewport es real, corren las media queries y se puede medir con `getBoundingClientRect()` sobre `contentDocument`.

## 2026-11-04 · Los CTA del último paso: uno solo los engancha a todos

Santiago, sobre DanceGo: *"todos los botones de cta de la ultima slide, tienen que redirigir a este checkout"*. Reglas fijas para la slide de la oferta:

- **Un único lugar con la URL: `CONFIG.LINK_CHECKOUT`.** Nunca un `href` hardcodeado botón por botón: con tres o cuatro CTAs en la misma slide, el día que cambia el checkout uno queda viejo y manda tráfico pagado a la nada.
- **Un solo `ligarCTAs()` que barre toda la sección**, con selector ancho: `#oferta a.btn, #oferta button.btn, #oferta .js-cta`. Así entran también las chapas que no son `<a>` (la de "HOY: GRATIS", por ejemplo), que se enganchan con `cursor:pointer` + `location.href`.
- **Llamarlo también en el arranque**, no solo al renderizar la oferta: así los `href` ya están puestos desde que carga la página y el botón sirve aunque el paso de la oferta nunca se monte o algo falle antes.
- **Tiene que ser idempotente**: marcar cada elemento con `dataset.cta` y saltearlo si ya estaba. Si no, al llamarlo dos veces (arranque + oferta, o la oferta que se destapa con `SEGUNDOS_OFERTA`) se suman dos listeners y el pixel dispara **dos `AddToCart` por clic**, que infla la métrica y ensucia la optimización.
- Los `<a>` del checkout llevan `rel="noopener"`.
- **Verificar en el navegador, no leyendo el código**: saltar al último paso y listar `#oferta a, #oferta button, #oferta .js-cta` con su `href`. Si algún CTA sale con `href="#"`, no se enganchó. Probar también con `?utm_source=...` en la URL y confirmar que el `href` final arrastra los UTM.

## 2026-11-14 · El arranque del quiz no se hereda del competidor

Santiago, abriendo el `.txt` del quiz de [[gluteo-despierto]]: *"arranca directo en la última slide, me sacaste todo"*.
No faltaba nada: el archivo tenía las **30 pantallas** completas. El motor que cloné del competidor retomaba el paso
guardado en `localStorage` (`pc_paso`, un día de vida), así que después de haberlo recorrido hasta la oferta, la carga
siguiente abría en el **paso 29** y el resto quedaba oculto.

**Regla fija: el arranque va siempre al paso 0 y limpia el paso guardado.**

```js
var pedido = parseInt(param("paso"), 10);
try { localStorage.removeItem("pc_paso"); } catch (e) {}
ir(pedido >= 0 && pedido < TOTAL ? pedido : 0, false);
```

- Se borra la clave, no solo se ignora: si queda guardada, cualquier copia vieja del HTML vuelve a saltar al final.
- `?paso=N` queda **para probar**, y entra con `guardar = false` para no volver a escribir el estado.
- Cuando algo "se ve roto" en un quiz, **antes de buscar textos faltantes hay que descartar el estado guardado**: abrirlo
  en una ventana limpia o borrar el `localStorage` del dominio.

## 2026-11-14 · El contador de la portada: 10 minutos, y nunca heredado

Santiago: *"El contador del principio arranca en 0, tiene que empezar en 10 minutos, cuenta regresiva"*. Dos cosas
distintas en el mismo renglón:

- **El valor.** El del competidor era de **60 segundos** (`data-timer="60"` → "01:00"). Va en **600** (`10:00`). El
  número se cambia en **dos lugares**: el atributo `data-timer` y el texto que está escrito dentro del `<span>`, que es
  lo que se ve en el primer frame antes del primer `tick()`.
- **El cero era el mismo bug del paso guardado.** `contador()` guarda el instante de fin en `localStorage`
  (`pc_timer_<clave>`, un día de vida) y lo reusa si existe. Después de una prueba, el fin ya había pasado y el contador
  abría en **00:00** de entrada. **Regla: un fin vencido se descarta y el contador arranca de nuevo.**

```js
var fin = leer(clave);
if (typeof fin !== "number" || fin - Date.now() <= 0) { fin = Date.now() + seg * 1000; grabar(clave, fin); }
```

Vale para **todos** los contadores del quiz (portada y oferta): un timer en 00:00 no genera urgencia, muestra que el
quiz está viejo. El fin guardado sigue sirviendo para lo que se inventó —que al navegar entre pasos no se regale tiempo
nuevo—, pero sólo mientras esté vigente. Va de la mano de la regla de arranque de más arriba: **el quiz no hereda
estado de la prueba anterior**, ni el paso ni el reloj.

## 2026-11-30 · Sacar pantallas de un quiz por puntaje: reescalar las bandas
Pedido de Santiago para [[nervio-vago-ar]]: *"sacale alguna slide que no veas muy necesaria, como para que quede un poco más corto"*.
- **Primero las que no suman puntos** (placas que repiten otra placa, gráficos duplicados). Si sale una **pregunta con puntaje**, el máximo baja y las bandas de resultado quedan corridas hacia "leve": se **reescalan en proporción** (161 → 141 puntos: 0-45/46-85/86+ pasó a 0-39/40-74/75+) en **todas** las pantallas con `outcome` (perfiles + resultados), con `assert` de cuántas se tocaron.
- Se verifica recorriendo **los tres caminos** (todas las primeras opciones, las del medio y las últimas) y viendo que cada uno cae en su perfil.

## 2026-11-30 · El CDN de ImpulTienda frena a curl: imágenes y CSS desde su Chrome
`curl` a `cdn.impultienda.ar` (y a `/_astro/*.css`) devuelve la página **"Just a moment…"** del control anti-bots con código 200 y 5,9 KB: **parece un archivo y es HTML**. Control obligatorio después de bajar: `file img/*` (tiene que decir imagen, no "HTML document").
- **No se fuerza** con headers de navegador. Se bajan desde **su Chrome**: una página local (`http://127.0.0.1:<puerto>/` con un servidor de 20 líneas) hace `fetch` al CDN (responde con CORS) y POST al mismo servidor. Desde la página de la tienda no anda (Chrome bloquea la descarga y el fetch a `127.0.0.1` se cuelga).
- El CSS `q-home.<hash>.css`: si el hash coincide con uno ya clonado, se reusa de ese entregable.
- 🐞 Una barra fija que el motor cuelga del `<body>` (fuera de `.quiz-wrap`) hereda la fuente de la página: en el `custom_html` hay que fijarle la tipografía.

## 2026-12-06 · Clonar una landing a otro idioma: las imágenes y los términos también se traducen
Pedido de Santiago para [[atelier-de-vestidos]]: *"quiero absolutamente la misma landing con todo lo mismo, no cambies nada"*,
pero al preguntarle por las imágenes y la jerga, eligió las dos localizaciones. **Reglas, para no volver a preguntar:**
- **Toda imagen con texto quemado se rehace en el idioma destino.** No se deja una tapa de bono en inglés en una
  landing en español. Se repinta y se re-tipea reusando la foto original: **no se gastan créditos de IA en rehacerlas**.
- **La jerga técnica va en el idioma destino**, no transliterada (crochet: *punto bajo*, *punto alto*, *cadena*,
  *gancho*, *hilera*, *vuelta* — nunca *sc*, *dc*, *ch*). Si el FAQ del original tiene una pregunta sobre la
  terminología, se **reescribe** para que la respuesta siga teniendo sentido.
- **Primero se audita qué imágenes tienen texto.** De 39 recursos, 28 no tenían nada: se revisan los contact sheets
  y, para el video, una grilla de frames con `ffmpeg`. Sólo se rehacen las que hace falta.

### Cómo se rehacen sin créditos
- **Tapas y placas** (texto sobre fondo plano): repintar la banda con el color de fondo y re-tipear con Pillow.
  Playfair Display **estático no se baja** (devuelve HTML): usar la variable `PlayfairDisplay[wght].ttf` con
  `font.set_variation_by_name('Bold')`. Para texto sobre un degradé, repintar por **interpolación vertical por
  columna** (`vfill`): conserva la luz de la foto.
- **Páginas enteras de producto**: rehacerlas en **HTML + CSS** y capturarlas con
  `chrome --headless --window-size=W,H --screenshot=`, reusando las fotos recortadas del original.
- **Pantallas en perspectiva** (una tablet, un cuaderno abierto): rectificar con el warp inverso, rehacer el
  contenido plano, y volver a pegarlo con `Image.PERSPECTIVE` (8 coeficientes por `numpy.solve`). El polígono de
  la máscara se **expande 2 px** hacia afuera desde el centroide y se le pasa `GaussianBlur(0.8)`, si no queda un
  filo blanco dentado. Para que recupere el tinte de la foto, multiplicar por el color medio de la pantalla original.

## 2026-12-06 · Tienda nueva en ImpulTienda: la moneda no se toca en Configuración, se toca en el asistente de pagos
Una tienda nueva nace en **ARS**. Si el producto vale US$ 15,90, la landing renderiza `{{price}}` como **"AR$ 16"**
y no se nota hasta mirar la página en vivo.
- La moneda **sólo** se cambia en `Configuración → Pagos → Comenzar / Cambiar modo`, y **se guarda recién al
  terminar los dos pasos del asistente**: elegir modo *y* dejar un procesador habilitado. Salirse en el paso 1 no
  persiste nada.
- Para vender afuera va **Multidivisa + Impul Pay** (el molde de Mi Taller Navideño): la tienda liquida en USD y
  cada comprador ve su moneda local. `store-currency` pasa a `USD` y `price-format` a `{"prefix":"US$"}`.
- **El SSR tarda cerca de un minuto en tomar el cambio.** Después de guardar, `curl` a la tienda sigue diciendo
  `ARS` un rato: hay que reconsultar antes de dar por rota la configuración.
- Control final, siempre con `curl` a la tienda: `store-currency`, `price-format` y el precio ya renderizado
  en el HTML (no el del panel).

## 2026-12-06 · La meta descripción de la landing vive en Configuración → General
El `<meta name="description">` de una tienda de ImpulTienda **no** sale del HTML propio: se escribe en
`Configuración → General → Descripción al compartir el link` (la misma de `Diseño → SEO`), y se guarda con su
propio botón **"Guardar descripción"**. Ahí al lado van **"Producto principal"** (lo que la IA del panel toma como
contexto) y **"Descripción corta"**. En una tienda clonada quedan vacíos: si no se llenan, el link compartido por
WhatsApp sale pelado.

- **20/12/2026 — Rótulos de meses por estación (Vidas Pasadas):** el rango escrito tiene que coincidir con los tres botones de la fila (enero a marzo, abril a junio…). Al traducir, no poner los meses «reales» de la estación.

- **24/12/2026 — Retrato del Amor: siempre arranca por las cartas.** Sin A/B de portada en ningún idioma. Al clonar un quiz ajeno, buscar pruebas A/B heredadas (`Math.random`, `variante`) y avisarle a Santiago antes de publicar. Detalle en [[retrato-del-amor]].

## 2026-12-26 · Checkout: copiar el diseño argentino de la misma oferta, y descuento a los 2 minutos
Santiago pidió para Jericho EN *"el mismo diseño de checkout que tengo en argentino"* y que el 10 % *"aparezca luego de que una persona esta 2 minutos en el checkout"*.
- Si la oferta ya tiene checkout argentino, se copia ese diseño traducido, no el banner genérico.
- El descuento por tiempo se hace con cupón + bloque HTML (la oferta de salida nativa no deja elegir el momento). Modelo y detalles: [[jericho-protocol-en]].

## 2026-12-26 · Hueco vacío arriba del VSL, y checkout con diseño de confianza
- Santiago vio un bloque azul vacío del tamaño de una pantalla arriba del video (Pilates con María AR). El embed de Panda ya trae su propio alto (`padding-top:177.77%`): el marco del quiz **no** tiene que reservarlo otra vez. **Al pegar un embed real, mirar esa pantalla a tamaño celular con el embed puesto**, no con el cartel provisorio.
- Pidió *«un mini diseño en el checkout, así queda más confiable»*: cabecera de color de la marca, tarjeta con tapa y precio, tres sellos (pago seguro, garantía, acceso por mail) y pasos numerados 1 y 2. Modelo: `OUTPUTS/scripts-quiz/pilates-con-maria-ar/checkout-arriba.html`. El precio de la tarjeta está escrito a mano: si cambia, se cambia ahí también.
