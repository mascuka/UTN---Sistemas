#!/usr/bin/env python3
"""Comunicación de Datos: las figuras de las preguntas que dependen de una imagen (para el quiz y los bancos).

Salen de las revisiones del aula virtual y de los pregunteros del ZIP de la materia: se saca la imagen tal como
está guardada en el PDF (no una captura de la página), así las de «arrastrar y soltar» quedan sin las etiquetas
de la respuesta encima. Donde hace falta se recorta, se tapan las siglas que eran la respuesta y se escriben
números para poder preguntar por cada parte.

  python3 herramientas/quiz/com_figuras.py --origen CARPETA_DEL_ZIP      → quiz/img/com/*.png

Las de los parciales en papel (p1-am-*, p1-b8zs-*, p1-mux-*, p1-log-*, p1-constelacion, p1-hdb3, p2-herramienta,
p2-anext) las saca com_campus.py; el quiz también las usa.
"""
import argparse, os

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
IMG = os.path.join(RAIZ, 'quiz', 'img', 'com')
LETRA = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

P1 = '1° Parcial/1P - Pregunteros - COM/'
P2 = '2° Parcial/2P - Pregunteros - COM/'
P3 = '3° Parcial/3P - Pregunteros - COM/'
REJ = P1 + '1P - COM - Rejunte.pdf'
TODOS = P1 + 'Todos los parciales 20-21.pdf'
EJER = P1 + 'COM PREGUNTAS-EJERCICIOS.pdf'
R20A = P2 + '2do Parcial teórico_Práctico - Curso 3K1_ Revisión_250308_191920.pdf'
R20B = P2 + '2do Parcial teórico_Práctico - Curso 3K1_ Revisión_250308_191924.pdf'
R20C = P2 + '2do Parcial teórico_Práctico - Curso 3K1_ Revisión_250308_191926.pdf'
P22 = P2 + '2° parcial de com 2022-09-25 at 1.12.29 PM.pdf'
COM3 = P3 + 'COM_3.pdf'

# nombre: (archivo, xref, opciones)
#   recorte=(x0, y0, x1, y1) en píxeles de la imagen · tapar=[(x0, y0, x1, y1, 'texto')] recuadro blanco con un número
#   (las coordenadas de tapar son las del recorte; con texto '' solo se tapa)
#   escala=n (se agranda antes de escribir) · margen=[(y, 'texto')] columna blanca a la izquierda con números
FIGURAS = {
    # ── 1º parcial ──
    'p1-constelacion-2.png': (REJ, 304, {}),
    'p1-hdb3-2.png': (REJ, 363, {}),
    'p1-linea-1.png': (REJ, 693, {}),
    'p1-linea-2.png': (REJ, 694, {}),
    'p1-ami.png': (EJER, 125, {}),
    'p1-codigo-1.png': (TODOS, 4165, dict(recorte=(110, 18, 302, 122))),
    'p1-codigo-2.png': (TODOS, 4165, dict(recorte=(110, 128, 302, 242))),
    'p1-codigo-3.png': (TODOS, 4165, dict(recorte=(110, 250, 302, 380))),
    'p1-codigo-4.png': (TODOS, 4165, dict(recorte=(110, 386, 302, 490))),
    'p1-codigo-5.png': (TODOS, 4165, dict(recorte=(110, 498, 302, 590), tapar=[(168, 60, 192, 92, '')])),
    'p1-espectro-1.png': (REJ, 838, {}),
    'p1-espectro-2.png': (REJ, 839, {}),
    'p1-espectro-3.png': (REJ, 840, {}),
    'p1-mod-1.png': (REJ, 1437, {}),
    'p1-mod-2.png': (REJ, 1438, {}),
    'p1-mod-3.png': (REJ, 1439, {}),
    'p1-mod-4.png': (REJ, 1694, {}),
    'p1-mod-5.png': (REJ, 1695, {}),
    'p1-mod-6.png': (TODOS, 4162, dict(recorte=(5, 40, 290, 176))),
    'p1-mod-7.png': (TODOS, 4162, dict(recorte=(5, 178, 352, 300))),
    'p1-mod-8.png': (TODOS, 4162, dict(recorte=(8, 302, 272, 352))),
    'p1-mod-9.png': (TODOS, 4162, dict(recorte=(8, 354, 182, 484))),
    'p1-gibbs.png': (REJ, 1686, {}),
    'p1-portadora-a.png': (REJ, 2029, {}),
    'p1-portadora-b.png': (REJ, 2034, {}),
    'p1-portadora-c.png': (REJ, 2038, {}),
    'p1-portadora-d.png': (REJ, 2042, {}),
    'p1-portadora-e.png': (REJ, 2046, {}),
    'p1-tren-a.png': (REJ, 2427, {}),
    'p1-tren-b.png': (REJ, 2411, {}),
    'p1-tren-c.png': (REJ, 2415, {}),
    'p1-tren-d.png': (REJ, 2419, {}),
    'p1-tren-e.png': (REJ, 2424, {}),
    'p1-pcm-1.png': (REJ, 2515, {}),
    'p1-pcm-2.png': (REJ, 2516, {}),
    'p1-pcm-3.png': (REJ, 2517, {}),
    'p1-pcm-4.png': (REJ, 2518, {}),
    # ── 2º parcial ──
    'p2-herramienta-2.png': (R20A, 79, {}),
    'p2-cable-1.png': (R20B, 55, dict(recorte=(0, 0, 188, 215))),
    'p2-cable-2.png': (R20B, 55, dict(recorte=(190, 0, 376, 215))),
    'p2-cable-3.png': (R20B, 55, dict(recorte=(378, 0, 569, 215))),
    'p2-satelite.png': (R20B, 80, dict(tapar=[(90, 33, 166, 68, '1'), (236, 28, 298, 50, '2'), (343, 22, 441, 48, '3'),
                                              (41, 103, 148, 136, '4'), (446, 158, 516, 190, '5'), (101, 275, 198, 305, '6')])),
    'p2-t568a.png': (R20C, 64, {}),
    'p2-fibras.png': (P22, 297, dict(recorte=(0, 0, 373, 258), margen=[(68, '1'), (148, '2'), (225, '3')])),
    'p2-conductor-1.png': (P22, 796, dict(recorte=(0, 0, 216, 96))),
    'p2-conductor-2.png': (P22, 796, dict(recorte=(0, 100, 216, 188))),
    'p2-conductor-3.png': (P22, 796, dict(recorte=(0, 198, 216, 290))),
    'p2-conductor-4.png': (P22, 796, dict(recorte=(0, 290, 216, 362))),
    'p2-acceso-1.png': (P22, 2480, dict(recorte=(450, 45, 722, 192))),
    'p2-acceso-2.png': (P22, 2480, dict(recorte=(330, 225, 602, 352))),
    'p2-acceso-3.png': (P22, 2480, dict(recorte=(650, 222, 902, 356))),
    # ── 3º parcial ──
    'p3-conmutacion-1.png': (P22, 2071, {}),
    'p3-conmutacion-2.png': (P22, 2072, {}),
    'p3-conmutacion-3.png': (P22, 2073, {}),
    'p3-conmutacion-4.png': (P22, 2074, {}),
    'p3-adsl.png': (P22, 2087, {}),
    'p3-catv.png': (P22, 2111, dict(recorte=(30, 36, 622, 302))),
    'p3-equipo-1.png': (P22, 2101, dict(recorte=(0, 0, 228, 329))),
    'p3-equipo-2.png': (P22, 2105, dict(recorte=(0, 0, 379, 264))),
    'p3-equipo-3.png': (P22, 2106, dict(recorte=(0, 0, 216, 276))),
    'p3-equipo-4.png': (P22, 2102, dict(recorte=(0, 0, 378, 656))),
    'p3-pon.png': (P22, 2056, dict(tapar=[(590, 36, 700, 66, '1'), (590, 120, 700, 150, '2'), (590, 228, 700, 258, '3'), (590, 314, 700, 344, '4')])),
    'p3-fttx.png': (P22, 2052, dict(escala=3, tapar=[(114, 29, 140, 41, '1'), (189, 11, 213, 23, '2'), (134, 102, 160, 113, '3'), (244, 116, 269, 127, '4')])),
    'p3-ojos.png': (P22, 2428, dict(recorte=(225, 75, 1212, 326))),
    'p3-ojo.png': (P22, 2429, {}),
    'p3-tcpip.png': (COM3, 17, {}),
}


def sacar(doc, xref):
    import pymupdf
    from PIL import Image
    pix = pymupdf.Pixmap(doc, xref)
    if pix.n - pix.alpha > 3: pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if pix.alpha: pix = pymupdf.Pixmap(pix, 0)
    return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)


def armar(im, recorte=None, tapar=(), escala=1, margen=()):
    from PIL import Image, ImageDraw, ImageFont
    if recorte: im = im.crop(recorte)
    if escala != 1: im = im.resize((im.width * escala, im.height * escala), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for x0, y0, x1, y1, t in tapar:
        x0, y0, x1, y1 = (v * escala for v in (x0, y0, x1, y1))
        if not t:                                   # solo tapar (una marca de agua de la captura)
            d.rectangle((x0, y0, x1, y1), fill='white'); continue
        d.rectangle((x0, y0, x1, y1), fill='white', outline=(30, 64, 175), width=max(1, escala))
        f = ImageFont.truetype(LETRA, max(10, int((y1 - y0) * 0.75)))
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), t, font=f, fill=(30, 64, 175), anchor='mm')
    if margen:
        f = ImageFont.truetype(LETRA, 22)
        nueva = Image.new('RGB', (im.width + 34, im.height), 'white'); nueva.paste(im, (34, 0)); d = ImageDraw.Draw(nueva)
        for y, t in margen: d.text((16, y * escala), t, font=f, fill=(30, 64, 175), anchor='mm')
        im = nueva
    return im


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--origen', required=True, help='la carpeta del ZIP de la materia'); a = ap.parse_args()
    import pymupdf
    pymupdf.TOOLS.mupdf_display_errors(False)
    os.makedirs(IMG, exist_ok=True); docs = {}
    for nombre, (rel, xref, op) in FIGURAS.items():
        ruta = os.path.join(a.origen, rel); assert os.path.exists(ruta), ruta
        doc = docs.setdefault(ruta, pymupdf.open(ruta))
        im = armar(sacar(doc, xref), **op)
        im.convert('P', palette=1, colors=256).save(os.path.join(IMG, nombre), optimize=True)   # paleta: pesan menos
    print('figuras:', len(FIGURAS), '→', os.path.relpath(IMG, RAIZ))


if __name__ == '__main__':
    main()
