# App de entrega (área de miembros de Impul)

> El entregable deja de ser un PDF suelto y pasa a ser una app con contenido, plan diario y tienda propia. Primera prueba: Retrato del Amor Argentina.

## Ideas clave
- Tienda tipo **ÁREA** «Retratos del Amor» (`retratos-del-amor`). La app vive en `https://retratos-del-amor.impultienda.ar/m` y se entra con el mail de compra.
- Referencia de estructura y estilo que pidió Santiago: la app del Ritual Rojo del Hígado (`app.menteproposito.com/ar-higado`).
- **Prueba, 21/12/2026:** hecha y **sin conectar** a la tienda, al embudo, a los mails ni a los anuncios. No conectarla hasta que él lo pida.

## ⛔ Regla fija: idioma nuevo = app (31/12/2026)
- Santiago: «siempre que armemos un idioma nuevo, le hacemos la app». Tienda, app conectada al principal y los pospagos adentro con su link de checkout, sin esperar que lo pida.

## Numerología India: 7 apps con motor propio (31/12/2026 al 02/01/2027)
- `numerologia-hodit-app` (he), `numerologie-indienne-app` (fr), `indisk-numerologi-app` (da), `indijska-numerologija-app` (hr), `indiase-numerologie-app` (nl), `numerologia-indiana-app` (it), `numerologia-indyjska-app` (pl). Molde para ofertas de **cálculo personal**: la app usa la misma cuenta que el quiz, así el número coincide con el que ya vio. Ver [[numerologia-india-he]].
- `reset-vagal-28-fr-app` (fr). Molde para **programas guiados por días**: 21 sesiones en video con voz, plan según dolencia y minutos. Ver [[reset-vagal-fr]].
- Impul resetea las listas: poner `list-style` con `!important` o salen sin viñetas ni números.
- Pegar la landing sin portapapeles: cargar el HTML con un input de archivo temporal en la página y copiarlo al cuadro de texto.
- El checkout se ve en español desde Argentina en todas las tiendas: sale en el idioma del visitante.

## Cómo quedó
- 8 módulos, 57 contenidos: Empezá acá · Tu retrato (lectura completa + PDF) · Mi plan de 21 días (Soltar, Abrir, Reconocer) · los 3 regalos por capítulos + PDF · Tienda de Marta · Ayuda.
- Arriba, carrusel: el primero abre el retrato y los otros 4 van directo al checkout de cada producto.
- Tienda: los 4 pospagos argentinos, con ficha (qué trae, precio, tachado, «Comprar ahora»). Los botones van a `retrato-del-amor.impultienda.ar/checkout?p=<id>`, que cobra en pesos y manda el producto por mail.

| Producto | Precio | Id |
|---|---|---|
| Asistente Personal de Marta | $193.999 (440.000) | `aaaba17a…` |
| Ritual de Año Nuevo | $74.999 (240.000) | `add2b757…` |
| Las 7 Señales | $74.999 (160.000) | `cebc1ac7…` |
| El Corte de Linaje | $74.999 (180.000) | `120e1905…` |

## Versión web sin login (21/12/2026)
- Santiago probó el área como miembro y le gustó. Pero quiere lo mismo que la del hígado: link en el mail y entrar **sin pedir nada**.
- El área **siempre pide el mail** y sólo crea miembros con compras de su propio checkout; una venta en `retrato-del-amor` no da acceso. No hay modo público.
- Solución: la misma app como **página única** (`web.py` → `app-web.html`, ~178 KB) pegada en la **Landing de venta del área**: `https://retratos-del-amor.impultienda.ar/`. La landing acepta `<style>` y `<script>`; Impul agrega solo el pixel y el tracking. No usar `{{` en el HTML (son tokens de Impul).
- Estructura copiada de la referencia: Inicio (tu compra, retrato, día del plan, todo sobre tu retrato, regalos, complementos), Mi plan, Regalos, Tienda y Ayuda; ficha del producto en ventana con «Comprar ahora» al checkout en pesos. Avance y tamaño de letra en el `localStorage` del celular.
- Las fotos salen del área (`sb.impultienda.ar/storage/.../members-public/...`, públicas). **Recursos no acepta PDF:** los libros se guardan con «Guardar el libro en PDF» (imprimir).
- Pendiente de él: si la quiere como entregable, poner ese link en «Link de descarga externa» del producto principal de `retrato-del-amor` (reemplaza al PDF en el mail). **No hacerlo sin su OK.**

## Checkout propio para cada pospago (21/12/2026)
- Santiago: el checkout de cada pospago no tiene que ser igual al del front; tiene que hablar de ese producto, sin el banner del front.
- Impul tiene **un solo diseño de checkout por tienda**, pero en *Diseño de checkout → Arriba del checkout* hay un bloque **«HTML personalizado»** cuyos `<script>` **corren en el checkout real** (no en la vista previa del panel).
- Bloque (`checkout_ups.py` → `checkout-ups.html`): lee `?p=`; si es uno de los 4 pospagos, oculta con CSS el banner del front (`img[src*="retrato-del-amor-y-las-est"]`) y arma una cabecera con la tapa del producto, título, 4 puntos (3 en celular), precio tachado y precio. Con el front o `/checkout` sin `p` no muestra nada: queda igual.
- Probado en vivo los 5 (front + 4) en escritorio y a 390 px: banner oculto sólo en los pospagos, formulario y botón intactos; en celular la cabecera mide ~460 px.
- ⚠️ **Los precios están escritos en el bloque.** Si cambian los precios de los pospagos, hay que regenerarlo.
- El checkout del pospago no muestra ni el nombre ni el precio del producto (resumen apagado): por eso la cabecera los dice.

## Entregable conectado (21/12/2026)
- Pedido de Santiago: el link de la **landing** (`https://retratos-del-amor.impultienda.ar/`) quedó en «Link de descarga externa» del principal «Retratos del Amor» de `retrato-del-amor`. El mail de compra manda la app, sin pedir mail para entrar. El link `/m` del área **no se usa más**.
- Precios de la app y de las cabeceras del checkout pasados a los de antes ($ 23.990 / 32.990 / 15.990 / 16.990). Para cambiar sólo precios se reemplaza el texto en la página guardada (no hace falta volver a mapear las fotos).
- Próximo: la misma app en un área por idioma para cada tienda de Retrato y Vidas Pasadas (espera la lista de idiomas de Santiago); pospagos y precios iguales a los del embudo de cada tienda, moneda local en la app y US$ en el checkout.

## Las 25 apps por idioma (21/12/2026)
Una área de Impul por cada tienda de Retrato y de Vidas Pasadas que ya existe (los idiomas de las tiendas; los de hebreo quedan afuera). Cada una:
- Área `<tienda>-app.impultienda.ar`, creada como «Área de miembros» en el idioma de la tienda, cobro en USD (no se usa: la app es la landing).
- La app pegada en «Landing de venta» (sin login) y su link en «Link de descarga externa» del producto principal de la tienda.
- Bloque «HTML personalizado» en «Arriba del checkout»: en cada pospago muestra su tapa, título, texto corto y precio, y oculta el banner (`img.block-image`). El checkout del principal no cambia.
- Precios iguales a los del embudo: Retrato y Vidas Pasadas fuera de AR = US$ 59,90 / 39,90 / 20,90 / 59,90 en el orden del embudo. Vidas Pasadas AR en pesos (Elías $ 13.990 · Don Salim $ 23.990 · Cuenta $ 32.990 · Corte $ 16.990). Moneda de la app = la del checkout (US$), así no hay diferencias.
- Retrato: Empezá acá, Tu retrato, plan de 21 días, los 3 libros regalo de la tienda (sacados de sus PDF), Tienda y Ayuda. Vidas Pasadas: Empezá acá, el Mapa (sacado del PDF principal), los regalos (el audio, cuando la tienda lo tiene como archivo, se escucha en la app) , Tienda y Ayuda.
- Pospagos arriba de «Tus regalos» en el inicio.

Áreas: portrait-of-love, le-portrait-de-l-amour, a-szerelem-portreja, portret-milosci, o-retrato-do-amor, portret-lasky, portretlasky, portretat-na-lyubovta, kjaerlighetens-portrett, kaerlighedsportraettet, karleksportrattet, to-portreto-tis-agapis, liefdesportret (Retrato); tu-vida-pasada, ta-vie-anterieure, elozo-eletek-terkep, minule-zivoty, tvoj-minuly-zivot, minali-zhivoti, ditt-tidligere-liv, edellinen-elamasi, tidligere-liv, tidigare-liv, vieti-trecute, vite-passate1, vorige-levens (Vidas Pasadas) — todas con sufijo `-app`.

Motor: `OUTPUTS/scripts-quiz/apps-entrega/` (desarmar.py, bonos_gen.py + libro_angosto.py para los PDF, pack_ret.py / pack_vp.py, generar.py + app.js, checkout_gen.py). Para actualizar una app: rearmar el pack y volver a pegar la landing.

Ojo: en Vidas Pasadas IT, RO, NL, DA y SV el PDF principal es otro libro (guía de 10-11 capítulos, sin los nueve registros); los textos de ayuda de esas apps remiten a sus capítulos reales.

## Emergency Medicine: 6 apps (21/12/2026)
> ⚠️ Reemplazadas el 30/12/2026 por la app de las 180 tarjetas: ver [[emergency-app-tarjetas]].
- Mismo esquema en las 6 tiendas activas de Emergency Medicine (la PT y la ucraniana están archivadas): `emergency-medicine-no-guesswork` (en-US), `medicina-d-urgenza-zero-dubbi` (it), `medycyna-ratunkowa-zero-watpliwosci` (pl), `spoedeisende-geneeskunde-geen-giswerk` (nl), `medecine-d-urgence-zero-approximation` (fr), `surgossegi-orvoslas-semmi-talalgatas` (hu).
- Cada una: área `<tienda>-app` con la app en la landing, link en el principal, bloque «HTML personalizado» en el checkout con cabecera por pospago. Tema azul clínico (`theme: em`).
- App: «Empezá acá» (qué compraste, cómo usarla en la guardia, guardarla en el celular), la guía principal por capítulos, cada bono como libro, los 4 pospagos arriba de los bonos y Ayuda con aviso médico («verificá cada dosis con tu protocolo»).
- Pospagos en el orden del embudo, a US$ 59,90 (asistente) / 39,90 (historia clínica blindada) / 20,90 (dosis pediátricas) / 59,90 (pico invernal); HU va asistente, pediátrico, invernal, blindada.
- Textos: `trad/fuente_em_en.json` + `em_{it,pl,nl,fr,hu}.json` (FR con «vous», como el PDF). Motor `pack_em.py`.
- Probado en vivo: las 6 apps cargan, 24 checkouts con título, precio y tachado correctos y formulario, 54 imágenes OK.
- 21/12/2026: 7.ª app EM, la danesa `akutmedicin-intet-gaetvaerk-app` (`da`). En `CREA` el idioma va como `da`, no `da-DK`. En tiendas copiadas, `CK` no reemplaza el bloque heredado («YA TIENE bloque»): pegar el `ck-<tienda>.html` a mano en ese bloque y guardar. Ver [[emergency-medicine-da]].
- 24/12/2026: 8.ª app EM, la hebrea `refua-dhufa-efes-sfekot-app` (`he`), primera de derecha a izquierda. Los PDF hebreos se leen con `libro_he.py` (pypdf devuelve las palabras al revés y da vuelta los rangos de dosis). Antes de publicar otra, repetir el control de ida y vuelta con `prueba_he.py`. Ver [[emergency-medicine-he]].
- 27/12/2026: 11.ª app EM, la griega `epeigousa-iatriki-xoris-eikasies-app` (`el`), con `libro_el.py`. `checkout_gen.py` agrega `lang="el"` para que las mayúsculas salgan sin tilde. Ver [[emergency-medicine-el]].
- 26/12/2026: 10.ª app EM, la croata `hitna-medicina-bez-nagadanja-app` (`hr`). `libro_hr.py` mide el interlineado por línea de base: conviene copiarlo para otros idiomas con tildes. Ver [[emergency-medicine-hr]].
- 26/12/2026: 9.ª app EM, la rumana `medicina-de-urgenta-zero-dubii-app` (`ro`). Los PDF rumanos se leen con `libro_ro.py` (pypdf separa ă î ș ț). La app se pega en `/dashboard/<area>/miembros/landing`; en «Diseño de tienda» no aparece el editor de HTML. Ver [[emergency-medicine-ro]].
- 27/12/2026: app de Retrato en coreano, `sarang-ui-chosanghwa-app` (`ko`). Los renglones del PDF se unen con `uniones_ko.py` (Kiwi) antes de correr `pack_ret.py`. Ver [[retrato-del-amor]].
- 22/12/2026: app de Retrato en finlandés, `rakkauden-muotokuva-app` (`fi`). Chrome deja una sola descarga automática por pestaña: para bajar los PDF, pestaña nueva. En idiomas largos, botones de una o dos palabras («Katso hänet», «Tallenna»), si no la foto los tapa.
- 23/12/2026: app de Retrato en japonés, `ai-no-shozoga-app` (`ja`). `pack_ret.py` usa `libro_ja.py` y las fotos de Mari cuando el idioma es `ja`, y limpia las indicaciones para la IA. Correr el motor **desde el repo** o una copia: iCloud vacía los archivos de `~/Desktop/apps-entrega/motor` y todo se cuelga al leerlos.
- 24/12/2026: app de Retrato en esloveno, `portret-ljubezni-app` (`sl`). La fuente de los PDF no trae č š ž y el lector común las separa («ž enska»): `pack_ret.py` usa `libro_sl.py` (PyMuPDF) cuando el idioma es `sl`. Si se regenera un ebook después de armar la app, hay que volver a cosechar y pegarla, y quitar el link del principal para poder cambiarle el PDF.
- 24/12/2026: app de Vidas Pasadas en esloveno, `tvoje-preteklo-zivljenje-app` (`sl`). Después de `pack_vp.py` corre `unir_sc.py`, que junta las š č ž separadas por el PDF (ver [[vidas-pasadas-si]]).
- 27/12/2026: app de Vidas Pasadas en coreano, `dangsinui-jeonsaeng-app` (`ko`). `pack_vp.py` une partículas, rearma tablas y recalcula el calendario (ver [[vidas-pasadas-kr]]).
- 23/12/2026: app de Vidas Pasadas en japonés, `anata-no-zensei-app` (`ja`). `pack_vp.py` limpia el texto del PDF japonés (ver [[vidas-pasadas-jp]]).

- 27/12/2026: app de Jericho rehecha con motor propio e interactivo (temporizadores, diario de fotos en IndexedDB, copia de seguridad, recordatorio .ics). Molde para productos de rutina diaria. Ver [[jericho-protocol-en]].

## Lo aprendido de la plataforma
- El texto sacado del PDF trae palabras cortadas con guion («si - nulle»): correr `unir_guiones.py` sobre el pack antes de `generar.py` (22/12, ver [[vidas-pasadas-fi]]).
- El contenido **Texto** acepta HTML con `<style>`, `<details>`, botones e imágenes: así se copia el diseño. La portada de cada contenido se muestra entera adentro.
- Los **productos de acceso** propios del área cobran sólo en **USD** y necesitan Impul Pay o Stripe conectado ahí. Por eso se usaron los checkouts de la tienda AR. Con productos de acceso, la compra se desbloquearía sola dentro de la app.
- Los precios de las fichas están escritos a mano: si cambian en la tienda, hay que cambiarlos acá.
- La vista previa muestra un avance de ejemplo («3 de 7 terminados»); no es real.
- Subir archivos al navegador de a uno y de hasta ~3 MB: los envíos grandes cortan la conexión.

## Preguntas abiertas
- El retrato, la letra M y la fecha del 14/3/2027 son iguales para todas las clientas; la fecha vence.
- ¿Los pospagos comprados se abren dentro de la app o siguen llegando por mail?
- Falta probarla con una clienta real (alta de miembro).
- 26/12/2026: app de Retrato en árabe, `bortreh-alhob-app` (`ar`). El texto de los PDF árabes sale roto (ligaduras partidas), así que `leer_ar.py` lee la imagen de cada página con dos modelos de Gemini y `libro_ar.py` arma los capítulos (une la letra capital y corrige erratas). Comparar las dos lecturas antes de publicar: la buena fue `gemini-3.1-flash-lite` a 180 dpi.
- 🔑 **Impul te devuelve siempre al login:** es el localStorage de impultienda.ar lleno (tope 5,2 M letras) por restos de sesiones nuestras; no se guarda la sesión. Respaldar y borrar las claves temporales viejas (`post_*`, `bkpp_*`, `*_quiz`), nunca los ayudantes `HARV`, `PACK`, `CREA`, `GUARDA`, `LINK`, `LEE`, `PEGA`.
- Impul rechaza sin avisar un PDF de 7 MB (queda «Sin contenido»); con 2,8 MB entra (el límite exacto no se sabe). «Remover PDF» también borra la tapa: hay que volver a subirla.

## Relacionado
[[retrato-del-amor]] [[tsl-pospago]]

## Fuentes
- PDFs y precios de la tienda `retrato-del-amor` (21/12/2026) · scripts en `OUTPUTS/scripts-quiz/retrato-amor/app-ar/`
