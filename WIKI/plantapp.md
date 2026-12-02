# PlantApp (Lucía Fernández - Amante de las Plantas)

> Fábrica de apps turca vendiendo una app de identificación de plantas por suscripción en LATAM.
> **La oferta no es nuestra (app con suscripción), pero el formato de video es de los mejores que vimos**:
> hook de interrupción familiar + demo del mecanismo + antes/después en el mismo encuadre + módulo fijo
> de cierre. Radiografiada el 2026-12-02 sobre 77 anuncios activos en AR y 24 videos en HD.
> **La versión nuestra del ángulo está en [[jardin-sano]].**
> (fuente: OUTPUTS/2026-12-02-analisis-plantapp-lucia-fernandez.md, RAW/2026-12-02-analisis-anuncios-plantapp-y-propuesta-plantacura.md)

## Ideas clave

- **Quién es.** Página persona "Lucía Fernández - Amante de las Plantas" (`view_all_page_id=1519865391202762`)
  vendiendo **PlantApp: Plant Identifier** de SCALEUP YAZILIM HIZMETLERI (ScaleUp AS, Turquía), app gratis
  con suscripción, 56.000 reseñas, 4,7★. El mismo publisher tiene Nova, PhotoApp, DanceHit y ListenMe:
  es una fábrica, no un emprendedor.
- **El volumen.** 77 anuncios activos en Argentina, **120 en todo el mundo**, solo 7 inactivos sobre 84, y el
  más viejo del 20/11: **12 días de operación con una tasa de muerte del 8 %**.
- **Los 77 anuncios son 35 creativos.** Trece corren duplicados 3 a 5 veces (relanzados el 20, 23, 24 y 30/11)
  y ~19 son únicos del 27 y 30/11. Además **cada anuncio sube 4 relaciones de aspecto del mismo video**
  (720x1280, 720x720 ×2, 1280x720): sin deduplicar, uno cuenta 308 videos donde hay 35.
- **El esqueleto de 7 bloques** (45-58 s, 720p, 30 fps): hook de interrupción (0-2 s) · creencia equivocada
  y descalificación (2-9 s) · demo de la app con escáner y tarjeta de diagnóstico (9-18 s) · **cura casera**
  (18-25 s) · salto de tiempo con destello dorado y transformación en el mismo encuadre (25-32 s) ·
  **montaje fijo de 5-6 plantas escaneadas** (32-45 s) · placa final con los badges de las tiendas (45-48 s).
- ⭐ **El bloque 6 es un módulo fijo**: aparece idéntico, cuadro por cuadro, en creativos distintos. Escriben
  25-30 s de skit nuevo y le pegan 15-18 s ya hechos. **Así sacan 35 creativos en 12 días.** Es la idea más
  copiable de toda la oferta.
- ⭐ **El mecanismo que venden no es la IA, son las curas de la abuela**: agua de ajo, canela en polvo, cáscara
  de plátano, agua de arroz, yema de huevo, agua hirviendo para la maleza. La app es la excusa; lo que compra
  la gente es *"sé qué ponerle con lo que tengo en la cocina"*. **Eso es un recetario, y un recetario es un PDF.**
- **El hook se entiende sin sonido.** El objeto del delito está en cuadro desde el primer fotograma: el tacho
  de basura abierto, el machete, el hielo, la bordeadora. Después recién habla alguien.
- **Doce aperturas distintas, ninguna repetida** entre los 24 videos transcriptos — la disciplina de la regla
  del 1/12 de [[guiones-y-anuncios]], aplicada por ellos.
- **El enemigo nombrado es el consejo del vecino y los trucos de internet**, no otra app.
- **La prueba social va adentro de la UI** (`98 % de coincidencia`), no en el copy: no es una promesa, es una
  captura de pantalla.

## Detalles / notas

- **Copy único para los 84 anuncios.** Primary text: `🌿Con PlantApp podrás entender mejor a tus plantas y
  cuidarlas con facilidad.` · Título: `🌵Obtén tu Guía de Cuidado de Plantas Gratis` · CTA: `Descargar`.
  El título promete **una guía gratis** y el click va a la tienda de apps: el lead magnet es el gancho.
- **Destinos:** Google Play, App Store (`id1595795215`) y `plantapp.app/w2a/get-started-v3`, un bridge
  web-to-app que en escritorio redirige directo a la App Store (no hay quiz que espiar).
- **Edición:** subtítulos quemados siempre, MAYÚSCULAS, 2-4 palabras por placa, con **una palabra resaltada en
  color** (magenta, naranja, cyan, azul) a ~62-78 % del alto. En la tanda del 30/11 pasaron a estilo
  **caja amarilla** detrás del texto. Cortes: 11-21 por video → plano medio de **2,5 a 4,5 s** (más lento que
  nuestros 2-2,5 s). Audio: **diálogo de dos personas, no voz en off**; ~30 s de habla sobre 48-58 s, y los
  bloques 6-7 van solo con música. Un veterano (`edaa610fcc64`, duplicado ×5) no tiene **ni una palabra hablada**.
- **Los cinco ejes que testean:** el par de personajes (abuela+nieta, papá+hija, mamá+hijo, dos amigas,
  **dos vecinos hombres** para césped) · el pecado (regar de más, hielo, machete, tirarla a la basura,
  bordeadora, monedas en la maceta, gusanos) · la planta (monstera, limonero, buganvilla, lengua de suegra,
  orquídea, cactus de navidad, crotón, jade, césped) · el formato (actores reales · 100 % IA · **hada-mascota
  ilustrada en burbuja de esquina** que dice "soy una botánica con IA" · VO explicativo puro) · el cierre.
- **Los creativos 100 % IA cantan** (luz estallada, la cara de la abuela cambia entre planos): es la regla del
  16/11 de [[guiones-y-anuncios]]. Y los veteranos duplicados ×5 son en su mayoría **los filmados con gente real**.
- **Qué se puede replicar con lo nuestro:** el skit y la transformación con Veo 3.1 por ApiMart
  (`mini-novela` / `antes-despues-ia`, es el formato día 1 / día N); **la UI de la app se dibuja por código**
  (`gfx_*.py`, como las páginas de [[ingles-mapas-mentales]]); la cura casera y el montaje de plantas salen del
  pool de TikTok (`dl_tikwm.py`) ⚠️ con el filtro denso a 1 cuadro/segundo porque **el tag de plantas está
  ocupado por viveros con cartel del local y por caras**; subtítulos con `edit_wow.py`. La voz: **hay dos
  personajes dialogando**, así que hay que fijar **dos** voces de Gemini para toda la tanda, no una.
- **Qué no se puede:** la app. Sin app no hay escaneo, y el escaneo es el *wow*. La versión nuestra sería un
  **Manual de diagnóstico y curas caseras para plantas** ($27 de $97): tabla síntoma → enfermedad → cura con
  lo que hay en la cocina, ficha por planta y los mitos a matar (hielo, monedas, regar todos los días).
  El skit queda igual cambiando "abrí la app" por "buscá el síntoma en la tabla", y el reemplazo visual del
  escaneo es **el manual abierto en la ficha**.
- **Veredicto contra los filtros de [[caza-de-ofertas]]:** pasa volumen (77/120), pasa "sin marca personal",
  pasa "escondida", queda justo en el mínimo de antigüedad (12 días) y **no pasa el filtro madre: no es
  infoproducto low ticket**. La oferta se descarta; el formato se roba.
- **Plantas en LATAM es un nicho que nunca tocamos.** Mujeres 35-65 con intención de cuidado, misma temperatura
  que [[cocina-resuelta]].

## Lo que sumó el segundo análisis (9 creativos, otra medición)

Segundo pase sobre la misma página, con 9 creativos medidos a 1 cuadro por segundo (432 cuadros),
transcripción con faster-whisper large-v3 y medición de audio con `ebur128` para separar voz de música.
Lo que agrega o corrige respecto del primero:

- ⭐ **El test limpio que no había visto: dos creativos con el GUION PALABRA POR PALABRA IDÉNTICO**, misma
  duración, mismos rótulos y mismo bloque final — **uno hecho con IA y el otro filmado con gente real**
  (abuela y nieta reales en un patio real, con buganvilla en vez de limonero). **Están testeando el método de
  producción con la variable del guion congelada:** si uno gana, saben que ganó la producción, no el mensaje.
  Es la lectura más valiosa de toda la oferta y la confirmé en mi propio lote (`835396abf46e` real contra
  `d514fa6da977` con IA).
- ⭐ **La cola sin voz mide exactamente 20 segundos en seis de los nueve.** 48,0 → última voz 27,6 · 47,1 → 26,9 ·
  53,5 → 33,4 · 52,3 → sin voz · 45,0 → 24,9 · 55,3 → ~35. Los otros dos (el del vecino Fernández y el del
  papá con la sierra) **no llevan el módulo mudo** y terminan con 5 s de cola.
  → `MÓDULO A: la escena (25-33 s, cambia)` + `MÓDULO B: demo mudo (~16 s, idéntico)` + `MÓDULO C: cierre
  animado (~4 s, idéntico)`.
- **El módulo B es siempre la misma secuencia de cinco escaneos en el mismo orden:** Tronco de Brasil →
  Planta ZZ → Lirio de la paz → Lengua de suegra → Orquídea. Recortado distinto en cada creativo (los cuadros
  no alinean), pero es el mismo material.
- 🩹 **La grieta, y está admitida por ellos.** La app es freemium con paywall temprano. La segunda opinión más
  votada de toda la ficha de Google Play (37 "útil"): *«te dice que tienes 3 días de prueba, pero apenas sacas
  3 fotos y ya te manda a pagar la suscripción»* (23 nov 2026), y **la respuesta oficial del desarrollador el
  mismo día admite el problema**. En una línea: **te prometen una guía gratis y te cobran suscripción después
  de tres fotos.** Es la palanca entera de [[jardin-sano]].
- **Ficha de Google Play:** `com.scaleup.plantid`, **4,2★ · 552 mil opiniones · 10 M+ descargas**. (El 4,7★ con
  56.000 reseñas del primer análisis es el **App Store de EE. UU.**: son dos tiendas, los dos números son
  correctos.) Precio: en la ficha de App Store de México figuran suscripciones anuales de **499 y 599 MXN**
  (≈25-30 USD/año) además de semanales y *lifetime* — ⚠️ dato flojo, sin confirmar para Argentina. Lo que sí
  está verificado es que **hay paywall y es por suscripción**.
- **Hay DOS maquetas de interfaz, no una:** la tarjeta blanca/verde del grueso del lote y una **ficha azul con
  la palabra `CURA` escrita en vertical**, que aparece en los creativos de maleza y crotón.
- **El recurso visual más barato y más fuerte: blanco y negro + sello rojo** sobre lo que la gente hace mal
  (`Incorrecto`, `¡NO!`, `¡MAL!`, `¡ALTO!`). Se entiende sin audio.
- ⭐ **La cajita blanca que explica POR QUÉ funciona el remedio** (*«El agua de cáscara de plátano enriquece el
  suelo y nutre las raíces de la Monstera»*). Aparece en un solo creativo y es **lo que más valor percibido
  construye por segundo**: convierte un truco en un mecanismo.
- **Nueve de nueve son faceless.** Cero avatares hablando a cámara, **cero testimonios**, **cero números de
  resultado** (aunque la ficha de la app los tenga) y **cero precio y cero descuento**: jamás se menciona plata.
- **Los rótulos de plazo cambian según el caso** — `¡UN MES DESPUÉS!`, `4 SEMANAS DESPUÉS`,
  `3 MESES DE RECUPERACIÓN`, `Proceso de tratamiento de 3 semanas`. **No prometen que es instantáneo:
  prometen un plazo creíble**, y eso es más fuerte que decir "en 7 días".
- **Las tres objeciones que derriban, siempre en ese orden:** "no tengo mano" (lo derriba el personaje: la que
  no sabe nada es la protagonista) · "es complicado" ("solo tomas una foto", "así de fácil", "te enseño
  rapidito") · "no va a funcionar" (**no lo argumentan, lo muestran**: rótulo + destello + planta sana).
- **La cadena de tres eslabones, dicha casi textual en tres creativos:** *qué planta es → qué le pasa → qué
  hacer*. Esa cadena es la estructura de la landing; no hay que inventarla.
- **Los dolores que NO tocan, y que son nuestros:** la plata ya gastada en plantas muertas · la vergüenza del
  regalo muerto (la ficha de la app lo nombra textual y los anuncios no) · el tiempo googleando · el miedo a
  mover, trasplantar o podar la planta.
- **Un remedio que no estaba en mi lote:** Planta ZZ con **infestación de gusanos → solución de aceite de neem
  y agua**. Y el césped con **cal en polvo**.

### Cómo se reconcilian las dos mediciones (los tres números son correctos)
La Biblioteca sirve el mismo material en tres capas y según cuál mires te da un número distinto:
**~77 anuncios en AR** (lo que cuenta Meta, incluidas las copias) = **~46 tarjetas visibles** (lo que ves al
scrollear, porque cada tarjeta agrupa las copias con el cartel «5 anuncios usan este contenido y texto») =
**35 videos distintos** (lo que queda al hashear el archivo). Y encima cada anuncio sube 4 relaciones de
aspecto del mismo video. **Al informar el arsenal hay que decir cuál de los tres se está contando.**

### Una corrección al segundo análisis
Dice que el destino es «directo a Google Play / App Store, no hay landing». **Catorce de los 77 anuncios de AR
—todo el grupo del 20/11— apuntan a `plantapp.app/w2a/get-started-v3`**, un bridge web-to-app propio. No es
una landing de venta (en escritorio redirige derecho a la App Store), pero existe y es suyo. El resto sí va
directo a las tiendas.

### Un detalle de nomenclatura
El segundo análisis cita `[[reglas-de-landings]]`, que en esta wiki **no existe**: las reglas fijas de página
de ventas están en [[pagina-de-ventas]] y las de armado de quiz en [[quizzes-reglas-de-armado]].

## Preguntas abiertas
- ¿Arrancamos el Manual de curas caseras como oferta propia, o solo robamos el esqueleto de 7 bloques para
  las ofertas que ya están en la fila?
- ¿Cuánto cae el *wow* al reemplazar el escaneo por la ficha del manual? Habría que medirlo con una tanda
  de 3 contra el formato de siempre.
- ¿El montaje fijo de cierre conviene en nuestras ofertas, o nos come los 15 s más caros del video?

## Relacionado
[[jardin-sano]] · [[caza-de-ofertas]] · [[guiones-y-anuncios]] · [[estilo-de-video-ia]] · [[hooks]] · [[cocina-resuelta]] ·
[[ingles-mapas-mentales]] · [[angulos-publicitarios]] · [[renovacion-de-creativos]]

## Fuentes
- OUTPUTS/2026-12-02-analisis-plantapp-lucia-fernandez.md
- Biblioteca de Anuncios de Meta, `view_all_page_id=1519865391202762` (AR y ALL), 2026-12-02
- 24 creativos en HD + transcripciones en `~/Desktop/plantapp/`
- RAW/2026-12-02-analisis-anuncios-plantapp-y-propuesta-plantacura.md (segundo pase, 9 creativos)
