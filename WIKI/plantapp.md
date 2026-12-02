# PlantApp (Lucía Fernández - Amante de las Plantas)

> Fábrica de apps turca vendiendo una app de identificación de plantas por suscripción en LATAM.
> **La oferta no es nuestra (app con suscripción), pero el formato de video es de los mejores que vimos**:
> hook de interrupción familiar + demo del mecanismo + antes/después en el mismo encuadre + módulo fijo
> de cierre. Radiografiada el 2026-12-02 sobre 77 anuncios activos en AR y 24 videos en HD.
> (fuente: OUTPUTS/2026-12-02-analisis-plantapp-lucia-fernandez.md)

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

## Preguntas abiertas
- ¿Arrancamos el Manual de curas caseras como oferta propia, o solo robamos el esqueleto de 7 bloques para
  las ofertas que ya están en la fila?
- ¿Cuánto cae el *wow* al reemplazar el escaneo por la ficha del manual? Habría que medirlo con una tanda
  de 3 contra el formato de siempre.
- ¿El montaje fijo de cierre conviene en nuestras ofertas, o nos come los 15 s más caros del video?

## Relacionado
[[caza-de-ofertas]] · [[guiones-y-anuncios]] · [[estilo-de-video-ia]] · [[hooks]] · [[cocina-resuelta]] ·
[[ingles-mapas-mentales]] · [[angulos-publicitarios]] · [[renovacion-de-creativos]]

## Fuentes
- OUTPUTS/2026-12-02-analisis-plantapp-lucia-fernandez.md
- Biblioteca de Anuncios de Meta, `view_all_page_id=1519865391202762` (AR y ALL), 2026-12-02
- 24 creativos en HD + transcripciones en `~/Desktop/plantapp/`
