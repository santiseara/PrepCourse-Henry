# Jardín Sano (oferta propia, clon de [[plantapp]])

> Oferta nueva en armado: **curar plantas con lo que ya tenés en la cocina**, pago único, para LatAm
> hispanohablante. Clona el formato de video y la gramática visual de [[plantapp]] (app turca con
> suscripción) pero cambia la monetización: donde ellos cobran suscripción y cortan a las tres fotos,
> nosotros vendemos acceso de por vida.
> **Estado (2/12, tarde): el nombre es Jardín Sano, la app YA ESTÁ HECHA y el primer anuncio está
> renderizado y verificado.** Lo que falta es el precio y cuántos creativos salen en la primera tanda.
> (fuente: RAW/2026-12-02-analisis-anuncios-plantapp-y-propuesta-plantacura.md, OUTPUTS/2026-12-02-analisis-plantapp-lucia-fernandez.md)

---

## 🆕 2/12 · Decisiones de Santiago y el primer anuncio

**El nombre es «Jardín Sano».** (Antes figuraba como PlantaCura; esa palabra ya no se usa en ningún lado.)

**No es un pack de remedios: es una app, y ya está hecha.** Eso cierra la decisión de la Parte 11 que
tenía frenada la página: no hay que elegir entre acceso web, PDF o membresía — se vende la app.
Las 15 fichas y los 5 problemas de más abajo siguen valiendo, pero como **contenido de la app**,
no como entregable suelto.

### El anuncio v1 «El regalo de mamá» (hecho y verificado)
- `~/Desktop/jardin-sano/anuncios/v1/final/jardin-sano-v1.mp4` · 50,9 s · castellano neutro LatAm (tuteo).
- Clona los 7 bloques medidos de [[plantapp]], incluido el **módulo mudo de cierre** y el
  antes/después en el **mismo encuadre** (generado editando el cuadro del antes, no desde cero).
- Costó **US$ 5,03** en ApiMart. Los tres bloques de app (demo, módulo de 4 escaneos y placa final)
  costaron **US$ 0**: están dibujados por código en `app_ui.py`.
- Historia: Vale esconde la monstera que le regaló su mamá porque se le está muriendo → Dani la pilla
  → «le puse de todo, lo que decía internet» → «estás adivinando» → la app → canela en polvo →
  un mes después, mamá toca la planta enorme y pregunta qué le hizo.
- Guion listo para copiar: `OUTPUTS/2026-12-02-guion-jardin-sano-v1.md`.
- Falta para subirlo: las **insignias oficiales de App Store y Google Play** (no las tengo) y, si existe,
  el logo real (hoy el isotipo lo dibuja el código).

### Lo que todavía no está decidido
1. **El precio.** La página habla de US$19,99 de pago único, pero eso era cuando el producto era un pack.
   Si es una app, hay que decidir si es pago único, freemium o suscripción propia.
2. **Cuántos creativos en la primera tanda:** 3 (variable) o 6 (oferta nueva).

## Ideas clave

- **El mecanismo nuevo no es "identificar", es curar con lo que ya tenés en la cocina.** Ajo, canela,
  cáscara de plátano, agua de arroz, cáscara de huevo, yema de huevo, agua hirviendo, aceite de neem.
  ⭐ **Ellos lo muestran quince veces y no lo dicen ni una**: es el hueco más grande de la oferta ajena
  y es nuestro titular entero.
- **Nombre elegido: PlantaCura.** Suena a app, una sola palabra, la segunda mitad dice el mecanismo, y
  funciona igual en México que en Chile. Subtítulo: *«Identifica, diagnostica y cura tus plantas con lo que
  ya tienes en la cocina»* — repite la cadena de tres eslabones que ellos validaron y le agrega el cuarto,
  que es el nuestro. Alternativas: **Doctor Planta** (el más cálido, habilita la gramática de ficha clínica)
  y **Cura Verde** (el más limpio en logo). *Botiquín Verde* sirve como descriptor, no como nombre.
  **Se evitan:** cualquier cosa con «App» adentro, *PlantIA/PlantaIA* (pone la IA en el centro, que es
  justo donde ellos ganan) y los nombres en inglés.
- ⚠️ **La decisión pendiente (Parte 11): cómo se entrega.** Si la página se lee como "descargá una app" y
  lo que llega al mail es un PDF, el comprador lo nota en cinco minutos. Tres salidas honestas:
  **A · acceso web con cara de app** (página privada con el diseño de las fichas, "agregar a la pantalla de
  inicio") ← la recomendada · **B · guía digital con estética de app** (PDF + fichas, nunca la palabra "app")
  · **C · app real** (no es este proyecto). **La A gana porque es más vendible que una app**: "no ocupa
  espacio", "no hay que descargar nada", "funciona en cualquier teléfono". En las tres, la página **nunca**
  puede decir «descargala de Google Play» ni mostrar las insignias de las tiendas.
- **La grieta de ellos, en una línea: te prometen una guía gratis y te cobran suscripción después de tres
  fotos.** Está admitido por el propio desarrollador en Google Play. Tres palancas, todas de oferta:
  **pago único** · **sin límite de consultas** · **funciona sin internet**. La tercera es la que ellos
  **estructuralmente no pueden igualar**: su producto es una IA con costo por consulta.
- **Los cinco problemas que explican el 100 % de lo que muestran en nueve anuncios:** deficiencia de
  nutrientes · infección por hongos · exceso de riego · baja humedad · plagas (gusanos) y quemaduras solares.
  Un producto que resuelva esos cinco con remedios de cocina cubre todo lo que su app promete, sin IA y
  sin suscripción.
- **La frase de copy que hay que robar es «adivinando».** *"Espera, espera. ¿Estás adivinando?"* ·
  *"Deja de adivinar"*. Nombra algo que la persona hace y nunca se dijo a sí misma: no le dice "sos malo
  con las plantas", le dice "estás tirando a ver qué pasa", que es verdad y no ofende.
- **Registro: castellano neutro, NO voseo** (`lang="es-419"`), porque el mercado es LatAm entero.
  Imperativos en tuteo: *Identifica, Deja, Empieza*. Hay que avisarlo explícitamente porque las últimas
  landings fueron argentinas y el voseo sale solo.

## El producto

### Los 15 remedios que los anuncios ya regalaron (el índice del producto)

| Planta | Diagnóstico | Tratamiento |
|---|---|---|
| Limonero | Infección por hongos (hojas) | **Agua con ajo** |
| Buganvilla | Infección por hongos (ramas y hojas) | **Agua con ajo** |
| Crotón | Planta seca | **Agua de ajo** |
| Monstera | Deficiencia de nutrientes (3 hojas) | **Agua de cáscara de plátano** |
| Zamioculca | Deficiencia de nutrientes | **Cáscara de plátano** |
| Cactus de Navidad | Deficiencia de nutrientes (sin flores) | **Agua de cáscara de plátano** |
| Planta ZZ | Infección por hongos | **Agua de ajo** |
| Planta ZZ | Infestación de gusanos (en la tierra) | **Aceite de neem + agua** |
| Tronco de Brasil | Exceso de riego | **Canela** |
| Lirio de la paz | Baja humedad | **Agua de arroz** |
| Lengua de suegra | Quemaduras solares | **Moverla a luz indirecta** |
| Orquídea | Deficiencia de nutrientes | **Cáscara de huevo en polvo** |
| Planta de jade | Falta de nutrientes | **Yema de huevo** |
| Césped | Manchas / maleza | **Cal en polvo** |
| Pata de gallina (maleza) | — | **Agua hirviendo** |

### Contenido
- Las **15 fichas de planta** de arriba (validadas por sus propios anuncios).
- Las **5 enfermedades** explicadas: qué las causa, cómo se ven, cómo se curan.
- Los **remedios de cocina** uno por uno, con receta y dosis.
- El **calendario de riego** por tipo de planta (función que su app cobra).
- Línea de reencuadre que saca la oferta de la comparación por cantidad:
  > **Esto no es un catálogo de plantas. Es el botiquín.**

### Los 5 bonos (uno por fricción, ninguno "más de lo mismo")
| # | Bono | Qué fricción tapa |
|---|---|---|
| 1 | Las 20 plantas más fáciles de LatAm (y las 10 que no hay que comprar) | velocidad: resultado antes de leer nada |
| 2 | Calendario de riego imprimible por planta y tamaño de maceta | hecho-para-ti |
| 3 | Guía de plagas: qué bicho es y con qué se va | objeción interna: "lo mío es un caso perdido" |
| 4 | Cómo trasplantar sin matarla, paso a paso en fotos | objeción externa: el miedo a tocarla |
| 5 | Multiplicá tus plantas con esquejes | el problema de después del éxito |

### Precio
**Sugerido US$19,99** con conversor por IP (sin confirmar con Santiago). El razonamiento: el ticket habitual
de LatAm es 15-20 USD y su suscripción anual ronda los 25-30 USD, así que el precio **sube, no baja** — no se
compite por barato, se compite por tolerar más CPA. Garantía de **30 días** (ellos no tienen ninguna visible).

## La página de ventas

**Una sola columna, nueve bloques, sin pestañas ni acordeones salvo las preguntas.** Lo que la hace ver
profesional no es la cantidad de secciones: es que **todo lo que parece interfaz de app está dibujado con el
mismo molde**.

### ⭐ La ficha de diagnóstico es el sistema de diseño entero
Sus anuncios tienen un solo elemento gráfico y lo repiten 40 veces: una **tarjeta blanca redondeada** con

```
🌿 Nombre de la planta                    [ 95% de coincidencia ]
─────────────────────────────────────────────────────────────────
🔴  PROBLEMA DETECTADO
    Deficiencia de nutrientes · detectada en 3 hojas
─────────────────────────────────────────────────────────────────
🟢  TRATAMIENTO DISPONIBLE
    Agua de cáscara de plátano · mejora en 2 semanas
```

Chip rojo para el problema, chip verde para la solución, nombre arriba, porcentaje a la derecha. Con ese
único molde se dibujan el hero, los dolores, los beneficios, el índice del producto y los bonos: cambia el
contenido, no la forma. **Una app es una interfaz que se repite.**

### Los nueve bloques
1. **Hero** — Titular: *«Las 5 cosas que matan tus plantas — y el remedio de cocina para cada una.»*
   Subtítulo con la grieta: *«Deja de adivinar… Sin viveros, sin químicos, sin suscripciones.»*
   Mockup de teléfono con la ficha sobre una monstera enferma. Botón **baja a la oferta, no al checkout**.
   Microcopy: *Acceso inmediato · Pago único · Sin suscripción*.
2. **Dolores — "Esto es para ti si…"**, en checklist, no en tarjetas. Las cinco: estás adivinando ·
   ya intentaste de todo · cada persona te dice algo distinto · **ya compraste la misma planta dos veces** ·
   **te regalaron una planta y la estás viendo morir**. ⭐ Las dos últimas no están en sus anuncios y son
   las que más duelen en LatAm.
3. **Los tres pasos** (su cadena, literal): Identifica → Diagnostica → Cura.
4. **Presentación del producto** con el mockup grande y el índice real.
5. **Antes y después**: tres pares de fotos con **plazo creíble** (2 semanas · 4 semanas · 3 meses), nunca
   "en 7 días".
6. **Oferta y precio**: el ahorro **en dinero, nunca en porcentaje** ([[pagina-de-ventas]]); "pago único"
   repetido tres veces; contador de 10 minutos con minutos y segundos.
7. **Bonos** (los 5 de arriba).
8. **Garantía y preguntas**, apuntadas a las objeciones que su app genera: ¿hay que pagar todos los meses?
   → **No, se paga una sola vez** · ¿necesito internet? → no · interior y exterior → las dos · ¿y si mi
   planta no está? → están las 5 enfermedades · ¿me llega algo por correo? → no.
9. **Cierre**: resumen de oferta, botón y el remate que retoma el dolor del principio — *Deja de adivinar.*

### Forma
- **Paleta:** la de sus anuncios, que el mercado ya asoció — verde hoja sobre crema, rojo ladrillo solo para
  el chip de problema, ámbar para los botones. No hace falta inventar otra.
- **Testimonios:** si entran, en carrusel con puntitos, nunca apilados, con la foto dentro de la tarjeta
  arriba del texto.

## Los creativos

### Qué se copia tal cual
1. **El formato:** video vertical 9:16, 45-55 s, **sin un solo estático**. Si ellos corren video, corremos video.
2. ⭐ **La arquitectura de tres módulos:** producir 25-33 s por creativo y pegarle el mismo demo mudo (~16 s)
   y el mismo cierre animado (~4 s). **Seis de nueve terminan con exactamente 20 s sin voz.** Es la mitad del
   trabajo por el mismo resultado: una tanda de tres son tres escenas, no tres videos.
3. **El conflicto con alguien de confianza:** el enemigo es el consejo de la abuela, del vecino o del video
   de internet. **Nunca la persona que mira.**
4. **El rótulo de plazo creíble** en vez de la promesa instantánea.
5. **La palabra "adivinando".**
6. **El blanco y negro con sello rojo** (*Incorrecto · ¡NO! · ¡MAL! · ¡ALTO!*) sobre lo que se hace mal.
   Es gratis y se entiende sin audio.
7. ⭐ **La cajita blanca que explica POR QUÉ funciona el remedio** (*"El agua de cáscara de plátano enriquece
   el suelo y nutre las raíces de la Monstera"*). De todo el lote es **lo que más valor percibido construye
   por segundo**: convierte un truco en un mecanismo.

### Qué se hace mejor
1. **Decir en voz alta que el remedio es de cocina.** Ellos lo muestran quince veces y no lo dicen una.
2. **Pago único contra suscripción**, respondido en el hero.
3. **Los dolores de plata y del regalo muerto**, que ellos no tocan.
4. **Prueba social:** no tienen ni un testimonio en nueve anuncios. ⚠️ Pero la prueba social **con número no
   se clona** si la oferta es nueva (regla del 1/12 de [[guiones-y-anuncios]]).
5. **Garantía:** no tienen.
6. ⛔ **Lo que NO hay que hacer: meter avatar de HeyGen.** Nueve de nueve son **faceless** y es justo lo que
   hace que estas escenas se lean como algo que pasó y no como una publicidad.

### Titulares para testear
- **Las 5 cosas que matan tus plantas — y el remedio de cocina para cada una.** ← el elegido
- Deja de adivinar por qué se te mueren las plantas.
- Tu planta no necesita más sol. Necesita un diagnóstico. *(sale textual del ad del vecino)*
- El ajo, la canela y la cáscara de plátano curan 5 de cada 5 problemas de tus plantas.

## Preguntas abiertas
- ⚠️ **Cuál de las tres opciones de entrega (A, B o C).** Bloquea el diseño de la página.
- ¿Se confirma **US$19,99** o lo mueve Santiago?
- ¿La primera tanda de creativos son 3 (variable de oferta existente) o 6 (oferta nueva)? Por la regla de
  [[guiones-y-anuncios]], oferta nueva = 6, con **seis aperturas distintas**.
- ¿Las dos voces del diálogo (mujer mayor + mujer joven) se fijan con Gemini para toda la tanda? Es un
  cambio sobre la regla de una sola voz por tanda, porque acá **dialogan dos personajes**.
- Falta verificar el precio vigente de su suscripción en Argentina (el dato de 499/599 MXN está marcado
  como flojo).

## Relacionado
[[plantapp]] · [[pagina-de-ventas]] · [[guiones-y-anuncios]] · [[guiones-de-video-ads]] · [[hooks]] ·
[[angulos-publicitarios]] · [[landings-funnels-y-upsells]] · [[estilo-de-video-ia]] · [[caza-de-ofertas]]

## Fuentes
- RAW/2026-12-02-analisis-anuncios-plantapp-y-propuesta-plantacura.md
- OUTPUTS/2026-12-02-analisis-plantapp-lucia-fernandez.md

### 🔑 PALABRA CLAVE: ORQUÍDEA · estado de la tanda de 3 (2/12, tarde)

Santiago vio el v1 y pidió **3 anuncios más** con los personajes corregidos. Está TODO escrito y probado;
falta solo generar, porque **`APIMART_API_KEY` no está en el entorno** (ni en `.zshrc` ni en ningún archivo).

**Para arrancar:** `export APIMART_API_KEY=... && cd ~/Desktop/jardin-sano/anuncios && python3 lib/veo3.py v2 plates && python3 lib/veo3.py v2 T1`

| Anuncio | Hook | Lugar | Planta / cura |
|---|---|---|---|
| **v2 · No la tires** | Está por tirar la orquídea a la basura y la amiga la frena | galería con el tacho | Orquídea · falta de nutrientes → cáscara de huevo |
| **v3 · El remedio de internet** | «¿Qué le estás echando? ¿Eso es leche?» | living con la repisa | Lirio de la paz · exceso de riego → canela |
| **v4 · Le hablaba a la planta** | «Romi… ¿le estás hablando a la planta?» | balcón al sol | Lengua de suegra · quemaduras solares → luz indirecta |

Los tres con **una sola persona hablando por toma** (T1 habla A, T2 contesta B, T3 A, T4 B, T5 B),
**dos personajes en cuadro desde la toma 1** y **un solo lugar** (más el después en el mismo encuadre).

**Lo que ya está hecho y probado:**
- `anuncios/lib/veo3.py` — prompts en formato Veo 3 por bloques (`--dry` los imprime sin gastar).
- `anuncios/lib/verificar.py` — detector de voz cruzada por F0 + transcripción contra el guion + mapa de
  movimiento. Probado contra el v1: canta A1 y C1, justo las dos tomas que Santiago marcó.
- `anuncios/lib/ui.py` y `anuncios/lib/montar.py` — interfaz y montaje parametrizados por proyecto, probados.
- `anuncios/broll/p1..p4.mp4` — el módulo mudo es **fijo** para los tres y ya está pago.

**Costo estimado de los tres:** US$ 9,22 (15 tomas de Veo 3.1 fast a US$0,60 + ~US$0,22 de plates).
Bloques de app y módulo mudo: US$ 0.

### 🔑 PALABRA CLAVE: ORQUÍDEA · la tanda de 6 (2/12, noche)

Santiago pidió **6 anuncios buenos**. El v1 no cuenta (es el de los personajes mal, quedó como referencia).

| # | Anuncio | Hook | Lugar | Ficha de la app |
|---|---|---|---|---|
| 1 | **v2 · No la tires** | la está por tirar a la basura | galería del lavadero | Orquídea · falta de nutrientes → cáscara de huevo |
| 2 | **v3 · El remedio de internet** | «¿eso es leche?» | living | Lirio de la paz · exceso de riego → canela |
| 3 | **v4 · Le hablaba a la planta** | «¿le estás hablando a la planta?» | balcón al sol | Lengua de suegra · quemaduras → luz indirecta |
| 4 | **v5 · Los puntos blancos** | «¿qué son estos puntos blancos?» | living con repisa | Ficus · cochinilla → agua con jabón neutro |
| 5 | **v6 · La compré el lunes** | murió en siete días | comedor | Helecho · falta de humedad → agua de arroz |
| 6 | **v7 · Las mosquitas** | «¿de dónde salen estas mosquitas?» | mesada de la cocina | Potus · mosquita del sustrato → trampa de vinagre |

Seis hooks distintos, seis plantas distintas, seis curas distintas, seis lugares distintos. Todos con una
sola persona hablando por toma, dos personajes en cuadro desde la toma 1 y el después en el mismo encuadre.
