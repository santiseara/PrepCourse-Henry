# Quiz funnel

> Unas 16 preguntas antes de la oferta. Convierte al 25–30% de quien termina y tolera un CPC de hasta 1 USD. Se arma con InLead y muestra analítica pregunta por pregunta. (fuente: RAW/2026-10-10-wiki-previa/quiz-funnel.md)

Alternativa a la página de ventas directa: antes de ver la oferta, el visitante pasa por **~16 preguntas**. Quien llega al final llega **muy calificado**.

## Los números que lo justifican

| Métrica | Valor |
|---|---|
| Conversión de quien completa el quiz | **25–30%** |
| CPC tolerable | Hasta **1 USD** |

Ese CPC de 1 USD es la clave, y contrasta con el resto del sistema: en un funnel normal, 1 USD de CPC es descarte inmediato porque exigiría un 7% de conversión ([[metricas-y-kpis]]). Aquí es viable **porque la conversión del tramo final es 10 veces mayor**.

Es, en la práctica, otra forma de resolver la misma ecuación de siempre: costo por visita vs. revenue por visita. Si no puedes bajar el costo, subes brutalmente la conversión.

## Estructura

```
Anuncio → Quiz (~16 preguntas) → Oferta + testimonios
                                       ↓
                        Página de ventas (con mini VSL) → Checkout
```

Al final del quiz se presenta oferta y testimonios, y se redirige a una página de ventas externa. Esa página puede ser una landing normal; en el ejemplo lleva un **mini VSL**.

## Plataforma

**InLead**. Se construye por bloques, «como WordPress». También se puede hacer con código HTML.

### Configuración técnica

En *Configuración → Píxeles y scripts*:

| Dónde | Qué |
|---|---|
| **Head** | Script del cloaker ([[funnel-hacking]]) |
| **Body** | Capturador de UTMs de UTMify ([[tracking-y-atribucion]]) |
| — | ID del pixel de Meta |

Y un **subdominio**, igual que con Magic Patterns.

## La analítica etapa por etapa

Es la ventaja operativa del formato: se ve **dónde se fugan los leads**, paso a paso.

> Etapa 1: 100% · Etapa 2: 95% · 92% · 88% …

Con esos números se **eliminan o añaden secciones**. Es un nivel de diagnóstico que una landing plana no da: en vez de saber que el comprate es bajo, sabes en qué pregunta concreta se cae la gente.

## Todos los formatos funcionan

Contra la tentación de buscar el formato «correcto». Casos reales de alumnos, todos al mismo tiempo:

| Formato | Resultado |
|---|---|
| **Quiz sin VSL** | ~1.000 USD de profit por día |
| TCL, ticket 27 | escalando |
| TCL, ticket 19 | 25.000 USD de profit |
| Quiz + VSL | escalando |

> «Todo anda, hermano. O sea, **es lanzar**.»

El formato no es la variable que decide. Ver [[pagina-de-ventas]] y [[validacion-de-oferta]].

## De dónde salen los quiz

La misma lógica que el resto: **modelar quiz de Brasil**, acortarlos y mejorarlos. Se estudian en la Biblioteca de Anuncios. Ver [[funnel-hacking]].

## Nota sobre escalado (de la misma sesión)

Cómo se escalaba en ese momento:

- **Todo aislada**: pre-testeo → campaña aislada
- Subir **+50% cada 2 horas** si mete venta; **duplicar** si el ROAS viene bueno
- Una **BidCap CBO** con el bid **en el precio del break-even** y 3 anuncios por conjunto

Con una advertencia importante:

> «Si no tenés backend, no le pongas el precio [como bid], porque te la va a consumir.»

Ver [[escalado-en-meta-ads]] · [[aumento-de-aov]].

## Complementos prácticos

- **Compras ÷ landing page views ≈ 5%** en quiz funnels, contado sobre todos los que entran al quiz. El 25–30% se refiere a quien llega a la última página contra la primera.

Relacionado: [[pagina-de-ventas]] · [[metricas-y-kpis]] · [[tracking-y-atribucion]] · [[funnel-hacking]] · [[quizzes-reglas-de-armado]] (cómo armarlos en HTML y las correcciones de Santiago)

## Conexiones con tu operación actual
- **Es tu funnel estándar de la etapa fitness** ([[landings-funnels-y-upsells]]). CTAs como "test gratis en 1 minuto" o "cuántos kilos podés bajar según tu edad" vienen de acá ([[guiones-y-anuncios]]).
- **Idea para [[scented-stones]] en inglés:** el CPC en Tier 1 es alto y el quiz tolera hasta 1 USD. Un quiz tipo "How much could you make from your kitchen table?" encaja con el ángulo de ingreso extra. Es un test, no un cambio.
- **"Todo anda, es lanzar":** el formato no decide. Piedras va directo a la landing y funciona, así que no hace falta cambiarlo.
- El script de cloaker en el head tiene riesgo de cuenta ([[funnel-hacking]]).

## Fuentes
- RAW/2026-10-10-wiki-previa/quiz-funnel.md (página de la wiki previa, actualizada el 2026-08-10)
- Fuentes originales citadas (todavía no están en este cerebro): RAW/formacion/lecciones/quiz-funnel.md, RAW/formacion/lecciones/creando-una-web-con-magic-patterns.md

## Banco de embudos quiz cazados (03/12/2026)

Caza pedida por Santiago: solo embudos quiz, 30+ ads activos, AR/BR/LATAM, nichos peso + ingresos extra + espiritualidad. Las 7 que pasaron, con su mecánica, están en `OUTPUTS/2026-12-03-caza-quiz-funnels-siete-ofertas.md`. Referencia de estilo del socio: `circuloastral.online`, `retratosdelalma.app`, `vuelvetuex.com`, `metodo-calistenia-asiatica.online`, `julifitness.lat`, `test.caminata-oriental.com`, `planmetodo217.com`, `taichi-yoga-en-silla.profeloretorti.com`.

**Lo que tienen en común las 7 primeras pantallas** (el patrón a copiar, ver [[quizzes-reglas-de-armado]]):

1. **Una sola pregunta por pantalla, sin header ni menú.** Ninguna tiene logo navegable ni nada clicable que no sea una respuesta.
2. **El paso 1 no pide datos, pide un clic:** tu signo (12 botones), tu edad en 4 rangos, una carta de tarot entre 10, o un Sí/No. Los datos personales (nombre, fecha de nacimiento) vienen recién cuando ya está metido.
3. **Contador de avance explícito:** "Passo 1 de 8" o barra de progreso en 6 %.
4. **Promesa de duración en la primera línea:** 30 segundos, 1 minuto, "2 breves preguntas".
5. **Escasez aplicada al quiz, no al producto:** *"solo un test gratuito por persona"*, *"oportunidad disponible apenas hoy <fecha de hoy>"*. Es la variante que no habíamos usado.
6. **Prueba social con número raro:** "más de 50.638 personas ya descubrieron su ángel", "98 % de satisfacción".
7. **Sello de privacidad debajo del quiz:** "tus respuestas son 100 % anónimas", "protegidas con encriptación avanzada". Reemplaza la confianza que daría una cara.

**Dónde vive el embudo quiz y dónde no:** espiritualidad lo usa casi exclusivamente (ángel de la guarda, numerología, tarot, alma gemela); bajar de peso lo usa con la fórmula *mecanismo exótico + "seleccioná tu edad"*; en ingresos extra está casi vacío y la única variante que funciona es el **quiz de selección** ("¿calificás para el acceso gratuito?"), que no promete plata sino admisión.


## Banco de embudos quiz del mercado inglés (04/12/2026)

Caza solo en inglés (US, GB, AU, CA): `OUTPUTS/2026-12-04-caza-quiz-mercado-ingles.md`. **El embudo quiz en inglés no es el del PDF low ticket** (el imprimible va directo a la tienda); es el del **test psicométrico digital**: CI, personalidad, TDAH, autismo, BPD, narcisismo → informe + suscripción, con trial de US$1 por 7 días y ~US$30 cada 28 días.

Las 9 que pasaron: `myiq.com` (~2.100), `blossomup.co` (~2.000, con versión en francés), `thepsychology.online` (~1.000, ocho fanpages con nombres falsos), `mindprofile.co` + `64personality.com` + `personalityhub.ai` (~880, quiz de 100 preguntas), `iqnio.com` (~470), `quiz.soulmi.app` (~310), `lineageandheritage.com` (~260, el escudo del apellido), `brainsmate.com` (~220, página de 87 seguidores), `newquiz.iqverse.university` (~140).

**Mecánicas de primera pantalla nuevas, para copiar:**
- **El acertijo como paso 1** (IQVerse): la portada ya es el ejercicio ("Can you see the right number?" con 12 botones de números). No hay promesa antes.
- **Sexo como paso 1** (BrainsMate, Soulmi): Male / Female (/ Non-binary), más barato de responder que la edad.
- **La edad en 5 rangos con la duración arriba** (Sculpiflex, HerBodhi): *"Quiz duration: 1 Minute — How old are you?"* con Under 30 / 30-39 / 40-49 / 50-59 / Over 60.
- **El contra-gancho de resultado** (Sculpiflex): *"9 out of 10 people don't expect what they see on the final screen"*.
- **"No hace falta iniciar sesión"** (MindProfile) como sello de fricción cero, en el lugar donde LATAM pone "tus respuestas son anónimas".

En **peso** el quiz inglés es siempre suplemento, aparato o app; en **ingresos extra** el quiz no existe (0 resultados). Ver [[caza-de-ofertas]].

**El filtro (05/12/2026):** de esas 9 sólo 3 pasan, y la más grande no es la mejor. `OUTPUTS/2026-12-05-filtro-las-3-que-pasan-quiz-ingles.md`.
- **BlossomUp** pasa por antigüedad (7 meses) y porque **ya está traducida al francés**: es la única prueba de que el molde psicométrico viaja entre idiomas. Es el mapa de qué vertical abrir, no la oferta a copiar (es suscripción).
- **Lineage & Heritage** es la única de las 9 **lanzable tal cual**: infoproducto digital confirmado (*"Your personalized report is ready in minutes"*, cero menciones de envío en el HTML de la Biblioteca), 4 meses con **una sola fanpage** de 2.570 seguidores (el ángulo no quema cuentas), escalera de tres productos ya diseñada (`/coat-of-arms/`, `/family-legacy/`, `/the-heritage-volume/`), entregable de costo cero (los escudos y los registros parroquiales son dominio público) y **no existe en español ni portugués**.
- **myIQ** se queda sólo como vara: precio verificado (US$1 / 7 días → US$29,99 / 28 días), quiz de 40 preguntas y **versión en español ya corriendo** — la única prueba directa de que el test psicométrico funciona en hispano.
- **Soulmi queda afuera** aunque parezca el nicho de la casa: es el `soulmate sketch` de LATAM corriendo en inglés, o sea el arbitraje ya hecho al revés, y del lado hispano está quemado.
- La regla de filtrado quedó en [[caza-de-ofertas]] (registro XVI): la suscripción se descarta como molde por más grande que sea, y menos de 6 semanas no prueba nada aunque haya 880 anuncios.

## Banco de embudos quiz de LATAM español — segunda tanda (05/12/2026)

Seis nuevos, ninguno de la caza del 04/12: `OUTPUTS/2026-12-05-caza-quiz-latam-seis-nuevos.md`.

**⭐ La huella de quiz en español es `test de 1 minuto` (1.516 anuncios).** Validación de que es la correcta: el mismo barrido devolvió [[gel-de-arroz-violeta]] y [[monjaro-violeta]] (nuestras) y `planmetodo217` y `metodo-calistenia-asiatica` (las referencias del socio). Medidas hoy: `haz el test` 6.850 (ruidosa, mexicana), `test gratuito` 4.504 (ruidosa), `en menos de 1 minuto` 2.427, **`test de 1 minuto` 1.516**, `hacé el test` 279 (voseo, limpia), `descubrí tu` 171, `selecciona tu edad` 163, `test personalizado` 75, `responde estas preguntas` 65, `según tu edad` 12. Y dos que en español **no existen**: `un test gratuito por persona` = 0 y `100% anónimas` = 0 — son de Brasil y no se tradujeron.

**Con volumen:** `piernas-livianas-ar.impultienda.ar` (431), `start-ar.calmandbody.com` (236, *Reseteo del Nervio Vago 28*), `entrealmas.online` (153, tarot). **Chicas pero quiz real y nicho nuevo:** `pancitasana.digitalheartpro.com` (26, desparasitación infantil), `verbaliapp.online` (18, carisma), `quiz.ayunosconsciente.com` (9, ayuno).

**Mecánicas de primera pantalla nuevas, para copiar:**
- **⭐ La segmentación como paso 1, declarando que ramifica** (Piernas Livianas): *"¿Qué te describe mejor hoy? **Esto define todas las pantallas que siguen**"*, con 6 opciones y un subtítulo explicativo en cada una (*"Trabajo muchas horas parada / Comercio, salud, casa, turnos"*). Es lo contrario de "elegí tu edad": sube el valor percibido del primer clic en vez de pedir un dato.
- **El disclaimer legal pegado al primer clic** (Calm&Body): *"Al elegir tu edad aceptás los términos y la política de privacidad"*, debajo de los botones de edad. El consentimiento entra como parte de la pregunta y no interrumpe después.
- **El contador de pasos con el precio ya a la vista** (Entre Almas): *1/17* y US$ 59.96 tachado → US$ 14.99 **en la misma pantalla del quiz**. Y **downsell de abandono**, el único de las dos cazas: *"¡Esperá! Tenemos un regalo para vos…"*.
- **El quiz sobre un tercero** (Pancita Sana): *"Seleccioná la edad de tu hijo/a"*. La madre responde por el hijo, no por sí misma. No lo hace nadie del banco.
- **El countdown de descuento arrancando en la pantalla 1 del quiz** (Ayuno Consciente): *"EL DESCUENTO EXPIRA EN 05:00"* antes de la primera pregunta. La escasez empieza antes de la oferta.
- **Prueba social de país en el encabezado** (Verbalia *"+100.000 argentinos entrenando"*, Piernas Livianas *"+2.000 argentinas ya hicieron el test · +140 ya empezaron su plan"*): dos números, uno del test y uno de la compra.

**Lo que NO es quiz aunque lo diga el anuncio:** la fábrica **Sporty** (`sporty-en-casa` 248, `sporty-embarazo` 96, `sporty-mama` 92, todas Impultienda, $19.990 pago único) usa *"test de 1 minuto"* en el texto del ad y manda a **landing directa**. Vale como molde de fábrica (un dominio por público), no de quiz. Ver [[caza-de-ofertas]].

## Relacionado
[[caza-de-ofertas]] · [[quizzes-reglas-de-armado]] · [[circulo-astral]]
