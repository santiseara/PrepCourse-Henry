Semana Resuelta Antiinflamatoria — tanda 1 producida (LATAM, 1/12/2026)

Clon de Cocina Resuelta (cocinaresuelta.cloud). 6 ads de voz en off, 9:16, 65 a 81 s.

QUE COPIA CADA VIDEO (6 de sus 7 estructuras, una cada una)
V1  Tercero que nota el cambio — la mama del colegio con el vestido ajustado   (41 % de su peso)
V2  Futuro binario con fecha — reanclado de "el verano" a "fin de anio"        (11 %)
V3  Contraste con la categoria vecina — el frasco de suplementos               (2 %)
V4  Prueba social del grupo — abre por la captura, no por la confesion          (3 %)
V5  Pregunta + demo — "sabias que podes desinflamar en siete dias"             (22 %)
V6  Espejo del problema — la barriga hinchada y el congelador                  (15 %)
Queda afuera solo el calendario ("Septiembre es el enero de verdad"): depende del mes y del hemisferio.

VOZ
Leda por Google AI Studio (API), un solo modelo para los seis: gemini-3.8-flash-tts, SIN bloque de
estilo. Speed 1.00. F0 de la tanda 195,9 Hz con desvios de -4,3 a +2,1 % (regla: menos de 8 %).
Las seis transcriptas con Gemini contra el guion: coincidencia 0,946 a 0,980, y todo lo que no
coincide son numeros que el ASR escribe con digitos. Ninguna leyo el bloque de estilo.

EDICION (clonada de la suya, medida sobre sus 17 creativos)
Subtitulos de 4 palabras abajo, Montserrat ExtraBold blanco con borde negro, capy 1400, con la
palabra que suena en AMARILLO. A diferencia del israeli de Alivio, el color NO rota por creativo:
es amarillo en los 17 de ellos.
SIN caja de hook y SIN chip de descuento: el 50 % solo se dice y se subtitula (como ellos).
Un solo insert: la tapa del libro sobre la mesada, anclada a donde la voz dice el nombre completo.
Cortes por familia: 2,4-3,2 s en los storytime (V1, V4), 2,1-2,7 en V2 y V3, 1,9-2,5 en V5 y V6.
Cama musical unica (nastelbom, la de ofertas de hogar) a -11 dB. Cero SFX.
Sin placa de cierre y sin boton: termina en el b-roll.

LA TAPA
Clonada del cuadro del segundo 28,6 de su creativo #1: lomo verde, marco fino, titulo serif en dos
lineas, "+200 recetas para organizar y preparar tus comidas", chapa redonda verde y pie "UN ESTILO
DE VIDA REAL". La hojita va DIBUJADA por codigo: el glifo tipografico sale como cuadrito.
La foto del circulo y el fondo salen de cuadros reales del pool, los dos verificados sin texto.

EL POOL: 207 BAJADOS, 30 ENTREGADOS — Y CUATRO RENDERS
Busquedas (11) y tags (3) apuntados a su vocabulario de planos: berenjenas rellenas al horno, papas
rellenas gratinadas, zucchini con queso, pollo al horno en bandeja, salmon con vegetales, meal prep
semanal, recetas sin harina y sin azucar, pimientos rellenos, tarta de verduras sin masa,
#recetassaludables, #cocinasaludable, #mealprep.
  207 bajados (1 fallo), ninguno truncado
  -> 112 con ventana limpia (filtro denso a 1 cuadro/s: texto, bandas negras, harina y azucar)
  -> 53 sin una sola cara en NINGUN tramo del clip entero
  -> 36 tras el pase a ojo (se cayo el perro comiendo del piso, pasta, pizza, pan de molde,
     tortillas de harina, masa liquida, plancha de waffles vacia, olla vacia, torta de arandanos
     y un plano negro ilegible)
  -> 32 tras el OCR a 1080 px, recortando cada ventana a su tramo limpio
  -> 30 tras mirar a ojo lo que el OCR habia dado por "ruido"

LO QUE DESTAPO CADA RENDER (por eso hubo cuatro)
1. OCR a 1080 px sobre el MP4: KIRKLAND y TAHARI ORGANICS / CRUSHED TOMATOES, una receta escrita en
   pantalla ("volvi a aniadir la carne", "de tomate natural") que se habia colado en V1 y V4, texto
   en turco, en frances ("enfournee a 180 degres") y en ingles ("15 minutes at 180C"), y dos marcas
   de agua de creador ("seguime para mas recetas faciles", "RECETAS - vilia avila").
   Se recortaron las ventanas en vez de tirar los clips: c08 de 40 a 16 s, c10 de 39 a 15, c23 de 20 a 5,5.
2. SIEMENS impreso en la hornalla. Lo tenia en la lista de "ruido del OCR" por el patron "siemen/temen".
3. Un tomacorriente doble en la pared (regla del 11/11): marca el pais justo en una oferta multipais.
4. Limpio.

CONTROL FINAL DEL RENDER
  Cero caras en los seis, a 2 cuadros por segundo.
  Racha maxima de cuadros casi identicos: 2 a 3 s = el largo normal de un plano. Sin el congelado del concat.
  Texto ajeno: nada. Todo lo que lee el OCR son sus propias lecturas erradas de nuestros subtitulos
  y de la tapa ("siertete" por SIENTETE, "hejor" por MEJOR, "practice" por PRACTICO).
  Duraciones: 80,7 / 68,1 / 69,2 / 64,9 / 80,9 / 71,7 s. Mediana del ganador: 68 s.

CORRECCION DE GUION DURANTE LA PRODUCCION
  V6 decia "terminas preparandolo primero que encuentras": el TTS pego "preparando lo". Se reescribio
  la linea a "y al final preparas lo primero que encuentras" y se regenero la voz.

ARCHIVOS NUEVOS EN OUTPUTS/scripts-vsl/
  edit_sr.py          el editor (edit_alivio.py con la caja de hook y el chip apagados desde el plan)
  gen_sr_plans.py     los planes de los 6, con el ancla que exige el NOMBRE COMPLETO del producto
  gfx_sr.py           la tapa dibujada y compuesta sobre un cuadro real, con la hojita por codigo

ENTREGA
  ~/Desktop/semana-resuelta/anuncios/                los 6 mp4 MASTER (75-92 MB, 8,5-9,5 Mbps)
  ~/Desktop/semana-resuelta/anuncios/buena-calidad/  los 6 a crf 21 (54-66 MB, 6-6,7 Mbps): identicos a ojo
  ~/Desktop/semana-resuelta/imagenes/                la tapa
  Drive: Ebook Dami / Semana Resuelta Antiinflamatoria (LATAM) -> SOLO los guiones

⛔ LOS VIDEOS NO SE SUBEN POR EL CONECTOR DE DRIVE
  Los subi comprimidos a ~5 MB para respetar el tope y Santiago los vio borrosos. Medido: el render
  esta a 9357 kbps y lo subido quedo en 381 kbps a 1080x1920. A 70-80 s, 5,5 MB son ~600 kbps.
  El tope es de 10 MB por llamada, TAMBIEN con referencia sha256 (no es solo el base64), y la subida
  por el navegador tiene el mismo tope. No hay ruta: los videos los sube Santiago desde el Finder.
  La carpeta `comprimidos/` se borro para que nadie la use por error.

PENDIENTE
  El NOMBRE: "Semana Resuelta" lo puse yo, a confirmar.
  Si esto va separado de Alivio en Cada Plato o se funden: misma promesa, mismo mercado.
  Landing propia y precio para LATAM. Los guiones se escribieron contra el ganador y su landing,
  no contra una pagina nuestra.
  Si se copia la APP por ingredientes, que es su diferencial mas nombrado (11 de 17 guiones).
  Se agoto la cuota diaria de tres modelos de TTS: si hay que regenerar una voz, es al dia siguiente.
