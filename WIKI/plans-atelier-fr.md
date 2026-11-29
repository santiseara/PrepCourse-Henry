# Plans d'Équipement d'Atelier (oferta Francia)

> Clon para 🇫🇷 Francia de **Workshop Equipment Build Plans** (`shoptools.creativodigital.shop`, página de Meta "Creativo Digital"): 36 herramientas de taller para soldar uno mismo (martillo pilón a cubierta, prensa de forja 24 t, prensa 20 t, lijadora 2x72, mesa de soldar 4x8, fraguas) en 6 PDF + 5 bonos. (fuente: pedido de Santiago del 2026-11-28)

## Ideas clave
- **Pedido de Santiago:** clonar **exactamente iguales** solo los anuncios que el original tiene **duplicados**; si son menos de 6, el resto de la tanda va con variables.
- **Su oferta:** US$ 27 (tachado US$ 158, "Black Friday price"), 36 planos en pulgadas + milímetros, garantía 7 días, derechos de construcción y venta incluidos, "no lathe needed".
- Nombre de trabajo en francés: **"Plans d'Équipement d'Atelier"** (a confirmar por Santiago).

## Su biblioteca (medida el 2026-11-28)
24 anuncios activos, todos arrancados entre el 13 y el 28/11. Deduplicados por `xpv_asset_id`:
| Video | Copias | Hook |
|---|---|---|
| A · 31 s | **3** | Power hammers sell for $15,000 / car tire |
| B · 33 s | 2 | 24-ton forging press costs up to $6,000 |
| C · 30 s | 2 | Power hammers up to $8,000 / trailer tire |
| D · 15 s (DCO) | 2 | igual a C, corto, "Cyber Monday offer" |
| E · 15 s (DCO) | 2 | igual a C, corto, "Black Friday week" |
| estático | 2 | "A car tire, a spare axle…" (<100 impresiones, no cuenta) |
El resto (lijadora 2x72, mesa 4x8, "Stop buying shop tools", "Your welder can build…") corre en una sola copia.
**5 videos duplicados → 5 clones exactos + 1 variable** (prensa de taller 20 t, misma DNA).

## Su edición
- Voz en off de hombre (F0 130-154 Hz), subtítulos amarillos en mayúscula con borde negro, 2-3 palabras, centrados.
- Estructura fija: hook de precio ancla sobre b-roll de soldadura → mockup del pack ("WORKSHOP EQUIPMENT BUILD PLANS", sello $5) → grilla de los 6 tomos + tira de bonos → **tablet en mano mostrando el plano página por página** ("A REAL PROJECT, PAGE BY PAGE") → renders de forja/prensa/yunque → b-roll de soldador → placa final con mockup, "36 BUILDS · 6 VOLUMES · 5 BONUSES" y botón "GET THE PLANS →".
- Los cortos D/E llevan la píldora amarilla "BLACK FRIDAY WEEK" arriba todo el video.

## Adaptación a Francia
- Euros en lugar de dólares, **solo milímetros**, números escritos en letras para la voz, "vous".
- Voz: ver la regla del acento francés en [[como-trabajar-con-santiago]].

## Lo que hicimos (tanda 1, 2026-11-28)
- **6 videos** en `~/Desktop/plans-atelier-fr/anuncios/28-11 - 1..6.mp4` (29,5 · 32,3 · 28,8 · 15,7 · 14,7 · 32,3 s). Santiago los sube al Drive.
- **Voces:** Orus con `gemini-3.1-flash-tts-preview`, 162-176 Hz. Tres salieron con el estilo de personaje en francés (*Julien, soudeur à Montreuil, se filme pour un pote*), que da voz más grave (162 Hz) sin perder naturalidad. La V4 salió de AI Studio en Chrome porque se acabó la cuota del 3.1 por API.
- ⛔ **El juez de acento de Gemini es ruidoso**: la misma muestra sacó 10, 6 y 8. Lo confiable es **comparar de a pares** (y repetir con el orden invertido, porque premia al audio A). Así quedó claro: el 2.5 es robótico (3/10 siempre) y el 3.8 apurado (5 vs 9).
- **Mockup en francés:** su PNG editado en el ChatGPT de Santiago (`imagenes/mockup-plans-atelier-fr.png`) y recortado con Vision (`scripts-vsl/recorte_objeto.swift`, `VNGenerateForegroundInstanceMaskRequest`: recorta objetos oscuros sobre negro sin comerse el libro).
- **Páginas del plano y tomos traducidos por código** (`scripts-vsl/fr_paginas_atelier.py`) sobre las imágenes de su landing. ⛔ Didot no trae la raya "—" y usa cifras antiguas: va **Bodoni 72**.
- **Tablet en mano:** foto de ChatGPT con pantalla verde #00FF00, keyeada por código con las páginas adentro (`scripts-vsl/escenas_atelier.py`), una escena por proyecto (martillo, prensa 24 t, pórtico, prensa 20 t).
- **Editor:** `scripts-vsl/edit_atelier.py` (copia de `edit_soldador.py`) con **tramos** (un rango de palabras donde todos los cortes salen de una lista fija: la tablet ocupa 8 cortes seguidos), placa final como overlay de pantalla completa y sin SFX. Planes: `gen_atelier_plans.py`.
- 🐞 Con una placa fija (`fixed`) el cálculo del fin de subtítulos agarraba la píldora y **el video salía sin subtítulos**. Arreglado con `N_OV`.
- **B-roll:** 1.084 ids de 13 tags → 302 bajados → **92 curados a mano** por hoja de contactos (los tags traen Thor, gimnasio, bowling, juegos) → filtro de ventanas limpias. Los tags útiles: `tirehammer`, `powerhammer`, `forgingpress`, `anvilstand`, `coalforge`, `shoppress`, `beltgrinder`, `weldingprojects`, `weldingtable`.

### Corrección del 28/11: ganchos distintos
- Santiago: *"me hiciste todos anuncios con el mismo hook"*. Quedaron el 1 (marteau-pilon 15 000 €) y el 2 (presse 24 t); el 3-6 se rehicieron con ganchos de otro ángulo: **identidad** ("Votre poste à souder peut fabriquer tous les outils de cet atelier"), **orden** ("Arrêtez d'acheter vos outils d'atelier. Fabriquez-les."), **plata** ("Et si votre atelier vous rapportait de l'argent ce mois-ci ?", con el derecho de fabricar para vender) e **historia** ("Samedi matin, j'avais un tas de chutes d'acier…"). Guiones: `OUTPUTS/2026-11-28-plans-atelier-fr-guiones-v2.md`. Regla en [[guiones-y-anuncios]].

## Preguntas abiertas
- Falta landing y producto en francés.

## Relacionado
[[tesoro-del-soldador]] · [[herrero-de-finde]] · [[guiones-y-anuncios]]

## Fuentes
- Biblioteca de anuncios de Meta, búsqueda `shoptools.creativodigital.shop` (2026-11-28)
- OUTPUTS/2026-11-28-plans-atelier-fr-guiones.md
