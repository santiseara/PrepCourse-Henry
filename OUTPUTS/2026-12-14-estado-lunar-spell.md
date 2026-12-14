# Estado — Lunar Spell EN (palabra clave: LUNAR)

Pedido de Santiago (14/12): análisis completo de los ads de lunarspell.com y **10 ads de testeo en inglés**
con lo que más repiten. Se puede cortar por límite de Claude: retomar desde "Falta".

## Hecho (14/12)
- Raspado 490 de ~640 ads (Chrome headless, sin tocar su Chrome). Análisis: OUTPUTS/2026-12-14-analisis-ads-lunar-spell.md
- 10 ads escritos (10 textos de pantalla EN/ES + 5 copys largos EN/ES): OUTPUTS/2026-12-14-ads-lunar-spell-EN.md
- Carpeta: ~/Desktop/lunar-spell/{imagenes,landing,anuncios}
- Clave del formato: video de 6-10 s SIN VOZ (clip de pareja + texto arriba + "Read the caption."); vende el copy.

## Hecho (14/12, tarde)
- 10 videos terminados (720x1280, 6,5-8 s, sin voz, música de los ads de ellos: musica/musica-lunar-spell-ganador.m4a): ~/Desktop/lunar-spell/anuncios/LS-EN-V01..V10.mp4
- Clips de TikTok (tags #cinematiccouple #proposalvideo #oldcouplegoals #redthreadoffate vía tiktok_cdp.py + dl_tikwm.py).
- Render: OUTPUTS/scripts-vsl/render_lunar_spell.py (tabla ADS: clip, inicio, duración, textos).

## Falta (en orden)
0. ✅ Subida a Drive (14/12): Ebook Dami / Ebook Lunar Spell (EN) / Videos terminados (10 videos + copys) https://drive.google.com/drive/folders/15euKyLfu9mW-g_fP7IoG18E3tfi7tDmh — falta: correcciones de Santiago.

## Falta (viejo, ya hecho)
1. Clips: bajar de TikTok (tikwm / OUTPUTS/scripts-vsl/dl_tikwm.py) clips cinematográficos de pareja en vertical
   (tags EN: #couplegoals #cinematiccouple #rainkiss #lovestory #proposal #oldcouple), los 10 de la lista del archivo de ads.
   V03 y V10 son IA (sacerdotisa / cara con kanji) → imagen + image-to-video lo más barato.
2. Montar cada video 720x1280, 7-9 s: caja blanca serif arriba, sub con ‼️, etiqueta "Read the caption." el último 1,5 s,
   música de las pistas que ya usa Santiago (WIKI/guiones-y-anuncios.md, regla 26/11).
3. Entregar en ~/Desktop/lunar-spell/anuncios/ y subir a Drive (Ebook Dami) como siempre.
