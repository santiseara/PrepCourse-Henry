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
