#!/usr/bin/env python3
"""Análisis Matemático II (AM2): los parciales prácticos «en papel», resueltos a mano.
  · 1º parcial: 2022 (tema 2), 2023 (dos tomas, temas 1 y 2 de cada una) y 2024 (tema 2).
  · 2º parcial: el de 2023 (modelo).
Cada examen es una página del alto que haga falta: arriba la hoja pasada en limpio (el encabezado, las consignas con su
puntaje y las fórmulas como en la hoja de la cátedra), con la resolución a mano encima (el resultado debajo de cada ítem
y el resaltador en lo que pide la consigna), y abajo, después de la línea punteada, el desarrollo: los dominios
graficados, las cuentas largas y las tablas. Las fotos de los exámenes no se publican (y en una venía la resolución de otro
alumno con su nombre): acá va solo la transcripción. Cada resultado se comprueba con sympy al correr el script.
Salida: material/analisis-matematico-2/p1/parciales/parcial-practico-<año>-<tema>-resuelto.pdf (un PDF por examen)
        material/analisis-matematico-2/p2/parciales/parcial-practico-2023-resuelto.pdf
Necesita Chromium (el de Playwright), pymupdf, numpy y sympy. Desde la raíz:  python3 herramientas/quiz/am2_parciales.py
"""
import os, sys, tempfile
import numpy as np
import sympy as sp

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ssl_papel as SP             # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'analisis-matematico-2')
AZUL = '#1d4ed8'

CSS = """
.hj { font-family: Carlito, Calibri, sans-serif; font-size: 11.6pt; line-height: 1.35; color: #111; }
.hj .cab { display: grid; grid-template-columns: 1fr 1fr 1fr; border: none; font-size: 10.4pt; font-weight: 700; padding: 0; margin-bottom: 4pt; }
.hj .cab div:nth-child(2) { text-align: center; } .hj .cab div:nth-child(3) { text-align: right; }
.hj .tit { text-align: center; font-weight: 700; text-decoration: underline; font-size: 12pt; margin: 6pt 0 10pt; }
.hj .ej { margin: 0 0 9pt; break-inside: avoid; }
.hj .ej > p { margin: 0 0 3pt; padding-left: 16pt; text-indent: -16pt; }
.hj .it { margin: 2pt 0 2pt 22pt; padding-left: 14pt; text-indent: -14pt; }
.hj .fm { text-align: center; margin: 5pt 0; }
.m { font-family: 'Liberation Serif', 'Times New Roman', serif; font-weight: 700; font-style: italic; white-space: nowrap; }
.mn { font-family: 'Liberation Serif', 'Times New Roman', serif; white-space: nowrap; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 1pt; text-indent: 0; }
.fr > span:first-child { border-bottom: .9pt solid currentColor; padding: 0 2pt; } .fr > span:last-child { padding: 0 2pt; }
.rz { white-space: nowrap; text-indent: 0; } .rz > span { border-top: .9pt solid currentColor; padding: 1pt 1pt 0; }
.hj .mano.r { margin: 1pt 0 3pt 38pt; font-size: 15pt; }
.dev .c .mano { margin: 2pt 0 3pt; font-size: 14.5pt; }
.dev .rot { font-weight: 700; margin: 4pt 0 2pt; }
.dev table.t td, .dev table.t th { font-size: 9.6pt; }
.figs { display: flex; gap: 12pt; align-items: flex-start; flex-wrap: wrap; }
"""


# ───────────────────────── piezas ─────────────────────────
def F(n, d): return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def R(x): return f'<span class="rz">√<span>{x}</span></span>'
def m(t): return f'<span class="m">{t}</span>'
def mano(t): return f'<div class="mano r">{t}</div>'
ATRAS = ' <span class="atras">(sigue atrás)</span>'


def cab_2k10(tema):
    return (f'<div class="cab"><div>Nombre:<br>Fecha</div><div>legajo:<br>PRIMER PARCIAL- Tema {tema}</div><div>Curso: 2K10</div></div>'
            '<div class="tit">ANALISIS MATEMATICO II</div>')


def ej(n, pts, texto, items=(), notas=()):
    pt = f'({pts} puntos) ' if pts else ''
    h = f'<div class="ej"><p><b>{n}.</b>&nbsp; {pt}{texto}</p>'
    for t in items: h += f'<div class="it">{t}</div>'
    for t in notas: h += mano(t)
    return h + '</div>'


def desarrollo(titulo, filas):
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{titulo}</span></div><div class="filas">'
    for n, pts, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">{pts}</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


def dev_mano(*lineas): return '<div class="mano">' + '<br>'.join(lineas) + '</div>'


# ───────────────────────── gráficos (SVG a mano) ─────────────────────────
def grafico(cond, xr, yr, curvas=(), puntos=(), flechas=(), textos=(), ancho=280, paso=1.0):
    """región cond(x, y) pintada; curvas: (tipo, datos, incluida, rótulo); escalas iguales en x e y"""
    (x0, x1), (y0, y1) = xr, yr
    esc = ancho / (x1 - x0); alto = (y1 - y0) * esc
    X = lambda x: (x - x0) * esc; Y = lambda y: (y1 - y) * esc
    s = f'<svg viewBox="-14 -6 {ancho + 28} {alto + 20}" width="{ancho + 28}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<defs><marker id="pf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{AZUL}"/></marker></defs>'
    if cond is not None:
        n = int(ancho / paso)
        xs = x0 + (np.arange(n) + .5) * (x1 - x0) / n
        filas = int(alto / paso)
        ys = y1 - (np.arange(filas) + .5) * (y1 - y0) / filas
        XX, YY = np.meshgrid(xs, ys)
        with np.errstate(all='ignore'):
            M = cond(XX, YY)
        celda = (x1 - x0) / n * esc
        rects = []
        for i in range(filas):
            fila = M[i]; j = 0
            while j < n:
                if fila[j]:
                    k = j
                    while k < n and fila[k]: k += 1
                    rects.append(f'<rect x="{j * celda:.1f}" y="{i * celda:.1f}" width="{(k - j) * celda + .3:.1f}" height="{celda + .3:.1f}"/>')
                    j = k
                else: j += 1
        s += '<g fill="#bfdbfe" opacity=".9">' + ''.join(rects) + '</g>'
    # ejes
    s += f'<g stroke="#64748b" stroke-width=".8"><line x1="0" y1="{Y(0):.1f}" x2="{ancho}" y2="{Y(0):.1f}" marker-end="url(#pf)"/><line x1="{X(0):.1f}" y1="{alto}" x2="{X(0):.1f}" y2="0"/></g>'
    for t in range(int(np.ceil(x0)), int(np.floor(x1)) + 1):
        if t: s += f'<line x1="{X(t):.1f}" y1="{Y(0) - 2:.1f}" x2="{X(t):.1f}" y2="{Y(0) + 2:.1f}" stroke="#64748b" stroke-width=".7"/><text x="{X(t):.1f}" y="{Y(0) + 9:.1f}" font-size="6.5" text-anchor="middle" fill="#64748b">{t}</text>'
    for t in range(int(np.ceil(y0)), int(np.floor(y1)) + 1):
        if t: s += f'<line x1="{X(0) - 2:.1f}" y1="{Y(t):.1f}" x2="{X(0) + 2:.1f}" y2="{Y(t):.1f}" stroke="#64748b" stroke-width=".7"/><text x="{X(0) - 4:.1f}" y="{Y(t) + 2:.1f}" font-size="6.5" text-anchor="end" fill="#64748b">{t}</text>'
    s += f'<text x="{ancho + 4}" y="{Y(0) + 3:.1f}" font-size="8" fill="#334155">x</text><text x="{X(0) + 4:.1f}" y="6" font-size="8" fill="#334155">y</text>'
    for tipo, datos, incl, rot in curvas:
        if tipo == 'yfx':
            xs = np.linspace(x0, x1, 400); ys = datos(xs); pts = [(X(a), Y(b)) for a, b in zip(xs, ys) if y0 - 1 <= b <= y1 + 1]
        elif tipo == 'xfy':
            ys = np.linspace(y0, y1, 400); xs = datos(ys); pts = [(X(a), Y(b)) for a, b in zip(xs, ys) if x0 - 1 <= a <= x1 + 1]
        elif tipo == 'elipse':
            cx, cy, a, b = datos; t = np.linspace(0, 2 * np.pi, 300); pts = [(X(cx + a * np.cos(u)), Y(cy + b * np.sin(u))) for u in t]
        elif tipo == 'vline':
            pts = [(X(datos), Y(y0)), (X(datos), Y(y1))]
        elif tipo == 'hline':
            pts = [(X(x0), Y(datos)), (X(x1), Y(datos))]
        trazo = '' if incl else ' stroke-dasharray="4 3"'
        s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{AZUL}" stroke-width="1.3"{trazo}/>'
        if rot:
            (rx, ry), txt = rot
            s += f'<text x="{X(rx):.1f}" y="{Y(ry):.1f}" font-family="Mano" font-size="12" fill="{AZUL}">{txt}</text>'
    for (px, py), txt in puntos:
        s += f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="2.3" fill="{AZUL}"/><text x="{X(px) + 4:.1f}" y="{Y(py) - 4:.1f}" font-family="Mano" font-size="12" fill="{AZUL}">{txt}</text>'
    for (ax, ay), (bx, by), txt in flechas:
        s += f'<line x1="{X(ax):.1f}" y1="{Y(ay):.1f}" x2="{X(bx):.1f}" y2="{Y(by):.1f}" stroke="{AZUL}" stroke-width="1.6" marker-end="url(#pf)"/>'
        if txt: s += f'<text x="{X(bx) + 3:.1f}" y="{Y(by):.1f}" font-family="Mano" font-size="12" fill="{AZUL}">{txt}</text>'
    for (tx, ty), txt in textos:
        s += f'<text x="{X(tx):.1f}" y="{Y(ty):.1f}" font-family="Mano" font-size="12" fill="{AZUL}">{txt}</text>'
    return s + '</svg>'


# ───────────────────────── comprobaciones con sympy ─────────────────────────
x, y, z, t, mm, w = sp.symbols('x y z t m w', real=True)


def hessiano_puntos(f):
    fx, fy = sp.diff(f, x), sp.diff(f, y)
    sols = sp.solve([fx, fy], [x, y], dict=True)
    res = []
    for s_ in sols:
        H = sp.simplify(sp.diff(f, x, 2) * sp.diff(f, y, 2) - sp.diff(f, x, y) ** 2).subs(s_)
        fxx = sp.diff(f, x, 2).subs(s_)
        tipo = 'silla' if H < 0 else ('máx' if fxx < 0 else 'mín')
        res.append((sp.nsimplify(s_[x]), sp.nsimplify(s_[y]), tipo, sp.nsimplify(f.subs(s_))))
    return res


def comprobar():
    r = {}
    # 2022 · 2: gradiente de h en (1; 0)
    h = 2 * sp.exp(-x ** 2) + sp.exp(-3 * y ** 2)
    r['22-2'] = (sp.diff(h, x).subs({x: 1, y: 0}), sp.diff(h, y).subs({x: 1, y: 0}))
    assert r['22-2'] == (-4 * sp.exp(-1), 0)
    # 2022 · 3
    f = x ** 4 / 4 + y ** 3 / 3 + x ** 3 - 5 * x ** 2 - 2 * y ** 2 + 3 * y
    r['22-3'] = sorted(hessiano_puntos(f), key=lambda q: (float(q[0]), float(q[1])))
    assert {(q[0], q[1], q[2], q[3]) for q in r['22-3']} == {(-5, 1, 'silla', sp.Rational(-1109, 12)), (-5, 3, 'mín', sp.Rational(-375, 4)), (0, 1, 'máx', sp.Rational(4, 3)),
                                                         (0, 3, 'silla', 0), (2, 1, 'silla', sp.Rational(-20, 3)), (2, 3, 'mín', -8)}
    # 2023 A · T1
    u = y ** 4 * x * (x - 9) + 3 * x ** z
    X_, Y_ = t ** 4 * mm ** 3, 4 * mm ** t
    ut = sp.diff(u.subs({x: X_, y: Y_}), t).subs({mm: 2, z: 1, t: -1})
    assert sp.simplify(ut - (-3680 - 512 * sp.log(2))) == 0
    r['23a1-1'] = ut
    Fi = sp.atan(x ** 2 * y) - z ** 5 - 1 - sp.atan(2)
    P = {x: -1, y: 2, z: -1}
    assert Fi.subs(P) == 0
    r['23a1-2'] = sp.simplify((-sp.diff(Fi, z) / sp.diff(Fi, y)).subs(P)); assert r['23a1-2'] == 25
    r['23a2-2'] = sp.simplify((-sp.diff(Fi, x) / sp.diff(Fi, y)).subs(P)); assert r['23a2-2'] == 4
    for per, lado in ((8, 2), (24, 6)):
        lam = sp.symbols('lam')
        L = x * y + lam * (2 * x + 2 * y - per)
        sol = sp.solve([sp.diff(L, x), sp.diff(L, y), sp.diff(L, lam)], [x, y, lam], dict=True)[0]
        assert sol[x] == sol[y] == lado
        HB = sp.Matrix([[0, 2, 2], [2, 0, 1], [2, 1, 0]]).det(); assert HB == 8
    f4 = x ** 4 / 4 - sp.Rational(4, 3) * x ** 3 + x ** 2 + y ** 3 + 3 * y ** 2
    r['23a1-4'] = hessiano_puntos(f4)
    tipos = {(sp.nsimplify(q[0]), q[1]): q[2] for q in r['23a1-4']}
    assert tipos[(0, 0)] == 'mín' and tipos[(0, -2)] == 'silla' and tipos[(2 + sp.sqrt(2), 0)] == 'mín' and tipos[(2 - sp.sqrt(2), -2)] == 'máx'
    # 2023 A · T2
    u2 = z ** 3 * y + x * z ** (y + 2)
    ux = sp.diff(u2.subs({y: -x ** (2 * t), z: t ** 3}), x).subs({x: 1, t: 2})
    assert sp.simplify(ux - (-2040 - 96 * sp.log(2))) == 0
    r['23a2-1'] = ux
    f5 = 2 * x ** 3 - 6 * x ** 2 + y ** 4 / 4 - sp.Rational(4, 3) * y ** 3 + y ** 2
    tipos = {(q[0], sp.nsimplify(q[1])): q[2] for q in hessiano_puntos(f5)}
    assert tipos[(0, 0)] == 'silla' and tipos[(0, 2 - sp.sqrt(2))] == 'máx' and tipos[(2, 0)] == 'mín' and tipos[(2, 2 + sp.sqrt(2))] == 'mín' and tipos[(2, 2 - sp.sqrt(2))] == 'silla'
    r['23a2-4'] = hessiano_puntos(f5)
    # 2023 B · T1
    fb = y * x * sp.sin(x ** 2 - y); assert sp.diff(fb, y).subs({x: -2, y: 4}) == 8
    fl = x ** y * sp.log(x ** 2 * y)
    assert fl.subs({x: 1, y: 1}) == 0 and sp.diff(fl, x).subs({x: 1, y: 1}) == 2 and sp.diff(fl, y).subs({x: 1, y: 1}) == 1
    fd = 6 * sp.log(sp.sqrt(x ** 2 + x * y))
    g = [sp.simplify(sp.diff(fd, v).subs({x: 1, y: 2})) for v in (x, y)]; assert g == [4, 1]
    # 2023 B · T2
    ft = sp.tan(x ** 3 * y) + 3 * y ** 2 + 3 * x * y; assert sp.diff(ft, x).subs({x: 0, y: 2}) == 6
    assert sp.Rational(20) * sp.Rational(2, 10) + 30 * sp.Rational(2, 10) == 10
    fg = 2 * sp.sqrt(x * y) + sp.log(x ** 2 + y ** 3)
    g2 = [sp.simplify(sp.diff(fg, v).subs({x: 1, y: 1})) for v in (x, y)]; assert g2 == [2, sp.Rational(5, 2)]
    assert sp.simplify((g2[0] * -2 + g2[1] * 2) / sp.sqrt(8) - sp.sqrt(2) / 4) == 0
    # 2024 · T2
    F24 = sp.log(x ** 2 + y ** 3) / x ** y + z ** 3 - 10
    P24 = {x: sp.E, y: 0, z: 2}
    assert sp.simplify(F24.subs(P24)) == 0
    Fx, Fy, Fz = [sp.simplify(sp.diff(F24, v).subs(P24)) for v in (x, y, z)]
    assert (Fx, Fy, Fz) == (2 / sp.E, -2, 12)
    assert sp.simplify(-Fy / Fx) == sp.E and sp.simplify(-Fz / Fx) == -6 * sp.E
    W = sp.atan(x ** 2 + y ** 2 - 4 * z) / t ** 3
    wx = sp.diff(W.subs({y: x ** mm - 4, z: 2 * mm ** 4}), x).subs({mm: 1, x: 2, t: 2})
    assert sp.simplify(wx) == 0
    lam = sp.symbols('lam')
    L = x ** 2 + y ** 2 + lam * (x - y ** 2 - 4)
    sols = [s_ for s_ in sp.solve([sp.diff(L, x), sp.diff(L, y), sp.diff(L, lam)], [x, y, lam], dict=True) if s_[y].is_real]
    assert sols == [{x: 4, y: 0, lam: -8}]
    assert sp.Matrix([[0, 1, 0], [1, 2, 0], [0, 0, 18]]).det() == -18
    # 2º parcial 2023
    area = sp.integrate(x ** 2 - (-4 * x - 3), (x, -1, -sp.Rational(1, 2))) + sp.integrate(x ** 2 - (-4 * x ** 2), (x, -sp.Rational(1, 2), 0))
    assert sp.integrate(x ** 2 + 4 * x + 3, (x, -1, -sp.Rational(1, 2))) == sp.Rational(7, 24) and area == sp.Rational(1, 2)
    Y = -x + 2
    ic = sp.integrate((3 * x + Y) - Y ** 2 * sp.diff(Y, x), (x, 0, 2)); assert ic == sp.Rational(32, 3)
    C = sp.symbols('C')
    yy = sp.Function('yy')
    sol = y ** 3 + 4 * x ** 2 * y - C * x ** 4          # solución implícita de la homogénea
    dydx = -sp.diff(sol, x) / sp.diff(sol, y)
    Cval = sp.solve(sol, C)[0]
    assert sp.simplify((dydx - (4 * y ** 3 + 8 * y * x ** 2) / (3 * y ** 2 * x + 4 * x ** 3)).subs(C, Cval)) == 0
    c1, c2 = sp.symbols('C1 C2')
    ys = c1 * sp.cos(5 * x) + c2 * sp.sin(5 * x) + (x / 2 - sp.Rational(1, 26)) * sp.exp(x)
    assert sp.simplify(sp.diff(ys, x, 2) + 25 * ys - 13 * x * sp.exp(x)) == 0
    return r


# ───────────────────────── 1º parcial ─────────────────────────
def p2022():
    hoja = ('<div class="hj"><div class="tit" style="margin-top:0">TEMA 2</div>'
            '<div style="display:flex;justify-content:space-between;font-weight:700"><span><u>1º Parcial de Análisis Matemático II :</u></span><span><u>Fecha:</u></span></div>'
            '<div style="display:flex;justify-content:space-between;font-weight:700;margin:4pt 0 8pt"><span><u>Apellido y Nombre:</u></span><span><u>Legajo y Curso:</u></span></div>' +
            ej('1)', None, '<mark>Determinar analítica y gráficamente el dominio</mark> de la siguiente función.',
               ['<div class="fm">' + m('Z = ' + F('arcsen(y − x<sup>2</sup>)', R('2 − |x|'))) + '</div>'],
               ['−1 ≤ y − x² ≤ 1 → x² − 1 ≤ y ≤ x² + 1, &nbsp;y &nbsp;2 − |x| &gt; 0 → −2 &lt; x &lt; 2' + ATRAS]) +
            ej('2)', None, 'Si denotamos con ' + m('h(x; y) = 2e<sup>−x²</sup> + e<sup>−3y²</sup>') + ' la altura de una montaña en la posición (x;y). En <mark>qué dirección y sentido desde (1;0)</mark> se debe comenzar a caminar para escalar lo más rápido posible?',
               notas=['∇h(1; 0) = (−4/e ; 0) → hacia el oeste: dirección del eje x, sentido negativo, u = (−1; 0)']) +
            ej('3)', None, '<mark>Hallar los extremos relativos y los puntos de ensilladura</mark> de la siguiente función.',
               ['<div class="fm">' + m('z = ' + F('x<sup>4</sup>', '4') + ' + ' + F('y<sup>3</sup>', '3') + ' + x<sup>3</sup> − 5x<sup>2</sup> − 2y<sup>2</sup> + 3y') + '</div>'],
               ['máx (0; 1) z = 4/3 · mín (−5; 3) z = −375/4 y (2; 3) z = −8 · sillas (0; 3), (−5; 1), (2; 1)' + ATRAS]) + '</div>')
    g = grafico(lambda X, Y: (np.abs(X) < 2) & (Y >= X ** 2 - 1) & (Y <= X ** 2 + 1), (-3, 3), (-1.6, 5.4),
                [('yfx', lambda X: X ** 2 + 1, True, ((1.2, 4.6), 'y = x² + 1')), ('yfx', lambda X: X ** 2 - 1, True, ((2.05, 2.2), 'y = x² − 1')),
                 ('vline', -2, False, ((-2.9, 4.9), 'x = −2')), ('vline', 2, False, ((2.1, 4.9), 'x = 2'))], ancho=250)
    dev = desarrollo('1º parcial · Tema 2 · 15/06/2022', [
        ('1', '', '<div class="figs">' + g + dev_mano('arcsen u existe si −1 ≤ u ≤ 1:', 'y − x² ≥ −1 → y ≥ x² − 1 (parábola, línea llena)', 'y − x² ≤ 1 → y ≤ x² + 1 (parábola, línea llena)',
                                                   'raíz en el denominador: 2 − |x| &gt; 0 → |x| &lt; 2', '(rectas x = ±2 punteadas: no entran)', '',
                                                   'D = {(x; y) ∈ R² / −2 &lt; x &lt; 2 ∧ x² − 1 ≤ y ≤ x² + 1}') + '</div>'),
        ('2', '', dev_mano('h<sub>x</sub> = −4x·e<sup>−x²</sup> → h<sub>x</sub>(1; 0) = −4/e ≈ −1,47 &nbsp; · &nbsp; h<sub>y</sub> = −6y·e<sup>−3y²</sup> → h<sub>y</sub>(1; 0) = 0',
                           'La derivada direccional es máxima en la dirección del gradiente: ∇h(1; 0) = (−4/e ; 0), su versor es (−1 ; 0).',
                           'Hay que caminar en la dirección del eje x, hacia los x negativos. La pendiente máxima vale |∇h| = 4/e ≈ 1,47.')),
        ('3', '', dev_mano('z<sub>x</sub> = x³ + 3x² − 10x = x(x + 5)(x − 2) = 0 → x = 0, −5, 2',
                           'z<sub>y</sub> = y² − 4y + 3 = (y − 1)(y − 3) = 0 → y = 1, 3 &nbsp;→ 6 puntos críticos',
                           'z<sub>xx</sub> = 3x² + 6x − 10 · z<sub>yy</sub> = 2y − 4 · z<sub>xy</sub> = 0 → H = z<sub>xx</sub>·z<sub>yy</sub>') +
         '<table class="t"><tr><th>punto</th><th>z<sub>xx</sub></th><th>z<sub>yy</sub></th><th>H</th><th>conclusión</th><th>z</th></tr>'
         '<tr><td>(0; 1)</td><td>−10</td><td>−2</td><td>20 &gt; 0</td><td>máximo (z<sub>xx</sub> &lt; 0)</td><td>4/3</td></tr>'
         '<tr><td>(0; 3)</td><td>−10</td><td>2</td><td>−20 &lt; 0</td><td>silla</td><td>0</td></tr>'
         '<tr><td>(−5; 1)</td><td>35</td><td>−2</td><td>−70 &lt; 0</td><td>silla</td><td>−1109/12</td></tr>'
         '<tr><td>(−5; 3)</td><td>35</td><td>2</td><td>70 &gt; 0</td><td>mínimo (z<sub>xx</sub> &gt; 0)</td><td>−375/4</td></tr>'
         '<tr><td>(2; 1)</td><td>14</td><td>−2</td><td>−28 &lt; 0</td><td>silla</td><td>−20/3</td></tr>'
         '<tr><td>(2; 3)</td><td>14</td><td>2</td><td>28 &gt; 0</td><td>mínimo</td><td>−8</td></tr></table>'),
    ])
    return hoja + dev


def p2023_a(tema):
    if tema == 1:
        u_txt = m('u = f(x; y; z) = y<sup>4</sup>x(x − 9) + 3x<sup>z</sup>') + ' si ' + m('{ y = 4.m<sup>t</sup> ; x = t<sup>4</sup>.m<sup>3</sup> }')
        b_txt = 'Calcular la derivada ' + m(F('∂u', '∂t')) + ' en el instante cuando ' + m('m = 2, z = 1') + ' y ' + m('t = −1') + '.'
        r1 = ['u depende de x, y, z; x e y de t y m; z queda sola: ∂u/∂t = u<sub>x</sub>·x<sub>t</sub> + u<sub>y</sub>·y<sub>t</sub> · ∂u/∂m = u<sub>x</sub>·x<sub>m</sub> + u<sub>y</sub>·y<sub>m</sub> · ∂u/∂z = u<sub>z</sub>']
        r1b = ['∂u/∂t = 115·(−32) + (−256)·2ln2 = −3680 − 512 ln 2 ≈ −4034,9' + ATRAS]
        der2 = m(F('∂y', '∂z')); r2 = 'F<sub>z</sub> = −5z⁴ = −5 · F<sub>y</sub> = x²/(1 + x⁴y²) = 1/5 → ∂y/∂z = −F<sub>z</sub>/F<sub>y</sub> = 25'
        per, lado, area = 8, 2, 4
        z4 = m('z = ' + F('x<sup>4</sup>', '4') + ' − ' + F('4', '3') + 'x<sup>3</sup> + x<sup>2</sup> + y<sup>3</sup> + 3y<sup>2</sup>')
        r4 = 'mín (0; 0) y (2 + √2; 0) · máx (2 − √2; −2) · sillas (0; −2), (2 + √2; −2), (2 − √2; 0)' + ATRAS
    else:
        u_txt = m('u = f(x; y; z) = z<sup>3</sup>y + x.z<sup>y+2</sup>') + ' si ' + m('{ y = −x<sup>2t</sup> ; z = t<sup>3</sup> }')
        b_txt = 'Calcular la derivada ' + m(F('∂u', '∂x')) + ' en el instante cuando ' + m('x = 1') + ' y ' + m('t = 2') + '.'
        r1 = ['finales x y t; y depende de x y t, z solo de t: ∂u/∂x = u<sub>x</sub> + u<sub>y</sub>·y<sub>x</sub> · ∂u/∂t = u<sub>y</sub>·y<sub>t</sub> + u<sub>z</sub>·z<sub>t</sub>']
        r1b = ['∂u/∂x = 8 + (512 + 8 ln 8)·(−4) = −2040 − 96 ln 2 ≈ −2106,5' + ATRAS]
        der2 = m(F('∂y', '∂x')); r2 = 'F<sub>x</sub> = 2xy/(1 + x⁴y²) = −4/5 · F<sub>y</sub> = 1/5 → ∂y/∂x = −F<sub>x</sub>/F<sub>y</sub> = 4'
        per, lado, area = 24, 6, 36
        z4 = m('z = 2x<sup>3</sup> − 6x<sup>2</sup> + ' + F('y<sup>4</sup>', '4') + ' − ' + F('4', '3') + 'y<sup>3</sup> + y<sup>2</sup>')
        r4 = 'máx (0; 2 − √2) · mín (2; 0) y (2; 2 + √2) · sillas (0; 0), (0; 2 + √2), (2; 2 − √2)' + ATRAS
    hoja = ('<div class="hj">' + cab_2k10(tema) +
            ej('1', 3, 'Siendo ' + u_txt, ['a) Aplicando la regla de la cadena <mark>armar las expresiones de todas las derivadas</mark> de la función ' + m('u = f(x; y; z)') + '. Obtener todas las funciones derivadas' + (' que intervienen.' if tema == 1 else '.')] + [mano(r1[0])] +
               ['b) ' + b_txt] + [mano(r1b[0])]) +
            ej('2', 2, 'Siendo ' + m('f(x; y; z) = arctg(x<sup>2</sup>y) − z<sup>5</sup> − 1 − arctg(2) = 0') + '. <mark>Calcular ' + der2 + ' en ' + m('P(−1; 2; −1)') + '</mark>.', notas=[r2]) +
            ej('3', 2, 'Usando el método de multiplicadores de Lagrange - Hessiano Orlado: <mark>Calcular el área máxima de un rectángulo</mark> si su perímetro es igual a <b>' + str(per) + '</b>.',
               notas=[f'A = x·y con 2x + 2y = {per} → x = y = {lado} (un cuadrado), A máx = {area} · H̄ = 8 &gt; 0 → máximo' + ATRAS]) +
            ej('4', 3, '<mark>Encuentre todos los puntos críticos</mark> de la siguiente función, indique si son máximos o mínimos o si son puntos de ensilladura:', ['<div class="fm">' + z4 + '</div>'], [r4]) + '</div>')
    if tema == 1:
        f1 = dev_mano('Árbol: u → x, y, z; x → t, m; y → t, m.',
                      'u<sub>x</sub> = y⁴(2x − 9) + 3z·x<sup>z−1</sup> · u<sub>y</sub> = 4y³x(x − 9) · u<sub>z</sub> = 3x<sup>z</sup>·ln x',
                      'x<sub>t</sub> = 4t³m³ · x<sub>m</sub> = 3t⁴m² · y<sub>t</sub> = 4m<sup>t</sup>·ln m · y<sub>m</sub> = 4t·m<sup>t−1</sup>',
                      'b) con m = 2, t = −1: x = (−1)⁴·2³ = 8, y = 4·2<sup>−1</sup> = 2, z = 1',
                      'u<sub>x</sub> = 16·7 + 3·1 = 115 · x<sub>t</sub> = 4(−1)(8) = −32 · u<sub>y</sub> = 4·8·8·(−1) = −256 · y<sub>t</sub> = 4·½·ln 2 = 2 ln 2',
                      '∂u/∂t = 115·(−32) − 256·2 ln 2 = −3680 − 512 ln 2 ≈ −4034,9')
        f3 = dev_mano('L = x·y + λ(2x + 2y − 8)', 'L<sub>x</sub> = y + 2λ = 0 · L<sub>y</sub> = x + 2λ = 0 · L<sub>λ</sub> = 2x + 2y − 8 = 0 → x = y = 2, λ = −1',
                      'H̄ = | 0 2 2 ; 2 0 1 ; 2 1 0 | = 0 − 2(0 − 2) + 2(2 − 0) = 8 &gt; 0 → máximo: A = 2·2 = 4')
        f4 = dev_mano('z<sub>x</sub> = x³ − 4x² + 2x = x(x² − 4x + 2) = 0 → x = 0, 2 ± √2 · z<sub>y</sub> = 3y² + 6y = 3y(y + 2) = 0 → y = 0, −2',
                      'z<sub>xx</sub> = 3x² − 8x + 2 → 2 (x = 0), 4 + 4√2 &gt; 0 (x = 2 + √2), 4 − 4√2 &lt; 0 (x = 2 − √2)',
                      'z<sub>yy</sub> = 6y + 6 → 6 (y = 0), −6 (y = −2) · z<sub>xy</sub> = 0 → H = z<sub>xx</sub>·z<sub>yy</sub>') + \
             '<table class="t"><tr><th>punto</th><th>z<sub>xx</sub></th><th>z<sub>yy</sub></th><th>H</th><th>conclusión</th></tr>' \
             '<tr><td>(0; 0)</td><td>2</td><td>6</td><td>12</td><td>mínimo</td></tr><tr><td>(0; −2)</td><td>2</td><td>−6</td><td>−12</td><td>silla</td></tr>' \
             '<tr><td>(2 + √2; 0)</td><td>4 + 4√2</td><td>6</td><td>&gt; 0</td><td>mínimo</td></tr><tr><td>(2 + √2; −2)</td><td>4 + 4√2</td><td>−6</td><td>&lt; 0</td><td>silla</td></tr>' \
             '<tr><td>(2 − √2; 0)</td><td>4 − 4√2</td><td>6</td><td>&lt; 0</td><td>silla</td></tr><tr><td>(2 − √2; −2)</td><td>4 − 4√2</td><td>−6</td><td>&gt; 0</td><td>máximo (z<sub>xx</sub> &lt; 0)</td></tr></table>'
    else:
        f1 = dev_mano('Árbol: u → x, y, z; y → x, t; z → t. (x aparece dos veces: directa y a través de y.)',
                      'u<sub>x</sub> = z<sup>y+2</sup> · u<sub>y</sub> = z³ + x·z<sup>y+2</sup>·ln z · u<sub>z</sub> = 3z²y + x(y + 2)z<sup>y+1</sup>',
                      'y<sub>x</sub> = −2t·x<sup>2t−1</sup> · y<sub>t</sub> = −2x<sup>2t</sup>·ln x · z<sub>t</sub> = 3t²',
                      'b) con x = 1, t = 2: y = −1, z = 8 → u<sub>x</sub> = 8¹ = 8 · u<sub>y</sub> = 512 + 8 ln 8 · y<sub>x</sub> = −4',
                      '∂u/∂x = 8 + (512 + 8 ln 8)(−4) = −2040 − 32 ln 8 = −2040 − 96 ln 2 ≈ −2106,5')
        f3 = dev_mano('L = x·y + λ(2x + 2y − 24) → y + 2λ = 0, x + 2λ = 0 → x = y = 6, λ = −3',
                      'H̄ = | 0 2 2 ; 2 0 1 ; 2 1 0 | = 8 &gt; 0 → máximo: A = 6·6 = 36')
        f4 = dev_mano('z<sub>x</sub> = 6x² − 12x = 6x(x − 2) = 0 → x = 0, 2 · z<sub>y</sub> = y³ − 4y² + 2y = y(y² − 4y + 2) = 0 → y = 0, 2 ± √2',
                      'z<sub>xx</sub> = 12x − 12 → −12 (x = 0), 12 (x = 2) · z<sub>yy</sub> = 3y² − 8y + 2 → 2, 4 + 4√2, 4 − 4√2 · z<sub>xy</sub> = 0') + \
             '<table class="t"><tr><th>punto</th><th>z<sub>xx</sub></th><th>z<sub>yy</sub></th><th>H</th><th>conclusión</th></tr>' \
             '<tr><td>(0; 0)</td><td>−12</td><td>2</td><td>&lt; 0</td><td>silla</td></tr><tr><td>(0; 2 + √2)</td><td>−12</td><td>4 + 4√2</td><td>&lt; 0</td><td>silla</td></tr>' \
             '<tr><td>(0; 2 − √2)</td><td>−12</td><td>4 − 4√2</td><td>&gt; 0</td><td>máximo</td></tr><tr><td>(2; 0)</td><td>12</td><td>2</td><td>&gt; 0</td><td>mínimo</td></tr>' \
             '<tr><td>(2; 2 + √2)</td><td>12</td><td>4 + 4√2</td><td>&gt; 0</td><td>mínimo</td></tr><tr><td>(2; 2 − √2)</td><td>12</td><td>4 − 4√2</td><td>&lt; 0</td><td>silla</td></tr></table>'
    dev = desarrollo(f'1º parcial 2023 · Tema {tema}', [('1', '3', f1), ('3', '2', f3), ('4', '3', f4)])
    return hoja + dev


def p2023_b(tema):
    if tema == 1:
        dom = m('z = ' + F('ln[1 − ' + F('(x−1)<sup>2</sup>', '16') + ' − ' + F('(y+2)<sup>2</sup>', '25') + ']', R('(y − x<sup>2</sup> − x + 2).(y − 2)')))
        r_dom = 'adentro de la elipse de centro (1; −2) y semiejes 4 y 5, y (y − x² − x + 2)(y − 2) &gt; 0' + ATRAS
        e2 = ('Calcular la pendiente de la recta tangente a la curva de intersección de la superficie ' + m('f(x; y) = y.x.sen(x<sup>2</sup> − y)') + ' con el plano ' + m('x = −2') + ' en el punto ' + m('P(−2; 4)') + '.',
              'x fijo → pendiente = f<sub>y</sub>(−2; 4) = x·sen(x² − y) − xy·cos(x² − y) = 0 + 8 = 8')
        e3 = ('<mark>Linealizar la función</mark> ' + m('f(x; y) = x<sup>y</sup>.ln(x<sup>2</sup>y)') + ' en el punto ' + m('P(1; 1)') + '.',
              'f(1; 1) = 0 · f<sub>x</sub>(1; 1) = 2 · f<sub>y</sub>(1; 1) = 1 → L(x; y) = 2(x − 1) + (y − 1) = 2x + y − 3')
        e4 = ('Siendo ' + m('f(x; y) = 6.ln(' + R('x<sup>2</sup> + xy') + ')') + ' y el punto ' + m('P(1; 2)') + '. Calcular:',
              ['a- La derivada direccional en el punto ' + m('P(1; 2)') + ' y hacia la dirección del punto ' + m('P(3; 4)') + '.', mano('∇f(1; 2) = (4; 1), u = (1; 1)/√2 → D<sub>u</sub>f = 5/√2 ≈ 3,54'),
               'b- <mark>Calcular la máxima derivada direccional</mark> con su dirección y sentido.', mano('máx = |∇f| = √17 ≈ 4,12, en la dirección y sentido de ∇f: (4; 1)/√17'),
               'c- Graficar el gradiente y el punto b-.', mano('el vector (4; 1) apoyado en P(1; 2)' + ATRAS)])
    else:
        dom = m('z = ' + F(R('(x − y<sup>2</sup>).[1 − (x − 4)<sup>2</sup> − (y − 2)<sup>2</sup>]'), 'ln(y + x − 2)'))
        r_dom = '(x − y²)·[1 − (x − 4)² − (y − 2)²] ≥ 0, x + y &gt; 2 y x + y ≠ 3' + ATRAS
        e2 = ('Calcular la pendiente de la recta tangente a la curva de intersección de la superficie ' + m('f(x; y) = tg(x<sup>3</sup>y) + 3y<sup>2</sup> + 3xy') + ' con el plano ' + m('y = 2') + ' en el punto ' + m('P(0; 2)') + '.',
              'y fijo → pendiente = f<sub>x</sub>(0; 2) = sec²(x³y)·3x²y + 3y = 0 + 6 = 6')
        e3 = ('Las dimensiones de un rectángulo se miden como 30 cm y 20 cm. El margen de error en la medición se encuentra alrededor de los 2 mm. <mark>Estimar el máximo error posible del área</mark> del rectángulo en cm.',
              'A = x·y → dA = y·dx + x·dy = 20·0,2 + 30·0,2 = 10 cm²')
        e4 = ('Siendo ' + m('f(x; y) = 2.' + R('x.y') + ' + ln(x<sup>2</sup> + y<sup>3</sup>)') + ' y el punto ' + m('P(1; 1)') + '. Calcular:',
              ['a- La derivada direccional en el punto ' + m('P(1; 1)') + ' y hacia la dirección del punto ' + m('P(−1; 3)') + '.', mano('∇f(1; 1) = (2; 5/2), u = (−1; 1)/√2 → D<sub>u</sub>f = (1/2)/√2 = √2/4 ≈ 0,35'),
               'b- <mark>Calcular la mínima derivada direccional</mark> con su dirección y sentido.', mano('mín = −|∇f| = −√41/2 ≈ −3,20, en el sentido opuesto al gradiente: (−4; −5)/√41'),
               'c- Graficar el gradiente y el punto b-.', mano('∇f = (2; 5/2) y −∇f apoyados en P(1; 1)' + ATRAS)])
    hoja = ('<div class="hj">' + cab_2k10(tema) +
            ej('1', 3, '<mark>Determinar gráfica y analíticamente el dominio</mark> de la siguiente función:', ['<div class="fm">' + dom + '</div>'], [r_dom]) +
            ej('2', 2, e2[0], notas=[e2[1]]) + ej('3', 2, e3[0], notas=[e3[1]]) + ej('4', 3, e4[0], e4[1]) + '</div>')
    if tema == 1:
        par = lambda X: X ** 2 + X - 2
        cond = lambda X, Y: ((X - 1) ** 2 / 16 + (Y + 2) ** 2 / 25 < 1) & ((Y - par(X)) * (Y - 2) > 0)
        g1 = grafico(cond, (-4, 6), (-8, 4.5), [('elipse', (1, -2, 4, 5), False, ((3.6, 2.6), 'elipse')), ('yfx', par, False, ((-3.9, 3.6), 'y = x² + x − 2')), ('hline', 2, False, ((4.3, 2.3), 'y = 2'))], ancho=250)
        f1 = '<div class="figs">' + g1 + dev_mano('ln: 1 − (x − 1)²/16 − (y + 2)²/25 &gt; 0 → adentro de la elipse (borde punteado)',
                                                   'raíz en el denominador: (y − x² − x + 2)(y − 2) &gt; 0', 'S₁: y &gt; x² + x − 2 ∧ y &gt; 2 &nbsp;(arriba de la parábola y de la recta)',
                                                   'S₂: y &lt; x² + x − 2 ∧ y &lt; 2 &nbsp;(abajo de las dos)', 'la parábola y = (x + 2)(x − 1) corta al eje x en −2 y 1; vértice (−½; −9/4)', '',
                                                   'D = {(x; y) / elipse ∧ (S₁ ∨ S₂)}: dos zonas, arriba entre y = 2 y la elipse, y abajo afuera de la parábola') + '</div>'
        f4 = '<div class="figs">' + grafico(None, (-1, 6.5), (-0.5, 4.5), puntos=[((1, 2), 'P(1; 2)')], flechas=[((1, 2), (5, 3), '∇f = (4; 1)'), ((1, 2), (2.414, 3.414), 'u')], ancho=220) + \
             dev_mano('f = 6·ln √(x² + xy) = 3·ln(x² + xy)', 'f<sub>x</sub> = 3(2x + y)/(x² + xy) → 3·4/3 = 4 · f<sub>y</sub> = 3x/(x² + xy) → 3·1/3 = 1',
                      'a) v = (3; 4) − (1; 2) = (2; 2) → u = (1/√2 ; 1/√2): D<sub>u</sub>f = 4/√2 + 1/√2 = 5/√2',
                      'b) la máxima va por el gradiente: |∇f| = √(16 + 1) = √17') + '</div>'
        f3 = dev_mano('f<sub>x</sub> = y·x<sup>y−1</sup>·ln(x²y) + x<sup>y</sup>·2/x → 1·0 + 2 = 2', 'f<sub>y</sub> = x<sup>y</sup>·ln x·ln(x²y) + x<sup>y</sup>/y → 0 + 1 = 1',
                      'L(x; y) = f(P) + f<sub>x</sub>(P)(x − 1) + f<sub>y</sub>(P)(y − 1) = 2x + y − 3 (el plano tangente en P)')
        filas = [('1', '3', f1), ('3', '2', f3), ('4', '3', f4)]
    else:
        cond = lambda X, Y: ((X - Y ** 2) * (1 - (X - 4) ** 2 - (Y - 2) ** 2) >= 0) & (X + Y > 2) & (np.abs(X + Y - 3) > .03)
        g1 = grafico(cond, (-1.5, 7), (-3, 4.5), [('xfy', lambda Y: Y ** 2, True, ((4.6, 3.7), 'x = y²')), ('elipse', (4, 2, 1, 1), True, ((5.1, 1.0), 'circ.')),
                                                   ('yfx', lambda X: 2 - X, False, ((-1.4, 3.2), 'x + y = 2')), ('yfx', lambda X: 3 - X, False, ((5.4, -2.7), 'x + y = 3'))], ancho=250, paso=0.8)
        f1 = '<div class="figs">' + g1 + dev_mano('raíz: (x − y²)·[1 − (x − 4)² − (y − 2)²] ≥ 0', 'S₁: x ≥ y² ∧ (x − 4)² + (y − 2)² ≤ 1 (adentro de la parábola y del círculo)',
                                                   'S₂: x ≤ y² ∧ (x − 4)² + (y − 2)² ≥ 1 (afuera de los dos)', 'ln: y + x − 2 &gt; 0 (recta punteada) · denominador ≠ 0: x + y ≠ 3 (se saca la recta)',
                                                   'la parábola x = y² pasa por el centro (4; 2) del círculo', '', 'D = {(x; y) / (S₁ ∨ S₂) ∧ x + y &gt; 2 ∧ x + y ≠ 3}') + '</div>'
        f4 = '<div class="figs">' + grafico(None, (-3, 3.8), (-2.5, 4.2), puntos=[((1, 1), 'P(1; 1)')], flechas=[((1, 1), (3, 3.5), '∇f'), ((1, 1), (-1, -1.5), '−∇f (mín)')], ancho=200) + \
             dev_mano('f<sub>x</sub> = √(y/x) + 2x/(x² + y³) → 1 + 1 = 2 · f<sub>y</sub> = √(x/y) + 3y²/(x² + y³) → 1 + 3/2 = 5/2',
                      'a) v = (−1; 3) − (1; 1) = (−2; 2) → u = (−1; 1)/√2: D<sub>u</sub>f = (−2 + 5/2)/√2 = √2/4',
                      'b) la mínima va en sentido contrario al gradiente: −|∇f| = −√(4 + 25/4) = −√41/2') + '</div>'
        f3 = dev_mano('dx = dy = 2 mm = 0,2 cm. El error del área es su diferencial total:', 'dA = A<sub>x</sub>·dx + A<sub>y</sub>·dy = y·dx + x·dy = 20·0,2 + 30·0,2 = 4 + 6 = 10 cm²',
                      '(el área es 600 cm²: el error relativo es 10/600 ≈ 1,7 %)')
        filas = [('1', '3', f1), ('3', '2', f3), ('4', '3', f4)]
    return hoja + desarrollo(f'1º parcial 2023 (otra toma) · Tema {tema}', filas)


def p2024():
    dom = m('z = ' + F(R('{[4 − x<sup>2</sup> − (y − 1)<sup>2</sup>].(y + 2.x<sup>2</sup> − 2)}'), 'ln(x + y + 4)'))
    hoja = ('<div class="hj">' + cab_2k10(2).replace('Curso: 2K10', 'Curso: 2K') +
            ej('1', '2.5', '<mark>Determinar gráfica y analíticamente el dominio</mark> de la siguiente función:', ['<div class="fm">' + dom + '</div>'],
               ['[4 − x² − (y − 1)²]·(y + 2x² − 2) ≥ 0, x + y + 4 &gt; 0 y x + y + 4 ≠ 1' + ATRAS]) +
            ej('2', '2.5', 'Siendo ' + m('F(x; y; z) = ' + F('ln(x<sup>2</sup>+y<sup>3</sup>)', 'x<sup>y</sup>') + ' + z<sup>3</sup> − 10 = 0') + ' y el punto ' + m('P(e; 0; 2)') +
               '. <mark>Encontrar las derivadas parciales</mark> en el punto si ' + m('x = f(y; z)') + '.',
               notas=['F<sub>x</sub> = 2/e · F<sub>y</sub> = −2 · F<sub>z</sub> = 12 → ∂x/∂y = −F<sub>y</sub>/F<sub>x</sub> = e · ∂x/∂z = −F<sub>z</sub>/F<sub>x</sub> = −6e' + ATRAS]) +
            ej('3', '2.5', 'Siendo ' + m('w = f(x; y; z; t) = ' + F('arc tg(x<sup>2</sup>+y<sup>2</sup>−4z)', 't<sup>3</sup>')) + ' si ' + m('{ y = x<sup>m</sup> − 4 ; z = 2.m<sup>4</sup> }'),
               ['a) Aplicando la regla de la cadena <mark>armar las expresiones de todas las derivadas parciales</mark> de la función ' + m('w = f(x; y; z; t)') + '.',
                mano('finales x, m, t: ∂w/∂x = w<sub>x</sub> + w<sub>y</sub>·y<sub>x</sub> · ∂w/∂m = w<sub>y</sub>·y<sub>m</sub> + w<sub>z</sub>·z<sub>m</sub> · ∂w/∂t = w<sub>t</sub>'),
                'b) Calcular la derivada ' + m(F('∂w', '∂x')) + ' en el instante cuando ' + m('m = 1, x = 2') + ' y ' + m('t = 2') + '.', mano('y = −2, z = 2 → ∂w/∂x = ½ + (−½)·1 = 0' + ATRAS)]) +
            ej('4', '2.5', 'Si ' + m('z = f(x; y) = y<sup>2</sup> + x<sup>2</sup>') + ' está condicionada por ' + m('x − y<sup>2</sup> − 4 = 0') + '. <mark>Encontrar los puntos máximos y mínimos condicionados</mark> si los hubiere.',
               notas=['único punto (4; 0), H̄ = −18 &lt; 0 → mínimo condicionado: z = 16 · no hay máximo' + ATRAS]) + '</div>')
    cond = lambda X, Y: ((4 - X ** 2 - (Y - 1) ** 2) * (Y + 2 * X ** 2 - 2) >= 0) & (X + Y + 4 > 0) & (np.abs(X + Y + 3) > .03)
    g1 = grafico(cond, (-4.5, 4.5), (-4.5, 3.8), [('elipse', (0, 1, 2, 2), True, ((1.5, 3.2), 'x² + (y−1)² = 4')), ('yfx', lambda X: 2 - 2 * X ** 2, True, ((1.55, -3.8), 'y = 2 − 2x²')),
                                                  ('yfx', lambda X: -X - 4, False, ((-4.4, 0.9), 'y = −x − 4')), ('yfx', lambda X: -X - 3, False, ((-2.4, -1.4), 'y = −x − 3'))], ancho=250, paso=0.8)
    f1 = '<div class="figs">' + g1 + dev_mano('raíz: [4 − x² − (y − 1)²]·(y + 2x² − 2) ≥ 0', 'S₁: x² + (y − 1)² ≤ 4 ∧ y ≥ 2 − 2x² (adentro del círculo y arriba de la parábola)',
                                               'S₂: x² + (y − 1)² ≥ 4 ∧ y ≤ 2 − 2x² (afuera y abajo)', 'ln: x + y + 4 &gt; 0 → y &gt; −x − 4 (punteada)', 'denominador: ln ≠ 0 → x + y + 4 ≠ 1 → se saca y = −x − 3',
                                               'círculo: centro (0; 1), radio 2 · parábola: vértice (0; 2), corta al eje x en ±1', '', 'D = {(x; y) / (S₁ ∨ S₂) ∧ y &gt; −x − 4 ∧ y ≠ −x − 3}') + '</div>'
    f2 = dev_mano('Chequeo: F(e; 0; 2) = ln(e²)/e⁰ + 8 − 10 = 2 + 8 − 10 = 0 ✓ (P está en la superficie)',
                  'F<sub>x</sub> = [2x/(x² + y³)]·x<sup>−y</sup> − y·ln(x² + y³)·x<sup>−y−1</sup> → 2e/e² − 0 = 2/e',
                  'F<sub>y</sub> = [3y²/(x² + y³)]·x<sup>−y</sup> − ln(x² + y³)·x<sup>−y</sup>·ln x → 0 − 2·1·1 = −2 · F<sub>z</sub> = 3z² = 12',
                  '∂x/∂y = −F<sub>y</sub>/F<sub>x</sub> = 2/(2/e) = e · ∂x/∂z = −F<sub>z</sub>/F<sub>x</sub> = −12/(2/e) = −6e')
    f3 = dev_mano('Árbol: w → x, y, z, t; y → x, m; z → m.', 'w<sub>x</sub> = 2x/[t³(1 + u²)] · w<sub>y</sub> = 2y/[t³(1 + u²)] · w<sub>z</sub> = −4/[t³(1 + u²)] · w<sub>t</sub> = −3·arctg(u)/t⁴, con u = x² + y² − 4z',
                  'y<sub>x</sub> = m·x<sup>m−1</sup> · y<sub>m</sub> = x<sup>m</sup>·ln x · z<sub>m</sub> = 8m³',
                  'b) m = 1, x = 2, t = 2 → y = −2, z = 2, u = 4 + 4 − 8 = 0 → w<sub>x</sub> = 4/8 = ½ · w<sub>y</sub> = −4/8 = −½ · y<sub>x</sub> = 1',
                  '∂w/∂x = ½ + (−½)(1) = 0')
    f4 = dev_mano('L = x² + y² + λ(x − y² − 4)', 'L<sub>x</sub> = 2x + λ = 0 · L<sub>y</sub> = 2y − 2λy = 2y(1 − λ) = 0 · L<sub>λ</sub> = x − y² − 4 = 0',
                  'y = 0 → x = 4, λ = −8 · λ = 1 → x = −½ → y² = −9/2: no hay solución real',
                  'H̄ = | 0 g<sub>x</sub> g<sub>y</sub> ; g<sub>x</sub> L<sub>xx</sub> L<sub>xy</sub> ; g<sub>y</sub> L<sub>xy</sub> L<sub>yy</sub> | = | 0 1 0 ; 1 2 0 ; 0 0 18 | = −18 &lt; 0 → mínimo',
                  'z(4; 0) = 16: es el punto de la parábola x = y² + 4 más cerca del origen.')
    return hoja + desarrollo('1º parcial 2024 · Tema 2', [('1', '2.5', f1), ('2', '2.5', f2), ('3', '2.5', f3), ('4', '2.5', f4)])


# ───────────────────────── 2º parcial ─────────────────────────
def p2_2023():
    fig = grafico(lambda X, Y: ((X >= -1) & (X <= -.5) & (Y >= -4 * X - 3) & (Y <= X ** 2)) | ((X >= -.5) & (X <= 0) & (Y >= -4 * X ** 2) & (Y <= X ** 2)),
                  (-2.1, 0.9), (-1.25, 2.2),
                  [('yfx', lambda X: X ** 2, True, ((0.35, 0.55), 'f: y = x²')), ('yfx', lambda X: -4 * X ** 2, True, ((0.12, -1.15), 'g: y = −4x²')),
                   ('yfx', lambda X: -4 * X - 3, True, ((-1.55, 1.9), 'h: y = −4x − 3'))],
                  puntos=[((-1, 1), '(−1; 1)'), ((-.5, -1), '(−½; −1)')], ancho=230).replace('#bfdbfe', '#cbd5e1').replace(AZUL, '#111').replace('font-family="Mano" font-size="12"', 'font-family="Carlito" font-size="8"')
    hoja = ('<div class="hj"><div class="cab"><div>Nombre:<br>Curso: 2K</div><div>Legajo:</div><div>AÑO 2023<br>Fecha:</div></div>'
            '<div class="tit">ANALISIS MATEMATICO II</div><div class="tit" style="margin-top:-4pt">SEGUNDO PARCIAL</div>' +
            ej('1', None, 'Integrales múltiples.', ['<mark>Calcular el área sombreada</mark>. (2,5 Punto).', '<div style="text-align:center">' + fig + '</div>'],
               ['A = ∫∫<sub>D₁</sub> dy dx + ∫∫<sub>D₂</sub> dy dx = 7/24 + 5/24 = 1/2' + ATRAS]) +
            ej('2', None, 'Integral curvilínea.', ['<mark>Calcular la</mark> ' + m('IC = ∫<sub>C</sub> (3.x + y)dx − y<sup>2</sup>dy') + ' desde el punto ' + m('(0; 2)') + ' hasta el punto ' + m('(2; 0)') +
                                                   ', siendo la trayectoria la recta ' + m('y = −x + 2') + '. (2,5 puntos).'],
               ['y = −x + 2, dy = −dx → IC = ∫₀² (x² − 2x + 6) dx = 8/3 − 4 + 12 = 32/3' + ATRAS]) +
            ej('3', None, '<mark>Determinar la solución general</mark> de la siguiente ecuación diferencial de 1° orden. (2,5 puntos)',
               ['<div class="fm" style="font-size:14pt">' + m('(3.y<sup>2</sup>x + 4.x<sup>3</sup>)dy = (4.y<sup>3</sup> + 8.y.x<sup>2</sup>)dx') + '</div>'],
               ['homogénea de grado 3 → y = v·x → solución: y³ + 4x²y = C·x⁴' + ATRAS]) +
            ej('4', None, 'Hallar la solución general de la siguiente ecuación diferencial de 2° orden no homogénea por el método de los <b>COEFICIENTES INDETERMINADOS</b>. (2,5 puntos)',
               ['<div class="fm" style="font-size:14pt">' + m("y'' + 25.y = 13.x.e<sup>x</sup>") + '</div>'],
               ['y = C₁cos 5x + C₂sen 5x + (x/2 − 1/26)·e<sup>x</sup>' + ATRAS]) +
            '<p style="margin-top:10pt;font-weight:700">TODOS LOS RESULTADOS FINALES DEBEN ESTAR EN TINTA<br><span style="font-weight:400">Cada ejercicio vale 2,5 puntos</span></p></div>')
    f1 = dev_mano('Se parte en dos con la recta x = −½ (donde h y g se cortan):',
                  'D₁: −1 ≤ x ≤ −½, de h (abajo) a f (arriba) → ∫<sub>−1</sub><sup>−½</sup> [x² − (−4x − 3)] dx = [x³/3 + 2x² + 3x]<sub>−1</sub><sup>−½</sup> = −25/24 − (−32/24) = 7/24',
                  'D₂: −½ ≤ x ≤ 0, de g (abajo) a f (arriba) → ∫<sub>−½</sub><sup>0</sup> [x² − (−4x²)] dx = [5x³/3]<sub>−½</sub><sup>0</sup> = 0 − (−5/24) = 5/24',
                  'A = 7/24 + 5/24 = 12/24 = 1/2 u²')
    f2 = dev_mano('Se escribe todo en función de x: y = −x + 2 → dy = −dx; x va de 0 a 2.',
                  'IC = ∫₀² [(3x + (−x + 2)) − (−x + 2)²·(−1)] dx = ∫₀² [(2x + 2) + (x² − 4x + 4)] dx = ∫₀² (x² − 2x + 6) dx',
                  '= [x³/3 − x² + 6x]₀² = 8/3 − 4 + 12 = 32/3')
    f3 = dev_mano("y' = (4y³ + 8x²y)/(3xy² + 4x³): numerador y denominador son de grado 3 → homogénea (no es exacta: M<sub>y</sub> ≠ N<sub>x</sub>)",
                  "y = v·x → y' = v + x·v' → v + x·v' = (4v³ + 8v)/(3v² + 4) → x·v' = (v³ + 4v)/(3v² + 4)",
                  '∫ (3v² + 4)/(v³ + 4v) dv = ∫ dx/x → ln|v³ + 4v| = ln|x| + ln C → v³ + 4v = C·x',
                  '(y/x)³ + 4(y/x) = C·x → y³ + 4x²y = C·x⁴')
    f4 = dev_mano('Homogénea: r² + 25 = 0 → r = ±5i → y<sub>h</sub> = C₁·cos 5x + C₂·sen 5x',
                  'El segundo miembro es (polinomio de grado 1)·eˣ y 1 no es raíz → y<sub>p</sub> = (Ax + B)·eˣ',
                  "y<sub>p</sub>' = (Ax + A + B)eˣ · y<sub>p</sub>'' = (Ax + 2A + B)eˣ → y<sub>p</sub>'' + 25y<sub>p</sub> = (26Ax + 2A + 26B)eˣ = 13x·eˣ",
                  '26A = 13 → A = ½ · 2A + 26B = 0 → B = −1/26', 'y = y<sub>h</sub> + y<sub>p</sub> = C₁·cos 5x + C₂·sen 5x + (x/2 − 1/26)·eˣ')
    return hoja + desarrollo('2º parcial 2023', [('1', '2,5', f1), ('2', '2,5', f2), ('3', '2,5', f3), ('4', '2,5', f4)])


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


def main():
    comprobar()
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        # un PDF por examen (cada tema es un examen)
        for pag, nombre, titulo in ((p2022(), '2022-tema-2', '2022 · Tema 2'), (p2023_a(1), '2023-a-tema-1', '2023 A · Tema 1'), (p2023_a(2), '2023-a-tema-2', '2023 A · Tema 2'),
                                    (p2023_b(1), '2023-b-tema-1', '2023 B · Tema 1'), (p2023_b(2), '2023-b-tema-2', '2023 B · Tema 2'), (p2024(), '2024-tema-2', '2024 · Tema 2')):
            guardar([pag], os.path.join(MAT, 'p1', 'parciales', f'parcial-practico-{nombre}-resuelto.pdf'), f'AM2 · 1º parcial práctico {titulo} (resuelto)', chromium, tmp)
        guardar([p2_2023()], os.path.join(MAT, 'p2', 'parciales', 'parcial-practico-2023-resuelto.pdf'), 'AM2 · 2º parcial práctico 2023 (resuelto)', chromium, tmp)


if __name__ == '__main__':
    main()
