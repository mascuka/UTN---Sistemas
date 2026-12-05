#!/usr/bin/env python3
"""Análisis Matemático 1 · 2º parcial del 1K13 (06/11/2023): el enunciado (pasado a texto, sin la planilla del alumno)
y la resolución paso a paso, con los gráficos dibujados acá (am1_graficos.Graf). Cada número se calcula en este script.

Salida: material/analisis-matematico-1/p2/parciales/1k13-2023-11-06-resuelto.pdf
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/am1_parcial2_2023.py
"""
import glob, os, shutil, subprocess, sys, tempfile
from fractions import Fraction as Fr

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from am1_graficos import Graf, svg_de, AZUL, ROJO, VERDE  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
PDF = os.path.join(RAIZ, 'material', 'analisis-matematico-1', 'p2', 'parciales', '1k13-2023-11-06-resuelto.pdf')


def fr(q):
    q = Fr(q)
    return (('−' if q < 0 else '') + (f'{abs(q.numerator)}/{q.denominator}' if q.denominator != 1 else f'{abs(q.numerator)}'))


def dec(x, d=4):
    return f'{x:.{d}f}'.replace('.', ',')


# ───────── Ejercicio 1: y = (−x + 1)/(x² + x − 2) = −(x − 1)/((x + 2)(x − 1)) = −1/(x + 2), x ≠ 1 ─────────
y = lambda x: (-x + 1) / (x * x + x - 2)
hueco = Fr(-1, 1 + 2)                       # el límite en x = 1
assert abs(y(1.000001) - float(hueco)) < 1e-4

# ───────── Ejercicio 3: área entre y1 = x² + 4x − 5 e y2 = −x² + x − 3 ─────────
y1 = lambda x: x * x + 4 * x - 5
y2 = lambda x: -x * x + x - 3
# y1 = y2 ⇒ 2x² + 3x − 2 = 0 ⇒ x = (−3 ± 5)/4
a, b = Fr(-2), Fr(1, 2)
assert 2 * a * a + 3 * a - 2 == 0 and 2 * b * b + 3 * b - 2 == 0
F = lambda x: Fr(-2, 3) * x ** 3 - Fr(3, 2) * x ** 2 + 2 * x        # primitiva de y2 − y1 = −2x² − 3x + 2
A = F(b) - F(a)
assert A == Fr(125, 24)


def grafico_1():
    g = Graf(-6.5, 4.5, -4.5, 4.5, w=420, h=300)
    f = lambda x: -1 / (x + 2)
    g.curva(f, -6.5, -2.001); g.curva(f, -1.999, 4.5)
    g.vert(-2); g.seg(-6.5, 0, 4.5, 0, ROJO, 1.2, '5 4')
    g.punto(1, float(hueco), abierto=True)
    g.texto(-2, 3.8, 'x = −2', dx=5, tam=11); g.texto(1, float(hueco), '(1; −1/3)', dx=8, dy=14, tam=11)
    g.texto(2.6, 0.45, 'y = 0', color=ROJO, tam=11)
    return g.svg()


def grafico_3():
    g = Graf(-5.5, 2.5, -10, 3, w=420, h=300, py=1, ry=2)
    g.sombra(y2, float(a), float(b), y1, color='#93c5fd', op=0.6)
    g.curva(y1, -5.5, 2.5, AZUL); g.curva(y2, -5.5, 2.5, VERDE)
    g.punto(-2, -9, color='#111', r=3); g.punto(0.5, y1(0.5), color='#111', r=3)
    g.texto(-2, -9, '(−2; −9)', dx=8, dy=4, tam=11); g.texto(0.5, y1(0.5), '(1/2; −11/4)', dx=8, dy=-6, tam=11)
    g.texto(1.4, y1(1.4), 'y₁', color=AZUL, dx=6, peso=700); g.texto(1.4, y2(1.4), 'y₂', color=VERDE, dx=6, dy=12, peso=700)
    return g.svg()


CSS = """
@page { size: A4; margin: 16mm 16mm 18mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, 'DejaVu Sans', sans-serif; font-size: 10pt; color: #1e293b; line-height: 1.5; margin: 0; }
.cab { background: linear-gradient(120deg, #1e3a5f, #0f766e); color: #fff; border-radius: 10pt; padding: 14pt 18pt 12pt; }
.cab small { display: block; font-size: 8pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; opacity: .85; }
.cab h1 { font-size: 20pt; font-weight: 800; margin: 4pt 0 2pt; }
.cab p { margin: 0; opacity: .92; }
.enun { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 10pt 14pt; margin: 12pt 0; background: #f8fafc; }
.enun b.t { display: block; color: #1e3a5f; font-size: 11pt; margin-bottom: 4pt; }
.enun ol { margin: 0; padding-left: 16pt; } .enun li { margin: 3pt 0; }
h2 { break-after: avoid; background: #1e3a5f; color: #fff; font-size: 11.5pt; border-radius: 6pt; padding: 5pt 10pt; margin: 16pt 0 8pt; }
h3 { break-after: avoid; color: #0f766e; font-size: 10.5pt; margin: 10pt 0 3pt; }
.paso { margin: 3pt 0 3pt 2pt; }
.res { display: inline-block; background: #d1fae5; color: #065f46; font-weight: 700; border-radius: 5pt; padding: 1pt 7pt; }
.tip { background: #fef3c7; border-radius: 6pt; padding: 5pt 10pt; margin: 6pt 0; font-size: 9pt; color: #78350f; }
.fig { display: block; margin: 6pt auto; max-width: 56%; border: 1px solid #cbd5e1; border-radius: 6pt; break-inside: avoid; }
table { border-collapse: collapse; margin: 5pt 0; font-size: 9.4pt; }
td, th { border: 1px solid #cbd5e1; padding: 2pt 8pt; text-align: center; } th { background: #e2e8f0; }
sub, sup { font-size: .72em; line-height: 0; }
"""


def documento(f1, f3):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cab"><small>Análisis Matemático 1 · 2º parcial · 1K13</small><h1>Parcial del 6 de noviembre de 2023, resuelto</h1>
<p>Estudio de una función, una integral por sustitución y el área entre dos curvas</p></div>
<div class="enun"><b class="t">Enunciado</b><ol>
<li>Dada la siguiente función: <b>y = (−x + 1) / (x² + x − 2)</b>. Calcular: a) Dominio; b) Signos; c) Discontinuidad; d) Máx, Mín, PI.</li>
<li>Calcular la siguiente integral indefinida: <b>∫ 4x · cos(x² + 1) dx</b></li>
<li>Calcular el área comprendida entre <b>y₁ = x² + 4x − 5</b> e <b>y₂ = −x² + x − 3</b>.</li></ol></div>

<h2>1 · Estudio de la función y = (−x + 1) / (x² + x − 2)</h2>
<div class="tip">Antes de nada conviene factorizar: x² + x − 2 = (x + 2)(x − 1) y −x + 1 = −(x − 1). Para x ≠ 1 se simplifica: <b>y = −1 / (x + 2)</b>. Lo que se tacha deja un «agujero» en x = 1.</div>
<h3>a) Dominio</h3>
<p class="paso">Se saca lo que anula el denominador: (x + 2)(x − 1) = 0 ⇒ x = −2 o x = 1.</p>
<p class="paso"><span class="res">Dom f = ℝ − {{−2; 1}}</span></p>
<h3>b) Signos</h3>
<p class="paso">Con y = −1/(x + 2): el numerador es siempre negativo, así que el signo es el contrario al de x + 2. No tiene raíces (el 1 que anula el numerador original no está en el dominio).</p>
<table><tr><th>Intervalo</th><th>(−∞; −2)</th><th>(−2; 1)</th><th>(1; +∞)</th></tr>
<tr><td>x + 2</td><td>−</td><td>+</td><td>+</td></tr><tr><td>y</td><td>+</td><td>−</td><td>−</td></tr></table>
<p class="paso"><span class="res">C⁺ = (−∞; −2)</span> &nbsp; <span class="res">C⁻ = (−2; 1) ∪ (1; +∞)</span> &nbsp; <span class="res">C⁰ = ∅</span></p>
<h3>c) Discontinuidades</h3>
<p class="paso"><b>En x = 1:</b> lím<sub>x→1</sub> y = lím −1/(x + 2) = −1/3. El límite existe pero f(1) no: <span class="res">discontinuidad evitable</span> (el agujero es (1; −1/3)).</p>
<p class="paso"><b>En x = −2:</b> lím<sub>x→−2⁻</sub> −1/(x + 2) = −1/(0⁻) = +∞ y lím<sub>x→−2⁺</sub> −1/(x + 2) = −1/(0⁺) = −∞: <span class="res">discontinuidad inevitable de salto infinito</span>, con asíntota vertical x = −2.</p>
<p class="paso">Además, lím<sub>x→±∞</sub> y = 0: asíntota horizontal y = 0.</p>
<h3>d) Máximos, mínimos y puntos de inflexión</h3>
<p class="paso">y′ = 1/(x + 2)² &gt; 0 para todo x del dominio: la función es <b>creciente</b> en (−∞; −2), en (−2; 1) y en (1; +∞). Nunca vale 0 ⇒ <span class="res">no hay máximos ni mínimos</span>.</p>
<p class="paso">y″ = −2/(x + 2)³. Nunca vale 0 ⇒ <span class="res">no hay puntos de inflexión</span>. Para x &lt; −2, (x + 2)³ &lt; 0 ⇒ y″ &gt; 0: cóncava hacia arriba. Para x &gt; −2, y″ &lt; 0: cóncava hacia abajo. La concavidad cambia en x = −2, pero ahí la función no está definida.</p>
<img class="fig" src="data:image/svg+xml;utf8,{f1}">

<h2>2 · ∫ 4x · cos(x² + 1) dx</h2>
<p class="paso">Sustitución: u = x² + 1 ⇒ du = 2x dx ⇒ 4x dx = 2 du.</p>
<p class="paso">∫ 4x · cos(x² + 1) dx = ∫ cos(u) · 2 du = 2 sen(u) + C</p>
<p class="paso"><span class="res">∫ 4x · cos(x² + 1) dx = 2 sen(x² + 1) + C</span></p>
<p class="paso">Verificación: [2 sen(x² + 1)]′ = 2 cos(x² + 1) · 2x = 4x · cos(x² + 1). ✓</p>

<h2>3 · Área entre y₁ = x² + 4x − 5 e y₂ = −x² + x − 3</h2>
<h3>Puntos de corte</h3>
<p class="paso">x² + 4x − 5 = −x² + x − 3 ⇒ 2x² + 3x − 2 = 0 ⇒ x = (−3 ± √(9 + 16)) / 4 = (−3 ± 5) / 4 ⇒ <b>x = −2</b> y <b>x = 1/2</b>.</p>
<p class="paso">Los puntos son (−2; −9) y (1/2; −11/4).</p>
<h3>¿Cuál va arriba?</h3>
<p class="paso">Se prueba un valor del medio, x = 0: y₁(0) = −5 e y₂(0) = −3 ⇒ entre −2 y 1/2, <b>y₂ está arriba</b>. (y₁ es una parábola hacia arriba y y₂ hacia abajo, así que encierran una sola región.)</p>
<h3>La integral</h3>
<p class="paso">A = ∫<sub>−2</sub><sup>1/2</sup> (y₂ − y₁) dx = ∫<sub>−2</sub><sup>1/2</sup> (−2x² − 3x + 2) dx = [−2x³/3 − 3x²/2 + 2x]<sub>−2</sub><sup>1/2</sup></p>
<p class="paso">En 1/2: −2/24 − 3/8 + 1 = {fr(F(b))}. &nbsp; En −2: 16/3 − 6 − 4 = {fr(F(a))}.</p>
<p class="paso">A = {fr(F(b))} − ({fr(F(a))}) = <span class="res">A = {fr(A)} ≈ {dec(float(A))} u²</span></p>
<div class="tip">Control rápido: si la diferencia de las curvas es k·(x − r₁)(x − r₂), el área entre las raíces es |k|·(r₂ − r₁)³/6 = 2 · (5/2)³ / 6 = 125/24. ✓</div>
<img class="fig" src="data:image/svg+xml;utf8,{f3}">
</body></html>"""


def main():
    import pymupdf
    from urllib.parse import quote
    chromium = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium')) if c and os.path.exists(c)), None)
    chromium = chromium or next(iter(sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux/chrome'))), None)
    if not chromium: raise SystemExit('No encuentro Chromium (poné su ruta en la variable CHROMIUM).')
    os.makedirs(os.path.dirname(PDF), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'p.html'); open(h, 'w', encoding='utf-8').write(documento(quote(grafico_1()), quote(grafico_3())))
        crudo = os.path.join(tmp, 'p.pdf')
        subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
        d = pymupdf.open(crudo)
        for i, pag in enumerate(d):
            r = pag.rect
            pag.insert_text((45, r.height - 24), 'Análisis Matemático 1 · 2º parcial 1K13 (06/11/2023) resuelto', fontsize=6.5, color=(.39, .45, .55))
            t = f'{i + 1} / {len(d)}'
            pag.insert_text((r.width - 45 - pymupdf.get_text_length(t, fontsize=6.5), r.height - 24), t, fontsize=6.5, color=(.39, .45, .55))
        d.set_metadata({'title': 'AM1 · 2º parcial 1K13 (06/11/2023) resuelto', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        d.del_xml_metadata()
        d.save(PDF, garbage=4, deflate=True)
        print(os.path.relpath(PDF, RAIZ), len(d), 'páginas · área =', fr(A))


if __name__ == '__main__':
    main()
