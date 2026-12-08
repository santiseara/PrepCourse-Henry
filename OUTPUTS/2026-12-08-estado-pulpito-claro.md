# Estado — Púlpito Claro (palabra clave: PÚLPITO)

Carpeta: ~/Desktop/pulpito-claro/ (anuncios/ = finales; .taller/ = trabajo)

## Hecho (08/12)
- Análisis del competidor → WIKI/pulpito-claro.md
- 10 guiones → OUTPUTS/2026-12-08-guiones-pulpito-claro.md
- 10 voces (Gemini Orus) → .taller/voz/cut/
- 10 renders HeyGen Avatar IV 720p lanzados; ids en .taller/avatar/ids.json
- Montados y revisados: 1, 2, 3, 10 (subs medidos: mediano 0 ms, p90 20 ms)

## Falta
- Bajar renders 04-09 a .taller/avatar/render/vNN.mp4 (get_video → video_url)
- Por cada uno: ln -sf render a .taller/edit/avatar/VNN_avatar.mp4;
  bash OUTPUTS/scripts-vsl/avatar_recortar.sh ~/Desktop/pulpito-claro/.taller/edit VNN;
  python3 .taller/edit/montar.py NN; revisar hoja; medir_sync.py
- Subir los 10 a Drive: Ebook Dami / Ebook Púlpito Claro (AR) / Videos terminados (~5 MB)
- Descripción del anuncio (voseo, corta con emojis)
