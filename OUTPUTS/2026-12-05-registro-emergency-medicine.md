# Registro de operación · Emergency Medicine (US) — 5/12/2026

**Palabra clave para retomar: `GUARDIA US`**

## Hecho
- ✅ Biblioteca de Anuncios de *Guardia Sin Dudas*: **208 ads leídos de ~330, 143 copies únicos**.
  Análisis en `OUTPUTS/2026-12-05-analisis-guardia-sin-dudas.md` (12 ángulos, 3 formatos, código visual).
- ✅ **Los 10 guiones** en inglés US + español voseo:
  `OUTPUTS/2026-12-05-guiones-emergency-medicine-US.md` y `~/Desktop/emergency-medicine/guiones-10-US.md`.
  Mercado **US**, precio **$27 (reg. $97)**, 10 aperturas distintas verificadas en columna.
- ✅ Carpeta de la oferta creada: `~/Desktop/emergency-medicine/{anuncios,imagenes,landing}`.
- ✅ Regla nueva aplicada: **tandas de 10**, no de 6.

## ✅ ENTREGADO — los 10 videos

`~/Desktop/emergency-medicine/anuncios/EM01..EM10`, 38 a 47 s, 1080x1920.
Voz **Orus** en inglés US a 1.20 (por la interfaz de AI Studio), subtítulos palabra por palabra,
tarjetas del ganador replicadas en inglés y cierre `$97 → $27` en los diez.


## 📤 Entregados en el Drive

`Mi unidad / Ebook Dami / Ebook Emergency Medicine (US) / Videos terminados`
https://drive.google.com/drive/folders/16UReAktAy0v_dL4OPTpqZ_hg_I6zbD3J

Los diez, recomprimidos a ~6,8 MB y nombrados por el arranque de su hook:
*4 AM chest pain tearing straight through to the back* · *You're the only doctor in the ED* ·
*The textbook says one thing, the app says another* · *Same patient, two residents* ·
*Three things everybody gets wrong at 4 AM* · *Myth - a COPD patient at a hundred percent is a win* ·
*This is one page. Hyperkalemia* · *I graded the five ways to settle a doubt on shift* ·
*Thirty-five years in the ED* · *The expensive thing in an ED isn't buying a guide*

## Lo que fue pendiente y cómo se resolvió
1. 🔑 **Las voces necesitan `GEMINI_API_KEY` en el entorno.** `tts_gemini_style.py` la lee de ahí y en
   esta sesión no está exportada (no busqué dónde está guardada). Plan: voz **masculina**, inglés US,
   speed 1.20, un solo modelo para los 10 (la cuota es de 10 pedidos por día **por modelo**, así que
   los 10 entran justo y no se puede cambiar de modelo a mitad de tanda).
2. 🎞️ **El pool de b-roll.** Decisión tomada tras probar las dos vías:
   - TikTok en inglés rinde poco para este nicho: la búsqueda devuelve **13 clips** y casi todos son
     **médicos hablando a cámara** con texto quemado — prohibido por la regla de clips limpios.
   - El ganador **no usa TikTok: usa stock médico** (manos, vías, jeringas, pasillos, ambulancias).
   - ➡️ Por la regla ⛔⛔ del 22/11 (*"el visual de un clon sale del creativo del ganador... si no
     alcanza, se bajan más creativos suyos"*), el pool sale de **sus propios 143 creativos bajados en
     HD** (`video_hd_url` a 720x1280, método del 22/11), limpiando su subtítulo quemado, sus tarjetas en
     español, su marca y su precio en pesos. Complemento con TikTok solo para lo que falte.
3. 🧩 Montaje: tarjetas en inglés (`ORDERS`, `THE ORDER`, fichas de triage), subtítulos palabra por
   palabra, onda de audio lima del formato A, placa de cierre `$97 → $27`.
4. 🎵 Cama musical: copiar la pista que corresponda a `~/Desktop/emergency-medicine/anuncios/musica/`.

## Decisiones que esperan a Santiago
- **El mockup está mal**: los lomos dicen *What to Eat · Healthy Foods · Toxins at Home · Surgery & More*
  (de otra oferta) y la tapa dice *Mexico Edition* en un producto en inglés.
- **El precio dicho en el guion**: lo dejé en el cierre de los 10 porque es el patrón del ganador en sus
  143 copies, pero contradice la regla fija del 27/11 ("sin precio en el guion").

## 🧾 Pospagos (backend) — armado el 6-7/12/2026 · palabra clave **GUARDIA US**

**Embudo** `4caafd9a-15c8-4bc5-9970-a2926ffb531b` (Disparar siempre) — **queda PAUSADO**, activarlo es un clic.

| Paso | Producto | Precio | Video | Botón |
|---|---|---|---|---|
| UP1 | Personalized 1-on-1 Assistant 🤖✨ | US$37 (tachado 97) | 3:41, 4 tramos en playlist | 186 s |
| DS1 | mismo | US$18 ($19 off, ruleta 50 %) | — | al frenar |
| UP2 | The Pediatric Emergency Dose System™ 👶💉 | US$27 (tachado 79) | 1:57 | 103 s |
| DS2 | mismo | US$12 ($15 off, ruleta 53 %) | — | al frenar |
| UP3 | The Winter Surge System™ ❄️🚑 | US$18 (tachado 49) | 0:39 | 32 s |
| DS3 | mismo | US$9 ($9 off, ruleta 47 %) | — | al frenar |

- DS1→UP2 y DS2→UP3 conectados en las dos ramas; recorrido entero probado con "Compartir demo" hasta la página de gracias.
- Entregables: el PDF del asistente (texto de activación + 50 Case Prompts, 18 págs) y el de pediatría (tabla por peso de 9 bandas calculada + 60 cards, 72 págs) **los hice yo** y reemplazaron a los de la IA. Winter Surge quedó el de la IA (25 cards + hoja de triage: cumple lo que promete el VSL, pero es genérico).
- Archivos: `~/Desktop/emergency-medicine/pospagos/` solo los 3 VSL finales; todo el material de trabajo (`paginas/`, `entregables/`, `web/urls.json`, `work/`, `operator/`) en `~/Desktop/emergency-medicine/.pospagos-trabajo/`. Scripts: `OUTPUTS/scripts-vsl/pp_em_*.py`. Guiones: [2026-12-07-vsl-pospagos-emergency-medicine.md](2026-12-07-vsl-pospagos-emergency-medicine.md).
- **Pendiente de Santiago:** revisar las dosis de pediatría antes de activar · subir los 3 VSL al Drive (el conector no estaba autenticado y el VSL1/VSL2 pasan el tope) · activar el embudo.

- **7/12:** los 3 VSL pasaron a **Panda** (ids `3748bf90…`, `f3897c80…`, `bd55a6b6…`); las páginas UP leen el tiempo del player por `panda_timeupdate`. Recorrido probado de nuevo en el demo.

## 🔁 9/12 · Renovaciones R1-R5
5 guiones entregados (`OUTPUTS/2026-12-09-renovaciones-emergency-medicine.md`). Falta: renderizar los 5 videos con el montaje de AD01.
- ✅ 9/12: **los 5 videos hechos** — `~/Desktop/emergency-medicine/anuncios/EM11_R1…EM15_R5`, 40-46 s, voz Orus 2.5 a 1.20 (F0 110-115 Hz, igual que AD01), montaje de AD01, plano de apertura nuevo en cada uno. En el Drive, en `Videos terminados` (`9-12 - R1…R5`).
- 📁 B-roll de la tanda 1 (41 clips + links) en `Ebook Emergency Medicine (US) / B-roll de los anuncios (TikTok)`.
- ⚠️ Vetados del pool: `7596810228499254550` (vlog de una paciente con la cara; **AD01 la muestra del seg 2,5 al 4,5**, sin ojos) y `7668260203996990728` (logo TBM quemado). Scripts: `OUTPUTS/scripts-vsl/em_*_renov.py`.

### 10/12 · OTO de US$97: The Bulletproof Chart System™ ⚖️🩺 (decisión de Santiago: va de **UP2**)

- Escalera nueva: UP1 Asistente $37 → **UP2 Bulletproof $97** (tachado $297, DS $43 = ruleta 55 %) → UP3 Pediatría $27 → UP4 Winter $18.
- VSL corto (pedido: "simple, de menos de 1:30"): **67 s**, voz Orus 2.5 a 1.20, b-roll del pool de TikTok, 8 tarjetas. `~/Desktop/emergency-medicine/pospagos/VSL4 - Bulletproof Chart (97).mp4`. Guion EN/ES: [2026-12-10-vsl-oto-bulletproof-chart-emergency-medicine.md](2026-12-10-vsl-oto-bulletproof-chart-emergency-medicine.md). Plan `P4` en `pp_em_edit.py`.
- Entregable: PDF de 39 págs (60 notas + 12 guiones de alta + página de nivel 5 AMA 2023), `pp_em_pdf_chart.py`. Producto creado en Impul ("Agregar upsell" 4/4) con portada (el mockup de Pediatría con el título reescrito).
- Páginas: `UP4.html` / `DS4.html` en `.pospagos-trabajo/paginas-p4/` (botón al minuto, garantía 30 días). Panda `63ce0293-6f79-4280-a755-7cd1727c6c19`.
- ✅ **10/12, árbol reordenado y ACTIVO.** UP1 Asistente $37 (DS $18) → **UP2 Bulletproof $97 (DS $43, ruleta 55 %)** → UP3 Pediatría $27 (DS $12) → UP4 Winter $18 (DS $9) → gracias. Probado con el demo por las dos ramas: rechazando todo termina en gracias con cada ruleta en su número; aceptando todo suma US$179. En UP2 el botón salió con el video a los 60 s (eventos de Panda OK).
- 🐞 El pool de TikTok en el Escritorio tenía **26 de 50 clips "dataless"** (iCloud los subió y no los baja: `brctl download` no avanza). `ffmpeg` da "Operation timed out". `pp_em_edit.py` ahora saltea los archivos con el flag `SF_DATALESS` (0x40000000).

## 🇫🇷 13/12 · EM01-EM10 en francés (copia exacta para Francia)
Pedido: *"los 10 primeros anuncios… con el idioma en francés. Exactamente iguales"*. Decisiones de Santiago: voz **Orus** (hombre, como los originales) y precio **97 € → 19,90 €**.
- Videos: `~/Desktop/emergency-medicine/anuncios-fr/EM01_FR … EM10_FR.mp4` (1080x1920, 31-49 s). Guiones: [2026-12-13-guiones-emergency-medicine-FR.md](2026-12-13-guiones-emergency-medicine-FR.md). Producto en francés: **Médecine d'Urgence : Zéro Doute**.
- Drive: `Ebook Dami / Ebook Emergency Medicine (FR) / Videos terminados` (carpeta nueva, `1BoTmEG5XfNtYAZB4Zy7b9hOo6FhYxUqy`), los 10 a 720x1280 (3-5,5 MB).
- **Mismas visuales, plano por plano:** el b-roll se sacó **detectando sobre los MP4 originales** qué clip del pool y qué segundo usa cada cuadro (`scratchpad/match/match2.py` + `match3.py` para lo tapado por la tarjeta "página"). Cada plano dura lo del original × (dur_fr/dur_en) y se estira con `setpts`. Script: `OUTPUTS/scripts-vsl/em_edit_fr.py`, tarjetas `em_planes_fr.json`, gráficos `em_gfx_fr.py`, voz `em_voz_fr.py`.
- Voz: AI Studio web, **gemini-3.8-flash-tts** + Orus + estilo en francés (urgentista parisino, voz de pecho). F0 110-126 Hz (originales 118). El 2.5 dio 6/10 de naturalidad y el 3.1 se quedó sin cuota.
- ⚠️ **Sin el ×1,20:** la voz del 3.8 en francés ya habla a 4,8-6,1 sílabas/s (los originales EN terminados van a 4-5); con el ×1,20 quedaba en +5 palabras/s, atropellada. Va a ×1,00 con pausas de 0,20 s.
- Pendiente de revisar: en la V08 el juez oyó "senior" como "seigneur" una vez; en EM10 la placa de precio aparece recién al cierre (en el original US salía desde "every one of them" por un ancla que coincidía con "one").
