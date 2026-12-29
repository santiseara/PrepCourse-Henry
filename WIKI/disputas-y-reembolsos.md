# Disputas, contracargos y reembolsos

> Cómo mantener los contracargos por debajo de ~1%: términos y condiciones claros, reembolsar o pelear con Claude Code, y pasar la revisión de Stripe. (fuente: RAW/2026-10-10-wiki-previa/disputas-y-reembolsos.md)

**Un contracargo te cuesta mucho más que un reembolso.** Por eso hay dos posturas, y las dos necesitan la misma base: una página pública de términos con una garantía clara.

## El límite que no hay que pasar

**~0,9–1% de contracargos.** Por encima de eso, Hotmart, PayPal y los procesadores empiezan a restringir productos o cuentas.

## La base: términos y condiciones

- Publicá **Términos y Condiciones** con una ventana de garantía clara (por ejemplo, **7 días**), y hacé que se acepten en el checkout.
- Ponele **causas concretas** a la garantía. Por ejemplo: "solo hay devolución si se consumió menos del 5% del contenido" o "si hubo un error técnico documentado que impidió usarlo y soporte no respondió".
- Esa página sirve para dos cosas: filtrar a quién reembolsar y tener un argumento para defender cada disputa. Sin ella, no hay con qué defenderse.
- También ayuda a pasar la revisión de Stripe ([[procesadores-de-pago]]).

## Postura 1: reembolsar sin pelear

- Ante cualquier reclamo, se devuelve la plata antes de que se convierta en contracargo.
- Pelear disputas de Stripe **rara vez se gana**, incluso con pruebas sólidas (hay mucho "fraude amistoso"), y cada disputa cobra un fee.
- Si no las vas a pelear, **desactivá la respuesta automática de Stripe**.

## Postura 2: pelearlas con Claude Code

1. Abrí **Claude Code desde la carpeta del segundo cerebro**, para que tenga todo el contexto del negocio.
2. Conectá Stripe y MercadoPago. Lo mejor es por **MCP, CLI o API**. Si la plataforma no tiene ninguno, usá **Claude en Chrome** con una pestaña real. Alcanza con pasarle los links de la documentación y decirle "quiero conectar mi Stripe y mi MercadoPago": te guía paso a paso.
3. Pasale el link de tu página de términos.
4. Pedile que revise las disputas abiertas y responda cada una con las pruebas y los términos.
5. **Automatizalo:** pedile una rutina que cada **12 horas** busque disputas nuevas y responda las que tengas a favor.

## Evitar la disputa antes de que pase

- **Entrega automática redundante:** dos métodos de entrega a la vez, así nadie dice que no le llegó ([[shopify-y-checkout]]).
- **Seguimiento de pagos fallidos** automatizado con Claude conectado a Stripe o MercadoPago. Guardá la prueba de entrega de cada venta.

## Pasar la revisión de Stripe

- Cuando Stripe bloquea una cuenta, **casi nunca es por fraude**: falta una landing pública clara sobre el negocio.
- Lo que ayuda a que la aprueben: descripción del negocio, precios claros, contacto de soporte y una **política de reembolso y cancelación visible y coherente con lo declarado en Stripe**.
- **Términos y Condiciones** que funcionaron: Titular · Aceptación · Producto y entrega · Precio y pago · Garantía y reembolsos (ventana de **7 días**) · Propiedad intelectual · Resultados · Privacidad · Contacto y soporte. Van en el pie de página y enlazados desde la landing que se declara en Stripe.
- Hotmart reembolsa casi sin cuestionar. Hay que contarlo en el cálculo de margen.

Relacionado: [[procesadores-de-pago]] · [[llc-banca-y-fiscal]] · [[email-y-automatizaciones]]

## Conexiones con tu operación actual
- Tu **garantía estándar de 7 días** ([[perfil-y-negocio]]) ya coincide con la ventana recomendada. Falta ponerle causas concretas en los términos.
- **Esta carpeta es el "segundo cerebro" que menciona la Postura 2.** Para pelear disputas desde acá hay que conectar Stripe o MercadoPago. En esta sesión en la nube no están conectados.
- Hotmart reembolsa casi sin preguntar: contalo en el margen de las ofertas que cobres por Hotmart.

## La skill `disputas` (3/11/2026)

Desde el 3/11 está instalada la skill **`disputas`** de Launch Expert ([[skills-launch-expert]]), que es la versión armada de lo que acá estaba como "pelearlas con Claude Code". Viene con scripts propios (`estado.py`, `whop_responder.py`, `whop_contracargos.py`, JS para el panel y tools en Swift para los PDF) y contesta en una sola pasada los reclamos y contracargos de **Whop / Impul Pay** y de **Mercado Pago** de una tienda de Impultienda.

**De dónde saca la prueba:** del panel de Impultienda, que corre sobre Supabase (`sb.impultienda.ar/rest/v1/`), consultado desde la pestaña con la sesión iniciada. Tablas `orders`, `email_events` (accepted / delivered / opened / failed), `download_logs` y `order_items`.

**Sus reglas duras:**
- Solo hechos verificables: nada de descargas, llamadas o contactos inventados.
- **Si el mail de entrega falló** (casilla llena, rebote, casilla inexistente), **no se declara la entrega**: primero se reenvía o se pide otro mail, y se dice la verdad.
- Las descargas con user-agent `node`, `bot`, `python` o `curl` son de servidor y **no se le atribuyen al comprador**.
- El `recommended_action` de la API de Whop **es publicidad y se ignora**.
- **Nunca** se toca "Devolver el dinero", `accept` ni `refund` sin orden explícita.
- Si la landing ofrece garantía, dentro del plazo no se escribe "no reembolsable": se responde con hechos del producto y se ofrece ayuda.
- Los upsells son órdenes hijas (`parent_order_id`), cada una con su pago y su hora: es el argumento contra "no autoricé" y "me cobran de más".
- La base guarda **UTC**; al comprador se le escribe en su hora local (AR = UTC−3).
- **El chat de MP rechaza el PDF**: el informe de actividad de la orden se sube como JPG.
- Si MP pide verificar el inicio de sesión, **lo hace Santiago**: la skill no ingresa contraseñas ni códigos.

**Falta para usarla:** cargar `~/.claude/skills/disputas/.env` con las claves de Whop y de Mercado Pago, y completar su **sección 8** con las carpetas de entrega reales y la política de reembolsos de cada oferta.

## Panel de disputas de Impul Pay (29/12/2026)

Material del mentor: skills `panel-disputas-impulpay` y `bot-soporte-impulpay`, instaladas en `~/.claude/skills/`. (fuente: ~/Downloads/panel-disputas-impulpay.zip y bot-soporte-impulpay.zip)

- **Panel:** `~/Panel-Disputas/panel.html` (los datos quedan fuera del repo). Scripts en `OUTPUTS/scripts-panel-disputas/`.
- **Actualizarlo** («actualizá el panel de disputas»): `1-whop.js` en la pestaña de Whop → `2-impul.js` y `3-sacar.js` en la de Impul Pay → guardar el resumen en `datos/impul.txt` → `python3 armar.py`. No hay Node en la Mac: por eso no se usan los scripts originales.
- La página de Impultienda no deja descargar archivos ni hablar con 127.0.0.1: el resumen sale por el portapapeles (guardar y devolver el que tenía Santiago).
- `payment_refund` viene a veces sin número de pago: los reembolsos se leen sólo de Whop.

**Qué cuenta y qué no:**
- Contracargo: cuenta en la tasa de disputas y en el VAMP. Reporte de fraude TC40: cuenta sólo en el VAMP. Alerta previa: no entra en ninguna tasa, pero **cobra US$ 29 cada una**.
- Una disputa cuenta aunque se gane o ya se haya devuelto. Devolver sólo sirve si evita que la persona vaya al banco.
- Límite de Visa: 1,5 %. Mastercard ECM pide además 100 contracargos en el mes.
- **El % se dispara cuando se cortan las ventas**: los casos de ventas viejas siguen llegando y el denominador se achica.

**Foto del 29/12:** VAMP 0,57 % · disputas 0,09 % · 77 alertas en 30 días (54 en los últimos 7) · US$ 1.350 en cargos en 30 días. El VAMP llegó a 18,33 % el 6/12, con 13 pagos en la semana y casos viejos de Scented Stones. Scented Stones junta 67 alertas, 26 de los 34 contracargos y 23 de los 50 reclamos.

**Bot de soporte: sin armar.** Falta que Santiago apruebe la política: `OUTPUTS/2026-12-29-politica-bot-soporte-BORRADOR.md`.

## Fuentes
- RAW/2026-10-10-wiki-previa/disputas-y-reembolsos.md (página de la wiki previa, actualizada el 2026-09-24)
- Fuentes originales citadas (todavía no están en este cerebro): clases de la formación y experiencias de la comunidad, agosto–septiembre 2026
