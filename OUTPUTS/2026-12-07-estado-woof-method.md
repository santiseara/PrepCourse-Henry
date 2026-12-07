# Estado — Woof Method (palabra clave: WOOF)

Oferta nueva para español neutro. Nombre: **MÉTODO GUAU**. Producto a US$14,90 (dato interno: NO va en los ads).
Pedido: análisis completo de los ads de woofmethod.com (mejores videos, patrones, hooks
repetidos) y después 10 videos de testeo de 1:00-1:30 (los de ellos duran ~4 min).

## Hecho (07/12)
- Biblioteca: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&q=woofmethod.com&search_type=keyword_unordered
  - 114 anuncios activos (contador). La lista vino VACÍA: corte de la Biblioteca por uso
    (WIKI/caza-de-ofertas.md, punto 6). Hasta "dog training" daba vacío. Hoy hubo caza.
- Landing woofmethod.com: web-app de adiestramiento de perros "10 minutos por día desde el
  celular". Quiz gratis de entrada ("Start free quiz"), 10 programas (K9 Discipline 28 días,
  Small Dog Manners, Stop the Destruction, Puppy Start, Service-Dog-Level, Hyper to Calm,
  Big Dog Manners, Reactivity Reset, Aggression Protocol, Sound Healing), 480 lecciones,
  55 comandos, clicker en el teléfono, diario. Ya tiene versión en español ("Ver en español").
  Segmenta por tipo de perro: grande amistoso / chico peludo / serio-reactivo / rescatado.
- Carpeta creada: ~/Desktop/woof-method/{imagenes,landing,anuncios}

## Hecho después (07/12 15:10)
- Raspado y análisis completos: OUTPUTS/2026-12-07-analisis-ads-woof-method.md. Videos de muestra en el scratchpad (woof/vids, woof/tx).

## Falta (viejo)
1. Cuando la Biblioteca vuelva: raspar los 114 (interceptor graphql + WheelEvent), deduplicar
   por hash de los primeros 128 KB, ranking por antigüedad/duplicados, bajar muestra de ~10 al
   scratchpad, transcribir con faster-whisper, sacar hooks/patrones.
2. Entregar el análisis. 3. Armar los 10 guiones (1:00-1:30, español neutro, hooks distintos).
- 07/12: 10 guiones escritos (OUTPUTS/2026-12-07-guiones-metodo-guau.md), programa = solo «Método Guau». Próximo: OK de Santiago y producción de los videos.

## Producción (07/12 tarde) — palabra clave WOOF
- Santiago pidió: **5 terminados primero** (1-5) para revisar; los otros 5 recién después de sus ajustes.
- Voces: ~/Desktop/woof-method/anuncios/work/voz/final/*.mp3 (Despina/Orus, Gemini).
- HeyGen: 11 renders Avatar IV 720p LISTOS (g01, g02o, g02t, g03…g10). Bajados 1-5 a
  ~/Desktop/woof-method/anuncios/work/heygen/. IDs de proyecto de los 6-10:
  g06 0e1aec2505894316b46515669a40a764 · g07 6940136e4d304b159dd0393164c77650 ·
  g08 2665291d50b84ee0afa19c4b994d49d3 · g09 eb57824f7b5843cca847e13098903453 · g10 83f35b77122b464a9c8dbd956c70355e
- B-roll: ids de TikTok sacados de las páginas de tag en Chrome (tikwm search está con captcha),
  bajados con dl_tikwm.py y filtrados con filtro_pool_campo.py → scratchpad woof/pool. Excluidos a mano:
  work/broll_excluir.json.
- Editor: OUTPUTS/scripts-vsl/edit_guau.py + gen_guau_plans.py (planes en work/planes/). Video 2 alterna
  dueña/entrenador con work/g02_cortes.json.
- 07/12 noche: LOS 10 ENTREGADOS en ~/Desktop/woof-method/anuncios/ («7-12 - N.mp4»), audio arreglado (sin saltos). Copias de 5,3 MB listas en ~/PrepCourse-Henry/.subida/metodo-guau-t1/ — FALTA subirlas a Drive (Ebook Dami / Ebook Método Guau (LATAM) / Videos terminados): el conector de Drive pide re-login (/mcp).
