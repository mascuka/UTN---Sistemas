#!/usr/bin/env python3
"""Física 2: los parciales en papel, resueltos a mano encima.

Cada examen es una página del alto que haga falta: arriba la hoja pasada en limpio (el encabezado y las consignas como las entregó
la cátedra, con las figuras redibujadas), con lo que entra resuelto a mano en azul debajo de cada ítem y el resaltador en lo que pide
la consigna; abajo, después de la línea punteada, el desarrollo: las cuentas, los circuitos reducidos y las figuras con los vectores.
Los enunciados salen de fotos con el nombre del alumno: no se publican, acá van transcriptos. Las cuentas se comprueban al correr el script.

Salida (un PDF por examen):
  material/fisica-2/p1/parciales/parcial-teorico-2024-resuelto.pdf         1º parcial teórico 2024 (2K10)
  material/fisica-2/p1/parciales/repaso-1er-parcial-2024-resuelto.pdf      repaso que dio la cátedra (2K10, 2024)
  material/fisica-2/p1/parciales/parcial-practico-2022-resuelto.pdf        1º parcial práctico 21/06/2022 (2K7)
  material/fisica-2/p2/parciales/parcial-2024-resuelto.pdf                 2º parcial 2024 (2K10)
  material/fisica-2/p2/parciales/recuperatorio-2024-resuelto.pdf           recuperatorio del 2º parcial 2024
  material/fisica-2/p2/parciales/repaso-2do-parcial-2024-resuelto.pdf      ejercicios tipo 2º parcial (2K10, 2024)
Desde la raíz: python3 herramientas/quiz/fisica2_parciales.py [parte del nombre, para armar solo ese]   (necesita Chromium y pymupdf)
"""
import math, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import am2_parciales as P2          # noqa: E402  (las piezas de siempre: fracciones, desarrollo, mano)
import ssl_papel as SP              # noqa: E402
import anotar as A                  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'fisica-2')
F, m, desarrollo, dev_mano, ATRAS = P2.F, P2.m, P2.desarrollo, P2.dev_mano, P2.ATRAS
AZUL = P2.AZUL

CSS = P2.CSS + """
.hj.srf { font-family: 'DejaVu Serif', 'Bitstream Charter', serif; font-size: 10.4pt; line-height: 1.38; }
.hj.ari { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 11pt; line-height: 1.45; }
.hj.cal { font-family: Carlito, Calibri, sans-serif; font-size: 11.2pt; line-height: 1.3; }
.hj .utn { display: grid; grid-template-columns: 58pt 1fr 90pt; align-items: center; margin: 0 0 4pt; }
.hj .utn img { width: 26pt; margin-left: 14pt; }
.hj .utn .u1 { font-weight: 700; font-size: 11pt; text-align: center; }
.hj .utn .u2 { font-weight: 700; font-size: 11pt; text-align: center; margin-top: 2pt; }
.hj .datos2 { display: grid; grid-template-columns: 1fr 1fr; row-gap: 7pt; border-top: .8pt solid #000; border-bottom: .8pt solid #000; padding: 7pt 2pt 5pt; margin: 2pt 0 10pt; font-weight: 700; font-size: 10.4pt; }
.hj .datos2 .d { text-align: right; } .hj .datos2.ital span { font-style: italic; font-weight: 400; }
.hj .notas { border-collapse: collapse; font-size: 8.5pt; margin-left: auto; }
.hj .notas td { border: .7pt solid #000; width: 22pt; height: 11pt; padding: 0 3pt; }
.hj .c { margin: 0 0 9pt; break-inside: avoid; }
.hj .c > p { margin: 0 0 3pt; padding-left: 16pt; text-indent: -16pt; }
.hj .c .i { margin: 2pt 0 2pt 18pt; padding-left: 15pt; text-indent: -15pt; }
.hj .c .i2 { margin: 2pt 0 2pt 44pt; padding-left: 22pt; text-indent: -22pt; }
.hj .con { display: flex; gap: 10pt; align-items: flex-start; }
.hj .con > .tx { flex: 1; min-width: 0; }
.hj .con > .fg { flex: 0 0 auto; }
.hj .sub { text-decoration: underline; }
.hj .mano.r { margin: 1pt 0 4pt 34pt; font-size: 14.5pt; }
.hj .mano.r.ch { margin-left: 50pt; }
.hj .tit2 { text-align: center; font-weight: 700; text-decoration: underline; margin: 0 0 14pt; font-size: 11.4pt; }
.hj .cab22 { display: grid; grid-template-columns: 1fr auto; row-gap: 9pt; margin: 0 0 12pt; }
.hj table.iram { border-collapse: collapse; font-family: 'Liberation Sans', sans-serif; font-size: 6.2pt; line-height: 1.1; text-indent: 0; }
.hj table.iram td { border: .5pt solid #000; padding: 1pt 2pt; text-align: center; }
.hj table.iram tr.h td { background: #6b4f2a; color: #fff; font-weight: 700; }
.hj .iramcab { font-family: 'Liberation Sans', sans-serif; font-size: 6.4pt; line-height: 1.25; margin-bottom: 2pt; }
.hj .nota22 { margin-top: 14pt; font-size: 10.6pt; }
.hj .nota22 p { margin: 6pt 0; }
svg text { font-family: 'Liberation Sans', Arial, sans-serif; }
svg .mn { font-family: Mano; fill: #1d4ed8; }
.dev .c .mano { font-size: 14pt; }
"""
MANO_SVG = f'style="font-family:Mano" fill="{AZUL}"'   # con style: el CSS de svg text le gana a los atributos


def mano(t, ch=False): return f'<div class="mano r{" ch" if ch else ""}">{t}</div>'
def circ(t): return f'<span class="circ">{t}</span>'
def u(t): return f'<span class="sub">{t}</span>'
def vec(t): return f'<span style="position:relative;text-indent:0">{t}<span style="position:absolute;left:0;right:0;top:-.62em;text-align:center;font-size:.8em;text-indent:0">→</span></span>'


# ───────────────────────── circuitos y figuras en SVG ─────────────────────────
class Svg:
    """dibujo chico con líneas, resistencias, capacitores, pilas, nodos y texto; trazo negro, lo de la mano en azul"""
    def __init__(s, w, h): s.w, s.h, s.o = w, h, []

    def l(s, *p, dash=False, w=1.3, color='#111'):
        pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)
        d = ' stroke-dasharray="4 3"' if dash else ''
        s.o.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>')

    def t(s, x, y, txt, a='middle', fs=9.5, b=False, color='#111', it=False, mano=False, rot=0):
        st = (f' {MANO_SVG} font-size="{fs + 4}"' if mano else f' font-size="{fs}" fill="{color}"') + (' font-weight="700"' if b else '') + (' font-style="italic"' if it else '')
        r = f' transform="rotate({rot} {x} {y})"' if rot else ''
        s.o.append(f'<text x="{x}" y="{y}" text-anchor="{a}"{st}{r}>{txt}</text>')

    def nodo(s, x, y, r=2.5): s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>')
    def borne(s, x, y): s.o.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fff" stroke="#111" stroke-width="1.1"/>')

    def _dir(s, x1, y1, x2, y2):
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        return ux, uy, -uy, ux, (x1 + x2) / 2, (y1 + y2) / 2

    def res(s, x1, y1, x2, y2, L=30, Am=5):
        ux, uy, nx, ny, cx, cy = s._dir(x1, y1, x2, y2)
        a = (cx - ux * L / 2, cy - uy * L / 2); b = (cx + ux * L / 2, cy + uy * L / 2)
        pts = [(x1, y1), a] + [(a[0] + ux * L * (2 * k + 1) / 12 + nx * Am * (-1) ** k, a[1] + uy * L * (2 * k + 1) / 12 + ny * Am * (-1) ** k) for k in range(6)] + [b, (x2, y2)]
        s.l(*pts)

    def cap(s, x1, y1, x2, y2, g=3.2, Lp=9):
        ux, uy, nx, ny, cx, cy = s._dir(x1, y1, x2, y2)
        s.l((x1, y1), (cx - ux * g, cy - uy * g)); s.l((cx + ux * g, cy + uy * g), (x2, y2))
        for sg in (-1, 1):
            px, py = cx + sg * ux * g, cy + sg * uy * g
            s.l((px - nx * Lp, py - ny * Lp), (px + nx * Lp, py + ny * Lp), w=2.6)

    def pila(s, x1, y1, x2, y2, g=3):
        """la placa larga (el +) del lado de (x1, y1)"""
        ux, uy, nx, ny, cx, cy = s._dir(x1, y1, x2, y2)
        s.l((x1, y1), (cx - ux * g, cy - uy * g)); s.l((cx + ux * g, cy + uy * g), (x2, y2))
        px, py = cx - ux * g, cy - uy * g; s.l((px - nx * 11, py - ny * 11), (px + nx * 11, py + ny * 11), w=1.3)
        px, py = cx + ux * g, cy + uy * g; s.l((px - nx * 5.5, py - ny * 5.5), (px + nx * 5.5, py + ny * 5.5), w=3)

    def medidor(s, x, y, letra, r=10):
        s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#111" stroke-width="1.2"/>')
        s.t(x, y + 3.5, letra, fs=9, b=True)

    def flecha(s, x1, y1, x2, y2, color='#111', w=1.3, cab=6):
        ux, uy, nx, ny, _, _ = s._dir(x1, y1, x2, y2)
        s.l((x1, y1), (x2, y2), color=color, w=w)
        s.o.append(f'<polygon points="{x2},{y2} {x2 - ux * cab + nx * cab * .45:.1f},{y2 - uy * cab + ny * cab * .45:.1f} {x2 - ux * cab - nx * cab * .45:.1f},{y2 - uy * cab - ny * cab * .45:.1f}" fill="{color}"/>')

    def punto_saliente(s, x, y, r=5, color='#111'):
        s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{color}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="1.4" fill="{color}"/>')

    def raw(s, h): s.o.append(h)

    def svg(s, ancho=None):
        return f'<svg viewBox="0 0 {s.w} {s.h}" width="{ancho or s.w}" xmlns="http://www.w3.org/2000/svg">' + ''.join(s.o) + '</svg>'


def fig_pv_teorico(resuelto=False):
    g = Svg(178, 140)
    X = lambda v: 52 + v * 26              # 1 m³ = 26 px
    Y = lambda p: 120 - p * 11             # 1 kPa = 11 px
    g.flecha(44, 125, 176, 125); g.flecha(48, 130, 48, 6)
    g.t(54, 10, 'P', fs=9); g.t(174, 136, 'V', fs=9)
    g.l(*[(X(v), Y(8 / v)) for v in [1 + i * 0.05 for i in range(61)]], w=1.4)
    g.l((X(1), Y(8)), (X(1), Y(2)), w=1.4); g.l((X(1), Y(2)), (X(4), Y(2)), w=1.4)
    g.l((48, Y(8)), (X(1), Y(8)), dash=True, w=.8); g.l((48, Y(2)), (X(1), Y(2)), dash=True, w=.8)
    g.l((X(1), Y(2)), (X(1), 125), dash=True, w=.8); g.l((X(4), Y(2)), (X(4), 125), dash=True, w=.8)
    for n_, (x, y) in (('1', (X(1) + 10, Y(8) - 5)), ('2', (X(1) + 9, Y(2) + 12)), ('3', (X(4) + 7, Y(2) - 8))):
        g.raw(f'<circle cx="{x}" cy="{y - 3}" r="6" fill="#fff" stroke="#111" stroke-width=".9"/>'); g.t(x, y, n_, fs=8)
    g.t(45, Y(8) + 3, 'Pi=?', a='end', fs=7.5); g.t(45, Y(2) + 3, 'Pf=2KPa', a='end', fs=7.5)
    g.t(X(1), 135, 'Vi 1m³', fs=7); g.t(X(4) - 4, 135, 'Vf 4m³', fs=7)
    if resuelto:
        g.t(X(1) + 20, Y(8) + 1, '= 8 kPa', a='start', fs=9, mano=True)
        g.flecha(X(1) - 7, Y(5.6), X(1) - 7, Y(4.4), color=AZUL, w=1)
        g.flecha(X(2.3), Y(2) - 5, X(2.9), Y(2) - 5, color=AZUL, w=1)
    return g.svg(178 if not resuelto else 220)


def fig_cargas():
    g = Svg(260, 80)
    g.raw('<circle cx="30" cy="40" r="9" fill="#fff" stroke="#111"/>'); g.t(30, 44, '+q', fs=9, b=True)
    g.raw('<circle cx="230" cy="40" r="9" fill="#fff" stroke="#111"/>'); g.t(230, 44, '−q', fs=9, b=True)
    g.l((39, 40), (221, 40), dash=True, w=.7); g.nodo(130, 40, 2)
    g.t(130, 58, 'M', fs=8); g.t(80, 34, '7,5 cm', fs=7.5); g.t(180, 34, '7,5 cm', fs=7.5)
    g.flecha(130, 22, 175, 22, color=AZUL, w=1.6); g.t(152, 16, 'E₊ y E₋ (los dos →)', fs=8, mano=True)
    g.flecha(130, 70, 92, 70, color=AZUL, w=1.6); g.t(108, 79, 'F sobre e⁻', fs=8, mano=True)
    return g.svg(270)


def fig_pelota():
    g = Svg(150, 120)
    g.l((20, 8), (130, 8), w=1.2); g.l((70, 8), (70, 112), dash=True, w=.8)
    ang = math.radians(35); L = 92
    bx, by = 70 + L * math.sin(ang), 8 + L * math.cos(ang)
    g.l((70, 8), (bx, by - 6), w=1); g.raw(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="6" fill="#fff" stroke="#111"/>')
    g.raw(f'<path d="M70,30 A22,22 0 0,0 {70 + 22 * math.sin(ang):.1f},{8 + 22 * math.cos(ang):.1f}" fill="none" stroke="#111" stroke-width=".8"/>')
    g.t(78, 36, 'θ', fs=9)
    for k in range(4):
        x0, y0 = 10 + k * 8, 104 - k * 16
        g.flecha(x0, y0, x0 + 96, y0 - 58, w=.9, cab=5)
    g.t(122, 95, 'E', fs=9)
    return g.svg(150)


def fig_pv_rect():
    g = Svg(250, 152)
    X = lambda v: 40 + v * 25
    Y = lambda p: 130 - p * 1.25
    g.flecha(30, 135, 214, 135); g.flecha(34, 140, 34, 6)
    g.t(40, 12, 'P[Kpa]', a='start', fs=8.5)
    g.raw(f'<rect x="{X(2)}" y="{Y(90)}" width="{X(6) - X(2)}" height="{Y(20) - Y(90)}" fill="none" stroke="#111" stroke-width="1.3"/>')
    for p in (20, 90): g.l((34, Y(p)), (X(2), Y(p)), dash=True, w=.8); g.t(28, Y(p) + 3, str(p), a='end', fs=8.5)
    for v in (2, 6): g.l((X(v), Y(20)), (X(v), 135), dash=True, w=.8); g.t(X(v), 148, str(v), fs=8.5)
    g.t(248, 148, 'V[10⁻³ m³]', a='end', fs=8)
    for n_, x, y in (('a', X(2) - 6, Y(20) + 11), ('b', X(2) - 6, Y(90) - 4), ('c', X(6) + 6, Y(90) - 4), ('d', X(6) + 6, Y(20) + 11)):
        g.t(x, y, n_, fs=9, b=True, it=True)
    return g.svg(240)


def fig_circ_p2_2024(resuelto=False):
    g = Svg(300, 262 if resuelto else 228)
    yA, xA, xB = 100, 140, 240
    g.res(20, 200, 20, yA); g.t(30, 155, 'R1=2Ω', a='start', fs=8.5)
    g.res(20, yA, 112, yA); g.t(66, yA + 16, 'R2=4Ω', fs=8.5)
    g.l((20, yA), (20, 60), (54, 60)); g.l((78, 60), (112, 60), (112, yA)); g.medidor(66, 60, 'V')
    g.nodo(20, yA); g.nodo(112, yA); g.l((112, yA), (xA, yA)); g.nodo(xA, yA)
    g.l((xA, yA), (xA, 25)); g.res(xA, 25, xB, 25); g.t(190, 42, 'R3=6Ω', fs=8.5)
    g.l((xB, 25), (xB, 47)); g.medidor(xB, 57, 'A'); g.l((xB, 67), (xB, yA))
    g.res(xA, yA, xB, yA); g.t(190, yA - 9, 'R4=6Ω', fs=8.5); g.nodo(xB, yA)
    g.l((xA, yA), (xA, 168)); g.res(xA, 168, xB, 168); g.t(190, 186, 'R5=3Ω', fs=8.5)
    g.res(xB, yA, xB, 168); g.t(xB + 8, 138, 'R6=3Ω', a='start', fs=8.5)
    g.l((xB, yA), (285, yA), (285, 215), (110, 215)); g.pila(98, 215, 110, 215, g=3)
    g.l((92, 215), (20, 215), (20, 200)); g.t(118, 206, 'V=12V', a='start', fs=8.5)
    if resuelto:
        g.t(150, 238, 'R56 = 6Ω · R3456 = 2Ω · Req = 8Ω', fs=8.5, mano=True)
        g.flecha(8, 170, 8, 140, color=AZUL, w=1.1); g.t(4, 256, 'I = 12 V / 8 Ω = 1,5 A', a='start', fs=8.5, mano=True)
    return g.svg(300)


def fig_caps_p2_2024():
    g = Svg(265, 150)
    yT, yB, xX, xR = 25, 135, 135, 250
    g.cap(20, yT, xX, yT); g.t(77, 12, 'C1=10μF', fs=8.5)
    g.cap(xX, yT, xR, yT); g.t(193, 12, 'C3=10μF', fs=8.5)
    g.l((xR, yT), (xR, yB)); g.cap(xR, yB, xX, yB); g.t(208, yB - 15, 'C4=10μF', fs=8.5)
    g.cap(xX, yT, xX, yB); g.t(xX - 16, 84, 'C2=5μF', a='end', fs=8.5)
    g.nodo(xX, yT); g.nodo(xX, yB); g.l((xX, yB), (20, yB))
    g.pila(20, yT + 40, 20, yB - 40); g.l((20, yT), (20, yT + 40)); g.l((20, yB - 40), (20, yB)); g.t(36, 84, 'V=50V', a='start', fs=8.5)
    return g.svg(265)


def fig_conductores(resuelto=False):
    g = Svg(245, 175)
    x2, x1, xP, yP = 80, 170, 215, 105
    g.l((x2, 10), (x2, 160), w=3); g.l((x1, 10), (x1, 160), w=3)
    g.t(x2 - 9, 45, 'Conductor 2', fs=8, rot=-90); g.t(x1 - 9, 45, 'Conductor 1', fs=8, rot=-90)
    g.flecha(x1, 112, x1, 90, w=1.6); g.raw(f'<text x="{x1 + 7}" y="{yP - 4}" font-size="10" font-style="italic">I<tspan font-size="6.5" dy="2">1</tspan></text>')
    g.raw(f'<text x="{x2 - 8}" y="{yP - 4}" font-size="10" font-style="italic" text-anchor="end">¿I<tspan font-size="6.5" dy="2">2</tspan><tspan dy="-2">?</tspan></text>')
    g.l((x2 - 30, yP), (xP + 8, yP), dash=True, w=.8); g.nodo(xP, yP, 2)
    g.t(xP + 4, yP + 16, 'P', fs=10); g.t(xP + 4, yP - 22, 'B(P)=0', fs=9)
    g.l((xP, yP + 20), (xP, 162), dash=True, w=.7)
    g.flecha(125, 156, x2 + 2, 156, w=.8, cab=4); g.flecha(125, 156, x1 - 2, 156, w=.8, cab=4); g.t(125, 151, 'd', fs=9, it=True)
    g.flecha(192, 156, x1 + 2, 156, w=.8, cab=4); g.flecha(192, 156, xP - 2, 156, w=.8, cab=4); g.t(193, 151, 'd/2', fs=8.5, it=True)
    if resuelto:
        g.flecha(x2 + 10, 40, x2 + 10, 74, color=AZUL, w=1.8); g.t(x2 + 16, 62, 'I₂ = 3 A', a='start', fs=9, mano=True)
    return g.svg(240)


def fig_espira():
    g = Svg(150, 90)
    g.l((8, 8), (8, 82), dash=True, w=.9); g.l((8, 8), (140, 8), dash=True, w=.9); g.l((8, 82), (140, 82), dash=True, w=.9)
    for x in (26, 62, 98, 130):
        for y in (28, 64): g.punto_saliente(x, y)
    g.raw('<circle cx="98" cy="46" r="36" fill="none" stroke="#111" stroke-width="2.2"/>')
    g.flecha(134, 46, 150, 46, w=1.3, cab=5)
    return g.svg(150)


def fig_caps_rec():
    g = Svg(245, 175)
    xL, xR, yT, yM, yB = 20, 225, 22, 80, 145
    g.cap(xL, yT, 122, yT); g.cap(122, yT, xR, yT)
    g.t(78, 44, 'C1', fs=8); g.t(78, 54, '6μF', fs=8); g.t(168, 44, 'C3', fs=8); g.t(168, 54, '6μF', fs=8)
    g.cap(xL, yM, xR, yM); g.t(122, 102, 'C2', fs=8); g.t(122, 112, '3μF', fs=8)
    g.cap(xL, yB, xR, yB); g.t(110, 166, 'C4', fs=8); g.t(110, 176 - 2, '6μF', fs=8); g.t(140, 166, 'Q4', fs=8.5); g.t(145, 174, '81uC', fs=8.5)
    g.l((xL, yT), (xL, yM)); g.l((xR, yT), (xR, yB)); g.nodo(xL, yM); g.nodo(xR, yM)
    g.pila(xL, yM + 22, xL, yM + 32); g.l((xL, yM), (xL, yM + 22)); g.l((xL, yM + 32), (xL, yB)); g.t(xL - 12, yM + 31, 'V', a='end', fs=10)
    return g.svg(245)


def fig_res_rec(resuelto=False):
    g = Svg(300, 165)
    yT, yB, xF, x2, x3, x4 = 15, 150, 30, 115, 180, 245
    g.l((xF, yT), (x4, yT)); g.l((xF, yB), (x4, yB))
    g.pila(xF, 74, xF, 90); g.l((xF, yT), (xF, 74)); g.l((xF, 90), (xF, yB)); g.t(xF - 6, 88, '300V', a='end', fs=8)
    g.t(xF + 6, 46, 'I=8,5A', a='start', fs=8.5); g.flecha(xF + 4, yT - 6, xF + 34, yT - 6, w=.9, cab=4)
    g.res(x2, yT, x2, 82); g.res(x2, 82, x2, yB); g.t(x2 - 9, 42, 'R1', a='end', fs=8); g.t(x2 - 9, 52, '180 Ω', a='end', fs=8)
    g.t(x2 - 9, 113, 'R2', a='end', fs=8); g.t(x2 - 9, 123, '120 Ω', a='end', fs=8)
    g.res(x3, yT, x3, yB); g.t(x3 - 9, 80, 'R3', a='end', fs=8); g.t(x3 - 9, 90, '75 Ω', a='end', fs=8)
    g.res(x4, yT, x4, yB); g.t(x4 - 9, 80, 'R4', a='end', fs=8); g.t(x4 - 9, 90, '¿?', a='end', fs=8)
    for x in (x2, x3): g.nodo(x, yT); g.nodo(x, yB)
    if resuelto: g.t(x4 + 9, 92, '85,7 Ω', a='start', fs=9, mano=True)
    return g.svg(290)


def fig_cruce(resuelto=False):
    g = Svg(215, 165)
    xv, yh, d = 55, 85, 50
    g.l((xv, 5), (xv, 160), w=1.6); g.l((5, yh), (172, yh), w=1.6)
    g.flecha(xv - 8, 10, xv - 8, 30, w=1.2, cab=5); g.raw(f'<text x="{xv - 14}" y="22" font-size="10" font-style="italic" text-anchor="end">i<tspan font-size="6.5" dy="2">1</tspan></text>')
    g.flecha(40, yh + 8, 15, yh + 8, w=1.2, cab=5); g.raw(f'<text x="24" y="{yh + 24}" font-size="10" font-style="italic">i<tspan font-size="6.5" dy="2">2</tspan></text>')
    P, Q = (xv + d, yh - d), (xv + d, yh + d)
    g.l((xv, P[1]), P, dash=True, w=.8); g.l((xv, Q[1]), Q, dash=True, w=.8); g.l(P, Q, dash=True, w=.8)
    g.nodo(*P, 2.4); g.nodo(*Q, 2.4); g.t(P[0] + 7, P[1] + 4, 'P', a='start', fs=10); g.t(Q[0] + 7, Q[1] + 4, 'Q', a='start', fs=10)
    g.t(xv + d / 2, P[1] - 4, 'd', fs=9); g.t(xv + d / 2, Q[1] - 4, 'd', fs=9); g.t(P[0] + 6, yh - d / 2 + 3, 'd', a='start', fs=9); g.t(Q[0] + 6, yh + d / 2 + 3, 'd', a='start', fs=9)
    if resuelto:
        g.t(P[0] + 22, P[1] + 4, 'B = 0', a='start', fs=9, mano=True)
        g.t(Q[0] + 22, Q[1] + 4, 'B = 10⁻³ T', a='start', fs=9, mano=True); g.punto_saliente(Q[0] + 34, Q[1] + 17, r=5, color=AZUL)
        g.t(Q[0] + 44, Q[1] + 21, 'sale', a='start', fs=8, mano=True)
    return g.svg(215)


def fig_caps_rep2():
    g = Svg(250, 150)
    yT, yB, xa, xX, xR = 22, 130, 22, 120, 230
    g.borne(xa, yT); g.borne(xa, yB)
    g.cap(xa + 3, yT, xX, yT); g.t(70, 10, 'C1', fs=8.5, b=True); g.t(70, 44, '8.4μF', fs=8.5, b=True)
    g.cap(xX, yT, xR, yT); g.t(178, 10, 'C3', fs=8.5, b=True); g.t(178, 44, '4.2μF', fs=8.5, b=True)
    g.l((xR, yT), (xR, yB)); g.cap(xR, yB, xX, yB); g.t(178, yB - 15, 'C4', fs=8.5, b=True); g.t(178, yB + 18, '4.2μF', fs=8.5, b=True)
    g.cap(xX, yT, xX, yB); g.t(xX + 14, 72, 'C2', a='start', fs=8.5, b=True); g.t(xX + 14, 84, '4.2μF', a='start', fs=8.5, b=True)
    g.cap(xX, yB, xa + 3, yB); g.t(70, yB - 15, 'C5', fs=8.5, b=True); g.t(70, yB + 18, '8.4μF', fs=8.5, b=True)
    g.nodo(xX, yT); g.nodo(xX, yB); g.t(xa - 7, yT + 4, 'a', a='end', fs=9, b=True); g.t(xa - 7, yB + 4, 'b', a='end', fs=9, b=True)
    g.t(4, 80, '220V', a='start', fs=8.5, b=True)
    return g.svg(250)


def fig_res_rep2():
    g = Svg(290, 225)
    yT, yL, yN, xL, xT, xR = 15, 85, 135, 22, 150, 255
    g.l((xL, yT), (xR, yT)); g.nodo(xT, yT)
    g.res(xL, yT, xL, yL); g.t(xL - 7, 40, 'R1', a='end', fs=8, b=True); g.t(xL - 7, 50, '6Ω', a='end', fs=8, b=True)
    g.nodo(xL, yL); g.l((xL, yL), (40, yL)); g.res(40, yL, 112, yL); g.l((112, yL), (112, 42), (xT, 42)); g.nodo(xT, 42)
    g.t(76, yL - 10, 'R2', fs=8, b=True); g.t(76, yL + 17, '12Ω', fs=8, b=True)
    g.l((xT, yT), (xT, 42)); g.pila(xT, 75, xT, 95); g.l((xT, 42), (xT, 75)); g.l((xT, 95), (xT, yN)); g.nodo(xT, yN)
    g.flecha(xT + 10, 66, xT + 10, 52, w=1, cab=4); g.t(xT + 15, 61, 'I1', a='start', fs=8, b=True)
    g.t(xT + 13, 84, 'Bat', a='start', fs=8, b=True); g.t(xT + 13, 95, '12 V', a='start', fs=8, b=True)
    g.l((xL, yL), (xL, 172), (40, 172)); g.res(40, 172, 120, 172); g.l((120, 172), (120, yN), (xT, yN))
    g.t(80, 162, 'R3', fs=8, b=True); g.t(80, 189, '2Ω', fs=8, b=True)
    g.flecha(70, 203, 98, 203, w=.9, cab=4); g.t(62, 206, 'I2', a='end', fs=8, b=True)
    g.l((xT, yN), (xT, 205)); g.l((xT, 165), (170, 165)); g.res(170, 165, 235, 165); g.l((235, 165), (xR, 165))
    g.t(203, 155, 'R4', fs=8, b=True); g.t(203, 182, '9Ω', fs=8, b=True); g.nodo(xT, 165)
    g.l((xT, 205), (170, 205)); g.res(170, 205, 235, 205); g.l((235, 205), (xR, 205), (xR, 165))
    g.t(203, 196, 'R5', fs=8, b=True); g.t(203, 222, '18Ω', fs=8, b=True)
    g.res(xR, yT, xR, yN); g.l((xR, yN), (xR, 165)); g.nodo(xR, yN); g.nodo(xR, 165)
    g.t(xR + 7, 66, 'R6', a='start', fs=8, b=True); g.t(xR + 7, 76, '3Ω', a='start', fs=8, b=True)
    return g.svg(285)


# ───────────────────────── encabezados ─────────────────────────
def cab_utn(titulo, filas, notas=False, italica=False):
    img = SP.escudo_uri()
    tabla = ''
    if notas:
        tabla = '<table class="notas">' + ''.join(f'<tr><td>{i})</td><td></td></tr>' for i in range(1, 5)) + '</table>'
    h = (f'<div class="utn"><img src="{img}"><div><div class="u1">Universidad Tecnológica Nacional – FRC</div><div class="u2">{titulo}</div></div><div>{tabla}</div></div>'
         f'<div class="datos2{" ital" if italica else ""}">')
    for izq, der in filas:
        h += f'<div>{izq}</div><div class="d">{der}</div>'
    return h + '</div>'


def c(n, texto, items=(), fig=None, notas=(), ancho_fig=None):
    """una consigna: número, texto e ítems; la figura a la derecha"""
    cuerpo = f'<p><b>{n}</b>&nbsp; {texto}</p>' + ''.join(items) + ''.join(notas)
    if fig:
        cuerpo = f'<div class="con"><div class="tx">{cuerpo}</div><div class="fg">{fig}</div></div>'
    return f'<div class="c">{cuerpo}</div>'


def it(rot, texto, *rtas): return f'<div class="i">{rot}&nbsp; {texto}</div>' + ''.join(mano(r) for r in rtas)
def it2(rot, texto, *rtas): return f'<div class="i2">{rot}&nbsp; {texto}</div>' + ''.join(mano(r, True) for r in rtas)


# ───────────────────────── cuentas ─────────────────────────
K, E0, MU0, QE = 8.99e9, 8.85e-12, 4 * math.pi * 1e-7, 1.6e-19
R_ = 8.314
C_HIELO, C_AGUA, LF = 2090, 4186, 3.33e5


def cuentas():
    r = {}
    # 1º teórico 2024
    Q13, Q23, pf, V1, V3 = 13e3, 10e3, 2e3, 1, 4
    r['W13'] = Q13; r['W123'] = pf * (V3 - V1); r['dU23'] = Q23 - r['W123']; r['dU12'] = 0 - r['dU23']; r['Pi'] = pf * V3 / V1
    q_h = 0.075 * C_HIELO * 8
    r['mw'] = q_h / (C_AGUA * 1 + LF + C_HIELO * 2)
    r['E1'] = K * 2e-7 / 0.075 ** 2; r['Em'] = 2 * r['E1']; r['Fe'] = QE * r['Em']
    # repaso 1º
    n1 = 2e6 * 0.05 / (R_ * 303.15); n2 = 0.7e6 * 0.05 / (R_ * 283.15)
    r['n1'], r['n2'], r['m1'], r['m2'] = n1, n2, n1 * 0.032, n2 * 0.032
    r['mext'] = (n1 - n2) * 0.032; r['Vext'] = (n1 - n2) * R_ * 293.15 / 1e5
    r['mhielo'] = (160 + 25) * 1 * (60 - 25) / (0.45 * 20 + 80 + 1 * 25)
    t = math.tan(math.radians(35))
    r['qp'] = 1e-3 * 9.8 * t / (3e5 + 5e5 * t); r['Tp'] = r['qp'] * 3e5 / math.sin(math.radians(35))
    r['Wbc'] = 90e3 * 4e-3; r['dUab'] = 200; r['dUabc'] = 200 + 400 - r['Wbc']; r['Wad'] = 20e3 * 4e-3; r['Qadc'] = r['dUabc'] + r['Wad']
    # 2022
    T0 = (15 - 32) * 5 / 9; dT = 66 - T0
    r['T0F'], r['dT22'] = T0, dT
    r['dValc'] = 2 * 7e-4 * dT; r['dVvid'] = 2 * 3 * 0.9e-5 * dT; r['derrame'] = r['dValc'] - r['dVvid']
    pf_, Vf = 1.3 * 101325, 47e-3
    r['nRT'] = pf_ * Vf; r['T22'] = r['nRT'] / (2 * R_)
    r['Vi22'] = Vf / math.exp(500 / r['nRT']); r['pi22'] = 1.3 * Vf / r['Vi22']
    gana = 1250 * 1 * 40 + 500 * 0.217 * 30 + 100 * 0.080 * 15
    r['gana22'] = gana; r['Tm'] = 440 - 273.15; r['cm'] = gana / (700 * (r['Tm'] - 60))
    r['Qf'] = 300 * 250 / 350
    # 2º parcial 2024
    r56 = 6; r3456 = 1 / (1 / 6 + 1 / 6 + 1 / r56); Req = 2 + 4 + r3456; I = 12 / Req
    r['r3456'], r['Req'], r['I'] = r3456, Req, I
    r['IR3'] = I * r3456 / 6; r['VR2'] = I * 4; r['P'] = 12 * I
    r['Ps'] = [I ** 2 * 2, I ** 2 * 4, r['IR3'] ** 2 * 6, r['IR3'] ** 2 * 6, (I * r3456 / 6) ** 2 * 3, (I * r3456 / 6) ** 2 * 3]
    c34 = 5e-6; c234 = c34 + 5e-6; ceq = 1 / (1 / 10e-6 + 1 / c234); Q = ceq * 50; Vxy = Q / c234
    r['ceq'], r['Qt'], r['Vxy'], r['Q4'], r['U2'] = ceq, Q, Vxy, c34 * Vxy, 0.5 * 5e-6 * Vxy ** 2
    r['I2'] = 1 * (3 / 2) / (1 / 2)
    # recuperatorio
    c13 = 3e-6; cp = c13 + 3e-6; ceqr = 1 / (1 / cp + 1 / 6e-6)
    r['ceqr'] = ceqr; r['Vr'] = 81e-6 / ceqr; r['Vp'] = 81e-6 / cp; r['Q2r'] = 3e-6 * r['Vp']
    I12, I3 = 300 / 300, 300 / 75; I4 = 8.5 - I12 - I3
    r['I4'], r['R4'] = I4, 300 / I4; r['Pr'] = [I12 ** 2 * 180, I12 ** 2 * 120, I3 ** 2 * 75, 300 * I4]
    r['Bh'] = MU0 * 50 / (2 * math.pi * 0.02); r['BP'] = r['Bh'] - r['Bh']; r['BQ'] = 2 * r['Bh']
    Ar = 0.05 ** 2; r['Fa'] = 0.16 * Ar; r['Fb'] = 0.16 * Ar * math.cos(math.radians(30))
    r['eps'] = (r['Fa'] - r['Fb']) / 0.14; r['Iesp'] = r['eps'] / 0.012
    # repaso 2º
    r['Bmed'] = 2e-7 * 40 / 0.05 + 2e-7 * 20 / 0.05
    c34 = 1 / (1 / 4.2 + 1 / 4.2); c234 = c34 + 4.2; ce = 1 / (2 / 8.4 + 1 / c234)
    r['ce2'] = ce; r['Q2t'] = ce * 220; r['V15'] = r['Q2t'] / 8.4; r['Vx'] = r['Q2t'] / c234; r['Q2c'] = 4.2 * r['Vx']; r['Q34'] = c34 * r['Vx']
    ra, rb = 6 * 12 / 18 + 2, 3 + 9 * 18 / 27
    r['Req2'] = ra * rb / (ra + rb); r['I1'] = 12 / r['Req2']; r['I2b'] = 12 / ra; r['Irama'] = 12 / rb
    return r


def comprobar(r):
    cerca = lambda a, b, tol=0.006: abs(a - b) <= tol * max(abs(b), 1e-30)
    assert r['W13'] == 13e3 and r['W123'] == 6e3 and r['dU12'] == -4e3 and r['Pi'] == 8e3
    assert cerca(r['mw'], 3.67e-3), r['mw']
    assert cerca(r['E1'], 3.196e5) and cerca(r['Em'], 6.39e5, .01) and cerca(r['Fe'], 1.02e-13, .01)
    assert cerca(r['m1'], 1.2697, .003) and cerca(r['mext'], 0.794, .003) and cerca(r['Vext'], 0.605, .003), (r['m1'], r['mext'], r['Vext'])
    assert cerca(r['mhielo'], 56.80, .002)
    assert cerca(r['qp'], 1.0555e-8, .003) and cerca(r['Tp'], 5.52e-3, .01)
    assert r['dUab'] == 200 and cerca(r['dUabc'], 240) and cerca(r['Qadc'], 320)
    assert cerca(r['derrame'], 0.1016, .01), r['derrame']
    assert cerca(r['T22'], 372.3, .002) and cerca(r['Vi22'] * 1e3, 43.35, .003) and cerca(r['pi22'], 1.409, .003), (r['T22'], r['Vi22'], r['pi22'])
    assert cerca(r['cm'], 0.7136, .003), r['cm']
    assert cerca(r['Qf'], 214.29, .001)
    assert r['Req'] == 8 and r['I'] == 1.5 and r['IR3'] == 0.5 and r['VR2'] == 6 and r['P'] == 18 and cerca(sum(r['Ps']), 18)
    assert cerca(r['ceq'], 5e-6) and cerca(r['Q4'], 125e-6) and cerca(r['U2'], 1.5625e-3)
    assert r['I2'] == 3
    assert cerca(r['ceqr'], 3e-6) and cerca(r['Q2r'], 40.5e-6) and cerca(r['Vr'], 27)
    assert cerca(r['I4'], 3.5) and cerca(r['R4'], 85.714) and cerca(sum(r['Pr']), 300 * 8.5)
    assert cerca(r['Bh'], 5e-4) and abs(r['BP']) < 1e-12 and cerca(r['BQ'], 1e-3)
    assert cerca(r['Fa'], 4e-4) and cerca(r['Fb'], 3.464e-4) and cerca(r['Iesp'], 0.0319, .01), r['Iesp']
    assert cerca(r['Bmed'], 2.4e-4)
    assert cerca(r['ce2'], 2.52) and cerca(r['Q2t'], 554.4) and cerca(r['V15'], 66) and cerca(r['Vx'], 88) and cerca(r['Q2c'], 369.6) and cerca(r['Q34'], 184.8)
    assert cerca(r['Req2'], 3.6) and cerca(r['I1'], 3.333) and cerca(r['I2b'], 2)


def n(x, d=2):
    """número con coma decimal"""
    return f'{x:.{d}f}'.replace('.', ',')


# ───────────────────────── 1º parcial ─────────────────────────
def p1_teorico(r):
    cab = cab_utn('Primer Parcial Teórico de Física II -2024', [('Nombre y Apellido:', 'Legajo:'), ('2K10', 'Especialidad:')])
    c1 = c('1.', f'Escribir las <mark><i><u>variables de estado</u></i></mark> que ud conozca. ¿Porqué se llaman así? ¿Conoce variables que NO sean de estado? ¿Cuáles? '
               f'La <i><u>energía interna</u></i> de un gas ideal es una variable de estado? Escribir la <i><u>ecuación de estado</u></i> de un gas ideal y decir para qué sirve; '
               f'¿porqué se llama “ecuación de estado”? Escribir la 1ra Ley de Termodinámica para un sist. termodinámico simple y expresar brevemente qué significa. '
               f'Un <b>gas ideal</b> se lleva desde el punto <b><i>1</i></b> al <b><i>3</i></b> por dos diferentes trayectorias, según el gráfico. Por la trayectoria 1→3 (<b>isoterma</b>) el sistema absorbe calor '
               f'<b>Q<sub>13</sub>=13KJ</b> y por el tramo 2→3 absorbe calor <b>Q<sub>23</sub>=10KJ</b>. <b>Calcular</b>: <mark>a) Trabajo <b>W<sub>13</sub></b> y <b>W<sub>123</sub></b>. b) Cambio en la energía interna <b>ΔU<sub>12</sub></b>. c) Presión inicial <b>P<sub>i</sub></b>.</mark>',
           notas=[mano('p, V, T y n (también U): definen el estado y su valor depende solo del estado, no del camino. No son de estado Q y W (dependen del camino).'),
                  mano('U del gas ideal: sí, U = n·c<sub>v</sub>·T, depende solo de T. · p·V = n·R·T: liga las variables de estado; con dos se calcula la otra.'),
                  mano('1ª ley: ΔU = Q − W → el calor que entra aumenta U y hace trabajo (se conserva la energía).'),
                  mano(f'a) W<sub>13</sub> = Q<sub>13</sub> = 13 kJ · W<sub>123</sub> = 0 + 2 kPa·3 m³ = 6 kJ &nbsp; b) ΔU<sub>12</sub> = −4 kJ &nbsp; c) P<sub>i</sub> = 8 kPa' + ATRAS)],
           fig=fig_pv_teorico())
    c2 = c('2.', '', items=[it('a)', '<mark>¿Qué es el calor específico de una sustancia?</mark> ¿qué puede decir del calor específico de los gases ideales?',
                                'c = Q/(m·ΔT), en J/(kg·K): energía para subir 1 K la temperatura de 1 kg. En los gases depende del proceso: c<sub>v</sub> y c<sub>p</sub>, con c<sub>p</sub> − c<sub>v</sub> = R (molares) y c<sub>p</sub> &gt; c<sub>v</sub>.'),
                             it('b)', 'Un cubo de hielo de <b>m<sub>hielo</sub> =0,075 Kg</b> tiene una temperatura de <b>-10°C</b>, se pone en un vaso que contiene agua a 1°C. La totalidad del agua del vaso se congela a una temperatura final de <b>-2°C</b>. Si no se gana ni pierde calor al entorno, <mark>¿Cuánta masa de agua líquida contenía el vaso?</mark>',
                                f'm<sub>agua</sub> ≈ {n(r["mw"] * 1e3, 1)} g' + ATRAS)])
    c3 = c('3.', '', items=[it('a)', f'Escribir la definición de campo eléctrico (ecuación, unidades, etc) y explicar cuál es la interpretación física de {vec("<b>E</b>")}.',
                                vec('E') + ' = ' + vec('F') + '/q<sub>0</sub> [N/C = V/m]: la fuerza por unidad de carga positiva de prueba. La carga modifica el espacio a su alrededor.'),
                             it('b)', '¿Con que criterio se dibujan las líneas de campo eléctrico? De un ejemplo de su uso.',
                                'Tangentes a E en cada punto, más juntas donde E es mayor; salen de + y llegan a −, nunca se cruzan. Ej.: el campo uniforme entre las placas de un capacitor.'),
                             it('c)', 'Dos cargas iguales y de signo opuesto tienen magnitud de <b>2x10<sup>-7</sup> C</b> y se mantienen separadas <b>15cm</b>.'),
                             it2('I)', '<mark>¿Cuál es la magnitud y dirección de ' + vec('E') + '</mark> en un punto que esté en medio de las cargas? grafique.',
                                 f'E = 2·k·q/r² = {n(r["Em"] / 1e5)}×10⁵ N/C, hacia la carga negativa' + ATRAS),
                             it2('II)', '<mark>¿Qué fuerza (magnitud y dirección)</mark> actuará sobre un electrón colocado allí?, grafique.',
                                 f'F = e·E = {n(r["Fe"] * 1e13)}×10⁻¹³ N, hacia la carga positiva')])
    tabla = ('<div class="iramcab"><b>Cable “ U N I P O L A R ” Flexible con aislacion de P.V.C.</b><br>IRAM 2183 - para tensiones de servicio de 450/750 V. | Apto 1000 V.<br>“CONTRA LA LLAMA” Para instalaciones Fijas, domiciliarias e industriales</div>'
             '<table class="iram"><tr class="h"><td>Sección Nominal</td><td>Diámetro Máx. alambres (clase 4 y 5)</td><td>Espesor Nominal Aislación</td><td>Diámetro exterior aproximado</td><td>Peso aproximado</td>'
             '<td>Corriente admisible en cañerías</td><td>Corriente admisible al aire libre</td><td>Resistencia eléctrica máxima a 20°C</td><td>Caída de tensión</td></tr>'
             '<tr><td>mm²</td><td>mm</td><td>mm</td><td>mm</td><td>kg/100 mts</td><td>A (1)</td><td>A (1)</td><td>Ohm/km</td><td>V/ km (2)</td></tr>'
             '<tr><td>1.00<br>1.50<br>2.50</td><td>0.31<br>0.41<br>0.41</td><td>0.7<br>0.7<br>0.8</td><td>2.7<br>3.0<br>3.55</td><td>1.41<br>1.94<br>3.10</td><td>10.5<br>13<br>18</td>'
             '<td>12<br>15.5<br>21</td><td>19.5<br>13.3<br>7.98</td><td>37<br>26<br>15</td></tr></table>')
    c4 = c('4', '', items=[it('a)', 'Escribir la <i><u>Ley de Ohm</u></i> y explicar qué dice, sus unidades en el SI, etc.',
                               'V = I·R: en un conductor óhmico la corriente es proporcional a la tensión (R constante). V [V], I [A], R [Ω].'),
                            it('b)', 'La figura muestra parte de la Norma <b><i>IRAM 2183</i></b> con las especificaciones de <u>cables de cobre para instalación domiciliaria</u>; en la penúltima columna dice “Resistencia eléctrica a 20 “C” y nos da una cantidad de Ohm/Km;'),
                            '<div style="margin:3pt 0 4pt 18pt">' + tabla + '</div>',
                            it2('I)', '<mark>la resistencia varía con la longitud del cable? ¿Cómo? ¿De qué mas depende</mark> la resistencia eléctrica en un conductor?',
                                'Sí: R = ρ·L/A, proporcional al largo (1 mm²: 19,5 Ω por km, 1,95 Ω cada 100 m). Depende también del material (ρ), de la sección y de la temperatura.'),
                            it2('II)', 'Cuando circula una corriente eléctrica por un conductor hace que aumentar su temperatura <mark>¿Porqué? ¿Qué efecto produce sobre la resistencia</mark> del mismo?',
                                'Efecto Joule: los electrones chocan con los iones de la red y les ceden energía (P = I²·R). Al calentarse, la resistencia aumenta: R = R<sub>0</sub>[1 + α(T − T<sub>0</sub>)].')])
    hoja = f'<div class="hj srf">{cab}{c1}{c2}{c3}{c4}</div>'
    f1 = ('<div class="figs">' + fig_pv_teorico(True) + dev_mano(
        '1→3 isoterma: T constante → ΔU<sub>13</sub> = 0 → W<sub>13</sub> = Q<sub>13</sub> = 13 kJ',
        '1→2 isocórica: W<sub>12</sub> = 0 · 2→3 isobárica: W<sub>23</sub> = p·(V<sub>3</sub> − V<sub>2</sub>) = 2 kPa·(4 − 1) m³ = 6 kJ',
        'W<sub>123</sub> = W<sub>12</sub> + W<sub>23</sub> = 6 kJ',
        'ΔU<sub>23</sub> = Q<sub>23</sub> − W<sub>23</sub> = 10 − 6 = 4 kJ',
        'U es de estado: ΔU<sub>12</sub> + ΔU<sub>23</sub> = ΔU<sub>13</sub> = 0 → ΔU<sub>12</sub> = −4 kJ (y Q<sub>12</sub> = ΔU<sub>12</sub> = −4 kJ: cede calor)',
        'isoterma: P<sub>i</sub>·V<sub>i</sub> = P<sub>f</sub>·V<sub>f</sub> → P<sub>i</sub> = 2 kPa·4 m³ / 1 m³ = 8 kPa') + '</div>')
    f2 = dev_mano('b) Gana el hielo (−10 → −2 °C): Q = m·c<sub>h</sub>·ΔT = 0,075·2090·8 = 1254 J',
                  'Cede el agua: se enfría 1 → 0 °C, se congela y el hielo baja 0 → −2 °C:',
                  'Q = m<sub>a</sub>·(4186·1 + 3,33×10⁵ + 2090·2) = m<sub>a</sub>·341 366 J/kg',
                  f'1254 = m<sub>a</sub>·341 366 → m<sub>a</sub> = {n(r["mw"] * 1e3, 2)}×10⁻³ kg ≈ <b>{n(r["mw"] * 1e3, 1)} g</b>')
    f3 = ('<div class="figs">' + fig_cargas() + dev_mano(
        'r = 15/2 = 7,5 cm = 0,075 m',
        f'E<sub>+</sub> = E<sub>−</sub> = k·q/r² = 8,99×10⁹·2×10⁻⁷/0,075² = {n(r["E1"] / 1e5)}×10⁵ N/C',
        'E<sub>+</sub> se aleja de +q y E<sub>−</sub> apunta hacia −q: en M van para el mismo lado y se suman',
        f'I) E = {n(r["Em"] / 1e5)}×10⁵ N/C, hacia −q',
        f'II) F = e·E = 1,6×10⁻¹⁹·{n(r["Em"] / 1e5)}×10⁵ = {n(r["Fe"] * 1e13)}×10⁻¹³ N; el electrón es negativo: hacia +q') + '</div>')
    f4 = dev_mano('R = ρ·L/A: el doble de largo, el doble de resistencia; más sección, menos resistencia (2,5 mm²: 7,98 Ω/km contra 19,5 Ω/km de 1 mm²).',
                  'Con α<sub>Cu</sub> ≈ 3,9×10⁻³ 1/°C, el cable de 1 mm² a 70 °C: R = 19,5·(1 + 0,0039·50) ≈ 23,3 Ω/km.',
                  'Por eso la norma limita la corriente admisible: en cañería (menos ventilación) admite menos que al aire libre.')
    return hoja + desarrollo('1º parcial teórico 2024 · 2K10', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4)])


def p1_repaso(r):
    hoja = ('<div class="hj cal"><div class="tit2">Repaso 1° Parcial de Física II &nbsp; Curso 2K10</div>' +
            c('1.', 'El volumen de un tanque de oxígeno es de 50 litros. Cuando se extrae oxígeno, la indicación de un manómetro desciende de 2x10<sup>6</sup> pascales a 0,7x10<sup>6</sup> pascales y la temperatura del gas que queda en el tanque baja de 30°C a 10°C. '
                    'Calcular: <mark>a) Cuántos kilogramos de oxígeno había inicialmente en el tanque. b) Cuántos kilogramos se han extraído. c) Qué volumen ocuparía el gas extraído</mark> del tanque a una presión de 1x10<sup>5</sup> pascales y 20°C.<br>'
                    '<u>Datos</u>: R=8,314 J/mol K; m<sub>o2</sub>=32g/mol.',
              notas=[mano(f'a) n<sub>1</sub> = {n(r["n1"])} mol → {n(r["m1"], 3)} kg &nbsp; b) {n(r["mext"], 3)} kg &nbsp; c) V = {n(r["Vext"], 3)} m³' + ATRAS)]) +
            c('2.', 'En un calorímetro de equivalente en agua 25g se encuentran 160g de agua a 60°C de temperatura. Se echa dentro del calorímetro un trozo de hielo que ha sido enfriado a -20°C de temperatura, y se obtiene un estado final de equilibrio a una temperatura de 25°C. '
                    '<mark>¿Cuánto es la masa de hielo que se echó en el calorímetro?</mark><br><u>Datos</u>: C<sub>hielo</sub>=0,45cal/g °C, L<sub>f</sub>=80 cal/g , C<sub>agua</sub>=1cal/g °C.',
              notas=[mano(f'6475 cal = m·114 cal/g → m = {n(r["mhielo"], 1)} g' + ATRAS)]) +
            c('3.', 'Una pelota de telgopor cargada y de masa m=1g está suspendida de un hilo muy ligero en un campo eléctrico uniforme, como se muestra en la figura. Cuando E= (<i>3 i</i> +5 <i>j</i>) x10<sup>5</sup> N/C, la pelota está en equilibrio en θ=35°. '
                    '<mark>Determine la carga sobre la pelota.</mark><br><u>Dato</u>: g=9,8 m/s<sup>2</sup>.',
              notas=[mano(f'q = m·g·tg θ/(E<sub>x</sub> + E<sub>y</sub>·tg θ) = {n(r["qp"] * 1e8)}×10⁻⁸ C ≈ {n(r["qp"] * 1e9, 1)} nC' + ATRAS)], fig=fig_pelota()) +
            c('4.', 'El gráfico PV muestra una serie de procesos termodinámicos. En el proceso <b><i>ab</i></b>, se agregan <b>200J</b> de calor al sistema; en el <b><i>bc</i></b>, se agregan <b>400J</b>. Calcule: '
                    '<mark>a) El cambio de la energía interna <b>ΔU</b> en el proceso <b><i>ab</i></b>; b) <b>ΔU</b> en el proceso <b><i>abc</i></b> y c) el calor total agregado en el proceso <b><i>adc</i></b>.</mark>',
              notas=[mano(f'a) ΔU<sub>ab</sub> = 200 J &nbsp; b) ΔU<sub>abc</sub> = {r["dUabc"]:.0f} J &nbsp; c) Q<sub>adc</sub> = {r["Qadc"]:.0f} J' + ATRAS)], fig=fig_pv_rect()) + '</div>')
    f1 = dev_mano('T<sub>1</sub> = 30 + 273,15 = 303,15 K · T<sub>2</sub> = 283,15 K · V = 50 L = 0,05 m³',
                  f'a) n<sub>1</sub> = p<sub>1</sub>·V/(R·T<sub>1</sub>) = 2×10⁶·0,05/(8,314·303,15) = {n(r["n1"])} mol → m<sub>1</sub> = {n(r["n1"])}·32 g = <b>{n(r["m1"], 3)} kg</b>',
                  f'b) n<sub>2</sub> = 0,7×10⁶·0,05/(8,314·283,15) = {n(r["n2"])} mol → m<sub>2</sub> = {n(r["m2"], 3)} kg',
                  f'extraído: {n(r["n1"] - r["n2"])} mol → m = {n(r["m1"], 3)} − {n(r["m2"], 3)} = <b>{n(r["mext"], 3)} kg</b>',
                  f'c) V = n·R·T/p = {n(r["n1"] - r["n2"])}·8,314·293,15/1×10⁵ = <b>{n(r["Vext"], 3)} m³</b> (unos {r["Vext"] * 1e3:.0f} L)')
    f2 = dev_mano('Cede el agua con el calorímetro (60 → 25 °C): Q = (160 + 25)·1·(60 − 25) = 6475 cal',
                  'Gana el hielo: se calienta −20 → 0 °C, se funde y el agua sube 0 → 25 °C:',
                  'Q = m·[0,45·20 + 80 + 1·25] = m·114 cal/g',
                  f'6475 = 114·m → m = <b>{n(r["mhielo"], 1)} g</b>')
    f3 = dev_mano('Fuerzas: peso m·g hacia abajo, tensión T por el hilo y q·E (q &gt; 0: la pelota se corre hacia donde apunta E).',
                  'ΣF<sub>x</sub> = 0: T·sen θ = q·E<sub>x</sub> &nbsp; · &nbsp; ΣF<sub>y</sub> = 0: T·cos θ + q·E<sub>y</sub> = m·g',
                  'Dividiendo: tg θ = q·E<sub>x</sub>/(m·g − q·E<sub>y</sub>) → q = m·g·tg θ/(E<sub>x</sub> + E<sub>y</sub>·tg θ)',
                  f'q = 0,001·9,8·0,700/(3×10⁵ + 5×10⁵·0,700) = <b>{n(r["qp"] * 1e8)}×10⁻⁸ C</b> &nbsp; (T = q·E<sub>x</sub>/sen θ = {n(r["Tp"] * 1e3, 1)}×10⁻³ N)')
    f4 = dev_mano('a) ab es isocórico (V = 2×10⁻³ m³): W<sub>ab</sub> = 0 → ΔU<sub>ab</sub> = Q<sub>ab</sub> = <b>200 J</b>',
                  f'b) bc es isobárico: W<sub>bc</sub> = 90×10³·(6 − 2)×10⁻³ = {r["Wbc"]:.0f} J → ΔU<sub>bc</sub> = 400 − 360 = 40 J → ΔU<sub>abc</sub> = <b>{r["dUabc"]:.0f} J</b>',
                  f'c) adc va de a a c como abc: ΔU<sub>adc</sub> = 240 J · W<sub>adc</sub> = W<sub>ad</sub> + W<sub>dc</sub> = 20×10³·4×10⁻³ + 0 = {r["Wad"]:.0f} J',
                  f'Q<sub>adc</sub> = ΔU + W = 240 + 80 = <b>{r["Qadc"]:.0f} J</b>')
    return hoja + desarrollo('Repaso 1º parcial · 2K10 · 2024', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4)])


def p1_2022(r):
    cab = ('<div class="cab22"><div style="grid-column:1/3;font-weight:700;font-size:11.6pt">Universidad Tecnológica Nacional - Facultad Regional Córdoba</div>'
           '<div>Física II - Parcial Nº I</div><div>Fecha: 21/06/2022</div><div>Apellido y Nombre:</div><div>Legajo:</div><div>Curso</div><div></div></div>')
    hoja = ('<div class="hj ari">' + cab +
            c('1', 'Un recipiente de vidrio (0,9.10<sup>-5</sup> 1/ºC lineal) con capacidad de 2l se llena con alcohol (7.10<sup>-4</sup> 1/ºC) siendo la temperatura 15 ºF; posteriormente se lleva a una temperatura de 66 ºC; <mark>calcular si hay derrame del mismo</mark>. 2Ptos.',
              notas=[mano(f'Sí: se derraman ≈ {r["derrame"] * 1e3:.0f} cm³ (0,10 l)' + ATRAS)]) +
            c('2', 'Una muestra de 64g de oxígeno (M=32g/mol) realiza un trabajo de 500J sobre el entorno al expandirse isotérmicamente hasta una presión final de 1,3 atm y un volumen de 47 litros. <mark>Determina las condiciones a las que se encontraba el gas inicialmente (T, V y P).</mark> 3Ptos.',
              notas=[mano(f'T = {r["T22"]:.0f} K &nbsp; V<sub>i</sub> = {n(r["Vi22"] * 1e3, 1)} l &nbsp; P<sub>i</sub> = {n(r["pi22"])} atm' + ATRAS)]) +
            c('3', 'Un calorímetro contiene 1250g de agua a 20ºC; se colocan 500g de aluminio 0,217 cal/gºC a 30ºC; 100g de bronce 0,080 cal/gºC a 45ºC y un trozo de muestra cuya masa es 700g a 440ºK. Al alcanzar el equilibrio térmico la temperatura es de 60ºC. <mark>Calcular el calor específico de la muestra.</mark> 3Ptos.',
              notas=[mano(f'c = {n(r["cm"], 3)} cal/gºC' + ATRAS)]) +
            c('4', 'En un ciclo Carnot la compresión isotérmica de un gas se realiza a 250ºK y la dilatación isotérmica a 350ºK. Se comunican 300Cal en la dilatación Determinar: <mark>A- trabajo efectuado al gas durante la compresión isotérmica. B- trabajo efectuado por el gas durante la dilatación isotérmica. C- calor expulsado durante la compresión isotérmica.</mark> 2Ptos.',
              notas=[mano(f'A) {n(r["Qf"], 1)} cal ({r["Qf"] * 4.186:.0f} J) &nbsp; B) 300 cal ({300 * 4.186:.0f} J) &nbsp; C) {n(r["Qf"], 1)} cal')]) +
            '<div class="nota22"><b>Nota:</b><p>* Realizar en forma clara y prolija, indicando la expresión y luego sus valores numéricos; valores solos no serán considerados; desarrollo y resultados en tinta.</p>'
            '<p>* Si el error que se produzca es conceptual vale 0pto, si el error es matemático el resultado del ejercicio vale 1pto.</p></div></div>')
    f1 = dev_mano(f'T<sub>0</sub> = (15 − 32)·5/9 = {n(r["T0F"])} °C → ΔT = 66 − ({n(r["T0F"])}) = {n(r["dT22"])} °C',
                  f'alcohol: ΔV = β·V<sub>0</sub>·ΔT = 7×10⁻⁴·2 l·{n(r["dT22"])} = {n(r["dValc"], 4)} l',
                  f'vidrio: β = 3α = 2,7×10⁻⁵ 1/°C → ΔV = 2,7×10⁻⁵·2 l·{n(r["dT22"])} = {n(r["dVvid"], 4)} l (crece la capacidad del recipiente)',
                  f'derrame = {n(r["dValc"], 4)} − {n(r["dVvid"], 4)} = <b>{n(r["derrame"], 4)} l ≈ {r["derrame"] * 1e3:.0f} cm³</b>')
    f2 = dev_mano('n = 64/32 = 2 mol · p<sub>f</sub> = 1,3 atm = 1,317×10⁵ Pa · V<sub>f</sub> = 0,047 m³',
                  f'T = p<sub>f</sub>·V<sub>f</sub>/(n·R) = {n(r["nRT"], 0)} J/(2·8,314) = <b>{n(r["T22"], 1)} K</b> (es isotérmica: es la misma al principio)',
                  f'W = n·R·T·ln(V<sub>f</sub>/V<sub>i</sub>) → ln(V<sub>f</sub>/V<sub>i</sub>) = 500/{n(r["nRT"], 0)} = {n(500 / r["nRT"], 4)} → V<sub>f</sub>/V<sub>i</sub> = {n(math.exp(500 / r["nRT"]), 4)}',
                  f'V<sub>i</sub> = 47/{n(math.exp(500 / r["nRT"]), 4)} = <b>{n(r["Vi22"] * 1e3, 1)} l</b> · p<sub>i</sub> = p<sub>f</sub>·V<sub>f</sub>/V<sub>i</sub> = <b>{n(r["pi22"], 2)} atm</b>')
    f3 = dev_mano('Ganan: agua 1250·1·(60 − 20) = 50 000 cal · aluminio 500·0,217·(60 − 30) = 3255 cal · bronce 100·0,080·(60 − 45) = 120 cal',
                  f'total ganado = {r["gana22"]:.0f} cal · la muestra está a 440 K = {n(r["Tm"])} °C',
                  f'cede la muestra: 700·c·({n(r["Tm"])} − 60) = {r["gana22"]:.0f} → c = <b>{n(r["cm"], 3)} cal/g°C</b>')
    f4 = dev_mano('Carnot: Q<sub>f</sub>/Q<sub>c</sub> = T<sub>f</sub>/T<sub>c</sub> · en cada isoterma ΔU = 0 → W = Q',
                  f'B) dilatación a 350 K: W = Q<sub>c</sub> = 300 cal = {300 * 4.186:.0f} J',
                  f'A y C) compresión a 250 K: Q<sub>f</sub> = 300·250/350 = <b>{n(r["Qf"], 1)} cal = {r["Qf"] * 4.186:.0f} J</b>: es el trabajo hecho sobre el gas y el calor que expulsa',
                  f'rendimiento: e = 1 − 250/350 = 0,286 → W<sub>neto</sub> = 300 − {n(r["Qf"], 1)} = {n(300 - r["Qf"], 1)} cal')
    return hoja + desarrollo('1º parcial práctico · 21/06/2022 · 2K7', [('1', '2', f1), ('2', '3', f2), ('3', '3', f3), ('4', '2', f4)])


# ───────────────────────── 2º parcial ─────────────────────────
def p2_2024(r):
    cab = cab_utn('Segundo Parcial de Física II – 2024', [('<span>Nombre y Apellido:</span>', '<span>Legajo:</span>'), ('<span>Curso:</span>', '<span>Especialidad:</span>')], italica=True)
    Ps = r['Ps']
    c1 = c('1.', 'En el circuito de la figura calcular:', items=[
        it('a)', '<mark>Corriente que circula por <b><i>R<sub>3</sub></i></b> (<b><i>I<sub>R3</sub></i></b>).</mark>', f'I<sub>R3</sub> = {n(r["IR3"], 1)} A' + ATRAS),
        it('b)', '<mark>Caída de tensión en <b><i>R<sub>2</sub></i></b> (<b><i>V<sub>R2</sub></i></b>).</mark>', f'V<sub>R2</sub> = 1,5 A·4 Ω = {r["VR2"]:.0f} V'),
        it('c)', '<mark>La Potencia Eléctrica entregada por la fuente</mark> de alimentación.', f'P = V·I = 12 V·1,5 A = {r["P"]:.0f} W'),
        it('d)', '<mark>¿Qué ocurre con toda la energía eléctrica</mark> entregada por la fuente de alimentación?', 'Se disipa en las resistencias como calor (efecto Joule): la suma de I²·R da los 18 W.')],
        fig=fig_circ_p2_2024(True))
    c2 = c('2.', 'En el circuito de la figura calcular:', items=[
        it('a)', '<mark>Carga eléctrica acumulada en el capacitor <b><i>C<sub>4</sub></i></b> (<b><i>Q<sub>4</sub></i></b>).</mark>', f'Q<sub>4</sub> = {r["Q4"] * 1e6:.0f} μC' + ATRAS),
        it('b)', '<mark>Energía potencial eléctrica almacenada en el capacitor <b><i>C<sub>2</sub></i></b> (<b><i>U<sub>2</sub></i></b>).</mark>', f'U<sub>2</sub> = ½·5 μF·(25 V)² = {n(r["U2"] * 1e3)}×10⁻³ J')],
        fig=fig_caps_p2_2024())
    c3 = c('3.', '', items=[
        it('a)', f'<mark>Describir el campo {vec("<b>B</b>")} generado por un conductor</mark> por el que circula una corriente eléctrica (ecuación, unidades en el SI, etc) ¿de dónde se deduce esta ecuación?',
           'B = μ<sub>0</sub>·I/(2π·r) [T]: circunferencias alrededor del hilo, sentido por la regla de la mano derecha. Sale de la ley de Ampère, ∮B·dl = μ<sub>0</sub>·I (o de Biot-Savart).'),
        '<div class="con"><div class="tx">' + it('b)', 'Suponer 2 conductores rectilíneos, separados una distancia <b><i>d</i></b> y de longitud indefinida; cuando son recorridos por sendas corrientes eléctricas <b><i>I<sub>1</sub></i></b> e <b><i>I<sub>2</sub></i></b>, se observa que el campo magnético se anula en un punto situado a una distancia <b><i>d/2</i></b> del <b>Conductor1</b> y <b><i>3d/2</i></b> del <b>Conductor2</b>, y que se halla contenido en el mismo plano que los hilos conductores. Si la intensidad de la corriente <b><i>I<sub>1</sub></i></b> es de <b>1A</b>, '
                                                    '<mark>¿cuál es la <u>intensidad</u> y <u>sentido</u> (marcar sobre la figura) de la corriente <b><i>I<sub>2</sub></i></b>?</mark>',
                                                    'I<sub>2</sub> = 3 A, en sentido contrario a I<sub>1</sub> (hacia abajo)' + ATRAS) + '</div><div class="fg">' + fig_conductores(True) + '</div></div>',
        it('c)', '<mark>¿En la situación planteada existe alguna fuerza entre los conductores? ¿Porqué?</mark>',
           'Sí: cada hilo está en el campo del otro, F/L = μ<sub>0</sub>·I<sub>1</sub>·I<sub>2</sub>/(2π·d). Con corrientes opuestas se repelen.')])
    c4 = c('4.', '<mark>Escribir la Ley de Faraday – Lenz</mark> y explicar qué significa (su interpretación física), unidades en el SI de Unidades; dar algún ejemplo y nombrar qué aplicaciones prácticas tiene en la actualidad.',
           notas=[mano('ε = −N·dΦ<sub>B</sub>/dt [V]: si cambia el flujo magnético se induce una fem; la corriente inducida se opone al cambio (Lenz: conservación de la energía). Ej.: imán que entra a una bobina. Usos: generadores, transformadores, cocinas de inducción, frenos magnéticos.'),
                  '<div class="con"><div class="tx"><p style="padding-left:16pt">La figura muestra una espira de cobre moviéndose con una rapidez contante y atravesando un campo ' + vec('<b>B</b>') +
                  ' constante; <mark>¿qué ocurre sobre la espira antes, durante y después de ingresar y atravesar totalmente el campo magnético?</mark></p>' +
                  mano('Antes y después: nada. Al entrar el flujo crece → corriente horaria; toda adentro: flujo constante, sin corriente; al salir el flujo baja → corriente antihoraria. Al entrar y al salir aparece una fuerza que la frena.') +
                  '</div><div class="fg">' + fig_espira() + '</div></div>'])
    hoja = f'<div class="hj srf">{cab}{c1}{c2}{c3}{c4}</div>'
    f1 = dev_mano('R5 y R6 están en serie: R<sub>56</sub> = 3 + 3 = 6 Ω',
                  'R3 (con el amperímetro), R4 y R<sub>56</sub> van entre los mismos dos nodos: 1/R<sub>3456</sub> = 1/6 + 1/6 + 1/6 → R<sub>3456</sub> = 2 Ω',
                  'R1, R2 (con el voltímetro) y R<sub>3456</sub> en serie: R<sub>eq</sub> = 2 + 4 + 2 = 8 Ω → I = 12 V/8 Ω = 1,5 A',
                  'a) V<sub>3456</sub> = 1,5 A·2 Ω = 3 V → I<sub>R3</sub> = 3 V/6 Ω = <b>0,5 A</b> (lo que marca el amperímetro)',
                  'b) V<sub>R2</sub> = 1,5·4 = <b>6 V</b> (lo que marca el voltímetro) · c) P = 12·1,5 = <b>18 W</b>',
                  f'd) P<sub>1</sub> = 1,5²·2 = {n(Ps[0], 1)} W · P<sub>2</sub> = {Ps[1]:.0f} W · P<sub>3</sub> = P<sub>4</sub> = 0,5²·6 = {n(Ps[2], 1)} W · P<sub>5</sub> = P<sub>6</sub> = 0,5²·3 = {n(Ps[4], 2)} W → suman 18 W')
    f2 = dev_mano('C3 y C4 en serie: C<sub>34</sub> = 10·10/(10 + 10) = 5 μF',
                  'C<sub>34</sub> en paralelo con C2 (entre los mismos nodos): C<sub>234</sub> = 5 + 5 = 10 μF',
                  'en serie con C1: C<sub>eq</sub> = 10·10/(10 + 10) = 5 μF → Q = C<sub>eq</sub>·V = 5 μF·50 V = 250 μC (es la de C1 y la del paralelo)',
                  'V del paralelo = 250 μC/10 μF = 25 V (y V<sub>1</sub> = 250/10 = 25 V)',
                  f'a) Q<sub>4</sub> = Q<sub>34</sub> = C<sub>34</sub>·25 V = 5 μF·25 V = <b>{r["Q4"] * 1e6:.0f} μC</b>',
                  f'b) U<sub>2</sub> = ½·C<sub>2</sub>·V² = ½·5×10⁻⁶·25² = <b>{n(r["U2"] * 1e3, 2)}×10⁻³ J</b>')
    f3 = dev_mano('b) B<sub>1</sub> = μ<sub>0</sub>·I<sub>1</sub>/(2π·d/2) · B<sub>2</sub> = μ<sub>0</sub>·I<sub>2</sub>/(2π·3d/2)',
                  'B(P) = 0 → B<sub>1</sub> = B<sub>2</sub> → I<sub>1</sub>/(d/2) = I<sub>2</sub>/(3d/2) → I<sub>2</sub> = 3·I<sub>1</sub> = <b>3 A</b>',
                  'P queda del mismo lado de los dos hilos: con corrientes en el mismo sentido los campos en P se sumarían. Para que se resten,',
                  'I<sub>2</sub> tiene que ir <b>en sentido contrario a I<sub>1</sub></b>: con I<sub>1</sub> hacia arriba, B<sub>1</sub> en P entra a la hoja; con I<sub>2</sub> hacia abajo, B<sub>2</sub> sale.',
                  'c) F/L = μ<sub>0</sub>·I<sub>1</sub>·I<sub>2</sub>/(2π·d) = 2×10⁻⁷·1·3/d = 6×10⁻⁷/d N/m, de repulsión (corrientes opuestas).')
    f4 = dev_mano('Espira entrando: Φ (saliente) aumenta → la corriente inducida crea un campo entrante → circula en sentido horario.',
                  'Toda adentro, con B uniforme: Φ = B·A constante → ε = 0, no hay corriente (aunque se siga moviendo).',
                  'Saliendo: Φ disminuye → el campo inducido es saliente → sentido antihorario.',
                  'Mientras hay corriente, la fuerza magnética sobre los lados de la espira se opone al movimiento (Lenz): para mantener la rapidez constante hay que empujarla, y esa energía se va en calor en el cobre.')
    return hoja + desarrollo('2º parcial 2024 · 2K10', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4)])


def p2_recuperatorio(r):
    cab = cab_utn('Recuperatorio Segundo Parcial Fisica II - 2024', [('Nombre y Apellido:', 'Legajo:'), ('Curso:', 'Especialidad: &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; Fecha:')], notas=True)
    Pr = r['Pr']
    c1 = c('1.', u('Capacitores y dieléctricos') + ':', items=[
        it('a)', '<mark>¿Qué es la Capacidad Eléctrica?</mark> Definición, unidades, etc', 'C = Q/V [F = C/V]: la carga que guarda por cada volt. Depende de la geometría y del dieléctrico (placas: C = κ·ε<sub>0</sub>·A/d).'),
        it('b)', '<mark>¿Qué ocurre si se le agrega un material aislante entre las placas? ¿Porqué ocurre eso? ¿Un aislante y un dieléctrico son la misma cosa</mark> desde el punto de vista eléctrico?',
           'La capacidad aumenta κ veces: el material se polariza, el campo adentro baja a E<sub>0</sub>/κ y con la misma carga baja V. Sí: un dieléctrico es un aislante que se polariza en un campo eléctrico.'),
        it('c)', 'Cuatro condensadores se conectan según se indica en la figura. Calcular:'),
        it2('I.', '<mark>Capacidad equivalente</mark> y', f'C<sub>eq</sub> = {r["ceqr"] * 1e6:.0f} μF' + ATRAS),
        it2('II.', '<mark>la carga en <b>C<sub>2</sub></b>.</mark>', f'Q<sub>2</sub> = {n(r["Q2r"] * 1e6, 1)} μC'),
        '<div style="margin-left:18pt">Datos: <b><i>C<sub>1</sub>=6μF; C<sub>2</sub>=3μF; C<sub>3</sub>=6μF; C<sub>4</sub>=6μF y Q<sub>4</sub>=81μC</i></b></div>'], fig=fig_caps_rec())
    c2 = c('2.', u('Corriente Eléctrica y Ley de Ohm') + ':', items=[
        it('a)', '<mark>¿Qué es la corriente eléctrica? ¿Qué la produce o genera?</mark>', 'I = dQ/dt [A]: la carga que atraviesa una sección por segundo. La produce una diferencia de potencial (un campo eléctrico) que mueve las cargas libres.'),
        it('b)', 'A nivel microscópico, <mark>¿qué es lo que produce que haya una resistencia a la circulación de corriente? ¿la temperatura influye en la corriente que circula? ¿Porqué?</mark>',
           'Los choques de los electrones con los iones de la red. Sí: con más temperatura los iones vibran más, hay más choques, R sube y con la misma tensión circula menos corriente.'),
        '<div class="con"><div class="tx">' + it('c)', 'En el circuito de la figura se pide:') +
        it2('I.', '<mark>calcular <i>R<sub>4</sub></i>.</mark>', f'R<sub>4</sub> = 300 V/3,5 A = {n(r["R4"], 1)} Ω' + ATRAS) +
        it2('II.', '<mark>la Potencia Eléctrica disipada por cada resistencia.</mark>', f'P<sub>1</sub> = {Pr[0]:.0f} W · P<sub>2</sub> = {Pr[1]:.0f} W · P<sub>3</sub> = {Pr[2]:.0f} W · P<sub>4</sub> = {Pr[3]:.0f} W') +
        '</div><div class="fg">' + fig_res_rec(True) + '</div></div>'])
    c3 = c('3.', 'Los dos alambres mostrados se cruzan entre sí en el plano del papel. Siendo <b><i>d=2 cm</i></b> e <b><i>i<sub>1</sub> = i<sub>2</sub> = 50 A</i></b> en los sentidos indicados, se pide:', items=[
        it('a)', '<mark>Determinar módulo, dirección y sentido del campo magnético resultante en los puntos <b><i>P</i></b> y <b><i>Q</i></b>.</mark>',
           f'B<sub>P</sub> = 0 · B<sub>Q</sub> = 1×10⁻³ T, perpendicular a la hoja, saliente' + ATRAS),
        '<div style="margin:6pt 0 0 30pt"><i>μ<sub>o</sub> = 4π×10<sup>-7</sup> [T.m/A]</i></div>'], fig=fig_cruce(True))
    c4 = c('4.', u('Flujo magnético Φ<sub>m</sub>'), items=[
        it('a)', '<mark>Escribir la ecuación (definición) del flujo magnético, sus unidades en el SI y explicar; ¿es un vector?</mark>',
           'Φ<sub>B</sub> = ∫B·dA = B·A·cos θ [Wb = T·m²]: cuántas líneas de campo atraviesan la superficie. No es un vector: es un producto escalar.'),
        it('b)', f'Una espira cuadrada de alambre, de lado <b><i>l = 5.0 cm</i></b>, está en un campo magnético uniforme <b><i>|{vec("B")}| = 0,16 T</i></b> Calcular el flujo magnético en la espira cuando {vec("<b>B</b>")}'),
        it2('I.', '<mark>es perpendicular a la cara de la espira y</mark>', f'Φ = B·A = 0,16·(0,05)² = {n(r["Fa"] * 1e4, 1)}×10⁻⁴ Wb'),
        it2('II.', f'<mark>cuando {vec("<b>B</b>")} forma un ángulo de <b><i>30°</i></b> con el área de la espira.</mark>', f'Φ = B·A·cos 30° = {n(r["Fb"] * 1e4, 2)}×10⁻⁴ Wb'),
        it2('III.', '<mark>¿Cuál es la magnitud de la corriente promedio en la espira</mark> si ésta tiene una resistencia de <b><i>0.012 Ω</i></b> y hace girar desde la posición <i>b)</i> a la posición <i>a)</i> en <b><i>0.14 s</i></b>?',
            f'ε = ΔΦ/Δt = {n(r["eps"] * 1e4, 2)}×10⁻⁴ V → I = ε/R = {n(r["Iesp"], 3)} A' + ATRAS)])
    hoja = f'<div class="hj srf">{cab}{c1}{c2}{c3}{c4}</div>'
    f1 = dev_mano('La pila está en serie con C4: la batería, C4 y el grupo de arriba (C1, C3 y C2) forman una sola malla.',
                  'C1 y C3 en serie: C<sub>13</sub> = 6·6/(6 + 6) = 3 μF · en paralelo con C2: C<sub>123</sub> = 3 + 3 = 6 μF',
                  f'I) C<sub>123</sub> en serie con C4: C<sub>eq</sub> = 6·6/(6 + 6) = <b>3 μF</b>',
                  f'En serie todos tienen la misma carga: Q = Q<sub>4</sub> = 81 μC → V = Q/C<sub>eq</sub> = {r["Vr"]:.0f} V',
                  f'II) V del paralelo = 81 μC/6 μF = {n(r["Vp"], 1)} V → Q<sub>2</sub> = C<sub>2</sub>·V = 3 μF·{n(r["Vp"], 1)} V = <b>{n(r["Q2r"] * 1e6, 1)} μC</b> (Q<sub>1</sub> = Q<sub>3</sub> = 40,5 μC)')
    f2 = dev_mano('R1 + R2 = 300 Ω, R3 y R4 son tres ramas en paralelo con la fuente: todas a 300 V.',
                  'I<sub>12</sub> = 300/300 = 1 A · I<sub>3</sub> = 300/75 = 4 A → I<sub>4</sub> = 8,5 − 1 − 4 = 3,5 A',
                  f'I) R<sub>4</sub> = 300 V/3,5 A = <b>{n(r["R4"], 1)} Ω</b>',
                  f'II) P<sub>1</sub> = 1²·180 = <b>{Pr[0]:.0f} W</b> · P<sub>2</sub> = 1²·120 = <b>{Pr[1]:.0f} W</b> · P<sub>3</sub> = 4²·75 = <b>{Pr[2]:.0f} W</b> · P<sub>4</sub> = 300·3,5 = <b>{Pr[3]:.0f} W</b>',
                  f'suman {sum(Pr):.0f} W = 300 V·8,5 A')
    f3 = dev_mano(f'Cada hilo está a d = 0,02 m de P y de Q: B = μ<sub>0</sub>·i/(2π·d) = 4π×10⁻⁷·50/(2π·0,02) = {n(r["Bh"] * 1e4, 1)}×10⁻⁴ T',
                  'Hilo vertical (i<sub>1</sub> hacia abajo): a su derecha el campo sale de la hoja, en P y en Q.',
                  'Hilo horizontal (i<sub>2</sub> hacia la izquierda): arriba (P) el campo entra a la hoja; abajo (Q) sale.',
                  'P: 5×10⁻⁴ (sale) − 5×10⁻⁴ (entra) = <b>0</b>',
                  f'Q: 5×10⁻⁴ + 5×10⁻⁴ = <b>{n(r["BQ"] * 1e3, 0)}×10⁻³ T</b>, perpendicular a la hoja y saliente')
    f4 = dev_mano('A = l² = (0,05 m)² = 2,5×10⁻³ m²',
                  f'I) B perpendicular a la cara (paralelo al vector área): Φ = B·A = 0,16·2,5×10⁻³ = <b>{n(r["Fa"] * 1e4, 1)}×10⁻⁴ Wb</b>',
                  f'II) el vector área (normal a la espira) forma 30° con B: Φ = B·A·cos 30° = <b>{n(r["Fb"] * 1e4, 2)}×10⁻⁴ Wb</b>',
                  f'III) ε = |ΔΦ|/Δt = ({n(r["Fa"] * 1e4, 1)} − {n(r["Fb"] * 1e4, 2)})×10⁻⁴/0,14 = {n(r["eps"] * 1e4, 2)}×10⁻⁴ V',
                  f'I = ε/R = {n(r["eps"] * 1e4, 2)}×10⁻⁴/0,012 = <b>{n(r["Iesp"], 3)} A</b> (unos 32 mA)')
    return hoja + desarrollo('Recuperatorio 2º parcial 2024', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4)])


def p2_repaso(r):
    hoja = ('<div class="hj cal"><div style="font-family:\'Liberation Sans\',sans-serif;font-size:12pt;margin:0 0 12pt">Ejercicios tipo 2º parcial</div>' +
            c('1-', 'Dos alambres largos fijos paralelos, <i>A</i> y <i>B</i>, están separados 10 cm en aire y llevan 40 A y 20 A, respectivamente, en direcciones opuestas. <mark>Determine el campo resultante en una línea a medio camino entre los alambres</mark> y paralela a ellos.',
              notas=[mano(f'B = {n(r["Bmed"] * 1e4, 1)}×10⁻⁴ T, perpendicular al plano de los alambres' + ATRAS)]) +
            c('2-', 'En el siguiente circuito, calcular:', items=[
                it('a)', '<mark>Capacidad equivalente entre los puntos <b>a</b> y <b>b</b>.</mark>', f'C<sub>eq</sub> = {n(r["ce2"])} μF' + ATRAS),
                it('b)', '<mark>Carga en cada capacitor.</mark>', f'Q<sub>1</sub> = Q<sub>5</sub> = {n(r["Q2t"], 1)} μC · Q<sub>2</sub> = {n(r["Q2c"], 1)} μC · Q<sub>3</sub> = Q<sub>4</sub> = {n(r["Q34"], 1)} μC'),
                it('c)', '<mark>Diferencia de potencial en los bornes de cada capacitor.</mark>', f'V<sub>1</sub> = V<sub>5</sub> = {r["V15"]:.0f} V · V<sub>2</sub> = {r["Vx"]:.0f} V · V<sub>3</sub> = V<sub>4</sub> = {r["Vx"] / 2:.0f} V')], fig=fig_caps_rep2()) +
            c('3-', 'En el circuito de la figura encontrar:', items=[
                it('a)', '<mark>La resistencia equivalente.</mark>', f'R<sub>eq</sub> = {n(r["Req2"], 1)} Ω' + ATRAS),
                it('b)', '<mark>Las corrientes <b>I<sub>1</sub></b> e <b>I<sub>2</sub></b>.</mark>', f'I<sub>1</sub> = {n(r["I1"])} A · I<sub>2</sub> = {r["I2b"]:.0f} A')], fig=fig_res_rep2()) + '</div>')
    f1 = dev_mano('Cada alambre está a 5 cm de la línea media: B<sub>A</sub> = μ<sub>0</sub>·I/(2π·r) = 2×10⁻⁷·40/0,05 = 1,6×10⁻⁴ T · B<sub>B</sub> = 2×10⁻⁷·20/0,05 = 0,8×10⁻⁴ T',
                  'Con corrientes opuestas, entre los alambres los dos campos apuntan para el mismo lado (mano derecha): se suman.',
                  f'B = 1,6×10⁻⁴ + 0,8×10⁻⁴ = <b>{n(r["Bmed"] * 1e4, 1)}×10⁻⁴ T</b>, perpendicular al plano de los alambres')
    f2 = dev_mano('C3 y C4 en serie: C<sub>34</sub> = 4,2/2 = 2,1 μF · con C2 en paralelo: C<sub>234</sub> = 2,1 + 4,2 = 6,3 μF',
                  f'a) C1, C<sub>234</sub> y C5 en serie: 1/C<sub>eq</sub> = 1/8,4 + 1/6,3 + 1/8,4 → C<sub>eq</sub> = <b>{n(r["ce2"])} μF</b>',
                  f'b) Q = C<sub>eq</sub>·V = 2,52 μF·220 V = {n(r["Q2t"], 1)} μC = Q<sub>1</sub> = Q<sub>5</sub> (en serie, la misma carga)',
                  f'c) V<sub>1</sub> = V<sub>5</sub> = {n(r["Q2t"], 1)}/8,4 = <b>{r["V15"]:.0f} V</b> · V<sub>2</sub> = {n(r["Q2t"], 1)}/6,3 = <b>{r["Vx"]:.0f} V</b> (66 + 88 + 66 = 220 V)',
                  f'Q<sub>2</sub> = 4,2·88 = <b>{n(r["Q2c"], 1)} μC</b> · Q<sub>3</sub> = Q<sub>4</sub> = 2,1·88 = <b>{n(r["Q34"], 1)} μC</b> → V<sub>3</sub> = V<sub>4</sub> = {n(r["Q34"], 1)}/4,2 = <b>{r["Vx"] / 2:.0f} V</b>')
    f3 = dev_mano('R1 y R2 van entre el borne + y el mismo nodo: R<sub>12</sub> = 6·12/18 = 4 Ω · con R3 en serie: 4 + 2 = 6 Ω (rama izquierda)',
                  'R4 y R5 en paralelo: R<sub>45</sub> = 9·18/27 = 6 Ω · con R6 en serie: 3 + 6 = 9 Ω (rama derecha)',
                  f'a) las dos ramas en paralelo con la pila: R<sub>eq</sub> = 6·9/(6 + 9) = <b>{n(r["Req2"], 1)} Ω</b>',
                  f'b) I<sub>1</sub> = 12 V/3,6 Ω = <b>{n(r["I1"])} A</b> · I<sub>2</sub> (por R3, rama izquierda) = 12/6 = <b>{r["I2b"]:.0f} A</b>',
                  f'por la rama derecha: 12/9 = {n(r["Irama"])} A → 2 + 1,33 = 3,33 A ✓')
    return hoja + desarrollo('Ejercicios tipo 2º parcial · 2K10 · 2024', [('1', '', f1), ('2', '', f2), ('3', '', f3)])


def guardar(paginas, destino, titulo, chromium, tmp):
    import pymupdf
    final = pymupdf.open()
    for i, cuerpo in enumerate(paginas):
        crudo = os.path.join(tmp, f'p{i}.pdf')
        SP.a_pdf_largo(cuerpo, crudo, chromium, CSS)
        final.insert_pdf(pymupdf.open(crudo))
    final.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    final.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    final.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(final), 'página(s)')


EXAMENES = (
    ('p1', 'parcial-teorico-2024-resuelto', 'Física 2 · 1º parcial teórico 2024 (resuelto)', p1_teorico),
    ('p1', 'repaso-1er-parcial-2024-resuelto', 'Física 2 · Repaso del 1º parcial 2024 (resuelto)', p1_repaso),
    ('p1', 'parcial-practico-2022-resuelto', 'Física 2 · 1º parcial práctico 2022 (resuelto)', p1_2022),
    ('p2', 'parcial-2024-resuelto', 'Física 2 · 2º parcial 2024 (resuelto)', p2_2024),
    ('p2', 'recuperatorio-2024-resuelto', 'Física 2 · Recuperatorio del 2º parcial 2024 (resuelto)', p2_recuperatorio),
    ('p2', 'repaso-2do-parcial-2024-resuelto', 'Física 2 · Ejercicios tipo 2º parcial 2024 (resueltos)', p2_repaso),
)


def main():
    r = cuentas()
    comprobar(r)
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte, nombre, titulo, fn in EXAMENES:
            if filtro and filtro not in nombre: continue
            guardar([fn(r)], os.path.join(MAT, parte, 'parciales', nombre + '.pdf'), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
