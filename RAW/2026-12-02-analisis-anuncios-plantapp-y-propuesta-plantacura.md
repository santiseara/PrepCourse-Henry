# PlantApp — análisis completo de anuncios y propuesta de landing

Fecha: 2026-12-02 · 9 creativos distintos medidos cuadro a cuadro y transcritos.

---

## Nota de método

De los 11 links que me pasaste, **9 son creativos distintos**. Dos eran
duplicados y lo comprobé por hash del archivo, no por el ID:

| Link que pasaste | Resolvió a | Qué pasó |
|---|---|---|
| `1194004020252465` | `1565129733340206` | la biblioteca redirige al ID principal del grupo |
| `4511984102464555` | `1075399878855605` | ídem |
| `1908340433450625` | `1766980418433963` | **mismo video que el ad03** (hash idéntico) |
| `1105738329088271` | `2229544604580130` | **mismo video que el ad02** (hash idéntico) |

Así que no bajé los mismos muchas veces: bajé 11, encontré 2 repetidos y
los borré. Quedan 9.

**Cómo se midió:** 1 cuadro por segundo de cada video (432 cuadros en
total, en `frames/`), hojas de contacto numeradas en `montajes/`,
transcripción local con `transcribir` (faster-whisper large-v3) en
`transcripciones/`, y medición de audio con `ebur128` para distinguir
voz de música.

**Ojo con las transcripciones:** donde aparece «¡Suscríbete!» o
«¡Gracias por ver el video!» **no hay voz** — es la alucinación típica
de Whisper sobre música sola. Esos tramos los verifiqué con el medidor
de audio y con los cuadros.

---

# PARTE 1 · LA OFERTA, DE UN VISTAZO

| Qué | Dato |
|---|---|
| Producto | **PlantApp** — app de identificación y diagnóstico de plantas |
| Desarrollador | ScaleUp (`com.scaleup.plantid`) |
| Anunciante en Meta | **«Lucía Fernández - Amante de las Plantas»** (página id `1519865391202762`) |
| Destino del anuncio | **directo a Google Play / App Store.** No hay landing, no hay checkout |
| Texto principal (idéntico en los 9) | 🌿 Con PlantApp podrás entender mejor a tus plantas y cuidarlas con facilidad. |
| Titular del anuncio (idéntico en los 9) | 🌵 **Obtén tu Guía de Cuidado de Plantas Gratis** |
| Botón | Download |
| Formato | **100% video vertical 9:16**, sin un solo estático |
| Duración | 45 – 57 s (promedio 49,5 s) |
| Ficha de la app | 4,2★ · 552 mil opiniones · **10 M+ descargas** |

## El arsenal, medido por ID único

Contado como manda la regla —IDs únicos de biblioteca con el scroll
agotado, no menciones de texto:

- **46 IDs únicos** visibles en la página, con Argentina seleccionada.
- El contador propio de Meta dice **~77 resultados en Argentina** y
  **~120 en todos los países**. La diferencia sale de las tarjetas que
  dicen «5 anuncios usan este contenido y texto»: Meta cuenta las copias,
  la tarjeta muestra una.
- Fechas: los más viejos del lote arrancaron el **20 de noviembre**, los
  más nuevos el **30 de noviembre**. **Es una oferta de dos semanas en
  plena escalada**, no una que lleva años.

Los dos números son honestos y los dos pasan tu filtro de 40.

---

# PARTE 2 · LOS NUEVE CREATIVOS, UNO POR UNO

> Entre paréntesis, el segundo de cada cosa. El guion es la transcripción
> literal; lo que va **en negrita** es texto en pantalla, no hablado.

## ad01 — «Abuela, eso está mal» · ESCENAS CON IA · 48 s

Abuela regando con un balde un limonero amarillo; llega la nieta.

```
(0)  Abuela, espera, ¿qué haces?
(2)  Hace mucho calor, necesita refrescarse
(4)  No, abuela, eso está mal
(5)  ¿Ahora tú me vas a enseñar?
(7)  Confía en mí, mira, es PlantApp
(9)  ¿Y qué hace?
(10) Le tomas una foto y te dice qué necesita
(13) ¿Y qué tiene?
(15) Mira, tiene hongos, no calor. Vamos a curarlo
(18) Bueno, vamos
(20) Mira, abuela, te lo dije
(25) Vamos a escanear mis otras plantas
```

- (13-16) grabación de pantalla real de la app: **Limonero · ENFERMEDAD
  DETECTADA · Infección por hongos · síntomas detectados en las hojas ·
  TRATAMIENTO DISPONIBLE: Agua con ajo**
- (20-21) las dos preparando el agua con ajo en la cocina
- (23) rótulo **¡UN MES DESPUÉS!** + destello + limonero sano con frutos
- (28-47) **bloque de demo mudo** (ver Parte 4) + cierre animado

## ad02 — EL MISMO GUION, CON GENTE REAL · 47 s

Esto es lo más importante de todo el lote: **ad01 y ad02 tienen el guion
palabra por palabra idéntico**, misma duración, mismos rótulos, mismo
bloque final. Uno está hecho con IA y el otro filmado con una abuela y
una nieta reales, en un patio real, con una buganvilla en vez de un
limonero.

**Están testeando el método de producción con la variable del guion
congelada.** Es un test limpio: si uno gana, saben que ganó la
producción, no el mensaje.

- Diagnóstico en la app: **Buganvilla · Infección por hongos ·
  Agua con ajo**
- (19-20) b-roll real: pelan ajo, lo echan en una jarra de agua
- (23) **¡UN MES DESPUÉS!** → buganvilla explotada de flores fucsia

## ad03 — «El vecino Fernández» · GENTE REAL · 52 s

El único con **dos vecinos** en lugar de familia, y el único con guion largo
(111 palabras, 143 ppm).

```
(1)  Oye, ¿me echas una mano con esto?
(3)  Uy, ¿qué estás haciendo con esa planta?
(6)  Ya estoy harta de que se me mueran las plantas. Creo que esta necesita más sol.
(10) Espera, espera. ¿Estás adivinando?
(13) No sé. Ya intenté de todo.
(15) No, no. A mí también se me morían todas las plantas.
     Hasta que descubrí PlantApp. Ahora están todas hermosas.
(21) Espera, ¿qué es PlantApp?
(22) Mira, te enseño rapidito.
(25) Solo abre la aplicación y toma una foto de tu planta.
(28) PlantApp identifica qué planta es y qué necesita.
     ¿Ves? No necesita más sol, le faltan nutrientes.
(34) Muchísimas gracias.
(41) ¿Ves? Te lo dije.
(43) Gracias Fernández. Ahora escaneo todas mis plantas con PlantApp.
```

- Diagnóstico: **Monstera · Deficiencia de nutrientes · detectada en
  3 hojas · TRATAMIENTO: Plátano**
- (35-36) b-roll: pican cáscara de plátano en una tabla
- (38) riegan + destello dorado → (39) **¡UN MES DESPUÉS!** monstera sana
- **No lleva el bloque de demo mudo.** Termina con la escena y el cierre.
- Subtítulos distintos: MAYÚSCULAS con la palabra clave resaltada en
  amarillo o rojo. Es otro editor.

## ad04 — «Deja de adivinar» · GENTE REAL · 54 s

El único que **arranca con una lista de consejos equivocados**, dichos a
cámara por un hombre de cara muy expresiva, uno por plano:

```
(0)  Le falta calcio → cáscara de huevo
     Exceso de agua → un poco de canela
     Hojas muertas → ¡córtalas!
(9)  ¡No hagas eso! ¡La estás ahogando!   ← aparece ella, con una X roja encima
(12) Ven, ven, mira, solo abre PlantApp
(15) Tómale una foto a tu planta, así de fácil
(19) En segundos te dice qué planta es, qué le pasa y cómo tratarla
(24) Solo sigue el tratamiento, deja de adivinar
(26) ¡Mira los resultados! ¡No te vas a arrepentir!
(30) Confía en mí, descárgala ya y compruébalo tú mismo
```

- Diagnóstico: **Zamioculca · Deficiencia de nutrientes · Cáscara de plátano**
- Rótulo de tiempo distinto: **4 SEMANAS DESPUÉS** (no «un mes»)
- Cierra con el teléfono en la mano frente a la planta sana: prueba física.

## ad05 — «Correcto / Incorrecto» · B-ROLL CON IA, SIN UNA SOLA PALABRA · 57 s

**Cero voz.** Solo música y texto. El más largo del lote y el más distinto
de todos. Tres casos encadenados con la misma gramática:

1. **Maleza** (flecha amarilla señalándola) → manguerazo en blanco y negro
   con sello **Incorrecto** → escaneo → **Césped · CURA: Cal en polvo** →
   lo aplica → césped perfecto con destellos
2. **Pata de gallina** (la maleza del cordón) → arrancarla a mano,
   B&N, **Incorrecto** → escaneo → **CURA: Agua hirviendo** → pava →
   vereda limpia
3. **Crotón seco** → regarlo, B&N, **Incorrecto** → escaneo →
   **Crotón · CURA: Agua de ajo** → arbusto revivido y colorido

- La ficha de resultado acá es **azul con la palabra CURA en vertical**,
  no la tarjeta verde del resto. Tienen dos maquetas de interfaz.
- El recurso visual que carga todo el peso: **blanco y negro + sello rojo
  «Incorrecto»** sobre lo que la gente hace mal.

## ad06 — «La cura explicada» · B-ROLL REAL, SIN VOZ · 52 s

Tampoco tiene voz. Lo que lo hace valioso es otra cosa: **es el único que
explica POR QUÉ funciona el remedio**, con una cajita blanca de texto
debajo de la escena.

1. Monstera decaída → el tipo la riega con manguera → **INCORRECTO** →
   escaneo → **Monstera · CURA: Agua de cáscara de plátano** → la aplica
   > «El agua de cáscara de plátano enriquece el suelo y nutre las
   > raíces de la Monstera.»
2. Planta de jade → regada con regadera → **INCORRECTO** → escaneo →
   **Planta de jade · CURA: Yema de huevo** → parte un huevo en la maceta
   > «La yema de huevo puede aportar nutrientes al suelo de la planta de jade.»
3. Final: la jade **florecida** (florcitas rosadas)

Esa cajita explicativa es la pieza más replicable del lote entero: convierte
un truco en un mecanismo.

## ad07 — «Tu cactus de Navidad» · VOZ EN OFF SOBRE B-ROLL REAL · 45 s

El único con **voz en off narrada** (192 palabras por minuto, el más
rápido del lote) y el único con **ángulo estacional**.

```
(0)  ¿Ya intentaste de todo pero tu cactus de Navidad todavía no florece?
(4)  Olvídate de esos trucos absurdos de Internet.
(6)  Solo abre PlantApp y toma una foto.
(8)  La app identificará tu planta, te dirá exactamente qué le pasa
     y te mostrará el tratamiento adecuado.
(14) Después, solo sigue las instrucciones.
(16) Dale a tu planta los cuidados que realmente necesita
     y mira cómo crece más sana y fuerte.
(20) ¡Así de fácil!
(21) Descarga PlantApp ahora y pruébala.
(24) Tus plantas te lo agradecerán.
```

- (0-5) sellos rojos **¡NO!** · **¡MAL!** · **¡ALTO!** sobre el truco de
  internet de meter la planta en una palangana de agua, todo en B&N
- Diagnóstico: **Cactus de Navidad · 92% de coincidencia · Deficiencia de
  nutrientes · ramas sin flores detectadas · Agua de cáscara de plátano*
- Rótulo distinto: **\*\*Proceso de tratamiento de 3 semanas\*\***
- (21-24) el cactus **explotado de flores rojas**: el mejor «después» de
  los nueve

## ad08 — «Papá y la sierra» · ESCENAS CON IA · 45 s

El de mayor tensión: el padre está por **serruchar** la monstera.

```
(1)  Papá, espera. ¿Qué estás haciendo?
(3)  Ya no crece. Los vecinos dicen que hay que cortarla de raíz.
(7)  ¡Qué tontería! ¿Ya probaste PlantApp?
(9)  ¿PlantApp? ¿Qué es eso?
(11) Mira, te enseño rapidito.
(12) Abres la app, le tomas una foto a tu planta, la identifica,
     analiza su estado y te dice qué necesita.
(20) ¡Mira! Tiene deficiencia de nutrientes. Vamos a seguir los pasos.
(23) Bueno, vamos.
(30) Mira papá, te lo dije, mira qué grande está
(37) Tenías razón, usaré PlantApp siempre
```

- Rótulo de tiempo más largo del lote: **3 MESES DE RECUPERACIÓN**
- El remate es **la autoridad cediendo**: el padre admite que la hija
  tenía razón. Es el único con esa reversión
- **No lleva bloque de demo mudo** (igual que ad03)

## ad11 — «La planta llena de gusanos» · ESCENAS CON IA · 55 s

El de mayor carga emocional: asco + pérdida inminente.

```
(0)  ¡Dios mío! ¡Hay gusanos en mi planta! ¡Mamá!
(4)  ¿Qué pasó? ¿Qué tienes?
(5)  ¡Mira esto! ¡Está llena de gusanos! ¡Qué asco! ¡La voy a tirar a la basura!
(10) ¡Espera! ¡No la tires! Todavía podemos salvarla
(12) ¿Con todos esos gusanos? ¿Cómo?
(14) Solo abre PlantApp, déjame mostrarte
(16) Solo toma una foto y te dirá qué le pasa a tu planta y cómo solucionarlo
(21) ¿En serio? ¡Qué increíble!
(31) ¿Eso pasa cuando le haces caso a tu mamá?
(33) No mamá, le hice caso a PlantApp
```

- Diagnóstico: **Planta ZZ · Infestación de gusanos · presencia de gusanos
  en la tierra · TRATAMIENTO: Solución de aceite de neem y agua**
- Hay un **tacho de basura en cuadro** desde el segundo 9: el objeto hace
  visible la pérdida sin que nadie la nombre
- (28) **¡UN MES DESPUÉS!** planta ZZ llena de brotes nuevos
- El remate es un chiste: «No mamá, le hice caso a PlantApp»

---

# PARTE 3 · CLASIFICACIÓN POR FORMATO

Esto lo miré cuadro a cuadro y después hice zoom a 3x en las caras, que es
donde la IA se cae: piel encerada, dientes fundidos, pelo que no resuelve
en hebras, bocas raras a mitad de palabra.

| # | Producción | Voz | Duración | Detalle |
|---|---|---|---|---|
| **ad01** | **Escenas con IA** | diálogo actuado | 48 s | abuela + nieta, limonero |
| **ad02** | **Gente real** | diálogo actuado | 47 s | **mismo guion que ad01** |
| **ad03** | **Gente real** | diálogo actuado | 52 s | dos vecinos, monstera |
| **ad04** | **Gente real** | diálogo actuado | 54 s | pareja, planta ZZ |
| **ad05** | **B-roll con IA** | **sin voz** (música + texto) | 57 s | correcto/incorrecto, 3 casos |
| **ad06** | **B-roll real** | **sin voz** (música + texto) | 52 s | con cajita que explica el remedio |
| **ad07** | **B-roll real** | **voz en off** narrada | 45 s | cactus de Navidad, estacional |
| **ad08** | **Escenas con IA** | diálogo actuado | 45 s | padre + hija, la sierra |
| **ad11** | **Escenas con IA** | diálogo actuado | 55 s | madre + hija, gusanos |

**El reparto: 4 con IA, 5 con material real. Y nueve de nueve son
faceless** — nadie habla a cámara como experto, nadie se presenta, no hay
marca personal. Son escenas de vida cotidiana.

### Lo que no hay, y es notable

- **Cero avatares de HeyGen.** Ni una persona hablando a cámara explicando
  el producto. No hay «hola, soy X y te voy a contar».
- **Cero testimonios.** Nadie dice «lo compré y me funcionó».
- **Cero números de resultado.** No hay «46.000 especies» ni «95% de
  precisión» aunque la ficha de la app los tenga.
- **Cero precio y cero descuento.** Jamás se menciona plata.

---

# PARTE 4 · LA ARQUITECTURA MODULAR — lo más accionable del análisis

Medí dónde termina la última palabra hablada en cada video y lo comparé
con la duración total. El resultado no es casualidad:

| # | Duración | Última voz | **Cola sin voz** |
|---|---|---|---|
| ad01 | 48,0 s | 27,6 s | **20,4 s** |
| ad02 | 47,1 s | 26,9 s | **20,2 s** |
| ad04 | 53,5 s | 33,4 s | **20,1 s** |
| ad06 | 52,3 s | — | **20,3 s** |
| ad07 | 45,0 s | 24,9 s | **20,1 s** |
| ad11 | 55,3 s | ~35 s | **~20 s** |
| ad03 | 51,7 s | 46,7 s | 5,0 s |
| ad08 | 45,1 s | 39,4 s | 5,7 s |

**Seis de los nueve terminan con exactamente 20 segundos sin voz.** Y esos
20 segundos son siempre lo mismo:

```
┌─ MÓDULO A: la escena (25 a 33 s) ──── cambia en cada creativo
├─ MÓDULO B: demo mudo de la app (≈16 s) ──── IDÉNTICO
└─ MÓDULO C: cierre animado (≈4 s) ──── IDÉNTICO
```

**El módulo B** es siempre la misma secuencia de cinco escaneos, en el
mismo orden: Tronco de Brasil → Planta ZZ → Lirio de la paz → Lengua de
suegra → Orquídea. Lo verifiqué cuadro a cuadro en ad01, ad02, ad04,
ad06, ad07 y ad11. Está recortado distinto en cada uno (los cuadros no
alinean exactamente), pero es el mismo material.

**El módulo C** es el logo de PlantApp creciendo entre plantas dibujadas,
con las insignias de Google Play y App Store y el botón «Download Now».

**ad03 y ad08 no llevan el módulo B** — van derecho de la escena al cierre.

### Por qué esto importa para nosotros

Producen **25 a 33 segundos por creativo**, no 50. El resto se pega.
Significa que una tanda de tres creativos nuevos son tres escenas de
media hora de edición cada una, no tres videos completos. Es exactamente
la lógica de variación modular de [[guiones-de-video-ads]], pero aplicada
al 40% final del video en vez de a los hooks.

---

# PARTE 5 · LOS DOLORES QUE TOCAN

Los saqué de lo que **dicen los personajes**, no de lo que promete la app.
Ordenados por cuántas veces aparecen.

### 1. «Se me mueren todas las plantas» — el dolor madre (ad03, ad04)

> «Ya estoy harta de que se me mueran las plantas.» (ad03, s6)

No es un dolor de jardinería. Es **sentirse inútil con algo que debería
ser fácil.** Todo el mundo conoce a alguien que «tiene buena mano» y eso
convierte el fracaso en un defecto de carácter.

### 2. «Estoy adivinando» — la frase exacta que hay que robar (ad03, ad04)

> «Espera, espera. ¿Estás **adivinando**?» (ad03, s10)
> «Solo sigue el tratamiento, **deja de adivinar**.» (ad04, s24)

Este es el mejor dolor del lote y el que yo pondría arriba de todo en la
landing. Nombra algo que la persona hace y nunca se dijo a sí misma.
No le dice «sos malo con las plantas»; le dice «estás tirando a ver qué
pasa», que es verdad y no ofende.

### 3. «Ya intenté de todo y nada funciona» (ad03, ad07)

> «No sé. **Ya intenté de todo.**» (ad03, s13)
> «¿Ya intentaste de todo pero tu cactus todavía no florece?» (ad07, s0)

Es el dolor del **nivel 3 de conciencia**: ya probó soluciones, ya falló,
ya desconfía. Por eso ad07 arranca justo ahí y por eso le sigue con
«olvídate de esos trucos absurdos de internet».

### 4. Los consejos contradictorios de todo el mundo (ad01, ad04, ad08)

- la abuela: «hace mucho calor, necesita refrescarse» (ad01)
- él: «le falta calcio… exceso de agua… córtalas» (ad04)
- el padre: «**los vecinos dicen** que hay que cortarla de raíz» (ad08)

Tres creativos distintos construyen el conflicto igual: **alguien de
confianza da un consejo seguro y equivocado.** El enemigo no es la planta
ni la enfermedad: es el consejo de la suegra, del vecino, del video de
internet. Ese enemigo es gratis de atacar y no se ofende nadie.

### 5. Estar a punto de tirar o destruir la planta (ad08, ad11)

> «La voy a tirar a la basura» (ad11) · la sierra en la mano (ad08)

Es el dolor llevado al momento de la pérdida. Y hay una capa de más:
**la planta tiene valor afectivo.** Nadie serrucha una monstera por
plata; la serrucha porque se rindió con algo que quería que viviera.

### 6. El asco (ad11, único)

Gusanos en la tierra. Es el único dolor **físico e inmediato** del lote y
probablemente el de mejor retención en los primeros 3 segundos: un grito
y un primer plano de bichos.

## Los dolores que NO tocan, y que son nuestros

Ninguno de los nueve menciona:

- **La plata que ya gastaste** en plantas que se murieron. En Argentina una
  planta decente son varios miles de pesos y la gente las compra de a una.
- **La vergüenza del regalo muerto:** te regalaron una planta, se murió, y
  ahora tenés que esquivar el tema. La ficha de la app lo nombra textual
  («te regalan una planta hermosa por tu cumpleaños…») y los anuncios no.
- **El tiempo:** nadie dice que una planta enferma te tiene googleando
  media hora para terminar más confundido.
- **El miedo a mover la planta:** cambiarla de lugar, trasplantarla,
  podarla. La gente se paraliza porque cree que va a empeorarla.

---

# PARTE 6 · LOS BENEFICIOS QUE TOCAN

| Beneficio | Cómo lo dicen | Dónde |
|---|---|---|
| **Saber qué planta es** | «identifica qué planta es» | ad03, ad04, ad08 |
| **Saber qué le pasa** | «te dice exactamente qué le pasa» | ad04, ad07, ad08, ad11 |
| **Saber qué hacer** | «y cómo tratarla» / «y cómo solucionarlo» | ad04, ad07, ad11 |
| **Velocidad** | «**en segundos** te dice» · «te enseño **rapidito**» | ad04, ad03, ad08 |
| **Facilidad** | «solo tomas una foto» · «**así de fácil**» | los 9 |
| **Certeza** | «deja de adivinar» | ad04 |
| **La planta revive** | el rótulo + el destello + la planta sana | los 9 |

### La cadena de tres eslabones

Fijate que el beneficio nunca es uno solo, siempre son **tres en fila** y
siempre en el mismo orden:

> **qué planta es → qué le pasa → qué hacer**

Está dicho casi textual en ad04 («en segundos te dice qué planta es, qué
le pasa y cómo tratarla»), en ad07 («identificará tu planta, te dirá qué
le pasa y te mostrará el tratamiento») y en ad08 («la identifica, analiza
su estado y te dice qué necesita»).

**Esa cadena es la estructura de la landing.** Tres pasos, tres bloques,
tres iconos. No hay que inventarla, ya está validada en tres creativos.

### El beneficio real está en el cuarto eslabón, y ellos lo muestran sin decirlo

Lo que de verdad vende no es el diagnóstico: **es que el tratamiento es
algo que ya tenés en la cocina.** Ajo, canela, cáscara de banana, agua de
arroz, cáscara de huevo, yema de huevo, agua hirviendo. Cero plata, cero
vivero, cero producto químico.

Eso aparece en los nueve videos y **no está dicho en una sola línea de
copy**. Es el hueco más grande que les encontré.

---

# PARTE 7 · CÓMO PRESENTAN LA OFERTA

## No la presentan. Capturan.

No hay oferta, no hay precio, no hay bonos, no hay garantía, no hay
urgencia. El anuncio hace **una sola cosa**: llevar a la tienda de apps.

Y el titular no promete la app, promete otra cosa:

> 🌵 **Obtén tu Guía de Cuidado de Plantas Gratis**

Es el único texto de oferta que existe en todo el embudo, y es un **lead
magnet gratuito**. La palabra «gratis» hace todo el trabajo de bajar la
fricción, y el botón dice «Download», que en la cabeza del que lee puede
ser «descargar la guía» tanto como «descargar la app».

## Las tres objeciones que derriban, siempre en este orden

1. **«Esto no es para mí / no tengo mano»** → lo derriba el personaje:
   la que no sabe nada es la protagonista y le funciona igual.
2. **«Es complicado»** → «solo tomas una foto», «así de fácil»,
   «te enseño rapidito». Tres palabras distintas para lo mismo.
3. **«No va a funcionar»** → el rótulo de tiempo + el destello + la
   planta sana. **No lo argumentan, lo muestran.**

## El elemento de prueba que usan los nueve

El **antes y después con rótulo de tiempo**, y nótese que **el tiempo
cambia según el caso**: «¡UN MES DESPUÉS!», «4 SEMANAS DESPUÉS»,
«3 MESES DE RECUPERACIÓN», «\*\*Proceso de tratamiento de 3 semanas\*\*».

No prometen que es instantáneo. **Prometen un plazo creíble**, y eso es
más fuerte que decir «en 7 días». Hay que copiarlo tal cual.

---

# PARTE 8 · LA GRIETA

> La pregunta que define todo el modelado: **¿qué promete el anuncio que
> el producto no entrega?**

El anuncio dice **«Guía de Cuidado de Plantas Gratis»**. La app es
freemium con paywall temprano. De las opiniones de Google Play, esta es
la segunda más votada de toda la ficha (37 personas la marcaron útil):

> «te dice que tienes 3 días de prueba, pero apenas sacas 3 fotos y ya
> te manda a pagar la suscripción.» — Ignacio, 23 nov 2026

Y la respuesta oficial del desarrollador, el mismo día, **admite el
problema**:

> «We're sorry the trial limit and subscription prompt felt misleading,
> especially after only three plant photos.»

### La grieta, en una línea

**Te prometen una guía gratis, te cobran una suscripción después de
tres fotos.**

Eso nos da tres palancas, y las tres son de oferta, no de creativo:

| Palanca | Qué decimos |
|---|---|
| **Pago único** | se paga una vez y es tuyo, no hay suscripción que se renueve |
| **Sin límite de consultas** | no hay «tres fotos y pagá» |
| **Funciona sin internet** | la guía la tenés aunque te quedes sin datos |

La tercera es la que ellos **estructuralmente no pueden igualar**: su
producto es una IA que corre en un servidor y tiene costo por consulta.
Nosotros no peleamos puja ahí: peleamos en un terreno al que no pueden
entrar sin rehacer su negocio.

> **Precio de referencia (sin verificar):** en la ficha de App Store de
> México figuran suscripciones anuales de 499 y 599 pesos mexicanos
> (≈ 25-30 USD/año) además de semanales y de por vida. No pude confirmar
> el precio vigente en Argentina y lo dejo marcado como dato flojo.
> Lo que sí está verificado es que **hay paywall y que es por suscripción**.

---

# PARTE 9 · EL MECANISMO COMPLETO — los 15 remedios que ya nos regalaron

Esto es, literalmente, el índice de nuestro producto. Lo saqué de las
fichas de resultado que aparecen en pantalla en los nueve videos:

| Planta | Diagnóstico | Tratamiento |
|---|---|---|
| Limonero | Infección por hongos (hojas) | **Agua con ajo** |
| Buganvilla | Infección por hongos (ramas y hojas) | **Agua con ajo** |
| Crotón | (planta seca) | **Agua de ajo** |
| Monstera | Deficiencia de nutrientes (3 hojas) | **Agua de cáscara de plátano** |
| Zamioculca | Deficiencia de nutrientes | **Cáscara de plátano** |
| Cactus de Navidad | Deficiencia de nutrientes (sin flores) | **Agua de cáscara de plátano** |
| Planta ZZ | Infección por hongos | **Agua de ajo** |
| Planta ZZ | Infestación de gusanos (en la tierra) | **Aceite de neem + agua** |
| Tronco de Brasil | Exceso de riego | **Canela** |
| Lirio de la paz | Baja humedad | **Agua de arroz** |
| Lengua de suegra | Quemaduras solares | **Moverla a luz indirecta** |
| Orquídea | Deficiencia de nutrientes | **Cáscara de huevo en polvo** |
| Planta de jade | (falta de nutrientes) | **Yema de huevo** |
| Césped | manchas / maleza | **Cal en polvo** |
| Pata de gallina (maleza) | — | **Agua hirviendo** |

Quince pares planta-problema-remedio, con **cinco problemas recurrentes**
que son la columna vertebral de todo:

1. Deficiencia de nutrientes
2. Infección por hongos
3. Exceso de riego
4. Baja humedad
5. Plagas (gusanos) / quemaduras solares

**Cinco problemas explican el 100% de lo que muestran en nueve anuncios.**
Un producto que resuelva esos cinco con remedios de cocina cubre todo lo
que su app promete resolver, sin IA y sin suscripción.

---

# PARTE 10 · EL NOMBRE

La regla es que el nombre diga **el mecanismo nuevo**, no el producto
viejo. El mecanismo nuevo acá no es «identificar»: es **curar con lo que
ya tenés en la cocina**. Y como la página lo va a presentar con estética
de app, el nombre tiene que sonar a app: corto, de una o dos palabras,
pronunciable en todo LatAm.

### Los tres que elegiría

| Nombre | Por qué |
|---|---|
| **PlantaCura** | Suena a app, es una sola palabra, y la segunda mitad dice el mecanismo. Funciona igual en México que en Chile. **Es el que yo usaría.** |
| **Doctor Planta** | El más cálido y el que se entiende sin pensar. Habilita toda una gramática visual —diagnóstico, tratamiento, ficha clínica— que es exactamente la que ya usan sus anuncios. |
| **Cura Verde** | El más limpio de los tres y el que mejor queda escrito en un logo. Un poco más frío. |

### Otras que funcionan

- **PlantaSOS** — bueno para el ángulo de emergencia (ad08, ad11)
- **Botiquín Verde** — el mejor *descriptor* del producto, aunque como
  nombre de app queda largo. Lo usaría como subtítulo.
- **Revive** — fuerte, pero demasiado genérico para registrar nada
- **Jardín Sano** — correcto y olvidable

### Las que evitaría

- Cualquier cosa con «App» adentro — se parece al de ellos y, si lo que
  entregamos no es una app de la tienda, se convierte en un problema
  (ver abajo)
- **PlantIA / PlantaIA** — pone la IA en el centro, que es justo el
  terreno donde ellos ganan y nosotros no competimos
- Nombres en inglés — el mercado es LatAm hispanohablante

### El subtítulo que acompaña al nombre

> **PlantaCura** — Identifica, diagnostica y cura tus plantas con lo que
> ya tienes en la cocina.

Esa línea hace tres cosas a la vez: repite la cadena de tres eslabones
que ellos validaron, y agrega el cuarto —el remedio de cocina— que es
nuestro.

---

# ⚠️ PARTE 11 · LO ÚNICO QUE HAY QUE DECIDIR ANTES DE DISEÑAR NADA

Me pediste presentarlo **como app** en la página. Se puede, y queda muy
bien, pero hay una trampa que conviene ver ahora y no después del primer
reembolso.

**Si la página se lee como «descargá una app» y lo que llega al mail es
un PDF, el comprador lo nota en cinco minutos** — y ese era todo el
argumento. Es la regla de [[reglas-de-landings]]: lo que promete la
página no puede contradecir lo que entrega el producto.

Hay tres salidas, y las tres son honestas:

| Opción | Qué se entrega | Qué puede decir la página | Esfuerzo |
|---|---|---|---|
| **A · Acceso web con cara de app** ← la que recomiendo | una página web privada, con el diseño de las fichas de resultado, que se abre desde el celular y se puede «agregar a la pantalla de inicio» | «funciona en tu teléfono, sin ocupar espacio, sin descargar nada» | medio |
| **B · Guía digital con estética de app** | PDF + fichas | «guía digital», «sistema», «fichas de diagnóstico». Nunca «app» ni «descárgala de la tienda» | bajo |
| **C · App real** | una app publicada | lo que quieras | alto, y no es este proyecto |

**La A es la mejor por tres razones** y además es la que mata la grieta
de ellos de frente:

1. **Se ve como app** — mismo lenguaje visual que sus anuncios, que es
   lo que vos querés.
2. **Es más vendible que una app** — «no ocupa espacio en tu teléfono»,
   «no hay que descargar nada», «funciona en cualquier teléfono, viejo o
   nuevo» son tres objeciones que la competencia tiene y nosotros no.
3. **No miente** — es verdad que se usa desde el teléfono y es verdad
   que no se descarga nada.

Lo que **nunca** puede decir la página, en ninguna de las tres opciones:
«descargala de Google Play», «disponible en el App Store», ni mostrar las
insignias de las tiendas. Eso es lo único que no es cierto.

> **Decime cuál de las tres y armo la landing sobre esa.** Mientras tanto,
> todo lo que sigue sirve para las tres.

---

# PARTE 12 · CÓMO SE PRESENTA EN LA PÁGINA

Sencilla, como pediste: **una sola columna, nueve bloques, sin pestañas,
sin acordeones salvo las preguntas, sin nada que haya que descubrir.**
Lo que la hace ver profesional no es la cantidad de secciones, es que
**todo lo que parece interfaz de app está dibujado con el mismo molde**.

## La idea que ordena todo el diseño: la ficha de diagnóstico

Sus anuncios tienen un solo elemento gráfico y lo repiten 40 veces: una
**tarjeta blanca redondeada** con

```
🌿 Nombre de la planta                    [ 95% de coincidencia ]
─────────────────────────────────────────────────────────────────
🔴  PROBLEMA DETECTADO
    Deficiencia de nutrientes · detectada en 3 hojas
─────────────────────────────────────────────────────────────────
🟢  TRATAMIENTO DISPONIBLE
    Agua de cáscara de plátano · mejora en 2 semanas
```

**Esa tarjeta es el sistema de diseño entero.** Chip rojo para el
problema, chip verde para la solución, nombre arriba, porcentaje a la
derecha. Con ese único molde se dibujan: el hero, los dolores, los
beneficios, el índice del producto y los bonos. Cambia el contenido, no
la forma. Por eso se ve como una app y no como un folleto: **una app es
una interfaz que se repite.**

## Los nueve bloques

### 1 · Hero

- **Titular (promesa con número, como manda la estructura):**
  > **Las 5 cosas que matan tus plantas — y el remedio de cocina para
  > cada una.**
- **Subtítulo:**
  > Deja de adivinar. Identifica qué le pasa a tu planta y cúrala con
  > ajo, canela o cáscara de plátano. Sin viveros, sin químicos, sin
  > suscripciones.
- **Debajo:** un **mockup de teléfono** con la ficha de diagnóstico
  encima de una foto de monstera enferma. Es la imagen que hace que la
  página se lea como app a los dos segundos.
- **Botón:** baja a la oferta, no al checkout (regla fija de la wiki).
- **Microcopy bajo el botón:** *Acceso inmediato · Pago único · Sin
  suscripción* — las tres son la grieta de ellos.

### 2 · Dolores — «Esto es para ti si…»

Cuatro o cinco, con la frase robada arriba de todo. En formato de
checklist, no de tarjetas:

- ☐ **Estás adivinando.** Riegas más, la mueves al sol, le cortas las
  hojas secas… y pruebas a ver qué pasa.
- ☐ **Ya intentaste de todo** y nada funcionó.
- ☐ Cada persona te dice algo distinto: tu mamá, el vecino, un video de
  internet.
- ☐ Ya compraste la misma planta dos veces.
- ☐ Tienes una planta que te regalaron y la estás viendo morir.

Las dos últimas **no están en sus anuncios** y son las que más duelen en
LatAm: la plata gastada y el regalo muerto.

### 3 · Los tres pasos — la cadena que ellos validaron

Tres columnas, tres iconos, tres frases cortas. Es literalmente su copy:

| 1 · Identifica | 2 · Diagnostica | 3 · Cura |
|---|---|---|
| Busca tu planta en la guía visual | Compara los síntomas con las fichas | Aplica el remedio de cocina que corresponde |

### 4 · Presentación del producto

Acá va el mockup grande **con cara de app** y el índice real. Usando el
molde de la ficha:

- Las **15 fichas de planta** (las de la Parte 9, que ya están validadas
  por sus propios anuncios)
- Las **5 enfermedades** explicadas: qué las causa, cómo se ven, cómo se
  curan
- Los **remedios de cocina**, uno por uno, con la receta y la dosis
- El **calendario de riego** por tipo de planta (función que su app
  cobra)

Y la línea de reencuadre, arriba de todo de la sección, que es lo que
saca la oferta de la comparación por cantidad:

> **Esto no es un catálogo de plantas. Es el botiquín.**

### 5 · El antes y después

Lo que más funciona de ellos y es gratis de copiar: **par de fotos con
rótulo de plazo creíble**. Tres pares alcanzan. Y los rótulos van con el
plazo real, nunca «en 7 días»:

> *2 semanas · 4 semanas · 3 meses de recuperación*

### 6 · Oferta y precio

- **El ahorro siempre en dinero, nunca en porcentaje** (regla fija):
  «Te ahorras X» y no «60% off».
- **Pago único**, repetido tres veces en la sección. Es la grieta.
- **Contador de 10 minutos**, solo minutos y segundos.
- Precio de referencia: el ticket habitual de LatAm es **15-20 USD** y
  su suscripción anual ronda los 25-30 USD. El precio **sube, no baja**:
  no se compite por barato, se compite por tolerar más CPA.
  **Mi sugerencia: US$19,99** con conversor por IP. Decime si lo movés.

### 7 · Bonos

Cinco, uno por fricción, ninguno «más de lo mismo»:

| # | Bono | Qué fricción tapa |
|---|---|---|
| 1 | **Las 20 plantas más fáciles de LatAm** (y las 10 que no hay que comprar) | la de velocidad: resultado antes de leer nada |
| 2 | **Calendario de riego imprimible** por tipo de planta y tamaño de maceta | hecho-para-ti |
| 3 | **Guía de plagas: qué bicho es y con qué se va** | la objeción interna: «lo mío es un caso perdido» |
| 4 | **Cómo trasplantar sin matarla** — el paso a paso en fotos | la objeción externa: el miedo a tocarla |
| 5 | **Multiplicá tus plantas con esquejes** | el problema de después del éxito: ahora tiene plantas sanas y quiere más |

### 8 · Garantía y preguntas

Garantía de 30 días, mejor que la de ellos (ellos no tienen ninguna
visible). Y las preguntas van derecho a las objeciones que la app les
genera:

- ¿Hay que pagar todos los meses? → **No. Se paga una sola vez.**
- ¿Necesito internet? → No, una vez que entras lo tienes siempre.
- ¿Sirve para plantas de exterior y de interior? → Las dos.
- ¿Y si mi planta no está en la guía? → Están las 5 enfermedades, que
  son las que afectan a cualquier planta.
- ¿Me llega algo por correo? → No se envía nada físico.

### 9 · Cierre

Repetir el resumen de oferta y el botón. Y el remate retoma el dolor del
principio, no una frase publicitaria:

> Dejá de adivinar. *(neutro: «Deja de adivinar».)*

## Tres cosas de forma

- **Registro: castellano neutro**, no voseo, porque es LatAm —
  imperativos en tuteo («Identifica», «Deja», «Empieza»), `lang="es-419"`.
  Lo aviso porque las últimas cinco landings que armamos fueron
  argentinas y el voseo sale solo.
- **Paleta:** la de sus anuncios funciona y es la que el mercado ya
  asoció — verde hoja sobre crema, rojo ladrillo solo para el chip de
  problema, ámbar para los botones. No hace falta inventar otra.
- **Testimonios:** si entran, van en **carrusel que se desliza con
  puntitos**, nunca apilados, y con la foto dentro de la tarjeta arriba
  del texto.

---

# PARTE 13 · QUÉ LES COPIAMOS Y QUÉ HACEMOS MEJOR

### Lo que hay que copiarles tal cual

1. **El formato:** video vertical, 45-55 s, sin un solo estático. Si
   corren video, corremos video.
2. **La arquitectura de tres módulos.** Producir 25-30 s por creativo y
   pegarle el mismo bloque de demo y el mismo cierre. Es la mitad del
   trabajo por el mismo resultado.
3. **El conflicto con alguien de confianza.** El enemigo es el consejo de
   la abuela, el vecino o el video de internet. Nunca la persona que mira.
4. **El rótulo de plazo creíble** en vez de una promesa instantánea.
5. **La palabra «adivinando».** Es el mejor hallazgo de copy del lote.
6. **El blanco y negro con sello rojo** sobre lo que se hace mal (ad05,
   ad06, ad07). Es gratis y se entiende sin audio.
7. **La cajita que explica por qué funciona el remedio** (ad06). De todo
   el lote, es lo que más valor percibido construye por segundo.

### Lo que hay que hacer mejor

1. **Decir en voz alta que el remedio es de cocina.** Ellos lo muestran
   quince veces y no lo dicen una. Es el titular entero.
2. **Pago único contra suscripción.** Su propia ficha de Play tiene la
   queja votada 37 veces; nuestra landing la responde en el hero.
3. **Poner los dolores de plata y del regalo muerto**, que ellos no tocan.
4. **Prueba social.** Ellos no tienen ni un testimonio en nueve anuncios.
5. **Garantía.** No tienen.
6. **Y lo que no hay que hacer:** no meter avatar de HeyGen. Nueve de
   nueve son faceless y es lo que hace que estas escenas se lean como
   algo que pasó, no como una publicidad.

### El titular que sale de todo esto

> **Las 5 cosas que matan tus plantas — y el remedio de cocina para
> cada una.**

Alternativas para testear:

- *Deja de adivinar por qué se te mueren las plantas.*
- *Tu planta no necesita más sol. Necesita un diagnóstico.* ← sale textual
  de ad03
- *El ajo, la canela y la cáscara de plátano curan 5 de cada 5 problemas
  de tus plantas.*

---

# ARCHIVOS DE ESTA CARPETA

```
ANALISIS-DE-LOS-ANUNCIOS.md   este documento
videos/        los 9 creativos distintos (los 2 duplicados ya borrados)
montajes/      1 hoja de contacto por video, 1 cuadro por segundo, numerado
frames/        los 432 cuadros sueltos, por si querés mirar uno de cerca
transcripciones/  1 JSON por video con tiempos por segmento
audio/         el audio extraído (se puede borrar)
caras/         los recortes a 3x con los que clasifiqué IA contra real
```

Los videos y el audio se pueden borrar cuando quieras: todo lo que saqué
de ellos está en este documento y en `montajes/`.
