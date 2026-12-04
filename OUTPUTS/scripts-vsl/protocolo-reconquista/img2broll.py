# -*- coding: utf-8 -*-
"""Convierte las imagenes del quiz en clips de B-roll de 4,5 s a 1080x1920 con zoom lento.
Los cuadros se arman con Pillow y se le pasan a ffmpeg por stdin: zoompan tarda MINUTOS
por clip cuando la imagen de entrada es grande (medido el 3/12: 7 min y sin terminar)."""
import os, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter

S = '/private/tmp/claude-501/s/597717648990/scratchpad/reconquista'
D = os.path.expanduser('~/Desktop/protocolo-de-la-reconquista/vsl/broll')
os.makedirs(D, exist_ok=True)
W, H, FPS, SEG = 1080, 1920, 30, 4.5
N = int(FPS * SEG)
Z = 1.13

MAP = {
  'chat1': ('nuevas/dep1.png', 1), 'chat2': ('nuevas/dep2.png', 0), 'chat3': ('nuevas/dep3.png', 1),
  'chat4': ('nuevas/dep4.png', 0), 'chat5': ('nuevas/dep5.png', 1), 'chat6': ('nuevas/dep6.png', 0),
  'chat7': ('nuevas/dep6-pv.png', 1), 'chat8': ('nuevas/dep7-pv.png', 0),
  'chat9': ('nuevas/dep8-pv.png', 1), 'chat10': ('nuevas/dep9-pv.png', 0),
  'pareja1': ('img/dep1-pv.webp', 1), 'pareja2': ('img/dep2-pv.webp', 0),
  'pareja3': ('img/dep3-pv.webp', 1), 'pareja4': ('img/dep4-pv.webp', 0),
  'pareja5': ('img/dep5-pv.webp', 1),
  'miedo': ('img/miedo-v2.webp', 1), 'soledad': ('img/soledad-v2.webp', 0),
  'culpa': ('img/DPlPw-2.webp', 1),
  'bono1': ('img/BONO_1_-_PR.webp', 0), 'bono2': ('img/BONO_2_-_PR.webp', 1),
  'bono3': ('img/BONO_3_-_PR.webp', 0), 'bono4': ('img/BONO_4_-_PR.webp', 1),
  'bono5': ('img/BONO_5_-_PR.webp', 0), 'bono6': ('nuevas/BONO_6.png', 1),
  'regalo': ('img/REGALO_SORPRESA_-_PR.webp', 0),
  'app': ('img/mockup.webp', 1), 'panel': ('img/etapa1-h.webp', 0),
  'garantia': ('img/garantia.webp', 1),
  'et1': ('img/etapa6-img1.webp', 0), 'et2': ('img/etapa6-img2.webp', 1), 'et3': ('img/etapa6-img3.webp', 0),
}


def base_de(src):
    im = Image.open(src).convert('RGB')
    BW, BH = int(W * Z), int(H * Z)
    if im.width / im.height > 0.72:        # no es vertical: fondo desenfocado + imagen entera
        r = max(BW / im.width, BH / im.height) * 1.25
        bg = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        bg = bg.crop(((bg.width - BW) // 2, (bg.height - BH) // 2,
                      (bg.width - BW) // 2 + BW, (bg.height - BH) // 2 + BH))
        bg = bg.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.55))
        rr = min((BW - 80) / im.width, (BH - 480) / im.height)
        fg = im.resize((int(im.width * rr), int(im.height * rr)), Image.LANCZOS)
        bg.paste(fg, ((BW - fg.width) // 2, (BH - fg.height) // 2))
        return bg
    r = max(BW / im.width, BH / im.height)
    big = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    return big.crop(((big.width - BW) // 2, (big.height - BH) // 2,
                     (big.width - BW) // 2 + BW, (big.height - BH) // 2 + BH))


def hacer(kv):
    k, (rel, zin) = kv
    src = os.path.join(S, rel)
    if not os.path.exists(src):
        print('FALTA', src); return
    base = base_de(src)
    BW, BH = base.size
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                          '-pix_fmt', 'yuv420p', f'{D}/{k}.mp4'], stdin=subprocess.PIPE)
    for n in range(N):
        t = n / (N - 1)
        z = 1 + (Z - 1) * (1 - t) if zin else 1 + (Z - 1) * t   # zoom in = arranca ancho
        cw, ch = int(W * z), int(H * z)
        x, y = (BW - cw) // 2, (BH - ch) // 2
        f = base.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    return k


with ThreadPoolExecutor(5) as ex:
    list(ex.map(hacer, MAP.items()))
print('clips de imagen:', len(MAP))
