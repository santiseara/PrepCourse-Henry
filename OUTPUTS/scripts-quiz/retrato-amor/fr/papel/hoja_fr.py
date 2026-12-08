# Hoja anotada en francés: borra el castellano de cuadros/img_papel.jpg (inpaint) y reescribe con Coming Soon, misma inclinación.
import cv2, numpy as np, math
from PIL import Image, ImageDraw, ImageFont
src = cv2.imread('../../cuadros/img_papel.jpg'); H, W = src.shape[:2]
g = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY).astype(np.int16)
bg = cv2.medianBlur(src, 41); gb = cv2.cvtColor(bg, cv2.COLOR_BGR2GRAY).astype(np.int16)
s = 1.08
papel = np.array([[498,447],[1490,322],[1857,1410],[735,1568]], np.float32) * s
mp = np.zeros((H, W), np.uint8); cv2.fillPoly(mp, [papel.astype(np.int32)], 255)
mp = cv2.erode(mp, np.ones((25, 25), np.uint8))           # no tocar el borde del papel
tinta = ((gb - g) > 22).astype(np.uint8) * 255 & mp
keep = np.zeros((H, W), np.uint8)
cv2.ellipse(keep, (int(1138*s), int(545*s)), (int(160*s), int(68*s)), -8, 0, 360, 255, -1)   # círculo con L.F.
cv2.line(keep, (int(760*s), int(1392*s)), (int(1645*s), int(1256*s)), 255, 34)              # raya de abajo
tinta[keep > 0] = 0
m = cv2.dilate(tinta, np.ones((11, 11), np.uint8))
limpio = cv2.inpaint(src, m, 9, cv2.INPAINT_TELEA)
cv2.imwrite('limpio.jpg', limpio)

# --- texto nuevo ---
F = ImageFont.truetype('fonts/ComingSoon-Regular.ttf', 92)
ANG = 7.6   # las líneas suben hacia la derecha
LINEAS = [  # (texto, x izquierda, y base) en coordenadas de pantalla ×1.08 = original
    ('initiales :', 628, 627),
    ('signe : Vierge', 655, 793),
    ('taille : 1,78 m', 683, 960),
    ('rencontre : le 27,', 708, 1145),
    ('du mois prochain', 860, 1298),
]
base = Image.fromarray(cv2.cvtColor(limpio, cv2.COLOR_BGR2RGB)).convert('RGB')
tinta_capa = Image.new('L', (W, H), 0)
for t, x, y in LINEAS:
    t = t.replace(' :', ' :')
    w = int(F.getlength(t)) + 40; asc, desc = F.getmetrics()
    lay = Image.new('L', (w, asc + desc + 40), 0)
    ImageDraw.Draw(lay).text((20, 20), t, font=F, fill=255)
    lay = lay.rotate(ANG, resample=Image.BICUBIC, expand=True, center=(20, 20 + asc))
    # punto de anclaje (inicio de la línea base) después de rotar
    a = math.radians(ANG); cx, cy = lay.size[0] / 2, lay.size[1] / 2
    ow, oh = w, asc + desc + 40
    px, py = 20 - ow / 2, 20 + asc - oh / 2
    rx, ry = px * math.cos(a) + py * math.sin(a) + cx, -px * math.sin(a) + py * math.cos(a) + cy
    tinta_capa.paste(255, (int(x * s - rx), int(y * s - ry)), lay)
# trazo de tinta: contorno oscuro y centro un poco más claro, como la birome del original
t = np.array(tinta_capa).astype(np.float32) / 255
borde = np.clip(t - cv2.erode(t, np.ones((3, 3), np.uint8)), 0, 1)
alpha = cv2.GaussianBlur(np.clip(0.93 * t + 0.07 * borde, 0, 1), (0, 0), 0.7)
img = np.array(base).astype(np.float32)
col = np.array([24, 18, 17], np.float32)
img = img * (1 - alpha[..., None]) + col * alpha[..., None]
out = Image.fromarray(img.clip(0, 255).astype(np.uint8))
out.save('img_papel_fr.jpg', quality=92)
out.resize((620, 408), Image.LANCZOS).save('mesa-papel.webp', quality=86)
print('ok')
