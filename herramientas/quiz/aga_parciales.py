#!/usr/bin/env python3
"""Álgebra y Geometría Analítica (AGA): los parciales de 2023 en papel, resueltos a mano encima.

Cada examen es una página del alto que haga falta: arriba la hoja pasada en limpio (el encabezado y las consignas como las
entregó la cátedra), con lo que entra resuelto a mano en azul debajo de cada ítem y el resaltador en lo que pide la consigna; abajo,
después de la línea punteada, el desarrollo: los pasos largos, las matrices, los gráficos y las respuestas de teoría que no entran.
Los enunciados salen de fotos que tienen el nombre del alumno: no se publican, acá van transcriptos. Las cuentas se comprueban con
sympy al correr el script.

Salida (un PDF por examen):
  material/algebra-y-geometria-analitica/p1/parciales/parcial-practico-2023-resuelto.pdf
  material/algebra-y-geometria-analitica/p1/parciales/parcial-practico-2024-02-tema-1-resuelto.pdf  (02/24, del intensivo)
  material/algebra-y-geometria-analitica/p1/parciales/parcial-teorico-2023-resuelto.pdf
  material/algebra-y-geometria-analitica/p1/parciales/parcial-teorico-tema-1-resuelto.pdf
  material/algebra-y-geometria-analitica/p2/parciales/parcial-teorico-2023-resuelto.pdf
  material/algebra-y-geometria-analitica/p3/parciales/parcial-practico-2023-resuelto.pdf
Desde la raíz: python3 herramientas/quiz/aga_parciales.py [parte del nombre, para armar solo ese]   (necesita Chromium, pymupdf, numpy y sympy)
"""
import os, sys, tempfile
import numpy as np
import sympy as sp

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import am2_parciales as P2          # noqa: E402  (las mismas piezas que los parciales de AM2: hoja, mano, desarrollo, gráficos)
import anotar as A                  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'algebra-y-geometria-analitica')
F, R, m, mano, ej, desarrollo, dev_mano, ATRAS = P2.F, P2.R, P2.m, P2.mano, P2.ej, P2.desarrollo, P2.dev_mano, P2.ATRAS
AZUL = P2.AZUL

CSS = P2.CSS + """
.hj.tms { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 11.8pt; }
.hj.tms .sec { font-weight: 700; text-decoration: underline; margin: 6pt 0 2pt; letter-spacing: .2pt; }
.hj .cons { margin: 1pt 0 2pt 0; }
.hj .ttl { text-align: center; font-weight: 700; margin: 2pt 0 8pt; }
.hj .lin { display: flex; justify-content: space-between; margin: 2pt 0 10pt; font-size: 11pt; }
.hj .lin span { flex: 1; border-bottom: .8pt dotted #555; margin-left: 4pt; }
.hj .ita { font-style: italic; }
.mx { display: inline-grid; vertical-align: middle; margin: 0 2pt; text-indent: 0; white-space: nowrap; border-left: 1.2pt solid currentColor; border-right: 1.2pt solid currentColor; border-radius: 3pt; padding: 0 1pt; line-height: 1.15; }
.mx > span { padding: 0 4pt; text-align: center; font-size: .95em; }
.mx > span.bar { border-left: .9pt solid currentColor; }
.cuadro { border: .8pt solid #333; padding: 3pt 8pt; display: inline-block; font-style: italic; }
.hj .mano.r { margin-left: 30pt; }
"""


def mx(filas, barra=None):
    """matriz entre barras, con spans en grilla (una <table> adentro de un <p> rompe el párrafo); barra = columna de la línea de la ampliada"""
    n = len(filas[0])
    h = f'<span class="mx" style="grid-template-columns:repeat({n},auto)">'
    for f in filas:
        h += ''.join(f'<span{" class=bar" if barra is not None and j == barra else ""}>{x}</span>' for j, x in enumerate(f))
    return h + '</span>'


def comprobar():
    """las cuentas de los dos parciales prácticos"""
    Am, Bm = sp.Matrix([[1, 0], [1, 1]]), sp.Matrix([[1, 2], [0, 1]])
    X = (Am - Bm).inv() * (Am ** 2 - Bm ** 2)
    assert X == 2 * sp.eye(2) and Am * X + Bm ** 2 == Bm * X + Am ** 2
    assert (Bm ** 3 * (2 * X).inv() * 5 * Am).det() == sp.Rational(25, 16)
    S = sp.Matrix([[3, 2, -1, 9], [7, 1, 4, 1], [2, 5, -7, 26]])
    assert S.rref()[0] == sp.Matrix([[1, 0, sp.Rational(9, 11), sp.Rational(-7, 11)], [0, 1, sp.Rational(-19, 11), sp.Rational(60, 11)], [0, 0, 0, 0]])
    a, u, v, w = sp.Matrix([-1, 4]), sp.Matrix([5, -2]), sp.Matrix([3, 0]), sp.Matrix([2, 4])
    k = (v / 2 - 3 * (a - w)).norm()
    assert k == sp.Rational(21, 2) and k * u == sp.Matrix([sp.Rational(105, 2), -21])
    s_, l_ = sp.symbols('s l')
    sol = sp.solve([7 + 3 * s_ - (-10 + 4 * l_), 7 + s_ - (-2 + 3 * l_), 14 + 4 * s_ - (-12 + 7 * l_)], [s_, l_])
    Pt = sp.Matrix([7 + 3 * sol[s_], 7 + sol[s_], 14 + 4 * sol[s_]])
    assert Pt == sp.Matrix([-2, 4, 2])
    n = sp.Matrix([3, 2, 0]).cross(sp.Matrix([1, -1, -1]))
    assert n == sp.Matrix([-2, 3, -5]) and (-n).dot(Pt) + 6 == 0
    assert sp.Rational(11, 7) == abs((sp.Rational(3, 5) + sp.Rational(1, 2)) / (1 - sp.Rational(3, 10)))
    x, y = sp.symbols('x y')
    assert sp.expand(34 * (x + 2 * y - 17) + 7 * (3 * x - 5 * y + 4)) == sp.expand(11 * (5 * x + 3 * y - 50))
    assert sp.expand(4 * x ** 2 + 9 * y ** 2 - 16 * x + 18 * y - 11) == sp.expand(4 * (x - 2) ** 2 + 9 * (y + 1) ** 2 - 36)
    # 1º parcial 02/24, tema 1
    D, B2 = sp.Matrix([[2, 1], [1, 1]]), sp.Matrix([[1, 1], [-1, 0]])
    C = D * B2 * D.inv()
    assert D.det() == 1 and D * B2 == sp.Matrix([[1, 2], [0, 1]]) and C == sp.Matrix([[-1, 3], [-1, 2]]) and (D + C) * B2 == C * (D + B2)
    A3, B3, M3 = sp.Matrix([[2, 2, 1], [0, 1, 1], [1, 0, 1]]), sp.Matrix([[1, 1, 0], [0, 1, 1], [2, 1, 0]]), sp.Matrix([[1, 2, 3], [2, 0, 1], [1, 0, 1]])
    assert (A3.det(), B3.det(), (A3 + B3).det(), M3.det()) == (3, 1, 12, -2)
    assert (2 * A3.T * M3 * B3 * (A3 + B3) * M3.inv()).det() == 288
    H = sp.Matrix([[1, -4, 3, -1], [2, -2, 6, -1]])
    assert H.rref()[0] == sp.Matrix([[1, 0, 3, sp.Rational(-1, 3)], [0, 1, 0, sp.Rational(1, 6)]])
    assert all(H * sp.Matrix(v) == sp.zeros(2, 1) for v in ([-3, 0, 1, 0], [2, -1, 0, 6])) and len(H.nullspace()) == 2
    V = sp.Matrix([[1, 1, 2], [1, 0, 1], [2, 1, 1]])
    x_, y_, z_ = sp.symbols('x y z')
    assert V.det() == 2 and V.inv() * sp.Matrix([x_, y_, z_]) == sp.Matrix([(-x_ + y_ + z_) / 2, (x_ - 3 * y_ + z_) / 2, (x_ + y_ - z_) / 2])
    print('cuentas comprobadas')


# ───────────────────────── gráficos ─────────────────────────
def grilla_vec(vectores, xr=(-6, 5), yr=(-4, 5), e=24, extra=''):
    (x0, x1), (y0, y1) = xr, yr
    X = lambda t: (t - x0) * e + 10; Y = lambda t: (y1 - t) * e + 8
    W, H = (x1 - x0) * e + 20, (y1 - y0) * e + 18
    s = f'<svg viewBox="0 0 {W} {H}" width="{W}" xmlns="http://www.w3.org/2000/svg"><defs><marker id="fv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>'
    s += ''.join(f'<line x1="{X(t)}" y1="{Y(y0)}" x2="{X(t)}" y2="{Y(y1)}" stroke="#d4d4d8" stroke-width=".7"/>' for t in range(x0, x1 + 1))
    s += ''.join(f'<line x1="{X(x0)}" y1="{Y(t)}" x2="{X(x1)}" y2="{Y(t)}" stroke="#d4d4d8" stroke-width=".7"/>' for t in range(y0, y1 + 1))
    s += f'<line x1="{X(x0)}" y1="{Y(0)}" x2="{X(x1)}" y2="{Y(0)}" stroke="#444"/><line x1="{X(0)}" y1="{Y(y0)}" x2="{X(0)}" y2="{Y(y1)}" stroke="#444"/>'
    s += ''.join(f'<text x="{X(t)}" y="{Y(0) + 11}" font-size="8" text-anchor="middle" fill="#444">{t}</text>' for t in range(x0, x1 + 1) if t)
    s += ''.join(f'<text x="{X(0) - 3}" y="{Y(t) + 3}" font-size="8" text-anchor="end" fill="#444">{t}</text>' for t in range(y0, y1 + 1) if t)
    for (a, b), rot, col, (dx, dy) in vectores:
        s += f'<line x1="{X(a[0])}" y1="{Y(a[1])}" x2="{X(b[0])}" y2="{Y(b[1])}" stroke="{col}" stroke-width="1.8" marker-end="url(#fv)"/>'
        s += f'<text x="{(X(a[0]) + X(b[0])) / 2 + dx}" y="{(Y(a[1]) + Y(b[1])) / 2 + dy}" font-size="12" font-family="Mano" fill="{col}">{rot}</text>'
    return s + extra + '</svg>'


def producto_vectorial_svg():
    return ('<svg viewBox="0 0 220 150" width="220" xmlns="http://www.w3.org/2000/svg"><defs><marker id="fp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>'
            '<polygon points="60,120 170,120 200,80 90,80" fill="#dbeafe" stroke="#93c5fd"/>'
            f'<line x1="60" y1="120" x2="170" y2="120" stroke="{AZUL}" stroke-width="2" marker-end="url(#fp)"/><text x="150" y="136" font-family="Mano" font-size="15" fill="{AZUL}">a</text>'
            f'<line x1="60" y1="120" x2="90" y2="80" stroke="{AZUL}" stroke-width="2" marker-end="url(#fp)"/><text x="64" y="94" font-family="Mano" font-size="15" fill="{AZUL}">b</text>'
            f'<line x1="60" y1="120" x2="60" y2="16" stroke="#b91c1c" stroke-width="2.2" marker-end="url(#fp)"/><text x="66" y="24" font-family="Mano" font-size="15" fill="#b91c1c">a × b</text>'
            f'<path d="M78,120 A18,18 0 0,0 71,106" fill="none" stroke="{AZUL}"/><text x="82" y="112" font-family="Mano" font-size="13" fill="{AZUL}">θ</text>'
            f'<text x="118" y="104" font-family="Mano" font-size="13" fill="{AZUL}">área = |a × b|</text></svg>')


def esquema_sel():
    """esquema de clasificación de un SEL no homogéneo (Rouché-Frobenius)"""
    c = AZUL
    return (f'<svg viewBox="0 0 430 130" width="430" xmlns="http://www.w3.org/2000/svg" font-family="Mano" font-size="14" fill="{c}">'
            '<text x="4" y="66">SEL no homogéneo AX = B</text>'
            f'<path d="M150,62 L178,30 M150,62 L178,100" stroke="{c}" fill="none"/>'
            '<text x="182" y="34">r(A) = r(A|B) → compatible</text>'
            f'<path d="M360,30 L382,14 M360,30 L382,48" stroke="{c}" fill="none"/>'
            '<text x="386" y="18">= n</text><text x="386" y="52">&lt; n</text>'
            '<text x="182" y="104">r(A) ≠ r(A|B) → incompatible (sin solución)</text>'
            '<text x="252" y="70" font-size="12">determinado (única) · indeterminado (∞, n − r parámetros)</text></svg>')


# ───────────────────────── 1º parcial práctico 2023 ─────────────────────────
def p1_practico():
    A_ = mx([[1, 0], [1, 1]]); B_ = mx([[1, 2], [0, 1]])
    hoja = ('<div class="hj"><div class="ttl" style="text-decoration:underline">PRIMER PARCIAL ÁLGEBRA Y GEOMETRÍA ANALÍTICA</div>'
            '<div class="lin">NOMBRE Y APELLIDO:<span></span>&nbsp; LEGAJO:<span style="flex:.5"></span></div>' +
            ej('1-', None, 'Considerando las matrices A = ' + A_ + ' y la B = ' + B_ + '. <b>(4P)</b>',
               ['Determina: a) <mark>Si existe, la matriz X</mark> que verifica <b>A·X + B² = B·X + A²</b>',
                mano('(A − B)·X = A² − B², det(A − B) = 2 ≠ 0 → existe: X = (A − B)⁻¹(A² − B²) = ' + mx([[2, 0], [0, 2]]) + ' = 2·I'),
                'b) <mark>Calcule el determinante</mark> utilizando propiedades vistas en clase de: <b>Det (B³·(2X)⁻¹·5A)</b>',
                mano('= |B|³ · 1/|2X| · 5²|A| = 1 · 1/16 · 25 = <b>25/16</b>')]) +
            ej('2-', None, '<mark>Resolver</mark> el siguiente sistema de ecuaciones lineales. Resolver, <u>clasificarlo</u>, <u>escribir la solución general y como combinación lineal</u>. En caso de que sea necesario parametrice y dé una solución particular donde el/los parámetro/s sea/n igual/es a −1. <b>(3P)</b>',
               ['<div style="margin:4pt 0 0 12pt">{ 3x + 2y − z = 9<br>&nbsp;&nbsp;7x + y + 4z = 1<br>&nbsp;&nbsp;2x + 5y − 7z = 26</div>',
                mano('r(A) = r(A|B) = 2 &lt; 3 → <b>compatible indeterminado</b>' + ATRAS),
                mano('(x; y; z) = (−7/11; 60/11; 0) + t·(−9/11; 19/11; 1) · con t = −1: (2/11; 41/11; −1)')]) +
            ej('3-', None, 'A partir de los vectores libres representados en el gráfico, se pide <mark>resolver</mark> lo siguiente: <b>(3P)</b>',
               ['<div class="fm">' + m('| ½ v̄ − 3(ā − w̄) | . ū =') + '</div>',
                '<div style="text-align:center">' + grilla_vec([(((-3, 0), (-4, 4)), 'a', '#444', (-12, 0)), (((-5, 2), (0, 0)), 'u', '#444', (0, -6)),
                                                                 (((0, 2), (3, 2)), 'v', '#444', (0, -5)), (((2, -3), (4, 1)), 'w', '#444', (6, 4))], e=20) + '</div>',
                mano('a = (−1; 4), u = (5; −2), v = (3; 0), w = (2; 4) → |½v − 3(a − w)| = |(21/2; 0)| = 21/2 → <b>(105/2; −21)</b>' + ATRAS)]) + '</div>')
    dev = desarrollo('1º parcial práctico · 2023', [
        ('1a', '4P', dev_mano('A·X − B·X = A² − B² → (A − B)·X = A² − B² (X sale por la derecha: no se puede "pasar dividiendo")',
                              'A − B = ' + mx([[0, -2], [1, 0]]) + ' &nbsp; det = 0·0 − (−2)·1 = 2 ≠ 0 → es inversible: (A − B)⁻¹ = ½' + mx([[0, 2], [-1, 0]]) + ' = ' + mx([[0, 1], ['−½', 0]]),
                              'A² = ' + mx([[1, 0], [2, 1]]) + ' &nbsp; B² = ' + mx([[1, 4], [0, 1]]) + ' &nbsp; A² − B² = ' + mx([[0, -4], [2, 0]]),
                              'X = ' + mx([[0, 1], ['−½', 0]]) + '·' + mx([[0, -4], [2, 0]]) + ' = ' + mx([[2, 0], [0, 2]]),
                              'Verifico: A·X + B² = 2A + B² = ' + mx([[3, 4], [2, 3]]) + ' = 2B + A² = B·X + A² ✓')),
        ('1b', '', dev_mano('Propiedades: |M·N| = |M|·|N| · |M⁻¹| = 1/|M| · |kM| = kⁿ|M| (n = 2)',
                            '|A| = 1 (triangular) · |B| = 1 (triangular) · |X| = 4 → |2X| = 2²·4 = 16',
                            '|B³·(2X)⁻¹·5A| = |B|³ · 1/|2X| · 5²·|A| = 1³ · 1/16 · 25 · 1 = 25/16')),
        ('2', '3P', dev_mano('Matriz ampliada y operaciones de fila (Gauss-Jordan):') +
         '<div class="mano">' + mx([[3, 2, -1, 9], [7, 1, 4, 1], [2, 5, -7, 26]], barra=3) + ' F₁ − F₃ → ' + mx([[1, -3, 6, -17], [7, 1, 4, 1], [2, 5, -7, 26]], barra=3) +
         ' F₂ − 7F₁, F₃ − 2F₁ → ' + mx([[1, -3, 6, -17], [0, 22, -38, 120], [0, 11, -19, 60]], barra=3) + '</div>' +
         '<div class="mano">F₂ − 2F₃ → ' + mx([[1, -3, 6, -17], [0, 0, 0, 0], [0, 11, -19, 60]], barra=3) + ' → reducida: ' + mx([[1, 0, '9/11', '−7/11'], [0, 1, '−19/11', '60/11'], [0, 0, 0, 0]], barra=3) + '</div>' +
         dev_mano('Rouché-Frobenius: r(A) = r(A|B) = 2 &lt; n = 3 → sistema compatible indeterminado (una incógnita libre: z = t)',
                  'x = −7/11 − 9t/11 · y = 60/11 + 19t/11 · z = t',
                  'Como combinación lineal: (x; y; z) = (−7/11; 60/11; 0) + t·(−9/11; 19/11; 1), t ∈ R',
                  'Particular con t = −1: (2/11; 41/11; −1). Verifico en la 1.ª: 6/11 + 82/11 + 1 = 9 ✓')),
        ('3', '3P', dev_mano('Leo cada vector como extremo − origen: a = (−4; 4) − (−3; 0) = (−1; 4) · u = (0; 0) − (−5; 2) = (5; −2)',
                             'v = (3; 2) − (0; 2) = (3; 0) · w = (4; 1) − (2; −3) = (2; 4)',
                             '½v = (3/2; 0) · a − w = (−3; 0) → 3(a − w) = (−9; 0) · ½v − 3(a − w) = (3/2 + 9; 0) = (21/2; 0)',
                             'su módulo: √((21/2)² + 0²) = 21/2 → (21/2)·u = (21/2)·(5; −2) = (105/2; −21) = (52,5; −21)')),
    ])
    return hoja + dev


# ───────────────────────── 1º parcial práctico 02/24, tema 1 (intensivo) ─────────────────────────
def p1_practico_2024():
    D_, B_, Mc = mx([[2, 1], [1, 1]]), mx([[1, 1], ['−1', 0]]), mx([[2, 1], [1, 2]])
    A3, B3, M3 = mx([[2, 2, 1], [0, 1, 1], [1, 0, 1]]), mx([[1, 1, 0], [0, 1, 1], [2, 1, 0]]), mx([[1, 2, 3], [2, 0, 1], [1, 0, 1]])
    con = lambda n, t: f'<p class="cons"><b>{n})</b> {t}</p>'
    hoja = ('<div class="hj tms"><div class="ttl" style="font-weight:400;font-size:12.5pt">1° Parcial de ALGEBRA Y GEOMETRIA ANALITICA 02/24</div>'
            '<div style="display:grid;grid-template-columns:1.25fr 1fr;row-gap:2pt;margin-bottom:10pt"><span>Apellido y nombres:</span><span>Legajo:</span>'
            '<span>Curso:</span><span>TEMA N°1</span></div>' +
            con(1, 'En la siguiente ecuación matricial: (D+C). B = C(D+B). Hallar:') +
            '<div class="it" style="margin-left:22pt">a) &nbsp; <mark>La matriz C</mark>, mediante la aplicación de propiedades con matrices.</div>' +
            f'<div style="display:flex;gap:46pt;margin:6pt 0 4pt 12pt"><span>D = {D_}</span> <span>B = {B_}</span> <span>M = {Mc}</span></div>' +
            mano('D·B + C·B = C·D + C·B → D·B = C·D → C = D·B·D⁻¹ = ' + mx([['−1', 3], ['−1', 2]]) + ATRAS) +
            con(2, '<mark>Calcular det</mark> (2A<sup>T</sup>.M. B. (A+B).M<sup>-1</sup>) mediante la aplicación de propiedades del determinante.') +
            f'<div style="display:flex;gap:40pt;margin:6pt 0 4pt 12pt"><span>A = {A3}</span> <span>B = {B3}</span> <span>M = {M3}</span></div>' +
            mano('= 2³·|A|·|M|·|B|·|A + B|·1/|M| = 8 · 3 · 1 · 12 = <b>288</b>' + ATRAS) +
            con(3, 'Determine <mark>la dimensión del espacio de soluciones</mark> del siguiente sistema de ecuaciones lineales y <mark>halle una base</mark> para dicho espacio: Aplicar Gauss-Jordan.') +
            '<div style="margin:2pt 0 4pt 18pt">x −4y + 3z − w = 0<br>2x − 2y +6z − w = 0</div>' +
            mano('x = −3z + w/3 · y = −w/6 → base {(−3; 0; 1; 0), (2; −1; 0; 6)} · <b>dim = 2</b>' + ATRAS) +
            con(4, 'Determine si los siguientes vectores v<sub>1</sub> = (1; 1; 2), v<sub>2</sub> = (1; 0; 1) y v<sub>3</sub> = (2; 1; 1) que pertenecen a R<sup>3</sup>, <mark>generan o no a R<sup>3</sup></mark>. Planteamiento completo.') +
            mano('k₁v₁ + k₂v₂ + k₃v₃ = (x; y; z) · det = 2 ≠ 0 → solución única para todo (x; y; z): <b>sí generan R³</b>' + ATRAS) + '</div>')
    dev = desarrollo('1º parcial práctico · 02/24 · tema 1', [
        ('1a', '', dev_mano('(D + C)·B = C·(D + B) → D·B + C·B = C·D + C·B (distributiva, sin cambiar el orden de los factores)',
                            'C·B está en los dos miembros y se cancela: D·B = C·D → multiplico por D⁻¹ a la derecha: C = D·B·D⁻¹',
                            '|D| = 2 − 1 = 1 ≠ 0 → D⁻¹ = ' + mx([[1, '−1'], ['−1', 2]]) + ' &nbsp; D·B = ' + D_ + '·' + B_ + ' = ' + mx([[1, 2], [0, 1]]),
                            'C = ' + mx([[1, 2], [0, 1]]) + '·' + mx([[1, '−1'], ['−1', 2]]) + ' = ' + mx([['−1', 3], ['−1', 2]]),
                            'Verifico: (D + C)·B = ' + mx([[1, 4], [0, 3]]) + '·B = ' + mx([['−3', 1], ['−3', 0]]) + ' &nbsp; C·(D + B) = ' + mx([['−1', 3], ['−1', 2]]) + '·' + mx([[3, 2], [0, 1]]) + ' = ' + mx([['−3', 1], ['−3', 0]]) + ' ✓')),
        ('2', '', dev_mano('Propiedades: |k·M| = kⁿ·|M| (n = 3) · |Aᵀ| = |A| · |M·N| = |M|·|N| · |M⁻¹| = 1/|M|',
                           '|2Aᵀ·M·B·(A + B)·M⁻¹| = 2³·|A|·|M|·|B|·|A + B|·1/|M| = 8·|A|·|B|·|A + B| (|M| = −2 ≠ 0 se simplifica)',
                           '|A| = 2·(1 − 0) − 2·(0 − 1) + 1·(0 − 1) = 2 + 2 − 1 = 3 (por la 1.ª fila)',
                           '|B| = 1·(0 − 1) − 1·(0 − 2) + 0 = 1',
                           'A + B = ' + mx([[3, 3, 1], [0, 2, 2], [3, 1, 1]]) + ' → |A + B| = 3·(2 − 2) − 3·(0 − 6) + 1·(0 − 6) = 12',
                           'det = 8 · 3 · 1 · 12 = 288')),
        ('3', '', dev_mano('Es homogéneo: la columna de ceros no cambia, trabajo con los coeficientes.') +
         '<div class="mano">' + mx([[1, '−4', 3, '−1'], [2, '−2', 6, '−1']]) + ' F₂ − 2F₁ → ' + mx([[1, '−4', 3, '−1'], [0, 6, 0, 1]]) +
         ' ⅙F₂ → ' + mx([[1, '−4', 3, '−1'], [0, 1, 0, '1/6']]) + ' F₁ + 4F₂ → ' + mx([[1, 0, 3, '−1/3'], [0, 1, 0, '1/6']]) + '</div>' +
         dev_mano('r = 2 y n = 4 incógnitas → dim = n − r = 2 (libres: z y w)',
                  'x = −3z + w/3 · y = −w/6 → (x; y; z; w) = z·(−3; 0; 1; 0) + w·(1/3; −1/6; 0; 1)',
                  'Base: {(−3; 0; 1; 0), (2; −1; 0; 6)} (el segundo, por 6 para sacar las fracciones) · dim S = 2',
                  'Verifico (2; −1; 0; 6): 2 + 4 + 0 − 6 = 0 ✓ · 4 + 2 + 0 − 6 = 0 ✓')),
        ('4', '', dev_mano('Generan R³ si todo (x; y; z) es combinación lineal de ellos: k₁(1; 1; 2) + k₂(1; 0; 1) + k₃(2; 1; 1) = (x; y; z)') +
         '<div class="mano" style="margin-left:14pt">{ k₁ + k₂ + 2k₃ = x<br>&nbsp;&nbsp;k₁ + k₃ = y<br>&nbsp;&nbsp;2k₁ + k₂ + k₃ = z</div>' +
         dev_mano('|coeficientes| = ' + mx([[1, 1, 2], [1, 0, 1], [2, 1, 1]]) + ' = 1·(0 − 1) − 1·(1 − 2) + 2·(1 − 0) = 2 ≠ 0 → compatible determinado para cualquier (x; y; z)',
                  'k₃ = (x + y − z)/2 · k₁ = (−x + y + z)/2 · k₂ = (x − 3y + z)/2',
                  'Sí generan R³, y como son 3 vectores LI, forman una base de R³. Verifico con (1; 1; 2) = v₁: k₁ = 1, k₂ = 0, k₃ = 0 ✓')),
    ])
    return hoja + dev


# ───────────────────────── 1º parcial teórico 2023 ─────────────────────────
def p1_teorico():
    hoja = ('<div class="hj tms"><div class="ttl" style="text-decoration:underline">PARCIAL N°1 &nbsp;TEORICO - ALGEBRA y GEOMETRIA ANALITICA</div>'
            '<div class="sec">VECTORES:</div>'
            '<div class="cons">A- <mark>Concepto, componentes, aplicaciones.</mark></div>' +
            mano('segmento orientado (módulo, dirección y sentido); componentes = proyecciones sobre los ejes; fuerzas, velocidades, desplazamientos') +
            '<div class="cons">B- <mark>Expresión cartesiana</mark> de un vector en R² y R³, <mark>grafique y encuentre su módulo</mark>.</div>' +
            mano('a = a₁ī + a₂j̄ → |a| = √(a₁² + a₂²) · a = a₁ī + a₂j̄ + a₃k̄ → |a| = √(a₁² + a₂² + a₃²)' + ATRAS) +
            '<div class="cons">C- <mark>Explique los conceptos de combinación lineal</mark> de vectores, <mark>dependencia e independencia lineal</mark>. Ejemplifique.</div>' +
            mano('c.l.: α₁v₁ + … + αₙvₙ · L.D. si se anula con algún αᵢ ≠ 0; L.I. si solo con todos αᵢ = 0' + ATRAS) +
            '<div class="sec">MATRICES:</div>'
            '<div class="cons">A- <mark>Concepto. Aplicaciones. Conceptos de dimensión, rango y traza</mark> de una matriz.</div>' +
            mano('arreglo de m×n números · dimensión m×n · rango = n.º de filas no nulas de la reducida · traza = suma de la diagonal (cuadrada)') +
            '<div class="cons">B- <mark>Matriz transpuesta: concepto y propiedades</mark></div>' +
            mano('Aᵗ: filas ↔ columnas · (Aᵗ)ᵗ = A · (A + B)ᵗ = Aᵗ + Bᵗ · (kA)ᵗ = kAᵗ · (AB)ᵗ = BᵗAᵗ') +
            '<div class="cons">C- <mark>MRF: condiciones, obtención.</mark></div>' +
            mano('1 conductor en cada fila no nula, ceros en su columna, escalonada, filas nulas abajo · se obtiene con operaciones de fila' + ATRAS) +
            '<div class="sec">DETERMINANTES:</div>'
            '<div class="cons">A- <mark>Concepto, propiedades, aplicaciones.</mark></div>' +
            mano('número asociado a una matriz cuadrada · |Aᵗ| = |A|, permutar filas cambia el signo, fila nula → 0… · inversibilidad, Cramer, áreas' + ATRAS) +
            '<div class="cons">B- Matriz inversa de una matriz conociendo su determinante: atendiendo al siguiente cuadro <mark>explique el significado de sus factores</mark>.</div>'
            '<div style="display:flex;gap:16pt;align-items:center;margin:4pt 0 2pt 20pt"><span class="m">A⁻¹ = ' + F('[adj(A)]ᵗ', '|A|') + '</span><span>pasos</span>'
            '<span class="cuadro">1 Calculamos |A|<br>2 Calculamos la matriz adjunta adj(A)<br>3 Trasponemos la adjunta [adj(A)]ᵗ<br>4 Aplicamos la fórmula A⁻¹ = ' + F('[adj(A)]ᵗ', '|A|') + '</span></div>' +
            mano('|A| ≠ 0 (si no, no hay inversa) · adj(A): cada elemento por su cofactor (−1)ⁱ⁺ʲ·Mᵢⱼ · trasponer y dividir por |A|') +
            '<div class="sec">S.E.L.:</div>'
            '<div class="cons">A- <mark>Concepto, condición para su resolución, expresión matricial.</mark></div>' +
            mano('m ecuaciones lineales con n incógnitas · tiene solución si r(A) = r(A|B) (Rouché-Frobenius) · A·X = B') +
            '<div class="cons">B- <mark>Concepto y análisis de S.E.L. no homogéneos</mark> (a través de esquemas)</div>' +
            mano('algún término independiente ≠ 0 · compatible determinado, indeterminado o incompatible' + ATRAS) + '</div>')
    v_r2 = P2.grafico(None, (-0.5, 4.5), (-0.5, 3.5), [], puntos=[((4, 3), 'P(a₁; a₂)')], flechas=[((0, 0), (4, 3), 'a'), ((0, 0), (4, 0), 'a₁ī'), ((4, 0), (4, 3), 'a₂j̄')], ancho=200)
    dev = desarrollo('1º parcial teórico · 2023', [
        ('VB', '', '<div class="figs">' + v_r2 + dev_mano('En R²: a = a₁ī + a₂j̄, con a₁ y a₂ las proyecciones sobre los ejes.',
                                                        'Por Pitágoras: |a| = √(a₁² + a₂²). Ej.: a = 4ī + 3j̄ → |a| = 5.',
                                                        'En R³ se suma la tercera componente: a = a₁ī + a₂j̄ + a₃k̄,',
                                                        '|a| = √(a₁² + a₂² + a₃²) (diagonal del prisma de lados a₁, a₂, a₃).') + '</div>'),
        ('VC', '', dev_mano('Combinación lineal de v₁, …, vₙ: w = α₁v₁ + α₂v₂ + … + αₙvₙ (αᵢ escalares).',
                            'Se plantea α₁v₁ + … + αₙvₙ = 0̄. Si la única solución es α₁ = … = αₙ = 0 → linealmente independientes;',
                            'si hay otra (algún αᵢ ≠ 0), uno es combinación de los demás → linealmente dependientes.',
                            'Ej.: (1; 2) y (2; 4): 2·(1; 2) − 1·(2; 4) = 0̄ → L.D. (son paralelos). (1; 0) y (0; 1): solo α = β = 0 → L.I.')),
        ('MC', '', dev_mano('Matriz reducida por filas: 1) las filas nulas van abajo; 2) el primer elemento no nulo de cada fila (conductor) es 1;',
                            '3) cada conductor está más a la derecha que el de la fila de arriba (escalonada); 4) en la columna de un conductor, los demás son 0.',
                            'Se obtiene con operaciones elementales de fila: permutar filas, multiplicar una fila por k ≠ 0, sumarle a una fila k veces otra.')),
        ('DA', '', dev_mano('Determinante: número real asociado a una matriz cuadrada (|A| o det A). 2×2: ad − bc; 3×3: Sarrus o cofactores.',
                            'Propiedades: |Aᵗ| = |A| · permutar dos filas cambia el signo · fila nula o dos filas proporcionales → |A| = 0 ·',
                            'multiplicar una fila por λ multiplica |A| por λ · sumar a una fila un múltiplo de otra no lo cambia · |AB| = |A||B|.',
                            'Aplicaciones: saber si A es inversible (|A| ≠ 0), calcular A⁻¹ por adjunta, resolver sistemas por Cramer, áreas y volúmenes.')),
        ('SB', '', esquema_sel() + dev_mano('No homogéneo: A·X = B con B ≠ 0 (algún término independiente distinto de cero). Se comparan los rangos de la principal y de la ampliada.')),
    ])
    return hoja + dev


# ───────────────────────── 1º parcial teórico · Tema 1 (24/05) ─────────────────────────
def p1_teorico_t1():
    rf = lambda filas: mx(filas, barra=3)
    hoja = ('<div class="hj"><div style="display:flex;justify-content:space-between;font-weight:700"><span>APELLIDO Y NOMBRES:</span><span>24/05</span></div>'
            '<div style="display:flex;justify-content:space-between;font-weight:700;margin-bottom:2pt"><span>Legajo:</span><span>Curso</span></div>'
            '<div class="ttl ita">Algebra y Geometría Analítica &nbsp;- &nbsp;Primer Examen Parcial Teórico &nbsp;- &nbsp;Temas 1</div>'
            '<div class="ita">'
            '<p><b>1) &nbsp;Vectores</b></p><div class="it">a) <mark>Producto vectorial. Producto Cruz. Producto Externo</mark><br>Grafica, define y explica. Enuncia la condición de paralelismo. Propiedades. Deducción de la expresión cartesiana en R³. ¿Qué nos permite determinar el producto vectorial?</div>' +
            mano('a × b: vector ⊥ a a y b, |a × b| = |a||b| sen θ, sentido por la regla de la mano derecha · paralelos ⇔ a × b = 0̄ · da el área del paralelogramo' + ATRAS) +
            '<p><b>2) &nbsp;Matrices</b></p><div class="it">a) <mark>¿Qué es una matriz?</mark> Ejemplifica con una matriz genérica y describe</div>' +
            mano('arreglo rectangular de m×n números aᵢⱼ (fila i, columna j) · A = [aᵢⱼ]ₘₓₙ' + ATRAS) +
            '<div class="it">b) <mark>Enuncia las condiciones para el producto de matrices</mark> y ejemplifica. Propiedades</div>' +
            mano('Aₘₓₚ · Bₚₓₙ: columnas de A = filas de B → Cₘₓₙ, cᵢⱼ = fila i · columna j · asociativa, distributiva, NO conmutativa') +
            '<p><b>3) &nbsp;Determinantes</b></p><div class="it">a) <mark>¿A qué llamamos determinante de una matriz?</mark></div>' +
            mano('número real asociado a una matriz cuadrada, |A|') +
            '<div class="it">b) <mark>¿Cómo se obtiene?</mark> Utiliza una matriz genérica de tercer orden para ejemplificar</div>' +
            mano('Sarrus o desarrollo por cofactores de una fila' + ATRAS) +
            '<div class="it">c) <mark>¿Cuándo una matriz cuadrada es regular y qué significa? ¿Y singular?</mark></div>' +
            mano('regular: |A| ≠ 0, tiene inversa · singular: |A| = 0, no tiene inversa') +
            '<div class="it">d) <mark>¿Qué métodos conoces</mark> para determinar el determinante de una matriz y cuándo se aplican?</div>' +
            mano('Sarrus (solo 3×3) · cofactores (cualquier orden; conviene la fila con más ceros) · triangulación (orden grande)') +
            '<p><b>4) &nbsp;Sistemas de Ecuaciones</b></p><div class="it">a) <mark>¿A qué denominamos sistema de ecuaciones lineales?</mark></div>' +
            mano('conjunto de m ecuaciones de primer grado con n incógnitas: A·X = B') +
            '<div class="it">b) <mark>¿Cuándo un sistema de ecuaciones lineales se clasifica como homogéneo y como no homogéneo?</mark></div>' +
            mano('homogéneo: todos los términos independientes son 0 · no homogéneo: alguno ≠ 0') +
            '<div class="it">c) <mark>¿Qué métodos conoces</mark> para resolver sistemas de ecuaciones?</div>' +
            mano('Gauss, Gauss-Jordan, matriz inversa (X = A⁻¹B) y Cramer (cuadrados con |A| ≠ 0)') +
            '<div class="it">d) Dadas las siguientes matrices reducidas por filas, <mark>clasifica según sus soluciones</mark> considerando el teorema de Rouché Frobenius.</div>'
            '<div style="display:flex;justify-content:space-around;margin:4pt 0">'
            '<div>1) ' + rf([[1, 0, 0, -1], [0, 1, 0, 4], [0, 0, 1, 3]]) + mano('r = r′ = 3 = n → <b>SCD</b>: (−1; 4; 3)') + '</div>'
            '<div>2) ' + rf([[1, 0, 4, 1], [0, 1, 5, 2], [0, 0, 0, 0]]) + mano('r = r′ = 2 &lt; 3 → <b>SCI</b> (∞ soluciones)') + '</div>'
            '<div>3) ' + rf([[1, 0, 1, 9], [0, 1, 2, 3], [0, 0, 0, -2]]) + mano('r = 2 ≠ r′ = 3 → <b>incompatible</b>') + '</div></div>'
            '<div style="font-size:9.5pt;margin-top:6pt"><b>Consideraciones:</b> ✓ Lee atentamente los enunciados. ✓ Ten en cuenta la prolijidad en el desarrollo de cada uno de los puntos solicitados. ✓ No se permite el uso de calculadoras, ni medios de comunicación.</div></div></div>')
    dev = desarrollo('1º parcial teórico · Tema 1', [
        ('1a', '', '<div class="figs">' + producto_vectorial_svg() + dev_mano('Definición: a × b es el vector perpendicular al plano de a y b, de módulo',
                                                                             '|a × b| = |a|·|b|·sen θ y sentido dado por la regla de la mano derecha (o del tirabuzón).',
                                                                             'Paralelismo: a ∥ b ⇔ a × b = 0̄ (sen θ = 0).',
                                                                             'Propiedades: a × b = −(b × a) · a × (b + c) = a × b + a × c · (ka) × b = k(a × b) · a × a = 0̄.') + '</div>' +
         dev_mano('Expresión cartesiana: con ī × j̄ = k̄, j̄ × k̄ = ī, k̄ × ī = j̄ e ī × ī = j̄ × j̄ = k̄ × k̄ = 0̄, distribuyendo queda el determinante',
                  'a × b = | ī  j̄  k̄ ; a₁  a₂  a₃ ; b₁  b₂  b₃ | = (a₂b₃ − a₃b₂) ī − (a₁b₃ − a₃b₁) j̄ + (a₁b₂ − a₂b₁) k̄',
                  'Permite: hallar un vector perpendicular a dos dados (la normal de un plano), el área del paralelogramo |a × b| y del triángulo ½|a × b|,',
                  'y decidir si dos vectores son paralelos.')),
        ('2a', '', dev_mano('A = [aᵢⱼ]ₘₓₙ = ' + mx([['a₁₁', 'a₁₂', '…', 'a₁ₙ'], ['a₂₁', 'a₂₂', '…', 'a₂ₙ'], ['⋮', '⋮', '', '⋮'], ['aₘ₁', 'aₘ₂', '…', 'aₘₙ']]) + ' : m filas, n columnas;',
                            'aᵢⱼ está en la fila i y la columna j. Si m = n es cuadrada (diagonal principal a₁₁ … aₙₙ).')),
        ('2b', '', dev_mano('Ej.: ' + mx([[1, 2], [0, 1]]) + '·' + mx([[3], [4]]) + ' = ' + mx([[11], [4]]) + ' (2×2 por 2×1 da 2×1). En cambio 2×1 por 2×2 no se puede.',
                            'Propiedades: (AB)C = A(BC) · A(B + C) = AB + AC · I·A = A·I = A · en general AB ≠ BA.')),
        ('3b', '', dev_mano('A = ' + mx([['a₁₁', 'a₁₂', 'a₁₃'], ['a₂₁', 'a₂₂', 'a₂₃'], ['a₃₁', 'a₃₂', 'a₃₃']]) + ' Sarrus: |A| = a₁₁a₂₂a₃₃ + a₁₂a₂₃a₃₁ + a₁₃a₂₁a₃₂ − a₁₃a₂₂a₃₁ − a₁₁a₂₃a₃₂ − a₁₂a₂₁a₃₃',
                            'Por cofactores (fila 1): |A| = a₁₁·C₁₁ + a₁₂·C₁₂ + a₁₃·C₁₃, con Cᵢⱼ = (−1)ⁱ⁺ʲ·Mᵢⱼ (Mᵢⱼ: el menor sin la fila i y la columna j).')),
    ])
    return hoja + dev


# ───────────────────────── 2º parcial teórico 2023 ─────────────────────────
def p2_teorico():
    hoja = ('<div class="hj tms"><div style="font-weight:700;font-size:10.5pt">NOMBRE, COMISION, FECHA:</div>'
            '<div class="ttl" style="text-decoration:underline">PARCIAL N°2 &nbsp;TEORICO - ALGEBRA y GEOMETRIA ANALITICA</div>'
            '<div class="sec">Ⓐ ESP. VECTORIALES:</div>'
            '<div class="cons">1. <mark>Definición. Cite 2 axiomas</mark> para cada una de las operaciones mencionadas.</div>' +
            mano('conjunto V con suma y producto por escalar que cumple 10 axiomas · suma: u + v = v + u, ∃ 0̄ · escalar: k(u + v) = ku + kv, 1·u = u') +
            '<div class="cons">2. Sea Rⁿ un E.V., <mark>de los conceptos de conjunto generador y base canónica</mark>. Indique qué sucede si estamos en r &lt; n ó r &gt; n.</div>' +
            mano('S genera Rⁿ si todo v es c.l. de S · canónica: e₁ = (1, 0, …, 0), …, eₙ · r &lt; n: no genera · r &gt; n: genera pero es L.D.' + ATRAS) +
            '<div class="sec">Ⓑ TRANSFORMACIONES LINEALES:</div>'
            '<div class="cons">3. <mark>Concepto, enuncie y explique el teorema de la dimensión.</mark></div>' +
            mano('T: V → W con T(u + v) = T(u) + T(v) y T(ku) = kT(u) · dim V = dim N(T) + dim Im(T) (nulidad + rango)' + ATRAS) +
            '<div class="cons">4. Considerando una transformación matricial de Rⁿ hacia Rᵐ, <mark>explique la expresión T(x) = A.x</mark></div>' +
            mano('A de m×n (columnas = T(e₁), …, T(eₙ)) por x de n×1 da un vector de m×1, que está en Rᵐ') +
            '<div class="cons">5. <mark>De el concepto de matrices semejantes.</mark></div>' +
            mano('B = P⁻¹·A·P con P inversible: representan el mismo operador en bases distintas') +
            '<div class="sec">Ⓒ VALORES Y VECTORES PROPIOS:</div>'
            '<div class="cons">6. <mark>Conceptos, expresión gral y matricial.</mark></div>' +
            mano('A·v = λ·v, v ≠ 0̄ (v vector propio, λ valor propio) · (A − λI)·v = 0̄ · det(A − λI) = 0' + ATRAS) +
            '<div class="sec">Ⓓ OPERACIONES CON VECTORES:</div>'
            '<div class="cons">7. <mark>Producto mixto: concepto, aplicación, expresión obtenida desde el determinante</mark> de una matriz.</div>' +
            mano('a·(b × c) = escalar · |…| = volumen del paralelepípedo · = 0 ⇔ coplanares · = det de las 3 filas' + ATRAS) + '</div>')
    dev = desarrollo('2º parcial teórico · 2023', [
        ('1', '', dev_mano('Espacio vectorial: un conjunto V no vacío con una suma (u + v ∈ V) y un producto por escalar (ku ∈ V) que cumplen, para todo u, v, w ∈ V y k, l ∈ R:',
                           'suma: cerrada · conmutativa u + v = v + u · asociativa · existe el neutro 0̄ (u + 0̄ = u) · existe el opuesto (u + (−u) = 0̄);',
                           'producto: cerrado · k(u + v) = ku + kv · (k + l)u = ku + lu · k(lu) = (kl)u · 1·u = u.')),
        ('2', '', dev_mano('Conjunto generador: S = {v₁, …, vᵣ} genera Rⁿ si todo vector de Rⁿ se escribe como combinación lineal de ellos.',
                           'Base: un generador linealmente independiente. Base canónica: las filas de la identidad, e₁ = (1, 0, …, 0), …, eₙ = (0, …, 0, 1);',
                           'cada v = (v₁, …, vₙ) se escribe v = v₁e₁ + … + vₙeₙ. Toda base de Rⁿ tiene n vectores.',
                           'Con r vectores: si r &lt; n no alcanzan para generar Rⁿ (generan un subespacio de dimensión ≤ r); si r &gt; n son L.D. (sobran: no son base).')),
        ('3', '', dev_mano('Núcleo N(T) = {v ∈ V / T(v) = 0̄}; su dimensión es la nulidad. Imagen Im(T) = {T(v)}; su dimensión es el rango.',
                           'Teorema de la dimensión: dim N(T) + dim Im(T) = dim V. Ej.: T: R³ → R³ con rango 2 tiene nulidad 1 (una recta va al 0̄).')),
        ('6', '', dev_mano('A·v = λv: al aplicar A, v no cambia de dirección (se estira o se achica λ veces). λ: valor propio; v ≠ 0̄: vector propio.',
                           'Matricial: (A − λI)·v = 0̄ es un sistema homogéneo; tiene solución no trivial si det(A − λI) = 0 (ecuación característica).',
                           'Con cada λ se resuelve el sistema y salen los vectores propios (el subespacio propio).')),
        ('7', '', dev_mano('Producto mixto: a·(b × c), un escalar. |a·(b × c)| = volumen del paralelepípedo de aristas a, b, c (el tetraedro, 1/6).',
                           'Es 0 si los tres son coplanares (L.D.). Desde el determinante: a·(b × c) = | a₁ a₂ a₃ ; b₁ b₂ b₃ ; c₁ c₂ c₃ |,',
                           'porque b × c = |ī j̄ k̄ ; b ; c| y al hacer el producto escalar con a, a₁, a₂, a₃ reemplazan a ī, j̄, k̄.')),
    ])
    return hoja + dev


# ───────────────────────── 3º parcial práctico 2023 ─────────────────────────
def p3_practico():
    hoja = ('<div class="hj" style="font-family:\'Liberation Serif\',Cambria,serif"><div class="ttl" style="text-align:left">TERCER PARCIAL ÁLGEBRA Y GEOMETRIA ANALÍTICA</div>'
            '<div class="lin">APELLIDO Y NOMBRE:<span></span>&nbsp; LEGAJO:<span style="flex:.5"></span></div>' +
            ej('1-', None, '<mark>Hallar la ecuación general del plano</mark> que pasa por el punto de intersección de las rectas:',
               ['<div class="fm">' + m('r̄1: ' + F('x−7', '3') + ' = y − 7 = ' + F('z−14', '4') + ' &nbsp; Y &nbsp; r̄2: (x, y, z) = (−10, −2, −12) + λ (4, 3, 7)') + '</div>',
                'y a su vez es perpendicular a los planos π₁: 3x + 2y − 1 = 0 y π₂: x − y − z + 2 = 0. <b>(4p)</b>',
                mano('P = r1 ∩ r2 = (−2; 4; 2) · n = n₁ × n₂ = (−2; 3; −5) → <b>2x − 3y + 5z + 6 = 0</b>' + ATRAS)]) +
            ej('2-', None, 'Dadas las rectas r̄1: x + 2y − 17 = 0 y r̄2: 3x − 5y + 4 = 0, <b>(3p)</b>',
               ['a- <mark>Halle el ángulo</mark> que forman el par de rectas.', mano('tg θ = 11/7 → θ ≈ 57,53° = 57° 31′ 44″'),
                'b- <mark>Encuentre una recta r̄3</mark> que pase por la intersección de r̄1 y r̄2 y sea perpendicular a r̄2. Resolver sin hallar el punto de intersección.',
                mano('haz: (x + 2y − 17) + k(3x − 5y + 4) = 0, k = 7/34 → <b>5x + 3y − 50 = 0</b>' + ATRAS)]) +
            ej('3-', None, 'Dada la siguiente curva 4x² + 9y² − 16x + 18y − 11 = 0 <b>(3p)</b>',
               ['a- <mark>Identifique de qué cónica se trata.</mark> Justifique su respuesta', mano('A = 4, C = 9: mismo signo y distintos → <b>elipse</b> · (x − 2)²/9 + (y + 1)²/4 = 1'),
                'b- <mark>Halle todos sus datos notables</mark>', mano('C(2; −1), a = 3, b = 2, c = √5, V(5; −1) y (−1; −1), F(2 ± √5; −1), e = √5/3' + ATRAS),
                'c- <mark>Grafique</mark> la cónica correspondiente', mano('(sigue atrás)')]) + '</div>')
    g = P2.grafico(lambda X, Y: (X - 2) ** 2 / 9 + (Y + 1) ** 2 / 4 <= 1, (-1.8, 5.8), (-3.8, 1.8),
                   [('elipse', (2, -1, 3, 2), True, ((4.3, 1.1), '(x−2)²/9 + (y+1)²/4 = 1'))],
                   puntos=[((2, -1), 'C'), ((2 + 5 ** .5, -1), 'F'), ((2 - 5 ** .5, -1), 'F′'), ((5, -1), 'V₁'), ((-1, -1), 'V₂'), ((2, 1), 'B₁'), ((2, -3), 'B₂')], ancho=260)
    dev = desarrollo('3º parcial práctico · 2023', [
        ('1', '4p', dev_mano('r1 en paramétricas: (7 + 3s; 7 + s; 14 + 4s) · r2: (−10 + 4λ; −2 + 3λ; −12 + 7λ)',
                             'Igualo: 7 + 3s = −10 + 4λ · 7 + s = −2 + 3λ → s = 3λ − 9 → 7 + 9λ − 27 = −10 + 4λ → λ = 2, s = −3',
                             '3.ª: 14 + 4(−3) = 2 = −12 + 7·2 ✓ → se cortan en P(−2; 4; 2)',
                             'Perpendicular a π₁ y π₂ → su normal es perpendicular a n₁ = (3; 2; 0) y n₂ = (1; −1; −1):',
                             'n = n₁ × n₂ = |ī j̄ k̄ ; 3 2 0 ; 1 −1 −1| = (−2 − 0) ī − (−3 − 0) j̄ + (−3 − 2) k̄ = (−2; 3; −5) ~ (2; −3; 5)',
                             '2(x + 2) − 3(y − 4) + 5(z − 2) = 0 → 2x − 3y + 5z + 6 = 0 · verifico P: −4 − 12 + 10 + 6 = 0 ✓')),
        ('2a', '3p', dev_mano('m₁ = −1/2 (de y = −x/2 + 17/2) · m₂ = 3/5 (de y = 3x/5 + 4/5)',
                              'tg θ = |(m₂ − m₁)/(1 + m₁m₂)| = (3/5 + 1/2)/(1 − 3/10) = (11/10)/(7/10) = 11/7 → θ = arctg(11/7) ≈ 57,53°',
                              'Con las normales: cos θ = |(1; 2)·(3; −5)| / (√5·√34) = 7/√170 → el mismo ángulo')),
        ('2b', '', dev_mano('Haz de rectas por la intersección: (x + 2y − 17) + k(3x − 5y + 4) = 0 → (1 + 3k)x + (2 − 5k)y + (−17 + 4k) = 0',
                            'Perpendicular a r2: su normal (1 + 3k; 2 − 5k) es perpendicular a (3; −5): 3 + 9k − 10 + 25k = 0 → k = 7/34',
                            '34(x + 2y − 17) + 7(3x − 5y + 4) = 0 → 55x + 33y − 550 = 0 → r3: 5x + 3y − 50 = 0',
                            '(Control: pasa por (7; 5), que es r1 ∩ r2, y (5; 3)·(3; −5) = 0.)')),
        ('3', '3p', '<div class="figs">' + g + dev_mano('4(x² − 4x) + 9(y² + 2y) = 11',
                                                      '4(x − 2)² − 16 + 9(y + 1)² − 9 = 11',
                                                      '4(x − 2)² + 9(y + 1)² = 36 → (x − 2)²/9 + (y + 1)²/4 = 1',
                                                      'centro C(2; −1) · a = 3 (eje mayor horizontal, 2a = 6) · b = 2 (2b = 4)',
                                                      'c = √(a² − b²) = √5 ≈ 2,24 · focos F(2 ± √5; −1)',
                                                      'vértices (5; −1), (−1; −1), (2; 1), (2; −3)',
                                                      'e = c/a = √5/3 ≈ 0,75 · lado recto 2b²/a = 8/3',
                                                      'directrices x = 2 ± a²/c = 2 ± 9/√5') + '</div>'),
    ])
    return hoja + dev


def main():
    comprobar()
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        solo = sys.argv[1] if len(sys.argv) > 1 else ''
        for f, rel, titulo in ((p1_practico, 'p1/parciales/parcial-practico-2023-resuelto.pdf', 'AGA · 1º parcial práctico 2023 (resuelto)'),
                                 (p1_practico_2024, 'p1/parciales/parcial-practico-2024-02-tema-1-resuelto.pdf', 'AGA · 1º parcial práctico 02/24, tema 1 (resuelto)'),
                                 (p1_teorico, 'p1/parciales/parcial-teorico-2023-resuelto.pdf', 'AGA · 1º parcial teórico 2023 (resuelto)'),
                                 (p1_teorico_t1, 'p1/parciales/parcial-teorico-tema-1-resuelto.pdf', 'AGA · 1º parcial teórico, tema 1 (resuelto)'),
                                 (p2_teorico, 'p2/parciales/parcial-teorico-2023-resuelto.pdf', 'AGA · 2º parcial teórico 2023 (resuelto)'),
                                 (p3_practico, 'p3/parciales/parcial-practico-2023-resuelto.pdf', 'AGA · 3º parcial práctico 2023 (resuelto)')):
            if solo not in rel: continue
            P2.CSS = CSS          # guardar() de AM2 usa su CSS: acá va el de AGA
            P2.guardar([f()], os.path.join(MAT, rel), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
