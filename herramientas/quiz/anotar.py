"""Anotaciones «a mano» sobre PDF: resaltador, letra manuscrita, flechas, círculos y números de paso.

Cada hoja del PDF nuevo tiene un fondo (una hoja de un PDF, una imagen, o una hoja de cuaderno en blanco) y encima
una capa con las anotaciones. La capa se dibuja en HTML (letra Caveat, SVG para flechas y círculos) y Chromium la
imprime con el fondo transparente; después pymupdf la pega arriba de la hoja. Así el texto original sigue siendo
texto (se puede buscar y copiar) y lo anotado se ve distinto, como escrito por alguien.

Todas las medidas van en puntos (pt), con el origen arriba a la izquierda de la hoja nueva.
"""
import html, math, os, random, subprocess, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.path.join(AQUI, 'fuentes-mano')

AZUL, ROJO, VERDE, GRIS = '#1d4ed8', '#dc2626', '#15803d', '#64748b'
AMARILLO, VERDE_R, CELESTE_R, ROSA_R = '#fde96b', '#a7f3c0', '#a5e0fb', '#fbc4e2'

CSS = """
@font-face { font-family: Mano; src: url('file://%(f)s/caveat-latin-500-normal.woff2'); font-weight: 400 600; }
@font-face { font-family: Mano; src: url('file://%(f)s/caveat-latin-700-normal.woff2'); font-weight: 700; }
html, body { margin: 0; padding: 0; background: transparent; }
.hoja { position: relative; break-after: page; }
.hoja:last-child { break-after: auto; }
.n { position: absolute; font-family: Mano; line-height: 1.08; color: #1d4ed8; }
.n b { font-weight: 700; }
.n u { text-decoration: none; background: rgba(253,224,71,.55); border-radius: 2pt; padding: 0 1pt; }
.n i { font-style: normal; color: #dc2626; }
.n .v { color: #15803d; }
.n ul { margin: 0; padding-left: 1em; } .n li { margin: 0 0 .12em; }
.n ol { margin: 0; padding-left: 1.2em; } .n ol li::marker { font-weight: 700; }
.hl { position: absolute; mix-blend-mode: multiply; border-radius: 2pt 6pt 3pt 7pt; }
.velo { position: absolute; background: rgba(255,255,255,.62); }
svg.capa { position: absolute; left: 0; top: 0; overflow: visible; }
"""


class Hoja:
    """fondo: None (hoja de cuaderno), ('pdf', doc, n_hoja, (x, y, escala)) o ('img', bytes, (x, y, ancho)).
    cuaderno=True dibuja renglones; margen_cuaderno=(x0, x1) los dibuja solo en esa franja (el margen de apuntes)."""

    def __init__(self, ancho, alto, fondo=None, cuaderno=False, margen=None):
        self.W, self.H, self.fondo, self.cuaderno, self.margen = ancho, alto, fondo, cuaderno, margen
        self.capa, self.svg, self.marcas = [], [], []
        self._r = random.Random(int(ancho * 7 + alto))

    # ── piezas ──
    def nota(self, x, y, texto, tam=15, ancho=None, color=AZUL, rot=0, peso=500, alinear='left'):
        w = f'width:{ancho}pt;' if ancho else 'white-space:nowrap;'
        self.capa.append(f'<div class="n" style="left:{x}pt;top:{y}pt;{w}font-size:{tam}pt;color:{color};font-weight:{peso};'
                         f'transform:rotate({rot}deg);transform-origin:0 0;text-align:{alinear}">{texto}</div>')
        return self

    def titulo(self, x, y, texto, tam=26, color=AZUL, ancho_linea=None):
        self.nota(x, y, texto, tam, color=color, peso=700)
        largo = ancho_linea or len(html.unescape(_sin_tags(texto))) * tam * .42
        self.garabato(x, y + tam * 1.12, largo, color='#38bdf8')
        return self

    def garabato(self, x, y, largo, color='#38bdf8'):
        """el subrayado con rayitas de los apuntes"""
        r, d, xx = self._r, [], x
        while xx < x + largo:
            d.append(f'M{xx:.1f},{y + r.uniform(-.6, .6):.1f} l{r.uniform(3, 5):.1f},{-r.uniform(2.5, 4):.1f}')
            xx += r.uniform(4.5, 7)
        self.svg.append(f'<path d="{" ".join(d)}" stroke="{color}" stroke-width="1.1" stroke-linecap="round" fill="none"/>')

    def resaltar(self, rects, color=AMARILLO, extra=1.5):
        """resaltador: se dibuja con pymupdf en modo «multiplicar», así el texto de abajo se sigue viendo negro"""
        r = self._r
        for (x0, y0, x1, y1) in rects:
            j = lambda: r.uniform(-.8, .8)
            self.marcas.append(((x0 - extra + j(), y0 - .6 + j() * .5), (x1 + extra + j(), y0 - .6 + j() * .5),
                                (x1 + extra + j(), y1 + .8 + j() * .5), (x0 - extra + j(), y1 + .8 + j() * .5), color))
        return self

    def velo(self, rect):
        """aclara lo que no hace falta leer"""
        x0, y0, x1, y1 = rect
        self.capa.append(f'<div class="velo" style="left:{x0}pt;top:{y0}pt;width:{x1 - x0}pt;height:{y1 - y0}pt"></div>')
        return self

    def circulo(self, rect, color=ROJO, ancho=1.5, holgura=5):
        x0, y0, x1, y1 = rect
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + holgura, (y1 - y0) / 2 + holgura
        r = self._r
        pts = []
        a0 = r.uniform(0, math.pi * 2)
        for k in range(0, 38):
            a = a0 + k / 36 * math.pi * 2 * 1.06
            f = 1 + r.uniform(-.025, .025) + (k / 36) * .05
            pts.append((cx + math.cos(a) * rx * f, cy + math.sin(a) * ry * f))
        d = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts)
        self.svg.append(f'<path d="{d}" stroke="{color}" stroke-width="{ancho}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        return self

    def caja(self, rect, color=ROJO, ancho=1.4):
        """un rectángulo hecho a mano (para marcar una zona)"""
        x0, y0, x1, y1 = rect
        r = self._r
        j = lambda: r.uniform(-1.4, 1.4)
        d = (f'M{x0 + j():.1f},{y0 + j():.1f} L{x1 + j():.1f},{y0 + j():.1f} L{x1 + j():.1f},{y1 + j():.1f} '
             f'L{x0 + j():.1f},{y1 + j():.1f} Z')
        self.svg.append(f'<path d="{d}" stroke="{color}" stroke-width="{ancho}" fill="none" stroke-linejoin="round" stroke-dasharray="{"6 3" if ancho < 1.2 else "none"}"/>')
        return self

    def flecha(self, x1, y1, x2, y2, color=ROJO, curva=.18, ancho=1.4):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        cx, cy = mx - dy * curva, my + dx * curva
        self.svg.append(f'<path d="M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" stroke="{color}" stroke-width="{ancho}" fill="none" stroke-linecap="round"/>')
        ang = math.atan2(y2 - cy, x2 - cx)
        for s in (-1, 1):
            a = ang + math.pi - s * .42
            self.svg.append(f'<path d="M{x2:.1f},{y2:.1f} l{math.cos(a) * 8:.1f},{math.sin(a) * 8:.1f}" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round"/>')
        return self

    def llave(self, x, y0, y1, color=AZUL, lado=1):
        """una llave «}» (lado=1) o «{» (lado=-1) que agrupa de y0 a y1"""
        m, w = (y0 + y1) / 2, 7 * lado
        d = f'M{x},{y0} q{w},0 {w},8 L{x + w},{m - 6} q0,6 {w},6 q{-w},0 {-w},6 L{x + w},{y1 - 8} q0,8 {-w},8'
        self.svg.append(f'<path d="{d}" stroke="{color}" stroke-width="1.4" fill="none" stroke-linecap="round"/>')
        return self

    def numero(self, x, y, n, color=AZUL, tam=15):
        """número de paso en un círculo, como «①»"""
        self.circulo((x - tam * .32, y - tam * .32, x + tam * .32, y + tam * .32), color, 1.3, 0)
        self.nota(x - tam * .26 * len(str(n)), y - tam * .62, str(n), tam, color=color, peso=700)
        return self

    def tilde(self, x, y, color=VERDE):
        self.svg.append(f'<path d="M{x},{y} l4,5 l9,-12" stroke="{color}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        return self

    def linea_mano(self, x1, y1, x2, y2, color=ROJO, ancho=1.3):
        self.svg.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round"/>')
        return self

    # ── html de la capa ──
    def html(self, i):
        svg = f'<svg class="capa" width="{self.W}pt" height="{self.H}pt" viewBox="0 0 {self.W} {self.H}">{"".join(self.svg)}</svg>'
        return f'<div class="hoja" style="page:h{i};width:{self.W}pt;height:{self.H}pt">{"".join(self.capa)}{svg}</div>'


def _sin_tags(s):
    import re
    return re.sub('<[^>]+>', '', s)


def _cuaderno(pg, franja=None):
    """renglones celestes y el margen rojo (con pymupdf, debajo de todo), en toda la hoja o solo en la franja de apuntes"""
    import pymupdf
    W, H = pg.rect.width, pg.rect.height
    x0, x1 = (0, W) if franja is None else franja
    pg.draw_rect(pymupdf.Rect(x0, 0, x1, H), color=None, fill=(1, .996, .969), overlay=False)
    for y in range(70, int(H) - 20, 22):
        pg.draw_line((x0, y), (x1, y), color=(.75, .86, .996), width=.6)
    xm = x0 + 46 if franja is None else x0 + 4
    pg.draw_line((xm, 0), (xm, H), color=(.988, .647, .647), width=.9)


def _marcador(pg, marcas):
    """agrega a la hoja un contenido con los resaltados en modo Multiply (encima del fondo, debajo de la capa)"""
    doc, H = pg.parent, pg.rect.height
    gs = '<</Type/ExtGState/BM/Multiply/ca 1/CA 1>>'
    t, v = doc.xref_get_key(pg.xref, 'Resources')
    rx, pre = (int(v.split()[0]), '') if t == 'xref' else (pg.xref, 'Resources/')
    t2, v2 = doc.xref_get_key(rx, pre + 'ExtGState')
    if t2 == 'xref':
        doc.xref_set_key(int(v2.split()[0]), 'GSmarca', gs)
    else:
        doc.xref_set_key(rx, pre + 'ExtGState/GSmarca', gs)
    ops = ['q /GSmarca gs']
    for *pts, color in marcas:
        c = color.lstrip('#'); rgb = ' '.join(f'{int(c[k:k + 2], 16) / 255:.3f}' for k in (0, 2, 4))
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = pts
        ops.append(f'{rgb} rg {ax:.2f} {H - ay:.2f} m {bx:.2f} {H - by:.2f} l {cx:.2f} {H - cy:.2f} l {dx:.2f} {H - dy:.2f} l h f')
    ops.append('Q')
    xref = doc.get_new_xref()
    doc.update_object(xref, '<<>>')
    doc.update_stream(xref, '\n'.join(ops).encode())
    conts = pg.get_contents()
    doc.xref_set_key(pg.xref, 'Contents', '[' + ' '.join(f'{c} 0 R' for c in conts + [xref]) + ']')


def chromium():
    for c in ('/opt/pw-browsers/chromium', 'chromium', 'chromium-browser', 'google-chrome'):
        if os.path.exists(c) or subprocess.run(['which', c], capture_output=True).returncode == 0:
            return c
    import glob
    g = sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux/chrome'))
    return g[-1] if g else 'chromium'


def armar(hojas, destino, titulo):
    """arma el PDF: el fondo de cada hoja y encima su capa de anotaciones"""
    import pymupdf
    paginas = ''.join(f'@page h{i} {{ size: {h.W}pt {h.H}pt; margin: 0; }}\n' for i, h in enumerate(hojas))
    doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS % {"f": FUENTES}}{paginas}</style></head>'
           f'<body>{"".join(h.html(i) for i, h in enumerate(hojas))}</body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'capa.html'); open(p, 'w', encoding='utf-8').write(doc)
        crudo = os.path.join(tmp, 'capa.pdf')
        subprocess.run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + p], check=True, capture_output=True)
        capa = pymupdf.open(crudo)
        assert len(capa) == len(hojas), f'la capa salió con {len(capa)} hojas y son {len(hojas)}'
        out = pymupdf.open()
        for i, h in enumerate(hojas):
            pg = out.new_page(width=h.W, height=h.H)
            if h.fondo is None or h.cuaderno:
                _cuaderno(pg)
            elif h.margen:
                _cuaderno(pg, h.margen)
            if h.fondo and h.fondo[0] == 'pdf':
                _, src, n, (x, y, k) = h.fondo
                r = src[n].rect
                pg.show_pdf_page(pymupdf.Rect(x, y, x + r.width * k, y + r.height * k), src, n)
            elif h.fondo and h.fondo[0] == 'img':
                _, datos, (x, y, w) = h.fondo
                pix = pymupdf.Pixmap(datos)
                pg.insert_image(pymupdf.Rect(x, y, x + w, y + w * pix.height / pix.width), stream=datos)
            if h.marcas:
                _marcador(pg, h.marcas)
            pg.show_pdf_page(pg.rect, capa, i, overlay=True)
        out.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        out.del_xml_metadata()
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        out.save(destino, garbage=4, deflate=True)
        return len(out)


def buscar(pagina, frase, cual=None):
    """rectángulos (uno por renglón) donde aparece la frase en una hoja de pymupdf"""
    rs = pagina.search_for(frase)
    if not rs:
        raise ValueError(f'no encontré «{frase}»')
    if cual is not None:
        rs = [rs[cual]]
    return [(r.x0, r.y0, r.x1, r.y1) for r in rs]


def caja_de(rects):
    return (min(r[0] for r in rects), min(r[1] for r in rects), max(r[2] for r in rects), max(r[3] for r in rects))
