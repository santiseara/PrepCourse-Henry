# Jardín Sano · tanda de 6 anuncios (2 de diciembre de 2026)

Formato clonado de PlantApp (ver `WIKI/plantapp.md`): mismo esqueleto de 7 bloques,
guiones propios, animación de la app hecha con código.

| # | Archivo | Dur. | Gancho | Planta | Problema | Tratamiento |
|---|---|---|---|---|---|---|
| v2 | jardin-sano-v2-no-la-tires.mp4 | 43,1 s | «¡No la tires! Esa orquídea está viva» | Orquídea | Falta de nutrientes | Cáscara de huevo molida |
| v3 | jardin-sano-v3-el-remedio-de-internet.mp4 | 43,9 s | «¿Qué le estás echando? Flor, ¿eso es leche?» | Lirio de la paz | Exceso de riego | Canela en polvo |
| v4 | jardin-sano-v4-le-hablaba-a-la-planta.mp4 | 46,1 s | «Romi… ¿le estás hablando a la planta?» | Lengua de suegra | Quemaduras solares | Mover a luz indirecta |
| v5 | jardin-sano-v5-los-puntos-blancos.mp4 | 51,2 s | «Mamá, ¿qué son estos puntos blancos?» | Ficus | Cochinilla algodonosa | Agua con jabón neutro |
| v6 | jardin-sano-v6-la-compre-el-lunes.mp4 | 48,3 s | «La compré el lunes. Siete días, Meli» | Helecho | Falta de humedad | Rociar con agua de arroz |
| v7 | jardin-sano-v7-las-mosquitas.mp4 | 47,2 s | «¿De dónde salen estas mosquitas?» | Potus | Mosquita del sustrato | Trampa de vinagre |

Seis ganchos distintos, seis plantas distintas, seis diagnósticos distintos: ninguno repite nada.

## Esqueleto (igual en los seis)

1. **Gancho** — una mujer descubre a la otra con la planta enferma (toma Veo, 1 sola voz)
2. **Creencia equivocada** — lo que venía haciendo mal (toma Veo)
3. **«Dejá de adivinar»** — saca el teléfono y apunta a la planta (toma Veo)
4. **[APP]** — escáner + ANALIZANDO + ficha de diagnóstico · **hecho con código, US$ 0**
5. **La cura casera** — el tratamiento, con cara de «¿eso nomás?» (toma Veo)
6. **Salto de tiempo** — placa «¡X DÍAS DESPUÉS!» y la planta sana **en el mismo encuadre** (toma Veo)
7. **[MÓDULO + CTA]** — 4 escaneos de otras plantas + placa «Descárgala gratis» · **código, US$ 0**

## Ficha técnica

- 1080×1920, 30 fps, AAC 48 kHz, audio normalizado a −14 LUFS (sale entre −14,5 y −15,0)
- Subtítulos quemados: Montserrat ExtraBold 94, 2-5 palabras por tarjeta, una palabra en color
- Sin efectos de sonido. Música de fondo a 0,075 con ducking bajo la voz
- Las palabras de los subtítulos salen **del guion**, los tiempos de Whisper (alineación forzada)

## Qué se verificó, uno por uno

- Transcripción de cada toma contra el guion (Whisper medium) → **las 30 tomas dicen el guion exacto**
- Recorte de cada toma por la primera y la última palabra del guion: el relleno que el modelo
  agrega al final queda fuera del corte
- Cero tarjetas de subtítulo pisadas en los seis (`build/subs.json`)
- Cero cuadros negros, resolución y fps correctos en los seis
- Contactos de cada anuncio revisados cuadro por cuadro: mismo lugar, mismas dos actrices,
  nadie aparece a mitad de video, una sola persona habla por toma

## Lo que falta decidir

- **El precio.** Los US$ 19,99 de la ficha original eran de cuando la oferta era un ebook.
