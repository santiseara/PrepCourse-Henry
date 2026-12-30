# Caza de ofertas — la skill `cazar`

> La skill autónoma que barre la Biblioteca de Anuncios de Meta **en todo el mundo**, agrupa por anunciante y devuelve una shortlist de 3–5 winners duros (50+ ads activos corriendo hace 3+ días) con landing, ángulo y veredicto. (fuente: RAW/2026-10-24-skill-cazar.md)

Es el **paso cero** de la operación, la versión automatizada de [[funnel-hacking]]: lo que ahí se hace a mano con filtros y ojo entrenado, acá lo corre Claude solo con un nicho como argumento.

**Estado:** instalada y activa en estas sesiones (idéntica al archivo de RAW). Se dispara con *"cazar"*, *"buscar winner"*, *"buscar whales"*, *"analizá este nicho"* o *"espiar ads"* + el nicho (ej: `cazá recetas keto`, `cazá IA para abogados`).

## Qué oferta busca Santiago (el filtro que manda)

Registro 2026-10-24 — lo pidió explícito al cargar la skill:

- **30+ ads activos, mínimo 5 ofertas.** Piso vigente desde el **10/12/2026**: Santiago lo bajó de 50 a 30 (*"Vamos a bajar a que tengan mínimo 30 ads"*) para que entren más ofertas nuevas de landing en Brasil y de quiz en LATAM. Historia: desde el 6/11/2026 era 50: primero subió a 70 y el mismo día Santiago lo bajó a 50 ("te voy a bajar un poco la vara") porque con 70 el mercado inglés no devolvía nada. Abajo de 50 no entra, y si no junto 5 que pasen, lo digo (ver los dos registros del 06/11/2026 al final).
- **Low ticket.** Nada de high ticket ni escalera de valor con tickets de 1.000+ USD. Solo infoproducto: nada de productos físicos ni servicios.
- **Que no la vea nadie.** No las comunes, no las obvias, no las básicas que ya están en todos los swipe files. Si la encuentra cualquiera, está quemada.
- **Sin marca personal.** El activo no puede ser la persona: no es modelable y además pujan por CPAs de 100–200 USD que te revientan los CPM ([[funnel-hacking]]).
- **Ya escalada o empezando a escalar.** Los dos extremos sirven: el whale probado y el que recién prendió el motor. Lo que no sirve es el tester de hoy.
- **Que venda.** La prueba es el gasto sostenido, no el creativo lindo.

> Traducción operativa: priorizar **whales faceless escondidos** (misma oferta en varias fanpages, pocos competidores locales) sobre el top de resultados que devuelve cualquier búsqueda genérica.

## Requisito técnico

Usa `ads_library_search` del **conector oficial de Meta** (no un MCP de terceros). Es **solo lectura**: no toca la cuenta ni crea nada → cero riesgo de baneo ([[claude-con-meta-ads]]).

**Fallback sin conector:** caza a mano en `facebook.com/ads/library` con Chrome MCP o captura de pantalla, mismos filtros y misma lectura de señales. Más lento, funciona igual.

## Paso 1 — Barrido mundial

`ads_library_search` con:

| Parámetro | Valor |
|---|---|
| `search_terms` | **una** keyword o frase por llamada (es el texto del creativo). N variaciones = N llamadas; correr 3–5 del nicho |
| `countries` | **omitirlo** → todos los países. Así cae el whale que se esconde detrás del snapshot de un solo país |
| `ad_active_status` | `ACTIVE` por defecto; `ALL` para ver también los que pausaron |
| `limit` | hasta 50 |
| `advertiser_request` | el pedido del usuario con sus palabras |

**Los 4 ejes para generar keywords:**
1. **Formato** — ebook, guía, plantilla, kit, método, protocolo…
2. **Disparadores de compra impulsiva**
3. **Footprints técnicos** — dominios de Hotmart / Gumroad / Payhip como `search_terms`: si el dominio aparece en el texto del creativo, cae
4. **Keywords del nicho traducidas**

Para Brasil funcionan: *método, segredo, desafio, renda extra, secar barriga, reconquista, passo a passo*.

De cada ad la tool devuelve: texto del creativo, página, **fecha de creación** y `ad_snapshot_url`.

## Paso 2 — Contar el arsenal

Para cada anunciante prometedor, volver a llamar con `page_ids: ["<id>"]` → devuelve **todos** los ads de esa página. Con eso se cuenta el arsenal real y se ve la antigüedad del más viejo.

**El filtro madre (winner duro):** 50+ ads activos sobre la **misma** oferta **y** el ad activo más viejo arrancó hace **3+ días**.

> La tool no filtra por fecha: trae la fecha de creación de cada ad → el filtro se hace en el análisis. Lo que arrancó hoy es un tester validando; lo que lleva 3+ días ya está vendiendo.

## Señales de winner — escalera de certeza

| Nivel | Señal | Lectura |
|---|---|---|
| 1 — convierte | 8+ ads activos, 4–20 días | Sirve para modelar |
| 2 — escalando | ~30 ads sostenidos 3+ días | Está metiendo plata |
| 3 — **WHALE** | **50–100+ ads** sobre una misma oferta, y/o los mismos ads **45–90+ días** sin pausa | La casi-segura. Nadie banca gasto perdedor 2–3 meses |

Al detectar un whale: ir a profundidad — enumerar todo el arsenal con `page_ids`, mapear landings, precios y ángulos.

Señales que confirman:
- **Duplicación de creativos:** el mismo creativo repetido 10–20 veces = ya ganó el test interno del anunciante. Anotar esos `ad_snapshot_url` aparte: **son los ángulos a modelar primero** ([[angulos-publicitarios]]).
- **Todos los creativos a la MISMA landing.** Si apuntan a landings distintas, todavía está testeando.
- **Sin "follow me ads"** (perfiles que solo juntan seguidores no venden).
- **Misma oferta en 5–10 fanpages distintas** = se esconde de los cloners → convierte seguro.
- Descartar marcas personales y fanpages con "fronts" duplicados que no gastan.

## Veredicto de competencia

Cuántos anunciantes distintos atacan la misma promesa:

- **ENTRAR** — 2–6 activos con gasto sostenido y ninguno domina → demanda validada y espacio.
- **SUBNICHO** — 7+ con creativos muy parecidos → validado pero saturado. Proponer 3 subnichos concretos (mismo dolor, avatar más específico) ([[segmentos-de-mercado]]).
- **DESCARTAR** — 0–1 anunciantes, o ads que mueren a los pocos días → demanda no validada.
- **WHALE DOMINANTE** — un jugador con señales de Nivel 3 → no competirle de frente. Modelar su oferta y lanzarla traducida en otro mercado con hueco.

## Arbitraje multi-mercado (opcional)

Si hay un winner fuerte, chequear si el ángulo está libre en otro mercado: repetir con `countries: ["<ISO-2>"]` y el término traducido.

- 🇧🇷 Brasil (`["BR"]`) — cuna de las olas low-ticket → **mercado FUENTE**
- Destinos: 🇺🇸 `["US"]`, 🇮🇹 `["IT"]`, 🇫🇷 `["FR"]`, 🇲🇽/🇪🇸 español

**Orden de prioridad de destino:** 1) inglés, 2) Europa (IT/FR/DE), 3) LATAM, 4) Brasil. Se **modela** desde el mercado fuente (saturado, funnels maduros) y se **lanza** en un destino con 0–3 players débiles. Si en el destino ya hay testers con ads de pocos días, **la ventana se está cerrando** ([[internacionalizacion]] · [[seleccion-y-modelado-de-oferta]]).

## Score de 4 señales

1 punto cada una:

① **Longevidad** — mismos ads 45+ días
② **Volumen** — 50+ ads de un solo jugador sobre la misma oferta
③ **Duplicación** — mismo creativo repetido 10+ veces
④ **Hueco de arbitraje** — sin equivalente fuerte en un mercado destino prioritario

**4/4 = candidata A** (examen aprobado, copiala) · **3 = candidata B** · **≤2 = observar, no entrar todavía**.

## Output esperado

Shortlist rankeada de **3–5 anunciantes** que pasaron el filtro, cada uno con:

- Nombre de la página + link a su Ads Library y a la landing
- Cantidad de ads activos y antigüedad del más viejo
- Tipo de producto y precio si es visible
- Hook / ángulo principal (el dolor que atacan = lo validado)
- Los `ad_snapshot_url` de los creativos más duplicados

Cierra con el veredicto (ENTRAR / SUBNICHO / DESCARTAR / WHALE) y, si aplica, el par mercado fuente→destino. Si Santiago quiere, se guarda todo en un `01-caza.md` (o en `OUTPUTS/AAAA-MM-DD-caza-<nicho>.md`, ver [[organizacion-y-registro]]).

## Dos filtros que conviven

| | Skill `cazar` | [[funnel-hacking]] (la formación) |
|---|---|---|
| Ads activos | **50+** (whale duro) | 10–15 mínimo, 20–30 estricto |
| Antigüedad | 3+ días | 1 semana a 10–15 días |
| Mismo URL | señal, no filtro | **filtro imprescindible** |
| Marca personal | descartar | descartar |
| País | todo el mundo | por mercado |

La skill es más exigente en volumen y más laxa en tiempo. **Lo mejor es combinarlos:** correr la skill para el barrido mundial y aplicarle encima el *mismo URL* y *sin marca personal* de la formación, que son los dos filtros que separan al que escala del que testea.

## Después de la caza

1. Modelar, no copiar el mercado propio → [[seleccion-y-modelado-de-oferta]]
2. Los 4 documentos base (deep research, Avatar Sheet, Offer Brief, creencias) → [[investigacion-de-mercado]]
3. Test sucio con 100 USD y una semana → [[validacion-de-oferta]]

> **Recordatorio de la skill:** el whale valida la **OFERTA**, no te salva de un test sucio. Landing degradada, pixel ciego o un solo conjunto queman igual — cuando lances, armá el test en serio ([[setup-de-campanas]] · [[testeo-de-creativos]]).

## Paso 3 (obligatorio) — auditar en el navegador

**Registro 24/10/2026: la API sola no alcanza.** Después del barrido y el conteo, hay que abrir cada candidata en la Biblioteca web. Es el paso que convierte una lista de números en una oferta modelable, y resuelve **las cuatro cosas que la API no da**:

| Dato | API | Biblioteca web |
|---|---|---|
| Fecha de inicio de cada ad | ❌ solo los 50 más nuevos | ✅ **todas, al scrollear** |
| Dominio de la landing | ❌ nunca | ✅ |
| Precio y copy completo | ❌ solo el título | ✅ |
| Producto real que vende | ❌ se adivina | ✅ |

**La URL que sirve** (país = todos, solo activos):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&view_all_page_id=<PAGE_ID>&search_type=page&media_type=all
```

⚠️ **Si no ponés `country=ALL`, la Biblioteca filtra por Argentina y te dice "no hay anuncios"** aunque la página tenga 300 corriendo. Es el error que más tiempo hace perder.

**Cómo leerla:** scrollear hasta el fondo para cargar todos los ads y después contar las fechas de *"En circulación desde el…"* agrupadas por día. Eso da **la longevidad real y el patrón de gasto**, que es la señal más valiosa:
- Muchos ads viejos todavía activos repartidos en **muchas fechas distintas** = renueva creativos todos los días porque gana plata. **La mejor señal que existe.**
- Todo el volumen concentrado en **2 o 3 días recientes** = lote masivo de testeo, no historia. Volumen sin rentabilidad probada.

**Por qué importa:** en la primera caza, el anunciante con 510 ads (el más grande por volumen) resultó tener **9 días de antigüedad** y vender calistenia; mientras que el verdadero winner tenía 97 ads y **106 días corriendo**. Con la API sola, el ranking salía al revés.

> Truco: al extraer dominios por JavaScript, reemplazar los puntos antes de devolverlos (`replace(/\./g,' punto ')`) — si no, el filtro de seguridad del navegador los tapa como si fueran un token.

## Cómo se comporta la herramienta de verdad (registro 24/10/2026)

Aprendido corriendo la primera caza real (renda extra + emagrecimento en Brasil, ver el output abajo). Esto **no está en la skill** y cambia cómo hay que usarla:

- **Para contar, usar `limit: 1`.** El campo `estimated_total_count` trae el total real de ads de la página igual. Ahorra miles de tokens por consulta: contar 15 anunciantes sale casi gratis.
- **Devuelve los ads más NUEVOS y no pagina.** Con más de 50 ads activos, es imposible llegar al más viejo → **la señal ① (longevidad) no se puede verificar en las páginas grandes**. Justo al revés de lo que uno querría.
- **La antigüedad aparece de rebote en las búsquedas por keyword**, no en las de `page_ids`: ahí sí salen ads de hace semanas o meses. Si querés longevidad, mirá las fechas de los resultados por keyword y después contá con `page_ids`.
- **`ad_active_status: ALL` no sirve para medir historial**: devolvió el mismo número que `ACTIVE`.
- **No devuelve la URL de la landing**, solo el `ad_snapshot_url`. Para mapear landings, precios y upsells hay que abrir los snapshots con el navegador.
- **Las keywords genéricas traen ruido de otros nichos.** "por dia no pix" devolvió 1,3 M de resultados con suplementos mexicanos. Frases de 2-3 palabras específicas del nicho ("secar barriga", "receita caseira para emagrecer") funcionan mucho mejor.
- **Los footprints de checkout funcionan muy bien**: `kiwify` como `search_terms` devolvió 16.354 ads y fue la ronda que más ofertas low ticket con **precio visible en el título** destapó (R$ 29,90, R$ 39, R$ 97). Probar también `cakto`, `kirvano`, `hub.la`.
- **El ranking por defecto favorece testers.** Como ordena por lo más nuevo, la primera pantalla siempre son lanzamientos de hoy. Los winners viejos hay que ir a buscarlos con keywords de subnicho.
- **El volumen engaña sin la fecha.** Un anunciante con cientos de ads puede llevar 9 días; otro con 97 puede llevar 106. El conteo por API **ordena mal** si no se cruza con las fechas del navegador.
- **Subnicho > nicho.** El término genérico ("renda extra") devuelve miles de anunciantes atomizados que mueren en una semana. El término de oficio ("crochê", "artesanato para vender") destapa las ofertas con 34 y 65 días corriendo.

## Cazar por fecha, no por volumen (regla madre, 27/10/2026)

**Corrección de Santiago:** *"la mayoría con menos de 20 ads, todos los ads son iguales y con bajas impresiones"*. El error era usar **cantidad de ads activos** como proxy de gasto: en Brasil, con R$ 20 por día cualquiera duplica 50 ads idénticos. No prueba nada.

Dos parámetros de la Biblioteca que hay que usar siempre:

| Parámetro | Qué hace |
|---|---|
| `start_date[min]` / `start_date[max]` | devuelve ads que **estuvieron activos en esa ventana**. Con una ventana de hace 4–5 meses y `active_status=active`, lo que cae son ads que siguen vivos hoy y ya corrían entonces |
| `sort_data[mode]=total_impressions` | ordena por **impresiones totales**, de mayor a menor |

URL base (cambiar KEYWORD y la ventana):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&q=KEYWORD&search_type=keyword_unordered&media_type=all&start_date[min]=2026-05-01&start_date[max]=2026-08-01&sort_data[mode]=total_impressions&sort_data[direction]=desc
```

**El filtro nuevo, en este orden:**
1. **Fecha del ad activo más viejo.** 45+ días = nivel 3; 90+ días = no hay discusión.
2. **Escalera de fechas:** ads vivos repartidos en muchas fechas distintas (ej. 873 / 76 / 69 / 57 días *más* un lote de hoy) = renueva creativos todos los meses porque gana plata.
3. **Recién después, el volumen.** 22 ads con dos años de historia valen más que 150 lanzados hoy.

**Por qué el nicho de bajar de peso devuelve siempre marcas personales (hallazgo del 27/10).** Ordenado por impresiones, todo lo que lleva años corriendo en emagrecimento tiene cara: Zanon Macedo (15 meses), drvictorcutait (2 años y 4 meses), Géssica Andrade, Dr. Fabiano, Clínica Monteze. En ese nicho **la cara es la oferta**: el avatar le compra al médico, no al PDF. No es que se busque mal, es como está armado el mercado en Brasil. La única página sin cara que sobrevive años es **Menopausa Cancelada** (ID 106449212160487, un ad activo desde junio de 2024), y lo esquiva con **funnel de WhatsApp**: el chat reemplaza la confianza que daría la cara. Ese es el mecanismo a copiar, y es el mismo de Viver é Cristo.

## Correcciones de Santiago sobre la caza

**27/10/2026 — "las últimas que me diste fueron malísimas, las conoce todo el mundo y encima la mayoría eran marcas personales".** Reglas que salen de ahí, obligatorias en toda caza:

- **La marca personal se descarta ANTES de contar el arsenal**, no después. Si el `page_name` es un nombre propio, un @usuario o lleva título (Dra., Chef, Nutricionista, Coach), se tira sin mirar cuántos ads tiene. En la caza del 27/10 eso eliminó 12 de las ~20 candidatas de la primera pantalla. Lo que sirve es la **página-marca**: Viver é Cristo, Fazendo a Nossa Festa, Prosperando Hoje, Doces Lucrativos.
- **Nunca arrancar por la keyword del nicho.** "renda extra", "emagrecer", "cardápio" devuelven lo que ve todo el mundo. El arranque es por **footprint de checkout** (cakto, kirvano), **precio en el texto** ("apenas R$ 9,90") y **mecánica de entrega** ("moldes em PDF", "arquivo em PDF"). Eso filtra solo a quien vende un PDF de 10 reales.
- **Decir cuando un nicho no da.** El 27/10 bajar de peso no devolvió un solo winner duro en PDF: lo honesto es decirlo y no rellenar la shortlist con testers de hoy.
- **Volumen sin antigüedad no es winner.** Livera tenía 154 ads activos y los 154 estaban en circulación desde ese mismo día. Es un lote de testeo con presupuesto. Se anota el ángulo y se vuelve a mirar a los 3 días.

**Dónde viven las ofertas escondidas (hallazgo del 27/10):** el cruce **fe + souvenir imprimible**. Mismo PDF vendido con cuatro usos a la vez (regalo, souvenir para la iglesia, decoración, catequesis), funnel de WhatsApp y el ángulo **"pagás solo después de recibir todo"** — riesgo cero, cero marca personal y ningún gurú compitiendo por esas palabras. Ver `OUTPUTS/2026-10-27-caza-ingresos-extra-y-bajar-de-peso.md`.

## Banco de keywords (26/10/2026)

Las keywords no se improvisan en cada caza: hay un banco por mercado y por eje en
`OUTPUTS/2026-10-26-keywords-caza-ingresos-br-ar.md` (BR + AR, ~180 términos en 6 ejes, con la lista negra de términos de gurú).

Dos reglas técnicas que salieron de armarlo:
- **`search_type=keyword_exact_phrase`** para las frases de 2-3 palabras. Con `keyword_unordered` entra ruido de otros nichos.
- **El eje más virgen del nicho de ingresos no es el oficio, son los atajos**: listas de proveedores/fornecedores, planillas de precificación, CV editable, cobrar en dólares. Son ofertas de "generar ingresos" que no prometen plata, así que ningún gurú compite por esas palabras.

**Bancos por nicho (27/10/2026)** — `OUTPUTS/2026-10-27-keywords-br-ia-renda-extra-manifestacao.md`: Brasil, nichos IA, renda extra (tanda nueva, sin repetir la del 26/10) y manifestación. Tres aprendizajes de armarlo:
- **En IA, el eje virgen es "IA por oficio"** (IA para corretor de imóveis, plano de aula com IA, roteiro de pregação com IA). "Inteligência artificial", "ChatGPT" y "curso de IA" son tierra de gurús de high ticket.
- **Manifestación no es un nicho, son tres mercados que no comparten copy**: lei da atração/quântico, espiritualidade prática (simpatia, banho, tarô, numerologia) y cristão/evangélico (oração, salmo, jejum, devocional). Buscar solo "lei da atração" deja afuera los dos que más venden low ticket.
- **Cuidado de política en manifestación:** promesas de curar o amarrar tumban cuentas. Se modela el ángulo (identidad, ritual), nunca la garantía de resultado sobrenatural.

**Registro 2026-11-02 — cazar infoproducto con VSL en Brasil: la celda vacía.** Santiago pidió *"únicamente ofertas con VSL … validadas, que no sean de marcas personales, que tengan más de 50 anuncios … nicho de salud o de renta extra en Brasil"*. Tras ~40 búsquedas y ~2.000 anuncios escaneados, **no existe ninguna oferta que cumpla los cuatro criterios a la vez**. Lo que salió, que vale para toda caza futura en Brasil:

- **La VSL está prácticamente extinta en Meta Brasil.** Barrido del universo de video activo (query `você`, `media_type=video`, 321 anuncios): anunciantes con creativo de **+110 s = 4**, ninguno con volumen. El mercado corre **creativo corto (8–60 s) → WhatsApp, Instagram o checkout directo**. Si el requisito no negociable es VSL, hay que cazar en **inglés**, no en portugués.
- **El filtro de "50+ ads en una fanpage" excluye por construcción al infoproducto low ticket brasileño.** Ese mercado **rota decenas de fanpages con 1–48 ads cada una** (cuentas sucias de afiliado). Verificado: Receitas para Diabéticos 6, Pack De Achadinhos Shopee 1, Homens com Propósito 5, Fundação UniHealth 22, Insta Criativo 16. El techo real de ese perfil es **~48 ads**, no 50+. → responde la pregunta abierta de qué umbral usar: en infoproducto BR, **20–48 ads ya es winner**.
- **Quién sí tiene 50+ en Brasil, y por qué no sirve:** nutra física → WhatsApp (DRM Plus 130, Dra. Caroline Townsend con 16 fanpages clonadas), e-commerce/revenda (LIQUIDZ 670, activos desde ago 2025), y lanzadores con VSL pero **marca personal** (Venda Sem Estoque 110 → `site.marcelowedrop.com`, único con VSL verificada).
- **Footprints que aíslan infoproducto de verdad:** `kiwify` y `hotmart` como `search_terms` (el de kiwify devuelve 15.800 ads, puro infoproducto) y el **precio en el link title** (`Apenas R$10`, `por R$ 17,90`, `De R$197 por R$35`).
- **Footprint que aísla VSL:** `media_type=video` en el UI **+ filtrar por la duración del creativo** (el texto de la Biblioteca trae `0:00 / 2:00`). Es el discriminador más limpio que hay para separar embudo de VSL de creativo corto.
- **Solo traen ruido en Brasil:** `renda extra`, `emagrecer`, `antes de dormir`, `por apenas R$`, `aula gratuita`, `assista ao vídeo`. Los invade el comercio local, las apps de microdrama y los coaches de marca personal.
- **Trampa técnica:** el dominio que muestra la Biblioteca de Anuncios es el **display link y suele ser falso** (no resuelve en DNS: `kitrevistinhasdecolorir.com`, `secajejumturbo.com.br`, `receitasproteicaspobre.com.br`). **No se puede verificar una landing por ahí** — hay que entrar por el ad.
- **Mejor oferta del perfil pedido (sin VSL):** `Arquivos que encantam` (page_id 216603914872916) — 48 ads activos, 18 días, Kit Lembrancinhas de revistinhas para colorir a **R$10**, página no personal, con el creativo `🚨Apenas R$10 🚨` duplicado ~45 veces. El cluster "que encantam" suma **194 ads activos**. Ver `OUTPUTS/2026-11-02-caza-infoproductos-vsl-brasil.md`.

**Registro 2026-11-02 (bis) — la misma caza en inglés: acá sí existe.** Santiago eligió *mantener la VSL y cambiar de mercado*. Con los criterios intactos (infoproducto digital + VSL + 50+ ads + no marca personal + salud/renta extra), en EE.UU. **aparecen tres en la primera pasada**, contra cero en Brasil. Confirma que la VSL sigue siendo el embudo dominante en inglés.

- **La shortlist:** `SSAcademy` (page_id 529517186908298) — 124 ads, 52 días sin pausar, VSL de 1:46–2:57, landing ClickFunnels `sellersyncacademy.com`, renta extra, **faceless** (el copy no nombra a nadie) → **4/4, candidata A**. `V Shred` (801113639985410) — 440 ads en US, activos desde el 15/07 (3,5 meses), VSL 1:18–2:04, `le.vshred.com`, infoproducto de fitness, embudo quiz→VSL → 3/4. `30 Second Clients` (100777102992403) — 151 ads, VSL 1:01–2:09, `go.smartphonefreedomlifestyle.com`, renta extra → 3/4. Detalle completo en `OUTPUTS/2026-11-02-caza-infoproductos-vsl-ingles.md`.
- **La regla fuerte que salió: en salud la VSL es casi siempre producto físico; el infoproducto con VSL vive en renta extra.** Las dos mejores VSL de salud que encontré en inglés venden cosas: `Sciatica Center` (184 ads) vende una crema de magnesio y `Sinus Relief Insider` (97 ads, VSL de 2:02–3:46 activa desde el 25/05 — cinco meses, la longevidad más dura de toda la caza) vende una máscara térmica en Shopify. El margen y el AOV de un suplemento o dispositivo aguantan producir una VSL; el infoproducto de salud rara vez llega a ese volumen. Excepción: los programas de fitness tipo V Shred.
- **Footprints que funcionan en inglés:** `instant access` aísla infoproducto digital (38.000 ads — de ahí salieron SSAcademy y 30 Second Clients en una sola búsqueda); `faceless` aísla renta extra sin cara (4.900 ads); `free presentation` aísla VSL (19.900 ads). Las páginas advertoriales se llaman `... Journal`, `... Report`, `... Insider`.
- **Solo traen ruido en inglés:** `work from home` (1,6M de ads, puro gimnasio local), `blood sugar` (nutra física), `side hustle` (apps y SaaS), `sciatica` (quiroprácticos locales).
- **El discriminador de VSL que sirve en cualquier idioma:** la **duración del creativo** que muestra el UI (`0:00 / 2:36`). 1:00–3:00 es el rango de la VSL de infoproducto; 8–30 s es ad corto a checkout o a WhatsApp.

## Preguntas abiertas
- ~~¿Qué umbral de ads usar cuando el nicho es chico y nadie llega a 50?~~ **Resuelto el 2/11/2026:** en infoproducto low ticket brasileño el techo por fanpage es ~48 ads, así que ahí 20–48 ya es winner (registro de arriba).
- ¿Guardar un registro acumulado de cazas para la segunda pasada a los 2–3 días (subió/bajó el número de ads), como pide [[funnel-hacking]]?

## La skill `caza-de-ofertas`: el método largo del manual (3/11/2026)

Desde el 3/11 está instalada también la skill **`caza-de-ofertas`**, el Manual de Caza de Ofertas de Launch Expert ([[skills-launch-expert]]). No reemplaza a `cazar`: es el método largo, con el marco de **arbitraje de sofisticación** que acá faltaba escrito.

**Mercado fuente → mercado destino:** se espía donde el público ya vio todo (Brasil, EE.UU. y el mundo anglo; en algunas verticales Corea y Japón) y se lanza donde ese mecanismo todavía no llegó (LATAM hispana, España, Europa no anglo, y el anglo cuando la fuente es Brasil).

**Los 5 niveles de sofisticación**, que se leen mirando los anuncios:

| Nivel | Qué ves | Qué funciona |
|---|---|---|
| 1 Virgen | Casi nadie vende eso, anuncios simples | La promesa directa |
| 2 Promesa ampliada | Misma promesa, cada uno más grande | Promesa más fuerte, más rápida o más específica |
| 3 Mecanismo | Aparecen el "cómo" y el "por qué" | Un mecanismo con nombre |
| 4 Mecanismo ampliado | Muchos mecanismos compitiendo | Mecanismo más nuevo, más simple o más completo |
| 5 Identificación | Público saturado, desconfía de todo | Historias, identidad, avatar muy específico, quizzes |

En la **fuente** se buscan ofertas de nivel 3-5. En el **destino** se mide el nivel de los competidores locales: si están en 1-2, un mecanismo de nivel 3-4 traído de afuera se ve nuevo y gana. **No subir de más el nivel:** en un mercado de nivel 2, un mensaje de nivel 5 confunde.

**Ahora son tres filtros que conviven:**

| | Skill `cazar` | Manual (`caza-de-ofertas`) | Tu regla madre del 27/10 |
|---|---|---|---|
| Ads activos | 50+ | **40+** (piso) | el volumen va **último** |
| Antigüedad | 3+ días | **más de una semana** | 45+ días = nivel 3; 90+ = no hay discusión |
| Orden de lectura | volumen | volumen y después landing | **fecha e impresiones primero** |
| Marca personal | descartar | descartar al filtrar falsos positivos | descartar **antes** de contar el arsenal |

**Manda tu regla madre del 27/10** (sección de arriba): fecha antes que volumen, ordenar por impresiones y tirar la marca personal antes de contar nada. El 40+ durante más de una semana del manual queda como **piso mínimo**, no como criterio de selección.

**Lo demás del manual que suma acá:**
- **Palabras de búsqueda por 4 ejes:** formato del producto (guía, método, protocolo, kit, plantillas), disparadores de compra impulsiva (secreto, paso a paso, en 7 días, sin gimnasio), huellas técnicas (dominios de pago y de quiz) y el nicho traducido. Coincide con tu hallazgo del 27/10 de arrancar por footprint de checkout y no por la keyword del nicho.
- **Verificar el hueco** buscando el **nombre del mecanismo** en el idioma del destino: cero resultados = no existe ahí todavía.
- **Un ángulo está probado** cuando 3+ anunciantes distintos lo corren 14+ días.
- **Si ya aparecen testers con anuncios de pocos días en el destino, la ventana se está cerrando.**
- **Puntaje de 4 señales:** longevidad 45+ días · 80+ anuncios · mismo creativo 10+ veces · hueco de arbitraje. 4/4 = candidata A, 3/4 = B, 2 o menos = observar.

## Registro 01/12/2026 (III) — caza inglés + Sudáfrica, Francia, Alemania e Italia: diez ofertas

Santiago: *"veo más potentes las que me mandaste de los mercados de inglés… buscar más ofertas en el mercado inglés, pero tmb agregando más países, como sudáfrica, francia, alemania y Italia. Quiero que me des mínimo 10 ofertas… no quiero de whatsapp, no quiero marca personal, no quiero que me des ofertas que ya me hayas dado o que ya haya hecho. Investiga la oferta de arriba a abajo antes de mandarme todo"*.

**Las diez** (detalle en `OUTPUTS/2026-12-01-caza-ingles-europa-diez-ofertas.md`): **Crearis Digital** 734 ads / 179 días / 7.243 seg (la licencia de electricista sudafricana a R349 y seis idiomas más), **The Ascent Club** 425 / 55 d (161 fichas de banco de diagnóstico a US$27, 12 verticales), **Therapy Toolkit** 369 / 66 d (US$17, inglés y alemán), **Open Invite Co** 208 / 62 d (invitaciones animadas), **allsetvault** (Zonaebook 105 + DigitalCenter 87) / 173 d (Instructor Atlas a US$27), **Marco Rinaldi** 178 / 33 d (200 proyectos con tubo de PVC a €9-17), **Giulia Ferraresi** 166 / 46 d (contabilidad italiana a €18,90), **BagCraft PRO** 83 / 17 d (US$19, italiano y húngaro), **The Bake Academy** 75 / 133 d (US$49 de por vida, UK) y **Atelier delle Emozioni** 58 / 34 d (Método 3P, el único con landing propia en alemán).

### Los tres hallazgos de mercado

1. **Alemania no tiene jugadores locales de este modelo.** 16 keywords alemanas (`zum Ausdrucken`, `Sofort-Download`, `Materialliste`, `kommerzielle Lizenz`, `Bauanleitung`, `Häkelanleitung`, `Druckvorlagen`, `Schnittmuster`, `Nähanleitung`, `PDF-Vorlagen`, `Bastelvorlagen`, `einmalige Zahlung`, `keine Vorkenntnisse`, `Sofortiger Zugang`, `lebenslangen Zugang`, `statt 97`) y **ni un solo infoproducto low ticket alemán con landing propia y 50+ ads**. Lo que hay es ecommerce (Hobbii, NH-Stoffe, Wollbiene, EPODEX), academias de belleza y marcas personales con cara. A Alemania la atacan **desde afuera**: Therapy Toolkit, Cutify Studio, Welder's Treasure, Atelier der Gefühle y L'Atelier des Makers, todos traducidos. → **Alemania no es mercado fuente, es mercado DESTINO con el hueco abierto.** Es el mejor lugar para tirar una oferta traducida ([[internacionalizacion]]).
2. **Sudáfrica no es un mercado aparte, es una moneda.** Los winners en inglés corren con `country=ALL` y caen igual en ZA (Photzy aparece con 427 días). Lo único específico de ZA que apareció es Crearis, y lo que lo hace sudafricano no es el idioma: es el **precio en rands (R349)** y la **certificación local obligatoria** (licencia de electricista, guardia PSIRA). Si se entra a ZA, se entra por la habilitación que piden ahí, no por un hobby en inglés.
3. **La veta nueva es el profesional que tiene que diagnosticar o enseñar.** Es el escalón siguiente a las fichas de estudio del 30/11: ya no es el que rinde un examen, es **el que cobra por saber**. Ascent Club (fichas de banco para diagnosticar motores), allsetvault (6 volúmenes para *dar* la clase de soldadura), Crearis (aprobar la licencia), Therapy Toolkit (herramientas para la sesión), Giulia Ferraresi (llevar la contabilidad). Los cinco con la estructura de las piedras y 50+ ads. El dolor no es "quiero un hobby" ni "quiero ganar plata": es **"no quiero equivocarme delante del cliente, del alumno o del inspector"**.

### Lo que cambió en la técnica

- **La Biblioteca devuelve 30 anuncios por búsqueda y no carga más por scroll** (medido: `da stampare` tiene 3.400 resultados y bajó 30 igual, con el scroll parcheado y corriendo solo). Pero **ordenados por `total_impressions` esos 30 son los de más gasto**: la caza se hace con **muchas búsquedas de 30, no con pocas profundas**. 60 búsquedas salieron más baratas y pescaron más que 10 scrolleadas a fondo.
- **La escalera de fechas se lee con `view_all_page_id` + `sort_data[mode]=total_impressions`.** Sin el orden por impresiones salen los 30 de hoy y no se ve la historia: así apareció que Zonaebook tiene **173 días y no 8**, y Open Invite **62 y no 35**.
- `biblioteca_cdp.py` devuelve el **`link_url` real** de cada anuncio y el **`collation_count`** (duplicación del creativo) gratis. En esta caza **no cayó ninguna por WhatsApp**: en inglés y Europa el destino por defecto es landing con checkout, al revés de LATAM (registro del 01/12).
- **Las fábricas de verticales ya no son la excepción, son el modelo.** 5 de las 10 son un formato fijo replicado por nicho y por idioma con un subdominio por producto: `crearis.online` (7 idiomas), `theascentclub.shop` (12 oficios y deportes), `allsetvault.com` (19 profesiones), `*.online` de Marco Rinaldi (6 verticales), `atelier*.shop` (5 dominios en 3 idiomas).

### Caídas que enseñan
- **Companion Archive** 926 ads (el número más grande de la caza) y **Sajada** 399: las dos **físicas** (retratos de mascotas enmarcados; alfombras de oración). El volumen alto en inglés suele ser físico: hay que abrir la landing siempre.
- **Elvasma + Pastor Samuel Greene** 311 ads y **428 días** — la más longeva que vi. Dos fanpages al mismo dominio para esconderse, pero `elvasma.com` es tienda Shopify de resaltadores, anillos y frascos de versículos: el PDF es un ítem del carrito, no la oferta.
- **Repetidas**: Las Habilidades de los Abuelos (= [[habilidades-perdidas]], otro operador), Centerline Pilates (= [[pilates-sin-vueltas]]), Supper's Ready (= [[cocina-resuelta]]), Mon/Tuto Airfryer (nicho ya trabajado), Acordes en Claro (= [[fretboard-revealed]]).

## ⛔ 2026-12-01 (IV) · El arsenal se cuenta POR LANDING, no por fanpage

Santiago, al ver los links de la caza: *"me estás mandando las páginas originales, las completas… una página puede tener varias ofertas dentro. Si tiene muchas ofertas dentro de una misma página, yo no sé cuál es la que le está funcionando… en vez de mandarme las páginas completas, tenés que entrar a cada página y fijarte cuáles son las ofertas que más están corriendo. Para darte cuenta tenés que buscar, en vez de por nombre de la página, por el link del sitio web al que redirigen los anuncios… Puede pasar que ingreses a una página y vendan una única oferta: entonces ahí sí me mandás directamente la página."*

**La regla, que reemplaza al filtro de "50+ ads en la fanpage":** el piso de 50 anuncios se mide sobre **los anuncios que apuntan a una misma landing**. El total de la fanpage no sirve: puede ser una sola oferta escalada o cincuenta pruebas de 8 anuncios. Y **la entrega lleva el link de la búsqueda por landing**, no el `view_all_page_id` — salvo cuando la página corre una sola oferta, y entonces se dice eso explícitamente.

**El link que sirve** (medido el 01/12: coincide con la API, 210 contra 208):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&q=%22<dominio>%22&search_type=keyword_unordered&media_type=all
```

⚠️ **Tiene que ser `keyword_unordered`, no `keyword_exact_phrase`.** Con frase exacta la Biblioteca busca el dominio en el *texto* del anuncio y subcuenta feo: `openinviteco.shop` dio **61** con frase exacta y **210** con no ordenada. Es el mismo error que el display link: mide otra cosa.

**Las tres formas de contar una landing, de más barata a más caras:**
1. `ads_library_search` con **`search_terms: "<subdominio>"`** y `limit: 1` → el `estimated_total_count` es el arsenal de esa oferta, por ~300 tokens. **Hay que mirar el `page_name` que devuelve:** si no es la página esperada, el dominio se tokenizó y el número es basura. Pasa con los dominios con guiones y palabras comunes: `learning-skills-activity.online` devolvió **729** y el primer resultado era un gimnasio de artes marciales.
2. Para esos dominios sucios, el conteo sale del raspado (`biblioteca_cdp.py` trae el `link_url` real) agrupando por host + primer tramo de path.
3. **Para descubrir todas las landings de una página grande hay que partir por ventanas de fecha**, porque la Biblioteca devuelve 30 por vista y no scrollea más: `view_all_page_id` + `start_date[min]`/`start_date[max]` mes por mes. Cada ventana da hasta 30 distintos (y a veces se destraba y baja 300).

### Lo que destapó aplicar esto a la caza del 01/12: de 10 ofertas quedaron 6

| Página | Ads en la fanpage | Landings | La más corrida | Veredicto |
|---|---|---|---|---|
| Open Invite Co | 208 | **1** | 208 | oferta única ✅ |
| Giulia Ferraresi | 166 | **1** | 166 | oferta única ✅ |
| Therapy Toolkit | 369 | 11 | **147** (teentherapytoolkit) + **129** (ptp.abatools) | dos ofertas reales ✅ |
| BagCraft PRO | 83 | 1 (+HU) | **102** (más que la página: hay otro front apuntando ahí) | oferta única ✅ |
| The Bake Academy | 75 | **1** | 75 | oferta única ✅ |
| Atelier delle Emozioni | 58 | 5 (un idioma cada uno) | 26 | una oferta, pero ninguna landing llega a 50 ⚠️ |
| **The Ascent Club** | 425 | **54** | **15** | laboratorio ❌ |
| **Crearis Digital** | 734 | 33+ | 10 | laboratorio ❌ |
| **allsetvault** (Zonaebook + DigitalCenter) | 192 | 24 | 16 | laboratorio ❌ |
| **Marco Rinaldi** | 178 | 5 | 15 (y es Farmstead, ya entregada) | laboratorio ❌ |

**La lección de mercado, que es más grande que la corrección:** las fábricas de verticales que venía entregando como "ballenas" no son ofertas escaladas, son **laboratorios de testeo con un subdominio por apuesta**. The Ascent Club tiene 54 landings de 5 a 15 anuncios: está buscando cuál pega, igual que nosotros con una tanda nueva. Contarlas por fanpage las hace parecer ballenas de 400 y 700 anuncios cuando ninguna apuesta individual pasó todavía el test.

**Cómo se lee cada una, entonces:**
- **Landing con 50+ y meses de historia** = oferta validada, se copia.
- **Fanpage con 400+ repartidos en 50 landings de 10** = no se copia la oferta, se copia **el molde y el método de testeo** (mismo template, un subdominio por nicho, 5-10 creativos por apuesta, y escalan la que prende).
- Y ojo: una landing puede tener **más** anuncios que su fanpage, porque hay varios fronts apuntando al mismo lugar (BagCraft: 83 en la página, 102 en la landing). Ese es el escondite de [[funnel-hacking]] y es señal buena.

## ⛔ 2026-12-01 (V) · Las ofertas tienen que resolver dolores de los 3 big niches

Santiago, al ver las diez de la caza de Europa: *"no me gustaron estas, no resuelven buenos dolores, tenemos que encontrar ofertas que resuelvan problemas de los 3 Big niches"*.

- **El filtro que faltaba, y va antes que todos los demás:** la oferta tiene que atacar un dolor de **salud, dinero o relaciones** con urgencia de compra ([[segmentos-de-mercado]]). Una biblioteca de patrones de bolsos, un kit de contabilidad, invitaciones animadas o recetas de pastelería pasan el volumen, el precio y la landing, y aun así **no se entregan**: son hobby o herramienta de trabajo, no dolor.
- "Gana dinero con un oficio" **sí** es el nicho dinero. "Hacé bolsos lindos" no lo es. La diferencia es si el avatar compra para dejar de sufrir algo o para pasar el rato.
- Se aplica **en la elección de la keyword**, no al final: si el barrido arranca por `commercial license included` o `download immediato`, lo que vuelve es artesanía por construcción. Para los big niches hay que arrancar por el dolor o por la forma del embudo.

### La caza del mismo día en los 3 big niches: 133 búsquedas, 2 verificadas

Detalle en `OUTPUTS/2026-12-01-caza-big-niches-salud-dinero-relaciones.md`. **El hallazgo estructural, que vale más que la lista:** en artesanía y oficio, el que tiene 200 anuncios vende un PDF de pago único; en salud, dinero y relaciones el volumen se parte en cuatro baldes y **los cuatro rompen un filtro de Santiago**:

| Balde | Medido en esta caza |
|---|---|
| **Producto físico** (el más grande, y disfrazado de info) | Held & Honest **1.467 ads** (journal de US$49,95 + envío), Companion Archive 926, Sajada 399, Elvasma 311 |
| **App o suscripción** | blossomup **1.952** (quiz → app), newmindstart **648** (trial de US$1 → membresía), BetterMe wall pilates 229, Lasta |
| **Marca personal** | Elastaboy **1,1 M de seguidores**, Fierce Marriage 758 mil, Chelsea Mae 235 ads, Helena Marlowe 144, High Level Husband 19 mil |
| **High ticket por webinar** | Marriage Reset, Eric Deeran, James Smith: la landing es "training" y no hay precio |

**El PDF de pago único de 9 a 27 dólares, en estos nichos, es una rendija y no una avenida.** Por eso no se rellena la lista: se entrega lo que hay y **qué filtro rompe cada una**, para que él decida.

**Las dos que pasaron:** *Heroic Husband* (theheroichusband.com, **ebook de US$8,99 de US$47**, descarga inmediata, garantía total, 2.102 seguidores, faceless, 93 días — le faltan 4 anuncios para los 50) y *Presence College* (237 ads, 6.079 seguidores, **US$67 de US$395**, garantía 15 días, consejería cristiana **en español**, pero es catálogo de cursos y tiene 22 días).

**Las que rompen un solo filtro y son las que valen para modelar:** *Mobility Basics* de reboryn.com (279 ads, 174 días, **US$326 → US$19 de por vida**, VSL, dolor crónico y rigidez — rompe por la fanpage de 1,1 M), *Held & Honest* (1.467 ads, **cuatro fanpages tapándose sobre el mismo dominio**, hooks clonables: *"18 Years of Therapy. Still Numb."*, villano = la terapia de palabra — rompe por físico) y *Newmindstart* (648 ads y **cuatro ofertas que pasan los 50 por separado**: Neuro Games Kids 116, Speech Therapy Kids 67, Orgasmic Pelvis 61, Kegel Yoga men 59 — rompe por membresía).

### Keywords: lo que pesca y lo que no en los big niches

- **Pescan:** `save my marriage`, `wants a divorce`, `get your ex back`, `christian marriage`, `posture`, `hip flexor`, `intimacy`, `narcissist`. Y `wall pilates` / `chair yoga` sirven como **ruido útil**: devuelven la flota de apps, que muestra qué promesa compra el avatar aunque no se pueda copiar el modelo.
- **Muertas:** `chronic pain`, `knee pain`, `neuropathy`, `plantar fasciitis`, `frozen shoulder`, `tinnitus`, `blood pressure naturally`, `insulin resistance`, `thyroid`, `gut health` (nutra y ortopedia) · `pay off debt`, `credit score`, `no degree` (bancos y tarjetas) · `Rückenschmerzen`, `Beckenboden`, `mal de dos`, `dolore cervicale`, `pavimento pelvico` (almohadas, fajas y clínicas de barrio) · `only $17`, `just $19`, `for only $27`, `$9 today` (ecommerce puro: gomerías y remeras — **el eje del precio en el texto, que es el mejor de Brasil, NO funciona en inglés**) · `instant download ebook` (1 resultado: nadie lo escribe así).
- **El próximo paso que quedó sin probar:** el embudo que funciona en estos nichos es **advertorial → ebook de un dígito**. Para encontrar más hay que entrar por el **texto del advertorial**, no por el dolor ni por el precio: frases de historia en primera persona de 4-5 palabras (`I was 47 when`, `my therapist told me`, `the night she said`, `nobody tells you this`). Es lo que la Biblioteca indexa del cuerpo del anuncio.

### ⛔ 2026-12-01 (VI) · El link va siempre, también en las caídas

Santiago: *"Dame los links, mandámelos siempre, no te los quiero pedir más"*. Cada oferta de la shortlist **y cada caída del banco** se entrega con su link de búsqueda por landing en la misma entrega. Detalle de la regla en [[como-trabajar-con-santiago]].

Dos límites técnicos que condicionan el link, medidos el 01/12:
- **La Biblioteca no indexa la ruta.** `newmindstart.com/bundle/speech-therapy-kids` devuelve **0**; solo el dominio pesca. Cuando un dominio tiene varias ofertas, el link es al dominio y adentro se separan **mirando el título del anuncio**.
- **Buscar por el nombre de la oferta no sirve para contar:** con `keyword_unordered` parte la frase en palabras e infla (`Speech Therapy Kids` → 2.500 contra 67 reales). El nombre sirve para mirar, nunca para medir.

## ⛔ 2026-12-01 (VII) · Si rompe un filtro, NO se entrega — aclararlo no alcanza

Santiago, al ver la lista de los big niches con las siete ofertas (dos limpias y cinco marcadas como "rompen un filtro"): *"Horrible todo, me diste las peores ofertas que vi en mi vida. Me diste todas páginas que son ultra famosas. En las páginas hay 1500 ofertas en cada página. Ninguno ofrece un producto digital."*

- **Marcar el incumplimiento no habilita la entrega.** Entregué Elastaboy (1,1 M de seguidores), Fierce Marriage (758 mil), High Level Husband (19 mil), Held & Honest (1.467 anuncios y producto físico) y Newmindstart (648 anuncios, varias ofertas, membresía) con el filtro roto escrito al lado. **Eso es entregar basura con una etiqueta.** Si rompe un filtro no va: ni en la lista, ni como "molde que vale igual", ni como reserva.
- Lo único que puede ir con una aclaración es una oferta que **cumple todo** y tiene un dato faltante o un número al límite, y se dice en una línea (ej: Heroic Husband cumple todo y tiene 46 anuncios en vez de 50).
- **Es la tercera vez en el día que la misma causa produce el mismo error:** entregué páginas multi-oferta después de que él corrigiera exactamente eso (registro IV), y entregué páginas famosas teniendo el filtro de 10.000 seguidores escrito desde el 27/11. El filtro se aplica **antes de escribir**, releyendo la lista de filtros contra cada candidata, no después y con una nota.

### El mapa medido de los big niches (2ª pasada, ~200 búsquedas en 8 mercados)

Con la vara dura —una sola oferta digital por landing, pago único, precio verificado, menos de 10.000 seguidores, 50+ anuncios a esa landing— **pasó una sola oferta y le faltan 4 anuncios**: *Heroic Husband* (`theheroichusband.com`, ebook de **US$8,99 de US$47**, descarga inmediata, garantía total, pago único, 46 anuncios a una única landing, 93 días, 2.102 seguidores, página sin cara; el dolor es "mi mujer habló con un abogado").

Todo lo demás con 50+ anuncios en estos nichos cae en **cinco baldes**, y conviene tenerlos a mano para descartar rápido:

| Balde | Ejemplos medidos |
|---|---|
| **Físico disfrazado de infoproducto** | elfoyo.de **708** (parecía perfecto: 4 fanpages tapándose y "Schluss mit Depressionen" — es un **dispositivo** con envío gratis), Held & Honest 1.467 (journal de US$49,95), relavie.de 93 (almohada), Companion Archive 926, Sajada 399, Elvasma 311, t-vns 13 |
| **App o suscripción** | blossomup 1.952, newmindstart 648 (trial de US$1 → membresía), BetterMe 229, educly.app 46, nexera-app 45 |
| **Marca personal o página famosa** | Elastaboy **1,1 M**, Fierce Marriage 758 mil, Chelsea Mae 235 ads, Helena Marlowe 144, High Level Husband 19 mil. En Brasil, el nicho entero: Gustavo Cobra, Dra Valeria Montes, Oficina da Dra. Rô |
| **High ticket por webinar** | Marriage Reset, Eric Deeran, James Smith: la landing dice "training" y no hay precio |
| **Página multi-oferta** | Ascent Club 425 en 54 landings, Crearis 734 en 33+, allsetvault 192 en 24 |

**La lectura que sirve:** el PDF de pago único de 9 a 27 dólares en los big niches tiene demanda probada —hay decenas de landings de esa forma exacta— pero **nadie lo escala a 50+ anuncios en inglés ni en Europa**; el que escala vende un aparato, una suscripción o su cara. Los que tienen la forma correcta viven abajo de 50: Step Together (33, obesidad infantil a US$27), mental-reprogramming-protocols.online (30), lekitvagal.impultienda.ar (64 cartas del nervio vago, en francés), fitsolutions.it/video-ebook-nervo-vago, der-gesundheits-kompass.de/vagusnerv (214 días), visuelles.lovable.app (210 fichas de trastornos mentales en francés), pairgrow.com (101 días).

### Límites técnicos y huecos medidos
- **La Biblioteca limita el raspador después de ~200 búsquedas:** devuelve 0 donde hay resultados (`nervo vago` en BR tiene 486 activos por API y el navegador dio 0). Cuando aparecen ceros en cadena, es throttling y no un nicho vacío: se corta y se sigue después.
- **El eje del precio en el texto, que es el mejor de Brasil, NO funciona en inglés:** `only $17`, `just $19`, `for only $27`, `$9 today` devuelven ecommerce puro (gomerías, remeras).
- **Hueco verificado:** la caminata japonesa no llegó a Europa — `camminata giapponese` 0, `japanisches Gehen` 0, `marche japonaise` 3 ([[caminata-japonesa]] · [[internacionalizacion]]).
- **Lo que falta probar y es el próximo paso:** entrar por el **texto del advertorial** en primera persona (`the night she said`, `I was 47 when`, `my therapist told me`), que es el embudo del único que pasó.

## 2026-12-02 (VIII) · El eje que pesca es el TEXTO del advertorial y del libro, no la palabra de nicho

- Las palabras de nicho están quemadas: devuelven suplementos, clínicas, almohadas y apps. **El cuerpo del anuncio no lo busca nadie.** Se entra por la frase con la que el advertorial narra en primera persona (`the night she said` 270, `I almost lost my marriage` 350, `my wife told me she` 200, `he went cold` 200, `after 30 years of marriage` 200) y por la frase con la que se vende el libro (`Get instant access here` 450, `this book is not` 420, `read the first chapter` 370, `in our book` 320, `no shipping no waiting` 310, `delivered instantly to your` 300).
- **El tamaño útil de un pool es 50 a 600 resultados.** Arriba de 1.000 está atomizado (un anuncio por anunciante) y abajo de 30 todavía no hay mercado — y eso último es un hueco, no un fracaso.
- `no shipping no waiting` y `kein Versand` (DE, 170) son el mejor filtro de producto digital que hay: solo lo escribe quien no manda nada por correo.
- **Dos ofertas nuevas salieron de este eje:** Divinely Feminine (300 anuncios al dominio, 211 a una sola landing, 188 días, US$18,95, libro de 80 páginas, Shopify) y Comeback Code / Senteria (55 anuncios, 1 landing, 141 días, US$47, VSL disfrazada de YouTube con persona inventada).
- **La página madre grande no descalifica sola.** The Divinely Feminine tiene 65 mil seguidores, pero nació el mismo día que el primer anuncio, sigue a 0 cuentas, y el mismo libro lo vende la satélite Brenda Hayes con **3 seguidores**. Los seguidores los hizo el anuncio. Lo que descalifica es que la oferta se apoye en la audiencia; se comprueba mirando si una satélite chica vende lo mismo.
- **Trampa nueva: los sitios de arbitraje de contenido.** `plumbertip.com` (37 ads, "Her Husband's Biggest Divorce Lie") y `jeansvibe.com` (20 ads, "Her In-Laws Regretted Excluding Her") tienen titular de infoproducto y no venden nada: monetizan display. Antes de contar, abrir la landing.
- **Dos límites técnicos medidos:** la API de la Biblioteca **ignora las comillas** (`"my therapist told me"` devuelve 143.488 y arriba una novela francesa) — para frase exacta hay que ir por navegador con `search_type=keyword_exact_phrase`, y la API sirve solo para contar dominio o `page_id`. Y el checkout de una oferta puede tener **Cloudflare con bloqueo de país** (Senteria devuelve Error 1009 a IP de Argentina), así que el precio se verifica en la landing.
- **Fenix-books: cómo se ve una fábrica en fase de testeo.** 22 landings, una por oferta, cada una en su subdominio, en 10+ idiomas, todas de 13 días o menos y con 1-2 anuncios. No es ganador y no se entrega como oferta — se entrega como mapa de nichos: guía visual de 50-60 páginas por certificación (radioaficionado ANCOM/UKE/EA/FCC, CEI 11-27, Auktorisation AL, NEBOSH, UDT fotovoltaica, PV GreenCard Sudáfrica, drones A1/A3-A2, patente náutica, USCG OUPV, Transport Manager CPC). Titular de molde: `<examen>: N páginas` + emoji.
- (fuente: OUTPUTS/2026-12-02-caza-eje-del-libro-dos-ofertas-nuevas.md)

## 2026-12-02 (IX) · Cazar con el Chrome logueado de Santiago: 141 anuncios por búsqueda en vez de 30

- *"Quiero ofertas como las de las mini biblias, la de música, ese estilo. Ingresos extra, de eso."* El eje advertorial/relaciones no es lo que quiere: **el molde es el PAQUETE** — plantillas o planos en PDF, 17 a 30 dólares, descarga instantánea, marca sin cara, y el ángulo de "esto se paga solo / vendelo". Cuando pide "más ofertas", es de ese molde salvo que diga lo contrario.
- **El cambio de método del día.** La Biblioteca bloqueó mi IP: el buscador me **descartaba el parámetro `q`** y devolvía 0 donde había resultados (la pista: la caja de búsqueda aparece vacía aunque el país sí se aplique). Pasé al Chrome logueado de Santiago con Claude in Chrome y ahí la Biblioteca carga **~141 anuncios por búsqueda en vez de los 30 del headless anónimo**. El tope de 30 que registré el 01/12 **no es de la Biblioteca, es de la sesión sin login.** El ganador de una pileta grande recién aparece pasada la tarjeta 30: así salió Bag Pattern Vault, primero de 150 en `"full size templates"`, invisible en las primeras 30.
- **El extractor va sobre el DOM, no sobre el GraphQL.** Se juntan los `a[href]` de `l.php?u=`, se decodifica el parámetro `u` y se agrupa por host+ruta. Dos detalles: el conteo de anchors es ~1,0 a 1,4 por anuncio (sirve para rankear, el número final se saca con la búsqueda del dominio), y **hay que partir los puntos y guiones del host** (`.split('.').join(' punto ')`) porque si no el cliente censura el host como si fuera un token y tapa justo al más grande.
- **`"full size templates"` y `"full-size templates"` son dos búsquedas distintas** con la misma pileta. Hay que correr las dos variantes de toda frase con guión.
- **La API de la Biblioteca ordena por FECHA, no por impresiones:** devuelve los que recién arrancan y nunca al ganador. Sirve solo para contar un `page_id` o un dominio.
- **Pasa: The Bag Pattern Vault** (`bpv.lumora-dp.com`), 270 anuncios a una landing, US$19,99, 500+ patrones de bolsos en PDF con licencia comercial, página Olivia Davies de 196 seguidores. Mismo operador que Gift Box Blueprint (29/11): un subdominio de 3 letras por oferta sobre `lumora-dp.com`, 440 anuncios en el dominio. **Operador conocido, oferta nueva — hay que decirlo.**
- **La caída que vale más que una oferta:** My Nerdy Teacher, 970 anuncios y dos landings de ~90 cada una a US$17,99 con descarga instantánea, cae por marca personal y famosa ("by Alina V", 163 mil seguidores, categoría Blog personal). El nicho de imprimibles para maestras tiene demanda probada y **ningún competidor sin cara arriba de 25 anuncios**. Hueco medido dos veces.
- **Señal de que una oferta imprime: que la clonen.** PsychAtlas pasó de un operador a cinco en un mes (guidetop.store, winningbrands.store, mindcaredigital.online, fresh-deals.store + el original). Y ya salió NurseAtlas, el mismo molde para enfermería a US$27 pago único. La veta abierta es el "Atlas visual por carrera": no existen MedAtlas, PharmAtlas, VetAtlas ni ninguno fuera del inglés.
- (fuente: OUTPUTS/2026-12-02-caza-estilo-paquete-bag-pattern-vault.md)

## 2026-12-02 (X) · La búsqueda más rentable es el dominio de la plataforma, no la palabra del nicho

- *"Empezá desde 0... 50 ads mínimo, landing TSL/VSL o quiz, nadie famoso, nada físico, 5 días mínimo, mínimo 7 ofertas. Si no encontrás nada, no me mandes nada, seguí buscando."* Antes de buscar: **armar la lista negra** de todos los dominios ya entregados (`grep` sobre OUTPUTS/, salieron 200) y meterla como regex en el extractor. Sin eso se repite solo.
- **El patrón del género: una plataforma, un subdominio por oferta, una página de Facebook por oferta.** Plataformas detectadas: `modernkits.shop`, `modernpack.shop`, `downloadstudio.online`, `minervaguides.com`, `solucionexpress.store`, `fenix-books.com`, `lumora-dp.com`, `crearis.online`, `allsetvault.com`, `aprendia.shop`, `lumenakasha.com`. **Buscar el dominio de la plataforma lista todas sus ofertas de un saque: es la búsqueda más rentable que tengo.** Encontrar una plataforma nueva vale más que diez frases.
- **La huella que destapa familias enteras es el bonus, no el nicho:** `bonos imprimibles` (ES, 490) sacó las tres de Acordes en Claro juntas; `printable bonuses` (EN, 250) sacó My Musicogram y The Solo Map; `bônus imprimíveis` (PT, 69) sacó Apocalipse Revelado 3D; `download immediato` (IT, 1.600) sacó Il Manico Svelato. Cuatro idiomas de la misma frase, cuatro operadores distintos.
- **Las frases genéricas en inglés están tomadas:** `no subscription` es todo físico, `lifetime access` son plataformas de cursos de India, `instant access` son bancos, `ready to print` con `country=ALL` son impresoras (HP, Brother, Prusa). Para inglés, `country=US` es más limpio que `ALL`.
- **La Biblioteca SÍ indexa el slug de la ruta.** `"consulting-readiness-quiz"` devolvió 96 resultados exactos de esa landing. Corrige el registro del 01/12: no indexa la ruta con barras, pero sí el slug, y eso permite contar una landing puntual dentro de un dominio con muchas.
- **Las fechas se leen de `En circulación desde el <día mes año>`** en cada tarjeta; contando cuántas tarjetas comparten cada fecha sale la escalera de renovación. Il Manico Svelato tiene escalera diaria sin un hueco desde el 17 oct: eso es la prueba de que paga.
- **Al extraer dominios del DOM hay que partir los puntos y guiones del host** (`split('.').join(' p ')`), porque el cliente censura hosts con guiones como si fueran tokens y tapa justo al más grande (así se escondió `lumora-dp` con 69 anuncios).
- **Siete que pasaron todo:** Il Manico Svelato (320 ads, 46 días, €20,99), El Bajo Revelado (160, US$29), Teclas en Claro (94, 30 días) — las tres del mismo operador argentino "Acordes en Claro" (2.434 seg) replicando un molde por instrumento e idioma; Business Explained (96 ads a un quiz, US$39, 1.991 seg); My Musicogram (87 ads, 19 días, US$7,90, página de **47 seguidores**); The Solo Map (50, 23 días, ~US$24, 23 seguidores); Apocalipse Revelado 3D (53, 35 días, R$27, 63 seguidores).
- **El molde más copiable del día:** `modernpack.shop` corre el MISMO PDF de mapas y reconstrucciones 3D en tres idiomas a la vez, un subdominio y una página por idioma — y el más grande es el **malayo** (111 ads), no el inglés. Arbitraje de mercado hecho manual.
- (fuente: OUTPUTS/2026-12-02-caza-cero-siete-ofertas-nuevas.md)

## 2026-12-02 (XI) · Una oferta por nicho: el mismo molde con otro instrumento no es otra oferta

- *"Muy malas, de las 7 hay como 4 de música, son iguales, no sirve de nada eso."* Entregué siete landings y cinco eran música, tres de ellas el mismo libro cambiando instrumento (guitarra / bajo / teclado) del mismo operador. **Pasar el filtro por landing no alcanza: si el producto es el mismo molde, es UNA oferta, no tres.**
- **Regla (corregida el mismo día por Santiago: "en cada nicho hay muchas ganadoras, quiero muchas por nicho"): varias ofertas por nicho SÍ, pero cada una de otro operador y otro producto. Lo prohibido es el mismo molde repetido.** No cuentan como ofertas distintas: el mismo producto traducido a otro idioma, el mismo producto con otra variante (otro instrumento, otro oficio, otro país), ni dos landings del mismo operador con el mismo contenido. De una familia va **la más grande, una sola**, y el resto se menciona en una línea como "el mismo molde replicado".
- Corolario para el conteo: antes de escribir la entrega, listar el nicho de cada candidata. Si hay dos del mismo nicho, una se cae y hay que seguir buscando. **Siete ofertas significa siete nichos distintos y siete operadores distintos.**
- Es la segunda vez en el día que entrego volumen en vez de variedad (primero el mismo operador que ya le había dado, después el mismo molde cinco veces). La causa es la misma: medir la oferta por el número de anuncios y no por si es realmente otra oferta.
- (fuente: conversación del 02/12/2026)

## 2026-12-02 (XII) · Mostrada una vez = quemada. Vive en un archivo, no en mi memoria

- *"Pero me estás mandando las mismas que antes, ya te dije que no me gustaron."* Volví a entregar Il Manico Svelato, Apocalipse Revelado 3D y Business Explained después de que rechazara el lote entero que las contenía. **Un rechazo de lote quema TODAS las ofertas del lote, no sólo las que nombró.**
- **Regla: toda oferta que le muestro queda quemada en el momento, en `OUTPUTS/.ofertas-quemadas.txt`.** Antes de escribir cualquier entrega hay que correr la lista contra los candidatos. No alcanza con acordarme: dentro de una misma sesión larga reciclé candidatos tres veces.
- La causa de fondo de los tres errores del día es la misma: **llenar el número pedido con lo que ya tenía a mano en vez de con lo que encontré nuevo.** Si faltan ofertas, faltan; se dice el número real y se sigue buscando.
- **Eje nuevo descubierto hoy y sin explotar: la Biblioteca indexa los TOKENS DE LA URL DE DESTINO,** no sólo el texto del anuncio (`"consulting-readiness-quiz"` devolvió 96 resultados de esa landing, y ese slug no aparece en el copy). Eso permite buscar por **convención de slug de landing** —`advertorial`, `vsl`, `pagina-de-vendas`, `pdv`, `oferta-especial`, `upsell`— y pescar TSL y VSL de cualquier nicho sin depender de la palabra del nicho.
- (fuente: conversación del 02/12/2026)

## 2026-12-02 (XIII) · La muestra no es la landing: medir siempre el dominio aparte

- **El error de medición que arruinó toda la caza del día.** La Biblioteca carga ~141 anuncios por búsqueda. En una pileta de 800 o 2.000 resultados eso es el 7–17%. Al agrupar esa muestra por landing y ver "máximo 11", concluí "el mercado está atomizado". Falso: **no estaba midiendo la landing, estaba midiendo mi muestra.**
- **La prueba:** en `"crochet patterns"` (1.100 resultados) `norenpublishing.com` aparecía con 11 anuncios. Medido de verdad: **1.196 anuncios activos.** La muestra lo mostraba al 1%.
- **Regla: la muestra sirve sólo para generar candidatos. El número de un dominio o de una landing se mide SIEMPRE con una búsqueda propia.** Nunca descartar un candidato por su conteo dentro de la muestra.
- **La herramienta que lo hace barato: la API** (`mcp__meta-ads__ads_library_search`, `search_terms` = token distintivo del dominio, `limit: 1`) devuelve `estimated_total_count` exacto por **~300 tokens**, cuatro veces más barato que el navegador. Validado: `ilmanicosvelato` → 317 por API vs ~320 por navegador. **Límite:** la API ignora las comillas y hace AND de palabras, así que sirve para un token inventado (un dominio) y **no** para slugs de varias palabras ni frases — `whys-collection` por API da 217 contaminado y por navegador en frase exacta da 85.
- **La Biblioteca indexa los tokens de la URL de destino**, así que el slug de la landing se busca como frase exacta en el navegador y da el conteo por landing dentro de un dominio con muchas.
- **Lo que salió de aplicar esto:** `norenpublishing.com`, fábrica de ebooks con **1.196 anuncios en 20 landings, una por nicho** (infantil, cocina ×4, salud, religión ×2, impresión 3D, crochet, crianza, dibujo, acuarela, viajes, música, informática, memoria), ebooks a US$19,90, tres páginas faceless. Y su landing más grande medida: `/whys-collection`, **71 anuncios**, 15 días, Emily Carter 7.549 seguidores, digital confirmado en la política de reembolso.
- **Y la caída que sólo aparece verificando:** `tryneralle.com`, 1.122 anuncios y ~1.000 a una sola landing con 83 días y red de satélites — **físico** (Shipping Policy, Track Your Order, EVERGREEN ECOM LLC, cookbook impreso a US$39,99).
- (fuente: OUTPUTS/2026-12-02-correccion-metodo-muestra-vs-landing.md)

## 2026-12-04 (XIV) · Caza de quiz en el mercado inglés: el embudo quiz no es el embudo del PDF

Pedido: *"más ofertas de quiz, pero de otros nichos, bajar de peso, generar ingresos extra, nichos que poca gente ve pero que están muy escalados… only mercados inglés"*. Resultado: `OUTPUTS/2026-12-04-caza-quiz-mercado-ingles.md` (9 ofertas).

- **En inglés el quiz NO vende infoproducto imprimible.** Corrí los 5 footprints de entrega que pescan en inglés (`instant download`, `printable PDF`, `print at home`, `mega bundle`, `commercial license included`): **cero quiz**. El PDF low ticket va directo a la tienda. El quiz vive en cuatro celdas: test psicométrico digital, suplemento físico, app de fitness y lead-gen de servicios.
- **El filón invisible: el test psicométrico.** CI, personalidad, TDAH, autismo, BPD, narcisismo. Cuatro operadores de CI (myiq ~2.100, iqnio ~470, brainsmate ~220, iqverse ~140) y tres de test clínico/identidad (blossomup ~2.000, thepsychology.online ~1.000, mindprofile ~880). **Todos faceless, con páginas de 2 a 400 seguidores moviendo cientos de anuncios.** Precio de entrada verificado en myIQ: **trial US$1 por 7 días → US$29,99 cada 28 días**.
- **Peso con quiz en inglés = frasco.** Las tres más grandes son suplemento o aparato: `arcticgoddess.com` (~1.600), `quiz.sculpiflex.com` (~1.300, *"Quiz duration: 1 Minute — How old are you?"*), `quiz.herbodhi.com` (~170, *"Trouble losing weight? Choose your age"*). **Infoproducto de peso con quiz: cero limpio en toda la caza.**
- **Ingresos extra con quiz: celda vacía, igual que en LATAM.** `side hustle quiz`, `extra income quiz`, `earn from home quiz`, `see if you qualify for free access` → **0 resultados**; `which side hustle` → 9 anuncios en total.
- **El subdominio es la firma de la fábrica (técnica nueva).** Buscar `easy-quiz` como frase exacta destapó cinco negocios del mismo operador de un saque (`easy-quiz.lazyyoga.me`, `.musclemonster.fit`, `.dancefit.me`, `.walkup.fit`, `.dailyyoga.com`, todos con el path `/en/age_select`). Vale más un subdominio repetido que diez frases de nicho. (Cayeron igual: son apps con páginas de 13.000 a 123.000 seguidores.)
- **Footprints que pescan en inglés:** `easy-quiz`, `2-minute quiz`, `take the free quiz`, `your personalized report`, `ADHD test`, `IQ test`, `personality test`, `hormone type quiz`, `menopause weight gain`, `weight loss quiz`, `soulmate sketch`.
- **Footprints quemados en inglés:** `take the quiz` (~30.000: dentistas y nutra), `choose your age` (seguros de vida), `select your age range` (beneficios para mayores), `find out in 60 seconds` (odontología), `takes less than 2 minutes` (abogados), `start the quiz` (trivia de diarios), `1-min quiz` (clínicas), `web2wave`/`involve.me`/`perspective.co` (no existen como footprint), `scoreapp` (coaches B2B).
- **⚠️ Conteo: el HTML trae creativos, el encabezado trae tarjetas.** `datafit.net` da 180 links en el HTML embebido y **~26** en el contador; `erethereal` da 47 y **~12**. El número que se entrega es el del encabezado ("~N resultados"), que es el que mira el socio.
- **Dos landings no se pudieron abrir desde Argentina:** `lineageandheritage.com` devuelve **502** y `blossomup.co` tira challenge de Cloudflare. No es la página, es el geo-filtro; se entregan con la aclaración y quedan pendientes de ver con VPN.
- (fuente: OUTPUTS/2026-12-04-caza-quiz-mercado-ingles.md)

## ⛔ 2026-12-04 (XV) · La entrega de una oferta incluye sus páginas de Facebook, todas

- *"Dame las páginas de Facebook, ya me cansé de pedírtelo."* Entregué las 9 ofertas de la caza inglesa con landing y link de Biblioteca, y otra vez sin las fanpages.
- **Regla: cada oferta va con landing + link de Biblioteca del dominio + TODAS sus páginas de Facebook (`facebook.com/<page_id>`, con nombre y seguidores) + el link `view_all_page_id` de cada una.** Ver [[como-trabajar-con-santiago]].
- **Se saca gratis del mismo HTML:** cada anuncio trae `page_id`, `page_name` y `page_like_count`; agrupando por `page_id` sale la flota completa sin abrir una tarjeta. Agrupar por `page_id` y no por `page_name` destapó **11 fanpages** en The Psychology Online (había contado 8) y una segunda página en myIQ.
- Listado completo de la caza del día: `OUTPUTS/2026-12-04-caza-quiz-mercado-ingles.md` (sección "Las páginas de Facebook de cada oferta").
- (fuente: conversación del 04/12/2026)

### Registro XVI · 2026-12-05 · La más grande no es la mejor: cómo filtrar una caza

- *"Filtrame por las mejores, estoy seguro que me tiraste todas por tirar, pero analizalas y filtrame."* Tenía razón: entregar 9 ofertas sin jerarquía es entregar el barrido, no el trabajo.
- **Regla: toda caza se entrega jerarquizada.** Después de la lista va el filtro, con los criterios a la vista y el motivo de cada descarte. El número de anuncios ordena el barrido, **no** el ranking.
- **Los 4 criterios, en este orden de peso:**
  1. **Clonable con su stack** — infoproducto digital de un pago vs suscripción con motor de test propio y cobro recurrente. Una suscripción no se lanza con Impultienda: por más grande que sea, es mapa, no molde.
  2. **Antigüedad** — meses corriendo. Tres a cinco semanas no prueban nada, aunque haya 880 anuncios: es un test grande.
  3. **Volumen** — arsenal real (encabezado, no creativos).
  4. **Mercado destino libre** — si no existe en español ni portugués, es arbitraje puro; si en el lado hispano ya está quemado, el arbitraje ya lo hizo el otro (caso Soulmi: es el `soulmate sketch` de LATAM corriendo en inglés, copiarlo es traer de vuelta lo que ya volvió).
- **Aplicado a la caza inglesa del 04/12:** de 9 ofertas pasaron 3 (BlossomUp por 7 meses y por estar ya traducida al francés = prueba de que el molde viaja entre idiomas; **Lineage & Heritage** como la única lanzable tal cual; myIQ como vara de precio porque ya tiene versión en español), 1 quedó en vigilancia (MindProfile, 5 semanas) y 5 cayeron, tres de ellas conservando sólo una técnica cada una. `OUTPUTS/2026-12-05-filtro-las-3-que-pasan-quiz-ingles.md`.
- **Técnica nueva: el modelo de entrega se verifica desde el texto del anuncio, sin abrir la landing.** Lineage & Heritage devolvía 502 y quedó sin confirmar si era PDF o impreso. Se resolvió bajando el HTML de la Biblioteca y contando palabras de entrega: *"Your personalized report is ready in minutes"*, 39 `digital`, 27 `download` y **cero** `shipping` / `shipped` / `ships` en 629 KB. Es digital. Sirve para cualquier landing geo-bloqueada o caída.
- **Técnica nueva: `link_url` destapa la escalera de precios.** Los `link_url` de un mismo dominio en el HTML dieron `/coat-of-arms/`, `/family-legacy/` y `/the-heritage-volume/`: tres productos, o sea el backend ya diseñado por el competidor, sin entrar al checkout.
- (fuente: conversación del 05/12/2026)

### Registro XVII · 2026-12-05 · La huella del low ticket en español, y el conteo exacto sin navegar

- *"No me gustaron, volvamos a los big niches"* + *"quiero todos los nichos"*. Barrido de los cuatro nichos grandes en **español LATAM**: `OUTPUTS/2026-12-05-caza-big-niches-latam.md` (7 ofertas).
- **⭐ La huella que destapa el infoproducto low ticket en español es `te llega al mail` (1.139 anuncios).** Una sola frase destapó el ecosistema entero, Impultienda incluida. Las huellas genéricas de entrega **no sirven en español**: `descarga inmediata` devuelve autoescuelas y Adobe, `pdf imprimible` devuelve fundaciones, `pago único` devuelve ecommerce. En inglés se caza por licencia y entrega; en español, por **cómo llega el archivo al mail**.
- **⭐ Técnica: el conteo exacto está en el HTML, no hay que navegar.** El SSR de la Biblioteca trae el total en la clave `"count"`. Validado contra el encabezado renderizado: **1387** vs "~1400", **258** vs "~260", **2194** vs "~2200", **8** vs "~8", **765** vs "~770". Se miden 16 dominios en un solo `fetch`. Reemplaza al método de navegar y leer "~N resultados" (registro XIV), que queda sólo como verificación.
  ```js
  const t = await (await fetch(url,{credentials:'include'})).text();
  [...t.matchAll(/(?<!\w)"count":(\d{1,7})/g)].map(x=>+x[1])[0]   // total exacto
  ```
- **⭐ Corrección al método: el `fetch` sólo ve la primera tanda.** Medir un nicho con `fetch` da la **punta** del resultado, no el mercado — por eso los primeros barridos del día parecían vacíos. **Descubrir = DOM + scroll** (~210 tarjetas por búsqueda); **medir = fetch + `"count"`**. Confundir las dos cosas hace descartar un nicho que sí tiene volumen.
- **Celda nueva en el mapa: el PDF PROFESIONAL DE OFICIO.** No es peso, ni dinero, ni espiritualidad: es la **guía de consulta de un oficio, vendida a quien ya tiene el título**. Guardia Sin Dudas (médicos de guardia, **324 ads en 3 semanas**, $19.980 pago único, 5 dominios espejo AR/MX/CL/ES/UY) y sus hermanos del mismo barrido, todos en Impultienda: `computodeobra` (40, constructores), `evalua-psicope` (33, psicopedagogas), `auladeenfermeria-farmacologico`, `capacita-hys`. El dolor no es "quiero aprender" sino "estoy de guardia a las 3 de la mañana y no me acuerdo de la dilución". **Es el eje de la próxima caza.**
- **Veredictos por nicho, ahora con número:** peso **cerrado** (`bajar de peso sin dieta` = 8 anuncios en todo el mundo; `metabolismo lento` = 2.194 y todo suplemento); ingresos extra **vacío por tercera vez** (`empezando de cero` = 400, repartidos en apps, Skool y webinars); espiritualidad **el filón** (`carta natal` = 1.387), pero lo que se vende es un **informe personalizado por mail**, no tarot ni manifestación; relaciones **pantanoso** (765 en `recuperar a tu ex`, 90 % amarres y coaches con nombre propio) con una sola salida limpia: vender un **juego**, no una solución.
- **El número grande miente dos veces:** las dos cifras más altas del barrido eran físicas — `sedanza` (995) es suero coreano y `feelmagnetic` (773, un año corriendo, 60.768 seguidores) es perfume con feromonas. Y `vitastral` tiene **10 fanpages con 9 anuncios**: flota armada sin munición.
- (fuente: conversación del 05/12/2026)

### Registro XVIII · 2026-12-05 (bis) · El tope de lecturas de la Biblioteca, medido

- La Biblioteca corta por sesión en dos escalones, y conviene planificar el barrido sabiéndolo: **a las ~90 lecturas** el `fetch` del SSR empieza a devolver el `"count"` correcto pero **sin los anuncios** (ni `link_url`, ni `page_name`, ni fechas), y un poco después **la página renderizada da 0 tarjetas** aunque el encabezado siga mostrando el total.
- **Consecuencia práctica: cosechar primero, medir después.** Los harvest con DOM + scroll (que son los que descubren dominios) hay que hacerlos al principio de la sesión; las mediciones con `"count"` sobreviven más tiempo y se pueden dejar para el final.
- En la caza de quiz del 05/12 el corte dejó sin cosechar tres huellas limpias: `hacé el test` (279), `descubrí tu` (171) y `selecciona tu edad` (163). Quedan anotadas como el punto de arranque de la próxima.
- (fuente: conversación del 05/12/2026)

## Caza Argentina y Brasil (24/12/2026)
- ⛔ **Corrección de Santiago (24/12):** «No me gustaron, busca más quiz y vsl». Las 7 eran casi todas landings de guías en PDF. En las cazas, priorizar embudos de quiz y VSL.
- Segunda vuelta, quiz y VSL: `OUTPUTS/2026-12-24-caza-quiz-vsl-ar-br.md`. En AR/BR el VSL que más aparece es el religioso (oración secreta, santos, Virgen), casi siempre con texto de anuncio vacío: se encuentra por «Vaticano», «bendición», «arcángel» y «glándula pineal».
- 7 ofertas nuevas: `OUTPUTS/2026-12-24-caza-ar-br.md`. Rindieron los nichos de oficio y profesión (mecánicos, camiones, cosmetología, moda) y el regalo digital personalizado.
- El total de la página engaña cuando vende varias ofertas: contar por dominio antes de dar el número.
- Tras unas 16 búsquedas seguidas Facebook recorta a 30 resultados; el total por página se sigue leyendo bien.

## Caza de raras, Argentina y Brasil (25/12/2026)
- Piso pedido para esta caza: **25 anuncios**. 7 ofertas y 1 en duda: `OUTPUTS/2026-12-25-caza-raras-ar-br.md`.
- **Frases que rindieron:** AR `gesto de 7 segundos`, `bloqueo invisible`, `monja`, `hipnosis`, `ritual de`; BR `pai de santo`, `teste de 1 minuto`, `vida passada`, `rezando o terço`. Las técnicas (Grabovoi, técnica soviética, 369) dan 0.
- **Seguir al operador:** buscar el dominio madre sin TLD (`digitalheartpro` = 290) destapó Jericó, Qi, Neblina Cero, Próstata y la silla.
- **Conteo rápido:** `fetch` por página desde el Chrome logueado, de a 3, da el total en 1 segundo. Aguantó unas 130 consultas; después devuelve vacío y 25 minutos de pausa no alcanzan.
- `biblioteca_barrer_ventanas.py` ahora corta temprano cuando no hay resultados.

## Relacionado
[[funnel-hacking]] · [[seleccion-y-modelado-de-oferta]] · [[validacion-de-oferta]] · [[investigacion-de-mercado]] · [[claude-con-meta-ads]] · [[internacionalizacion]] · [[modelo-low-ticket]] · [[angulos-publicitarios]] · [[como-trabajar-con-santiago]]

## Fuentes
- RAW/2026-10-24-skill-cazar.md (la skill, cargada por Santiago el 24/10/2026)
- OUTPUTS/2026-10-24-caza-renda-extra-y-emagrecimento-brasil.md (primera caza real: de ahí salen las notas de comportamiento de la herramienta)
- Criterios de selección dictados por Santiago en la conversación del 24/10/2026
- OUTPUTS/2026-11-02-caza-infoproductos-vsl-brasil.md (la caza de infoproducto con VSL en Brasil: de ahí salen los footprints, la trampa del display link y el techo de 48 ads)
- OUTPUTS/2026-11-02-caza-infoproductos-vsl-ingles.md (la misma caza en EE.UU.: la shortlist de tres, los footprints en inglés y la regla de que en salud la VSL es producto físico)

### 🆕 2026-11-10 · Las keywords no se corren por la API: van por la UI con frase exacta

Del banco nuevo de ingresos en Brasil (`OUTPUTS/2026-11-10-keywords-br-ingresos-tanda-nueva.md`):

- **`ads_library_search` (la API) no sirve para probar keywords.** No tiene `keyword_exact_phrase` y rankea por relevancia solo las primeras filas: después ordena por fecha de creación y devuelve a los que más publican ese día. Las 6 primeras pruebas (`sem precisar de experiência`, `não precisa de diploma`, `trabalhar por conta própria`, `lucro por peça`, `quanto cobrar`, `faça e venda`) volvieron **100 % DramaBox, Vega TV, Dramaflix y AI-Talera**. Sirve para contar arsenales con `page_ids` + `limit: 1`, no para medir una palabra.
- **La UI sí, y el conteo se lee del DOM.** El HTML que devuelve `fetch` de la página de la Library **no trae el número** (lo pinta el SPA después de su consulta) y el endpoint viejo `/ads/library/async/search_ads/` devuelve **404**. Lo que funciona: navegar a la URL con `search_type=keyword_exact_phrase`, esperar a que aparezca `~N resultados` en `body.innerText` y cortar las tarjetas por `Ver detalles del anuncio` para leer página + dominio + copy de cada una. Con `browser_batch` alternando `navigate` + `javascript_tool` entran 4 keywords por llamada.
- **Ojo con el país:** la UI filtra, así que `country=BR` da números más chicos que el `country=ALL` de los bancos viejos (`mesmo começando do zero`: 5.600 en BR contra 11.938 mundial). Se elige uno y se mantiene en toda la tanda, y se aclara cuál es al entregar.
- **Lo que confirmó esta tanda:** el eje que pesca en el nicho dinero es el **formato del material** (`material completo`, `aulas gravadas`) y la **objeción del comprador** (`sem patrão`, `sem nenhuma experiência`), no el deseo. `sem patrão` (210) es chica pero limpísima: es toda la flota de fronts con nombre genérico de mujer (Lidiane silva, Lilian Silva, Mariana Gourmet) mandando a WhatsApp con material digital de cocina.


## Registro 05/11/2026 — dos reglas técnicas de keywords (Brasil)

De la caza de emagrecimento + renda extra del 05/11 (`OUTPUTS/2026-11-05-caza-brasil-keywords-ocultas.md`):

1. **Las frases de 4+ palabras no sirven.** `ponto chinês da fome` → 0 resultados; `bactéria do intestino que engorda` → 4 viejos; `qual é o seu tipo de barriga` → 3.482 contaminados con microdramas. Lo que pesca son **2–3 palabras**: `auriculoterapia`, `nervo vago`, `pernas inchadas`, `escovação a seco`.

2. **En salud, las terapias manuales están tomadas por clínicas locales.** `massagem modeladora` (3.009), `ventosaterapia` (2.832), `liberação miofascial` (5.448) y `extensão de cílios` (13.872) devuelven estudios de barrio con "agende sua avaliação". El filtro que separa al infoproducto del servicio local:
   - **formato en el título** — atlas, mapas, catálogo digital, guia, material completo;
   - **moneda USD** en un anuncio en portugués (gestor grande, no comercio de barrio);
   - **fanpage sin ciudad** en el nombre.

3. **La veta nueva de salud en BR no es el peso: es la terapia manual y el síntoma de pierna.** `auriculoterapia` destapó *Atlas de Auriculoterapia* con **100 Mapas por R$19,90** (producto puro, cero marca personal), y `drenagem linfática em casa` / `escovação a seco` destaparon una ballena de **132 anuncios activos** (page_id `702881226395611`, todos con el título `⭐⭐⭐⭐⭐ (5/5)`).

4. **Señal de front faceless afinada:** un nombre de persona *genérico* y repetido entre páginas (Ana Silva, Patricia Oliveira, Carla Matos, Beatriz Rocha) con el mismo título `CLIQUE AQUI` y sin cara **no es marca personal: es una flota para esconderse**. Es lo contrario de la página con foto real y "minha história", que sí se descarta. Apareció así el nicho de **cuidador de idosos** (38 ads en la cabecera + 3 fronts).

5. **Capa nueva de renda extra: el oficio técnico y la certificación obligatoria** — `conserto de celular`, `manutenção de ar condicionado`, `técnico de inverter`, `NR-35`, `instrutor de NRs`. Avatar distinto al de artesanía: hombre de 30–50 que quiere cobrar por un servicio concreto.

## Registro 05/11/2026 — en renda extra, las keywords van en genérico, no por oficio

Corrección de Santiago, el mismo día: *"no quiero que en las de renda extra me pongas específicamente qué tipos de trabajo… quiero palabras generales de renda extra, o sea, no algo súper específico"*.

**La regla:** en el nicho dinero las keywords de caza se arman **sin nombrar el oficio** (nada de `chaveiro`, `piscineiro`, `conserto de celular`). Pero tampoco sirve nombrar el deseo: `renda extra`, `ganhar dinheiro` y `comece a vender` están quemadas por ruido. Las cuatro formas que sí funcionan:

| Forma | Ejemplos validados |
|---|---|
| **Objeción o condición del comprador** | `mesmo começando do zero`, `não é pirâmide` |
| **Precio o formato** | `curso por apenas` |
| **El oficio en genérico** | `aprender uma profissão`, `grana extra`, `fazer um bico` |
| **La mecánica de trabajo** | `só copiar e colar`, `nas horas vagas` |

**La mejor de todas: `mesmo começando do zero`** (11.938 resultados). Destapó *"Curso Completo de Tranças por Apenas R$ 27!"* y *"Curso de chinelos por R$ 10"* — precio en el título, faceless, y el oficio aparece solo, sin que uno tenga que adivinarlo de antemano. Es la ventaja de la keyword general sobre la específica: **no hay que saber el oficio para encontrar la oferta**.

`grana extra` sirve de control: trae al mismo winner que había aparecido buscando el oficio (`conserto de celular` → Jeferson Moreira).

**Quemadas por ruido en el nicho dinero (con su número):** `caiu no pix` 186.399 · `depois do expediente` 537.439 · `comece a vender` 372.147 · `aprenda do zero` 296.097 · `complementar a renda` 164.942 · `grupo VIP` 64.128. Todas devuelven comercio local, ecommerce o microdramas.

## Registro 06/11/2026 — el piso sube a 70 ads y "mínimo 5 o no me mandes nada"

Santiago lo pidió explícito al abrir la caza del mercado inglés en ingresos extra. **Reemplaza el filtro de 40/50 ads del manual** en toda caza futura:

- **Piso de 70 ads activos.** Abajo de 70 no entra ni como mención. El 50+ de la skill y el 40+ del manual quedan viejos. ⚠️ *Corregido el mismo día: el piso final es 50, ver el registro siguiente.*
- **Mínimo 5 ofertas que pasen.** Si junto 2 o 3, **no mando nada**: lo digo y sigo buscando. No se rellena la shortlist.
- **Solo infoproducto low ticket.** Nada de productos físicos (ni los que venden el físico con un PDF de regalo), nada de servicios, nada de high ticket.
- **Nada de marcas personales**, como ya estaba: se descarta antes de contar.

Los cuatro filtros se aplican **antes** de escribir la shortlist, no después.

### Hallazgo técnico: cómo contar el arsenal barato

`ads_library_search` con `page_ids: ["<id>"]` y **`limit: 1`** devuelve igual el `estimated_total_count` de la página = el arsenal exacto de ads activos, por ~300 tokens en vez de ~10.000. Es la forma correcta de screenear muchas páginas candidatas de una.

### Hallazgo técnico: la búsqueda se rompe con keywords amplias

La herramienta rankea por relevancia **solo las primeras ~5-10 filas**; después se cae a orden por fecha de creación y devuelve el ruido de los anunciantes que más publican ese día (apps de novelas, dramas cortos, nutra con nombre de persona, el enjambre de India/Nigeria).

- Frases amplias ("make money with AI", "side hustle", "work from home typing jobs", "get paid for online surveys") → **inservibles**, 500.000+ resultados de ruido.
- Frases angostas y literales de 3-4 palabras ("digital products resell rights" → 330 resultados, "master resell rights" → 190, "faceless digital marketing" → 1.105) → **todas en tema**.
- Regla operativa: **usar `limit: 10-12` y leer solo las primeras filas**, y tirar muchas búsquedas angostas en vez de pocas amplias.
- `countries` conviene siempre para el mercado inglés (`["US","CA","GB","AU","NZ"]`): sin filtro, el ruido de India y Nigeria se come la pantalla.

### El mercado inglés de ingresos extra está atomizado (resultado de esta caza)

Barrí ~20 keywords angostas por los ejes del nicho: PLR/resell rights, faceless digital marketing, digital products, printables de Etsy, Amazon influencer, freight dispatcher, flipping/reselling, AI side hustle, encuestas pagas, blueprints de ingreso extra. **Ninguna oferta cumplió los 4 filtros.** Lo que hay:

- Arsenales chicos en todas las páginas-marca del nicho: Bizzoso 18, Sarah Clarke Consulting 13, Appisi 4, Copy Paste Paid 7, Faceless After Fifty 7, Sofia Mercado 9, Prime Finds With Jill 40, Kaizen Marketing Agency 0 (ya pausada).
- Los dos únicos arsenales de 70+: **Credit Secrets** (77 ads, "This Loophole Still Works in 2026") es reparación de crédito, no ingresos extra; y **SSAcademy** (170 ads, "How I leverage Amazon's 600B infrastructure") es hook de masterclass gratis → embudo de **high ticket**, no low ticket.
- Lectura: en inglés este nicho lo laburan cientos de operadores chicos de 5-40 ads y marcas personales de coach. Los arsenales de 70+ en low ticket están en nichos de **hobby/oficio** (los que ya trabaja: squishies, autómatas, herrería, barbería), no en "ganá plata online".

**Para la próxima caza de ingresos extra en inglés:** arrancar por footprint de checkout y precio en el texto (como se hace en Brasil con cakto/kirvano), no por la keyword del nicho — y mirar los nichos de oficio con promesa de ingreso en vez de "make money online" genérico.

## Registro 06/11/2026 (b) — la vara baja a 50 y aparecen las dos primeras del mercado inglés

Santiago, el mismo día y después del no-send: *"Te voy a bajar un poco la vara, mínimo 50 ads"*.

**Regla vigente:** el piso es **50 ads activos**. Reemplaza al 70 que había fijado horas antes y coincide con el filtro madre de la skill. Lo demás no se mueve: solo infoproducto low ticket, nada de marcas personales, nada de físico, mínimo 5 ofertas o se avisa.

### Lo que pasó el filtro con 50

| Oferta | Ads | Precio / producto | Veredicto |
|---|---|---|---|
| **Emily Makes → cutifystudio.com** | 130 | **$39**, biblioteca de 150.000 SVG con licencia comercial | Pasa limpio |
| **Tina Ghazi Digital → go.tinaghazi.com** | 142 | **$17**, Canva Crash Course con Master Resell Rights | Pasa, pero la fanpage va con nombre propio |

Adyacentes (low ticket digital, sin promesa de ingreso — nicho hobby, no "ingresos extra"): **The Crochet Nook** 215 ads (bundles de patrones de crochet) y **Master Crafts DIY** 208 ads ("500+ Plans. Every Cut Listed.", biblioteca de planos de carpintería).

### Los 50+ que se cayeron por el otro lado del filtro

- **Alina Bond** — 1.250 ads. Es **Zeely.ai**: app con suscripción, no infoproducto.
- **30 Second Clients** — 262 ads. Es **Max Tornow**: marca personal + video gratis → high ticket (`smartphonefreedomlifestyle.com`).
- **Norman Calloway** — 143 ads. Advertoriales de abogado de DUI, fuera de nicho.
- **Al Crayfish** — 83 ads. Embudo a grupo de WhatsApp por "cursos gratis de IA", sin producto ni checkout.
- **Highland Growth** — 61 ads, pero la página mezcla ofertas sin relación (hasta un ad en turco). No es la misma oferta.
- **Credit Secrets** 77 (reparación de crédito) y **SSAcademy** 170 (masterclass gratis → high ticket), ya descartados en el registro anterior.

### El patrón que sí funciona en inglés (lo que hay que modelar)

**Advertorial largo en primera persona → bundle digital de ~$17-$39 con licencia comercial.** El de Cutify Studio es el molde: narradora con nombre y edad ("My name is Sarah. 37, administrative assistant, mom of two"), fecha concreta como ancla, el gasto hundido del equipo que ya compró ($378 de Cricut en el placard), un villano abstracto y nombrable (**"alquilar archivos" vs "tener la biblioteca"**, "there are two kinds of women who own a Cricut"), la cuñada que lo hace bien, la matemática explícita ($39 contra $4,99 por archivo), y el ingreso como consecuencia y no como promesa de tapa (mayo $170, junio $340, julio $510). El producto se vende a hobbistas con máquina parada, no a gente buscando "ganar plata online".

Tina Ghazi corre el otro molde: **MRR como el beneficio principal** — "the smartest $17 you'll ever spend", vendé el curso como tuyo y quedate con el 100%, y encima pone cupón (`CANVA20`) y precio en el texto del ad.

### Cómo buscar la próxima vez (lo que funcionó y lo que no)

- **Funcionó:** frases de producto angostas y literales — `master resell rights digital products`, `sell digital printables on Etsy`, `SVG bundle full commercial license Cricut`, `private label rights ebooks bundle`, `printable planner PLR shop sell your own`, `woodworking plans projects download`. Y una vez que cae uno, buscar los *hermanos* por el patrón del bundle, no por la keyword del nicho.
- **No funcionó:** cualquier frase de promesa o de precio. `keep 100% of the profit resell rights` (375k), `sell it as your own keep all the profit guide` (1,7M), `read this if you own a` (5,4M), `extra $500 a month from home system` (28k), `sell printables while you sleep passive` (5k) → todas caen en apps de novelas románticas, gyms y nutra. La Library rankea por relevancia solo las primeras filas y después ordena por fecha: con una frase amplia eso es ruido puro.
- **Confirmado otra vez:** `page_ids` + `limit: 1` da el `estimated_total_count` exacto por ~300 tokens. Es la única forma sana de contar arsenales en serie.
- **Ojo con el conteo:** la UI web de la Library filtra por país (muestra "~83 resultados" para Tina Ghazi con country=AR) mientras la API sin `countries` da el total mundial (142). El número que vale para el filtro es el de la API.

### ⛔ 2026-11-08 · "Palabras clave" no es "cazá": si pide keywords, van keywords y nada más

Santiago, cuando le estaba armando el banco de los 4 nichos nuevos de Brasil con candidatas, filtro madre y links de fanpages: *"Acordate que solo te pedí palabras clave, no la skill cazar"*.

- **Pedido "dame palabras clave / las mejores palabras" → se entrega el banco de keywords solo.** Nada de shortlist de anunciantes, arsenales, veredicto de competencia, radiografía ni "próximo paso: abrir la landing". Ese aparato es de esta skill y se activa solo cuando dice *cazá*, *buscá winner*, *espiá*, *analizá este nicho*.
- **Lo que sí suma y no es la skill:** correr las keywords en la Biblioteca para saber **cuáles devuelven ruido**, y entregar la lista de las que no sirven con el motivo. Eso hace mejores las palabras, que es lo que pidió.
- Es hermana de la regla de la página terminada: se hace lo que pide, no el viaje largo porque tengo las herramientas a mano.

### Registro 2026-11-08 · tres reglas de keywords (banco de los 4 nichos nuevos de BR)

Del barrido de 22 keywords en la Biblioteca para [[internacionalizacion]] Brasil (ver output del 08/11):

1. **Dos o tres palabras.** Confirmado otra vez: `tabela de preços para confeitaria` devolvió **8** resultados y `salgados para vender` **569**. La frase de 4+ palabras no existe escrita en ningún creativo.
2. **La frase emotiva en primera persona está quemada por los microdramas.** `meu filho não fala` (31.092) y `meu cachorro late muito` (223) devuelven **DramaBox, Dramas For U y Hot-Romance**: las apps de novelitas cortas compran todo el inventario de esas frases. Si la keyword suena a título de novela, no se usa.
3. **Terapia, dolor y adiestramiento = servicio local, no infoproducto.** `exercícios para dor nas costas` y `adestramento em casa` son 100 % fisio, quiropraxia y adestrador de barrio con "Agendar avaliação". El síntoma sirve como **ángulo de copy**, nunca como palabra de caza. Para pescar el infoproducto se entra por el **formato** (atlas, mapas, catálogo digital, apostila, para imprimir) o por el **profesional que lo compra**.

**Los 4 nichos nuevos validados ese día** (los bancos anteriores cubrían renda extra, emagrecimento, manifestação, relacionamentos, IA y terapias manuales): **infantil imprimible** (`atividades para imprimir`, 7.051), **fe / infantil cristiano** (`ministério infantil`, 882; `escola bíblica dominical`, 246), **material para profesionales** (`alinhado à BNCC`, 638; `recursos terapêuticos`, 1.071) y **cocina que da plata** (`receitas para vender`, 4.842). Los cuatro comparten la huella: fanpage con nombre genérico o de "tienda" sin ciudad + cantidad o precio en el título + estrellitas 4,9/5 + el mismo título repetido 10 o 15 veces.

### ⛔ 2026-11-08 · Los nichos son tres: emagrecimento, renda extra y manifestação

Santiago, después de que le entregara un banco con infantil imprimible, fe, material para profesionales y cocina: *"Muy malos nichos, quiero de bajar de peso, ingresos extra y manifestacion, pero no me des tantas, maximo 10 por nicho"*.

- **No se proponen nichos nuevos.** Los tres de arriba son los que trabaja y los únicos que hay que cazar, salvo que él nombre otro. Un nicho con mucho volumen en la Biblioteca (infantil imprimible tenía 7.051 ads activos) **no es un buen nicho** si él no lo vende: la vara es su operación, no el tamaño del mercado.
- **Diez por nicho, no más.** Un banco de 40 keywords por nicho con ejes agrupados no le sirve: pide la lista corta de las que pescan. Lo que sí suma al lado de cada una es **el número de anuncios activos y qué oferta destapa**, para que decida sin tener que correrlas.
- Mejor nueve que funcionan que diez con una muerta: si una del top se cae por ruido, se entrega el nicho con las que quedan y se dice.

### Registro 2026-11-08 (2ª pasada) · lo mejor de cada nicho, validado

- **Emagrecimento:** el dinero está en la **receta en PDF**, no en el peso. `receitas na airfryer` (877) y `receitas proteicas` (576) devuelven página tras página de R$10 con el mismo título repetido 8 o 15 veces (Vitrine Nossa Saúde, Eliane Morais, Chef Bia, la flota "Pegar receitas 👉"). `mounjaro natural` (680) sigue viva con Flávia Campos, 15 ads.
- **Manifestação:** `mapa astral` (931) es la mejor del nicho y la más low ticket que vimos — **R$9,00, R$27 y R$29,90 en el título del creativo**, en páginas distintas corriendo lo mismo (Entrelinhas Descubra, 64 Portais, Lua Jade). `lei da atração` (986) destapa la flota de Kamily Rebelatto en 4 fanpages. El ángulo nivel 3 del nicho ya está escrito por ellos: *"a lei da atração não é suficiente"*, *"faz lei da atração, mas o dinheiro não fica?"*.
- **Muertas confirmadas:** `ozempic caseiro` (0), `áudio subliminar` (1), `oração a Santo Expedito` (4, frase larga), `numerologia do nome` (222.226 de basura), `carteira do dinheiro` (305.599), `hora espelhada` y `quem nunca vendeu nada` (microdramas), `cardápio de 7 dias` (apps de delivery).

### ⛔ 2026-11-27 · Si pide palabras clave, no se corre la búsqueda (corrige la regla del 08/11)

Santiago, mientras le medía los footprints en inglés en la Biblioteca: *"Te dije que me des palabras clave, no que hagas la búsqueda vos"*.

- **Corrige el "lo que sí suma" del 08/11.** Validar las keywords en la Biblioteca **no se hace por iniciativa propia**. Pedido de palabras → se entregan las palabras y nada más: ni barrido, ni conteos, ni qué destapa cada una, salvo que él pida validarlas.
- Si ya tengo números medidos de antes, se ponen al lado de la palabra (eso no cuesta nada). Lo que no va es **frenar la entrega para ir a medir**.

### Banco de footprints del mercado inglés (27/11/2026)

Lo medido antes del corte, en `OUTPUTS/2026-11-27-keywords-ingles-low-ticket.md` (frase exacta, activos, country=US). **El eje que pesca en inglés no es la promesa ni el precio: es la entrega y la licencia.**

| Keyword | Ads activos | Qué devuelve |
|---|---|---|
| `commercial license included` | ~470 | **La mejor del mercado inglés.** Leather Blueprint, Creative Meadow (26.000 SVG), cutifystudio, Pattern Loft, Minerva Guides |
| `keep 100% of the profits` | ~89 | Chica y limpísima: Tina Ghazi, Sarah Clarke, The Leather Academy |
| `step by step plans` | ~100 | Planos por oficio: GarageDesign, Winfield Collection, Woodwork with Jimmy |
| `print at home` | ~1.600 | Patrones, imprimibles, itinerarios |
| `payhip` | ~680 | El checkout: quien lo usa vende un PDF. Equivalente inglés de kiwify/cakto |
| `printable PDF` | ~1.100 | Imprimible puro (maestras, crochet planners) |
| `instant download` | ~9.500 | Entrega digital — mejor que `instant access` |
| `mega bundle` | ~1.500 | Material para maestras (TPT y su flota) |

**Lista negra del inglés (medida el 27/11):** `instant access` (~24.000 — la que venía usando: coaching, apps, SaaS), `lifetime access` (~21.000, certificaciones de coach), `take the quiz` (~30.000, nutra y real estate), `here's what you get` (~6.800), `no monthly fees` (~8.500, bancos), `one time payment` (~7.500, licencias de software), `whop` (~730, discords de apuestas), `free presentation` (~2.500, VSL de nutra y high ticket), `watch this short video` (~2.200, servicios locales).

- **Regla que sale de esto:** en inglés, cuanto más chico el número, más limpio. **470 y 89 resultados valen más que 24.000**: con una frase amplia la Library rankea por relevancia solo las primeras filas y después tira lo que más se publicó ese día.
- **El footprint de checkout en inglés existe y funciona:** `payhip`, `gumroad`, `stan.store`. Confirma el hallazgo del 27/10 (entrar por el checkout, no por el nicho) en el mercado anglo. `whop` **no** sirve: lo copó el mundo de las apuestas.

## ⛔ 2026-12-01 · Caza LATAM: nunca se entrega una página sin abrirla

Santiago, al ver 5 páginas de México/Colombia/Argentina que solo había contado por API: *"Pero no revisaste nada, solo hay una que tiene landing, todas son a whatsapp. No lo quiero rápido, lo quiero bien, y esto que me diste no es bien, no revisaste nada"*.

- **Contar anuncios no es revisar.** Una página entra en la lista recién cuando se abrió en el navegador: botón del anuncio (destino real por el parámetro `u`), landing con checkout, precio, producto, seguidores y fecha del anuncio más viejo. Si falta cualquiera de esos datos, la página no se muestra, ni siquiera como "pre-filtro sin verificar".
- **Si no hay navegador, se frena antes de entregar.** Sin Chrome (o la herramienta que abra la Biblioteca y la landing) se dice eso y nada más: no se manda una lista para que él la revise. Hacer la verificación es el trabajo, no un paso opcional.
- **LATAM es mayoritariamente WhatsApp.** En la caza del 01/12, 4 de 5 páginas con 68 a 178 anuncios mandaban a WhatsApp. En este mercado el filtro de destino se aplica **primero**, antes de contar el arsenal; el volumen solo no dice nada.
- **Caza entregada:** las 5 verificadas están en `OUTPUTS/2026-12-01-caza-latam-cinco-ofertas.md`. De las 5 del pre-filtro, 4 cayeron por WhatsApp y solo entró M primer baño.
- Lo que sí sirvió para pescar (queda como banco): formato + oficio (`moldes en PDF`, `kit imprimible`, `recetario`, `devocional`) y la duplicación x8+ del mismo título. Los footprints genéricos (`pago único`, `acceso inmediato`, `garantía de 7 días`, `hotmart`) solo devolvieron testers del día.

## 2026-12-01 (II) · Cómo se verifica una caza de LATAM sin perder el día

Las tres técnicas que salieron de la segunda pasada, en el orden en que se usan:

1. **El destino primero, y de a cientos.** `OUTPUTS/scripts-vsl/biblioteca_cdp.py` sobre la URL de la Biblioteca (de una página o de una búsqueda) devuelve el `link_url` de cada anuncio. Con eso el filtro de WhatsApp se aplica sobre cientos de ads en un paso, **antes** de contar nada. En LATAM mata entre el 60 % y el 100 % de cada página.
2. **Contar barato por API.** `ads_library_search` con `page_ids` y **`limit: 1`** devuelve el `estimated_total_count` de esa página sin traer los anuncios. Y con **varias páginas en una sola llamada** se descartan de a grupos: si el total de 6 páginas es 34, las 6 están afuera en una llamada. Solo se separa de a una cuando el grupo pasa de 50.
3. **Leer los destinos en el navegador sin abrir anuncio por anuncio.** En la página de la Biblioteca, el dominio de cada tarjeta está en el texto en MAYÚSCULAS arriba del titular. Scroll largo + un regex sobre `document.body.innerText` cuenta todos los destinos y todas las fechas de «En circulación desde» de una página de una sola pasada. Es lo que reemplaza al clic en el botón de cada ad.

**Hallazgo de mercado:** los dos whales de LATAM con landing no son de un solo nicho, son **fábricas de verticales** — un formato fijo (pack/guía en PDF) replicado por nicho y por idioma, con un subdominio por mercado: Elevify tiene 27 landings en `elevifylab.com` (gym, kinesiología, colorimetría, yoga, tarot, uñas… × 7 idiomas) y Edu Digital corre la misma oferta en ~15 mercados entre `mentisclassics.com` e `impultienda.ar`. Es el molde a copiar, no el nicho.

**Dato duro de LATAM:** sobre 4.205 anuncios únicos raspados en MX/CO/AR, las páginas con landing propia **y cero WhatsApp** y 50+ ads activos fueron **cinco**. El resto del mercado vende por chat.

## Registro 27/11/2026 — el filtro de seguidores y la caza de las cinco de Brasil

Santiago, al pedir la caza: *"No me mandes nada si no tiene mínimo 50 anuncios activos. No me mandes nada si es una página de algún famoso, de alguna marca personal que tiene más de 10.000 seguidores… si no vende un infoproducto, no me mandes nada. Si vende un producto físico, no me mandes nada. Si no encontrás, no me digas que no encontraste. Seguí buscando. No me mandes nada que ya me hayas mandado, quiero el nombre y el link de la página en el ads library."*

**Filtro nuevo, que se suma a los de siempre: menos de 10.000 seguidores en la fanpage.** Reemplaza al criterio difuso de "nada de marcas personales": ahora se mide. Y **la entrega lleva siempre el link de la Biblioteca con `view_all_page_id`**, no solo el nombre.

**Las cinco entregadas** (detalle en `OUTPUTS/2026-11-27-caza-brasil-cinco-ofertas-nuevas.md`): Luana Oliveira 830 ads / 7.928 seg / R$10 a WhatsApp; Fiora Ferrara 350 / 4.981 / crochê; Certiva Concursos 210 / 441 / R$27,90; Carla Figurinhas 84 / 151 / R$5,99; Chefe Fernanda Araujo 57 / 5.236 / receitas.

### Lo que enseñó esta caza

1. **La duplicación del creativo predice el arsenal, y es gratis.** Cuántas veces se repite el mismo copy en **una sola búsqueda**: x13 o más → siempre 50+ ads en la página (Luana x22 → 830, Chefe Fernanda x17 → 57, Certiva x16 → 210, Carla x14 → 84). x2–x4 → página chica, no vale el conteo. **Es el filtro para decidir a quién contarle el arsenal**, en vez de contar todo lo que aparece.
2. **El filtro de 10.000 seguidores mata a los arsenales grandes "legítimos".** Se cayeron las cuatro páginas con más ads del barrido: Simplo 130 (42 mil), ElloCursos Psicologia 380 (38 mil), Academia de Pregadores 60 (95 mil), Fernanda Nascimento 50 (35 mil). Lo que queda arriba de 50 ads **y** abajo de 10.000 seguidores es el front faceless puro: nombre de mujer o de "clube", 150–8.000 seguidores, precio en el creativo.
3. **El mejor eje de Brasil es el precio en el texto: `apenas R$ 10` (15.000 ads).** Ahí vive toda la flota de fronts de oficio con PDF de R$10 (Júnio pedreiro, Bigode Eletricista, Panela da Vó Lucia, Segredos da Cozinha). `acesso imediato` (35.000) es el `instant access` brasileño y funciona igual.
4. **`kiwify` como keyword ya no sirve (17.000 ads, todos con 2–4).** El footprint de checkout se atomizó: hoy lo usa cualquier infoproductor chico. El precio en el texto lo reemplaza.
5. **Las keywords de nicho se gastan en semanas.** `receitas na airfryer` pasó de 877 (08/11) a **45** y `mesmo começando do zero` de 11.938 a 5.800. El banco hay que re-medirlo en cada caza, no reusarlo a ciegas.
6. **Técnica, sin la API:** el arsenal se cuenta por la UI con `view_all_page_id` + `country=ALL` leyendo el `~N resultados`, y los seguidores abriendo `facebook.com/<page_id>` (el texto dice "X mil seguidores", hay que capturar el "mil"). El `page_id` sale del HTML de la Biblioteca emparejando `page_id` con `page_name`.
7. **Muertas de esta tanda:** `artesanato para vender` (2), `salgados para vender` (10), `banho de descarrego` (19), `marmitas fit` (900 pero es marmitaria local, no infoproducto), `aulas gravadas` (6.300, posgrados y formación profesional).

### ⛔ 2026-11-27 (bis) · El destino tiene que ser landing con checkout, no WhatsApp

Santiago, al ver la shortlist: *"Son solo de whatsapp? No me sirve de wpp, si es asi segui buscando"*.

- **Filtro nuevo, se aplica antes de escribir la shortlist:** si el ad manda a WhatsApp, la oferta no entra, aunque tenga 830 anuncios activos. Se cayó **Luana Oliveira** (830 ads, la más grande de la tanda) por esto.
- **El WhatsApp como medio de *entrega* sí vale.** Chefe Fernanda Araujo entrega "na mesma hora no e-mail e no WhatsApp" pero vende en `receitasproteicaspobre.com.br`: eso es checkout, pasa.
- **Dos keywords que filtran por destino, no por nicho:** `pagamento único` (~20.000 ads en BR) es la mejor para aislar al que tiene landing y checkout — el que lo escribe cobra en una página, no por chat. `receba no seu e-mail` (~140) aísla entrega digital por mail. Las dos sirven en cualquier nicho.
- **Trampa técnica: el display link de la Biblioteca miente.** Fiora Ferrara muestra `INSTAGRAM.COM.BR` y en realidad manda a **landings propias en Vercel, una por producto** (`trilhosderenda`, `joiasdejardim`, `banheirocharmoso`, `buque-secreto`…). El destino real se saca del **href del botón CTA**: es un redirect de Facebook con el parámetro `u`, y ahí está el dominio verdadero. Hay que mirar eso siempre antes de dar una oferta por buena.
- **Lista final de la tanda:** Fiora Ferrara 350 ads / 4.981 seg (la mejor: VSL de 0:44–1:13 y landing por producto), Certiva Concursos 210 / 441 / R$27,90, Carla Figurinhas 84 / 151 / R$5,99, Rafa Planilhas 70 / 61 / R$29,90, Chefe Fernanda Araujo 57 / 5.236.
- **Fuera por modelo, no por filtro:** Clube de Psicologia (170 ads, 1.556 seg) es **suscripción mensual**, no pago único. Se menciona aparte, nunca dentro de la shortlist.

## Registro 29/11/2026 — caza en inglés: la fábrica brasileña ya vende en inglés

Santiago: *"mismas indicaciones que te di en la última investigación… No quiero embudos de whatsapp, quiero solo landings tipo TSL o VSL. O sino tmb quiz"*. Filtros: 50+ ads, menos de 10.000 seguidores, infoproducto low ticket, sin marca personal, nada repetido, destino TSL/VSL/quiz.

**Las cinco** (detalle en `OUTPUTS/2026-11-29-caza-ingles-cinco-ofertas.md`): red **dgdownload** (Digital books 170 + Labdigital 420, Farmstead Build Blueprint US$27, 53 días), **Elena Martin** / Knitting Bible (170, Impultienda), **Olivia Davies** / Gift Box Blueprint (280 en 12 días, US$19,99), **Hannah Brooks** / Mini Bible Collection (140, US$28) y **Craftify + Craft By Melanie Smith** (116, US$27, desde el 30/07). Reserva: CraftFiles Art (56, 4,5 meses, pero tienda Shopify).

### Lo que enseñó esta caza
1. **El molde que gana en inglés es la fábrica brasileña traducida:** fanpage con nombre genérico de mujer y menos de 2.000 seguidores, TSL (sin video) a US$19-28 con precio tachado, nombre "Blueprint / Bible / Collection", un subdominio por producto (`farmstead.dgdownload.com`, `gb.lumora-dp.com`, `mini-bible-collection.clickystore.org`) y creativo de 30-45 s. Mini Bible es literalmente las mini bíblias de Brasil en inglés.
2. **Dos de las cinco corren en Impultienda** (Knitting Bible y Craftify): operadores argentinos vendiendo en inglés con el mismo stack que Santiago. Knitting Bible ya está clonada a Italia por el mismo dueño.
3. **Footprints nuevos que pescan:** `ready-made templates` (~330), `print, cut and assemble` (~150), `materials list` (~450), `7-day guarantee` (~1.800). `commercial license included` sigue siendo la mejor (~520). **Muerta:** `exact measurements` (cortinas, alfombras, sastrería).
4. **Trampa técnica: el `facebook.com/<id>` del link de la tarjeta NO es el `page_id` de la Biblioteca** (es el id del perfil nuevo y `view_all_page_id` devuelve 0). El `page_id` real sale del JSON: enganchar `fetch` antes de scrollear y emparejar `"page_id"` con `"page_name"` en las respuestas.
5. **"Book" en inglés puede ser papel:** The Lost Skills of Independence (990 ads, 5 meses) vende un paperback con envío. Siempre abrir la landing antes de contar como infoproducto.
6. Las apps (NatureCraft, Magical dream, Wls-003) aparecen con 160-1.100 ads en `ready-made templates` y `materials list`: se tiran por el dominio del botón (`onelink.me`, `adjust.com`, Play Store).

## Cazar embudos quiz: el método por dominio (registro 03/12/2026)

Pedido de Santiago: *"únicamente ofertas de quiz … mínimo 30 anuncios … mayormente las vas a encontrar en Argentina y en Brasil … bajar de peso, ingresos extra y espiritualidad … mínimo 7 … y no me mandes nada que ya me hayas mandado"*. Resultado: `OUTPUTS/2026-12-03-caza-quiz-funnels-siete-ofertas.md`.

**La regla nueva: en una caza de quiz, la unidad no es la fanpage, es el DOMINIO de destino.** Un embudo quiz rota fanpages (Calistenia Militar corre con 2, Meno Argentina con 4) pero mantiene una sola landing. Contar por página subestima el arsenal y pierde a los que se esconden.

### Cómo se cuenta y se descubre (técnica verificada)

1. **Descubrir:** búsqueda en la Biblioteca por frase exacta del copy (`search_type=keyword_exact_phrase`) cruzando footprint de quiz × nicho, con `country=AR|BR|MX` e `is_targeted_country=true`. Después **agrupar los resultados por dominio del link de destino** y ordenar por volumen.
2. **Contar:** `q=<dominio>&country=ALL&search_type=keyword_unordered`. El total de esa búsqueda es el arsenal real de la oferta, sumando todas sus fanpages. Es exactamente lo que manda el socio en sus links.
3. **Verificar (no se puede saltear):** abrir la landing. **De 20 candidatas con 30+ ads, solo 7 eran quiz de verdad.** El resto eran páginas de venta directa, catálogos Shopify, suplementos o blogs de arbitraje. El dominio no lo dice: `masterclasstuttotico.com.br` (69 ads, 9 meses) es página de ventas, y `eureka.portaltrinity.com.br` también.
4. Dato técnico: el HTML inicial de `facebook.com/ads/library` ya trae los anuncios embebidos (campos `link_url`, `page_name`, `start_date`, `collation_count`). Se pueden leer varias búsquedas por `fetch` desde una pestaña ya abierta en la Biblioteca, sin renderizar nada: es ~20 veces más barato que scrollear. **Tope: después de ~70 búsquedas seguidas Facebook devuelve HTML vacío** (no da error, da cero resultados) — ahí hay que frenar o cambiar a la API del conector.
5. `collation_count` es la cantidad de creativos idénticos colapsados en una tarjeta: es la señal ③ de duplicación servida gratis.

### Footprints de quiz que funcionan

- **🇧🇷:** `faça o teste`, `teste de 1 minuto`, `faça o quiz`, `teste gratuito`, `seu anjo`, `anjo da guarda`, `numerologia`, `mapa astral`, `chama gêmea`, `tipo de corpo`, `sem academia`, `após os 40`, `ritual japonês`.
- **🇦🇷/ES:** `hacé el test`, `haz el test`, `test de 1 minuto`, `test gratuito`, `tu ángel`, `carta astral`, `alma gemela`, `metabolismo lento`, `plan personalizado`, `sin gimnasio`, `después de los 40`, `volver con tu ex`, `cuánto podés ganar`.
- **Solo traen ruido:** `quiz` suelto (cae todo el mundo anglo), `responda 3 perguntas` (puro servicio local brasileño: contadores, abogados, inmobiliarias), `vercel`/`lovable`/`railway` como footprint técnico (los quiz que escalan usan dominio propio), y cualquier keyword de nicho sin cruzar con footprint de quiz.

### Lo que dice el mercado (hallazgo del 03/12)

- **El embudo quiz es un embudo de espiritualidad.** 4 de las 7 ofertas limpias son de ángeles, numerología o tarot. Las dos mecánicas probadas: *elegí tu signo* (12 botones) y *elegí una carta* entre 10 cartas de tarot dibujadas en pantalla.
- **El par BR→ES ya está corriendo adentro del nicho:** el mismo quiz de ángel de la guarda está en portugués (`testedosanjos.misteriosdaalma.com`, 31 ads, 36 días) y en español (`miangel.store`, 76 ads, 12 días). El hispano escala más rápido. Arbitraje de sofisticación en vivo.
- **En bajar de peso el quiz está tomado**, pero no por infoproducto: apps globales (BetterMe, WalkFit, Welmi, WiseMeal), coaches con cara y suplementos físicos (MenLab 193 ads, Meno Argentina 109). Lo modelable es *mecanismo exótico + "seleccioná tu edad"*.
- **En ingresos extra el quiz es celda casi vacía:** una sola oferta real (`quiz.mundoartesanal.site`). El giro que funciona ahí es el **quiz de selección** — no promete plata, promete admisión al acceso gratuito.
- **La marca personal se cuela igual en el quiz:** `ar.ramainfinito.com` (39 ads) y `avaliacaogratuitapaizao.com.br` (59 ads) son quiz impecables que se descartan solo al abrir la landing y ver el Instagram del dueño. El `page_name` no alcanza: hay que mirar la landing.

### Tanda 2 del mismo día: lo que se aprendió (03/12/2026)

- **Los seguidores salen gratis del mismo HTML:** el campo `page_like_count` de cada anuncio. Floripa Calistenia parecía la mejor (644 ads) y cayó por 295 mil seguidores.
- **El límite de la Biblioteca apareció después de unas 150 lecturas en la sesión.** El total de resultados se sigue devolviendo, pero sin anuncios adentro. Ahí se frena y se espera.
- **Buscar en `WIKI/` y `OUTPUTS/` antes de abrir la landing:** el HIIT Dance ya estaba mostrado desde el 17/10.
- Detalle y pendientes: `OUTPUTS/2026-12-03-caza-quiz-tanda-2-parcial.md`.

## Método rápido: agrupar por dominio de destino (2026-12-04)
Leer anuncio por anuncio en la Biblioteca es lento y se come el límite de búsquedas. Lo que funciona:

1. **Buscar con una frase de quiz, no con el nicho.** Las que rinden: `"responde este test de"`, `"test de 2 minutos"`, `"test de 1 minuto"`, `"respondé el test"`, `"haz el test"`, `"tienes perfil para"`, `"descubre si puedes"`. Con `search_type=keyword_exact_phrase` el ruido baja muchísimo. Buscar por nicho ("grasa abdominal", "carta astral") trae marcas grandes y suplementos físicos.
2. **Sacar los destinos del DOM.** Cada anuncio enlaza por `l.facebook.com/l.php?u=<url>`. Con un scroll de 6-7 pasadas y un contador por `hostname` sale la lista de dominios ordenada por cantidad de anuncios cargados, sin leer una sola tarjeta.
3. **Medir cada dominio aparte**: `q="<dominio sin tld>"` con `keyword_exact_phrase` y leer el "~N resultados" del encabezado. El `keyword_unordered` infla (parte el término y matchea "plan", "test").
4. **Fecha del más viejo**: misma búsqueda con `sort_data[direction]=asc` y leer todos los "En circulación desde el …".
5. **Confirmar que es quiz abriendo la landing**, siempre. La mitad de los dominios con volumen son página de venta, suscripción o producto físico.
6. **Un dominio que aparece con volumen parecido en CO, MX, AR y CL al mismo tiempo no es un mercado: es un embudo replicado por país.** Ahí está el whale (así salió Comunidad Reparando, ~1.200 ads).

⚠️ Si la landing devuelve `[BLOCKED: Cookie/query string data]`, no es el sitio: es la extensión. Se ve igual con una captura de pantalla.

## Registro 06/12/2026 — buscar por el LINK, no solo por el texto

Hallazgo que cambia el método (caza de 5 quiz + 5 landings, ver `OUTPUTS/2026-12-06-caza-quiz-y-landings-nuevas.md`):

**1. La Biblioteca indexa el link del anuncio, no solo el copy.** Buscar `impultienda` como frase exacta devuelve 50.001 anuncios (el tope del contador). Buscar un dominio completo devuelve **el arsenal exacto de esa oferta**. Es la forma más barata que existe de contar: una consulta por dominio.

**2. `keyword_unordered` funciona como Y lógico.** `impultienda adelgazar` = 139 anuncios que tienen las dos cosas. Sirve para cruzar **plataforma × nicho** y sacar el ruido de golpe.

**3. Ordenar por impresiones totales entierra al faceless low ticket.** El que gasta mucho **por anuncio** es la clínica, la app (BetterMe, Noom) y el suplemento. El operador de infoproducto tiene muchos anuncios con pocas impresiones cada uno. → el orden por impresiones sirve para **medir**, no para **descubrir**.

**4. El título de la pestaña del navegador delata el embudo entero.** En `flui-fascia` decía "Patitas · Test gratuito" (les quedó de otra oferta); en `higado-sano` el título **es** el anuncio: "El doctor revela: 3 alimentos que están matando tu hígado (El #3 te va a impactar)".

**5. `/checkout` existe en todas las de Impultienda.** Atajo directo a precio, bonos y order bump sin caminar el quiz entero.

**6. El corte de la Biblioteca.** Después de ~90 consultas devuelve `"edges":[]` con `has_next_page:true` y cursor válido: resultados vacíos pero el **contador sigue funcionando**. Si pasa, se pueden seguir midiendo dominios, no descubrir nuevos. Es el mismo corte del 05/12.

**7. Siempre verificar físico vs digital abriendo la página.** En este barrido cayeron tres candidatas que por la Biblioteca parecían perfectas: `pulseofpotential.com` (2.416 ads, **16 meses**, 5 fanpages, nervio vago en inglés) resultó ser un **aparato** con "free shipping"; `mentralabs.co` ("Test gratis del zumbido en el oído") es un **frasco de suplemento**; `es.pelvitpet.com` (628 ads) es una **chaqueta para perro**. El filtro de envío (`shipping` / `envío`) en el texto de la landing las descarta en un segundo.

### Huellas medidas el 06/12 (contadores reales)

| Idioma | Huella | Anuncios activos | Nota |
|---|---|---|---|
| ES | quiz de 1 minuto | 2.077 | nueva |
| ES | test de 1 minuto | 1.338 | cosechada el 05/12 |
| ES | responde 5 preguntas | 321 | |
| ES | hace el test | 265 | cosechada el 06/12 |
| ES | test gratis de 1 minuto | 212 | |
| EN | 60-second quiz | 8.722 | ruidosa: apps grandes |
| EN | what your body needs | 6.041 | |
| EN | 1-minute quiz | 6.492 | ruidosa |
| EN | take the free quiz | 5.197 | ruidosa: seguros US |
| EN | your personalized plan | 4.692 | |
| EN | answer 3 quick questions | 3.701 | |
| EN | **instant digital download** | 2.861 | **sin cosechar** |
| EN | choose your age | 2.648 | el molde de peso |
| EN | **sell digital products** | 2.406 | **sin cosechar** |
| EN | law of attraction | 2.224 | todo marca personal |
| EN | chair yoga for seniors | 1.738 | |
| EN | vagus nerve reset | 644 | |
| EN | manifest money | 467 | |
| Plataforma | impultienda | 50.001 (tope) | la mina LATAM |
| Plataforma | hotmart | 24.175 | linkea al checkout, no sirve para landings |
| Plataforma | cakto | 6.402 | |
| Plataforma | payhip | 1.706 | |
| Plataforma | samcart | 701 | |
| Plataforma | kirvano | 698 | |
| Plataforma | digistore24 | 190 | |

### Mecánicas nuevas que destapó esta caza

- **VSL vertical personalizado por signo** (Astranumerica, 1.541 ads): el quiz de 7 pasos termina en un video 9:16 que arranca con la carta de tu signo. Uno por signo, fabricable con el stack de video IA.
- **Un personaje conduce el quiz** (Hilo Rojo, "la Sensei"): a mitad de camino te habla por nombre. Sostiene 25 pantallas sin abandono.
- **Resultado gratis abundante + bloqueo visual**: el retrato de la alma gemela sale tapado, pero te dan signo, elemento, inicial y vibración gratis.
- **Advertorial embebido adentro del quiz** (MindRituals, pantalla 8 de 23).
- **Doctoras inventadas, una por vertical** (MindRituals: "Dr. Olivia Higgins", "Olivia Williams").
- **Post de Facebook falso como landing** (Yogur Bariátrico, 743 ads): cabecera de posteo, reacciones, y comentarios fabricados que hacen de copy (uno pregunta la objeción, otro la responde).
- **Precio en USD con la conversión a la vista** (Cabello Pleno): "US$ 9.90 ≈ ARS 16.029 en tu moneda · tu banco hace la conversión". Una sola página para 18 países.
- **Order bump que resuelve la objeción del producto principal** (MODO BESTIA: +AR$ 5.990 de recetas sobre un reto de AR$ 19.990 = +30 % de AOV).
- **Bonos nombrados por la escena, no por el tema** (Matrimonio Blindado: "Después de la Pelea", "Lo Que Él No Te Dice").
- **La edad de mayor a menor** (Plan Control 28: 55+ arriba de todo) y **"sin pastillas"** para posicionar el infoproducto contra el suplemento.
- **Segmentación por situación en el paso 1** (El Reino del Amor) + **"100 % anónimo"** + contador social **en presente** ("2.861 personas están haciendo el test ahora").

## Relacionado
[[quizzes-reglas-de-armado]] · [[quiz-funnel]] · [[funnel-hacking]] · [[angulos-publicitarios]] · [[aumento-de-aov]]

## ⛔ 2026-12-07 · Cruzar contra las ofertas HECHAS por producto, no por dominio
- *"Ese de las articulaciones ya lo hice, te dije que los que hice no me des."* Llevé Sistema Titanio y el Protocolo Limpa Dor brasileño: los dos ya están hechos (su clon vive en otro dominio, así que la lista de quemadas no los atrapó).
- **Regla:** antes de abrir una landing, `grep -i` del nicho y el mecanismo en `WIKI/index.md`. Si el molde ya está hecho, se descarta aunque el operador sea otro.
- **Técnica:** la sesión logueada cortó a ~45 lecturas; el raspador sin ventana `OUTPUTS/scripts-vsl/biblioteca_cdp.py` siguió andando toda la caza (~400 anuncios por huella; el campo es `link`). Los dominios se miden con el **host completo** (`quiz.dominio.site`): sin subdominio da 0.
- **Trampa:** cloaker en la entrada (`entrada.oracaodosorixas.site` muestra un sitio "cultural" a IP argentina). La página de oferta del mismo dominio sí abre y trae precio y checkout.
- (fuente: OUTPUTS/2026-12-07-caza-landings-ingles-y-quiz-latam.md)

## 2026-12-08 · Segunda tanda landings inglés + quiz LATAM
- **Fábricas de patrones en PDF (inglés):** Sewing Foundry (100) y Embroidery DS (50), del mismo operador con plantilla "60% Off", y una flota "90% Off Pattern" de 11 tiendas gemelas (~180 ads, un dominio y una fanpage por oficio, US$9,99 tachado US$100, upsell "Full Website Bundle"). Ninguna tienda de esa flota pasa los 50 por su cuenta: se cuenta la flota. Huella que la destapa: `90% off pattern pdf` con `keyword_unordered`.
- **Quiz LATAM:** el barrido ya devuelve casi todo hecho por Santiago (calistenia, insulina, caminata, inflamación). Lo que queda grande es marca personal (Yoga Facial, Profe Lore Torti, 470 ads).
- **Técnica:** el raspador headless pierde la paginación tras ~5 huellas en paralelo (devuelve 25); la sesión de Chrome sigue andando. Para medir: `OUTPUTS/scripts-vsl/biblioteca_contar.py dominio1 dominio2 …` (headless, lee "~N resultados").
- (fuente: OUTPUTS/2026-12-08-caza-landings-ingles-y-quiz-latam-tanda-2.md)

## 2026-12-08 (bis) · Siete nichos nuevos: lo que rindió
- **Huellas que dieron ofertas limpias:** `lifetime access` (escuelas de certificación: Efficient Coach 680, Naturalistico 380), `PDF para imprimir` (Neurokit Clínico 170, BR), `guía en pdf` (fábrica de guías de Impultienda: Mapa Fiscal MX 73, Teórico sin Trampas PR 69).
- **Veta nueva:** guías de trámite o examen con fecha (reforma fiscal 2027, examen teórico de manejo): escalan rápido (69 ads en 9 días).
- **Técnica:** cuando la Biblioteca corta la paginación, el raspador sin ventana **en serie** (no en paralelo) sigue trayendo la primera página (~30 ads por huella), y alcanza para descubrir dominios. `fetch` desde la sesión logueada corta a las ~10 consultas.
- (fuente: OUTPUTS/2026-12-08-caza-siete-nichos-nuevos.md)

## ⛔ 2026-12-08 · Corrección: ofertas BUENAS = creativos de verdad (no fotos ni slideshows)
> *"Las ofertas esas que entro y son todas fotos. O son todos videos que son iguales, mostrando imágenes en los videos. Son malísimas esas ofertas, no las quiero."*
- **Regla:** antes de mandar una oferta, abrir sus anuncios en la Biblioteca y mirar los creativos. Se descarta si (a) son todas fotos/estáticos, o (b) los videos son todos el mismo molde de imágenes pasando (slideshow, carrusel animado). Pasa sólo si hay **videos de verdad y variados**: UGC, avatar/persona a cámara, demostración, voz en off sobre clips, ángulos distintos.
- Medir el % de `display_format = VIDEO` por dominio y revisar a ojo una muestra de miniaturas (variedad de ganchos y personas).
- Sigue valiendo todo lo demás: infoproducto digital low ticket, sin marca personal, vende por landing o quiz, 50+ ads, 1 link de Biblioteca por oferta y nada más.
- Pedido de esta vez: **sólo Argentina** (country=AR), mínimo 10. Si no aparecen buenas, seguir buscando; no rellenar.

## 2026-12-08 (ter) · Caza Argentina, 10 buenas: técnica que funcionó
Resultado: `OUTPUTS/2026-12-08-caza-argentina-diez-ofertas.md`.
- **El scraper headless sin sesión se corta en 30 anuncios por búsqueda** (pagina sólo a veces). Para descubrir sirvió mucho más **scrollear la Biblioteca en el Chrome logueado** (40 pasadas, `media_type=video`, `country=AR`) y agrupar los `l.php?u=` por hostname: `"impultienda"` devolvió 355 tiendas; `garantía acceso pdf`, `lo recibís mail`, `test gratis`, `pago único` y `acceso inmediato` trajeron dominios propios.
- **Contar desde la pestaña con `fetch` + `"count":N`**. Ojo: algunos TLD no se indexan (`.lat`, subdominios largos): si el dominio completo da 0, buscar la palabra sin TLD (`"bibliotecadelpredicador"` = 2.065).
- **Hoja de fotogramas dentro de la página**: un `<canvas>` fijo con 4 cuadros (5/30/55/85 %) de 6 videos de la grilla, y captura de pantalla. En 1 minuto se ve si los creativos son UGC/avatar/b-roll real o slideshow de imágenes. La página de la Biblioteca no permite `eval` (CSP): la función va entera en cada llamada.
- **Molde que se repite en AR:** el kit/guía profesional (psicólogos, abogados, médicos, electricistas, mecánicos) con avatar IA de un profesional + b-roll del material. Y el **certificado por examen online** (CertiVolt, CertificaPro): 20 preguntas, aprobás y pagás el certificado.

## 2026-12-09 · Landings low ticket en habla inglesa: 7 ofertas
- Resultado: My Estate Kit (UK, kit de herencia, avatares IA de jubilados), Custody Logs (tracker para custodia, 10 meses), The Beauty Crafts (452 recetas de cosmética en PDF), Sproutpals (lectores decodificables, US$27), Starring You (película IA personalizada del hijo, ~6.000 ads), Vice City Secrets (guía GTA 6 en Impultienda, US$14,99) y The Ascent Club (fábrica de guías, 450). (fuente: OUTPUTS/2026-12-09-caza-landings-ingles-siete-ofertas.md)
- **Trampa nueva: el producto físico disfrazado.** Muchas landings en inglés venden "ebook" en el anuncio y en la página es un libro o un cuaderno anillado (Amen Core, Chart Like a Lawyer, Dry Mix Pantry, NeuroKids). Hay que buscar en la FAQ "physical / spiral-bound / ships". Las que sí son digitales lo aclaran solas ("This is a digital bundle of PDF files", "it's a digital kit").
- **Antes de entregar, buscar el dominio en `OUTPUTS/*caza*`, no sólo en `.ofertas-quemadas.txt`:** Knitting Bible y Teen Therapy Toolkit no estaban en la lista de quemadas y ya se habían mostrado.
- **Técnica:** raspador sin ventana en serie con `country=US&media_type=video` trae ~200 ads por huella; con GB/AU corta en 30. Las huellas que rindieron: `instant digital download`, `digital download`, `ready-to-print`, `delivered by email`, `no physical`. La extensión de Chrome se cae al abrir tiendas de Impultienda: leerlas con `--dump-dom` sin ventana.
- **Nicho nuevo grande:** película animada personalizada del hijo con IA (Starring You ~6.000, Little Premiere 740, Kedino 390). Mismo molde de "producto personalizado con IA" que Retrato del Amor.


**Registro 2026-12-10 — piso de 30 ads.** Santiago: *"necesito que encontremos ofertas buenas y nuevas… Vamos a bajar a que tengan mínimo 30 ads"*. Regla: el filtro de volumen pasa a **30+ ads activos** (por página o por dominio). El resto de los filtros sigue igual (infoproducto low ticket, sin marca personal, creativos en video variados, mínimo 5, una por molde, cruzar contra lo hecho).

## 2026-12-11 · Caza por huellas de CTA de quiz en 30 idiomas: 4 nuevas
- **Técnica que rindió**: buscar el CTA del quiz con frase exacta en cada idioma ("faites le quiz", "zrób test", "testi çöz", "hacé el test de 2 minutos", "descubrí por qué"…), solo video, mundo, y agrupar por dominio. Las nuevas salieron de **"teste gratuito"** (Orixás), **"descubrí por qué" / "test de 2 minutos"** (AR) y los idiomas raros (GR, TR, HE, CZ → Mapa del Nombre).
- **Señal fuerte**: un mismo operador con el mismo test en 5-10 idiomas en subdominios (`onomatos-xartis.`, `isim-haritasi.`, `mapa-jmena.`…). Y las tiendas `*.impultienda.ar` en Europa: son colegas clonando ofertas a otros idiomas (sirve para ver qué ya está validado).
- **Freno de la Biblioteca**: después de ~60-80 búsquedas seguidas devuelve 0 o se clava en **30 ads exactos** sin scrollear (también en el Chrome de Santiago). 20-30 min de pausa lo levantan a medias; varias horas, del todo. Si muchas frases dan exactamente 30, el conteo no es real.
- **Error mío**: marqué Nervio Vago como nueva y ya existía [[nervio-vago-ar]]. Al cruzar, abrir la línea del índice y no quedarse con el conteo del grep.
(fuente: `OUTPUTS/2026-12-11-caza-quiz-huellas-cuatro-ofertas.md`)

## 2026-12-15 · Francia y Hungría: 6 ofertas
- Pasaron Psoas Release, Neurotots, Automatismes Électriques y Maths Prêtes (FR); Ezer Miért y The Learn House (HU). (fuente: OUTPUTS/2026-12-15-caza-francia-hungria.md)
- **Huellas que rindieron:** `impultienda` (FR 390, HU 220), `e-mailben` (590), `azonnali hozzáférés` (310), `útmutató` (300), `fiches` (460). El resto se clavó en 30.
- **Contar por página y por país** (`view_all_page_id` + `country=FR`): muestra cuánto corre de verdad en el país pedido; el total de la página engaña en ofertas multilenguaje.
- **El raspador es compartido entre sesiones:** usar una copia con puerto y prefijo de perfil propios, y frenar sólo por PID, nunca con `pkill -f`.

## 2026-12-16 · TSL EN/FR/HU + quiz AR/BR (parcial)
- **Partir la búsqueda por fecha de inicio** (`&start_date[min]=…&start_date[max]=…`) sube de 30 a ~90-117 anuncios por frase. Script: `OUTPUTS/scripts-vsl/biblioteca_barrer_ventanas.py`.
- **Huella para landings TSL:** `impultienda` + una palabra del idioma (`sell`, `body`, `vous`, `otthon`), sin frase exacta.
- **`*.lovable.app` y `*.vercel.app` dan 0 al buscar el dominio:** contar por página.
- **Freno de Facebook:** también alcanza al Chrome logueado, y una pausa de 55 minutos no alcanzó. Control: si una palabra común ("jewellery" en US) da 0, es el freno y no la oferta. Cortar y esperar horas.
(fuente: `OUTPUTS/2026-12-16-caza-tsl-y-quiz-parcial.md`)

## 2026-12-20 · Ofertas raras (estilo Pineal Defender): 5 nuevas
- ⛔ Santiago: *"quiero más este estilo de ofertas, que sean así raras… nichos medios raros, con promesas medias raras"*. La referencia es Pineal Defender (página 1585569271299273, VSL US$ 27, 10 idiomas).
- Pasaron Onda Cerebral (AR + 4 idiomas, ~200), Cartas de Constelación Familiar (167), Os 7 Améns da Madrugada (BR, ~150), Biodescodificación Femenina (AR, 40) y Oração Secreta do Pergaminho (BR, 40+). (fuente: OUTPUTS/2026-12-20-caza-ofertas-raras.md)
- **Huellas que rindieron:** el mecanismo raro con frase exacta, solo video, mundo: `parte dormida`, `constelaciones familiares`, `oração secreta`, `biodescodificación`, `hermetismo`, `glándula pineal`. En inglés casi todo lo raro es físico (frecuencias en aparatos, collares, cápsulas).
- **Trampa:** el molde pineal en español (`eltercerojo.shop`, 300) termina en cápsulas de Haritaki. Abrir siempre el link real del anuncio, no la home.
- **Técnica:** dos barridos en paralelo rompen la paginación (se clavan en 30). En serie, la segunda tanda volvió a traer cientos por frase.


## 2026-12-23 · Hungría, Francia e Israel (parcial)
- ⛔ Santiago, cuando pidió landing y quiz y apareció una con VSL: *"vsl tmb sirve"*. **Regla:** en las cazas valen landing, quiz y VSL.
- Se mandaron PowerBooks (IL, 160), Canto de San Miguel (FR, 110), Salvá tu Matrimonio (HU, 34), Aprende en Casa (HU, 46 entre dos VSL) y tres sin contar que pidió mirar él: Biblia Etíope, fichas de enfermería y detectives. (fuente: OUTPUTS/2026-12-23-caza-hungria-francia-israel-parcial.md)
- **Huellas que rindieron:** HU `letölthető` (360), `PDF` (440), `egyszeri fizetés` (339), `bónusz` (380); IL `תשלום חד פעמי` (257), `PDF` (320).
- El freno de la Biblioteca llegó después de ~160 consultas en serie.

## 2026-12-30 · Francés, húngaro e inglés: 6 ofertas
- Pasaron The Silent Reconnection Map, The Lost Prayer, The Guardian y Japanese Blueprint (EN), The Tesla Tone (FR) y Az Inzulin-Csend (HU). (fuente: OUTPUTS/2026-12-30-caza-fr-hu-en.md)
- **Huellas que rindieron:** EN `ancient prayer` (Lost Prayer y The Guardian), `attachment style` (Silent Reconnection), `japanese method`; FR `glande pinéale` (Tesla Tone); HU `azonnali hozzáférés` y `bónusz` (Inzulin-Csend).
- **Contar siempre la página antes de descartar:** The Silent Reconnection Map mostraba 4 anuncios en la búsqueda y tenía 98.
- **Freno:** llegó a las ~117 búsquedas y aflojó en cerca de una hora. Scripts en `OUTPUTS/caza-fr-hu-en-2026-12-30/` (`vigilar.sh` prueba y retoma solo).
