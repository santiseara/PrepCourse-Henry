# -*- coding: utf-8 -*-
"""Empaqueta el quiz: reemplaza {{IMG:x}} por WebP en base64 comprimido por rol
y deja el .txt listo para pegar en ImpulTienda + el PRUEBA.html."""
from PIL import Image
import base64, io, os, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
TRABAJO = os.environ.get("TRABAJO", ".")          # carpeta con img/ y nuevas/
DESTINO = os.path.expanduser("~/Desktop/protocolo-de-la-reconquista")
FONDO = (9, 9, 11)

# clave -> (archivo, ancho de salida, calidad)   — ancho = el real en pantalla x2
MAPA = {
    "logo":      ("img/logo.webp",            260, 72),
    "etapa1-h":  ("img/etapa1-h.webp",        720, 80),   # lleva texto: va nítida
    "soledad":   ("img/soledad-v2.webp",      420, 64),
    "culpa":     ("img/LPuY6-245.webp",       420, 64),
    "miedo":     ("img/miedo-v2.webp",        420, 64),
    "siguio":    ("img/DPlPw-2.webp",         420, 64),
    "carga1":    ("img/etapa6-img1.webp",     620, 66),
    "carga2":    ("img/etapa6-img2.webp",     620, 66),
    "carga3":    ("img/etapa6-img3.webp",     620, 66),
    "renata":    ("nuevas/renata_crop.png",   300, 74),
    "panel":     ("img/dep0.webp",            620, 66),
    "chat1":     ("nuevas/dep1.png",          460, 72),
    "chat2":     ("nuevas/dep2.png",          460, 72),
    "chat3":     ("nuevas/dep3.png",          460, 72),
    "chat4":     ("nuevas/dep4.png",          460, 72),
    "chat5":     ("nuevas/dep5.png",          460, 72),
    "chat6":     ("nuevas/dep6.png",          460, 72),
    "pv1":       ("img/dep1-pv.webp",         480, 66),
    "pv2":       ("img/dep2-pv.webp",         480, 66),
    "pv3":       ("img/dep3-pv.webp",         480, 66),
    "pv4":       ("img/dep4-pv.webp",         480, 66),
    "pv5":       ("img/dep5-pv.webp",         480, 66),
    "pv6":       ("nuevas/dep6-pv.png",       480, 72),
    "pv7":       ("nuevas/dep7-pv.png",       480, 72),
    "pv8":       ("nuevas/dep8-pv.png",       480, 72),
    "pv9":       ("nuevas/dep9-pv.png",       480, 72),
    "bono1":     ("img/BONO_1_-_PR.webp",     420, 64),
    "bono2":     ("img/BONO_2_-_PR.webp",     420, 64),
    "bono3":     ("img/BONO_3_-_PR.webp",     420, 64),
    "bono4":     ("img/BONO_4_-_PR.webp",     420, 64),
    "bono5":     ("img/BONO_5_-_PR.webp",     420, 64),
    "bono6":     ("nuevas/BONO_6.png",        420, 64),
    "regalo":    ("img/REGALO_SORPRESA_-_PR.webp", 420, 64),
    "mockup":    ("nuevas/mockup.png",        620, 70),
    "garantia":  ("img/garantia.webp",        360, 70),
}


def preparar(path, ancho, q):
    im = Image.open(os.path.join(TRABAJO, path))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fondo = Image.new("RGB", im.size, FONDO)
        fondo.paste(im, mask=im.split()[3])
        im = fondo
    else:
        im = im.convert("RGB")
    if im.width > ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=q, method=6)
    return buf.getvalue(), im.size


def main():
    html = open(os.path.join(AQUI, "quiz.html"), encoding="utf-8").read()
    os.makedirs(os.path.join(DESTINO, "landing"), exist_ok=True)
    os.makedirs(os.path.join(DESTINO, "imagenes"), exist_ok=True)

    usados = set(re.findall(r"\{\{IMG:([^}]+)\}\}", html))
    faltan = usados - set(MAPA)
    if faltan:
        sys.exit("Faltan en el mapa: %s" % faltan)
    sobran = set(MAPA) - usados
    if sobran:
        print("⚠ en el mapa pero sin usar:", sobran)

    total = 0
    for clave in sorted(usados):
        path, ancho, q = MAPA[clave]
        data, size = preparar(path, ancho, q)
        total += len(data)
        print("%-10s %-34s %5d px  %6.1f KB" % (clave, os.path.basename(path), size[0], len(data) / 1024))
        with open(os.path.join(DESTINO, "imagenes", clave + ".webp"), "wb") as f:
            f.write(data)
        uri = "data:image/webp;base64," + base64.b64encode(data).decode()
        html = html.replace("{{IMG:%s}}" % clave, uri)

    assert "{{IMG:" not in html
    txt = os.path.join(DESTINO, "landing", "protocolo-reconquista-quiz.txt")
    open(txt, "w", encoding="utf-8").write(html)
    shutil.copy(txt, os.path.join(DESTINO, "landing", "PRUEBA.html"))
    shutil.copy(os.path.join(AQUI, "quiz.html"),
                os.path.join(DESTINO, "landing", "quiz-fuente.html"))
    print("\nimágenes: %.2f MB   ·   .txt final: %.2f MB  (ImpulTienda corta en 1,5)"
          % (total / 1048576, os.path.getsize(txt) / 1048576))
    print(txt)


if __name__ == "__main__":
    main()
