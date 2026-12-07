# Atelier de Vestidos

> Oferta nueva 🌎 LATAM (español neutro, "de tú"): **clon exacto de `dolldressatelier.impultienda.ar`**
> (The Doll Dress Atelier, inglés) traducido y re-ilustrado para el mercado hispano.
> Vive en `atelier-de-vestidos.impultienda.ar` a **US$ 15,90**. Creada el 6/12/2026.

## Ideas clave

- **El producto**: 101 patrones de vestidos de muñeca a crochet, paso a paso, para **muñecas de moda de
  29 cm (11,5")** — el estándar tipo Barbie. 7 colecciones + 6 bonos. Descarga digital inmediata.
- **El ángulo**: *piezas pequeñas, grandes posibilidades*. Un vestido se teje en **una o dos tardes y con
  menos de un ovillo de hilo**, así que el costo por pieza es mínimo y el margen de reventa es enorme.
  Los tres usos: para la nena / para regalar / **para vender en ferias y por Instagram**.
- **El método**: *Elige, Teje y Viste* (traducción de *Pick, Crochet & Dress*).
- **La landing es idéntica al original**: mismo markup, **mismo `<style>` y mismo `<script>` del ticker,
  sin tocar un byte**. Solo cambia el texto y los `src` de las imágenes.

## Detalles / notas

### Estructura de la landing (14 secciones)
Ticker superior → hero con video vertical → "te encanta tejer, pero tu gancho siempre hace lo mismo" →
"piezas pequeñas que hacen cosas grandes" (4 escenas) → el método (3 pasos) → galería de muñecas →
las 7 colecciones + "Un vistazo por dentro" (3 páginas de patrón) → para quién es → los 6 bonos →
qué incluye + mockup + precio → los primeros 7 días → garantía de 14 días → FAQ (7 preguntas) →
cierre + legal.

### Nombres en español neutro
- The Doll Dress Atelier → **Atelier de Vestidos**
- 101 Crochet Doll Dresses → **101 Vestidos de Muñeca a Crochet**
- Colecciones: *Vestidos de Diario · Jardín y Flores · Volantes y Capas · Encaje y Abanicos ·
  Vestidos de Fiesta · Vestidos de Noche · Novia y Blanca Nieves*
- Bonos: *1 Bolsos y Carteras a Crochet · 2 Sombreros y Gorros · 3 Zapatos y Botas ·
  4 Vestidos de Princesa Encantada · 5 El Guardarropa de la Muñeca · 6 La Guía de Negocio del Atelier*

### Terminología de crochet (decisión de Santiago, 6/12)
Los 3 patrones de muestra van con **términos en español**, no en inglés: *cad* (cadena), *pe* (punto enano),
*pb* (punto bajo), *pma* (punto medio alto), *pa* (punto alto), *hilera*, *vuelta*, *gancho*.
La pregunta del FAQ sobre terminología se reescribió como **"¿Los patrones usan la terminología en español?"**.

### Las 11 imágenes con texto quemado, rehechas sin gastar créditos de IA
De los 39 recursos, 28 no tienen texto. Los otros 11 se repintaron **con Pillow y HTML + Chrome headless**,
reusando las fotos originales:
- **6 tapas de bonos**: banda superior y pie repintados con el color de fondo, y los títulos re-tipeados
  en **Playfair Display variable** (`set_variation_by_name('Bold')`, la estática venía rota) + Lato.
- **3 páginas de patrón**: rehechas enteras en HTML/CSS y capturadas con `chrome --headless --screenshot`
  a 900×1164, con las fotos de muñeca recortadas de las originales.
- **El mockup del libro**: tapa repintada por interpolación vertical por columna (conserva el degradé de
  luz) y la **tablet re-warpeada** con una perspectiva de 8 coeficientes (`Image.PERSPECTIVE`).
- **`m-pattern`** (la tablet con el patrón): rectificada → rebuilt en HTML → warpeada de vuelta con un
  multiplicado de "pantalla" para que recupere el tinte de la foto.

## Cómo quedó montada (6/12/2026)

| | |
|---|---|
| Tienda | `atelier-de-vestidos.impultienda.ar` (id `eb9c317f-f2c1-48c4-bfc5-6f714223e491`) |
| Idioma | **es-419 (Español neutro LATAM)** — no se puede cambiar después de crear la tienda |
| Precio | **US$ 15,90**, pago único |
| Modo de cobro | **Multidivisa** con **Impul Pay** (igual que Mi Taller Navideño): cobra en USD y cada comprador ve su moneda local |
| Landing | `Diseño de tienda → Contenido → HTML propio`, 34.710 bytes |
| Recursos | 38 imágenes `.webp` + `hero.mp4` (2,5 MB, 540×960, 25 s) |
| CTAs | 3, todos a `/checkout` relativo |

Copia local de todo en `~/Desktop/atelier-de-vestidos/` (`landing/` + `imagenes/`).

## Preguntas abiertas

- **Faltan los PDFs del producto**: el ebook y los 6 bonos no están subidos todavía.
- **Faltan los bonos en `Diseño de ebooks`**: el original los tiene cargados con valores
  **10 / 7 / 6 / 17 / 17 / 17** para que aparezcan en el checkout. Hay que replicarlos.
- Falta el **backend** (4 OTOs clonados del molde de Scented Stones) y la tanda de anuncios.

## Relacionado
[[christmas-stitch-kit]] · [[crochet-painting]] · [[shopify-y-checkout]] · [[quizzes-reglas-de-armado]] ·
[[imagenes-y-mockups]] · [[internacionalizacion]]

## Fuentes
- `dolldressatelier.impultienda.ar` (la oferta original en inglés)
- `OUTPUTS/2026-12-06-landing-atelier-de-vestidos.txt`
