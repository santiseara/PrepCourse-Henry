# Planos para tu Campo (LATAM)

> Clon de **FARMSTEAD BUILD BLUEPRINT** (farmstead.dgdownload.com) para LATAM en español neutro.
> 120 proyectos de construcción de campo con plano medido, lista de materiales y costo estimado.
> Análisis completo en `OUTPUTS/2026-11-29-analisis-farmstead-build-blueprint.md`.

## El ganador que se modela

| Campo | Dato |
|---|---|
| Página | **Digital books**, sin marca personal |
| Antigüedad | desde el 15/10 → **45 días** = ballena |
| Arsenal | **98 ads activos** (54 video + 44 estáticos), 53 videos únicos |
| Precio | US$ 27 (ancla 97), pago único, garantía 7 días |
| Landing | corre en **Impultienda** (`cdn.impultienda.ar`, archivos nombrados en español) |
| Empresa | readify labs LLC, Sheridan WY |
| Texto | **un solo body y un solo título** en los 98 ads: la variación vive en el video |

**Escalado:** tandas de 5 a 10 creativos cada 2-5 días, sin bajar el ritmo en mes y medio.

## El formato, medido

- **Barra inferior fija que ocupa el 29,8 % exacto del alto** (382 px de 1280; 572 px en 1080×1920,
  desde y=1348), verde **#143E19**: titular blanco + ámbar **#DA9A27**, "PLAN · MATERIALS · COST",
  botón verde **#56B36D** y el mockup a la derecha (480×360 desde x=579).
- **Caja de hook ámbar con texto negro**, dos renglones, arriba.
- Subtítulo blanco condensado con la palabra que suena en amarillo.
- B-roll de campo + **hojas del producto a pantalla completa** + un render aéreo con etiquetas.
- Placa final verde con el mockup y el botón.
- **Voz de hombre, 122-140 Hz** (medido sobre 6 de sus ads).
- Segunda familia: **avatar IA de 20-21 s**, hook propio de 8-10 s + un **cuerpo idéntico** en los cinco.

## Nuestra tanda 1 (30/11/2026)

Seis videos, 17,9 a 39,5 s, con la barra, las fichas en metros y la placa final en español.
Guiones en `OUTPUTS/2026-11-29-guiones-planos-para-tu-campo-LATAM.md`, descripción en
`OUTPUTS/2026-11-29-descripcion-ads-planos-para-tu-campo.md`.

| N | Gancho |
|---|---|
| 1 | Muchas obras del campo terminan costando el doble: no es la madera, es adivinar |
| 2 | La lista de obras que vienes postergando |
| 3 | Imagina tu campo así, planificado antes de gastar un peso |
| 4 | Empezamos con seis gallinas y ahora quieren cabras |
| 5 | La primera helada se llevó media huerta |
| 6 | El plano gratis de internet con medidas que no existen (el corto de 18 s) |

## Producción

- **Voz:** Orus, `gemini-3.8-flash-lite-tts` con el estilo neutro LATAM de `work/style_es2.txt`,
  cortando el preámbulo con `scripts-vsl/cortar_estilo.py`. Salieron en **120-155 Hz**.
- **Pool:** 2.359 IDs de 12 tags de TikTok → 260 bajados (219 cuentas) → **76 con ventana limpia**
  (`filtro_pool_campo.py`) → **56 tras el pase a ojo**.
- **Gráficos, todos por código:** `gfx_mockup_campo.py` (el mockup del pack), `gfx_campo.py`
  (barra y placa final) y `gfx_fichas_campo.py` (6 fichas de proyecto en metros).
- **Editor:** `edit_campo.py` (derivado de `edit_atelier.py`) con soporte de `barra`.
- **Música:** la pista de taller de Santiago, balanceada con `cama_acm.py` (14,6/25,8/31,2/22,1/5,8).

## Pendiente
- El **video con avatar** (HeyGen Avatar IV): la foto está generada pero no se pudo bajar porque la
  extensión de Chrome cerraba la pestaña. El V6 salió con b-roll, igual que los otros.
- La landing en español.

## Relacionado
[[guiones-y-anuncios]] · [[plans-atelier-fr]] · [[como-trabajar-con-santiago]] · [[herrero-de-finde]]

## Fuentes
- Biblioteca de Anuncios (98 ads raspados con `biblioteca_cdp.py`)
- farmstead.dgdownload.com (landing completa)
