# Le Protocole Jéricho 🇫🇷

> Versión francesa de [[jericho-protocol-en]] (hongo de uñas, VSL). Todo igual al inglés; sólo cambia el experto: Walter Hayes → **Henri Delahaye** (mismo avatar). Palabra clave: **JERICHO FR**.

## Datos
- **Precio:** 18,90 € (cargado US$ 20,22). Cupón de los 2 minutos: `JERICHO10` (10 %).
- **Pospagos (US$):** Henri à vos côtés 59,90 → 35,90 · Des pas sûrs 39,90 → 23,90 · Talons doux 20,90 → 14,90 · Jambes tranquilles 59,90 → 29,90.
- **Tienda:** `le-protocole-jericho` («🇫🇷 (JE) Le Protocole Jéricho») · https://le-protocole-jericho.impultienda.ar
- **App de entrega:** `le-protocole-jericho-app` · https://le-protocole-jericho-app.impultienda.ar
- **Archivos:** `~/Desktop/protocole-jericho-fr/` (producto, landing, vsl, `.taller`). Guion: [OUTPUTS](../OUTPUTS/2026-12-30-guion-vsl-protocole-jericho-FR.md).
- **VSL:** 27:00. El botón aparece en el segundo **1302** («Voici le Protocole Jéricho»).
- Sin anuncios: Santiago pidió sólo VSL y página.

## Estado (30/12/2026)
- Hecho: guion, voz, landing, 8 productos en PDF, checkout, app con 9 videos en francés, embudo **Activo**. Demo recorrida por la rama «sí» y por la rama «no».
- En curso: el avatar que habla a cámara (6 momentos). La cuenta de HeyGen de Santiago estaba en 0 y se renueva el 30/12 a las 11:58. Imagen y audio ya subidos: assets `e1db4cbef6484e13820a5bd06496b048` y `4b4c0ce1b2d246b7922ddff5103db19e`.
  - Al tenerlo: `walter/habla.mp4` → medir `desfase.txt` → `final2.py` partes 3, 4, 5, 7, 11 y 12 (de 16) → montar → recortar la lección `v6-laps` y resubirla a la app (hoy va sin avatar).
- De Santiago: subir el VSL a Panda y pasar el embed (la landing muestra «La vidéo arrive»), cobro, pixel y dominio.

## Aprendizajes
- **30/12, pedido de Santiago: fijarse que los subtítulos viejos estén borrados, como en el inglés.** Se mide toma por toma con `restos.py`. Quedaba una rayita en 2 tomas (planos 337 y 340), ya borrada.
- ⛔ **Al pasar un VSL a otro idioma, partir del `clips.json` FINAL del original, no de `plan.py`.** En el inglés, 31 tomas se habían recortado o cambiado a mano después (bandera argentina, mate, cúpula) y el plan no lo sabía: en el francés volvieron a aparecer. El mapa sale de comparar `clips_antes.json` con `clips.json`.
- HeyGen: la web abierta en Chrome puede ser la de otra persona. Mirar el nombre de la cuenta antes de gastar créditos. Sin créditos tampoco deja crear el photo avatar.
- Los textos fijos del checkout («¿Tenés un cupón?») siguen el idioma del navegador: en español se ven en español.
- Recursos de Impul: subir los videos de a uno y esperar unos 15 s; si se manda el siguiente antes, uno se pierde sin aviso.

## Preguntas abiertas
- «Plus de 11 000 personnes» del checkout: ¿es un dato real?
- Jambes tranquilles menciona la quinina (heredado del inglés) y choca con la regla de no nombrar medicamentos.

## Relacionado
[[jericho-protocol-en]] · [[vsl-reglas-de-armado]]
