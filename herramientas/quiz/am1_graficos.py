"""Los gráficos del banco del final de Análisis Matemático 1, redibujados en SVG (sin las capturas del campus).

Cada función devuelve el texto del SVG. Los usa herramientas/quiz/am1_final.py, que los guarda en quiz/img/am1-*.svg
(el quiz los muestra y el PDF del banco también). Fondo blanco, como en el campus, para que se lean igual en modo oscuro.
"""
import math

AZUL, ROJO, VERDE, NARANJA, GRIS = '#2563eb', '#dc2626', '#16a34a', '#ea580c', '#475569'
ROSA = '#f9a8b8'


def num(v):
    """Rótulo de un eje: sin decimales de más y con coma"""
    t = f'{v:.2f}'.rstrip('0').rstrip('.')
    return t.replace('.', ',').replace('-', '−')


class Graf:
    """Un sistema de ejes: x0..x1 por y0..y1, en un rectángulo de w × h"""
    _n = 0

    def __init__(s, x0, x1, y0, y1, w=380, h=270, px=1, py=1, numeros=True, cuadricula=True, rx=None, ry=None, ox=0, oy=0):
        Graf._n += 1
        s.id = f'c{Graf._n}'
        s.x0, s.x1, s.y0, s.y1, s.w, s.h = x0, x1, y0, y1, w, h
        s.px, s.py, s.numeros, s.cuad = px, py, numeros, cuadricula
        s.rx, s.ry = rx or px, ry or py      # cada cuánto se rotula
        s.ox, s.oy = ox, oy
        s.m = 22
        s.fondo, s.dentro, s.encima = [], [], []

    def X(s, x): return s.ox + s.m + (x - s.x0) / (s.x1 - s.x0) * (s.w - 2 * s.m)
    def Y(s, y): return s.oy + s.h - s.m - (y - s.y0) / (s.y1 - s.y0) * (s.h - 2 * s.m)

    def _ejes(s):
        o = []
        if s.cuad:
            k = math.ceil(s.x0 / s.px)
            while k * s.px <= s.x1 + 1e-9:
                x = s.X(k * s.px); o.append(f'<line x1="{x:.1f}" y1="{s.Y(s.y0):.1f}" x2="{x:.1f}" y2="{s.Y(s.y1):.1f}" stroke="#e5e7eb" stroke-width="1"/>'); k += 1
            k = math.ceil(s.y0 / s.py)
            while k * s.py <= s.y1 + 1e-9:
                y = s.Y(k * s.py); o.append(f'<line x1="{s.X(s.x0):.1f}" y1="{y:.1f}" x2="{s.X(s.x1):.1f}" y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>'); k += 1
        ex, ey = s.Y(0) if s.y0 <= 0 <= s.y1 else s.Y(s.y0), s.X(0) if s.x0 <= 0 <= s.x1 else s.X(s.x0)
        o.append(f'<line x1="{s.X(s.x0):.1f}" y1="{ex:.1f}" x2="{s.X(s.x1) + 6:.1f}" y2="{ex:.1f}" stroke="#334155" stroke-width="1.3"/>')
        o.append(f'<path d="M{s.X(s.x1) + 8:.1f},{ex:.1f} l-7,-3.5 v7 z" fill="#334155"/>')
        o.append(f'<line x1="{ey:.1f}" y1="{s.Y(s.y0):.1f}" x2="{ey:.1f}" y2="{s.Y(s.y1) - 6:.1f}" stroke="#334155" stroke-width="1.3"/>')
        o.append(f'<path d="M{ey:.1f},{s.Y(s.y1) - 8:.1f} l-3.5,7 h7 z" fill="#334155"/>')
        o.append(f'<text x="{s.X(s.x1) + 4:.1f}" y="{ex + 14:.1f}" font-size="11" font-style="italic" fill="#334155">x</text>')
        o.append(f'<text x="{ey - 12:.1f}" y="{s.Y(s.y1) - 2:.1f}" font-size="11" font-style="italic" fill="#334155">y</text>')
        if s.numeros:
            k = math.ceil(s.x0 / s.rx)
            while k * s.rx <= s.x1 + 1e-9:
                v = k * s.rx
                if abs(v) > 1e-9:
                    x = s.X(v); o.append(f'<line x1="{x:.1f}" y1="{ex - 2.5:.1f}" x2="{x:.1f}" y2="{ex + 2.5:.1f}" stroke="#334155"/><text x="{x:.1f}" y="{ex + 13:.1f}" font-size="9.5" text-anchor="middle" fill="#475569">{num(v)}</text>')
                k += 1
            k = math.ceil(s.y0 / s.ry)
            while k * s.ry <= s.y1 + 1e-9:
                v = k * s.ry
                if abs(v) > 1e-9:
                    y = s.Y(v); o.append(f'<line x1="{ey - 2.5:.1f}" y1="{y:.1f}" x2="{ey + 2.5:.1f}" y2="{y:.1f}" stroke="#334155"/><text x="{ey - 5:.1f}" y="{y + 3.5:.1f}" font-size="9.5" text-anchor="end" fill="#475569">{num(v)}</text>')
                k += 1
        return o

    def curva(s, f, a, b, color=AZUL, ancho=2.2, n=400, dash=None):
        """y = f(x) entre a y b; se corta donde se va de la ventana (asíntotas)"""
        trozos, t = [], []
        alto = (s.y1 - s.y0)
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                y = f(x)
            except (ZeroDivisionError, ValueError):
                y = None
            if y is None or y > s.y1 + alto or y < s.y0 - alto:
                if len(t) > 1: trozos.append(t)
                t = []
                continue
            t.append((s.X(x), s.Y(y)))
        if len(t) > 1: trozos.append(t)
        d = ' '.join('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in tr) for tr in trozos)
        raya = f' stroke-dasharray="{dash}"' if dash else ''
        s.dentro.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linejoin="round"{raya}/>')

    def param(s, fx, fy, t0, t1, color=AZUL, ancho=2.2, n=300):
        pts = [(s.X(fx(t0 + (t1 - t0) * i / n)), s.Y(fy(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]
        s.dentro.append(f'<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{color}" stroke-width="{ancho}"/>')

    def sombra(s, f, a, b, g=lambda x: 0, color=ROSA, op=0.6, n=200, rayas=False):
        arriba = [(s.X(a + (b - a) * i / n), s.Y(f(a + (b - a) * i / n))) for i in range(n + 1)]
        abajo = [(s.X(b - (b - a) * i / n), s.Y(g(b - (b - a) * i / n))) for i in range(n + 1)]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in arriba + abajo) + ' Z'
        relleno = f'url(#r{s.id})' if rayas else color
        s.fondo.append(f'<path d="{d}" fill="{relleno}" fill-opacity="{1 if rayas else op}" stroke="none"/>')

    def sombra_y(s, fx, a, b, color=ROSA, n=200, rayas=False):
        """Entre la curva x = fx(y) y el eje y, para y entre a y b"""
        lado = [(s.X(fx(a + (b - a) * i / n)), s.Y(a + (b - a) * i / n)) for i in range(n + 1)]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in lado + [(s.X(0), s.Y(b)), (s.X(0), s.Y(a))]) + ' Z'
        relleno = f'url(#r{s.id})' if rayas else color
        s.fondo.append(f'<path d="{d}" fill="{relleno}" stroke="none"/>')

    def seg(s, x0, y0, x1, y1, color=GRIS, ancho=1.4, dash=None, flecha=False):
        s.dentro.append(f'<line x1="{s.X(x0):.1f}" y1="{s.Y(y0):.1f}" x2="{s.X(x1):.1f}" y2="{s.Y(y1):.1f}" stroke="{color}" stroke-width="{ancho}"'
                        + (f' stroke-dasharray="{dash}"' if dash else '') + (f' marker-end="url(#f{s.id})"' if flecha else '') + '/>')

    def vert(s, x, color=GRIS, dash='5 4'):
        s.seg(x, s.y0, x, s.y1, color, 1.2, dash)

    def punto(s, x, y, abierto=False, color=AZUL, r=4):
        s.encima.append(f'<circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="{r}" fill="{"#fff" if abierto else color}" stroke="{color}" stroke-width="1.8"/>')

    def texto(s, x, y, t, color='#1e293b', tam=12, anc='start', it=False, peso=None, dx=0, dy=0):
        s.encima.append(f'<text x="{s.X(x) + dx:.1f}" y="{s.Y(y) + dy:.1f}" font-size="{tam}" text-anchor="{anc}" fill="{color}"'
                        + (' font-style="italic"' if it else '') + (f' font-weight="{peso}"' if peso else '') + f'>{t}</text>')

    def angulo(s, x0, y0, x1, y1):
        """El ángulo en pantalla (grados) de la recta que va de (x0; y0) a (x1; y1)"""
        return math.degrees(math.atan2(-(s.Y(y1) - s.Y(y0)), s.X(x1) - s.X(x0)))

    def arco(s, cx, cy, r, a0, a1, color=GRIS):
        """Un arco (para marcar un ángulo) de a0 a a1 grados, en coordenadas de pantalla"""
        X, Y = s.X(cx), s.Y(cy)
        p0 = (X + r * math.cos(math.radians(a0)), Y - r * math.sin(math.radians(a0)))
        p1 = (X + r * math.cos(math.radians(a1)), Y - r * math.sin(math.radians(a1)))
        s.encima.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{color}" stroke-width="1.4"/>')

    def grupo(s):
        x, y, w, h = s.X(s.x0), s.Y(s.y1), s.X(s.x1) - s.X(s.x0), s.Y(s.y0) - s.Y(s.y1)
        defs = (f'<defs><clipPath id="{s.id}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/></clipPath>'
                f'<pattern id="r{s.id}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#fff"/><line x1="0" y1="0" x2="0" y2="6" stroke="#475569" stroke-width="1.6"/></pattern>'
                f'<marker id="f{s.id}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" fill="{GRIS}"/></marker></defs>')
        return (defs + f'<g clip-path="url(#{s.id})">' + ''.join(s.fondo) + '</g>' + ''.join(s._ejes())
                + f'<g clip-path="url(#{s.id})">' + ''.join(s.dentro) + '</g>' + ''.join(s.encima))

    def svg(s):
        return svg_de([s], s.w, s.h)


def svg_de(gs, w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Inter, \'DejaVu Sans\', Arial, sans-serif">'
            f'<rect width="{w}" height="{h}" fill="#fff"/>' + ''.join(g.grupo() for g in gs) + '</svg>')


# ───────────────────────── Los gráficos ─────────────────────────
def barrow():
    g = Graf(-0.4, 5, -0.5, 4, numeros=False, cuadricula=False)
    f = lambda x: 2.1 + 0.5 * math.sin(1.3 * x - 0.6) + 0.12 * x
    g.sombra(f, 1.2, 3.8, rayas=True)
    g.curva(f, 0.4, 4.6)
    for x in (1.2, 3.8): g.seg(x, 0, x, f(x), AZUL, 1.6)
    g.texto(1.2, 0, 'a', anc='middle', it=True, dy=15); g.texto(3.8, 0, 'b', anc='middle', it=True, dy=15)
    g.texto(0, 0, '0', anc='end', dx=-4, dy=14); g.texto(4.1, f(4.1), 'y = f(x)', it=True, dy=-10)
    return g.svg()


def trapecios():
    f = Graf(-0.6, 2.6, -0.6, 5.6, w=300, h=260, rx=1, ry=1)
    ff = lambda x: 1.2 + 0.09 * math.exp(2 * x)
    f.sombra(ff, 0, 2); f.curva(ff, -0.6, 2.25); f.texto(1.35, 4.6, 'f(x)', it=True)
    g = Graf(-0.6, 2.6, -0.6, 5.6, w=300, h=260, rx=1, ry=1, ox=300)
    gg = lambda x: 4 - (x - 2) ** 2
    g.sombra(gg, 0, 2); g.curva(gg, -0.05, 2.6); g.texto(0.9, 4.2, 'g(x)', it=True)
    return svg_de([f, g], 600, 260)


def interpretacion():
    g = Graf(-0.3, 5.4, -0.4, 6, numeros=False, cuadricula=False)
    f = lambda x: 0.4 * (x - 1.5) ** 2 + 1
    a, b = 2.6, 4.6
    m = 0.8 * (a - 1.5)
    g.curva(f, 0.1, 5.2, ROJO)
    g.curva(lambda x: f(a) + m * (x - a), 0, 5.4, VERDE, 1.8)
    g.curva(lambda x: f(a) + (f(b) - f(a)) / (b - a) * (x - a), 0, 5.4, GRIS, 1.4, dash='4 3')
    g.seg(a, f(a), b, f(a), GRIS, 1.2, '3 3'); g.seg(b, f(a), b, f(b), GRIS, 1.2, '3 3')
    g.seg(a, 0, a, f(a), GRIS, 1, '2 3'); g.seg(b, 0, b, f(a), GRIS, 1, '2 3')
    g.punto(a, f(a), color='#111'); g.punto(b, f(b), color='#111')
    g.texto(a, f(a), 'A', dx=-14, dy=-4, peso=700); g.texto((a + b) / 2, f(a), 'Δx', anc='middle', dy=14)
    g.texto(b, (f(a) + f(b)) / 2, 'Δy', dx=6); g.texto(0.6, f(0.6), 'f(x)', it=True, color=ROJO, dx=4)
    x0 = a - f(a) / m
    g.arco(x0, 0, 18, 0, g.angulo(x0, 0, a, f(a)), VERDE)
    g.texto(x0, 0, 'α', dx=20, dy=-5, color=VERDE)
    g.texto(4.2, f(a) + m * (4.2 - a), 'recta tangente', color=VERDE, anc='start', dx=4, dy=16, tam=10)
    return g.svg()


def diferencial():
    g = Graf(-0.3, 4, -0.3, 3.6, numeros=False, cuadricula=False)
    f = lambda x: 0.25 * x * x + 0.5
    p, q = 1.0, 3.0
    t = lambda x: f(p) + 0.5 * p * (x - p)
    g.curva(f, 0, 3.7, '#38bdf8'); g.curva(t, -0.2, 4, '#e11d74', 1.6)
    g.seg(p, f(p), q, f(p), '#7c3aed', 1.4, '3 3'); g.seg(q, f(p), q, f(q), '#16a34a', 1.4, '3 3')
    g.seg(p, 0, p, f(p), GRIS, 1, '2 3'); g.seg(q, 0, q, f(p), GRIS, 1, '2 3')
    for x, y, n in ((p, f(p), 'P'), (q, f(q), 'Q'), (q, t(q), 'S'), (q, f(p), 'R')):
        g.punto(x, y, color='#111', r=3); g.texto(x, y, n, dx=-14 if n == 'P' else 6, dy=-5 if n != 'R' else 12, peso=700, tam=11)
    g.texto((p + q) / 2, f(p), 'Δx', anc='middle', dy=14, tam=11)
    g.arco(p, f(p), 22, 0, g.angulo(p, f(p), q, t(q)), GRIS); g.texto(p, f(p), 'α', dx=25, dy=-3, tam=11)
    return g.svg()


def valor_absoluto():
    g = Graf(-5.2, 5.2, -4.5, 13.5, w=330, h=290, px=1, py=2, rx=2, ry=2)
    g.curva(lambda x: abs(x * x - 9), -5.2, 5.2)
    g.texto(1.2, 11.5, 'f(x) = |x² − 9|', it=True, tam=12)
    return g.svg()


def area_signos():
    g = Graf(-1.35, 1.85, -0.75, 0.55, w=400, h=270, px=0.25, py=0.1, rx=0.5, ry=0.2)
    f = lambda x: 0.8 * x * (x + 1) * (x - 1) * (x - 1.5)
    g.sombra(f, -1, 1.5, color='#f43f5e', op=0.55)
    g.curva(f, -1.35, 1.8)
    return g.svg()


def secante():
    g = Graf(-0.3, 6, -0.4, 5.6, numeros=False, cuadricula=False)
    f = lambda x: -0.35 * (x - 4) ** 2 + 4.2
    a, b = 1.3, 4.0
    mt = -0.7 * (a - 4)
    ms = (f(b) - f(a)) / (b - a)
    g.curva(f, 0.6, 5.6, '#4338ca')
    g.curva(lambda x: f(a) + mt * (x - a), -0.3, 3.1, ROJO, 1.8)
    g.curva(lambda x: f(a) + ms * (x - a), -0.3, 4.9, VERDE, 1.8)
    g.seg(3.0, f(b), 5.6, f(b), NARANJA, 1.8)
    g.seg(a, f(a), b, f(a), GRIS, 1.1, '3 3'); g.seg(b, 0, b, f(b), GRIS, 1.1, '3 3')
    g.punto(a, f(a), color='#111', r=3); g.punto(b, f(b), color='#111', r=3)
    g.texto(a, f(a), 'A', dx=-14, dy=-6, peso=700); g.texto(b, f(b), 'B', dx=-4, dy=-9, peso=700)
    g.texto(a, 0, 'a', anc='middle', it=True, dy=15); g.texto(b, 0, 'b', anc='middle', it=True, dy=15)
    g.texto((a + b) / 2, f(a), 'Δx', anc='middle', dy=-5); g.texto(b, (f(a) + f(b)) / 2, 'Δy', dx=6)
    g.texto(5.0, f(5.0), 'y = f(x)', it=True, dx=4, dy=-8)
    g.texto(a - f(a) / mt, 0, 'α', dx=17, dy=-4, color=ROJO, tam=13)
    g.arco(a, f(a), 26, 0, g.angulo(a, f(a), b, f(b)), VERDE); g.texto(a, f(a), 'β', dx=28, dy=-3, color=VERDE, tam=13)
    g.arco(a - f(a) / mt, 0, 16, 0, g.angulo(a - f(a) / mt, 0, a, f(a)), ROJO)
    return g.svg()


def salto():
    g = Graf(-2, 3.2, -3.2, 5, w=330, h=280)
    g.curva(lambda x: -2 * x, -2, 1); g.curva(lambda x: 2 * x, 1, 3.2)
    g.vert(1)
    g.punto(1, 2); g.punto(1, -2, abierto=True)
    g.texto(1, 2, '(1; 2)', dx=8, dy=4, tam=11); g.texto(1, -2, '(1; −2)', dx=8, dy=12, tam=11)
    return g.svg()


def a_trozos():
    g = Graf(-5.4, 5.4, -4.8, 5.8, w=380, h=320)
    g.curva(lambda x: -1 + 2 * (x + 3), -5.4, -3)
    g.curva(lambda x: x * x - 4, -3, 1)
    g.curva(lambda x: x - 3, 1, 5.4)
    g.punto(-3, -1); g.punto(-3, 5, abierto=True); g.punto(1, -3, abierto=True); g.punto(1, -2); g.punto(4, 1, abierto=True)
    return g.svg()


def areas_y():
    g = Graf(-1.6, 1.8, -0.5, 5, w=320, h=290, numeros=False, cuadricula=False)
    fx = lambda y: 0.9 * math.sin(2 * math.pi * y / 3)
    g.sombra_y(fx, 0, 4.5, rayas=True)
    g.param(fx, lambda y: y, 0, 4.5, '#111', 2)
    for y, t in ((0, 'y = m'), (1.5, 'y = y₁'), (3, 'y = y₂'), (4.5, 'y = n')):
        g.texto(0, y, t, anc='end', dx=-5, dy=4, tam=10.5)
    g.texto(1.15, 3.75, 'A1', peso=700); g.texto(-1.45, 2.25, 'A2', peso=700); g.texto(1.15, 0.75, 'A3', peso=700)
    g.texto(-1, 0, '−1', anc='middle', dy=14, tam=10); g.texto(1, 0, '1', anc='middle', dy=14, tam=10)
    return g.svg()


def salto_infinito():
    g = Graf(-1.2, 6.4, -2.6, 5.4, numeros=False, cuadricula=False)
    g.curva(lambda x: 0.4 + 0.9 / (2 - x), -1.2, 1.99)
    g.curva(lambda x: 2.6 - 1.1 / (x - 2), 2.01, 6.4)
    g.vert(2, ROJO, '0'); g.texto(2, 0, 'a', dx=5, dy=13, color=ROJO, it=True)
    g.texto(5.2, 2.6, 'y = f(x)', it=True, dy=-10)
    return g.svg()


def continuidad_1():
    g = Graf(-2.6, 3.6, -1.6, 4.6, w=320, h=290)
    g.curva(lambda x: 4 - x * x, -2.6, 1)
    g.curva(lambda x: 3 - x, 1, 3.6)
    g.punto(0, 4, abierto=True); g.punto(0, 1); g.punto(1, 3); g.punto(1, 2, abierto=True); g.punto(2, 1, abierto=True)
    return g.svg()


def continuidad_2():
    g = Graf(-1.9, 8.4, -2.7, 4.9, w=400, h=290)
    g.curva(lambda x: -0.9 * ((-x) / 1.7) ** 0.6, -1.9, -0.001)
    f = lambda x: 1.5 + 1.5 * math.exp(-2.5 * x) + 0.6 / (6 - x) - 0.1
    g.curva(f, 0, 5.995); g.curva(lambda x: 0.9 / (x - 6) ** 0.8, 6.005, 8.4)
    g.vert(6)
    g.punto(0, 0, abierto=True); g.punto(0, 3); g.punto(2, f(2), abierto=True); g.punto(2, -2)
    g.texto(6.9, 3.4, 'f', it=True)
    return g.svg()


def tvm():
    g = Graf(-0.3, 5.4, -0.4, 4.6, numeros=False, cuadricula=False)
    a, b = 1.0, 4.4
    f = lambda x: 2.4 + 0.75 * math.sin(2.1 * (x - 1.3))
    xs = [a + (b - a) * i / 400 for i in range(401)]
    m, M = min(f(x) for x in xs), max(f(x) for x in xs)
    I = sum(f(x) for x in xs) / len(xs)
    g.curva(f, 0.7, 4.8)
    for y, c, t in ((M, '#16a34a', 'M'), (I, ROJO, 'f(ε)'), (m, '#2563eb', 'm')):
        g.seg(0, y, b, y, c, 1.3, '5 4'); g.texto(0, y, t, anc='end', dx=-5, dy=4, it=True, color=c)
    for x in (a, b): g.seg(x, 0, x, M, GRIS, 1.1, '3 3')
    eps = next(x for x in xs if abs(f(x) - I) < 0.02)
    g.seg(eps, 0, eps, I, GRIS, 1.1, '2 3')
    for x, t in ((a, 'a'), (eps, 'ε'), (b, 'b')): g.texto(x, 0, t, anc='middle', it=True, dy=15)
    g.texto(4.5, f(4.5), 'y = f(x)', it=True, dy=-10)
    return g.svg()


def concavidad():
    g = Graf(-7.2, 7.2, -6.2, 6.2, w=400, h=300, px=1, py=1, rx=1, ry=1)
    f = lambda x: (x * x + 4) / (x * x - 4)
    g.curva(f, -7.2, -2.001); g.curva(f, -1.999, 1.999); g.curva(f, 2.001, 7.2)
    return g.svg()


def limites_1():
    g = Graf(-3.2, 3.2, -1.8, 2.2, w=330, h=240)
    g.curva(lambda x: 1, -3.2, -1); g.curva(lambda x: x * x, -1, 1); g.curva(lambda x: -1, 1, 3.2)
    g.punto(-1, 1, color=ROJO); g.punto(1, 1, abierto=True, color=ROJO); g.punto(1, -1, color=ROJO)
    return g.svg()


def limites_2():
    g = Graf(-5.4, 10.6, -1.4, 7.4, w=440, h=300)
    g.curva(lambda x: x + 4, -5.4, -3)
    g.curva(lambda x: 3 + 0.25 * (1 / (-2 - x) - 1), -3, -2.001)
    g.curva(lambda x: 2 + 1 / (x + 2) - 0.2 * (x + 1) / 4, -1.999, 3)
    g.curva(lambda x: 0.5 + 0.5 / (x - 3) ** 2, 3.001, 6)
    g.curva(lambda x: 2 - 0.3 * (x - 8) ** 2 / (9.85 - x), 8, 9.84)
    g.punto(-3, 1); g.punto(-3, 3, abierto=True); g.punto(3, 2 + 1 / 5 - 0.2); g.punto(4, 1, abierto=True); g.punto(4, 3)
    g.punto(6, 0.5 + 0.5 / 9); g.punto(8, 2)
    return g.svg()


GRAFICOS = {
    'barrow': barrow, 'trapecios': trapecios, 'interpretacion': interpretacion, 'diferencial': diferencial,
    'valor-absoluto': valor_absoluto, 'area-signos': area_signos, 'secante': secante, 'salto': salto, 'a-trozos': a_trozos,
    'areas-y': areas_y, 'salto-infinito': salto_infinito, 'continuidad-1': continuidad_1, 'continuidad-2': continuidad_2,
    'tvm': tvm, 'concavidad': concavidad, 'limites-1': limites_1, 'limites-2': limites_2,
}
