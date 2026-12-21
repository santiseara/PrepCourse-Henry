# Traducción de la app de Retrato del Amor

Fuente: `~/Desktop/apps-entrega/trad/fuente_ret_es.json` (castellano rioplatense, voseo).
Es el contenido de una app de entrega (tarot/lectura simbólica) para clientas que compraron «Retrato del Amor».
La experta es una tarotista (Marta Ríos en Argentina; en cada país tiene nombre local).

Reglas:
1. Devolvé EXACTAMENTE la misma estructura JSON (mismas claves, mismo orden, misma cantidad de items). Traducí solo los valores de texto.
2. Dentro de "h" hay HTML: conservá TODAS las etiquetas, clases y atributos tal cual (`<div class="ra">`, `<p class="lead">`, `<ul class="ck">`, `<div class="box"><b>…</b>…</div>`, etc.). Traducí solo el texto visible. No agregues ni quites etiquetas.
3. Nunca escribas `{{` ni `}}`. Conservá los marcadores `{n}`, `{a}`, `{b}` tal cual.
4. Registro: el mismo que usa el libro de esa tienda (casi siempre tuteo cálido, de mujer a mujer; en francés «tu»). Nada de voseo argentino. Que suene nativo, no traducido.
5. Usá los términos del PDF principal de la tienda (archivo `principal.txt` que te paso): nombre del producto, nombre de la experta, signo (Escorpio), fecha (14 de marzo de 2027, ventana del 9 al 19 de marzo), letra M, etc. Si el PDF usa otra forma para algo, seguí el PDF.
6. Plan de 21 días: en `mods.plan.items`, "t" es «Día N · Título» (usá la palabra local para «Día» y el mismo separador « · »), "s" es solo el título corto. El item 0 no tiene número.
7. `mods.help`: en el recuadro que menciona «En Argentina la Línea 144…», NO pongas Argentina ni un número inventado: reemplazalo por una frase genérica del tipo «Si estás en peligro, llamá al número de emergencias de tu país o a una línea de ayuda contra la violencia.»
8. Referencias a dinero, cuotas o pesos argentinos: sacalas o volvelas neutras.
9. `L.hello` = «Hola, soy <nombre local de la experta>». `L.shop_title` = «Tienda de <nombre>».
10. Guardá el resultado como JSON válido (UTF-8, sin escapes \u innecesarios: ensure_ascii=False) en la ruta de salida que te indico, y comprobalo con `python3 -c "import json;json.load(open('<ruta>'))"`. Verificá también con un script que la cantidad de items por módulo y la secuencia de etiquetas HTML de cada "h" sea idéntica a la fuente.
