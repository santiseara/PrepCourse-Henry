import sys, os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mini-novela/scripts'))
import comun as C
R='/private/tmp/claude-501/s/221717872305/scratchpad/retrato/'
AV=R+'avatar.jpg'
MANOS=("the hands of the woman in the last reference image: an older fair-skinned white woman in her sixties, "
 "light skin with natural wrinkles, soft age spots and visible veins, dark burgundy red nail polish, "
 "a large oval dark garnet-brown stone ring in gold on the ring finger of her RIGHT hand, a wide engraved gold cuff bracelet on her RIGHT wrist, "
 "thin gold rings, and plum-purple tunic sleeves with gold embroidered trim at the cuffs")
KEEP=("Keep EXACTLY the same hand positions, finger poses, camera angle and framing as image 1, and keep everything else identical: "
 "the laptop in the same place and size, the dark red velvet tablecloth, the tarot deck, the paper and pencil, candles, flowers, incense and lighting. "
 "Photorealistic, warm candle light, same color grade as image 1. No text, no watermark.")
J={
 'A':("Edit image 1. Replace ONLY the hands, wrists and sleeves with "+MANOS+". "+KEEP, [R+'kf/fala_a_first.png', AV]),
 'B':("Edit image 1. Replace ONLY the visible hand, wrist and sleeves with the same hands, jewelry and plum-purple sleeves as in image 2 ("+MANOS.replace('the hands of the woman in the last reference image: ','')+"). The right arm stays out of frame exactly like in image 1, only its purple sleeve edge visible at the bottom right corner. "+KEEP, [R+'kf/desenho_loop_first.png', R+'kf2/A.png']),
 'C':("Edit image 1. Replace ONLY the hands, wrists and sleeves with the same hands, jewelry and plum-purple sleeves as in image 2. Keep the blurred pencil portrait sketch on the paper exactly as in image 1. "+KEEP, [R+'kf/desenho_volta_last.png', R+'kf2/A.png']),
}
os.makedirs(R+'kf2',exist_ok=True)
for k in sys.argv[1:]:
    p,refs=J[k]
    C.imagen({"model":"gemini-nano-banana-2.1-ext","prompt":p,"image_urls":[C.subir(r) for r in refs],"resolution":"2K","size":"9:16"}, R+f'kf2/{k}.png', R+'costos.jsonl')
