#!/usr/bin/env python3
"""Análisis Numérico (22) · 3º parcial (el que la cátedra llama «2do. Parcial»: mínimos cuadrados, ecuaciones no lineales y
ecuaciones diferenciales) «en papel», resuelto a mano.
Cada examen va en una página larga: la hoja de la cátedra pasada en limpio (encabezado, consignas, tablas de datos) con la
resolución a mano encima, y abajo de la línea punteada el desarrollo: la tabla de mínimos cuadrados con las ecuaciones
normales y los dos funcionales S, la tabla de Newton-Raphson, la de Euler mejorado o Runge-Kutta, y la teoría con sus gráficos.
Las cuentas se hacen con 4 decimales como pide la hoja (f(x) con 6 en Newton-Raphson, para que el redondeo no frene el método)
y se comprueban al correr el script.
Salida: material/analisis-numerico/p3/parciales/<nombre>.pdf
Uso, desde la raíz:  python3 herramientas/quiz/an_p3.py [parte del nombre]
"""
import math, os, sys
from decimal import Decimal, ROUND_HALF_UP
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from an_papel import *            # noqa: E402,F401,F403
import an_papel as P              # noqa: E402

ln, e, sen, cos = math.log, math.exp, math.sin, math.cos

P.CSS += """
.an table.dat { border-collapse: collapse; margin: 4pt 0 4pt 22pt; font-family: Arial, 'Liberation Sans', sans-serif; font-size: 9.4pt; }
.an table.dat td { border: .7pt solid #333; padding: 1pt 7pt; min-width: 40pt; text-align: center; }
.an table.dat td.g { background: #d4d4d4; }
.an table.dat td.l { text-align: center; min-width: 70pt; }
.an .tema { font-size: 16pt; font-weight: 700; margin: 2pt 0 1pt; }
.an .temasb { border: .8pt solid #555; border-bottom: 0; padding: 1pt 5pt 0; font-style: italic; font-size: 10.2pt; }
.an .ar { font-family: Arial, 'Liberation Sans', sans-serif; font-size: 10.4pt; }
.an .pts { font-size: 9.6pt; }
table.tm.ch { font-size: 11.5pt; }
table.tm.ch td, table.tm.ch th { padding: 1pt 4pt; }
.dev .c .mano.t { font-size: 13pt; }
"""


# ───────────────────────── cuentas ─────────────────────────
def R(v, d=4):
    """redondeo «a mano» (la mitad hacia arriba), no el de la computadora: 2,33595 → 2,3360"""
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(float(round(float(v), 10)))).quantize(q, ROUND_HALF_UP))
def rc(v): return R(v) if abs(v) >= .01 else R(v, 6)
def nf(v): return n4(v, 6) if 0 < abs(v) < .01 else n4(v)
def nx(v): return fmt(v) if abs(v * 100 - round(v * 100)) < 1e-9 else n4(v)


def nr(f, df, x0, tolx=None, toly=None, d=4, n=30):
    """Newton-Raphson: x con d decimales, f(x) y f′(x) con 6 (con 4 el redondeo de f frena el método cerca de la raíz)"""
    filas, x = [], x0
    for i in range(n):
        fx, dfx = R(f(x), 6), R(df(x), 6)
        x1 = R(x - fx / dfx, d); dx = R(abs(x1 - x), d); fy = R(f(x1), 6)
        filas.append((i, x, fx, dfx, x1, dx, fy))
        if (tolx is None or dx <= tolx) and (toly is None or abs(fy) <= toly): return filas
        x = x1
    raise AssertionError('Newton-Raphson no converge')


def tabla_nr(filas, fx='f', dfx='f′', d=4):
    enc = ['i', 'x<sub>i</sub>', f'{fx}(x<sub>i</sub>)', f'{dfx}(x<sub>i</sub>)', 'x<sub>i+1</sub>', 'dx = |x<sub>i+1</sub> − x<sub>i</sub>|', f'dy = |{fx}(x<sub>i+1</sub>)|']
    return tabla(enc, [(i, n4(x, d), nf(a), nf(b), n4(x1, d), n4(dx, d), nf(abs(fy))) for i, x, a, b, x1, dx, fy in filas], resaltar=(len(filas) - 1,))


def mc(xs, ys, fis):
    """mínimos cuadrados con las sumas a 4 decimales; fis: funciones φ_j (None = la constante 1)"""
    n, m = len(xs), len(fis)
    Pm = [[1.0 if f is None else f(x) for f in fis] for x in xs]          # φ exactas; cada producto se redondea a 4 decimales
    A = [[R(sum(R(Pm[k][i] * Pm[k][j]) for k in range(n))) for j in range(m)] for i in range(m)]
    b = [R(sum(R(ys[k] * Pm[k][i]) for k in range(n))) for i in range(m)]
    c = [rc(v) for v in np.linalg.solve(np.array(A, float), np.array(b, float))]
    return Pm, A, b, c


def S(xs, ys, f):
    filas = [(x, y, R(f(x)), R((y - R(f(x))) ** 2)) for x, y in zip(xs, ys)]
    return filas, R(sum(r[3] for r in filas))


PROD = {('x', 'x'): 'x²', ('x²', 'x²'): 'x⁴', ('x', 'x²'): 'x³', ('x²', 'x'): 'x³'}


def tabla_mc(xs, ys, Pm, nom):
    """la tabla de las sumas: x, y, cada φ, los productos φᵢ·φⱼ y los y·φⱼ (la constante 1 no suma columnas: Σ1 = n)"""
    n, m = len(xs), len(nom)
    cols = [('x', [nx(x) for x in xs], n4(R(sum(xs))) if 'x' in nom else ''), ('y', [nx(y) for y in ys], n4(R(sum(ys))))]
    for j in range(m):
        if nom[j] not in ('x', '1'):
            cols.append((nom[j], [n4(R(Pm[k][j])) for k in range(n)], n4(R(sum(R(Pm[k][j]) for k in range(n))))))
    for i in range(m):
        for j in range(i, m):
            if '1' in (nom[i], nom[j]): continue
            v = [R(Pm[k][i] * Pm[k][j]) for k in range(n)]
            h = PROD.get((nom[i], nom[j])) or (f'({nom[i]})²' if i == j else f'{nom[i]}·{nom[j]}')
            if h not in [cc[0] for cc in cols]:          # x·x = x² ya está como columna de φ
                cols.append((h, [n4(a) for a in v], n4(R(sum(v)))))
    for j in range(m):
        if nom[j] == '1': continue
        v = [R(ys[k] * Pm[k][j]) for k in range(n)]
        cols.append((f'y·{nom[j]}', [n4(a) for a in v], n4(R(sum(v)))))
    h = '<table class="tm ch"><tr>' + ''.join(f'<th>{c[0]}</th>' for c in cols) + '</tr>'
    for k in range(n): h += '<tr>' + ''.join(f'<td>{c[1][k]}</td>' for c in cols) + '</tr>'
    suma = [c[2] for c in cols]; suma[0] = ('Σ ' + suma[0]) if suma[0] else 'Σ'
    return h + '<tr>' + ''.join(f'<td class="hl">{v}</td>' for v in suma) + '</tr></table>'


def normales(A, b, nc=('c₁', 'c₂', 'c₃')):
    m = len(A)
    lineas = []
    for i in range(m):
        t = ' + '.join(f'{n4(A[i][j])}·{nc[j]}' for j in range(m)).replace('+ −', '− ')
        lineas.append(f'{t} = {n4(b[i])}')
    return lineas


def gauss_pasos(A, b):
    """eliminación de Gauss (sin pivoteo): las filas triangulares, para escribirlas"""
    M = [list(map(float, A[i])) + [float(b[i])] for i in range(len(A))]
    n = len(M)
    for k in range(n):
        for i in range(k + 1, n):
            fct = M[i][k] / M[k][k]
            M[i] = [a - fct * c for a, c in zip(M[i], M[k])]
    return M


def tabla_S(filas, Sv, nombre):
    return tabla(['x', 'y', f'{nombre}(x)', f'[y − {nombre}(x)]²'], [(nx(x), nx(y), n4(fx), n4(r)) for x, y, fx, r in filas] + [('', '', 'S =', n4(Sv))], resaltar=(len(filas),))


def heun(f, x, y, h, n):
    out = []
    for i in range(n):
        k1 = R(f(x, y)); yp = R(y + h * k1); k2 = R(f(x + h, yp)); y1 = R(y + h / 2 * (k1 + k2))
        out.append((x, y, k1, yp, k2, y1)); x = R(x + h, 6); y = y1
    return out


def tabla_heun(filas):
    return tabla(['x<sub>m</sub>', 'y<sub>m</sub>', 'k₁ = f(x<sub>m</sub>, y<sub>m</sub>)', 'y* = y<sub>m</sub> + h·k₁', 'k₂ = f(x<sub>m+1</sub>, y*)', 'y<sub>m+1</sub> = y<sub>m</sub> + ' + F('h', '2') + '(k₁ + k₂)'],
                 [(nx(x), n4(y), n4(k1), n4(yp), n4(k2), n4(y1)) for x, y, k1, yp, k2, y1 in filas], resaltar=(len(filas) - 1,))


def heun2(Fn, x, Y, h, n):
    out = []
    for i in range(n):
        k1 = [R(v) for v in Fn(x, Y)]; Yp = [R(a + h * b) for a, b in zip(Y, k1)]; k2 = [R(v) for v in Fn(x + h, Yp)]
        Y1 = [R(a + h / 2 * (b + c)) for a, b, c in zip(Y, k1, k2)]
        out.append((x, Y, k1, Yp, k2, Y1)); x = R(x + h, 6); Y = Y1
    return out


def tabla_heun2(filas, fmt_n=n4):
    enc = ['x<sub>m</sub>', 'y<sub>m</sub>', 'z<sub>m</sub>', 'k₁<sub>y</sub> = z', 'k₁<sub>z</sub> = g', 'y*', 'z*', 'k₂<sub>y</sub> = z*', 'k₂<sub>z</sub> = g*', 'y<sub>m+1</sub>', 'z<sub>m+1</sub>']
    return tabla(enc, [(nx(x), fmt_n(Y[0]), fmt_n(Y[1]), fmt_n(k1[0]), fmt_n(k1[1]), fmt_n(Yp[0]), fmt_n(Yp[1]), fmt_n(k2[0]), fmt_n(k2[1]), fmt_n(Y1[0]), fmt_n(Y1[1]))
                       for x, Y, k1, Yp, k2, Y1 in filas], resaltar=(len(filas) - 1,)).replace('class="tm"', 'class="tm ch"')


def rk4(f, x, y, h, n):
    out = []
    for i in range(n):
        k1 = R(f(x, y)); k2 = R(f(x + h / 2, R(y + h / 2 * k1))); k3 = R(f(x + h / 2, R(y + h / 2 * k2))); k4 = R(f(x + h, R(y + h * k3)))
        y1 = R(y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)); out.append((x, y, k1, k2, k3, k4, y1)); x = R(x + h, 6); y = y1
    return out


# ───────────────────────── la hoja ─────────────────────────
def tdat(filas, gris=True, l=False):
    """tabla de datos impresa en la hoja: la primera columna es el rótulo"""
    h = '<table class="dat">'
    for f in filas:
        h += '<tr>' + ''.join(f'<td class="{"g " if (gris and j == 0) else ""}{"l" if (l and j == 0) else ""}">{v}</td>' for j, v in enumerate(f)) + '</tr>'
    return h + '</table>'


def sub(t): return f'<p class="sub">{t}</p>'


CRIT = 'Se tendrá en cuenta, fundamentalmente, el proceso efectuado y la pertinencia conceptual planteada en cada desarrollo.'
CRIT_78 = CRIT + ' A los efectos de la nota se requiere un 55% del puntaje para obtener una nota de 4(cuatro) y un 78% para obtener un 8(ocho).'
CRIT_68 = CRIT + ' A los efectos de la nota se requiere un 55% del puntaje para obtener una nota de 4(cuatro) y un 68% para obtener un 7(siete)'


# ───────────────────────── gráficos de la teoría ─────────────────────────
class Lienzo:
    def __init__(self, xr, yr, ancho=300, alto=170, mano=True, abajo=18):
        self.abajo = abajo
        self.x0, self.x1 = xr; self.y0, self.y1 = yr; self.w, self.h = ancho, alto
        self.col = AZUL if mano else '#111'; self.fam = 'Mano' if mano else 'Carlito'; self.fs = 13 if mano else 9
        self.s = []
        P._MID[0] += 1; self.mid = f'lz{P._MID[0]}'

    def X(self, x): return (x - self.x0) / (self.x1 - self.x0) * self.w
    def Y(self, y): return (self.y1 - y) / (self.y1 - self.y0) * self.h

    def ejes(self, rx='x', ry='y', ox=0, oy=0):
        g = '#64748b' if self.col == AZUL else '#111'
        self.s.append(f'<g stroke="{g}" stroke-width=".8" fill="none"><line x1="0" y1="{self.Y(oy):.1f}" x2="{self.w}" y2="{self.Y(oy):.1f}" marker-end="url(#{self.mid})"/>'
                      f'<line x1="{self.X(ox):.1f}" y1="{self.h}" x2="{self.X(ox):.1f}" y2="0" marker-end="url(#{self.mid})"/></g>')
        self.txt(self.x1, oy, rx, dx=-2, dy=13); self.txt(ox, self.y1, ry, dx=5, dy=8)

    def curva(self, f, a, b, ancho=1.5, guion=False, col=None):
        ts = np.linspace(a, b, 120)
        pts = ' '.join(f'{self.X(t):.1f},{self.Y(f(t)):.1f}' for t in ts)
        self.s.append(f'<polyline points="{pts}" fill="none" stroke="{col or self.col}" stroke-width="{ancho}"{" stroke-dasharray=\"4 3\"" if guion else ""}/>')

    def linea(self, p, q, ancho=1.1, guion=False, col=None):
        self.s.append(f'<line x1="{self.X(p[0]):.1f}" y1="{self.Y(p[1]):.1f}" x2="{self.X(q[0]):.1f}" y2="{self.Y(q[1]):.1f}" stroke="{col or self.col}" '
                      f'stroke-width="{ancho}"{" stroke-dasharray=\"3 2.5\"" if guion else ""}/>')

    def punto(self, p, r=2.2): self.s.append(f'<circle cx="{self.X(p[0]):.1f}" cy="{self.Y(p[1]):.1f}" r="{r}" fill="{self.col}"/>')

    def txt(self, x, y, t, dx=0, dy=0, anc='start', fs=None):
        self.s.append(f'<text x="{self.X(x) + dx:.1f}" y="{self.Y(y) + dy:.1f}" font-size="{fs or self.fs}" text-anchor="{anc}">{t}</text>')

    def llave(self, xa, xb, y, t):
        """una cota horizontal con su rótulo (h)"""
        self.linea((xa, y), (xb, y), .8); self.linea((xa, y - .03 * (self.y1 - self.y0)), (xa, y + .03 * (self.y1 - self.y0)), .8)
        self.linea((xb, y - .03 * (self.y1 - self.y0)), (xb, y + .03 * (self.y1 - self.y0)), .8)
        self.txt((xa + xb) / 2, y, t, dy=13, anc='middle')

    def svg(self):
        return (f'<svg viewBox="-22 -10 {self.w + 46} {self.h + 10 + self.abajo}" width="{self.w + 46}" xmlns="http://www.w3.org/2000/svg" font-family="{self.fam}" fill="{self.col}">'
                f'<defs><marker id="{self.mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>'
                + ''.join(self.s) + '</svg>')


def fig_nr(pasos=2):
    """Newton-Raphson: la tangente en (x_k, f(x_k)) corta al eje en x_{k+1}"""
    f = lambda x: .18 * x * x - .8; df = lambda x: .36 * x
    L = Lienzo((0, 5.8), (-1.1, 4.4), 300, 170)
    L.ejes('x', 'f(x)')
    L.curva(f, .4, 5.5)
    x = 5.0; xs = [x]
    for k in range(pasos):
        x1 = x - f(x) / df(x)
        L.linea((x, 0), (x, f(x)), .8, True); L.punto((x, f(x)))
        L.linea((x + .35, f(x) + .35 * df(x)), (x1, 0), 1.1)
        L.txt(x, 0, f'x<tspan font-size="9" dy="3">{k}</tspan>', dx=-4, dy=14)
        if k == 0: L.txt(x, f(x) / 2, 'f(x₀)', dx=4); L.txt(x1, 0, 'α', dx=9, dy=-3)
        x = x1; xs.append(x)
    L.txt(x, 0, f'x<tspan font-size="9" dy="3">{pasos}</tspan>', dx=-4, dy=14)
    r = math.sqrt(.8 / .18); L.punto((r, 0), 1.8); L.txt(r, 0, 'ε', dx=-12, dy=-5)
    L.txt(4.2, 3.9, 'tangente', fs=11)
    return L.svg()


def fig_em():
    """Euler mejorado: L1 (pendiente al principio), L2 (pendiente en el punto que predice Euler) y L3 (el promedio)"""
    y = lambda x: 1 + .4 * (x - 1) + .25 * (x - 1) ** 2 + .056 * (x - 1) ** 3
    L = Lienzo((0, 4.2), (0, 4.0), 300, 185)
    L.ejes('x', 'y')
    L.curva(y, .6, 3.5); L.txt(3.45, y(3.45), 'y(x)', dx=3, dy=-2)
    xm, xm1, ym = 1, 3, 1
    yp = ym + 2 * .4; s2 = 1.6; ym1 = ym + 2 * (.4 + s2) / 2
    L.linea((xm - .3, ym - .12), (xm1 + .45, yp + .18)); L.txt(xm1 + .45, yp + .18, 'L1', dx=3, dy=8)
    L.linea((xm1 - .3, yp - .3 * s2), (xm1 + .25, yp + .25 * s2)); L.txt(xm1 + .25, yp + .25 * s2, 'L2', dx=2, dy=-2)
    L.linea((xm, ym), (xm1 + .15, ym1 + .15), 1.3); L.txt(xm1 + .15, ym1 + .15, 'L3', dx=3, dy=6)
    for p in ((xm, ym), (xm1, yp), (xm1, ym1), (xm1, y(xm1))): L.punto(p)
    L.linea((xm, 0), (xm, ym), .7, True); L.linea((xm1, 0), (xm1, y(xm1)), .7, True)
    L.linea((0, ym), (xm, ym), .7, True); L.txt(0, ym, 'y<tspan font-size="9" dy="3">m</tspan>', dx=-20, dy=4)
    L.txt(xm1, yp, 'y* (Euler)', dx=6, dy=16, fs=11)
    L.txt(xm1, ym1, 'y<tspan font-size="8" dy="3">m+1</tspan>', dx=-30, dy=12, fs=11)
    L.txt(xm1, y(xm1), 'y(x<tspan font-size="8" dy="3">m+1</tspan><tspan dy="-3">) exacto</tspan>', dx=-78, dy=-4, fs=11)
    L.linea((xm1 + .55, ym1), (xm1 + .55, y(xm1)), 1.0); L.txt(xm1 + .55, (ym1 + y(xm1)) / 2, 'error', dx=4, dy=4, fs=11)
    L.linea((xm1 + .45, ym1), (xm1 + .65, ym1), .8); L.linea((xm1 + .45, y(xm1)), (xm1 + .65, y(xm1)), .8)
    L.txt(xm, 0, 'x<tspan font-size="9" dy="3">m</tspan>', dx=-4, dy=14); L.txt(xm1, 0, 'x<tspan font-size="9" dy="3">m+1</tspan>', dx=-8, dy=14)
    L.llave(xm, xm1, .35, 'h')
    return L.svg()


def fig_pf():
    """punto fijo: la escalera entre y = G(x) y y = x"""
    G = lambda x: .8 + .55 * x - .03 * x * x
    L = Lienzo((0, 3.6), (0, 3.2), 260, 170)
    L.ejes('x', 'y')
    L.curva(lambda x: x, 0, 3.2, 1.0); L.txt(3.0, 3.0, 'y = x', dx=4)
    L.curva(G, 0, 3.4); L.txt(3.3, G(3.3), 'y = G(x)', dx=-10, dy=-8)
    x = .35; L.txt(x, 0, 'x₀', dx=-4, dy=14)
    L.linea((x, 0), (x, G(x)), .7, True)
    for k in range(4):
        g = G(x)
        L.linea((x, g), (g, g), .9); L.linea((g, g), (g, G(g)), .9)
        if k < 2: L.linea((g, 0), (g, g), .7, True); L.txt(g, 0, f'x<tspan font-size="9" dy="3">{k + 1}</tspan>', dx=-4, dy=14)
        x = g
    r = (.55 - 1 + math.sqrt((1 - .55) ** 2 + 4 * .03 * .8)) / (-.06)
    r = [t for t in np.roots([-.03, -.45, .8]) if 0 < t < 3][0]
    L.punto((r, r)); L.linea((r, 0), (r, r), .7, True); L.txt(r, 0, 'ε', dx=-3, dy=14)
    return L.svg()


def fig_euler_hoja():
    """el gráfico impreso del 25/06/2022: dos pasos de Euler (en negro, como en la hoja)"""
    L = Lienzo((0, 10.4), (0, 7.9), 360, 190, mano=False, abajo=34)
    oy = 3.52
    L.ejes('', 'y', ox=oy)
    y = lambda x: 2.2 * math.log(1 + 1.6 * (x - 3.6))
    xm, xm1, xm2, xf = 4.6, 6.4, 8.2, 9.6
    ym = y(xm); s1 = 2.2 * 1.6 / (1 + 1.6 * (xm - 3.6))
    A = ym + s1 * (xm1 - xm); C = ym + s1 * (xm2 - xm)
    xa = xm - ym / s1; xb = .5; s2 = A / (xm1 - xb); B = A + s2 * (xm2 - xm1)
    E = y(xm1)
    L.curva(y, 3.6, xf, 1.3); L.txt(xf, y(xf), 'y(x)', dx=4, dy=2)
    L.linea((xa, 0), (8.65, ym + s1 * (8.65 - xm))); L.txt(8.65, ym + s1 * (8.65 - xm), 'L', dx=3, dy=2)
    L.linea((xb, 0), (9.9, A + s2 * (9.9 - xm1))); L.txt(9.9, A + s2 * (9.9 - xm1), 'M', dx=3, dy=3)
    D = lambda x: A + s2 * (x - xm1) - .3 * (x - xm1) ** 2
    L.curva(D, xm1, xf, 1.0, guion=True); L.txt(xf, D(xf), 'D', dx=4, dy=-2)
    L.linea((xm1, E), (xf + .25, E), .7, True); L.txt(xf + .25, E, 'E', dx=3, dy=4)
    L.linea((xf, 0), (xf, D(xf)), .6, True)
    for v, t, hasta in ((C, 'C', xm2), (B, 'B', xm2), (A, 'A', xm1)):
        L.linea((oy, v), (hasta, v), .6, True); L.txt(oy, v, t, dx=-11, dy=3)
    L.linea((oy, ym), (xm, ym), .6, True); L.txt(oy, ym, 'y<tspan font-size="6.5" dy="2">m</tspan>', dx=3, dy=-3)
    for x, t, hasta in ((xm, 'm', ym), (xm1, 'm+1', A), (xm2, 'm+2', C)):
        L.linea((x, 0), (x, hasta), .6, True); L.txt(x, 0, f'x<tspan font-size="6.5" dy="2">{t}</tspan>', dx=-5, dy=11)
    L.txt(xa, 0, 'α', dx=3, dy=-2); L.txt(xb, 0, 'β', dx=13, dy=-3)
    for a, b in ((xm, xm1), (xm1, xm2)):
        L.linea((a, -.75), (b, -.75), .6); L.txt((a + b) / 2, -.75, 'h', dy=10, anc='middle')
    return L.svg()


def fig_raiz(f, xr, yr, raiz, ticks=(), rot='f(x)', x0=None, ancho=250, alto=110, en_curva=False):
    """la función cerca de la raíz, con la raíz marcada (y x₀ si se da); en_curva: marca el punto (x, f(x)), para un máximo"""
    L = Lienzo(xr, yr, ancho, alto)
    ox = 0 if xr[0] <= 0 <= xr[1] else xr[0]
    L.ejes('x', rot, ox=ox)
    L.curva(f, xr[0], xr[1] - .02 * (xr[1] - xr[0]))
    for t in ticks:
        L.linea((t, -.03 * (yr[1] - yr[0])), (t, .03 * (yr[1] - yr[0])), .8); L.txt(t, 0, fmt(t), dy=14, anc='middle', fs=11)
    if en_curva:
        L.linea((raiz, 0), (raiz, f(raiz)), .8, True); L.punto((raiz, f(raiz))); L.txt(raiz, 0, f'máx. en x = {n4(raiz)}', dy=-6, anc='middle', fs=11)
    else:
        L.punto((raiz, 0)); L.txt(raiz, 0, n4(raiz), dx=-3, dy=-6, anc='end', fs=11)
    if x0 is not None:
        L.linea((x0, 0), (x0, f(x0)), .8, True); L.punto((x0, f(x0)), 1.8); L.txt(x0, f(x0), 'x₀', dx=5, dy=4, fs=11)
    return L.svg()


def tvals(f, xs, rot='f(x)', d=4):
    """tabla de valores en fila, para encontrar el cambio de signo"""
    return ('<table class="tm"><tr><th>x</th>' + ''.join(f'<td>{nx(x)}</td>' for x in xs) + f'</tr><tr><th>{rot}</th>'
            + ''.join(f'<td>{n4(f(x), d)}</td>' for x in xs) + '</tr></table>')


def resolver_mc(xs, ys, fis, nom, f_dada, nombre_aj='f1', nombre_dada='f2', cn=('c₁', 'c₂', 'c₃'), gauss=False):
    """la función con coeficientes por mínimos cuadrados contra la dada: devuelve los c, los dos S y el desarrollo"""
    Pm, A, b, c = mc(xs, ys, fis, )
    m = len(fis)
    f_aj = lambda x: sum(c[j] * (1 if fis[j] is None else fis[j](x)) for j in range(m))
    fa, Sa = S(xs, ys, f_aj); fd, Sd = S(xs, ys, f_dada)
    phis = ' ; '.join(f'φ<sub>{j + 1}</sub> = {nom[j]}' for j in range(m))
    gen = [' + '.join(f'{cn[j]}·Σφ<sub>{i + 1}</sub>φ<sub>{j + 1}</sub>' for j in range(m)) + f' = Σy·φ<sub>{i + 1}</sub>' for i in range(m)]
    h = dev_mano(f'{nombre_aj}(x) = ' + ' + '.join(f'{cn[j]}·{nom[j]}' if nom[j] != '1' else cn[j] for j in range(m)) + f' → {phis}',
                 'Ecuaciones normales (∂S/∂c<sub>i</sub> = 0): ' + ' ; '.join(gen)) + tabla_mc(xs, ys, Pm, nom)
    h += dev_mano(*normales(A, b, cn))
    if gauss:
        T = gauss_pasos(A, b)
        h += dev_mano('Gauss: se hacen ceros debajo de la diagonal (f₂ − ' + F('a₂₁', 'a₁₁') + 'f₁, f₃ − ' + F('a₃₁', 'a₁₁') + 'f₁ y después f₃ − ' + F('a′₃₂', 'a′₂₂') + 'f₂):',
                      *[' + '.join(f'{n4(T[i][j]) if abs(T[i][j]) >= .01 else n4(T[i][j], 6)}·{cn[j]}' for j in range(i, m)).replace('+ −', '− ') + f' = {n4(T[i][m])}' for i in range(m)],
                      'y se despeja de abajo hacia arriba.')
    h += dev_mano('→ ' + ' ; '.join(f'{cn[j]} = {nf(c[j])}' for j in range(m)) + f' → {nombre_aj}(x) = ' +
                  ' + '.join(f'{nf(c[j])}·{nom[j]}' if nom[j] != '1' else nf(c[j]) for j in range(m)).replace('+ −', '− ').replace('·x²', 'x²').replace('·x ', 'x '))
    h += figs((tabla_S(fa, Sa, nombre_aj), f'S de {nombre_aj}'), (tabla_S(fd, Sd, nombre_dada), f'S de {nombre_dada}'))
    return dict(c=c, Sa=Sa, Sd=Sd, f=f_aj, html=h, A=A, b=b)


def f_txt(c, nom):
    """f escrita con los coeficientes"""
    t = ' + '.join(f'{nf(ci)}{"" if n == "1" else ("" if n[0] == "x" else " " if n[0] in "lL" else "·") + n}' for ci, n in zip(c, nom))
    return t.replace('+ −', '− ')


# ───────────────────────── teoría (a mano) ─────────────────────────
def dev_nr_formula(pasos=2):
    return dev_mano('Newton-Raphson sirve para encontrar una raíz ε de f(x) = 0 (ecuaciones no lineales).',
                    'Desde x<sub>k</sub> se traza la tangente a f en (x<sub>k</sub>, f(x<sub>k</sub>)); donde corta al eje x está x<sub>k+1</sub>:',
                    'tg α = f′(x<sub>k</sub>) = ' + F('f(x<sub>k</sub>)', 'x<sub>k</sub> − x<sub>k+1</sub>') + ' → x<sub>k</sub> − x<sub>k+1</sub> = ' + F('f(x<sub>k</sub>)', 'f′(x<sub>k</sub>)') + ' → ' +
                    box('x<sub>k+1</sub> = x<sub>k</sub> − ' + F('f(x<sub>k</sub>)', 'f′(x<sub>k</sub>)')),
                    'Es lo mismo que cortar Taylor en el primer término: f(x<sub>k+1</sub>) ≈ f(x<sub>k</sub>) + f′(x<sub>k</sub>)(x<sub>k+1</sub> − x<sub>k</sub>) = 0.',
                    'Se repite hasta que |x<sub>k+1</sub> − x<sub>k</sub>| y |f(x<sub>k+1</sub>)| quedan debajo de la tolerancia. Hace falta f′(x<sub>k</sub>) ≠ 0.') + \
        figs((fig_nr(pasos), f'x₀ → x₁ → {"x₂ → x₃" if pasos == 3 else "x₂"}: cada tangente acerca a ε'))


def dev_nr_cuadratica():
    return dev_mano('NR es un punto fijo con G(x) = x − ' + F('f(x)', 'f′(x)') + ' → G′(x) = 1 − ' + F('f′(x)² − f(x)·f″(x)', 'f′(x)²') + ' = ' + F('f(x)·f″(x)', 'f′(x)²'),
                    'En la raíz f(ε) = 0 → G′(ε) = 0 (con f′(ε) ≠ 0).',
                    'Se resta ε = G(ε) a x<sub>k+1</sub> = G(x<sub>k</sub>): x<sub>k+1</sub> − ε = G(x<sub>k</sub>) − G(ε). Taylor de G alrededor de ε:',
                    'G(x<sub>k</sub>) = G(ε) + G′(ε)(x<sub>k</sub> − ε) + ' + F('G″(ξ)', '2') + '(x<sub>k</sub> − ε)² , ξ entre x<sub>k</sub> y ε',
                    'Como G′(ε) = 0: x<sub>k+1</sub> − ε = ' + F('G″(ξ)', '2') + '(x<sub>k</sub> − ε)² → ' + box('e<sub>k+1</sub> = ' + F('G″(ξ)', '2') + '·e<sub>k</sub>²'),
                    'El error nuevo es proporcional al cuadrado del anterior: convergencia cuadrática. Si e<sub>k</sub> ≈ 10<sup>−2</sup>, e<sub>k+1</sub> ≈ 10<sup>−4</sup>: las cifras correctas se duplican en cada paso.',
                    'En un punto fijo cualquiera G′(ε) ≠ 0 y e<sub>k+1</sub> ≈ G′(ε)·e<sub>k</sub> (convergencia lineal, más lenta).',
                    'Condición de convergencia de NR: |G′(x)| = |f·f″ / f′²| &lt; 1 cerca de la raíz.')


def dev_pf(distinguir=False):
    lineas = ['Punto fijo: f(x) = 0 se escribe x = G(x); la raíz ε cumple ε = G(ε). Desde x₀ se itera x<sub>k+1</sub> = G(x<sub>k</sub>) hasta |x<sub>k+1</sub> − x<sub>k</sub>| &lt; tolerancia.',
              'Se resta: x<sub>k+1</sub> − ε = G(x<sub>k</sub>) − G(ε). Por Taylor (o el teorema del valor medio): G(x<sub>k</sub>) = G(ε) + G′(ξ<sub>k</sub>)(x<sub>k</sub> − ε), ξ<sub>k</sub> entre x<sub>k</sub> y ε',
              '→ x<sub>k+1</sub> − ε = G′(ξ<sub>k</sub>)·(x<sub>k</sub> − ε) → ' + box('e<sub>k+1</sub> = G′(ξ<sub>k</sub>)·e<sub>k</sub>'),
              'Si |G′(x)| ≤ L &lt; 1 en un intervalo alrededor de ε que contiene a x₀: |e<sub>k+1</sub>| ≤ L·|e<sub>k</sub>| ≤ … ≤ L<sup>k+1</sup>·|e₀| → 0, porque L<sup>k</sup> → 0.',
              'Condición de convergencia: ' + box('|G′(x)| &lt; 1') + ' cerca de la raíz. Si |G′| &gt; 1 los errores crecen y el método diverge.']
    if distinguir:
        lineas += ['Convergencia del proceso: lo que pasa con la sucesión x₀, x₁, x₂…: se acerca a ε, cada error es menor que el anterior (e<sub>k+1</sub> &lt; e<sub>k</sub>) y |x<sub>k+1</sub> − x<sub>k</sub>| → 0.',
                   'Condición de convergencia del método: la propiedad de G (|G′| &lt; 1) que garantiza, antes de iterar, que el proceso va a converger.']
    return dev_mano(*lineas) + figs((fig_pf(), 'la escalera entre y = G(x) e y = x baja hacia ε'))


def dev_em():
    return dev_mano('Problema de valor inicial: y′ = f(x, y), y(x₀) = y₀. Se avanza de a pasos h: x<sub>m+1</sub> = x<sub>m</sub> + h.',
                    'L1: tangente a la solución en (x<sub>m</sub>, y<sub>m</sub>), pendiente f(x<sub>m</sub>, y<sub>m</sub>). En x<sub>m+1</sub> llega a y* = y<sub>m</sub> + h·f(x<sub>m</sub>, y<sub>m</sub>) (lo que daría Euler).',
                    'L2: recta con la pendiente de la solución que pasa por (x<sub>m+1</sub>, y*), o sea f(x<sub>m+1</sub>, y*).',
                    'L3: recta por (x<sub>m</sub>, y<sub>m</sub>) con el promedio de las dos pendientes, ½[f(x<sub>m</sub>, y<sub>m</sub>) + f(x<sub>m+1</sub>, y*)]. Donde llega a x<sub>m+1</sub> está y<sub>m+1</sub>:',
                    box('y<sub>m+1</sub> = y<sub>m</sub> + ' + F('h', '2') + '[f(x<sub>m</sub>, y<sub>m</sub>) + f(x<sub>m+1</sub>, y<sub>m</sub> + h·f(x<sub>m</sub>, y<sub>m</sub>))]'),
                    'El valor que se obtiene es y<sub>m+1</sub>, que aproxima a y(x<sub>m+1</sub>). El error es |y(x<sub>m+1</sub>) − y<sub>m+1</sub>|: la distancia entre la curva y L3 en x<sub>m+1</sub> (de orden h³ en cada paso, h² acumulado).') + \
        figs((fig_em(), 'L1, L2 y L3; el error en x<sub>m+1</sub>'))


def dev_mc_teoria():
    return dev_mano('Se propone f(x) = Σ<sub>j=1</sub><sup>m</sup> c<sub>j</sub>·φ<sub>j</sub>(x) y se mide el ajuste con S(c₁, …, c<sub>m</sub>) = Σ<sub>k=1</sub><sup>n</sup> [y<sub>k</sub> − f(x<sub>k</sub>)]² (n puntos).',
                    'S es mínimo donde ∂S/∂c<sub>i</sub> = −2·Σ<sub>k</sub> [y<sub>k</sub> − Σ<sub>j</sub> c<sub>j</sub>φ<sub>j</sub>(x<sub>k</sub>)]·φ<sub>i</sub>(x<sub>k</sub>) = 0, para i = 1 … m',
                    '→ ' + box('Σ<sub>j</sub> c<sub>j</sub>·Σ<sub>k</sub> φ<sub>i</sub>(x<sub>k</sub>)φ<sub>j</sub>(x<sub>k</sub>) = Σ<sub>k</sub> y<sub>k</sub>·φ<sub>i</sub>(x<sub>k</sub>)') + ' (ecuaciones normales)',
                    'Pasos: elegir las φ, armar la tabla con φ<sub>i</sub>·φ<sub>j</sub> e y·φ<sub>i</sub> en cada punto, sumar, armar el sistema m×m (simétrico: a<sub>ij</sub> = a<sub>ji</sub>), resolverlo y calcular S para comparar.')


MC_DATOS = 'Son datos experimentales o estadísticos (mediciones con error): la curva no tiene que pasar por ellos, se busca la que mejor los aproxime.'
MC_CONSTRUYO = 'Propongo f(x) = c₁φ₁(x) + … + c<sub>m</sub>φ<sub>m</sub>(x), con las φ elegidas según la forma de los datos, y calculo los c que hacen mínimo S (ecuaciones normales).'
MC_S = 'Con S = Σ [y<sub>k</sub> − f(x<sub>k</sub>)]², la suma de los cuadrados de las desviaciones en cada punto.'
MC_MEJOR = 'Calculo S con cada una: la mejor es la de menor S.'
MC_CRIT = ('Mínimo error cuadrático: se piden ∂S/∂c<sub>i</sub> = 0 para cada coeficiente → m ecuaciones normales Σ<sub>j</sub> c<sub>j</sub>·Σ<sub>k</sub>φ<sub>i</sub>(x<sub>k</sub>)φ<sub>j</sub>(x<sub>k</sub>) = Σ<sub>k</sub>y<sub>k</sub>φ<sub>i</sub>(x<sub>k</sub>). '
           'Elementos: f(x) = Σ c<sub>j</sub>φ<sub>j</sub>(x) (m términos), los n puntos (x<sub>k</sub>, y<sub>k</sub>) y S.')
MC_LINEAL = ('f tiene que ser lineal en los coeficientes: c<sub>j</sub> multiplicando a funciones φ<sub>j</sub>(x) que no tienen c adentro (las φ sí pueden ser no lineales en x). '
             'Las incógnitas son los c<sub>j</sub>: sistema m×m, simétrico.')
EULER_QUE = 'Resuelve el problema de valor inicial y′ = f(x, y), y(x₀) = y₀. Da una tabla de puntos (x<sub>m</sub>, y<sub>m</sub>) que aproximan a la solución, no la fórmula de y(x).'
EM_FORM = 'y<sub>m+1</sub> = y<sub>m</sub> + ' + F('h', '2') + '[f(x<sub>m</sub>, y<sub>m</sub>) + f(x<sub>m+1</sub>, y<sub>m</sub> + h·f(x<sub>m</sub>, y<sub>m</sub>))]'


def hoja(cabecera, *ejs, ar=False):
    cuerpo = ''.join(ejs)
    return cabecera + (f'<div class="ar">{cuerpo}</div>' if ar else cuerpo) + '</div>'


def T(*filas, gris=False):
    return tdat(filas, gris=gris)


def dev_euler_sist(filas, ec):
    return dev_mano(ec) + tabla_heun2(filas)


# ───────────────────────── 25/06/2022 ─────────────────────────
def p220625():
    xs, ys = [0, 1, 2, 3], [8, 6, 3, 1]
    r = resolver_mc(xs, ys, [lambda x: e(-.5 * x), lambda x: x], ['e<sup>−0,5x</sup>', 'x'], lambda x: 8 * e(-.5 * x))
    c, f1 = r['c'], r['f']
    v4 = R(f1(4)); acc = R(2 * v4)
    assert r['Sa'] < r['Sd'] and abs(c[0] - 8.553) < 1e-3
    g = lambda x: .6 * x ** 3 - 2 * x * x - 2.5 * x + e(.1 * x) - 105
    dg = lambda x: 1.8 * x * x - 4 * x - 2.5 + .1 * e(.1 * x)
    fn = nr(g, dg, 8, tolx=.01, toly=1e-3, d=5); raiz = fn[-1][4]
    assert abs(raiz - 7.21086) < 1e-4
    # Euler para y‴ = (y′)³ + 2y″ − 4xy
    h, x, Y, filas3 = .25, .5, [0, 1.5, 1], []
    for _ in range(2):
        y, z, w = Y; t = R(z ** 3 + 2 * w - 4 * x * y)
        Yn = [R(y + h * z), R(z + h * w), R(w + h * t)]
        filas3.append((x, y, z, w, t, *Yn)); x = R(x + h); Y = Yn
    assert Y[1] == 2.336
    t3 = tabla(['x<sub>m</sub>', 'y', 'z = y′', 'w = y″', 'w′ = z³ + 2w − 4xy', 'y + h·z', 'z + h·w', 'w + h·w′'],
               [(nx(a), n4(b), n4(cc), n4(d), n4(ee), n4(f), n4(gg), n4(hh)) for a, b, cc, d, ee, f, gg, hh in filas3], resaltar=(1,)).replace('class="tm"', 'class="tm ch"')
    cabe = cab('2do.Parcial', '25 de Junio de 2022', 'T.2', 'Sistemas de Ecuaciones Lineales – Aproximación de Funciones – Ecuaciones No Lineales – Sistemas de Ecuaciones Diferenciales',
               nota=None, catedra='Cátedra de Matemática Superior', crit=CRIT_78)
    hj = hoja(cabe,
              ej(1, 'La tabla siguiente muestra la relación entre el número de controles en un tramo de 500 km de ruta, y la cantidad de accidentes mensuales, registrados en dicho tramo.',
                 T(['Número de controles', '0', '1', '2', '3'], ['Cantidad de accidentes', '8', '6', '3', '1']),
                 sub('<mark>Se desea estimar la cantidad de accidentes esperados, con 4 controles cada 500 km, si el tramo de ruta fuese de 1000 km.</mark>'),
                 sub('Para ello utilizar, la mejor de las dos funciones propuestas a continuación (justifique su elección). Utilizar 4 cifras decimales en todo el proceso. &nbsp;&nbsp;&nbsp; '
                     'f1(x) = c₁ e<sup>-0.5 x</sup> + c₂ x &nbsp;; &nbsp;&nbsp; f2(x) = 8 e<sup>-0.5 x</sup>.'),
                 mano(f'f1 = {f_txt(c, ["e<sup>−0,5x</sup>", "x"])} ; S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f1 (menor S). '
                      f'f1(4) = {n4(v4)} accidentes cada 500 km → en 1000 km: 2·{n4(v4)} = ' + box(f'{n4(acc)} accidentes por mes') + ATRAS)),
              ej(2, 'Las siguientes funciones representan la evolución del sueldo bruto y sueldo neto promedio percibido por los empleados de una empresa:',
                 fm('<span style="font-size:13.5pt">SB(x) = 0,6x³ + 2x + e<sup>0,1x</sup> + 92</span> <span class="pts">Donde x representa el tiempo en meses y SB(x) el sueldo bruto en miles de pesos</span>'),
                 fm('<span style="font-size:13.5pt">SN(x) = 2x² + 4,5x + 81</span> <span class="pts">Donde x representa el tiempo en meses y SN(x) el sueldo neto en miles de pesos</span>'),
                 sub('Se pide calcular <mark>cuánto tiempo transcurrirá desde hoy</mark> (suponiendo que el mes actual se considera 0) para que la diferencia entre el Sueldo Bruto y el Sueldo Neto sea igual a $ 116000. '
                     'Utilizar 4 cifras decimales en todo el proceso. Utilizar el método de Newton Raphson con dx &lt; 0,01 y dy &lt; 10<sup>-3</sup>.'),
                 mano('f(x) = SB − SN − 116 = 0,6x³ − 2x² − 2,5x + e<sup>0,1x</sup> − 105 = 0 ; f(7) &lt; 0 &lt; f(8) → raíz en [7; 8] ; NR desde x₀ = 8 → ' +
                      box(f'x = {n4(raiz)} meses') + ' (7 meses y 6 días)' + ATRAS)),
              ej(3, 'Dada la siguiente ecuación diferencial, se pide encontrar <mark>y\'(1)</mark> en 2 pasos del método de Euler, sabiendo que:',
                 sub('y(0,5) = 0 &nbsp;&nbsp; y\'(0,5) = 1,5 &nbsp;&nbsp; y\'\'(0,5) =1 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Utilizar 4 decimales con redondeo.'),
                 fm(m('− 2y″ + y‴ + 4xy = (y′)³'), True),
                 mano('y‴ = (y′)³ + 2y″ − 4xy ; z = y′, w = y″ ; h = (1 − 0,5)/2 = 0,25 → y′(0,75) = 1,75 → ' + box(f'y′(1) = {n4(Y[1])}') + ATRAS)),
              ej(4, 'El método de mínimos cuadrados se utiliza para obtener una función de aproximación a un conjunto de datos que se tienen. Responda:',
                 it('- &nbsp;¿Qué particularidad tienen esos datos?'), mano(MC_DATOS),
                 it('- &nbsp;¿Cómo construyo esa función?'), mano(MC_CONSTRUYO),
                 it('- &nbsp;¿Cómo puedo medir el ajuste entre los datos y los valores que surgirán de la función de aproximación propuesta?'), mano(MC_S),
                 it('- &nbsp;¿Cómo puedo determinar cuál es la mejor función entre varias propuestas?'), mano(MC_MEJOR)),
              ej(5, 'Dada la ecuación diferencial y\'= f (x, y) y dos pasos del Método de Euler que se observan en el siguiente gráfico:',
                 fig(fig_euler_hoja()),
                 sub('En base a la nomenclatura del gráfico:'),
                 it('a) &nbsp;Que letra representa, el valor exacto para y, en x<sub>m+1</sub>'), mano('E: el valor exacto y(x<sub>m+1</sub>) está sobre la curva y(x).'),
                 it('b) &nbsp;Cuál es la expresión de la pendiente de la recta L'), mano('L es la tangente a y(x) en (x<sub>m</sub>, y<sub>m</sub>): pendiente = tg α = f(x<sub>m</sub>, y<sub>m</sub>).'),
                 it('c) &nbsp;Desarrolle la obtención de la fórmula de cálculo por el método de Euler para obtener la expresión de cálculo de y<sub>m+2</sub>'),
                 mano('M es tangente en (x<sub>m+1</sub>, A) a la solución que pasa por ese punto (la curva que va a D), con A = y<sub>m+1</sub>: tg β = f(x<sub>m+1</sub>, y<sub>m+1</sub>). '
                      'tg β = ' + F('B − A', 'h') + ' → B = A + h·tg β → ' + box('y<sub>m+2</sub> = y<sub>m+1</sub> + h·f(x<sub>m+1</sub>, y<sub>m+1</sub>)'))))
    d1 = r['html'] + dev_mano(f'S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f1. Para 4 controles cada 500 km: f1(4) = {n4(c[0])}·e<sup>−2</sup> {n4(c[1]).replace("−", "− ")}·4 = {n4(v4)} accidentes por mes en 500 km.',
                              f'El tramo de 1000 km son dos tramos de 500 km con 4 controles cada uno: 2·{n4(v4)} = {n4(acc)} ≈ 1 accidente por mes.')
    d2 = dev_mano('SB − SN = 0,6x³ + 2x + e<sup>0,1x</sup> + 92 − 2x² − 4,5x − 81 = 0,6x³ − 2x² − 2,5x + e<sup>0,1x</sup> + 11 (en miles); igual a 116 mil →',
                  'f(x) = 0,6x³ − 2x² − 2,5x + e<sup>0,1x</sup> − 105 = 0 ; f′(x) = 1,8x² − 4x − 2,5 + 0,1e<sup>0,1x</sup>') + tvals(g, [0, 2, 4, 6, 7, 8]) + \
        dev_mano('Cambia de signo en [7; 8]. f″(x) = 3,6x − 4 + 0,01e<sup>0,1x</sup> &gt; 0 ahí y f(8) &gt; 0 → x₀ = 8 (f·f″ &gt; 0: NR converge sin salirse).',
                 'Con 4 decimales en x, f no baja de 10<sup>−3</sup> (f(7,2109) = 0,0027 y f(7,2108) = −0,0035): x se lleva con 5 decimales.') + \
        tabla_nr(fn, d=5) + figs((fig_raiz(g, (6.2, 8.3), (-70, 70), raiz, [7, 8], x0=8), 'f(x) = SB − SN − 116')) + \
        dev_mano(f'La diferencia llega a $116.000 a los {n4(raiz)} meses (7 meses y 0,2109·30 ≈ 6 días).')
    d3 = dev_mano('Se despeja la derivada más alta: y‴ = (y′)³ + 2y″ − 4xy. Con z = y′ y w = y″ queda el sistema:',
                  'y′ = z ; z′ = w ; w′ = z³ + 2w − 4xy , con y(0,5) = 0, z(0,5) = 1,5, w(0,5) = 1 ; h = 0,25',
                  'Euler en cada variable: y<sub>m+1</sub> = y<sub>m</sub> + h·z<sub>m</sub> ; z<sub>m+1</sub> = z<sub>m</sub> + h·w<sub>m</sub> ; w<sub>m+1</sub> = w<sub>m</sub> + h·w′<sub>m</sub>') + t3 + \
        dev_mano(f'y′(1) = z(1) = {n4(filas3[1][2])} + 0,25·{n4(filas3[1][3])} = {n4(Y[1])} (y(1) = {n4(Y[0])}).')
    return hj + desarrollo('2do. Parcial · 25/06/2022 · T.2', [('1', '', d1), ('2', '', d2), ('3', '', d3)])


# ───────────────────────── sin fecha (2do. Parcial) ─────────────────────────
def psf():
    xs, ys = [1, 3.6, 3.6, 10], [6.5, 13, 15, 28]
    r = resolver_mc(xs, ys, [lambda x: x, lambda x: e(.04 * x)], ['x', 'e<sup>0,04x</sup>'], lambda x: .17 * x * x + 7, 'f', 'g')
    c, f = r['c'], r['f']; y6 = R(f(6))
    assert r['Sa'] < r['Sd'] and abs(y6 - 18.94) < .01
    g = lambda x: .08 * x * x + 4 * x - 100 - 13 * sen(x)
    dg = lambda x: .16 * x + 4 - 13 * cos(x)
    fn = nr(g, dg, 20, tolx=1e-3, toly=1e-3); raiz = fn[-1][4]
    assert abs(raiz - 19.8981) < 2e-4
    fe = heun(lambda x, y: 2 * x * x + 1.5 * y, 2, 5, .75, 2); y35 = fe[-1][5]
    assert abs(y35 - 92.4908) < 1e-3
    cabe = cab('2do.Parcial', '', '', 'Aproximación de Funciones – Ecuaciones No Lineales –Ecuaciones Diferenciales', nota=None, catedra='')
    hj = hoja(cabe,
              ej(1, 'A partir de los datos que se plantean en la tabla, se pide calcular: a) la siguiente función de aproximación: <b>f(x) = c₁x + c₂.e<sup>0,04x</sup></b>.',
                 mano('f(x) = ' + box(f_txt(c, ['x', 'e<sup>0,04x</sup>'])) + ATRAS),
                 sub('b) Una vez realizado lo anterior, calcule y(6) con la función de aproximación obtenida.'),
                 mano(f'y(6) = {n4(c[0])}·6 + {n4(c[1])}·e<sup>0,24</sup> = ' + box(n4(y6))),
                 sub('c) ¿Sería más correcto calcular y(6) con la función <b>f(x) = 0,17x² + 7</b> ? Justifique su respuesta.'),
                 mano(f'No: con 0,17x² + 7 el funcional da S = {n4(r["Sd"])}, mucho mayor que S = {n4(r["Sa"])} de la función de a): se aleja más de los datos (y(6) daría 13,12).'),
                 tdat([['x', 'Y'], ['1', '6,5'], ['3,6', '13'], ['3,6', '15'], ['10', '28']], gris=False)),
              ej(2, 'Dada la siguiente función: <b>f(x) = 0,08 x² + 4 x - 100 - 13 sen (x)</b>, se pide calcular <mark>la mayor raíz positiva</mark>. Utilizar el método de Newton-Raphson con dx = 10<sup>-3</sup> y dy &lt;= 10<sup>-3</sup>.',
                 sub('(Para el cálculo del intervalo debe dejar especificado de manera contundente que realmente existe una única raíz y asegurar que es la raíz solicitada)'),
                 mano('Para x &gt; 20,14: 0,08x² + 4x − 100 &gt; 13 ≥ 13 sen x → f &gt; 0, no hay raíces. En [19,85; 20,14]: f(19,85) &lt; 0 &lt; f(20,14) y f′ &gt; 0 → una sola raíz, la mayor. '
                      'NR desde x₀ = 20 → ' + box(f'x = {n4(raiz)}') + ATRAS)),
              ej(3, 'Dada la siguiente ecuación: <b>4x² + 3y – 2y` = 0</b>, se pide calcular y(3,5) en dos pasos del método de Euler Mejorado sabiendo que y(2) = 5.',
                 mano(f'y′ = 2x² + 1,5y ; h = (3,5 − 2)/2 = 0,75 → y(2,75) = {n4(fe[0][5])} → ' + box(f'y(3,5) = {n4(y35)}') + ATRAS)),
              ej(4, 'a) &nbsp;Desarrolle el proceso de obtención de la fórmula iterativa del método de Newton Raphson, indicando para qué se utiliza dicho método.',
                 mano('Sirve para hallar raíces de f(x) = 0. La tangente en (x<sub>k</sub>, f(x<sub>k</sub>)) corta al eje en x<sub>k+1</sub>: f′(x<sub>k</sub>) = ' + F('f(x<sub>k</sub>)', 'x<sub>k</sub> − x<sub>k+1</sub>') +
                      ' → x<sub>k+1</sub> = x<sub>k</sub> − ' + F('f(x<sub>k</sub>)', 'f′(x<sub>k</sub>)') + ATRAS),
                 sub('b) Realice un gráfico con la representación del cálculo de 2 iteraciones del método de Newton Raphson más el valor inicial, identificando en el mismo todos los elementos.'),
                 mano('x₀ → tangente → x₁ → tangente → x₂, cada vez más cerca de la raíz ε' + ATRAS),
                 sub('c) La siguiente afirmación es verdadera o falsa: El método de Punto fijo es un caso particular del método de Newton Raphson. Justifique brevemente.'),
                 mano('Falsa: es al revés. NR es un caso particular de punto fijo, con G(x) = x − ' + F('f(x)', 'f′(x)') + '.')),
              ej(5, 'El Método de Euler Mejorado',
                 sub('a) &nbsp;Qué resuelve y que obtenemos como resultado?'), mano(EULER_QUE),
                 sub('b) &nbsp;Representar gráficamente el método de Euler Mejorado. Deducir del gráfico la fórmula de cálculo del método y explicar el significado de cada elemento.'),
                 mano(EM_FORM + ': promedio de la pendiente al principio del paso y la del punto que predice Euler' + ATRAS),
                 sub('c) &nbsp;Dejar expresado en el gráfico: el error cometido, cuál es el valor que se obtiene.'),
                 mano('Valor obtenido: y<sub>m+1</sub> ; error: |y(x<sub>m+1</sub>) − y<sub>m+1</sub>| (marcados en el gráfico)' + ATRAS)), ar=True)
    d1 = r['html'] + dev_mano(f'a) f(x) = {f_txt(c, ["x", "e<sup>0,04x</sup>"])} ; b) y(6) = {n4(y6)}.',
                              f'c) S de f = {n4(r["Sa"])} y S de g(x) = 0,17x² + 7 = {n4(r["Sd"])}: g se aleja mucho más de los datos, así que no sería más correcto usarla.')
    d2 = dev_mano('Cotas: −13 ≤ 13 sen x ≤ 13, así que en una raíz 0,08x² + 4x − 100 = 13 sen x tiene que estar entre −13 y 13:',
                  '0,08x² + 4x − 100 = 13 → x = 20,14 ; 0,08x² + 4x − 100 = −13 → x = 16,38 (las raíces positivas están en [16,38; 20,14]).',
                  'Para x &gt; 20,14, 0,08x² + 4x − 100 &gt; 13 (crece para x &gt; 0) → f(x) &gt; 0: no hay raíces más allá.') + \
        tvals(g, [16.4, 17, 18, 19, 19.8, 19.85, 20, 20.14]) + \
        dev_mano('Hay tres cambios de signo (cerca de 16,7, de 19,77 y en [19,85; 20,14]). La mayor está en [19,85; 20,14]:',
                 'f′(x) = 0,16x + 4 − 13cos x ; f′(19,85) = 0,1569 &gt; 0 y f″(x) = 0,16 + 13 sen x &gt; 0 en el intervalo (sen x ≈ 0,84 a 0,96) → f′ crece y es positiva → f es creciente: corta el eje una sola vez.',
                 'f(20) &gt; 0 y f″ &gt; 0 → x₀ = 20 (f·f″ &gt; 0).') + tabla_nr(fn) + \
        figs((fig_raiz(g, (16, 20.6), (-14, 6), raiz, [17, 18, 19, 20], x0=20), 'f(x) en [16; 20,6]: tres raíces, la mayor ≈ 19,90')) + \
        dev_mano(f'La mayor raíz positiva es x = {n4(raiz)}.')
    d3 = dev_mano('4x² + 3y − 2y′ = 0 → y′ = f(x, y) = 2x² + 1,5y ; y(2) = 5 ; h = (3,5 − 2)/2 = 0,75') + tabla_heun(fe) + \
        dev_mano(f'y(3,5) = {n4(y35)}.')
    d4 = dev_nr_formula(2)
    d5 = dev_em()
    return hj + desarrollo('2do. Parcial (sin fecha)', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', d5)])


# ───────────────────────── 22/11/2025 ─────────────────────────
def p251122():
    xs, ys = [1, 2, 3, 4, 5], [1, -.8, -1, -.8, 1]
    f1 = lambda x: .1 * x * x + .2 * ln(x)
    Pm, A, b, c = mc(xs, ys, [lambda x: x, lambda x: e(.03 * x)])
    f2 = lambda x: c[0] * x + c[1] * e(.03 * x)
    fa, S1 = S(xs, ys, f1); fb, S2 = S(xs, ys, f2); v = R(f2(3.5))
    assert S2 < S1 and abs(v + .1197) < 2e-4
    G1 = lambda x: -.08 * x + 2 - .15 * cos(.1 * x)
    G2 = lambda x: -.08 + .015 * sen(.1 * x)
    fn = nr(G1, G2, 27, tolx=1e-3); xmax = fn[-1][4]
    assert abs(xmax - 26.6676) < 2e-4
    fr = rk4(lambda x, y: 2.5 * x - 4 * y * y, 1, 2, .5, 2); y2 = fr[-1][6]
    assert abs(y2 - .243) < 2e-3
    cabe = cab('2do.Parcial', '22 de noviembre de 2025', 'T.2', 'Aproximación de Funciones – Ecuaciones No Lineales – Ecuaciones Diferenciales', nota=None,
               catedra='Cátedra de Matemática Superior', crit=CRIT)
    hj = hoja(cabe,
              ej(1, 'En un ensayo de laboratorio se somete a un material a una temperatura constante. Se toman los valores de la viscosidad del material en el transcurso de 5 minutos.',
                 sub('<mark>Se desea saber cual será la viscosidad del material transcurrido 3,5 minutos</mark> con la mejor de las dos funciones propuestas. &nbsp;' +
                     m('f1 (x) = 0,1 ∗ x² + 0,2lnx') + ' &nbsp;y . &nbsp;' + m('f2 (x) = c1 x + c2e<sup>0,03x</sup>')),
                 T(['X (minutos)', '1', '2', '3', '4', '5'], ['Y<br>(viscosidad)', '1', '-0,8', '-1', '-0,8', '1'], gris=True),
                 mano(f'f2 = {f_txt(c, ["x", "e<sup>0,03x</sup>"])} ; S₁ = {n4(S1)} &gt; S₂ = {n4(S2)} → la mejor es f2 → ' + box(f'f2(3,5) = {n4(v)}') + ATRAS)),
              ej(2, 'Una empresa que produce chips de computadoras tiene sus funciones de Ingresos y Egresos (en millones de pesos y miles de unidades) como se muestran a continuación. '
                    'Se pide encontrar <mark>la primera cantidad de unidades que hace máxima la ganancia</mark> de la empresa utilizando el método de Newton Raphson con un dx &lt;= 10<sup>-3</sup>.',
                 fm(m('I (x) = − 0,04 x² + 2,2 x + 10'), True), fm(m('E (x) = 0,2x + 20 + 1,5 ∗ sen (0,1 x)'), True),
                 mano('G = I − E = −0,04x² + 2x − 10 − 1,5sen(0,1x) ; máximo: G′(x) = −0,08x + 2 − 0,15cos(0,1x) = 0 (G″ &lt; 0) ; raíz en [26; 27] ; NR desde 27 → ' +
                      box(f'x = {n4(xmax)} miles ≈ 26.668 unidades') + ATRAS)),
              ej(3, 'Dada la siguiente ecuación diferencial: &nbsp;' + m('4y² = 2,5x − y′') + ', &nbsp;se pide calcular y(2) en dos pasos del método de Runge Kutta de 4to, sabiendo que y(1) = 2. Utilizar 4 decimales.',
                 mano(f'y′ = 2,5x − 4y² ; h = 0,5 → y(1,5) = {n4(fr[0][6])} → ' + box(f'y(2) = {n4(y2)}') + ATRAS)),
              ej(4, 'Dentro del marco teórico del método de punto fijo, demuestre la condición de convergencia para el mismo. Utilice para ello, con explicación textual, las expresiones matemáticas y sus desarrollos, '
                    'tanto como los gráficos que considere necesarios. Distinga claramente entre el concepto de convergencia del proceso, y la condición de convergencia del método.',
                 mano('x = G(x), x<sub>k+1</sub> = G(x<sub>k</sub>) ; restando ε = G(ε) y con Taylor: e<sub>k+1</sub> = G′(ξ)·e<sub>k</sub> → converge si ' + box('|G′(x)| &lt; 1') + ' cerca de la raíz' + ATRAS),
                 mano('Convergencia del proceso: los x<sub>k</sub> se acercan a ε (cada error menor que el anterior). Condición de convergencia: |G′(x)| &lt; 1, la propiedad que garantiza que eso pase.')),
              ej(5, 'En el Método de mínimos cuadrados, utilizado para aproximación funcional,',
                 it('a) &nbsp;¿Qué características poseen los datos?'), mano(MC_DATOS),
                 it('b) &nbsp;¿Cuál es el criterio que utiliza el método, para generar las ecuaciones necesarias que permiten resolver las incógnitas del problema? Explique claramente los elementos y conceptos utilizados sin realizar todo el desarrollo de la obtención del sistema.'),
                 mano(MC_CRIT + ' Minimizar S = Σ[y<sub>k</sub> − f(x<sub>k</sub>)]² asegura que, de esa familia, f es la que mejor aproxima los datos.'),
                 it('c) &nbsp;¿Cuáles son las condiciones adoptadas para que el sistema de ecuaciones generado sea lineal y qué representan las incógnitas del mismo?'), mano(MC_LINEAL)), ar=True)
    d1 = dev_mano('f1 no tiene coeficientes que calcular: solo su S. f2(x) = c₁x + c₂e<sup>0,03x</sup> → φ₁ = x ; φ₂ = e<sup>0,03x</sup>',
                  'Ecuaciones normales: c₁·Σφ₁² + c₂·Σφ₁φ₂ = Σyφ₁ ; c₁·Σφ₁φ₂ + c₂·Σφ₂² = Σyφ₂') + tabla_mc(xs, ys, Pm, ['x', 'e<sup>0,03x</sup>']) + \
        dev_mano(*normales(A, b), '→ ' + ' ; '.join(f'c{"₁₂"[i - 1]} = {nf(c[i - 1])}' for i in (1, 2)) + f' → f2(x) = {f_txt(c, ["x", "e<sup>0,03x</sup>"])}') + \
        figs((tabla_S(fa, S1, 'f1'), 'S de f1'), (tabla_S(fb, S2, 'f2'), 'S de f2')) + \
        dev_mano(f'S₂ = {n4(S2)} &lt; S₁ = {n4(S1)} → la mejor es f2 ; f2(3,5) = {nf(c[0])}·3,5 {n4(c[1]).replace("−", "− ")}·e<sup>0,105</sup> = {n4(v)}.')
    d2 = dev_mano('G(x) = I − E = −0,04x² + 2,2x + 10 − 0,2x − 20 − 1,5sen(0,1x) = −0,04x² + 2x − 10 − 1,5sen(0,1x)',
                  'Máximo: G′(x) = −0,08x + 2 − 0,15cos(0,1x) = 0 ; G″(x) = −0,08 + 0,015sen(0,1x) &lt; 0 siempre (0,015 &lt; 0,08):',
                  'G′ es decreciente, se anula una sola vez y ahí G tiene su (único) máximo.') + tvals(G1, [20, 22, 24, 25, 26, 27], "G′(x)") + \
        dev_mano('G′(26) &gt; 0 &gt; G′(27) → raíz en [26; 27]. G′(27) &lt; 0 y G″ &lt; 0 → x₀ = 27.') + tabla_nr(fn, 'G′', 'G″') + \
        figs((fig_raiz(G1, (19, 31), (-.3, .55), xmax, [20, 25, 30], "G′(x)", x0=27), 'G′(x): corta el eje una vez')) + \
        dev_mano(f'x = {n4(xmax)} miles de unidades → la ganancia es máxima con unas 26.668 unidades.')
    d3 = dev_mano('4y² = 2,5x − y′ → y′ = f(x, y) = 2,5x − 4y² ; y(1) = 2 ; h = (2 − 1)/2 = 0,5',
                  'k₁ = f(x<sub>m</sub>, y<sub>m</sub>) ; k₂ = f(x<sub>m</sub> + ' + F('h', '2') + ', y<sub>m</sub> + ' + F('h', '2') + 'k₁) ; k₃ = f(x<sub>m</sub> + ' + F('h', '2') + ', y<sub>m</sub> + ' + F('h', '2') + 'k₂) ; k₄ = f(x<sub>m</sub> + h, y<sub>m</sub> + h·k₃)',
                  'y<sub>m+1</sub> = y<sub>m</sub> + ' + F('h', '6') + '(k₁ + 2k₂ + 2k₃ + k₄)') + \
        tabla(['x<sub>m</sub>', 'y<sub>m</sub>', 'k₁', 'k₂', 'k₃', 'k₄', 'y<sub>m+1</sub>'], [(nx(a), n4(bb), n4(k1), n4(k2), n4(k3), n4(k4), n4(y1)) for a, bb, k1, k2, k3, k4, y1 in fr], resaltar=(1,)) + \
        dev_mano(f'y(2) = {n4(y2)}.')
    d4 = dev_pf(distinguir=True)
    return hj + desarrollo('2do. Parcial · 22/11/2025 · T.2', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('4', '', d4)])


# ───────────────────────── 27/11/2024 ─────────────────────────
def p241127():
    xs, ys = [4.9, 5.2, 5.2, 6.5], [7.8, 8.9, 8.7, 9.5]
    r = resolver_mc(xs, ys, [lambda x: x * x, lambda x: x], ['x²', 'x'], lambda x: .4 * x + 4)
    c, f1 = r['c'], r['f']; v = R(f1(5.5))
    assert r['Sa'] < r['Sd'] and abs(v - 8.82) < .01
    g = lambda x: x * x + x - 8.5 - 2 * cos(2 * x)
    dg = lambda x: 2 * x + 1 + 4 * sen(2 * x)
    fn = nr(g, dg, 2.5, tolx=.1, toly=1e-2); raiz = fn[-1][4]
    assert abs(raiz - 2.628) < 2e-3
    fe = heun(lambda x, y: -x * y * y - 2.5, 2.8, 0, .1, 2); y3 = fe[-1][5]
    assert abs(y3 + .5607) < 2e-4
    cabe = cab('2do.Parcial', '27 de Noviembre de 2024', 'TEMA 2', 'Aproximación de Funciones – Ecuaciones No Lineales – Sistemas de Ecuaciones Diferenciales', nota=None,
               catedra='Cátedra de Análisis Numérico', crit=CRIT_68)
    hj = hoja(cabe,
              ej(1, 'La tabla siguiente muestra la relación entre el promedio anual de los alumnos de Matemática de diferentes regiones (en el último año de secundario) y la cantidad de graduados universitarios en Tecnología e Ingeniería, en la misma región:',
                 T(['Promedio Anual<br>en Matemática<br>(x)', '4,9', '5,2', '5,2', '6,5'], ['Cantidad de<br>Graduados (en<br>miles) (y)', '7,8', '8,9', '8,7', '9,5']),
                 sub('Se pide:'),
                 sub('<mark>Calcular cuál debería ser el valor esperado de graduados para una región donde el promedio anual es de 5,50.</mark> Utilizar la mejor función de aproximación seleccionada entre las siguientes:'),
                 fm('f1(x) = c₁ x² + c₂.x'), fm('f2(x) = 0,4x + 4'),
                 mano(f'f1 = {f_txt(c, ["x²", "x"])} ; S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f1 → ' + box(f'f1(5,5) = {n4(v)} miles de graduados') + ATRAS)),
              ej(2, 'Dada la siguiente función', fm('<span style="font-size:13pt">f(x) = x² + x - 7 – 2cos(2x)</span>'),
                 sub('Se pide calcular <mark>el valor de x más cercano a 0 que provoca que f(x) = 1,5</mark>. Utilizar el método de Newton Raphson con dx &lt; 0,1 y dy &lt; 10<sup>-2</sup>'),
                 mano('g(x) = f(x) − 1,5 = x² + x − 8,5 − 2cos(2x) = 0 ; raíces en [−4; −3,5] y en [2,5; 3] → la más cercana a 0 es la positiva ; NR desde 2,5 → ' + box(f'x = {n4(raiz)}') + ATRAS)),
              ej(3, 'Dada la siguiente ecuación diferencial:', fm('<span style="font-size:15pt">' + m('2y′ + 2xy² + 5 = 0') + '</span>', True),
                 sub('Se pide calcular el valor de y para x = 3, sabiendo que y(2,8) = 0. Utilizar dos pasos del Método de Euler Mejorado. Utilizar cuatro decimales para la resolución.'),
                 mano(f'y′ = −xy² − 2,5 ; h = (3 − 2,8)/2 = 0,1 → y(2,9) = {n4(fe[0][5])} → ' + box(f'y(3) = {n4(y3)}') + ATRAS)),
              ej(4, 'Al utilizar el método de los mínimos cuadrados, en una aproximación funcional del tipo<br>' + m('f(x) = Σ<sub>i</sub> c<sub>i</sub>.φ<sub>i</sub>(x)') + ' indicar:',
                 it('a) &nbsp;¿Cómo se determinan las funciones φ<sub>i</sub>(x), y cómo afectan las mismas a la bondad del ajuste de la función de aproximación a los datos?'),
                 mano('Las elige quien ajusta, mirando la forma de los datos (el gráfico de los puntos) o la ley del problema; el método no las da. El método solo calcula los c: '
                      'si las φ no siguen la forma de los datos, el ajuste es malo (S grande) aunque los c sean los óptimos.'),
                 it('b) &nbsp;¿Cómo se mide la calidad del ajuste de la función a los datos?'),
                 mano('Con S = Σ<sub>k=1</sub><sup>n</sup> [y<sub>k</sub> − f(x<sub>k</sub>)]²: cuanto menor S, mejor ajusta.'),
                 it('c) &nbsp;¿Con qué criterio se determinan los coeficientes c<sub>i</sub>, y cómo se implementa matemáticamente? ¿Qué asegura este criterio, en cuanto a la calidad del ajuste de la función f(x), a los datos? (Describa utilizando las expresiones pertinentes, sin realizar demostraciones innecesarias).'),
                 mano('Mínimo error cuadrático: S(c₁, …, c<sub>m</sub>) mínimo → ∂S/∂c<sub>i</sub> = 0 para cada i → ecuaciones normales Σ<sub>j</sub> c<sub>j</sub>·Σ<sub>k</sub>φ<sub>i</sub>(x<sub>k</sub>)φ<sub>j</sub>(x<sub>k</sub>) = Σ<sub>k</sub> y<sub>k</sub>φ<sub>i</sub>(x<sub>k</sub>), un sistema lineal m×m. '
                      'Asegura que, entre todas las funciones con esas φ, la obtenida es la de menor S: la que mejor ajusta a los datos (no que pase por ellos).')),
              ej(5, 'Describa el funcionamiento del método de Punto Fijo, para qué se utiliza, y demuestre la condición de convergencia del mismo.',
                 mano('Sirve para hallar raíces de f(x) = 0: se despeja x = G(x) y se itera x<sub>k+1</sub> = G(x<sub>k</sub>) desde x₀ hasta que |x<sub>k+1</sub> − x<sub>k</sub>| &lt; tolerancia. '
                      'e<sub>k+1</sub> = G′(ξ)·e<sub>k</sub> → converge si ' + box('|G′(x)| &lt; 1') + ' cerca de la raíz' + ATRAS)))
    d1 = r['html'] + dev_mano(f'S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f1 ; f1(5,5) = {n4(c[0])}·5,5² + {n4(c[1])}·5,5 = {n4(v)} → unos {fmt(round(v * 1000))} graduados.')
    d2 = dev_mano('f(x) = 1,5 → g(x) = x² + x − 7 − 2cos(2x) − 1,5 = x² + x − 8,5 − 2cos(2x) = 0 ; g′(x) = 2x + 1 + 4sen(2x)') + \
        tvals(g, [-4, -3.5, -3, -1, 0, 1, 2, 2.5, 3], 'g(x)') + \
        dev_mano('Para |x| grande x² + x − 8,5 &gt; 2: g &gt; 0. Cambia de signo en [−4; −3,5] y en [2,5; 3] (en [−3,5; 2,5] g se queda negativa).',
                 'Las raíces están cerca de −3,6 y de 2,6: la más cercana a 0 es la de [2,5; 3]. Desde x₀ = 2,5:') + tabla_nr(fn, 'g', 'g′') + \
        figs((fig_raiz(g, (-4.3, 3.3), (-11, 6), raiz, [-4, -2, 2], 'g(x)', x0=2.5), 'g(x) = f(x) − 1,5: dos raíces, la positiva es la más cercana a 0')) + \
        dev_mano(f'x = {n4(raiz)} (la otra raíz, ≈ −3,64, está más lejos de 0).')
    d3 = dev_mano('2y′ + 2xy² + 5 = 0 → y′ = f(x, y) = −xy² − 2,5 ; y(2,8) = 0 ; h = (3 − 2,8)/2 = 0,1') + tabla_heun(fe) + dev_mano(f'y(3) = {n4(y3)}.')
    d5 = dev_pf()
    return hj + desarrollo('2do. Parcial · 27/11/2024 · TEMA 2', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('5', '', d5)])


# ───────────────────────── 25/11/2023 (Tema 1 y Tema 2) ─────────────────────────
def cab23(tema):
    return (f'<div class="an"><div class="cab" style="grid-template-columns: 30pt 1fr auto"><img src="{P.SP.escudo_uri()}" style="width:24pt">'
            f'<div>UTN – FRC – Ingeniería en Sistemas de Información<br><span class="d">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2do.Parcial - Cuatrimestre 2. &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 25/11/2023</span></div>'
            f'<div style="text-align:center">Cátedra de Análisis Numérico<br><i>{tema}</i></div></div>'
            '<div class="alu" style="grid-template-columns: 1fr auto auto"><div>Nombre y Apellido:</div><div>Legajo:<span class="l">&nbsp;</span></div>'
            '<div style="font-size:14pt; font-weight:700">Curso:<span class="c">&nbsp;</span></div></div>'
            f'<div class="tema">{tema}</div>'
            '<div class="temasb"><u>Temas</u>: Aproximación de Funciones – Ecuaciones No Lineales – Ecuaciones diferenciales y Sistemas de Ecuaciones Diferenciales</div>'
            f'<div class="nota"><b>NOTA</b>: {NOTA_55}</div>')


def p231125(tema):
    if tema == 1:
        xs, f2, f2t, xq, a, b_, kk, y0, x0 = [2.28, 3.2, 3.9, 4.16, 5.8], (lambda x: -2 * x * x + 13.6 * x), 'f₂(x) = -2 x² + 13,6 x', 2.5, .05, 5, 6, -8, 6
    else:
        xs, f2, f2t, xq, a, b_, kk, y0, x0 = [4.2, 5.2, 6.9, 7.13, 9.8], (lambda x: -.7 * x * x + 8 * x), 'f₂(x) = -0,7 x² + 8 x', 5.5, .08, 7, .3, -6, 5
    ys = [25, 22, 21.8, 17.65, 12.6]
    r = resolver_mc(xs, ys, [lambda x: ln(x + 2), lambda x: x], ['ln(x+2)', 'x'], f2, 'f₁', 'f₂')
    c, f1 = r['c'], r['f']; v = R(f1(xq))
    assert r['Sa'] < r['Sd']
    d1f = lambda x: 3 * a * x * x - 4 - b_ * cos(x)
    d2f = lambda x: 6 * a * x + b_ * sen(x)
    fb = lambda x: a * x ** 3 - 4 * x - b_ * sen(x)
    fn = nr(d1f, d2f, 5, tolx=1e-4, toly=1e-4, d=5); xmax = fn[-1][4]     # con dy = 10⁻⁴, x necesita 5 decimales
    assert abs(xmax - (4.5258 if tema == 1 else 5.0033)) < 2e-4
    coef = 0.5 if tema == 1 else 5
    fe = heun2(lambda x, Y: [Y[1], (coef * Y[1] - .2 * x) / (kk * Y[0] ** 2)], x0, [y0, 0], .25, 2); z = fe[-1][5][1]
    assert abs(z - (-.0016 if tema == 1 else -.0544)) < 2e-4
    ced = ('6 y ² · y′′ - 0,5 y′ = -0,2 x', 'y(6) = -8 ; &nbsp;y′(6) = 0', 'y′(6,5)') if tema == 1 else ('0,3 y ² · y′′ - 5 y′ = -0,2 x', 'y(5) = -6 ; &nbsp;y′(5) = 0', 'y′(5,5)')
    xs_t = [fmt(x) for x in xs]
    ceros = '2,27 (mín.), 4,53 (máx.) y 7,08 (mín.)' if tema == 1 else '2,02 (mín.), 5,00 (máx.) y 6,64 (mín.)'
    hj = hoja(cab23(f'TEMA {tema}'),
              ej(1, 'Dada la siguiente tabla de datos obtenidos experimentalmente:',
                 T(['X'] + xs_t, ['Y', '25', '22', '21,8', '17,65', '12,6'], gris=True),
                 sub(f'Se pide calcular <mark>f({fmt(xq)})</mark> con la función que mejor aproxima los puntos datos entre las siguientes:'),
                 fm('1) f₁(x) = c₁ ln(x+2) +c₂.x<br>2) ' + f2t, False), sub('Trabajar con 4 decimales en todos los cálculos.'),
                 mano(f'f₁ = {f_txt(c, ["ln(x+2)", "x"])} ; S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f₁ → ' + box(f'f₁({fmt(xq)}) = {n4(v)}') + ATRAS)),
              ej(2, 'La siguiente expresión representa el beneficio unitario (por unidad de producto), expresado en millones de pesos, por un modelo de moto que produce una fábrica, en función de las unidades producidas mensualmente (en miles de unidades).',
                 fm(m(f'f(x) = {fmt(a)} x³ − 4x − {b_} sen(x)'), True),
                 sub('Se desea saber: <mark>¿cuál es la cantidad de unidades mensuales que deben producirse, en la que dicho beneficio unitario presenta un máximo</mark>, considerando un intervalo de análisis de 0 a 10000 unidades mensuales producidas? '
                     'Utilizar el método de Newton Raphson con dx = dy = 10<sup>-4</sup>.'),
                 mano(f'f′(x) = {fmt(3 * a)}x² − 4 − {b_}cos x = 0 ; en [0; 10] f′ se anula en {ceros} → NR desde 5 → ' + box(f'x = {n4(xmax)} miles ≈ {fmt(round(xmax * 1000))} motos') + ATRAS)),
              ej(3, 'Dada la siguiente ecuación diferencial: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;' + ced[0],
                 sub(f'Se conoce que &nbsp;{ced[1]} &nbsp;se pide calcular <mark>{ced[2]}</mark> en 2 pasos con el método de Euler Mejorado. Utilizar 4 decimales en todos los cálculos.'),
                 mano(f'z = y′ ; z′ = ({fmt(coef)}z − 0,2x)/({fmt(kk)}y²) ; h = 0,25 → ' + box(f'{ced[2]} = {n4(z)}') + ATRAS)),
              ej(4, 'En el Ejercicio 1:',
                 it('a) &nbsp;Desarrolle el marco teórico del método numérico utilizado para encontrar f1(x)'),
                 mano('Mínimos cuadrados: f₁ = c₁φ₁ + c₂φ₂ con φ₁ = ln(x+2), φ₂ = x; se buscan los c que hacen mínimo S = Σ[y<sub>k</sub> − f₁(x<sub>k</sub>)]²' + ATRAS),
                 it('b) &nbsp;Que tipo de Sistema de ecuaciones forma?, explique todos los pasos para el armado de dicho sistema de Ecuaciones.'),
                 mano('Lineal 2×2 y simétrico (ecuaciones normales): ∂S/∂c₁ = 0 → c₁Σφ₁² + c₂Σφ₁φ₂ = Σyφ₁ ; ∂S/∂c₂ = 0 → c₁Σφ₁φ₂ + c₂Σφ₂² = Σyφ₂. '
                      'Se arma la tabla con φ₁², φ₁φ₂, φ₂², yφ₁ e yφ₂ en cada punto, se suman las columnas y se resuelve.'),
                 it('c) &nbsp;¿Cómo sería f1(x) (curva de ajuste a los puntos datos) en comparación con cualquier otra combinación de valores de c1, c2 e idénticos fi(x). Justifique la respuesta aportando elementos teóricos del método.'),
                 mano('Es la que mejor ajusta: los c₁, c₂ obtenidos hacen mínimo S (S es cuadrática en los c, con un único mínimo donde ∂S/∂c = 0). Cualquier otro par c₁, c₂ con las mismas φ da un S mayor.')),
              ej(5, 'a) ¿Qué se obtiene por resultado al resolver una Ecuación diferencial de primer orden con un método Numérico?.',
                 mano('Una tabla de valores (x<sub>m</sub>, y<sub>m</sub>), separados h, que aproximan a la solución en esos puntos; no la función y(x).'),
                 sub('b) En la fórmula del Método de Euler Mejorado, ¿qué representa f(x<sub>m+1</sub>, y<sub>m</sub>+h.f(x<sub>m</sub>,y<sub>m</sub>)) ?, realizar interpretación gráfica. De dónde se obtiene la expresión analítica del método en un problema concreto (puede dar ejemplos)'),
                 mano('Es la pendiente al final del paso: la de la solución que pasa por el punto que predice Euler, (x<sub>m+1</sub>, y*) (recta L2). El método la promedia con f(x<sub>m</sub>, y<sub>m</sub>). '
                      f'f(x, y) sale de despejar y′ de la ecuación: en el ejercicio 3, z′ = ({fmt(coef)}z − 0,2x)/({fmt(kk)}y²).' + ATRAS)))
    d1 = r['html'] + dev_mano(f'S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f₁ ; f₁({fmt(xq)}) = {n4(c[0])}·ln({fmt(xq + 2)}) {n4(c[1]).replace("−", "− ")}·{fmt(xq)} = {n4(v)}.')
    d2 = dev_mano(f'Máximo de f: f′(x) = {fmt(3 * a)}x² − 4 − {b_}cos x = 0 ; f″(x) = {fmt(6 * a)}x + {b_}sen x (f″ &lt; 0 en un máximo). x en miles: el intervalo es [0; 10].') + \
        tvals(d1f, list(range(0, 11)), 'f′(x)') + \
        dev_mano(f'f′ cambia de signo tres veces: {ceros} (de + a − solo en el del medio). El máximo está en [{"4; 5" if tema == 1 else "4,5; 5,5"}]; f′(5) y f″(5) negativas → x₀ = 5.') + \
        dev_mano('Con dy = 10<sup>−4</sup> hace falta x con 5 decimales (con 4, f′ no baja de 10<sup>−4</sup>).') + tabla_nr(fn, 'f′', 'f″', d=5) + \
        figs((fig_raiz(fb, (0, 10.2), (-16 if tema == 1 else -15, 16 if tema == 1 else 27), xmax, [2, 4, 6, 8, 10], 'f(x)', en_curva=True), 'el beneficio f(x): el máximo relativo')) + \
        dev_mano(f'x = {n4(xmax)} miles → unas {fmt(round(xmax * 1000))} motos por mes (f = {n4(fb(xmax))} millones en ese punto; es el único máximo relativo de (0; 10)).')
    d3 = dev_mano(f'Se despeja la derivada más alta: y″ = ({fmt(coef)}y′ − 0,2x)/({fmt(kk)}y²). Con z = y′: y′ = z ; z′ = ({fmt(coef)}z − 0,2x)/({fmt(kk)}y²) ; y({x0}) = {y0}, z({x0}) = 0 ; h = 0,25',
                  'Euler mejorado en las dos variables a la vez: primero k₁ (y, z), después y*, z*, y con ellos k₂.') + tabla_heun2(fe) + \
        dev_mano(f'{ced[2]} = z({fmt(x0 + .5)}) = {n4(z)} (y({fmt(x0 + .5)}) = {n4(fe[-1][5][0])}).')
    d4 = dev_mc_teoria()
    d5 = dev_em()
    return hj + desarrollo(f'2do. Parcial · 25/11/2023 · TEMA {tema}', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', d5)])


def p231125_1(): return p231125(1)
def p231125_2(): return p231125(2)


# ───────────────────────── 08/11/2022 ─────────────────────────
def p221108():
    xs, ys = [20, 23, 23, 42, 51], [0, 1.5, 5.2, 9, 11]
    r = resolver_mc(xs, ys, [lambda x: ln(x), lambda x: x * x, None], ['ln x', 'x²', '1'], lambda x: -2 * x * x + 18, gauss=True)
    c, f1 = r['c'], r['f']; v = R(f1(50))
    assert r['Sa'] < r['Sd'] and abs(v - 10.63) < .02
    h_ = lambda x: -.018 * x * x + .2 * x + ln(x + 1) + 1 - cos(3 * x)
    dh = lambda x: -.036 * x + .2 + 1 / (x + 1) + 3 * sen(3 * x)
    fn = nr(h_, dh, 20.5, tolx=.01, toly=1e-4); raiz = fn[-1][4]
    assert abs(raiz - 20.6135) < 2e-4
    fe = heun2(lambda x, Y: [Y[1], .5 * x * Y[0] - Y[1] ** 2 - 100], .25, [60, 15], .875, 2); y2 = fe[-1][5][0]
    big = lambda v: n4(v) if abs(v) < 1e5 else (f'{v:.4e}'.replace('.', ',').replace('e+0', '·10<sup>').replace('e+', '·10<sup>').replace('-', '−') + '</sup>')
    cabe = cab('2do.Parcial', '8 de Noviembre de 2022', '3K6 T.2', 'Sistemas de Ecuaciones Lineales – Aproximación de Funciones – Ecuaciones No Lineales – Sistemas de Ecuaciones Diferenciales', nota=None,
               catedra='Cátedra de Matemática Superior', crit=CRIT_78)
    hj = hoja(cabe,
              ej(1, 'La tabla siguiente muestra la relación entre la edad de la población laboralmente activa de una población y el monto de impuesto a las ganancias promedio que abona por mes:',
                 T(['Edad', '20', '23', '23', '42', '51'], ['Salario (En miles)', '0', '1,5', '5,2', '9', '11']),
                 sub('Se pide:'),
                 sub('<mark>Calcular cuál será el impuesto que abona una persona de 50 años</mark>, seleccionando la mejor función de aproximación entre las siguientes:'),
                 fm('f1(x) = c₁.ln(x) + c₂x² + c₃'), fm('f2(x) = -2x² + 18'), sub('Utilizar el método de Gauss para la resolución del sistema.'),
                 mano(f'f1 = {f_txt(c, ["ln x", "x²", "1"])} (Gauss) ; S₁ = {n4(r["Sa"])}, S₂ = {fmt(round(r["Sd"]))} → la mejor es f1 → ' + box(f'f1(50) = {n4(v)} miles') + ATRAS)),
              ej(2, 'Las siguientes funciones representan las trayectorias de dos aviones que parten de tierra en el mismo instante de tiempo:',
                 fm('A₁(x) = 0,002x² + 0,2x + ln(x+1)<br>A₂(x) = 0,02x² − 1 + cos(3 x)'),
                 sub('Siendo x el tiempo en minutos y A₁(x); A₂(x) la altura en kilómetros, se pide calcular <mark>el primer instante de tiempo en el cual los aviones se encuentran a la misma altura</mark>.'),
                 sub('Utilizar el método de Newton Raphson con dx &lt; 0,01 y dy &lt; 10<sup>-4</sup>.'),
                 mano('h(x) = A₁ − A₂ = −0,018x² + 0,2x + ln(x+1) + 1 − cos(3x) = 0 ; h(0) = 0 es la salida, después h &gt; 0 hasta [20,5; 20,7] → NR desde 20,5 → ' + box(f'x = {n4(raiz)} min') + ATRAS)),
              ej(3, 'La siguiente ecuación muestra la variación de la temperatura de un líquido en un proceso industrial:',
                 fm('y′′ - 0,5xy + (y′)² + 100 = 0'),
                 sub('En donde “x” representa el tiempo en minutos e “y” el valor de la temperatura en °C.'),
                 sub('Se considera que a los 15 segundos la temperatura es de 60°C y su derivada de 15. Se pide calcular <mark>la temperatura a los dos minutos</mark>, utilizando dos pasos del método de Euler Mejorado.'),
                 mano(f'x₀ = 15 s = 0,25 min ; h = (2 − 0,25)/2 = 0,875 ; z = y′, z′ = 0,5xy − z² − 100 → y(1,125) = {n4(fe[0][5][0])} → ' + box(f'y(2) ≈ {big(y2)} °C') + ATRAS)),
              ej(4, 'Desarrolle el proceso de obtención de la fórmula del método de Newton Raphson, y represente en un sistema cartesiano, 3 pasos del mismo, ubicando en alguno de los pasos, los elementos constitutivos de la fórmula.',
                 mano('La tangente en (x<sub>k</sub>, f(x<sub>k</sub>)) corta al eje en x<sub>k+1</sub>: f′(x<sub>k</sub>) = tg α = ' + F('f(x<sub>k</sub>)', 'x<sub>k</sub> − x<sub>k+1</sub>') +
                      ' → x<sub>k+1</sub> = x<sub>k</sub> − ' + F('f(x<sub>k</sub>)', 'f′(x<sub>k</sub>)') + ATRAS)),
              ej(5, 'Explique la expresión correspondiente al método de Euler mejorado, utilizando su interpretación gráfica para identificar los elementos que la componen.',
                 mano(EM_FORM + ': avanza con el promedio de la pendiente en (x<sub>m</sub>, y<sub>m</sub>) y la del punto que predice Euler' + ATRAS)))
    d1 = r['html'] + dev_mano(f'S₁ = {n4(r["Sa"])} y S₂ = {fmt(round(r["Sd"]))}: f2 da impuestos negativos enormes (f2(50) = −4982), así que la mejor es f1.',
                              f'f1(50) = {n4(c[0])}·ln 50 {nf(c[1]).replace("−", "− ")}·50² {n4(c[2]).replace("−", "− ")} = {n4(v)} → unos {n4(v)} mil pesos por mes.')
    d2 = dev_mano('Misma altura: A₁(x) = A₂(x) → h(x) = A₁ − A₂ = −0,018x² + 0,2x + ln(x+1) + 1 − cos(3x) = 0',
                  'h′(x) = −0,036x + 0,2 + ' + F('1', 'x + 1') + ' + 3sen(3x). En x = 0, h = 0 (los dos salen de tierra): se busca la raíz siguiente.') + \
        tvals(h_, [1, 5, 10, 15, 19, 20, 20.5, 20.6, 20.7], 'h(x)') + \
        dev_mano('h se mantiene positiva hasta x = 20,6 y cambia de signo en [20,5; 20,7]: es el primer encuentro después de la salida.') + tabla_nr(fn, 'h', 'h′') + \
        figs((fig_raiz(h_, (0, 22.4), (-1.5, 5), raiz, [5, 10, 15, 20], 'h(x)', x0=20.5), 'h(x) = A₁ − A₂: vuelve a 0 por primera vez cerca de 20,6')) + \
        dev_mano(f'Los aviones vuelven a estar a la misma altura a los {n4(raiz)} minutos.')
    d3 = dev_mano('y″ = 0,5xy − (y′)² − 100. Con z = y′: y′ = z ; z′ = 0,5xy − z² − 100 ; 15 s = 0,25 min → y(0,25) = 60, z(0,25) = 15',
                  'Dos pasos hasta 2 min: h = (2 − 0,25)/2 = 0,875') + tabla_heun2(fe, big).replace('<td', '<td style="font-size:11.5pt"', ) + \
        dev_mano(f'y(2) ≈ {big(y2)} °C. Con h = 0,875 el paso es muy grande para esta ecuación: z² crece y el método se dispara (no se acerca a la temperatura real).')
    d4 = dev_nr_formula(3)
    d5 = dev_em()
    return hj + desarrollo('2do. Parcial · 08/11/2022 · 3K6 T.2', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', d5)])


# ───────────────────────── 26/06/2025 ─────────────────────────
def p250626():
    xs, ys = [1.7, 1.9, 2.3, 2.3, 4.8], [.4, .5, .23, .21, .09]
    r = resolver_mc(xs, ys, [lambda x: x, lambda x: ln(.3 * x)], ['x', 'ln(0,3x)'], lambda x: -.1 * x + 3)
    c, f1 = r['c'], r['f']; v = R(f1(5))
    assert r['Sa'] < r['Sd'] and abs(v - .0552) < 2e-3
    g = lambda x: .1 * x ** 3 - .4 * x * x - x + 2 * sen(2 * x) - 55
    dg = lambda x: .3 * x * x - .8 * x - 1 + 4 * cos(2 * x)
    fn = nr(g, dg, 10, tolx=.1, toly=1e-3); raiz = fn[-1][4]
    assert abs(raiz - 10.1412) < 3e-4
    fe = heun(lambda x, y: 5 * y - 2 * x, .5, 0, .25, 2); y1 = fe[-1][5]
    assert abs(y1 + 2.0929) < 2e-4
    cabe = cab('3er.Parcial', '26/06/25', 'T.1.1', 'Aproximación de Funciones – Ecuaciones No Lineales – Sistemas de Ecuaciones Diferenciales', nota=None, catedra='', crit=CRIT_68)
    hj = hoja(cabe,
              ej(1, 'La tabla siguiente muestra la relación entre el monto de compras realizadas con tarjeta de crédito en un hipermercado y el monto de ventas de electrodomésticos en diferentes períodos:',
                 T(['Compras con<br>Tarjeta (en<br>millones de pesos)', '1,7', '1,9', '2,3', '2,3', '4,8'], ['Ventas de<br>Electrodomésticos<br>(en millones de<br>pesos)', '0,4', '0,5', '0,23', '0,21', '0,09']),
                 sub('Se pide:'),
                 sub('<mark>Calcular cuál debería ser el valor esperado de ventas para un período donde las compras con tarjeta suman 5 millones</mark>. Utilizar la mejor función de aproximación seleccionada entre las siguientes: (20%)'),
                 fm('f1(x) = c₁ x + c₂ . ln(0,3x)'), fm('f2(x) = -0,1x + 3'),
                 mano(f'f1 = {f_txt(c, ["x", "ln(0,3x)"])} ; S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f1 → ' + box(f'f1(5) = {n4(v)} millones') + ATRAS)),
              ej(2, 'La siguiente función representa el costo general de una empresa en función del tiempo. Se considera que x = 0 representa el día de hoy. (20%)',
                 fm('f(x) = 0,1x³ + 2sen(2x) - 50'), sub('<span class="pts">Donde x representa el tiempo en días y f(x) el costo en miles de pesos</span>'),
                 sub('<span class="pts">Si las ventas (en miles de pesos) se representan con la función:</span>'), fm('g(x) = 0,4x² + x + 5'),
                 sub('Se pide calcular <mark>cuánto tiempo transcurrirá (desde hoy) para que el costo sea igual que las ventas</mark>. Utilizar el método de Newton Raphson con dx &lt; 0,1 y dy &lt; 10<sup>-3</sup>'),
                 mano('h(x) = f − g = 0,1x³ − 0,4x² − x + 2sen(2x) − 55 = 0 ; h(10) &lt; 0 &lt; h(11) → raíz en [10; 11] ; NR desde 10 → ' + box(f'x = {n4(raiz)} días') + ATRAS)),
              ej(3, 'Dada la siguiente ecuación diferencial: (20%)', fm('<span style="font-size:15pt">' + m('y′ + 2x − 5y = 0') + '</span>', True),
                 sub('Se pide calcular <mark>el valor para x = 1</mark>, sabiendo que y(0,5) = 0. Utilizar dos pasos del Método de Euler Mejorado.'),
                 mano(f'y′ = 5y − 2x ; h = (1 − 0,5)/2 = 0,25 → y(0,75) = {n4(fe[0][5])} → ' + box(f'y(1) = {n4(y1)}') + ATRAS)),
              ej(4, 'En relación al método de Mínimos Cuadrados: (20%)',
                 it('a. &nbsp;Explique las componentes de la fórmula del funcional S.'),
                 mano('S = Σ<sub>k=1</sub><sup>n</sup> [y<sub>k</sub> − f(x<sub>k</sub>)]²: n = cantidad de puntos; y<sub>k</sub> = valor medido en x<sub>k</sub>; f(x<sub>k</sub>) = lo que da la función de aproximación ahí; '
                      'y<sub>k</sub> − f(x<sub>k</sub>) es la desviación en cada punto. S mide cuánto se aleja f de los datos.'),
                 it('b. &nbsp;¿Por qué el funcional S es una sumatoria de cuadrados? Justificar.'),
                 mano('Para que las desviaciones positivas y negativas no se cancelen y para poder derivar S (con valor absoluto no se puede en 0); además castiga más las desviaciones grandes.'),
                 it('c. &nbsp;¿Qué características tiene el sistema de ecuaciones lineales necesario para resolver el método? ¿A qué se debe la cantidad de filas del mismo?'),
                 mano('Es cuadrado (m×m), simétrico (a<sub>ij</sub> = a<sub>ji</sub> = Σφ<sub>i</sub>φ<sub>j</sub>) y tiene solución única si las φ son independientes. '
                      'Tiene una fila por coeficiente: cada fila es ∂S/∂c<sub>i</sub> = 0; no depende de la cantidad de puntos.')),
              ej(5, 'Explicar cuál es la utilidad del método de Newton Raphson y demostrar porqué se considera que posee convergencia cuadrática. (20%)',
                 mano('Sirve para hallar raíces de f(x) = 0 y converge muy rápido. Es punto fijo con G = x − f/f′, y G′(ε) = 0 → e<sub>k+1</sub> = ' + F('G″(ξ)', '2') + '·e<sub>k</sub>²' + ATRAS)))
    d1 = r['html'] + dev_mano(f'S₁ = {n4(r["Sa"])} &lt; S₂ = {n4(r["Sd"])} → la mejor es f1 ; f1(5) = {n4(c[0])}·5 {n4(c[1]).replace("−", "− ")}·ln(1,5) = {n4(v)} millones.')
    d2 = dev_mano('Costo = ventas: 0,1x³ + 2sen(2x) − 50 = 0,4x² + x + 5 → h(x) = 0,1x³ − 0,4x² − x + 2sen(2x) − 55 = 0',
                  'h′(x) = 0,3x² − 0,8x − 1 + 4cos(2x)') + tvals(g, [0, 4, 8, 9, 10, 11], 'h(x)') + \
        dev_mano('h es negativa desde hoy hasta x = 10 y cambia de signo en [10; 11]. Desde x₀ = 10:') + tabla_nr(fn, 'h', 'h′') + \
        figs((fig_raiz(g, (0, 11.6), (-62, 30), raiz, [2, 4, 6, 8, 10], 'h(x)', x0=10), 'h(x) = costo − ventas')) + \
        dev_mano(f'El costo iguala a las ventas a los {n4(raiz)} días.')
    d3 = dev_mano('y′ + 2x − 5y = 0 → y′ = f(x, y) = 5y − 2x ; y(0,5) = 0 ; h = (1 − 0,5)/2 = 0,25') + tabla_heun(fe) + dev_mano(f'y(1) = {n4(y1)}.')
    d5 = dev_nr_cuadratica()
    return hj + desarrollo('3er. Parcial · 26/06/2025 · T.1.1', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('5', '', d5)])


# ───────────────────────── 25/11/2025 ─────────────────────────
def p251125():
    xs, ys = [2, 2.5, 4, 5, 7], [5, 7.8, 8, 11, 10.4]
    f1 = lambda x: -.28 * x * x + 3.47 * x - .26
    r = resolver_mc(xs, ys, [lambda x: x * x, lambda x: ln(x)], ['x²', 'Ln(x)'], f1, 'f2', 'f1', cn=('C₁', 'C₂'))
    c = r['c']; v = R(f1(3))
    assert r['Sd'] < r['Sa'] and abs(c[0] + .1072) < 3e-4
    g = lambda x: .03 * x ** 3 - 3 * x - 6 * cos(x) - 56
    dg = lambda x: .09 * x * x - 3 + 6 * sen(x)
    fn = nr(g, dg, 15, tolx=1e-3, toly=1e-3); raiz = fn[-1][4]
    assert abs(raiz - 14.7746) < 2e-4
    meses = int(raiz); dias = (raiz - meses) * 30
    fe = heun(lambda x, y: (.3 * x - 4 * y) / .8, 6, 14, .5, 2); y7 = fe[-1][5]
    assert abs(y7 - 36.3301) < 1e-3
    cabe = cab('2do.Parcial', '25 de noviembre de 2025', 'T.2', 'Aproximación de Funciones – Ecuaciones No Lineales – Ecuaciones Diferenciales', nota=None,
               catedra='Cátedra de Matemática Superior', crit=CRIT)
    hj = hoja(cabe,
              ej(1, 'Dadas la siguiente tabla de datos obtenidos experimentalmente:',
                 T(['x', '2', '2,5', '4', '5', '7'], ['y', '5', '7,8', '8', '11', '10,4'], gris=True),
                 sub('Se pide calcular <mark>f(3)</mark> con la función que mejor aproxime a los puntos datos entre las 2 funciones siguientes: &nbsp;(trabajar con 4 decimales en todos los cálculos)'),
                 fm(m('f1 (x) = −0,28 x² + 3,47x − 0,26'), True), fm(m('f2 (x) = C₁ x² + C₂Ln(x)'), True),
                 mano(f'f2 = {f_txt(c, ["x²", "Ln(x)"])} ; S₁ = {n4(r["Sd"])} &lt; S₂ = {n4(r["Sa"])} → la mejor es f1 → ' + box(f'f1(3) = {n4(v)}') + ATRAS)),
              ej(2, 'Dadas las funciones de ingresos I(x) y egresos E(x) de una empresa; (ingresos y egresos: medidos en millones de pesos; x: es tiempo medido en meses), se pide determinar con el método de Newton Raphson con una precisión en miles de pesos, '
                    '<mark>en cuánto tiempo la ganancia de la empresa superará los $ 65.000.000 de pesos</mark>. Tener en cuenta que hoy = tiempo cero, utilizar Newton-Raphson con dx &lt;= 10<sup>-3</sup>. '
                    'Expresar el resultado en años, meses y días (considerando los meses como 30 días).',
                 fm(m('I (x) = 0,03 x³ − 3x'), True), fm(m('E (x) = 6 cos (x) − 9'), True),
                 mano(f'G − 65 = 0,03x³ − 3x − 6cos x − 56 = 0 ; raíz en [14,5; 15] ; NR desde 15 → x = {n4(raiz)} meses → ' + box(f'1 año, {meses - 12} meses y {int(dias)} días') + ATRAS)),
              ej(3, 'Dada la siguiente ecuación: <b>0,8y´ + 4y – 0,3x = 0</b>, se pide calcular y(7) en dos pasos con el método de Euler Mejorado sabiendo que y(6) = 14.',
                 mano(f'y′ = (0,3x − 4y)/0,8 ; h = (7 − 6)/2 = 0,5 → y(6,5) = {n4(fe[0][5])} → ' + box(f'y(7) = {n4(y7)}') + ATRAS)),
              ej(4, 'Demuestra analíticamente la velocidad de convergencia cuadrática del Método de Newton Raphson.',
                 mano('G(x) = x − f/f′ → G′ = f·f″/f′² → G′(ε) = 0 ; Taylor de G en ε: ' + box('e<sub>k+1</sub> = ' + F('G″(ξ)', '2') + '·e<sub>k</sub>²') + ATRAS)),
              ej(5, 'Deduce desde un gráfico claro y con todos los elementos definidos en el mismo, la fórmula del Método de Euler Mejorado; explicando de donde se obtiene cada una de sus partes. '
                    'Dejar expresado en el gráfico: el error cometido y cuál es el valor que se obtiene con el método numérico.',
                 mano(EM_FORM + ' ; valor obtenido y<sub>m+1</sub>, error |y(x<sub>m+1</sub>) − y<sub>m+1</sub>|' + ATRAS)), ar=True)
    d1 = dev_mano('f1 ya tiene sus coeficientes: solo se calcula su S.') + r['html'] + \
        dev_mano(f'S de f1 = {n4(r["Sd"])} &lt; S de f2 = {n4(r["Sa"])} → la mejor es f1 (por poco) ; f1(3) = −0,28·9 + 3,47·3 − 0,26 = {n4(v)}.')
    d2 = dev_mano('Ganancia: G(x) = I − E = 0,03x³ − 3x − 6cos x + 9 (millones). Supera 65 millones cuando G(x) = 65 →',
                  'f(x) = 0,03x³ − 3x − 6cos x − 56 = 0 ; f′(x) = 0,09x² − 3 + 6sen x. Precisión en miles de pesos: |f| ≤ 0,001 (millones).') + \
        tvals(g, [0, 4, 8, 12, 14, 14.5, 15]) + \
        dev_mano('f es negativa hasta x = 14,5 y cambia de signo en [14,5; 15]. Desde x₀ = 15:') + tabla_nr(fn) + \
        figs((fig_raiz(g, (0, 16), (-80, 25), raiz, [4, 8, 12], 'f(x) = G(x) − 65', x0=15), 'la ganancia llega a 65 millones')) + \
        dev_mano(f'x = {n4(raiz)} meses = 12 meses (1 año) + {meses - 12} meses + {n4(raiz - meses)}·30 = {n4(dias)} días → la ganancia supera los 65 millones a 1 año, {meses - 12} meses y {int(dias)} días.')
    d3 = dev_mano('0,8y′ + 4y − 0,3x = 0 → y′ = f(x, y) = ' + F('0,3x − 4y', '0,8') + ' ; y(6) = 14 ; h = (7 − 6)/2 = 0,5') + tabla_heun(fe) + \
        dev_mano(f'y(7) = {n4(y7)}. (Con h = 0,5 el paso es grande para esta ecuación y los valores oscilan creciendo; con un h más chico se acercarían a la solución real.)')
    d4 = dev_nr_cuadratica()
    d5 = dev_em()
    return hj + desarrollo('2do. Parcial · 25/11/2025 · T.2', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', d5)])


PARCIALES = [('parcial-2022-06-25-resuelto', '3º parcial 25/06/2022 (resuelto)', p220625),
             ('parcial-2022-11-08-resuelto', '3º parcial 08/11/2022 (resuelto)', p221108),
             ('parcial-2023-11-25-tema-1-resuelto', '3º parcial 25/11/2023, tema 1 (resuelto)', p231125_1),
             ('parcial-2023-11-25-tema-2-resuelto', '3º parcial 25/11/2023, tema 2 (resuelto)', p231125_2),
             ('parcial-2024-11-27-resuelto', '3º parcial 27/11/2024 (resuelto)', p241127),
             ('parcial-2025-06-26-resuelto', '3º parcial 26/06/2025 (resuelto)', p250626),
             ('parcial-2025-11-22-resuelto', '3º parcial 22/11/2025 (resuelto)', p251122),
             ('parcial-2025-11-25-resuelto', '3º parcial 25/11/2025 (resuelto)', p251125),
             ('parcial-sin-fecha-resuelto', '3º parcial sin fecha (resuelto)', psf)]


def main():
    ch = P.A.chromium()
    for nombre, titulo, fn in PARCIALES:
        if len(sys.argv) < 2 or sys.argv[1] in nombre:
            P.guardar([fn()], os.path.join(P.MAT, 'p3', 'parciales', nombre + '.pdf'), 'Análisis Numérico · ' + titulo, ch)


if __name__ == '__main__':
    main()
