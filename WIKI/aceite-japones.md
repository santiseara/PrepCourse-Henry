# Aceite Japonés (español neutro, US$ 17,99)

> Oferta de referencia: VSL de `aceitejapones-latam.impultienda.ar` (Akemi, 36 anuncios el 28/12/2026). Muestra para el mentor de Santiago. Palabra clave: **ACEITE JAPONES**.

## Ideas clave
- Mecanismo: la raíz es una fábrica con la puerta abierta (caída invisible); el ritual cierra, calma y despierta, contando «ichi, ni, san». 12 noches, 2 por semana.
- Mismos golpes, orden y edición que el original, con texto propio y avatar propio (Emiko, japonesa de ambo azul). El original LATAM dura 20:45 (la versión argentina, 21:40), ~440 tomas, oferta cerca del 17:45.
- **Testimonios de muestra (pedido del 28/12):** 6 bloques [T] hechos con IA, con el cartel «Testimonio de muestra». Se cambian por los reales antes de vender.
- Velocidad 1,20. Garantía de 42 días, 4 regalos y planner.

## Estado (28/12/2026)
- **VSL terminado:** `~/Desktop/aceite-japones/vsl/VSL - Aceite Japones - neutro (muestra).mp4` · 20:18, 720x1280, velocidad 1,20. Precio en pantalla a los 1055 s; primer «toca el botón» a los 1109 s.
- Controles: labios 48/48 tomas (mediana 0,007 s), subtítulos 391 palabras (mediana 0,003 s), audio = video.
- Costo: ~185 créditos de HeyGen (cuenta de ebooks, Avatar 6 Estándar 720p).
- Guion: [OUTPUTS](../OUTPUTS/2026-12-28-guion-vsl-aceite-japones-NEUTRO.md). Taller: `.taller/` (`linea.py` tiempos, `render.py` tramos, `placas.py`, `mezcla.py`, `labios.py`, `subs.py`).
- **Para poner testimonios reales:** cambiar `heygen/t1..t6.mp4` y sus audios y volver a correr la línea de tiempo; en `render.py` sacar el cartel.

## Tienda (28/12/2026)
- **Publicada:** https://aceite-japones-casero.impultienda.ar/ (`🌎 (AJ) Aceite Japonés Casero`, copiada de Jericho, español neutro, US$ 17,99).
- **Landing** con la estructura del original y el VSL de Panda (`bb2f7ba1…`); la oferta aparece en el segundo 1055 (probado con mensajes simulados). `?preview` la muestra sin esperar. Diferencias con el original: «10 minutos» en lugar de «20 segundos» (es lo que dice el VSL), sin testimonios y sin precio inflado tachado.
- **Productos:** guía de 24 páginas, 4 regalos y planner. Pospagos: Emiko, Día y Noche 59,90 · Rostro de Seda 39,90 · Uñas Fuertes 20,90 · Noches de Calma 59,90; DS 35,90 / 23,90 / 14,90 / 29,90.
- **Checkout:** garantía de 42 días y cupón `EMIKO10` (10 %), que se ofrece a los 120 s. **Embudo Activo**, recorrido en demo por la rama de rechazo.
- **App de entrega:** https://aceite-japones-casero-app.impultienda.ar/ , sin login, link externo del principal. Control de seguridad que frena o adapta el ritual, test, ritual guiado con cronómetro, 12 noches, guía, regalos y pospagos. Cambiarla: `python3 .taller/app/build.py` y pegar `app.html` en `/dashboard/aceite-japones-casero-app/miembros/landing`.
- Fuentes: `~/Desktop/aceite-japones/` y `OUTPUTS/scripts-quiz/aceite-japones/`.
- ⚠️ **Antes de prender anuncios:** el VSL de Panda todavía tiene los 6 testimonios de muestra. Cambiarlos o sacarlos; si cambia la duración, corregir `SEG_OFERTA` en la landing.

## Preguntas abiertas
- Faltan (de Santiago): cobro, pixel, dominio y testimonios reales. Anuncios: sin hacer.

## Relacionado
[[vsl-reglas-de-armado]] · [[caza-de-ofertas]] · [[cabello-fuerte]]
