# App de entrega (área de miembros de Impul)

> El entregable deja de ser un PDF suelto y pasa a ser una app con contenido, plan diario y tienda propia. Primera prueba: Retrato del Amor Argentina.

## Ideas clave
- Tienda tipo **ÁREA** «Retratos del Amor» (`retratos-del-amor`). La app vive en `https://retratos-del-amor.impultienda.ar/m` y se entra con el mail de compra.
- Referencia de estructura y estilo que pidió Santiago: la app del Ritual Rojo del Hígado (`app.menteproposito.com/ar-higado`).
- **Prueba, 21/12/2026:** hecha y **sin conectar** a la tienda, al embudo, a los mails ni a los anuncios. No conectarla hasta que él lo pida.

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

## Lo aprendido de la plataforma
- El contenido **Texto** acepta HTML con `<style>`, `<details>`, botones e imágenes: así se copia el diseño. La portada de cada contenido se muestra entera adentro.
- Los **productos de acceso** propios del área cobran sólo en **USD** y necesitan Impul Pay o Stripe conectado ahí. Por eso se usaron los checkouts de la tienda AR. Con productos de acceso, la compra se desbloquearía sola dentro de la app.
- Los precios de las fichas están escritos a mano: si cambian en la tienda, hay que cambiarlos acá.
- La vista previa muestra un avance de ejemplo («3 de 7 terminados»); no es real.
- Subir archivos al navegador de a uno y de hasta ~3 MB: los envíos grandes cortan la conexión.

## Preguntas abiertas
- El retrato, la letra M y la fecha del 14/3/2027 son iguales para todas las clientas; la fecha vence.
- ¿Los pospagos comprados se abren dentro de la app o siguen llegando por mail?
- Falta probarla con una clienta real (alta de miembro).

## Relacionado
[[retrato-del-amor]] [[tsl-pospago]]

## Fuentes
- PDFs y precios de la tienda `retrato-del-amor` (21/12/2026) · scripts en `OUTPUTS/scripts-quiz/retrato-amor/app-ar/`
