#!/usr/bin/env python3
"""Trabajos prácticos de Comunicación de Datos (material/comunicacion-de-datos/tp/).

    python3 -I herramientas/quiz/com_tp.py --origen CARPETA_DEL_ZIP      (necesita matplotlib: pip install matplotlib)

Arma, con lo que entregó el dueño (se buscan sus archivos por «-3k5_», en minúscula; los de otros alumnos dicen 3K5):

- herramientas-de-evaluacion-continua.pdf: las HEC I a VII juntas, con marcadores. Son el Word de la cátedra con las
  respuestas tipeadas; donde había algo mal se tapa y se escribe lo correcto encima, con la misma letra:
    I   Px = 60,12 mW y la ganancia 1,24 dB; el gráfico de potencia (bajaba a 0 en 100 m) rehecho.
    II  las tres senoidales del punto 1 rehechas (estaban encimadas y con «frecuencia» en el eje del tiempo); la fórmula
        de Fourier en limpio (fc/f0 = 30 MHz/5 MHz, amplitudes 6,37, 2,12 y 1,27 V) y su gráfico.
    IV  no la tiene el dueño: el enunciado de la cátedra y la resolución, armados acá (gráficos con matplotlib).
    V   1a con el paso de cuantificación (Δ = 2A/256, error = Δ/2); 1b repetía el error: va el ancho de banda.
    VI  c) con el margen de 20 dB que pide la cátedra (16,7 dB no alcanza); d) con la curvatura de la Tierra (el
        despeje en el centro es 8 m y hacen falta 28 m), con el perfil del enlace y el presupuesto en gráficos.
    VII el cociente del CRC (1111010; el resto 110 estaba bien) y la división paso a paso.
- laboratorio-armado-de-cables-utp.pdf, laboratorio-wlan.pdf (con la guía complementaria de la cátedra) y
  laboratorio-analisis-de-paquetes.pdf: los del dueño, resueltos.
- trabajo-practico-cableado-estructurado.pdf: el TP del grupo (CableUTP.docx pasado a PDF), sin la lista de integrantes.

Los nombres de docentes se tapan comparando la huella de cada renglón (el script no los tiene escritos); en la tapa del
TP se borra todo lo que hay debajo del curso. Sin metadatos.
"""
import argparse, glob, hashlib, os, shutil, subprocess, sys, tempfile

import numpy as np
import pymupdf
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anotar import chromium

pymupdf.TOOLS.mupdf_display_errors(False)
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DESTINO = os.path.join(RAIZ, 'material', 'comunicacion-de-datos', 'tp')
LIB = '/usr/share/fonts/truetype/liberation/'
FUENTES = {  # métricas iguales a Arial y Times New Roman, con π, Δ, √ y flechas
    ('sans', False): LIB + 'LiberationSans-Regular.ttf', ('sans', True): LIB + 'LiberationSans-Bold.ttf',
    ('serif', False): LIB + 'LiberationSerif-Regular.ttf', ('serif', True): LIB + 'LiberationSerif-Bold.ttf',
    ('mono', False): LIB + 'LiberationMono-Regular.ttf', ('mono', True): LIB + 'LiberationMono-Bold.ttf',
}
HEC = 'HERRAMIENTA DE EVALUACI*N CONTINUA/'
LAB = 'LABORATORIOS/'
# renglones que se borran: el autor de la tabla «Control de Cambios» y el docente del encabezado de la guía WLAN
TAPAR = {'1a48b3022641485e', 'cc8633646274c383'}

plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 9, 'axes.edgecolor': '#333', 'axes.linewidth': .8,
                     'savefig.dpi': 200})
AZUL, ROJO, VERDE, NARANJA = '#2f6fb3', '#c0392b', '#2e8b57', '#d98a1e'


def huella(t):
    return hashlib.sha256(' '.join(t.split()).lower().encode()).hexdigest()[:16]


def uno(origen, patron):
    fs = sorted(glob.glob(os.path.join(origen, patron)))
    assert len(fs) == 1, (patron, len(fs))
    return fs[0]


# ---------------------------------------------------------------- tapar y escribir encima

def _fuente(pg, estilo, negrita):
    nombre = f'F{estilo[0]}{int(negrita)}'
    if nombre not in getattr(pg, '_fuentes', set()):
        pg.insert_font(fontname=nombre, fontfile=FUENTES[(estilo, negrita)])
        pg._fuentes = getattr(pg, '_fuentes', set()) | {nombre}
    return nombre


def _buscar(pg, texto, desde=0):
    hits = [r for r in pg.search_for(texto) if r.y0 >= desde - 1]
    assert hits, f'no está «{texto}» en la página {pg.number + 1}'
    return min(hits, key=lambda r: (r.y0, r.x0))


def zona(pg, ini, fin=None, desde=0, x1=None):
    a = _buscar(pg, ini, desde)
    b = _buscar(pg, fin, a.y0) if fin else a
    return pymupdf.Rect(min(a.x0, b.x0), a.y0, x1 or pg.rect.width - 50, b.y1)


def estilo_de(pg, r):
    """tamaño, familia, renglones originales (y de la base) dentro de r"""
    tams, serif, bases = [], 0, []
    for b in pg.get_text('dict', clip=r)['blocks']:
        for l in b.get('lines', []):
            spans = [s for s in l['spans'] if s['text'].strip()]
            if not spans:
                continue
            bases.append(spans[0]['origin'][1])
            for s in spans:
                tams.append(s['size']); serif += 'Times' in s['font'] or 'Bookman' in s['font']
    tam = max(set(round(t, 1) for t in tams), key=tams.count) if tams else 11
    bases = sorted(set(round(y, 1) for y in bases))
    saltos = [b - a for a, b in zip(bases, bases[1:]) if b - a > tam * .8]
    return tam, ('serif' if serif * 2 > len(tams) else 'sans'), (min(saltos) if saltos else tam * 1.15), bases


def tapar(pg, rects):
    for r in rects:
        pg.add_redact_annot(r, fill=False)          # sin relleno: el blanco tapaba las colitas del renglón de arriba
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)


def _partes(linea):
    """«texto **negrita** texto» → [(texto, False), (negrita, True), ...]"""
    return [(t, i % 2 == 1) for i, t in enumerate(linea.split('**')) if t]


def _ancho(partes, estilo, tam):
    return sum(pymupdf.Font(fontfile=FUENTES[(estilo, n)]).text_length(t, tam) for t, n in partes)


def _cortar(linea, estilo, tam, ancho):
    """parte un renglón largo en palabras (respeta las negritas)"""
    palabras = []
    for t, n in _partes(linea):
        for i, w in enumerate(t.split(' ')):
            palabras.append([w, n, i > 0 or (palabras and t.startswith(' '))])
    renglones, actual = [], []
    for w, n, esp in palabras:
        prueba = actual + [(' ' + w if (esp and actual) else w, n)]
        if actual and _ancho(prueba, estilo, tam) > ancho:
            renglones.append(actual); actual = [(w, n)]
        else:
            actual = prueba
    return renglones + ([actual] if actual else [])


def escribir(pg, x, base, lineas, tam, estilo='sans', salto=None, color=(0, 0, 0), ancho=None):
    """escribe los renglones desde la base dada; devuelve la base del renglón siguiente"""
    salto = salto or tam * 1.15
    ancho = ancho or pg.rect.width - 50 - x
    for linea in lineas:
        for partes in (_cortar(linea, estilo, tam, ancho) if linea else [[]]):
            cx = x
            for t, n in partes:
                pg.insert_text((cx, base), t, fontname=_fuente(pg, estilo, n), fontsize=tam, color=color)
                cx += pymupdf.Font(fontfile=FUENTES[(estilo, n)]).text_length(t, tam)
            base += salto
    return base


def reescribir(pg, ini, fin, lineas, desde=0, x1=None, tam=None, salto=None):
    """tapa los renglones de «ini» a «fin» y escribe «lineas» en su lugar, con la misma letra"""
    r = zona(pg, ini, fin, desde, x1)
    t0, estilo, s0, bases = estilo_de(pg, r)
    tam, salto = tam or t0, salto or s0
    tapar(pg, [r + (-1, -1, 1, 1)])
    return escribir(pg, r.x0, bases[0] if bases else r.y1 - tam * .21, lineas, tam, estilo, salto)


def cambiar_imagen(pg, xref, png, rect=None):
    bb = [pymupdf.Rect(i['bbox']) for i in pg.get_image_info(xrefs=True) if i['xref'] == xref]
    assert bb, (pg.number, xref)
    pg.add_redact_annot(bb[0], fill=(1, 1, 1))
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                        text=pymupdf.PDF_REDACT_TEXT_NONE)
    r = rect or bb[0]
    pix = pymupdf.Pixmap(png)
    w = min(r.width, r.height * pix.width / pix.height)      # arriba a la izquierda, como estaba la imagen
    pg.insert_image(pymupdf.Rect(r.x0, r.y0, r.x0 + w, r.y0 + w * pix.height / pix.width), filename=png)


def tapar_renglones(doc):
    for pg in doc:
        rs = []
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                if huella(''.join(s['text'] for s in l['spans'])) in TAPAR:
                    rs.append(pymupdf.Rect(l['bbox']) + (-1, -1, 1, 1))
        if rs:
            tapar(pg, rs)


def limpiar(doc, titulo, toc=None):
    for pg in doc:
        for a in list(pg.annots() or []):
            pg.delete_annot(a)
        for l in pg.get_links():
            pg.delete_link(l)
    doc.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    doc.del_xml_metadata()
    if toc:
        doc.set_toc(toc)


def guardar(doc, nombre):
    os.makedirs(DESTINO, exist_ok=True)
    doc.subset_fonts()
    p = os.path.join(DESTINO, nombre)
    doc.save(p, garbage=4, deflate=True)
    print(f'{nombre}: {len(doc)} págs., {os.path.getsize(p) // 1024} KB')


# ---------------------------------------------------------------- gráficos

def _cuadricula(ax, paso=None):
    ax.set_axisbelow(True)
    ax.grid(True, color='#d9dde3', lw=.6)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)


def _guardar_fig(fig, p):
    fig.savefig(p, bbox_inches='tight', pad_inches=.06, facecolor='white')
    plt.close(fig)
    return p


def g_hec1(tmp):
    fig = plt.figure(figsize=(6.3, 4.0))
    axt = fig.add_axes([.12, .74, .8, .24]); axt.axis('off')
    filas = [['0', '100', '20,00'], ['100 (sale de la línea)', '60,12', '17,79'], ['100 (sale del amplificador)', '80,00', '19,03']]
    tb = axt.table(cellText=filas, colLabels=['Distancia (m)', 'Potencia (mW)', 'Potencia (dBm)'], loc='center',
                   cellLoc='center', colWidths=[.42, .26, .26])
    tb.auto_set_font_size(False); tb.set_fontsize(8.5); tb.scale(1, 1.25)
    for (r, c), cel in tb.get_celld().items():
        cel.set_edgecolor('#9aa3ad')
        if r == 0:
            cel.set_text_props(weight='bold'); cel.set_facecolor('#eef2f6')
    ax = fig.add_axes([.12, .1, .8, .56]); _cuadricula(ax)
    d = np.linspace(0, 100, 200)
    p = 100 * 10 ** (-0.0221 * d / 10)
    ax.plot(d, p, color=AZUL, lw=2, label='Línea: −0,0221 dB/m')
    ax.plot([100, 100], [p[-1], 80], color=ROJO, lw=2, label='Amplificador: +1,24 dB')
    ax.plot([0, 100, 100], [100, p[-1], 80], 'o', color='#222', ms=4)
    for x, y, t, dx, dy in ((0, 100, '100 mW', 3, 3), (100, p[-1], '60,12 mW', -19, -11), (100, 80, '80 mW', -16, 3)):
        ax.annotate(t, (x, y), xytext=(x + dx, y + dy), fontsize=8.5)
    ax.set_xlim(-2, 112); ax.set_ylim(0, 115)
    ax.set_xlabel('Distancia [m]'); ax.set_ylabel('Potencia [mW]')
    ax.legend(loc='lower left', fontsize=8, frameon=False)
    return _guardar_fig(fig, os.path.join(tmp, 'hec1.png'))


def g_hec2_senoides(tmp):
    fig, ax = plt.subplots(figsize=(6.3, 3.3)); _cuadricula(ax)
    t = np.linspace(0, 1, 800)
    ax.plot(t, 3 * np.sin(2 * np.pi * t), color=AZUL, lw=1.8, label='a) 3·sen(2π·f1·t)')
    ax.plot(t, 3 * np.sin(2 * np.pi * 2 * t), color=ROJO, lw=1.5, label='b) 3·sen(2π·2f1·t)')
    ax.plot(t, 3 * np.sin(2 * np.pi * 4 * t + np.pi / 2), color=VERDE, lw=1.3, label='c) 3·sen(2π·4f1·t + π/2)')
    ax.axhline(0, color='#333', lw=.8)
    ax.set_xticks([0, .25, .5, .75, 1]); ax.set_xticklabels(['0', 'T1/4', 'T1/2', '3T1/4', 'T1'])
    ax.set_yticks([-3, 0, 3]); ax.set_ylim(-3.6, 4.4)
    ax.set_xlabel('t  (T1 = 1/f1)'); ax.set_ylabel('S(t) [V]')
    ax.legend(loc='upper center', ncol=3, fontsize=8, frameon=False, bbox_to_anchor=(.5, 1.0))
    return _guardar_fig(fig, os.path.join(tmp, 'hec2a.png'))


def g_hec2_espectro(tmp):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 3.0), gridspec_kw={'width_ratios': [1.1, 1]})
    _cuadricula(a1); _cuadricula(a2)
    t = np.linspace(0, .6, 1201)
    a1.plot(t, np.where((t // .1) % 2 == 0, 5, -5), color=AZUL, lw=1.6, drawstyle='steps-post')
    a1.axhline(0, color='#333', lw=.8)
    a1.set_xticks(np.arange(0, .61, .1)); a1.set_xticklabels(['0', '0,1', '0,2', '0,3', '0,4', '0,5', '0,6'])
    a1.set_yticks([-5, 0, 5]); a1.set_ylim(-6.5, 6.5)
    a1.set_xlabel('t [µs]'); a1.set_ylabel('V'); a1.set_title('Señal (T = 0,2 µs, f0 = 5 MHz)', fontsize=8.5)
    f, A = [5, 15, 25], [6.37, 2.12, 1.27]
    a2.vlines(f, 0, A, color=AZUL, lw=2.4); a2.plot(f, A, 'o', color=AZUL, ms=4)
    for x, y in zip(f, A):
        a2.annotate(f'{y:.2f}'.replace('.', ',') + ' V', (x, y), xytext=(x - 3.2, y + .3), fontsize=8)
    a2.axvline(30, color=ROJO, ls='--', lw=1); a2.text(30.6, 6.1, 'fc =\n30 MHz', color=ROJO, fontsize=8)
    a2.set_xlim(0, 40); a2.set_ylim(0, 7.4); a2.set_xticks([0, 5, 15, 25, 35])
    a2.set_xlabel('f [MHz]'); a2.set_ylabel('Amplitud [V]'); a2.set_title('Espectro a la salida del cable', fontsize=8.5)
    fig.tight_layout()
    return _guardar_fig(fig, os.path.join(tmp, 'hec2b.png'))


def g_hec6_enlace(tmp):
    pasos = [('TX', 15), ('cable y\nconectores', 15 - .87 - .10), ('antena TX\n+25 dBi', 15 - .97 + 25),
             ('espacio libre\n−136,96 dB', 39.03 - 136.96), ('antena RX\n+25 dBi', -97.93 + 25),
             ('cable y\nconectores', -72.93 - .29 - .10)]
    fig, ax = plt.subplots(figsize=(6.4, 3.1)); _cuadricula(ax)
    x = np.arange(len(pasos)); y = [p[1] for p in pasos]
    ax.step(x, y, where='post', color=AZUL, lw=1.8); ax.plot(x, y, 'o', color=AZUL, ms=4)
    ax.step([x[-1], x[-1] + .6], [y[-1], y[-1]], where='post', color=AZUL, lw=1.8)
    for xi, yi in zip(x, y):
        ax.annotate(f'{yi:.1f}'.replace('.', ',').replace('-', '−') + ' dBm', (xi, yi), xytext=(xi + .08, yi + (4 if xi != 3 else -9)), fontsize=7.5)
    ax.axhline(-90, color=ROJO, ls='--', lw=1); ax.text(.1, -86.5, 'sensibilidad −90 dBm', color=ROJO, fontsize=7.5)
    ax.axhline(-70, color=VERDE, ls=':', lw=1.2); ax.text(.1, -67, 'hace falta −70 dBm para 20 dB de margen', color=VERDE, fontsize=7.5)
    ax.annotate('', (5.45, -73.3), (5.45, -90), arrowprops=dict(arrowstyle='<->', color='#333', lw=.9))
    ax.text(5.52, -83, '16,7 dB', fontsize=7.5)
    ax.set_xticks(x); ax.set_xticklabels([p[0] for p in pasos], fontsize=7)
    ax.set_xlim(-.3, 6.2); ax.set_ylim(-108, 52); ax.set_ylabel('Nivel [dBm]')
    ax.set_title('Presupuesto del enlace', fontsize=8.5)
    return _guardar_fig(fig, os.path.join(tmp, 'hec6a.png'))


def g_hec6_perfil(tmp):
    d = 70.0
    x = np.linspace(0, d, 400)
    tierra = x * (d - x) / 17          # abultamiento de la Tierra con k = 4/3 (la fórmula del horizonte de radio)
    rayo = 70 + (90 - 70) * x / d
    f1 = 17.32 * np.sqrt(x * (d - x) / (2.4 * d))
    fig, ax = plt.subplots(figsize=(6.5, 3.9)); _cuadricula(ax)
    ax.fill_between(x, -10, tierra, color='#c9b48a', alpha=.55, lw=0)
    ax.plot(x, tierra, color='#8a6d3b', lw=1.4, label='Tierra (curvatura con k = 4/3)')
    ax.plot(x, rayo, color=AZUL, lw=1.6, label='Línea de vista')
    ax.plot(x, rayo + f1, color=NARANJA, lw=1.1, label='1ª zona de Fresnel')
    ax.plot(x, rayo - f1, color=NARANJA, lw=1.1)
    ax.plot(x, rayo - .6 * f1, color=ROJO, lw=1.1, ls='--', label='60 % de la 1ª zona')
    ax.vlines([0, d], 0, [70, 90], color='#222', lw=3)
    ax.text(1, 73, 'TX 70 m', fontsize=8); ax.text(d - 9.5, 93, 'RX 90 m', fontsize=8)
    ax.annotate('', (35, 80), (35, 72.1), arrowprops=dict(arrowstyle='<->', color='#222', lw=.9))
    ax.text(36, 74.5, 'despeje 8 m', fontsize=8)
    ax.annotate('', (35, 80), (35, 52), arrowprops=dict(arrowstyle='<->', color=ROJO, lw=.9))
    ax.text(34, 60, '0,6·F1 = 28 m', fontsize=8, color=ROJO, ha='right', bbox=dict(fc='white', ec='none', pad=1))
    ax.text(35, 12, 'en el centro la Tierra se levanta 72 m', fontsize=8, ha='center', color='#5a4520')
    ax.set_xlim(-2, 72); ax.set_ylim(0, 140)
    ax.set_xlabel('Distancia [km]'); ax.set_ylabel('Altura [m]')
    ax.legend(loc='upper left', fontsize=7.5, frameon=False, ncol=2)
    ax.set_title('Perfil del enlace a 2,4 GHz', fontsize=8.5)
    return _guardar_fig(fig, os.path.join(tmp, 'hec6b.png'))


def g_nrz(tmp, polar):
    bits = [0, 1, 1, 1, 0, 0, 1, 0]
    fig, ax = plt.subplots(figsize=(6.4, 1.9)); _cuadricula(ax)
    v = [(1 if b else (-1 if polar else 0)) for b in bits]
    ax.step(range(9), v + [v[-1]], where='post', color=AZUL, lw=2)
    ax.axhline(0, color='#333', lw=.8)
    for i, b in enumerate(bits):
        ax.text(i + .5, 1.35, str(b), ha='center', fontsize=10, weight='bold')
    ax.set_xticks(range(9)); ax.set_xticklabels(['0'] + [f'{i}Tb' if i > 1 else 'Tb' for i in range(1, 9)], fontsize=7.5)
    ax.set_yticks([-1, 0, 1] if polar else [0, 1]); ax.set_yticklabels(['−V', '0', '+V'] if polar else ['0', '+V'])
    ax.set_ylim(-1.4 if polar else -.4, 1.7); ax.set_xlim(-.1, 8.3)
    ax.set_xlabel('t')
    return _guardar_fig(fig, os.path.join(tmp, f'nrz{int(polar)}.png'))


def g_psd(tmp, polar):
    f = np.linspace(-3.2, 3.2, 1300)
    s = np.sinc(f) ** 2 * (1 if polar else .25)
    fig, ax = plt.subplots(figsize=(6.4, 2.2)); _cuadricula(ax)
    ax.plot(f, s, color=AZUL, lw=1.6); ax.fill_between(f, 0, s, color=AZUL, alpha=.12)
    if not polar:
        ax.annotate('', (0, .42), (0, 0), arrowprops=dict(arrowstyle='-|>', color=ROJO, lw=1.8))
        ax.text(.08, .4, '(V²/4)·δ(f): componente de continua', color=ROJO, fontsize=8, bbox=dict(fc='white', ec='none', pad=1))
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3]); ax.set_xticklabels(['−3R', '−2R', '−R', '0', 'R', '2R', '3R'])
    tope = 1 if polar else .25
    ax.set_yticks([0, tope]); ax.set_yticklabels(['0', 'V²·Tb' if polar else 'V²·Tb/4'])
    ax.set_ylim(0, 1.12 if polar else .5); ax.set_xlabel('f  (R = 1/Tb)'); ax.set_ylabel('S(f)')
    ax.annotate('', (1, tope * .55), (0, tope * .55), arrowprops=dict(arrowstyle='<->', color='#333', lw=.9))
    ax.text(.55, tope * .62, 'B = R', ha='center', fontsize=8, bbox=dict(fc='white', ec='none', pad=1))
    return _guardar_fig(fig, os.path.join(tmp, f'psd{int(polar)}.png'))


def g_psd_bpsk(tmp):
    f = np.linspace(20.5, 29.5, 1500)
    s = np.sinc(f - 25) ** 2
    fig, ax = plt.subplots(figsize=(6.4, 2.4)); _cuadricula(ax)
    ax.plot(f, s, color=AZUL, lw=1.6); ax.fill_between(f, 0, s, color=AZUL, alpha=.12)
    ax.set_xticks([21, 22, 23, 24, 25, 26, 27, 28, 29])
    ax.set_yticks([0, 1]); ax.set_yticklabels(['0', 'A²·Tb/4']); ax.set_ylim(0, 1.25)
    ax.annotate('', (26, .55), (24, .55), arrowprops=dict(arrowstyle='<->', color='#333', lw=.9))
    ax.axvline(25, color=ROJO, ls=':', lw=1)
    ax.text(25, .62, 'B = 2R = 2 kHz', ha='center', fontsize=8, bbox=dict(fc='white', ec='none', pad=1))
    ax.text(25, 1.08, 'fc = 25 kHz', ha='center', fontsize=8, color=ROJO, bbox=dict(fc='white', ec='none', pad=1))
    ax.set_xlabel('f [kHz]'); ax.set_ylabel('S(f)')
    return _guardar_fig(fig, os.path.join(tmp, 'psdbpsk.png'))


def g_constelacion(tmp):
    fig, ax = plt.subplots(figsize=(3.4, 2.9))
    for s in ('top', 'right', 'left', 'bottom'):
        ax.spines[s].set_visible(False)
    ax.annotate('', (1.6, 0), (-1.6, 0), arrowprops=dict(arrowstyle='-|>', color='#333', lw=.9))
    ax.annotate('', (0, 1.3), (0, -1.3), arrowprops=dict(arrowstyle='-|>', color='#333', lw=.9))
    ax.text(1.62, -.12, 'I (en fase)', fontsize=8); ax.text(.06, 1.22, 'Q (cuadratura)', fontsize=8)
    ax.plot([1, -1], [0, 0], 'o', color=ROJO, ms=9)
    ax.text(1, .18, '1', ha='center', fontsize=11, weight='bold'); ax.text(1, -.32, '0°  (+A)', ha='center', fontsize=8)
    ax.text(-1, .18, '0', ha='center', fontsize=11, weight='bold'); ax.text(-1, -.32, '180°  (−A)', ha='center', fontsize=8)
    ax.set_xlim(-1.7, 2.4); ax.set_ylim(-1.35, 1.4); ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')
    return _guardar_fig(fig, os.path.join(tmp, 'constelacion.png'))


def division_mod2(dato, gen):
    """los renglones de la división módulo 2, alineados"""
    a = list(map(int, dato)); g = list(map(int, gen)); k = len(g)
    fila = lambda bits, col: '  ' * col + ' '.join(map(str, bits))
    out = [fila(a, 0) + '   | ' + ' '.join(gen)]
    cociente, primero = '', True
    for i in range(len(a) - k + 1):
        cociente += str(a[i])
        if not a[i]:
            continue
        if not primero:
            out.append(fila(a[i:i + k], i))
        primero = False
        out.append(fila(g, i)); out.append('  ' * i + '-' * (2 * k - 1))
        for j in range(k):
            a[i + j] ^= g[j]
    out.append(fila(a[-(k - 1):], len(a) - k + 1) + '   ← resto R(x)')
    return out, cociente.lstrip('0') or '0', ''.join(map(str, a[-(k - 1):]))


# ---------------------------------------------------------------- HEC IV (la arma este script)

HEC4_CSS = """
@page { size: 595.32pt 841.92pt; margin: 0; }
@font-face { font-family: A; src: url('file://%(lib)sLiberationSans-Regular.ttf'); }
@font-face { font-family: A; font-weight: bold; src: url('file://%(lib)sLiberationSans-Bold.ttf'); }
@font-face { font-family: T; src: url('file://%(lib)sLiberationSerif-Regular.ttf'); }
@font-face { font-family: T; font-weight: bold; src: url('file://%(lib)sLiberationSerif-Bold.ttf'); }
* { box-sizing: border-box; }
body { margin: 0; font-family: A; font-size: 11pt; color: #000; }
.hoja { position: relative; width: 595.32pt; height: 841.92pt; overflow: hidden; page-break-after: always; }
.logo { position: absolute; left: 38.2pt; top: 45pt; width: 219.8pt; }
.tit { position: absolute; left: 290pt; width: 240pt; top: 43pt; text-align: center; font-weight: bold; font-size: 16pt; line-height: 18.4pt; }
.raya { position: absolute; left: 52.6pt; width: 483.2pt; top: 107.2pt; border-top: .6pt solid #808080; }
.pie { position: absolute; left: 54pt; right: 54pt; top: 790pt; font-family: T; font-weight: bold; font-size: 11pt; display: flex; justify-content: space-between; }
.pie b { font-size: 12pt; }
.cuerpo { position: absolute; left: 54pt; right: 51pt; top: 116pt; }
.tema { font-family: T; font-weight: bold; font-size: 14pt; text-align: center; margin: 0 60pt 14pt 0; letter-spacing: .3pt; }
h4 { font-size: 11pt; margin: 12pt 0 8pt; }
ul.obj { list-style: none; padding-left: 18pt; margin: 0; }
ul.obj li { position: relative; padding-left: 18pt; margin-bottom: 9pt; line-height: 12.6pt; }
ul.obj li:before { content: '✓'; position: absolute; left: 0; }
p { margin: 0 0 8pt; line-height: 12.6pt; text-align: justify; }
.rojo { color: #ff0000; }
.cons { color: #0070c0; margin: 10pt 0 6pt 18pt; padding-left: 18pt; text-indent: -18pt; line-height: 13pt; text-align: left; }
.sub { color: #0070c0; margin: 6pt 0 6pt 36pt; padding-left: 18pt; text-indent: -18pt; line-height: 13pt; }
.rot { color: #ff0000; font-weight: bold; margin: 8pt 0 3pt 18pt; }
.res { margin: 4pt 0 4pt 18pt; line-height: 13.4pt; text-align: left; }
img.g { display: block; margin: 0 0 2pt 18pt; }
"""


def hec4(origen, tmp):
    ref = pymupdf.open(uno(origen, HEC + '03 -*-3k5_*'))
    logo = [i for i in ref[0].get_image_info(xrefs=True) if i['bbox'][1] < 100][0]
    ext = ref.extract_image(logo['xref'])
    p_logo = os.path.join(tmp, 'logo.' + ext['ext']); open(p_logo, 'wb').write(ext['image'])
    g = {n: 'file://' + f for n, f in (('a', g_nrz(tmp, False)), ('b', g_nrz(tmp, True)), ('pa', g_psd(tmp, False)),
                                        ('pb', g_psd(tmp, True)), ('bpsk', g_psd_bpsk(tmp)), ('const', g_constelacion(tmp)))}

    def hoja(cuerpo):
        return (f'<div class="hoja"><img class="logo" src="file://{p_logo}"><div class="tit">HERRAMIENTA DE<br>EVALUACIÓN CONTINUA IV</div>'
                f'<div class="raya"></div><div class="cuerpo">{cuerpo}</div>'
                f'<div class="pie"><span>Cátedra: Comunicación de Datos</span><b>2025</b></div></div>')

    h1 = f"""<div class="tema">CÓDIGO DE LÍNEA Y MODULACIÓN</div>
<h4>Objetivos</h4><ul class="obj">
<li>Explicar las bases teóricas de la transmisión de señales, identificando los conceptos físicos y matemáticos comprendidos en un sistema de comunicación datos, para comprender su funcionamiento.</li>
<li>Describir los principales componentes (físicos y lógicos) de un sistema de comunicación de datos, distinguiendo las funciones de cada uno, a fin de poder integrarlos en un sistema de comunicación.</li>
<li>Colaborar en la conformación del entorno personal de aprendizaje del estudiante y facilitar el aprendizaje autónomo.</li>
<li>Recolectar datos para establecer una realimentación que permita mejorar el proceso de formación para alcanzar los resultados de aprendizaje esperados.</li></ul>
<h4 style="margin-top:16pt">Introducción</h4>
<p>Los alumnos deberán resolver los ejercicios y/o problemas del presente documento, introduciendo todos los pasos intermedios necesarios para su resolución incluidos los gráficos necesarios, en los casilleros editables dispuestos para tal fin. Posteriormente, deberán convertir a formato <b>PDF</b> y enviar el archivo, con el siguiente nombre omitiendo los corchetes: <b>[Apellido/s]-[Legajo]-[Curso]_HERRAMIENTA DE EVALUACIÓN CONTINUA IV</b>.<br>Ejemplo: Perez-53876-3K4_HERRAMIENTA DE EVALUACIÓN CONTINUA IV.pdf</p>
<p class="rojo"><b>IMPORTANTE:</b> Sepan entender que, de no cumplir con la fecha de entrega propuesta por el docente, el formato antes mencionado y/o la nomenclatura del archivo, este no será corregido por el docente y no habrá devolución sobre el mismo.</p>
<div class="cons">1)&nbsp; Se dispone de un tren de pulsos codificados, en el caso: a) NRZ unipolar y b) NRZ polar, en ambos casos corresponde a una fuente de datos aleatorios, cuyos 8 primeros bits son: 01110010. Se pide:</div>
<div class="sub">a)&nbsp; Grafique los 8 primeros pulsos en un diagrama amplitud-tiempo para el caso a y b.</div>
<div class="rot">Gráfica A · NRZ unipolar (1 → +V, 0 → 0 V)</div>
<img class="g" src="{g['a']}" style="width:455pt">"""
    h2 = f"""<div class="rot" style="margin-top:0">Gráfica B · NRZ polar (1 → +V, 0 → −V)</div>
<img class="g" src="{g['b']}" style="width:455pt">
<div class="sub">b)&nbsp; Esquematice la densidad espectral de potencia (PSD) de dichas señales para el caso a y b.</div>
<div class="rot">Gráfica PSD A · NRZ unipolar</div>
<div class="res">S(f) = (V²·Tb/4)·[sen(πfTb)/(πfTb)]² + (V²/4)·δ(f). El valor medio es V/2, por eso aparece el impulso en f = 0 (componente de continua). El primer nulo está en f = 1/Tb = R.</div>
<img class="g" src="{g['pa']}" style="width:440pt">
<div class="rot">Gráfica PSD B · NRZ polar</div>
<div class="res">S(f) = V²·Tb·[sen(πfTb)/(πfTb)]². Con unos y ceros igual de probables el valor medio es cero: no hay componente de continua. El primer nulo también está en f = R.</div>
<img class="g" src="{g['pb']}" style="width:440pt">"""
    h3 = f"""<div class="sub" style="margin-top:0">c)&nbsp; ¿Qué relación poseen las velocidades de transmisión y señalización en ambos casos?</div>
<div class="res">Son iguales: R [bps] = r [baudios]. Los dos códigos son binarios (M = 2) y cada pulso dura un bit, así que cada símbolo lleva un solo bit:<br>R = r · log₂M = r · log₂2 = r.<br>En los dos casos el ancho de banda al primer nulo es B = R.</div>
<div class="cons">2)&nbsp; Si el mensaje digital codificado en NRZ unipolar es: 1011010, y se modula utilizando BPSK.</div>
<div class="sub">a)&nbsp; Represente gráficamente su PSD con todos los valores correspondientes y justifique como obtuvo los valores de la gráfica.</div>
<div class="res">Duración del bit: Tb = 1 ms → R = 1/Tb = 1000 bps.<br>
Portadora: f(t) = sen(50π·10³ t) → ω = 50π·10³ rad/s → fc = ω/2π = 25 kHz.<br>
En BPSK cada bit cambia la fase de la portadora: 1 → sen(ωc t) (0°) y 0 → −sen(ωc t) (180°). Es la portadora multiplicada por el mensaje en NRZ polar, así que la PSD es la del NRZ polar corrida a fc, sin portadora (el valor medio es cero):<br>
S(f) = (A²·Tb/4)·[sen(π(f − fc)Tb)/(π(f − fc)Tb)]²<br>
Lóbulo principal: de fc − R = 24 kHz a fc + R = 26 kHz → B(BPSK) = 2R = 2 kHz (el doble del ancho de banda en banda base, B = R = 1 kHz).</div>
<div class="rot">Gráfica PSD</div>
<img class="g" src="{g['bpsk']}" style="width:440pt">"""
    h4 = f"""<div class="sub" style="margin-top:0">b)&nbsp; Si en la modulación se utiliza una portadora sinusoidal f(t) = sen (50 π 10³ t), y el Tb = 1 [ms], grafique también el diagrama de constelación y calcule la eficiencia espectral.</div>
<div class="rot">Diagrama de constelación</div>
<div class="res">Dos puntos sobre el eje en fase, a 180° uno del otro: el 1 en +A (0°) y el 0 en −A (180°).</div>
<img class="g" src="{g['const']}" style="width:230pt">
<div class="rot">Eficiencia espectral</div>
<div class="res">η = R / B(BPSK) = 1000 bps / 2000 Hz = <b>0,5 bps/Hz</b><br>(en general, para PSK con M fases y ancho de banda al primer nulo: η = log₂M / 2; con M = 2, η = 1/2).</div>"""
    html = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{HEC4_CSS % {"lib": LIB}}</style></head><body>'
            + ''.join(hoja(c) for c in (h1, h2, h3, h4)) + '</body></html>')
    ph = os.path.join(tmp, 'hec4.html'); open(ph, 'w', encoding='utf-8').write(html)
    pdf = os.path.join(tmp, 'hec4.pdf')
    subprocess.run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                    '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={pdf}', 'file://' + ph], check=True, capture_output=True)
    d = pymupdf.open(pdf)
    assert len(d) == 4, f'la HEC IV salió con {len(d)} hojas'
    return d


# ---------------------------------------------------------------- las HEC del dueño, corregidas

def hec_corregidas(origen, tmp):
    hecs = {}
    # I: la potencia a la salida de la línea y la ganancia del amplificador; el gráfico de potencia
    d = pymupdf.open(uno(origen, HEC + '01 -*-3k5_*'))
    pg = d[0]
    reescribir(pg, 'Px = 60,18 mW', None, ['Px = 60,12 mW'])
    reescribir(pg, 'dB = 10 * log ( 80mW / 60,18 mW )', 'dB = 1,23 dB', ['dB = 10 * log ( 80 mW / 60,12 mW )', 'dB = 1,24 dB'])
    cambiar_imagen(d[1], 31, g_hec1(tmp), pymupdf.Rect(72, 300, 523, 588))
    hecs['I'] = d
    # II: las senoidales, la fórmula de Fourier y su gráfico
    d = pymupdf.open(uno(origen, HEC + '02 -*-3k5_*'))
    cambiar_imagen(d[1], 32, g_hec2_senoides(tmp), pymupdf.Rect(72, 145, 521, 387))
    reescribir(d[2], 'f0 = 1/0.2', 'f(t) = 6,36', [
        'f0 = 1 / T = 1 / 0,2 µs = 5 MHz',
        'fc / f0 = 30 MHz / 5 MHz = 6 → pasan las armónicas 1, 3 y 5 (5, 15 y 25 MHz)',
        '',
        'A1 = 4 · 5 V / π = 6,37 V',
        'A3 = 4 · 5 V / (3 · π) = 2,12 V',
        'A5 = 4 · 5 V / (5 · π) = 1,27 V',
        '',
        'f(t) = 6,37·sen(2π·5 MHz·t) + 2,12·sen(2π·15 MHz·t) + 1,27·sen(2π·25 MHz·t)  [V]'])
    cambiar_imagen(d[2], 41, g_hec2_espectro(tmp), pymupdf.Rect(72, 312, 540, 628))
    hecs['II'] = d
    hecs['III'] = pymupdf.open(uno(origen, HEC + '03 -*-3k5_*'))
    hecs['IV'] = hec4(origen, tmp)
    # V: 1a con el paso de cuantificación; 1b es el ancho de banda
    d = pymupdf.open(uno(origen, HEC + '05 -*-3k5_*'))
    reescribir(d[0], 'Luego, el error absoluto', 'Error máximo = A / Niveles', [
        'Luego, el paso de cuantificación es el rango total de la señal (de −5 V a +5 V) dividido por la cantidad de',
        'niveles, y el error máximo es la mitad del paso:',
        'Δ = 2A / Niveles = 10 V / 256 = 0,0390625 V = 39,06 mV',
        'Error máximo = Δ / 2 = 0,01953125 V'])
    reescribir(d[1], 'Para determinar el error absoluto', '0,01953125 V * 1000', [
        'La señal es V(t) = 5 sen(10⁴ t): la pulsación es ω = 10.000 rad/s, entonces la frecuencia es:',
        'f = ω / 2π = 10.000 / 2π = 1591,5 Hz',
        '',
        'El ancho de banda de la señal digitalizada es la frecuencia de la señal por la cantidad de bits:',
        'B_pcm = f * n = 1591,5 Hz * 8 = 12.732 Hz ≈ 12,73 kHz'])
    hecs['V'] = d
    # VI: c) con el margen de 20 dB; d) con la curvatura de la Tierra; los gráficos
    d = pymupdf.open(uno(origen, HEC + '06 -*-3k5_*'))
    pg = d[1]
    r = zona(pg, 'Las alturas de las antenas son correctas'); tapar(pg, [r + (-1, -1, 1, 1)])
    reescribir(pg, 'Margen de desvanecimiento 16,7', 'El sistema es operativo dentro', [
        'Margen de desvanecimiento 16,7 dB < 20 dB, que es el margen que tiene que tener un enlace para ser estable.',
        'El sistema no es operativo dentro de las condiciones estándar: la señal llega (−73,3 dBm > −90 dBm), pero le faltan 3,3 dB de margen.'])
    cambiar_imagen(pg, 25, g_hec6_enlace(tmp), pymupdf.Rect(72, 528, 523, 752))
    pg = d[2]
    y = _buscar(pg, 'Justifique:').y1
    reescribir(pg, 'Datos', 'Las alturas están bien', [
        '**Datos**',
        'Alturas: TX = 70 m, RX = 90 m. Distancia: 70 km (35 km hasta la mitad). Frecuencia: 2,4 GHz.',
        '**1. Línea de vista (horizonte de radio)**',
        'd = √(17 · 70) + √(17 · 90) = 34,5 km + 39,1 km = 73,6 km > 70 km → hay línea de vista, pero casi rasante.',
        '**2. Primera zona de Fresnel en la mitad del trayecto**',
        'F1 = 17,32 · √(d1 · d2 / (f · d)) = 17,32 · √(35 · 35 / (2,4 · 70)) = 46,8 m → hay que despejar 0,6 · F1 = 28 m.',
        '**3. Despeje en la mitad, con la curvatura de la Tierra**',
        'La Tierra se levanta en el centro h = d1 · d2 / 17 = 35 · 35 / 17 = 72 m (sale de la misma fórmula del horizonte de radio).',
        'Altura del rayo en el centro: (70 + 90) / 2 = 80 m → despeje real = 80 − 72 = 8 m, y hacen falta 28 m.',
        '**Conclusión**',
        'Las alturas **no están bien calculadas**: hay línea de vista, pero en el centro del enlace la Tierra tapa gran parte de la 1ª zona '
        'de Fresnel. Para despejar el 60 %, el rayo tiene que pasar a 72 + 28 = 100 m sobre el centro: las dos alturas tienen que sumar '
        'unos 200 m (por ejemplo, 90 m y 110 m).'], desde=y, salto=10.6)
    cambiar_imagen(pg, 28, g_hec6_perfil(tmp), pymupdf.Rect(72, 338, 534, 640))
    hecs['VI'] = d
    # VII: el cociente del CRC y la división
    d = pymupdf.open(uno(origen, HEC + '07 -*-3k5_*'))
    pg = d[2]
    filas, coc, resto = division_mod2('01101011000', '1011')
    assert (coc, resto) == ('1111010', '110'), (coc, resto)
    reescribir(pg, '01101011000 / 1011', None, [f'01101011000 ÷ 1011 (división módulo 2) = {coc}, con resto R(x) = {resto}'])
    r = _buscar(pg, 'Respuesta: La palabra')
    tam = estilo_de(pg, r)[0]
    base = escribir(pg, r.x0, r.y1 + 30, ['**División paso a paso** (cada resta es un XOR):'], tam)
    escribir(pg, r.x0 + 10, base + 6, filas, 9.5, 'mono', salto=12.5)
    hecs['VII'] = d
    return hecs


TEMAS = {'I': 'Cálculo de atenuación de señales', 'II': 'Análisis de señales y teoría de la información',
         'III': 'Capacidad de canal', 'IV': 'Código de línea y modulación', 'V': 'PCM y multiplexación',
         'VI': 'Cálculo de radioenlaces', 'VII': 'Perturbaciones en el canal y control de errores'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--origen', required=True, help='la carpeta del ZIP de COM')
    origen = ap.parse_args().origen
    with tempfile.TemporaryDirectory() as tmp:
        hecs = hec_corregidas(origen, tmp)
        out, toc = pymupdf.open(), []
        for k in ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII'):
            toc.append([1, f'HEC {k} · {TEMAS[k]}', len(out) + 1])
            out.insert_pdf(hecs[k])
        limpiar(out, 'Comunicación de Datos · Herramientas de evaluación continua I a VII, resueltas', toc)
        guardar(out, 'herramientas-de-evaluacion-continua.pdf')

        for patron, nombre, titulo in ((LAB + '*-3k5_*CABLES UTP*', 'laboratorio-armado-de-cables-utp.pdf', 'Laboratorio de armado de cables UTP, resuelto'),
                                       (LAB + '*-3k5_*PAQUETES*', 'laboratorio-analisis-de-paquetes.pdf', 'Laboratorio de análisis de paquetes con Wireshark, resuelto')):
            d = pymupdf.open(uno(origen, patron)); tapar_renglones(d)
            limpiar(d, 'Comunicación de Datos · ' + titulo); guardar(d, nombre)

        d = pymupdf.open(uno(origen, LAB + '*/*-3k5_*WLAN*'))
        guia = pymupdf.open(uno(origen, LAB + '*/*Complementario*'))
        n = len(d); d.insert_pdf(guia); tapar_renglones(d)
        limpiar(d, 'Comunicación de Datos · Laboratorio WLAN, resuelto, y guía de configuración',
                [[1, 'Laboratorio WLAN (resuelto)', 1], [1, 'Guía: instalación y configuración de una WLAN', n + 1]])
        guardar(d, 'laboratorio-wlan.pdf')

        shutil.copy(uno(origen, LAB + 'CableUTP.docx'), os.path.join(tmp, 'tp.docx'))
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, os.path.join(tmp, 'tp.docx')],
                       check=True, capture_output=True)
        d = pymupdf.open(os.path.join(tmp, 'tp.pdf'))
        pg = d[0]
        curso = _buscar(pg, '3K5')
        tapar(pg, [pymupdf.Rect(0, curso.y1 + 4, pg.rect.width, pg.rect.height - 40)])
        partes = [(t, next(i for i, q in enumerate(d) if q.search_for(t))) for t in ('Primera Parte', 'Segunda Parte', 'Tercera Parte')]
        limpiar(d, 'Comunicación de Datos · Trabajo práctico de cableado estructurado, resuelto',
                [[1, n, i + 1] for n, (_, i) in zip(('Primera parte: oficinas en una planta', 'Segunda parte: edificio de 4 pisos',
                                                     'Tercera parte: dos edificios interconectados'), partes)])
        guardar(d, 'trabajo-practico-cableado-estructurado.pdf')


if __name__ == '__main__':
    main()
