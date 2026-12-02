# ESTADO — Budines Rentables (Argentina) · tanda 1
Palabra clave para retomar: BUDINES
Fecha de corte: 2026-12-02, sesión cortada por reinicio para cargar el MCP de HeyGen.

## Por qué se cortó
El MCP `claude.ai HeyGen` quedó conectado (verificado con `claude mcp list` → ✔ Connected),
pero la sesión había arrancado antes y no tenía sus herramientas en la lista.
Santiago cerró la terminal para que la sesión nueva las levante.

## QUÉ HAY QUE HACER AL VOLVER, EN ORDEN
1. Confirmar que existen las herramientas de HeyGen (ToolSearch "+heygen"). Si siguen sin aparecer,
   avisarle; el camino por navegador NO sirve (ver abajo).
2. Regenerar/bajar por MCP las 3 voces que faltan: V3, V4, V5 (la V6 ya está en disco).
   Voz: «voz roma». Guion exacto en `~/Desktop/budines-rentables/anuncios/work/guiones/V3..V6.txt`.
   Las 4 ya se generaron una vez en Estudio Creativo (4 créditos gastados); si por MCP hay que
   regenerarlas, son 3-4 créditos más sobre 3.034 disponibles.
3. Filtrar el pool de 142 clips a 1 cuadro por segundo: texto quemado, caras y bandas negras internas.
4. Armar los 6 planes y renderizar.
5. Subir la tanda al Drive: `Ebook Dami / Ebook Budines Rentables (AR) / Videos terminados`.
6. Actualizar `WIKI/budines-rentables.md` y `changelog.md`, commit y push.

## LO QUE YA ESTÁ HECHO
- **Análisis del competidor** (page_id 1012628035277020), verificado contra frames, no contra el .md:
  117 anuncios activos, 6 creativos únicos, los seis arrancados el 15/11 y todos vivos.
  Duplicados por creativo, con el contenido confirmado mirando un frame de cada uno:
  | dup | asset id | creativo | formato | gancho |
  |---|---|---|---|---|
  | 24 | 1748571343118116 | cocinera ~40, sin rótulo, 53 s | avatar IA + b-roll | escasez / lista de espera |
  | 23 | 1139111701900431 | cocinera ~40 + rótulo rojo, 53 s | avatar IA + b-roll | comparación |
  | 18 | 1110327125042933 | abuela ~60, remera coral, 54 s | avatar IA + b-roll | descubrimiento |
  | 18 | 1116399947764171 | b-roll 0-11 s con mate y termo, 55 s | híbrido | comparación visual |
  | 18 | 1796563484689758 | 100 % b-roll, 48 s | voz en off | plata concreta |
  | 16 | 1139211048805188 | podcast falso, 2 avatares, 50 s | diálogo | diálogo |
  - Reparto PLANO (14 %-21 %): no hay creativo dominante, corren los seis casi iguales.
  - Los 117 van a `api.whatsapp.com`, CTA "Enviar mensaje de WhatsApp".
  - El copy escrito es idéntico en los 117 y habla de "barritas saludables", no de budines: error suyo.
  - Sus 6 creativos bajados en 720p a `~/Desktop/budines-rentables/espionaje/videos/br_<asset>.mp4`.
- **Los 6 guiones**, en `OUTPUTS/2026-12-02-guiones-budines-rentables-tanda1.md`.
  Guiones 1 y 2 = los 2 de avatar IA (clonan los dos creativos más duplicados).
  Guiones 3 a 6 = los 4 de voz en off. Seis aperturas con estructura distinta, chequeadas en columna.
- **Decisiones de oferta que confirmó Santiago:** entregables = recetario + manual de ventas +
  guía de empaques (los mismos tres que ellos). Destino del botón = checkout / landing de pago,
  NO WhatsApp. Por eso los CTAs van "link abajo, descarga al instante, baratísimo" y no se clona
  su "guía 100 % gratis".
- **Nombre del producto: «Budines Rentables»** (lo eligió él; mi recomendación había sido otra).
- **Cifras verificadas en Mercado Libre Argentina el 2/12**, citadas por debajo del mercado:
  premezcla sin TACC 1 kg = $7.100 a $8.400 (Santa María, Nutrizio, Dimax, Glutal);
  budín sin TACC industrial de 200-250 g = $5.690 a $8.600 (Smams, Schär, Angiola).
  En los guiones: "un kilo de premezcla sale ocho mil y da cuatro budines" + "doscientos gramos,
  arriba de seis mil pesos". Las dos se pueden comprobar en treinta segundos.
- **Voz V6 en disco y verificada**: `work/voces/V6.wav`, 45,2 s, 176 ppm, sin leer el bloque de estilo.
- **Pool de TikTok completo: 142 de 142 clips** (1,3 GB), cero fallos, en `work/clips/`.
  Perfiles: `@ladelkilodeharina` (49), `@gleve_bakery` (48), `@mar_singluten` (45).
  Mapa en `work/autores.json`, ids en `work/ids.txt`.
- **Cama musical** copiada: `work/musica/nastelbom-advertising-424209.mp3` (la de manualidades y hogar).
- **Editor** clonado de Barras Premium en `work/edit_br.py` (es el caso más cercano: comida, AR, 1/12).

## FORMATO A CLONAR EN EL MONTAJE
- 9:16, 48 a 55 s, ritmo lento y voz cálida (público grande), sin música agresiva.
- Banner fijo arriba a y=270 que se apaga a los 12 s (regla del 27/11).
- Subtítulos quemados en mayúsculas, la palabra que suena en AMARILLO sin caja (`hibord=0`).
- Descargo de IA abajo en letra chica: "Contenido Generado con IA. Resultados no garantizados,
  dependen del esfuerzo y compromiso de cada persona." — lo ponen ellos, conviene ponerlo.
- SIN precio. NO se clona su cartel de "¡GRATIS! ¡RECIBILO YA POR WHATSAPP!" porque vamos a checkout.
- Su b-roll más fuerte, por si hace falta fuente 2: la cúpula del budín subiendo en el horno,
  las manos cambiando un budín por billetes, los budines empaquetados con billetes al lado.

## DECISIONES MÍAS PENDIENTES DE SU OK
- **Avatar de los 2 de IA**: no hay ninguna cocinera entre sus 16 avatares guardados. Plan: generar la
  foto gratis con Nano Banana en su AI Studio (mujer argentina de unos 45, delantal, cocina de casa).
  Él puede pedir que use una ya validada.
- **ApiMart no se toca** (US$ 53,82 intactos): todo va por HeyGen, pidió no mezclar las dos.

## CRÉDITOS
- HeyGen: plan Pro, renueva el 30/12. **3.034 créditos** (se gastaron 4 en las voces).
  Cuenta: searasantiago58@gmail.com (la wiki decía que era la de Juan: está desactualizada).
- ApiMart cuenta de Santiago: US$ 53,82. Cuenta de Juan: US$ 11,67.
