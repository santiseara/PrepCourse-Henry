"""Nervio Vago AR · tanda 1 (30/11/2026). Cuerpo fijo (B1-B10, la especialista a cámara) + 6 ganchos distintos.
Calcado del guion ganador de la competencia ("Este es tu nervio vago...", 4 de sus 10 ads con más impresiones),
apenas retocado y recortado a ~1 minuto."""

ACENTO = ("Rioplatense Spanish from Buenos Aires with voseo (say 'acá' never 'aquí', 'vos' never 'tú', 'podés' never 'puedes', "
          "'tocá' never 'toca') and natural Argentine porteña intonation, a native speaker from Buenos Aires")
ESTILO = "Realistic candid smartphone footage, natural skin texture, amateur vertical video look"

FOTO = ("Medium shot portrait, photorealistic, natural skin texture, candid realistic phone photo look, soft warm natural light, "
        "plain neutral background. No text, no logos, no watermark.")
CUADRO = ("Vertical 9:16 photorealistic still frame from a candid smartphone video, realistic Argentine home or office setting, "
          "warm natural light, natural skin texture. Keep the exact faces, hair, bodies and clothes of the people in the reference "
          "images (reference 1, 2 in order). No text, no subtitles, no letters, no logos, no watermark.")

DOC = ("An Argentine woman aged 46, nervous system specialist, shoulder-length straight light brown hair with soft highlights, "
       "warm brown eyes, light natural makeup, small gold hoop earrings, wearing a sage green fine-knit sweater, kind and confident face.")

PERSONAJES = {
    "doc": DOC,
    "noche": ("An Argentine woman aged 44, wavy dark brown hair loose and a bit messy, tired eyes with dark circles, no makeup, "
              "wearing a light grey cotton pajama t-shirt."),
    "consulta": ("An Argentine woman aged 49, short auburn bob haircut, tired face, wearing a navy blue blouse and a thin silver necklace."),
    "pileta": ("An Argentine woman aged 52, chestnut hair tied in a low ponytail, tired face, wearing a white bathrobe."),
}

ESCENAS = {
    # cuerpo: dos encuadres de la misma toma, para que dos tomas seguidas nunca arranquen de la misma foto
    "B": ("Medium close-up from the chest up of the woman (ref 1) sitting on a beige sofa in a bright Buenos Aires apartment living room "
          "with green plants and a wooden bookshelf softly out of focus behind her, looking straight into the camera at eye level, "
          "as if filmed by a phone on a tripod (the phone itself is NOT visible in the frame). Her hands rest relaxed in her lap, out of frame. ", ["doc"]),
    "K": ("Closer shot from the shoulders up of the same woman (ref 1) on the same beige sofa in the same bright living room with "
          "plants and bookshelf, camera slightly to her right, she looks straight into the camera, eye level, one hand resting "
          "on her chest.", ["doc"]),
    # ganchos
    "A": ("Close shot from the shoulders up of the woman (ref 1) in the same bright living room with plants, she gently touches the "
          "left side of her neck with two fingers, looking straight into the camera. The phone that films her is on a small tripod "
          "in front of her, eye level.", ["doc"]),
    "E": ("A calm specialist office with a bookshelf and plants. In the foreground on the left, a woman sits on a stool with her back to "
          "the camera, wearing a BLACK backless top that leaves her upper back and neck bare, dark hair in a high bun. A clearly visible "
          "thick dark blue marker line is drawn on her skin from the base of her skull down the side of her neck to the middle of her back, "
          "branching like a tree root. The specialist (ref 1) sits next to her on the right, her body and face turned TOWARD THE CAMERA, "
          "looking straight into the lens, pointing at the drawn line with her index finger. Medium shot, eye level. ", ["doc"]),
    "M": ("A bright specialist office with plants. The woman (ref 1) stands next to a life-size white anatomical skeleton model on a "
          "stand, her hand resting on its neck, looking into the camera. Medium shot from the waist up, phone on a tripod at eye "
          "level.", ["doc"]),
    "N": ("Night, 4 a.m., a dark bedroom lit only by a warm bedside lamp. The woman (ref 1) lies half sitting in bed against the "
          "pillows, awake, looking into the phone camera that is propped against the lamp on the bedside table. Close shot from the "
          "chest up, intimate, dim warm light.", ["noche"]),
    "C": ("A calm specialist office with a wooden desk, plants and a window. On the left the patient (ref 1) sits holding a stack of "
          "printed lab results in her hands; on the right, across the desk, the specialist (ref 2) listens attentively. Both seen "
          "from the side at the desk, medium shot, phone on a tripod at desk height, the two women clearly separated by the desk.",
          ["consulta", "doc"]),
    "P": ("Morning in a small white tiled bathroom. The woman (ref 1) stands in front of the sink with one hand on the back of her "
          "stiff neck and the other hand holding the edge of the sink, slightly dizzy, looking into the phone camera propped on "
          "the shelf by the mirror. Medium shot from the waist up, natural morning light.", ["pileta"]),
}

VOZ = {
    "D": ("F", "a 46-year-old Argentine woman with a warm, clear, confident medium-pitched voice, speaking with energy at normal volume, never whispering"),
    "N": ("F", "a 44-year-old Argentine woman with a tired but clear medium-low voice, speaking softly but clearly at normal volume, never whispering"),
    "C": ("F", "a 49-year-old Argentine woman with a slightly husky, frustrated medium voice"),
    "P": ("F", "a 52-year-old Argentine woman with a warm, slightly raspy voice"),
}

POS = {
    "B": {"D": "the woman on the sofa"},
    "A": {"D": "the woman touching her neck"},
    "E": {"D": "the specialist facing the camera on the right"},
    "M": {"D": "the woman next to the skeleton"},
    "N": {"N": "the woman in bed"},
    "C": {"C": "the patient on the left holding the papers", "D": "the specialist on the right across the desk"},
    "P": {"P": "the woman at the bathroom sink"},
}

W1 = "She waits one second before speaking. "   # regla 28/11: el habla nunca arranca en el segundo 0

TOMAS = [
    # --- GANCHOS ---------------------------------------------------------------------------------
    ("A1", "A", W1 + "She keeps two fingers on the side of her neck, then points at it, looking straight into the camera, serious and direct.",
     [("D", "serious, direct", "Este es tu nervio vago. Cuando el estrés de años te desborda, te apaga la energía.")]),
    ("A2", "prev", W1 + "She lowers her hand and leans slightly toward the camera, moving her hands as she explains.",
     [("D", "intense, empathetic", "No por un día. Te puede dejar trabada así durante años. Y nadie lo revisa.")]),
    ("E1", "E", W1 + "The specialist slowly traces the drawn line on the woman's back with her index finger, then looks into the camera. The seated woman does not move or speak.",
     [("D", "serious, revealing", "Este nervio de acá te está drenando la energía. Y ningún análisis te lo va a mostrar.")]),
    ("M1", "M", W1 + "She runs her finger down the skeleton's neck toward its chest, then looks into the camera.",
     [("D", "clear, explanatory", "Este es el nervio vago. Va del cerebro al corazón, a los pulmones y a la panza.")]),
    ("N1", "N", W1 + "She rubs her eyes, sighs and looks into the camera, exhausted, then glances at the dark window.",
     [("N", "exhausted, frustrated, low but clear", "Otra vez despierta a las cuatro de la mañana. Y no es insomnio. Es mi nervio vago.")]),
    ("C1", "C", W1 + "The patient lifts the lab results and drops them on the desk, frustrated. The specialist listens silently.",
     [("C", "frustrated, tired", "Me hice todos los análisis y todo me dio bien. ¿Entonces por qué estoy tan cansada?")]),
    ("C2", "prev", W1 + "The specialist leans forward over the desk and answers calmly, looking at the patient. The patient listens silently.",
     [("D", "calm, certain", "Porque te revisaron las piezas. Nadie revisó el nervio que las prende: tu nervio vago.")]),
    ("P1", "P", W1 + "She tries to turn her head and stops, wincing, holding the sink to steady herself, then looks into the camera.",
     [("P", "tired, annoyed", "Cuello duro, mareo frente a la pileta y dolor de cabeza. No es el cuello. Es tu nervio vago.")]),

    # --- CUERPO FIJO (la especialista a cámara) ----------------------------------------------------
    ("B1", "B", W1 + "She counts on her fingers as she lists, then opens her hands, looking into the camera.",
     [("D", "empathetic, lively", "Fuiste a tres, cuatro, cinco médicos. Te miran la tiroides, el hierro, el cortisol, y todo da bien.")]),
    ("B2", "prev", W1 + "She tilts her head and opens her palms, asking the question with empathy.",
     [("D", "empathetic, questioning", "¿Y entonces por qué no podés hacer la cena sin tener que acostarte después?")]),
    ("B3", "K", W1 + "She taps two fingers into her open palm as she explains, looking into the camera.",
     [("D", "clear, convinced", "Porque te revisan las piezas. No el sistema que les dice a esas piezas si pueden funcionar.")]),
    ("B4", "prev", W1 + "She flicks an imaginary switch down with her hand, looking into the camera.",
     [("D", "revealing, lively", "Ese es tu nervio vago. Es como la térmica de tu casa. Y la tuya saltó.")]),
    ("B5", "B", W1 + "She lists on her fingers, then shakes her head slightly.",
     [("D", "empathetic", "Por un virus, un divorcio, años con el tanque vacío. Y nunca se volvió a subir.")]),
    ("B6", "prev", W1 + "She closes her hands into fists near her chest, then opens them, explaining.",
     [("D", "serious, explanatory", "Así que tu cuerpo quedó trabado en modo emergencia. Y en emergencia no produce energía: la guarda.")]),
    ("B7", "K", W1 + "She shakes her head and waves one hand as if discarding each thing she lists.",
     [("D", "firm, a bit annoyed", "Por eso no salís con suplementos, ni durmiendo más, ni a fuerza de voluntad.")]),
    ("B8", "prev", W1 + "She touches her chest and her throat lightly as she explains, smiling a little.",
     [("D", "warm, hopeful", "Tu nervio vago no entiende palabras. Entiende señales del cuerpo, cinco a quince minutos por día, en casa.")]),
    ("B9", "B", W1 + "She points down toward the bottom of the screen with her index finger, smiling, inviting.",
     [("D", "warm, inviting, energetic", "Tocá abajo y completá el test de un minuto. Ves tu nivel de alerta y te armamos tu plan.")]),
    ("B10", "prev", W1 + "She places a hand on her chest and smiles warmly at the camera.",
     [("D", "warm, reassuring", "Tu cuerpo no está roto. Solo necesita una señal que todavía no recibió.")]),
]

PLACAS = {}
CTA = ("Tocá en", "Más información")

# Videos de la tanda: gancho + cuerpo
VIDEOS = {
    1: ("Este es tu nervio vago", ["A1", "A2"] + [f"B{i}" for i in range(1, 11)]),
    2: ("La espalda", ["E1"] + [f"B{i}" for i in range(1, 11)]),
    3: ("El esqueleto", ["M1"] + [f"B{i}" for i in range(1, 11)]),
    4: ("Las cuatro de la mañana", ["N1"] + [f"B{i}" for i in range(1, 11)]),
    5: ("Todo me dio bien", ["C1", "C2"] + [f"B{i}" for i in range(4, 11)]),
    6: ("La pileta", ["P1"] + [f"B{i}" for i in range(1, 11)]),
}

# =====================================================================================================
# TANDA 1 · CUERPOS NUEVOS (01/12/2026): el video 2 y el 6 llevan su propio cuerpo, calcado de otros dos
# guiones ganadores de la competencia (su ad 01 «el sábado tranquilo» y su ad 08 «la neuróloga: dejá de estirar»).
# =====================================================================================================
ESTILO = ("Realistic candid smartphone footage, natural skin texture, amateur vertical video look. "
          "Absolutely no captions, no subtitles, no on-screen text, no letters or words anywhere in the image")

PERSONAJES["oficina"] = "(cuadro de la escena E, se usa solo como referencia de lugar)"
PERSONAJES["living"] = "(cuadro de la escena S, referencia de lugar)"
PERSONAJES["banio"] = "(cuadro de la escena P, se usa solo como referencia de lugar)"

ESCENAS.update({
    # cuerpo O · la especialista sola en la oficina de la espalda (video 2)
    "O": ("The specialist (ref 1) sits alone at a wooden desk in EXACTLY the same office as reference 2 (same bookshelf with "
          "colored binders, same plants, same window light), facing the camera, medium shot from the waist up, eye level, "
          "both hands resting on the desk. Nobody else in the room.", ["doc", "oficina"]),
    "U": ("Closer shot from the chest up of the specialist (ref 1) in EXACTLY the same office as reference 2, camera slightly to her "
          "left, bookshelf with binders and plants softly out of focus behind her, she looks straight into the camera, eye level. "
          "Nobody else in the room.", ["doc", "oficina"]),
    # cuerpo Q · la mujer de la pileta cuenta su historia (video 6)
    "R": ("Closer shot from the chest up of the woman in the white bathrobe (ref 1) in EXACTLY the same small white tiled bathroom "
          "as reference 2, standing by the sink, one hand rubbing the side of her stiff neck, looking straight into the phone "
          "camera at eye level, morning light.", ["pileta", "banio"]),
    "S": ("The same woman (ref 1), now dressed in a soft grey sweatshirt with her chestnut hair in the same low ponytail, sits "
          "comfortably on a beige sofa in a bright, modest Buenos Aires living room with a plant and a lamp, looking straight "
          "into the phone camera at eye level, relaxed and rested, medium shot from the waist up, morning light from a window.",
          ["pileta"]),
    "T": ("Closer shot from the chest up of the same woman (ref 1) in the soft grey sweatshirt with the low ponytail on the "
          "beige sofa in EXACTLY the same living room as reference 2 (same sofa, plant, lamp and window), camera slightly to her right, "
          "smiling softly, looking straight into the camera, eye level.", ["pileta", "living"]),
})

POS.update({
    "O": {"D": "the woman at the desk"},
    "Q": {"P": "the woman speaking to the camera"},
})

VIVA = "She speaks at normal conversational volume, with energy and a full chest voice, never whispering. "

TOMAS += [
    # --- CUERPO O · el sábado tranquilo (video 2, después de E1) ------------------------------------------
    ("O1", "O", W1 + VIVA + "She leans forward over the desk and raises her eyebrows, as if revealing something surprising.",
     [("D", "surprised, lively", "Por eso un sábado tranquilo te destruye más que un martes caótico en el laburo.")]),
    ("O2", "prev", W1 + VIVA + "She taps the desk with her fingers as she explains, looking into the camera.",
     [("D", "explanatory, lively", "Tu cuerpo todavía junta energía para una crisis. Pero no para doblar la ropa.")]),
    ("O3", "U", W1 + VIVA + "She counts on her fingers as she lists, with an empathetic expression.",
     [("D", "empathetic", "Ni para tenerles paciencia a tus hijos, ni para cocinar sin sentarte a la mitad.")]),
    ("O4", "prev", W1 + VIVA + "She lowers both hands slowly, showing something that switches off.",
     [("D", "serious", "Y cada vez que las cosas se calman, tu cuerpo se apaga.")]),
    ("O5", "O", W1 + VIVA + "She opens her hands toward the camera and nods, explaining clearly.",
     [("D", "clear, convinced", "Porque para un cuerpo trabado, la calma significa que la crisis pasó. Y toca desplomarse.")]),
    ("O6", "prev", W1 + VIVA + "She shakes her head and waves one hand, discarding each thing she lists.",
     [("D", "firm", "De esto no salís con suplementos, ni durmiendo más, ni remándola.")]),
    ("O7", "U", W1 + VIVA + "She touches her chest and then her throat lightly as she explains, warm and hopeful.",
     [("D", "warm, hopeful", "Pero podés mandarle señales concretas del cuerpo, que le hablan directo al nervio vago.")]),
    ("O8", "prev", W1 + VIVA + "She shakes her head on the first words and then nods, smiling.",
     [("D", "warm, convinced", "No palabras. No fuerza de voluntad. Señales que tu cuerpo reconoce como seguras.")]),
    ("O9", "O", W1 + VIVA + "She points down toward the bottom of the screen with her index finger, smiling, inviting.",
     [("D", "warm, inviting, energetic", "Tocá abajo y completá el test cortito. Te muestra por qué descansar te venía empeorando.")]),
    ("O10", "prev", W1 + VIVA + "She places a hand on her chest and smiles warmly at the camera.",
     [("D", "warm, reassuring", "Así miles de mujeres recuperaron su energía, sin sumar nada más a su lista.")]),

    # --- CUERPO Q · la neuróloga: dejá de estirar (video 6, después de P1) -----------------------------------
    ("Q1", "R", W1 + VIVA + "She rubs her stiff neck and tries to turn her head, wincing, then looks back into the camera.",
     [("P", "tired, frustrated", "Cinco años me desperté así: mareada y sin poder girar el cuello.")]),
    ("Q2", "prev", W1 + VIVA + "She counts on her fingers as she lists, rolling her eyes, annoyed.",
     [("P", "annoyed, ironic", "Kinesiólogo cada quince días, almohada nueva, magnesio. Me duraba dos días y volvía todo.")]),
    ("Q3", "P", W1 + VIVA + "She lets go of the sink, raises her index finger and looks into the camera, revealing something important.",
     [("P", "revealing, serious", "Hasta que una neuróloga me dijo: dejá de estirar. Tu nervio vago está trabado.")]),
    ("Q4", "prev", W1 + VIVA + "She mimes stretching her neck and then stops, shaking her head.",
     [("P", "convinced", "Y cada vez que estirás, lo apretás más. Por eso nada te dura.")]),
    ("Q5", "S", W1 + VIVA + "She sits up on the sofa and holds up seven fingers, then rests her hands on her knees, smiling.",
     [("P", "hopeful, lively", "Me hizo empezar un reseteo del nervio vago. Siete minutos por día, sentada en el sillón.")]),
    ("Q6", "prev", W1 + VIVA + "She touches the side of her neck gently and her face lights up with surprise.",
     [("P", "surprised, happy", "Día uno: se me soltó algo en el cuello que ningún masaje había tocado.")]),
    ("Q7", "T", W1 + VIVA + "She nods and smiles, relieved, touching her forehead lightly.",
     [("P", "relieved, happy", "Día ocho: el mareo empezó a aflojar y los dolores de cabeza, a irse.")]),
    ("Q8", "prev", W1 + VIVA + "She turns her head easily to the left and to the right, then looks into the camera beaming.",
     [("P", "joyful", "Día veintiocho: me levanté sin mareo y giré la cabeza como nueva.")]),
    ("Q9", "S", W1 + VIVA + "She laughs a little and spreads her arms along the back of the sofa, proud.",
     [("P", "proud, lively", "Lo que no me dio ningún masaje carísimo, lo hice yo sola en el sillón.")]),
    ("Q10", "prev", W1 + VIVA + "She points down toward the bottom of the screen with her index finger, smiling, inviting.",
     [("P", "warm, inviting", "Si te pasa lo mismo, tocá abajo y completá el test. Son siete minutos por día.")]),
]

VIDEOS[2] = ("La espalda", ["E1"] + [f"O{i}" for i in range(1, 11)])
VIDEOS[6] = ("La pileta", ["P1"] + [f"Q{i}" for i in range(1, 11)])
