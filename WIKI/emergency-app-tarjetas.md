# Emergency Medicine: app de las 180 tarjetas

> El entregable de la oferta de guardia en los 16 idiomas con tienda activa: una app sin login con las 180 tarjetas y los 5 bonos, más los PDF para imprimir. Hecha el 30/12/2026.

## Ideas clave
- Se vende «180 tarjetas en 4 tomos»: la app entrega eso. Cada tarjeta trae qué pedir primero, qué dar en orden con dosis, qué no hacer, a quién llamar y ECG cuando corresponde.
- Bonos adentro: 150 fármacos, 40 escalas que se calculan solas, 30 hojas de indicaciones, los 25 que no se mandan a casa y la calculadora de goteo (28 infusiones).
- Producto principal de cada tienda = link a `https://<tienda>-app.impultienda.ar/`. Los bonos siguen siendo PDF, con el mismo contenido que la app.
- El PDF de las 180 tarjetas (188 páginas) se guarda desde la app: «Más» → imprimir.
- Reemplaza a la app anterior por capítulos (motor `pack_em.py`), que ya no se usa.

## Tiendas
EN emergency-medicine-no-guesswork · IT medicina-d-urgenza-zero-dubbi · PL medycyna-ratunkowa-zero-watpliwosci · NL spoedeisende-geneeskunde-geen-giswerk · FR medecine-d-urgence-zero-approximation · HU surgossegi-orvoslas-semmi-talalgatas · DA akutmedicin-intet-gaetvaerk · HE refua-dhufa-efes-sfekot · RO medicina-de-urgenta-zero-dubii · HR hitna-medicina-bez-nagadanja · EL epeigousa-iatriki-xoris-eikasies · BG speshna-medicina-nula-predpolozheniya · TR acil-tip-tahmine-yer-yok · DE notfallmedizin-kein-ratselraten · SK urgentna-medicina-bez-dohadov · UK nevidkladna-medytsyna-bez-zdogadok.
- BG, TR, DE, SK y UK no tenían app: área creada y link puesto el 30/12.
- EN, TR, HU y NL tienen los 5 bonos como producto; en las demás hay 3 y los otros 2 (los 25 y la calculadora) van en la app.
- PT archivada: no se tocó.

## Cómo se actualiza
- Motor: `OUTPUTS/scripts-quiz/guardia-app/`. Fuente en `en/`; traducciones en `trad/<idioma>/*.tsv`.
- `./uno.sh <idioma> <tienda>` controla la traducción, arma, prueba y deja HTML y PDF en `.subida/guardia/`.
- Pegar el HTML en `/dashboard/<tienda>-app/miembros/landing`. Impul aceptó hasta ~980 KB.
- El link se carga en «Precio, título y más» → «Link de descarga externa»: no hace falta sacar el PDF, el link le gana.
- Después de subir PDF, recargar y comparar el tamaño de cada uno con el archivo local. El 30/12 el panel dijo que había subido un bono polaco y seguía el viejo.
- Respaldo de lo anterior: `~/Desktop/apps-entrega/`.

## Dosis para que revise un médico
La revisión fue con IA, no la firmó ningún médico. Puntos donde las guías no coinciden:
- Gluconato de calcio 10 o 30 ml · fosfato máximo 45 (tarjeta) o 80 mmol (ficha) · acetilcisteína, tope 100 o 110 kg
- Magnesio 1 o 2 g/h · ketorolac 15 o 30 mg · ceftriaxona 500 mg o 1 g · pantoprazol en 5 o 15 min
- ACV (tarjeta 101): exclusiones y ventana 4,5-24 h · TEP: heparina o HBPM · concentrado protrombínico en DOAC
- Ácido tranexámico · Fab de digoxina · anti-D antes de las 12 semanas · PAM 60-65 en ≥ 65 años
- Bicarbonato con pH 6,9 o 7,0 · insulina 0,05 en estado hiperosmolar · tiamina · apixabán con CrCl 15-29
- Vía aérea DAS 2015 o 2025 · esketamina · qué fármacos hay en cada país
- La calculadora no cubre insulina a dosis altas.

## Preguntas abiertas
- ¿Qué médico firma la revisión de dosis?
- Sin probar: imprimir desde un celular real, modo noche y botón de copiar.
- Los pospagos no se tocaron; el pediátrico tiene pocas dosis en varios idiomas.

## Relacionado
[[app-de-entrega-area-impul]] · [[emergency-medicine-it]] · [[emergency-medicine-pl]] · [[emergency-medicine-da]] · [[emergency-medicine-he]] · [[emergency-medicine-ro]] · [[emergency-medicine-hr]] · [[emergency-medicine-el]]

## Fuentes
- Pedido de Santiago, 30/12/2026; páginas de venta de las tiendas.
