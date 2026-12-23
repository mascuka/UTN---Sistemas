#!/usr/bin/env python3
"""Análisis Matemático 1 · Modelo del 1º parcial (1H10, 2019) «en papel»: la hoja de la cátedra en blanco, la misma
resuelta a mano encima (ingles_papel.py + anotar.py) y el desarrollo (las tablas del estudio de la función y el gráfico).

Hoja original: herramientas/quiz/fuentes/am1/modelo-1-parcial-1h10-2019.pdf (sin metadatos)
Salida: material/analisis-matematico-1/p1/parciales/modelo-1-parcial-1h10-2019-resuelto.pdf
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/am1_parcial1_modelo_2019.py
"""
import math, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                                        # noqa: E402
import ingles_papel as P                                  # noqa: E402
from am1_graficos import Graf, AZUL, ROJO, GRIS           # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
FUENTE = os.path.join(AQUI, 'fuentes', 'am1', 'modelo-1-parcial-1h10-2019.pdf')
PDF = os.path.join(RAIZ, 'material', 'analisis-matematico-1', 'p1', 'parciales', 'modelo-1-parcial-1h10-2019-resuelto.pdf')
TITULO = 'Análisis Matemático 1 · Modelo 1º Parcial 1H10 2019 (resuelto)'

# ───────── las cuentas, comprobadas acá ─────────
f = lambda x: (x - 2) / (x ** 3 + x ** 2 - 6 * x)
g = lambda x: 1 / (x * (x + 3))                           # x³ + x² − 6x = x(x + 3)(x − 2): f = g si x ≠ 2
assert all(abs(f(x) - g(x)) < 1e-12 for x in (-5, -1, 1, 3))
assert abs(f(2 + 1e-7) - 0.1) < 1e-5                      # hueco en (2; 1/10)
assert f(1) == 0.25 and f(-1) == -0.5                     # ni par ni impar
assert f(-3.001) > 0 > f(-2.999) and f(-1e-4) < 0 < f(1e-4)
assert abs(f(-1.5) + 4 / 9) < 1e-12 and f(-1.4) < f(-1.5) > f(-1.6)
L = lambda x: (7 * x / (7 * x + 2)) ** (x - 1)
assert abs(L(1e7) - math.exp(-2 / 7)) < 1e-6


def _d(fn, x, h=1e-6): return (fn(x + h) - fn(x - h)) / (2 * h)


y3 = lambda x: math.tan(math.cos(math.log((5 ** x) ** .25)) ** 3)
u = lambda x: x * math.log(5) / 4
d3 = lambda x: -(3 * math.log(5) / 4) * math.cos(u(x)) ** 2 * math.sin(u(x)) / math.cos(math.cos(u(x)) ** 3) ** 2
y4 = lambda x: (2 * x ** 3 + 5) ** math.tan(math.exp(3 * x))
d4 = lambda x: y4(x) * (3 * math.exp(3 * x) / math.cos(math.exp(3 * x)) ** 2 * math.log(2 * x ** 3 + 5)
                        + 6 * x * x * math.tan(math.exp(3 * x)) / (2 * x ** 3 + 5))
assert all(abs(_d(y3, x) - d3(x)) < 1e-6 for x in (.3, 1.7, -2.1))
assert all(abs(_d(y4, x) - d4(x)) < 1e-5 * max(1, abs(d4(x))) for x in (-.5, -1.2))

# ───────── la hoja resuelta a mano ─────────
R4 = '<sup>4</sup>√5<sup>x</sup>'
E3 = 'e<sup>3x</sup>'
PLAN = [
    (0, 'resalta', 'analítica', ''), (0, 'resalta', 'método logarítmico', ''),
    (0, 'der', 'a) Dominio', 'Dom f = ℝ − {−3; 0; 2}'),
    (0, 'der', 'b) Cortes con los ejes', 'no corta los ejes (0 y 2 ∉ Dom f)'),
    (0, 'der', 'c) Paridad (analítica)', 'ni par ni impar'),
    (0, 'abajo', 'g) Gráfico Aproximado',
     '<b>c)</b> f(−x) = (−x − 2)/(−x³ + x² + 6x) ≠ ±f(x) · <b>d)</b> AV: x = −3 y x = 0 · AH: y = 0 · no hay AO<br>'
     '<b>e)</b> x = −3 y x = 0: inevitables, de salto infinito · x = 2: evitable, hueco en (2; 1/10)<br>'
     '<b>f)</b> f &gt; 0 en (−∞; −3) ∪ (0; 2) ∪ (2; +∞) · f &lt; 0 en (−3; 0) · <b>g)</b> <span style="color:#475569">(sigue atrás)</span>'),
]
FIJAS = [   # (x, y, ancho, alto disponible, texto): lo que va junto a las fórmulas (no tienen texto donde anclar)
    (410, 377, 135, 20, '= <b>e<sup>−2/7</sup> ≈ 0,75</b>'),
    (90, 420, 455, 36, '1<sup>∞</sup> ⇒ L = e<sup>k</sup> con k = lim (x − 1)·[7x/(7x + 2) − 1] = lim −2(x − 1)/(7x + 2) = −2/7'),
    (90, 517, 455, 60, f'ln {R4} = (x/4)·ln 5 ⇒ (ln {R4})\' = ln 5 / 4<br>'
                         f'y\' = sec²{{cos³[ln {R4}]}} · 3 cos²[ln {R4}] · (−sen[ln {R4}]) · ln 5/4<br>'
                         f'<b>y\' = −¾ ln 5 · cos²[ln {R4}] · sen[ln {R4}] · sec²{{cos³[ln {R4}]}}</b>'),
    (90, 662, 455, 80, f'ln y = tg({E3}) · ln(2x³ + 5)<br>'
                       f'y\'/y = sec²({E3}) · 3{E3} · ln(2x³ + 5) + tg({E3}) · 6x²/(2x³ + 5)<br>'
                       f'<b>y\' = (2x³ + 5)<sup>tg({E3})</sup> · [3{E3} sec²({E3}) ln(2x³ + 5) + 6x² tg({E3})/(2x³ + 5)]</b>'),
]


# ───────── el desarrollo: las tablas del estudio y el gráfico ─────────
def grafico():
    gr = Graf(-7, 4, -3, 3, w=560, h=330)
    gr.curva(g, -7, -3.06); gr.curva(g, -2.94, -0.06); gr.curva(g, 0.06, 1.999); gr.curva(g, 2.001, 4)
    gr.vert(-3); gr.vert(0, color=ROJO)
    gr.seg(-7, 0, 4, 0, ROJO, 1.2, '5 4')
    gr.punto(2, 0.1, abierto=True); gr.punto(-1.5, -4 / 9, color='#111', r=3)
    gr.texto(-3, 2.6, 'x = −3', dx=5, tam=11, color=GRIS); gr.texto(0, 2.2, 'x = 0', dx=5, tam=11, color=ROJO)
    gr.texto(3, 0, 'y = 0', color=ROJO, dy=-6, tam=11)
    gr.texto(2, 0.1, '(2; 1/10)', dx=6, dy=-8, tam=11)
    gr.texto(-1.5, -4 / 9, '(−3/2; −4/9)', dy=18, anc='middle', tam=11)
    return gr.svg()


CSS = P.DEV_CSS + """
h2 { font-size: 12pt; margin: 12pt 0 4pt; } h2 span { font-weight: 400; color: #333; font-size: 10pt; }
p { margin: 3pt 0; line-height: 1.45; } td, th { border: .7pt solid #000; padding: 3pt 7pt; text-align: center; }
th { background: #f1f1ee; } td:first-child, th:first-child { width: 13%; white-space: nowrap; } table { margin: 4pt 0; } .g { text-align: center; margin-top: 6pt; } .g svg { width: 160mm; height: auto; }
"""


def desarrollo():
    fila = lambda *c: '<tr>' + ''.join(f'<td>{x}</td>' for x in c) + '</tr>'
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="devcab"><b>Desarrollo</b><span>Modelo 1º Parcial · 1H10 · 2019</span></div>'
            '<h2>1) Estudio de f(x) = (x − 2)/(x³ + x² − 6x)</h2>'
            '<p><b>a)</b> x³ + x² − 6x = x(x² + x − 6) = x(x + 3)(x − 2) = 0 ⇒ x = −3, x = 0, x = 2. '
            'Fuera de esos puntos se simplifica: <b>f(x) = 1/[x(x + 3)]</b> si x ≠ 2.</p>'
            '<h2>d) y e) <span>los límites en los puntos que no están en el dominio y en el infinito</span></h2>'
            '<table><tr><th>x →</th><th>lím f(x)</th><th>conclusión</th></tr>'
            + fila('−3<sup>−</sup>', '+∞', 'AV x = −3 · discontinuidad inevitable, de salto infinito')
            + fila('−3<sup>+</sup>', '−∞', '')
            + fila('0<sup>−</sup>', '−∞', 'AV x = 0 · discontinuidad inevitable, de salto infinito')
            + fila('0<sup>+</sup>', '+∞', '')
            + fila('2', '1/[2·(2 + 3)] = 1/10', 'discontinuidad evitable (hueco), no hay AV')
            + fila('±∞', '0 (grado del numerador &lt; grado del denominador)', 'AH y = 0 en los dos lados, entonces no hay AO')
            + '</table>'
            '<h2>f) <span>signos de f(x) = 1/[x(x + 3)]</span></h2>'
            '<table><tr><th></th><th>(−∞; −3)</th><th>(−3; 0)</th><th>(0; 2)</th><th>(2; +∞)</th></tr>'
            + fila('<b>x</b>', '−', '−', '+', '+') + fila('<b>x + 3</b>', '−', '+', '+', '+') + fila('<b>f(x)</b>', '<b>+</b>', '<b>−</b>', '<b>+</b>', '<b>+</b>')
            + '</table>'
            '<h2>g) Gráfico aproximado</h2>'
            '<p>Para ubicar la curva entre las dos AV: f\'(x) = −(2x + 3)/(x² + 3x)² = 0 ⇒ x = −3/2 y f(−3/2) = −4/9 (máximo relativo).</p>'
            f'<div class="g">{grafico()}</div></body></html>')


def main():
    import pymupdf
    src = pymupdf.open(FUENTE)
    por_hoja = P.marcas(src, PLAN)
    atras = [m['_atras'] for l_ in por_hoja.values() for m in l_ if '_atras' in m]
    if atras:
        raise SystemExit(f'no entra a mano: {atras}')
    tam = lambda n, w, alto: next(t for t in (14, 13.5, 13, 12.5, 12, 11.5, 11, 10.5, 10) if A._alto_nota(n, w, t) <= alto or t == 10)
    por_hoja[0] += [dict(fijo=(x, y, w, tam(n, w, alto)), n=n) for x, y, w, alto, n in FIJAS]   # la letra más grande que entra
    with tempfile.TemporaryDirectory() as tmp:
        anotada, dev = os.path.join(tmp, 'anotada.pdf'), os.path.join(tmp, 'dev.pdf')
        A.anotar_pdf(src, {n: [m for m in l_ if 'fijo' in m or 'm' in m or set(m) <= {'libres'}] for n, l_ in por_hoja.items()}, anotada, TITULO)
        P._imprimir(desarrollo(), dev, A.chromium())
        out = pymupdf.open()
        out.insert_pdf(src); out.insert_pdf(pymupdf.open(anotada)); out.insert_pdf(pymupdf.open(dev))
        out.set_metadata({'title': TITULO, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
        out.del_xml_metadata()
        os.makedirs(os.path.dirname(PDF), exist_ok=True)
        out.save(PDF + '.tmp', garbage=4, deflate=True)
        n = len(out); out.close()
        os.replace(PDF + '.tmp', PDF)
    print(os.path.relpath(PDF, RAIZ), n, 'hojas')


if __name__ == '__main__':
    main()
