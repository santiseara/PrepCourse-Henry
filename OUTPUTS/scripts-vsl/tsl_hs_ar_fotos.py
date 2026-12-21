# Indicaciones para las fotos de los «incluidos» de los TSL post-compra AR (molde Hígado Sano).
# Se generan con Nano Banana en AI Studio (navegador), pasando la tapa del producto como referencia.
# Clave: (tienda, upsell, nº de incluido) -> (tapa de referencia, escena)

BASE = ("Photorealistic premium product photograph, landscape 3:2 format. {escena} "
        "Use the attached image ONLY as the style reference for the cover design: same color palette, same typography style, "
        "same kind of artwork. {tapa} "
        "All text in Spanish, spelled exactly as written, with its accents. No other words anywhere in the image. "
        "Moody warm candlelight, dark background, shallow depth of field, editorial luxury look, sharp focus on the product. "
        "No faces visible.")

def tapa(serie, titulo, motivo):
    return (f"The book cover shows, in small elegant capitals at the top, the series name \"{serie}\", "
            f"and as the big main title \"{titulo}\", with a {motivo} illustration below the title.")

LIBRO = "A single hardcover book stands upright on a dark table, slightly angled, with {props} around it."
REGALO = ("A luxurious gift box wrapped with a satin ribbon and a small tag that reads \"Regalo sorpresa\", next to a stack of "
          "matching hardcover books from the same collection and a smartphone showing the same cover, on a dark table with {props}.")

VP_PROPS = "a lit candle, an old brass lantern, a small amethyst crystal and a pendulum"
RA_PROPS = "lit candles, rose petals, a rose quartz crystal and a few tarot cards"

F = {
 # ---------- Vidas Pasadas AR ----------
 ('vp', 1, 1): ('vp_elias', "A hardcover book, a tablet and a smartphone arranged together on a dark wooden table with " + VP_PROPS + ". "
                "The tablet screen shows a timeline with four glowing milestones labeled \"7\", \"30\", \"60\" and \"90\".",
                tapa("ELÍAS, TODOS LOS DÍAS", "El mapa de los 90 días", "glowing path with four lights")),
 ('vp', 1, 2): ('vp_elias', LIBRO.format(props=VP_PROPS + ", an open notebook and a fountain pen"),
                tapa("ELÍAS, TODOS LOS DÍAS", "Tu registro de señales", "open journal with a feather")),
 ('vp', 1, 3): ('vp_elias', LIBRO.format(props=VP_PROPS), tapa("ELÍAS, TODOS LOS DÍAS", "Señales verdaderas y señales falsas", "balance scale")),
 ('vp', 1, 4): ('vp_elias', LIBRO.format(props=VP_PROPS), tapa("ELÍAS, TODOS LOS DÍAS", "Los vínculos que responden", "two interlaced golden threads")),
 ('vp', 1, 5): ('vp_elias', LIBRO.format(props=VP_PROPS), tapa("ELÍAS, TODOS LOS DÍAS", "El umbral de decisión", "glowing doorway")),
 ('vp', 1, 6): ('vp_elias', REGALO.format(props=VP_PROPS), "The books show the series name \"ELÍAS, TODOS LOS DÍAS\" on their covers."),

 ('vp', 2, 1): ('vp_salim', "A hardcover book and a tablet on a rustic kitchen table with a bowl of coarse salt, a bottle of vinegar, "
                "dried oregano and a lit candle. The tablet screen shows a grid of 21 numbered days.",
                tapa("EL CUADERNO DE DON SALIM", "Los 21 trabajos, uno por día", "compass rose")),
 ('vp', 2, 2): ('vp_salim', LIBRO.format(props="a lit candle, a bowl of coarse salt and an old brass key"),
                tapa("EL CUADERNO DE DON SALIM", "Su día y su lugar de la casa", "house floor plan")),
 ('vp', 2, 3): ('vp_salim', LIBRO.format(props="a lit candle, dried herbs and a small brass bell"),
                tapa("EL CUADERNO DE DON SALIM", "La señal de que agarró", "single flame")),
 ('vp', 2, 4): ('vp_salim', LIBRO.format(props="a lit candle, a mortar with herbs and a glass jar of salt"),
                tapa("EL CUADERNO DE DON SALIM", "El mantenimiento semanal", "seven-point circle")),
 ('vp', 2, 5): ('vp_salim', LIBRO.format(props="a lit candle, a bowl of coarse salt and an iron key"),
                tapa("EL CUADERNO DE DON SALIM", "Cuando algo se vuelve a abrir", "closed padlock")),
 ('vp', 2, 6): ('vp_salim', REGALO.format(props="coarse salt, dried herbs and a lit candle"),
                "The books show the series name \"EL CUADERNO DE DON SALIM\" on their covers."),

 ('vp', 3, 1): ('vp_cuenta', "A hardcover book, a tablet and a smartphone on a dark wooden table with " + VP_PROPS + ". "
                "The tablet screen shows a golden family tree diagram.",
                tapa("LA CUENTA DE LOS TUYOS", "El trabajo de 24 horas", "golden hourglass")),
 ('vp', 3, 2): ('vp_cuenta', LIBRO.format(props=VP_PROPS), tapa("LA CUENTA DE LOS TUYOS", "Cómo saber quién la carga", "golden tree with one glowing branch")),
 ('vp', 3, 3): ('vp_cuenta', LIBRO.format(props=VP_PROPS + " and three antique keys"), tapa("LA CUENTA DE LOS TUYOS", "Las tres llaves", "three antique keys")),
 ('vp', 3, 4): ('vp_cuenta', LIBRO.format(props=VP_PROPS), tapa("LA CUENTA DE LOS TUYOS", "Cuando el otro no cree", "two hands almost touching")),
 ('vp', 3, 5): ('vp_cuenta', REGALO.format(props=VP_PROPS), "The books show the series name \"LA CUENTA DE LOS TUYOS\" on their covers."),

 ('vp', 4, 1): ('vp_corte', "A hardcover book and a tablet on a dark wooden table with " + VP_PROPS + ". "
                "The tablet screen shows a golden genealogy map with several generations.",
                tapa("EL CORTE DE LINAJE", "El mapa de descenso", "tree with deep golden roots")),
 ('vp', 4, 2): ('vp_corte', LIBRO.format(props=VP_PROPS), tapa("EL CORTE DE LINAJE", "Cómo se les nota hoy", "eye inside a circle")),
 ('vp', 4, 3): ('vp_corte', LIBRO.format(props=VP_PROPS), tapa("EL CORTE DE LINAJE", "Hijos y nietos", "small young tree growing from roots")),
 ('vp', 4, 4): ('vp_corte', LIBRO.format(props=VP_PROPS + " and a pair of golden scissors"), tapa("EL CORTE DE LINAJE", "La declaración de cierre", "golden thread being cut")),
 ('vp', 4, 5): ('vp_corte', REGALO.format(props=VP_PROPS), "The books show the series name \"EL CORTE DE LINAJE\" on their covers."),

 # ---------- Retrato del Amor AR ----------
 ('ra', 1, 1): ('ra_asistente', "A woman's hands (no face) holding a smartphone showing a chat conversation with a contact named \"Marta\" "
                "and a tarot card picture in the chat; on the table behind, a hardcover book and a tablet, with " + RA_PROPS + ".",
                tapa("EL ASISTENTE PERSONAL DE MARTA", "El asistente, para siempre", "crystal ball with a heart")),
 ('ra', 1, 2): ('ra_asistente', LIBRO.format(props=RA_PROPS), tapa("EL ASISTENTE PERSONAL DE MARTA", "Las 40 preguntas de Marta", "question mark made of stars")),
 ('ra', 1, 3): ('ra_asistente', "A hardcover book standing behind a tarot spread of five cards laid out in a cross on a velvet cloth, with " + RA_PROPS + ".",
                tapa("EL ASISTENTE PERSONAL DE MARTA", "Mi tirada del encuentro", "two tarot cards crossing")),
 ('ra', 1, 4): ('ra_asistente', "A hardcover book next to a smartphone lying on the table showing a message chat screen, with " + RA_PROPS + ".",
                tapa("EL ASISTENTE PERSONAL DE MARTA", "Mensajes y silencios", "envelope with a heart seal")),
 ('ra', 1, 5): ('ra_asistente', "A hardcover book next to a laptop whose screen shows a simple chat assistant window, with " + RA_PROPS + ".",
                tapa("EL ASISTENTE PERSONAL DE MARTA", "Activalo en dos minutos", "small clock")),
 ('ra', 1, 6): ('ra_asistente', REGALO.format(props=RA_PROPS), "The books show the series name \"EL ASISTENTE PERSONAL DE MARTA\" on their covers."),

 ('ra', 2, 1): ('ra_ritual', LIBRO.format(props="a bowl of rose petals and coarse salt, a white towel, lit candles and a glass of champagne"),
                tapa("RITUAL DE AÑO NUEVO PARA EL AMOR", "La limpieza del 30", "bath bowl with rose petals")),
 ('ra', 2, 2): ('ra_ritual', LIBRO.format(props="twelve grapes, a red candle, a folded paper note, champagne glasses and golden confetti"),
                tapa("RITUAL DE AÑO NUEVO PARA EL AMOR", "El ritual de la medianoche", "clock at midnight")),
 ('ra', 2, 3): ('ra_ritual', LIBRO.format(props="a handwritten letter sealed with red wax, a feather pen and lit candles"),
                tapa("RITUAL DE AÑO NUEVO PARA EL AMOR", "La carta al universo", "sealed envelope under stars")),
 ('ra', 2, 4): ('ra_ritual', "A hardcover book and a tablet on a dark table with lit candles, rose petals and champagne. "
                "The tablet screen shows a 2027 calendar with twelve new moon symbols.",
                tapa("RITUAL DE AÑO NUEVO PARA EL AMOR", "Las 12 lunas nuevas de 2027", "circle of twelve moon phases")),
 ('ra', 2, 5): ('ra_ritual', REGALO.format(props="lit candles, rose petals and champagne glasses"),
                "The books show the series name \"RITUAL DE AÑO NUEVO PARA EL AMOR\" on their covers."),

 ('ra', 3, 1): ('ra_senales', "A hardcover book, a tablet and a smartphone on a dark table with " + RA_PROPS + ". "
                "The tablet screen shows seven glowing numbered symbols.",
                tapa("LAS 7 SEÑALES DE TU LLAMA GEMELA", "Las 7 señales", "two flames joining")),
 ('ra', 3, 2): ('ra_senales', LIBRO.format(props=RA_PROPS), tapa("LAS 7 SEÑALES DE TU LLAMA GEMELA", "Las primeras semanas", "crescent moon and a heart")),
 ('ra', 3, 3): ('ra_senales', "A hardcover book next to a smartphone showing a quiz screen with checkboxes, with " + RA_PROPS + ".",
                tapa("LAS 7 SEÑALES DE TU LLAMA GEMELA", "El test", "heart with a question mark")),
 ('ra', 3, 4): ('ra_senales', REGALO.format(props=RA_PROPS), "The books show the series name \"LAS 7 SEÑALES DE TU LLAMA GEMELA\" on their covers."),

 ('ra', 4, 1): ('ra_corte', "A hardcover book and a tablet on a dark table with " + RA_PROPS + ". "
                "The tablet screen shows a feminine family tree with women's silhouettes across generations.",
                tapa("EL CORTE DE LINAJE", "Lo que bajó hasta vos", "tree with golden roots")),
 ('ra', 4, 2): ('ra_corte', LIBRO.format(props=RA_PROPS), tapa("EL CORTE DE LINAJE", "Cómo se te nota hoy", "woman's silhouette with a glowing heart")),
 ('ra', 4, 3): ('ra_corte', LIBRO.format(props=RA_PROPS + " and a pair of small golden scissors"), tapa("EL CORTE DE LINAJE", "El punto exacto del corte", "red thread with a golden cut")),
 ('ra', 4, 4): ('ra_corte', LIBRO.format(props="a white candle, a spool of red thread, a folded letter and rose petals"),
                tapa("EL CORTE DE LINAJE", "El ritual para hacer en casa", "candle with a red thread")),
 ('ra', 4, 5): ('ra_corte', REGALO.format(props=RA_PROPS + " and a handwritten letter"), "The books show the series name \"EL CORTE DE LINAJE\" on their covers."),
}

def prompt(k):
    ref, escena, t = F[k]
    return ref, BASE.format(escena=escena, tapa=t)

if __name__ == '__main__':
    import json, sys
    out = {'%s_UP%d_%d' % k: dict(zip(('ref', 'prompt'), prompt(k))) for k in F}
    json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
    print(len(out))
