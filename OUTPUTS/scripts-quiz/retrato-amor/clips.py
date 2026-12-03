import sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.expanduser('~/.claude/skills/mini-novela/scripts'))
import comun as C
R='/private/tmp/claude-501/s/221717872305/scratchpad/retrato/'
K={k:R+f'kf2/{k}.png' for k in 'ABC'}
BASE=("Overhead first-person POV shot of an older fair-skinned woman's hands with dark burgundy nails, gold rings and plum-purple sleeves, "
 "on a dark red velvet table with a laptop, a tarot deck, candles and incense. Locked-off static camera, no camera movement, same framing for the whole shot. "
 "The laptop screen stays black. Candle flames flicker gently and incense smoke rises. Slow, calm, natural hand movement, realistic. "
 "No face, no other people, no new objects, no text, no subtitles, no watermark. Ambient room sound only, no speech, no music. ")
J={
 'desenho_ini':(['A','B'],"Her right hand takes the pencil and the blank sheet of paper and slides them smoothly to the right until they leave the frame, her right arm following out of frame to the right. Her left hand stays resting on the velvet."),
 'desenho_loop':(['B','B'],"Her left hand rests on the velvet with tiny natural finger movements. Her right arm is out of frame to the right, drawing on paper off-camera: only a slight rhythmic movement of the purple sleeve edge at the bottom right."),
 'desenho_volta':(['B','C'],"Her right hand comes back into frame from the right carrying the sheet of paper with a soft blurred pencil portrait of a man's face, places it gently on the table next to the pencil, and rests her right hand on the velvet."),
 'fala_a':(['A','A'],"She is talking warmly off-camera: her right hand lifts a little, turns palm up in a soft explaining gesture, then returns to rest exactly where it started. Left hand stays still."),
 'fala_b':(['A','A'],"She is talking warmly off-camera: both hands lift slightly with fingers spread in an expressive gesture, the right hand taps the table gently, then both return to rest exactly where they started."),
 'fala_c':(['A','A'],"She is talking warmly off-camera: both hands open palms up toward the camera in an offering gesture, hold for a moment, then return to rest exactly where they started."),
}
os.makedirs(R+'v2',exist_ok=True)
def go(n):
    out=R+f'v2/{n}.mp4'
    if os.path.exists(out): return
    fr,acc=J[n]
    C.video({"model":"veo3.1-fast","prompt":BASE+acc,"duration":8,"aspect_ratio":"9:16","image_urls":[C.subir(K[f]) for f in fr],"generation_type":"frame"}, out, R+'costos.jsonl')
with ThreadPoolExecutor(6) as ex:
    for f in [ex.submit(go,n) for n in (sys.argv[1:] or J)]:
        try: f.result()
        except BaseException as e: print('FALLO',str(e)[:300],flush=True)
