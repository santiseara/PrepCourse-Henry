# ESTADO — Budines Rentables (Argentina) · tanda 1
Palabra clave para retomar: BUDINES
Última actualización: 2026-12-02 16:31 — **TANDA ENTREGADA**. (La primera sesión se cortó por el MCP de HeyGen; la segunda la terminó.)

## ✅ TANDA 1 TERMINADA Y ENTREGADA (2026-12-02, 16:31)
Los **6 anuncios están renderizados, revisados uno por uno y subidos** a
`Ebook Dami / Budines Rentables AR - 02-12`
(https://drive.google.com/drive/folders/1vNlr0f2Sa7Bcn66oBowhCjW7h0RFWU5R),
junto con las descripciones y titulares.

| # | ángulo | formato | dur |
|---|---|---|---|
| 1 | lista de espera | avatar, **sin banner** | 47,8 s |
| 2 | dos budines, un precio al doble | avatar, **con banner** | 44,5 s |
| 3 | doce budines cobrados antes | voz en off + b-roll | 44,2 s |
| 4 | me preguntó cuánto cobro | voz en off + b-roll | 44,2 s |
| 5 | la cola de la farmacia | voz en off + b-roll | 42,5 s |
| 6 | frená y buscá en Mercado Libre | voz en off + b-roll | 41,9 s |

**Ritmo (2/12 a la tarde): Santiago los vio y pidió velocidad en los seis.**
- Los de avatar ya no son un plano fijo: **9 encuadres + 3 tramos de b-roll** cada uno, a `vel` 1,12
  (video y audio con el mismo factor, así los labios siguen en hora). No costó un crédito más.
- Los de voz en off: voz a **188 ppm** (era 168) y cortes de **2,1 s** (eran 2,6), o sea 20-21
  planos por video en vez de 17. Quedaron por debajo de la ventana de 47-51 s que corren ellos.
- **Titular de los de avatar bajado a `hook_y=900`** (era 620): a media altura le tapaba la boca
  y el mentón ([[como-trabajar-con-santiago]], regla del 2/12 quinquies).
- Las versiones viejas quedaron en la papelera de Drive por si hay que compararlas.

Los masters sin comprimir quedan en `~/Desktop/budines-rentables/anuncios/work/V1..V6.mp4`
(35-54 MB). Al Drive van recomprimidos a 6,8 MB porque el conector corta a ~7,5 MB de archivo.

**Lo que falta para lanzar (no es producción, es cuenta):** la landing de checkout, y armar la
campaña siguiendo [[manejo-cbo]].

## SI HAY QUE HACER UNA TANDA 2
- El pool ya está filtrado y limpio: `work/vent_br.py`, **38 clips de 23 perfiles**.
  Mirá la lista `NADA_QUE_VER` de `mk_vent_br.py` antes de sumar clips nuevos.
- Guiones nuevos: `gen_br_plans.py` ya tiene la estructura; hay que cambiar hook, chips y guion.
- **Antes de renderizar, el mosaico de contacto del pool es obligatorio**
  ([[como-trabajar-con-santiago]], regla del 2/12 ter).

## LO QUE YA ESTÁ HECHO EN ESTA SESIÓN
- **Las 4 voces en off, en disco y verificadas** (`work/voces/V3..V6.wav`).
  Bajadas por el **MCP de HeyGen con `curl`**: el bloqueo de descargas de Chrome ya no estorba.
  - De las **dos** «voz roma» guardadas, la buena es **`31e9525dfbba4b559f24ad341df1bca5`**:
    se eligió midiendo cuál pega con la V6 ya validada (coseno espectral 0,9752 contra 0,9436).
    Las dos son el mismo clon subido dos veces (coseno 0,976 entre sí).
  - Generadas a **speed 0,90**: a 1,00 el MCP las sacaba a 193-206 ppm y rompían el "ritmo lento"
    del formato. Quedaron 167-185 ppm, F0 190-205 Hz, coseno 0,97-0,99 entre las cuatro.
  - Duraciones: V3 51,1 s · V4 47,5 s · V5 43,8 s · V6 45,2 s.
- **La cocinera**, decidida por Santiago: **una sola mujer de ~45 para V1 y V2** (sus dos creativos
  más duplicados son la MISMA cocinera; lo único que cambia entre ellos es el rótulo rojo).
  - 3 opciones generadas gratis con **Nano Banana 2 Lite** en su AI Studio, en
    `~/Desktop/budines-rentables/imagenes/opciones-avatar/`. Se siguió con la **3**
    (plano medio, mano en la mesada, los budines al lado), la más fiel a su creativo.
  - Subida a HeyGen: asset `53b418d51e77438d97ab46a24a82f54e`,
    avatar **`BUDINES cocinera AR`** = `6ab9fc56d986c7ae5b5b9ee63766767b` (listo, 768x1376, portrait).
- **Los 2 ads de avatar, RENDERIZANDO en HeyGen** (Avatar 6 Turbo, el barato; 1080p; 9:16):
  - V1 "lista de espera" → video_id **`b71e182fcc53eb91371e03d4d8eabfb6`**
  - V2 "los dos budines" → video_id **`925215da379f009e9987c9675570f673`**
  - Voz: «voz roma» con `engine_type: heygen_voice`, `model: heygen-voice-1`, **sin locale**
    (locale vacío = Original Accent = el acento argentino del clon), speed 0,90.
- **Guiones 1 y 2 pasados a `work/guiones/V1.txt` y `V2.txt`** (144 y 139 palabras).
- **Descargo de IA** generado: `work/gfx/descargo_ia.png` (`gfx_br.py`), dos renglones en letra
  chica a y=1812, calcado del que ellos ponen a y≈0,95 del alto.
- **Banner** definido: pastilla roja "EL BUDÍN SIN TACC SE PAGA AL DOBLE" + pastilla amarilla
  "DESCARGA INMEDIATA · LINK ABAJO", y=270, se apaga a los 12 s.
  (El texto se acortó para que la fuente quede en 40 px y no en 36.)
- **`gen_br_plans.py`** escrito: los 4 planes de voz en off, PPM objetivo 168, cortes de 2,6 s
  (los suyos son lentos: 2,3-3,0 s), 3 chips por video con la palabra ancla **verificada contra
  el guion** (las 12 existen; se corrigieron `equivoqué` occ=1→0 y se cambió `gramos`, que caía
  al 9 % del guion y chocaba con el titular, por `diferencia`).
- **`mk_vent_br.py`** escrito: junta los lotes y arma `vent_br.py` con zoom 1,12 el limpio y
  1,65 el recortado.
- Cama musical a wav (`work/music/bed.wav`) y fuentes copiadas a `work/fonts/`.

## EL PROBLEMA DEL B-ROLL, Y QUÉ SE HIZO
El filtro denso sobre los 142 clips del pool 1 fue brutal: **16 limpios** (389 s).
Se cayeron **85 por caras** y **41 por texto**. La segunda pasada con **recorte central**
(mira solo el 60 % central, que es donde no viven los carteles de TikTok) recuperó **16 de 41**.
Total 32 clips… pero **30 de los 32 son de `@gleve_bakery`**: los 4 ads habrían parecido del
mismo canal. `@ladelkilodeharina` se cae entero porque habla a cámara.

Por eso se amplió el pool:
- **tikwm quedó detrás de Cloudflare** para búsqueda y feed ("Just a moment…"), pero el endpoint
  de **descarga** (`/api/?url=`) sigue andando. Los ids salieron de **`tiktok_cdp.py`**
  (Chrome headless + DevTools) sobre `#budinsintacc`, `#budinsingluten`, `#bolosemgluten`,
  `#reposteriasingluten` y `#glutenfreebaking`: **596 ids, 364 perfiles distintos**.
- Se eligieron **120 clips de 80 perfiles** (máximo 3 por perfil, sin `gleve_bakery`,
  priorizando cuentas hispanas/lusas, que son las que filman producción).
  Lista en `work/ids2.txt`, autores en `work/autores.json` (el de la tanda 1 quedó
  respaldado en `work/autores_tanda1.json`).

## SCRIPTS NUEVOS DE ESTA SESIÓN
- `OUTPUTS/scripts-vsl/filtro_pool_centro.py` — segunda pasada con recorte central del 60 %.
- `OUTPUTS/scripts-vsl/tikwm_buscar.py` — buscador de ids por tag en tikwm (**hoy no sirve**:
  Cloudflare. Queda igual por si vuelve).
- `work/gfx_br.py`, `work/gen_br_plans.py`, `work/mk_vent_br.py`.

## FORMATO A CLONAR EN EL MONTAJE (medido frame a frame sobre su creativo 1139111701900431)
- 9:16, 48 a 55 s, ritmo lento y voz cálida, sin música agresiva.
- Banner fijo arriba a y=270 que se apaga a los 12 s (regla del 27/11).
  *Lo suyo es distinto y queda anotado: una sola pastilla **fucsia** con texto blanco a media
  altura (y≈0,54 del alto), no dos pastillas arriba. Se mantiene la regla de Santiago.*
- Subtítulos quemados en mayúsculas, la palabra que suena en AMARILLO sin caja (`hibord=0`).
  *Los suyos son blancos y en minúscula; la mayúscula es decisión nuestra.*
- Descargo de IA abajo en letra chica.
- SIN precio. NO se clona su cartel de "¡GRATIS! ¡RECIBILO YA POR WHATSAPP!" (vamos a checkout).
- Su b-roll más fuerte, por si hace falta fuente 2: la cúpula del budín subiendo en el horno,
  las manos cambiando un budín por billetes, los budines empaquetados con billetes al lado.

## ANÁLISIS DEL COMPETIDOR (page_id 1012628035277020), verificado contra frames
117 anuncios activos, 6 creativos únicos, los seis arrancados el 15/11 y todos vivos.
| dup | asset id | creativo | formato | gancho |
|---|---|---|---|---|
| 24 | 1748571343118116 | cocinera ~40, sin rótulo, 53 s | avatar IA + b-roll | escasez / lista de espera |
| 23 | 1139111701900431 | cocinera ~40 + rótulo rojo, 53 s | avatar IA + b-roll | comparación |
| 18 | 1110327125042933 | abuela ~60, remera coral, 54 s | avatar IA + b-roll | descubrimiento |
| 18 | 1116399947764171 | b-roll 0-11 s con mate y termo, 55 s | híbrido | comparación visual |
| 18 | 1796563484689758 | 100 % b-roll, 48 s | voz en off | plata concreta |
| 16 | 1139211048805188 | podcast falso, 2 avatares, 50 s | diálogo | diálogo |
- Reparto PLANO (14 %-21 %): no hay creativo dominante.
- Los 117 van a `api.whatsapp.com`. El copy escrito es idéntico en los 117 y habla de
  "barritas saludables", no de budines: error suyo.
- Sus 6 creativos en `~/Desktop/budines-rentables/espionaje/videos/br_<asset>.mp4`.

## DECISIONES DE OFERTA YA CONFIRMADAS
- Entregables: recetario + manual de ventas + guía de empaques (los mismos tres que ellos).
- Destino del botón: **checkout / landing de pago, NO WhatsApp**. Por eso los CTAs van
  "link abajo, descarga al instante, baratísimo".
- Nombre: **«Budines Rentables»** (lo eligió Santiago).
- Cifras verificadas en Mercado Libre el 2/12, citadas **por debajo** del mercado:
  premezcla sin TACC 1 kg = $7.100 a $8.400; budín sin TACC industrial 200-250 g = $5.690 a $8.600.
- **ApiMart no se toca** (US$ 53,82 intactos): todo por HeyGen.

## CRÉDITOS
- HeyGen: plan Pro, renueva el 30/12. Eran **3.034**; se gastaron 3 voces + 1 photo avatar +
  2 renders de Avatar 6 Turbo. Cuenta: searasantiago58@gmail.com.
- ApiMart: Santiago US$ 53,82 · Juan US$ 11,67.
