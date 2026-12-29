# Bot de soporte Impul Pay: política (BORRADOR, no activa)

Sale de la plantilla del mentor. Nada se prende hasta que Santiago la apruebe. Lo marcado **[DECIDE SANTIAGO]** es propuesta de Claude.

## Tono y firma
- Firma: «Equipo de soporte» + nombre de la oferta, en el idioma del comprador. **[DECIDE SANTIAGO]**
- Tono: cercano, corto, sin discutir.
- Idiomas: se activa de a uno, después de probarlo en seco. Los demás van como borrador a Santiago.

## Por tipo de caso (propuesta) **[DECIDE SANTIAGO]**
- Duda de uso: contesta con la base del producto.
- No le llegó el acceso: reenvía la entrega y explica dónde buscarla.
- No reconoce el cobro: explica qué compró, cuándo y cuánto, y ofrece la devolución en el mismo mail.
- Le cobraron dos veces lo mismo: verifica y devuelve el duplicado.
- Pide la devolución dentro de la garantía: devuelve, sin vueltas.
- Pide la devolución fuera de la garantía: pasa a Santiago.
- Dice que va a ir al banco: devuelve enseguida, si no hay un caso ya abierto.
- Ya abrió contracargo o reclamo: no devuelve; avisa a Santiago.
- Tema de salud: no opina, sugiere consultar a un profesional, avisa a Santiago.
- Insulto o fuera de tema: respuesta corta o ninguna.

## Devoluciones automáticas **[DECIDE SANTIAGO]**
- Tope por día y por persona: a definir.
- Qué se devuelve: la compra que reclama; los pospagos sólo si los nombra.
- Garantía: hay que respetar la que promete cada tienda (7, 14 o 30 días según la oferta).

## Avisos
Van a Santiago: devolución sobre el tope, banco o contracargo, salud, idioma sin activar, 3 fallas seguidas.

## Cómo conviene armarlo
- Casilla de Gmail + un script de Google programado cada 5 minutos: contesta 24/7 sin la Mac prendida y sin contratar servidor. La guía sugiere Cloudflare con dominio propio; hace lo mismo con más piezas.
- El ejecutor de devoluciones es aparte y necesita la sesión de Impultienda abierta en la Mac. La IA que escribe nunca mueve plata.
- Orden: modo borrador (no manda nada) → envío automático por idioma → devoluciones con tope chico.
- Cada devolución se anota en `~/Panel-Disputas/datos/devoluciones.jsonl` y el panel muestra cuántas disputas se atajaron.
