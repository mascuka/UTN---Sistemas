#!/usr/bin/env python3
"""Arquitectura de Computadoras · dos 1º parciales de 2023, con el enunciado pasado a texto (sin datos ni notas de nadie)
y la resolución paso a paso. Los circuitos se dibujan acá (símbolos rectangulares: & AND, ≥1 OR, =1 XOR, círculo = negación)
y cada cuenta se calcula y se verifica en el script.

Salida:
  material/arquitectura-de-computadoras/p1/parciales/1k11-2023-05-18-resuelto.pdf
  material/arquitectura-de-computadoras/p1/parciales/1k4-2023-09-27-resuelto.pdf
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/aco_parciales_2023.py
"""
import itertools, os, struct, sys
from urllib.parse import quote

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import a_base, de_base, ieee, html_a_pdf, RAIZ  # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'arquitectura-de-computadoras', 'p1', 'parciales')

CSS = """
@page { size: A4; margin: 15mm 15mm 18mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, 'DejaVu Sans', sans-serif; font-size: 9.8pt; color: #1e293b; line-height: 1.5; margin: 0; }
.cab { background: linear-gradient(120deg, #1e3a5f, #0f766e); color: #fff; border-radius: 10pt; padding: 14pt 18pt 12pt; }
.cab small { display: block; font-size: 8pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; opacity: .85; }
.cab h1 { font-size: 19pt; font-weight: 800; margin: 4pt 0 2pt; }
.cab p { margin: 0; opacity: .92; }
.enun { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 10pt 14pt; margin: 12pt 0; background: #f8fafc; }
.enun b.t { display: block; color: #1e3a5f; font-size: 11pt; margin-bottom: 4pt; }
.enun ol { margin: 0; padding-left: 16pt; } .enun li { margin: 3pt 0; }
h2 { break-after: avoid; background: #1e3a5f; color: #fff; font-size: 11pt; border-radius: 6pt; padding: 5pt 10pt; margin: 14pt 0 7pt; }
h3 { break-after: avoid; color: #0f766e; font-size: 10.2pt; margin: 9pt 0 3pt; }
.paso { margin: 3pt 0 3pt 2pt; }
.res { display: inline-block; background: #d1fae5; color: #065f46; font-weight: 700; border-radius: 5pt; padding: 1pt 7pt; }
.tip { background: #fef3c7; border-radius: 6pt; padding: 5pt 10pt; margin: 6pt 0; font-size: 8.8pt; color: #78350f; }
.mono { font-family: 'DejaVu Sans Mono', monospace; font-size: 9pt; }
pre.cuenta { font-family: 'DejaVu Sans Mono', monospace; font-size: 9pt; background: #f1f5f9; border-radius: 6pt; padding: 6pt 10pt; margin: 4pt 0; line-height: 1.35; break-inside: avoid; }
.fig { display: block; margin: 6pt auto; border: 1px solid #cbd5e1; border-radius: 6pt; break-inside: avoid; background: #fff; }
table { border-collapse: collapse; margin: 5pt 0; font-size: 9pt; break-inside: avoid; }
td, th { border: 1px solid #cbd5e1; padding: 1.5pt 7pt; text-align: center; } th { background: #e2e8f0; }
td.x { color: #94a3b8; } td.uno { background: #d1fae5; font-weight: 700; }
sub, sup { font-size: .72em; line-height: 0; }
.dos { display: flex; gap: 14pt; align-items: flex-start; flex-wrap: wrap; }
"""


def b(n, base): return f'{n}<sub>{base}</sub>'


# ───────────────────────── Dibujos (SVG) ─────────────────────────
class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.s = w, h, []

    def linea(self, *pts, color='#334155'):
        self.s.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{color}" stroke-width="1.4"/>')

    def punto(self, x, y): self.s.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#334155"/>')

    def texto(self, x, y, t, anchor='middle', size=12, color='#0f172a', peso=600):
        t = str(t).replace('&', '&amp;').replace('<', '&lt;')
        self.s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif" font-weight="{peso}" fill="{color}">{t}</text>')

    def compuerta(self, x, y, etiqueta, n=2, alto=None, ancho=44, neg=False, color='#e0f2fe'):
        """Rectángulo con n entradas a la izquierda y una salida a la derecha; devuelve (entradas, salida)"""
        alto = alto or max(34, 16 * n + 6)
        self.s.append(f'<rect x="{x}" y="{y}" width="{ancho}" height="{alto}" rx="4" fill="{color}" stroke="#0f172a" stroke-width="1.4"/>')
        self.texto(x + ancho / 2, y + alto / 2 + 5, etiqueta, size=13)
        ent = [(x, y + alto * (k + 1) / (n + 1)) for k in range(n)]
        sx = x + ancho
        if neg:
            self.s.append(f'<circle cx="{sx + 4}" cy="{y + alto / 2}" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.4"/>')
            sx += 8
        return ent, (sx, y + alto / 2)

    def caja(self, x, y, w, h, t, sub='', color='#ede9fe'):
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}" stroke="#0f172a" stroke-width="1.4"/>')
        self.texto(x + w / 2, y + h / 2 + (0 if sub else 5), t, size=13)
        if sub: self.texto(x + w / 2, y + h / 2 + 16, sub, size=10, peso=400, color='#334155')

    def __str__(self):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">{"".join(self.s)}</svg>'


def img(svg, ancho):
    return f'<img class="fig" style="width:{ancho}" src="data:image/svg+xml;utf8,{quote(str(svg))}">'


def fig_paridad():
    s = Svg(430, 170)
    nombres = ['r₀', 'r₁', 'r₂', 'r₃']
    e1, o1 = s.compuerta(170, 20, '=1')
    e2, o2 = s.compuerta(170, 100, '=1')
    e3, o3 = s.compuerta(290, 58, '=1')
    for k, (xe, ye) in enumerate(e1 + e2):
        s.texto(40, ye + 4, nombres[k], anchor='end', size=13)
        s.linea((48, ye), (xe, ye))
    s.linea(o1, (250, o1[1]), (250, e3[0][1]), e3[0])
    s.linea(o2, (250, o2[1]), (250, e3[1][1]), e3[1])
    s.linea(o3, (400, o3[1])); s.texto(408, o3[1] + 5, 'P', anchor='start', size=14)
    s.texto(215, 160, 'P = r₃ ⊕ r₂ ⊕ r₁ ⊕ r₀', size=12, peso=400)
    return s


def fig_decodificador():
    s = Svg(470, 290)
    # entradas A y B, inversores y cuatro AND
    xa, xb, xna, xnb = 60, 90, 130, 160
    s.texto(xa, 18, 'A'); s.texto(xb, 18, 'B')
    s.linea((xa, 24), (xa, 270)); s.linea((xb, 24), (xb, 270))
    ia, oa = s.compuerta(190, 30, '1', n=1, alto=26, ancho=30, neg=True, color='#fef9c3')
    ib, ob = s.compuerta(190, 64, '1', n=1, alto=26, ancho=30, neg=True, color='#fef9c3')
    s.punto(xa, ia[0][1]); s.linea((xa, ia[0][1]), ia[0])
    s.punto(xb, ib[0][1]); s.linea((xb, ib[0][1]), ib[0])
    s.linea(oa, (245, oa[1]), (245, 110), (xna, 110), (xna, 270)); s.texto(xna - 2, 285, 'A̅', size=11)
    s.linea(ob, (255, ob[1]), (255, 120), (xnb, 120), (xnb, 270)); s.texto(xnb + 2, 285, 'B̅', size=11)
    combos = [(xna, xnb, 'D₀ = A̅·B̅'), (xna, xb, 'D₁ = A̅·B'), (xa, xnb, 'D₂ = A·B̅'), (xa, xb, 'D₃ = A·B')]
    for k, (c1, c2, t) in enumerate(combos):
        y = 135 + k * 36
        ent, sal = s.compuerta(300, y, '&', alto=30)
        for (xe, ye), c in zip(ent, (c1, c2)):
            s.punto(c, ye); s.linea((c, ye), (xe, ye))
        s.linea(sal, (370, sal[1])); s.texto(376, sal[1] + 4, t, anchor='start', size=11, peso=400)
    return s


def fig_sumador():
    s = Svg(560, 170)
    for k in range(4):
        x = 430 - k * 125
        s.caja(x, 50, 80, 60, 'FA', f'bit {k}', color='#dcfce7')
        s.linea((x + 22, 20), (x + 22, 50)); s.texto(x + 22, 15, f'A{k}', size=11)
        s.linea((x + 58, 20), (x + 58, 50)); s.texto(x + 58, 15, f'B{k}', size=11)
        s.linea((x + 40, 110), (x + 40, 140)); s.texto(x + 40, 156, f'S{k}', size=11)
        if k: s.linea((x + 80, 80), (x + 125, 80)); s.texto(x + 102, 74, f'C{k}', size=10, peso=400)
    s.linea((510, 80), (545, 80)); s.texto(548, 84, 'C₀ = 0', anchor='end', size=9, peso=400)
    s.linea((55, 80), (20, 80)); s.texto(14, 72, 'C₄', size=11); s.texto(30, 100, '(acarreo)', size=9, peso=400)
    return s


def fig_display():
    s = Svg(150, 210)
    seg = {'S1': (45, 20, 60, 12), 'S7': (45, 98, 60, 12), 'S4': (45, 176, 60, 12),
           'S6': (28, 34, 12, 60), 'S2': (110, 34, 12, 60), 'S5': (28, 112, 12, 60), 'S3': (110, 112, 12, 60)}
    for t, (x, y, w, h) in seg.items():
        s.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#fecaca" stroke="#991b1b" stroke-width="1.2"/>')
        s.texto(x + w / 2, y + h / 2 + 4, t, size=10)
    return s


def fig_bloque_display():
    s = Svg(470, 200)
    for k, t in enumerate('ABCD'):
        y = 45 + k * 32
        s.linea((40, y), (120, y)); s.texto(32, y + 4, t, anchor='end', size=13)
    s.texto(60, 28, 'BCD natural', size=10, peso=400)
    s.caja(120, 25, 130, 150, 'Decodificador', 'BCD → 7 segmentos', color='#e0f2fe')
    for k in range(7):
        y = 38 + k * 21
        s.linea((250, y), (330, y)); s.texto(290, y - 3, f'S{k + 1}', size=10, peso=400)
    s.caja(330, 30, 110, 140, 'Display', '7 segmentos', color='#fee2e2')
    return s


def fig_nand_s1():
    s = Svg(460, 190)
    s.texto(30, 22, 'B'); s.texto(30, 112, 'C'); s.texto(30, 152, 'D')
    xb = 50
    s.linea((40, 18), (xb, 18), (xb, 170))
    inv, oinv = s.compuerta(110, 50, '&', n=2, alto=34, neg=True)
    for xe, ye in inv: s.punto(xb, ye); s.linea((xb, ye), (xe, ye))
    s.texto(185, 50, 'B̅', size=11)
    g1, o1 = s.compuerta(230, 60, '&', n=2, alto=40, neg=True)
    g2, o2 = s.compuerta(230, 125, '&', n=2, alto=40, neg=True)
    s.linea(oinv, (200, oinv[1]), (200, g1[0][1]), g1[0])
    s.linea((40, 108), (215, 108), (215, g1[1][1]), g1[1])
    s.punto(xb, g2[0][1]); s.linea((xb, g2[0][1]), g2[0])
    s.linea((40, 148), (215, 148), (215, g2[1][1]), g2[1])
    g3, o3 = s.compuerta(345, 92, '&', n=2, alto=40, neg=True)
    s.linea(o1, (320, o1[1]), (320, g3[0][1]), g3[0])
    s.linea(o2, (330, o2[1]), (330, g3[1][1]), g3[1])
    s.linea(o3, (430, o3[1])); s.texto(436, o3[1] + 5, 'S1', anchor='start', size=13)
    s.texto(250, 185, 'S1 = ((B̅·C)′ · (B·D)′)′ = B̅·C + B·D', size=11, peso=400)
    return s


# ───────────────────────── Cuentas que se verifican ─────────────────────────
# 1K11 · punto 2
A11, B11 = 0b11101011, int('1250', 8)
CB = (4096 - B11) % 4096
R11 = (A11 + CB) % 4096
assert (A11 + CB) >> 12 == 0 and R11 >> 11 == 1
MAG = 4096 - R11
assert MAG == B11 - A11 == 445
# 1K11 · punto 4: f = ¬(a̅b + c̅(a̅b + c + a)) = ac + a̅b̅
for a, b_, c in itertools.product((0, 1), repeat=3):
    f = 1 - (((1 - a) & b_) | ((1 - c) & (((1 - a) & b_) | c | a)))
    assert f == ((a & c) | ((1 - a) & (1 - b_)))
# 1K11 · punto 6: el mapa y las dos soluciones
UNOS, X = {1, 2, 5, 7, 8, 9, 15}, {0, 4, 6, 10, 13}
for m in range(16):
    a, b_, c, d = (m >> 3) & 1, (m >> 2) & 1, (m >> 1) & 1, m & 1
    sp = ((1 - c) & d) | (b_ & d) | ((1 - b_) & (1 - d))
    ps = ((1 - b_) | d) & (b_ | (1 - c) | (1 - d))
    if m not in X: assert sp == ps == (m in UNOS), m
# 1K4 · ejercicio 5: segmentos de 2, 3, 5 y 7
SEG = {2: 'S1 S2 S4 S5 S7', 3: 'S1 S2 S3 S4 S7', 5: 'S1 S3 S4 S6 S7', 7: 'S1 S2 S3'}
for m in range(10):
    bA, bB, bC, bD = (m >> 3) & 1, (m >> 2) & 1, (m >> 1) & 1, m & 1
    assert (((1 - bB) & bC) | (bB & bD)) == (m in SEG)
# 1K4 · ejercicio 2 c: −A + B en complemento a uno con 7 bits
r = ((~0b11101) & 0x7F) + 0b100001
assert r >> 7 == 1 and (r & 0x7F) + 1 == 0b0000100


def tabla_verdad_display():
    filas = ''
    for m in range(16):
        bits = f'{m:04b}'
        if m > 9:
            seg = ''.join('<td class="x">X</td>' for _ in range(7))
        else:
            on = SEG.get(m, '').split()
            seg = ''.join(f'<td class="uno">1</td>' if f'S{k}' in on else '<td>0</td>' for k in range(1, 8))
        filas += f'<tr><th>{m}</th>' + ''.join(f'<td>{x}</td>' for x in bits) + seg + '</tr>'
    return ('<table><tr><th>Nº</th><th>A</th><th>B</th><th>C</th><th>D</th>' + ''.join(f'<th>S{k}</th>' for k in range(1, 8)) + '</tr>' + filas + '</table>')


def mapa(valores, filas='AB', cols='CD', marca=None):
    orden = ['00', '01', '11', '10']
    h = f'<table><tr><th>{filas} \\ {cols}</th>' + ''.join(f'<th>{c}</th>' for c in orden) + '</tr>'
    for f in orden:
        h += f'<tr><th>{f}</th>'
        for c in orden:
            m = int(f + c, 2); v = valores(m)
            h += f'<td class="{"uno" if v == "1" else "x" if v == "X" else ""}">{v}</td>'
        h += '</tr>'
    return h + '</table>'


def mux_tabla():
    h = '<table><tr><th>S₂ (a)</th><th>S₁ (b)</th><th>S₀ (c)</th><th>Y</th><th>g</th></tr>'
    for k in range(8):
        h += '<tr>' + ''.join(f'<td>{x}</td>' for x in f'{k:03b}') + f'<td>I{k}</td><td class="{"uno" if k % 2 == 0 else ""}">{1 if k % 2 == 0 else 0}</td></tr>'
    return h + '</table>'


# ───────────────────────── 1K11 · 18/05/2023 ─────────────────────────
def doc_1k11():
    s3 = ieee(-(int('10110111111001101011', 2) + 7 / 16))
    hx3 = f'{int.from_bytes(struct.pack(">f", -(int("10110111111001101011", 2) + 7 / 16)), "big"):08X}'
    k_map = mapa(lambda m: '1' if m in UNOS else 'X' if m in X else '0', 'ab', 'cd')
    return f"""<div class="cab"><small>Arquitectura de Computadoras · 1º parcial · 1K11</small><h1>Parcial del 18 de mayo de 2023, resuelto</h1>
<p>Una calculadora de 12 bits: operaciones en bases, complemento a dos, IEEE 754, Boole, Karnaugh, decodificador, multiplexor y sumadores</p></div>
<div class="enun"><b class="t">Enunciado</b>
<p class="paso">Una calculadora digital se diseñó con una <b>palabra de máquina de 12 bits</b>. La unidad de cálculo de enteros tiene tres registros, R1, R2 y R3, que almacenan los dos operandos y el resultado de la operación, y un registro R4 que guarda los bits de acarreo, desbordamiento, signo y paridad del resultado. También tiene una unidad de punto flotante que almacena números en formato IEEE 754 de precisión simple. Responda:</p><ol>
<li>Realizar las operaciones (en el sistema planteado): {b('E67', 16)} + {b('DBA', 16)} y {b('5663', 8)} + {b('4756', 8)}. <i>(2,5 % c/u)</i></li>
<li>Realizar en binario la resta A − B por suma de complemento a dos (complemento a la base, módulo 12). Expresar la magnitud del resultado en binario, octal y hexadecimal. A = {b('11101011', 2)}, B = {b('1250', 8)}. <i>(10 %)</i></li>
<li>Representar −{b('10110111111001101011,0111', 2)} en IEEE 754 de simple precisión (32 bits). <i>(10 %)</i></li>
<li>Simplificar por el método algebraico, con los postulados y teoremas del álgebra de Boole: f(a, b, c) = <span style="text-decoration:overline">a̅·b + c̅·(a̅·b + c + a)</span>. <i>(7,5 %)</i></li>
<li>Implementar f y h con decodificador y g con multiplexor: f = Σ₃(1, 3, 5, 7), g = Σ₃(0, 2, 4, 6), h = Σ₃(0, 1, 2, 3, 4). <i>(10 %)</i></li>
<li>Dado el mapa de Karnaugh de una suma de productos canónica, simplificarla y obtener las funciones para implementarla con compuertas NOR y NAND. <i>(7,5 %)</i></li>
<li>Indicar el valor de las banderas de acarreo, desbordamiento, signo y paridad (par) del registro R4 después de la resta del punto 2. <i>(10 %)</i></li>
<li>Si los bits de R1 se simbolizan d<sub>n</sub> (el subíndice es la posición), ¿cómo se representa en forma simbólica un número natural en este sistema? (Polinomio representativo de base b.) <i>(15 %)</i></li>
<li>Describir el formato IEEE 754 mencionado: cantidad de bits totales y de cada parte, representación del exponente y de la mantisa, y bits de precisión. <i>(15 %)</i></li>
<li>Graficar un circuito con compuertas XOR que calcule la paridad de los 4 bits de menor peso de R3. <i>(15 %)</i></li>
<li>Graficar el circuito lógico de un decodificador de 2 entradas y la tabla de verdad del multiplexor usado en el punto 5. <i>(30 %)</i></li>
<li>Graficar con sumadores totales una parte de la unidad de suma de enteros que permita sumar 2 palabras de 4 bits. <i>(15 %)</i></li></ol>
<p class="paso" style="font-size:8.6pt;color:#475569">Los porcentajes son los del enunciado original (no suman 100: así figuran en la hoja).</p></div>

<h2>1 · Operaciones en hexadecimal y en octal</h2>
<pre class="cuenta">  ¹ ¹ ¹            columna por columna (de derecha a izquierda)
   E 6 7           7 + A = 17  = 11₁₆ → 1, me llevo 1
 + D B A           6 + B + 1 = 18 = 12₁₆ → 2, me llevo 1
 ───────           E + D + 1 = 28 = 1C₁₆ → C, me llevo 1
 1 C 2 1</pre>
<p class="paso"><span class="res">{b('E67', 16)} + {b('DBA', 16)} = {b('1C21', 16)}</span> &nbsp; Con 12 bits entran solo tres dígitos hexadecimales: en R3 queda <b>C21</b> y el 1 de más es el acarreo (va a la bandera de R4). En decimal: 3687 + 3514 = 7201.</p>
<pre class="cuenta">  ¹ ¹ ¹ ¹
   5 6 6 3         3 + 6 = 9  = 11₈ → 1, me llevo 1
 + 4 7 5 6         6 + 5 + 1 = 12 = 14₈ → 4, me llevo 1
 ─────────         6 + 7 + 1 = 14 = 16₈ → 6, me llevo 1
 1 2 6 4 1         5 + 4 + 1 = 10 = 12₈ → 2, me llevo 1</pre>
<p class="paso"><span class="res">{b('5663', 8)} + {b('4756', 8)} = {b('12641', 8)}</span> &nbsp; (2995 + 2542 = 5537). En 12 bits entran 4 dígitos octales: queda 2641 con acarreo 1.</p>

<h2>2 · A − B por complemento a dos, en 12 bits</h2>
<p class="paso">B = {b('1250', 8)}: cada dígito octal son 3 bits → 001 010 101 000. A = 11101011 se completa con ceros a la izquierda.</p>
<pre class="cuenta">A      = {A11:012b}   (+{A11})
B      = {B11:012b}   (+{B11})
C₂(B)  = {CB:012b}   (se invierte B y se suma 1)

  {A11:012b}
+ {CB:012b}
──────────────
  {R11:012b}   sin acarreo final</pre>
<p class="paso">El resultado empieza con 1: es <b>negativo</b>. Su magnitud es el complemento a dos del resultado: C₂({R11:012b}) = {MAG:012b} = {MAG}. Comprobación: 235 − 680 = −445. ✓</p>
<p class="paso"><span class="res">Magnitud = {b(f'{MAG:b}', 2)} = {b(f'{MAG:o}', 8)} = {b(f'{MAG:X}', 16)}</span> &nbsp; (de a 3 bits: 110 111 101; de a 4: 1 1011 1101)</p>

<h2>3 · −10110111111001101011,0111₂ en IEEE 754 (simple precisión)</h2>
<p class="paso"><b>Signo:</b> negativo → 1.</p>
<p class="paso"><b>Normalizar:</b> la coma se corre 19 lugares a la izquierda: 1,01101111110011010110111 · 2¹⁹.</p>
<p class="paso"><b>Exponente:</b> 19 + 127 = 146 = 10010010.</p>
<p class="paso"><b>Mantisa:</b> los bits después de la coma (el 1 de adelante no se guarda): 0110111111001101011 + 0111 = 23 bits justos.</p>
<p class="paso"><span class="res mono">{s3}</span> &nbsp; = {hx3}₁₆</p>

<h2>4 · Simplificación algebraica</h2>
<p class="paso">La barra larga niega toda la expresión. Primero se simplifica lo de adentro:</p>
<p class="paso">c̅·(a̅b + c + a) = a̅bc̅ + c̅c + ac̅ = a̅bc̅ + 0 + ac̅ &nbsp;<i>(distributiva; complemento: c̅c = 0)</i></p>
<p class="paso">a̅b + a̅bc̅ + ac̅ = a̅b·(1 + c̅) + ac̅ = a̅b + ac̅ &nbsp;<i>(absorción)</i></p>
<p class="paso">f = (a̅b + ac̅)′ = (a̅b)′·(ac̅)′ = (a + b̅)·(a̅ + c) &nbsp;<i>(De Morgan)</i></p>
<p class="paso">= aa̅ + ac + a̅b̅ + b̅c = ac + a̅b̅ + b̅c &nbsp;<i>(aa̅ = 0)</i></p>
<p class="paso">b̅c es el consenso de ac y a̅b̅ (cuando b̅c = 1, o a = 1 y vale ac, o a = 0 y vale a̅b̅), así que sobra:</p>
<p class="paso"><span class="res">f(a, b, c) = a·c + a̅·b̅</span> &nbsp; Se verificó con la tabla de verdad completa (las 8 combinaciones).</p>

<h2>5 · f y h con decodificador, g con multiplexor</h2>
<p class="paso"><b>Decodificador de 3 a 8</b> (entradas a, b, c): cada salida D<sub>k</sub> vale 1 solo para la combinación k, o sea, es un minitérmino. Una función es la OR de sus minitérminos:</p>
<p class="paso"><span class="res">f = D₁ + D₃ + D₅ + D₇</span> &nbsp; (vale 1 cuando c = 1: f = c) &nbsp; <span class="res">h = D₀ + D₁ + D₂ + D₃ + D₄</span></p>
<p class="paso"><b>Multiplexor de 8 a 1</b>: a, b y c van a la selección (S₂ S₁ S₀) y en cada entrada de datos I<sub>k</sub> se pone el valor de g para esa combinación: <span class="res">I₀ = I₂ = I₄ = I₆ = 1 · I₁ = I₃ = I₅ = I₇ = 0</span> (g = c̅). La tabla está en el punto 11.</p>

<h2>6 · Karnaugh, NAND y NOR</h2>
<div class="dos"><div>{k_map}</div><div style="flex:1;min-width:250pt">
<p class="paso">Unos: 1, 2, 5, 7, 8, 9, 15. Indiferentes (X): 0, 4, 6, 10, 13. Agrupando unos, con ayuda de las X:</p>
<p class="paso">• columna cd = 01 (m1, m5, m13, m9) → <b>c̅·d</b><br>• b = 1 y d = 1 (m5, m7, m13, m15) → <b>b·d</b><br>• las cuatro esquinas, b = 0 y d = 0 (m0, m2, m8, m10) → <b>b̅·d̅</b></p>
<p class="paso"><span class="res">f = c̅·d + b·d + b̅·d̅</span></p></div></div>
<p class="paso"><b>Con NAND</b> (doble negación y De Morgan): <span class="res">f = ((c̅·d)′ · (b·d)′ · (b̅·d̅)′)′</span> → tres NAND de 2 entradas y una NAND de 3.</p>
<p class="paso"><b>Con NOR</b> se agrupan los ceros (3, 11, 12, 14): m12, m14 con las X 4 y 6 forman b = 1, d = 0 → factor (b̅ + d); m3 y m11 forman b = 0, c = 1, d = 1 → factor (b + c̅ + d̅).</p>
<p class="paso"><span class="res">f = (b̅ + d)·(b + c̅ + d̅) = ((b̅ + d)′ + (b + c̅ + d̅)′)′</span> → una NOR de 2, una de 3 y la NOR final. (Usa las X de otra forma, pero coincide con la anterior en todas las celdas que no son X: se comprobó.)</p>

<h2>7 · Banderas de R4 después de la resta</h2>
<p class="paso">Resultado: {R11:012b}.</p>
<p class="paso">• <b>Acarreo (AC) = 0</b>: la suma A + C₂(B) no generó acarreo final. (En la resta por complemento, que no haya acarreo indica que A &lt; B, que hubo «préstamo».)<br>
• <b>Desbordamiento (OV) = 0</b>: los sumandos A y C₂(B) tienen signos distintos, así que el resultado siempre entra.<br>
• <b>Signo (S) = 1</b>: el bit más significativo es 1, resultado negativo.<br>
• <b>Paridad (P)</b>: el resultado tiene {bin(R11).count("1")} unos, una cantidad par. Si la bandera indica «paridad par» (como la PF de Intel, que vale 1 cuando la cantidad de unos es par), <b>P = 1</b>.</p>
<div class="tip">Ojo con la paridad: si se la piensa como el bit que habría que agregar para que la cantidad de unos sea par, valdría 0. Conviene aclarar en el examen qué convención se usa.</div>

<h2>8 · Polinomio representativo de un natural en R1</h2>
<p class="paso">Con 12 bits (base 2), cada d<sub>n</sub> ∈ {{0, 1}}:</p>
<p class="paso"><span class="res">N = Σ<sub>n=0</sub><sup>11</sup> d<sub>n</sub>·2<sup>n</sup> = d₁₁·2¹¹ + d₁₀·2¹⁰ + … + d₁·2¹ + d₀·2⁰</span></p>
<p class="paso">2<sup>n</sup> es el peso de la posición n. El máximo (todos en 1) es 2¹² − 1 = 4095.</p>

<h2>9 · El formato IEEE 754 de simple precisión</h2>
<table><tr><th>Signo</th><th>Exponente</th><th>Mantisa</th></tr><tr><td>1 bit (31)</td><td>8 bits (30 a 23)</td><td>23 bits (22 a 0)</td></tr></table>
<p class="paso">• 32 bits en total. Signo: 0 positivo, 1 negativo (la mantisa va en signo y magnitud).<br>
• Exponente en <b>exceso de 127</b>: se guarda e + 127 (de 1 a 254 para normalizados; 0 y 255 son casos especiales).<br>
• Mantisa normalizada 1,xxx: el 1 de adelante no se guarda (bit implícito), así que con 23 bits se logran <b>24 bits de precisión</b>.<br>
• Valor = (−1)<sup>S</sup> · 1,M · 2<sup>E − 127</sup>.</p>

<h2>10 · Paridad de los 4 bits de menor peso de R3</h2>
<p class="paso">La XOR vale 1 cuando hay una cantidad impar de unos. Encadenando tres XOR (dos en paralelo y una al final, para que sea más rápido):</p>
{img(fig_paridad(), '62%')}
<p class="paso">P = 1 si entre r₃ r₂ r₁ r₀ hay una cantidad impar de unos. Para usarlo como bit de paridad par se agrega tal cual (con P la cantidad total queda par).</p>

<h2>11 · Decodificador de 2 entradas y la tabla del multiplexor</h2>
<div class="dos"><div style="flex:1.3">{img(fig_decodificador(), '100%')}</div><div>
<table><tr><th>A</th><th>B</th><th>D₀</th><th>D₁</th><th>D₂</th><th>D₃</th></tr>
<tr><td>0</td><td>0</td><td class="uno">1</td><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>0</td><td class="uno">1</td><td>0</td><td>0</td></tr>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td class="uno">1</td><td>0</td></tr><tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td class="uno">1</td></tr></table>
<p class="paso" style="font-size:8.8pt">Dos inversores y cuatro AND: cada salida es un minitérmino.</p></div></div>
<p class="paso"><b>Multiplexor de 8 a 1 del punto 5</b> (la salida Y copia la entrada elegida; con las entradas puestas para g):</p>
{mux_tabla()}

<h2>12 · Sumador de dos palabras de 4 bits</h2>
<p class="paso">Cuatro sumadores totales en cascada: cada uno suma A<sub>i</sub> + B<sub>i</sub> + C<sub>i</sub> y pasa el acarreo al siguiente. El acarreo de entrada del primero es 0 (o se usa un semisumador) y el acarreo final C₄ es la bandera de acarreo.</p>
{img(fig_sumador(), '88%')}
<p class="paso">Cada sumador total: S<sub>i</sub> = A<sub>i</sub> ⊕ B<sub>i</sub> ⊕ C<sub>i</sub> &nbsp;·&nbsp; C<sub>i+1</sub> = A<sub>i</sub>·B<sub>i</sub> + C<sub>i</sub>·(A<sub>i</sub> ⊕ B<sub>i</sub>). Para restar se suma el complemento a dos: se invierte B y se pone C₀ = 1.</p>
"""


# ───────────────────────── 1K4 · 27/09/2023 ─────────────────────────
def doc_1k4():
    s3 = ieee(float(0x2F501))
    s1_map = mapa(lambda m: 'X' if m > 9 else '1' if m in SEG else '0')
    return f"""<div class="cab"><small>Arquitectura de Computadoras · 1º parcial teórico/práctico · 1K4</small><h1>Parcial del 27 de septiembre de 2023, resuelto</h1>
<p>Conversiones, operaciones, complemento a uno, IEEE 754, códigos BCD y un decodificador a 7 segmentos para los números primos</p></div>
<div class="enun"><b class="t">Enunciado</b>
<p class="paso">Tiempo: 1 hora. Se puede usar calculadora (no celular). Todas las resoluciones deben estar completas, con el desarrollo correspondiente.</p><ol>
<li><b>Conversiones</b> (hasta 4 decimales), marcando la opción correcta: a) {b('145,35', 10)} → binario &nbsp; b) {b('111010101010,0101', 2)} → hexadecimal &nbsp; c) {b('D0AC,0F', 16)} → octal. <i>[9 p, 3 c/u]</i></li>
<li><b>Operaciones</b>, marcando la opción correcta: a) {b('7564', 8)} + {b('4767', 8)} &nbsp; b) {b('C0001', 16)} − {b('BE8A', 16)} &nbsp; c) A = {b('11101', 2)} y B = {b('100001', 2)}: operar −A + B en complemento a la base − 1 binario, n = 7 bits. <i>[10 p]</i></li>
<li>Representar {b('2F501', 16)} en IEEE 754 de simple precisión (signo, exponente en exceso, mantisa). <i>[10 p]</i></li>
<li>Codificar {b('8024,75', 10)} en a) BCD natural, b) BCD Aiken y c) BCD XS-3, marcando la opción correcta. <i>[6 p, 2 c/u]</i></li>
<li>Diseñar un circuito combinacional <b>decodificador</b> cuyas entradas sean los números decimales del 0 al 9 codificados en <b>BCD natural</b> y cuya salida sea un <b>display de 7 segmentos</b> que muestre solo los <b>números primos</b> (2, 3, 5 y 7): a) diagrama en bloques; b) tabla de verdad completa; c) simplificar con mapa K solo S1; d) expresar S1 con NAND-NAND; e) construir el circuito NAND-NAND de S1. <i>[15 p]</i></li></ol></div>

<h2>1 · Conversiones</h2>
<h3>a) 145,35₁₀ → binario</h3>
<p class="paso">Parte entera por divisiones sucesivas por 2 (restos de abajo hacia arriba): 145 = 128 + 16 + 1 = 10010001.</p>
<p class="paso">Parte fraccionaria, multiplicando por 2 y tomando la parte entera: 0,35·2 = <b>0</b>,7 · 0,7·2 = <b>1</b>,4 · 0,4·2 = <b>0</b>,8 · 0,8·2 = <b>1</b>,6</p>
<p class="paso"><span class="res">{a_base(145.35, 2, 4)}₂</span> (primera opción)</p>
<h3>b) 111010101010,0101₂ → hexadecimal</h3>
<p class="paso">Se agrupa de a 4 desde la coma: 1110 1010 1010 , 0101 → <span class="res">{a_base(de_base('111010101010,0101', 2), 16, 1)}₁₆</span> (segunda opción)</p>
<h3>c) D0AC,0F₁₆ → octal</h3>
<p class="paso">A binario (4 bits por dígito): 1101 0000 1010 1100 , 0000 1111. De a 3 desde la coma (la fracción se completa con ceros a la derecha): 1 101 000 010 101 100 , 000 011 110</p>
<p class="paso"><span class="res">{a_base(de_base('D0AC,0F', 16), 8, 3)}₈</span> (primera opción)</p>

<h2>2 · Operaciones</h2>
<pre class="cuenta">  ¹ ¹ ¹ ¹
   7 5 6 4         4 + 7 = 11 = 13₈ → 3, me llevo 1
 + 4 7 6 7         6 + 6 + 1 = 13 = 15₈ → 5, me llevo 1
 ─────────         5 + 7 + 1 = 13 = 15₈ → 5, me llevo 1
 1 4 5 5 3         7 + 4 + 1 = 12 = 14₈</pre>
<p class="paso"><span class="res">a) {b('7564', 8)} + {b('4767', 8)} = {b(a_base(int('7564', 8) + int('4767', 8), 8), 8)}</span> (segunda opción)</p>
<pre class="cuenta">   C 0 0 0 1       1 − A: no alcanza; se pide prestado (como 0 0 0 son ceros, el préstamo
 −   B E 8 A       viene del C: C → B y los ceros pasan a F): 11 − A = 7 (17₁₆ − A₁₆)
 ───────────       F − 8 = 7 · F − E = 1 · F − B = 4 · B − 0 = B
   B 4 1 7 7</pre>
<p class="paso"><span class="res">b) {b('C0001', 16)} − {b('BE8A', 16)} = {b(a_base(0xC0001 - 0xBE8A, 16), 16)}</span> (tercera opción). Comprobación: B4177 + BE8A = C0001.</p>
<h3>c) −A + B en complemento a uno, n = 7</h3>
<pre class="cuenta">A      = 0011101   (+29)        B = 0100001 (+33)
C₁(A)  = 1100010   (−29: se invierten todos los bits)

  1100010
+ 0100001
─────────
1 0000011     hay acarreo final: en complemento a uno se suma al resultado
+       1
─────────
  0000100     = +4</pre>
<p class="paso"><span class="res">c) −A + B = 0000100₂</span> (segunda opción) · −29 + 33 = +4 ✓</p>

<h2>3 · 2F501₁₆ en IEEE 754</h2>
<p class="paso">2F501₁₆ = 10 1111 0101 0000 0001₂ (los ceros de adelante no cuentan). Normalizado: 1,01111010100000001 · 2¹⁷.</p>
<p class="paso">Signo 0 · exponente 17 + 127 = 144 = 10010000 · mantisa: los 17 bits después de la coma, completados con ceros hasta 23.</p>
<table><tr><th>Signo</th><th>Exponente en exceso</th><th>Mantisa</th></tr><tr><td class="mono">{s3.split()[0]}</td><td class="mono">{s3.split()[1]}</td><td class="mono">{s3.split()[2]}</td></tr></table>
<p class="paso">En hexadecimal: <span class="res">483D4040₁₆</span></p>

<h2>4 · 8024,75 en BCD</h2>
<table><tr><th></th><th>8</th><th>0</th><th>2</th><th>4</th><th>,</th><th>7</th><th>5</th><th>Resultado</th></tr>
<tr><th>BCD natural (8-4-2-1)</th><td>1000</td><td>0000</td><td>0010</td><td>0100</td><td>,</td><td>0111</td><td>0101</td><td class="uno mono">1000000000100100,01110101</td></tr>
<tr><th>Aiken (2-4-2-1)</th><td>1110</td><td>0000</td><td>0010</td><td>0100</td><td>,</td><td>1101</td><td>1011</td><td class="uno mono">1110000000100100,11011011</td></tr>
<tr><th>XS-3 (dígito + 3)</th><td>1011</td><td>0011</td><td>0101</td><td>0111</td><td>,</td><td>1010</td><td>1000</td><td class="uno mono">1011001101010111,10101000</td></tr></table>
<p class="paso">Son la primera, la primera y la segunda opción. En Aiken, del 5 al 9 se usa el complemento del dígito que suma 9 (7 = complemento de 0010 = 1101).</p>

<h2>5 · Decodificador BCD a 7 segmentos para los primos</h2>
<h3>a) Diagrama en bloques</h3>
<div class="dos"><div style="flex:1">{img(fig_bloque_display(), '100%')}</div><div>{img(fig_display(), '110pt')}</div></div>
<h3>b) Tabla de verdad</h3>
<p class="paso">Solo se encienden los segmentos del 2, 3, 5 y 7; con el resto de los dígitos (0, 1, 4, 6, 8, 9) el display queda apagado. Las combinaciones 10 a 15 no son BCD: indiferentes (X).</p>
{tabla_verdad_display()}
<h3>c) S1 por mapa K</h3>
<div class="dos"><div>{s1_map}</div><div style="flex:1;min-width:230pt">
<p class="paso">S1 = Σ(2, 3, 5, 7) + d(10, 11, 12, 13, 14, 15)</p>
<p class="paso">• 2, 3, 10 y 11 (B = 0, C = 1) → <b>B̅·C</b><br>• 5, 7, 13 y 15 (B = 1, D = 1) → <b>B·D</b></p>
<p class="paso"><span class="res">S1 = B̅·C + B·D</span></p></div></div>
<h3>d) NAND-NAND</h3>
<p class="paso">Doble negación y De Morgan: <span class="res">S1 = ((B̅·C)′ · (B·D)′)′</span></p>
<h3>e) Circuito NAND-NAND de S1</h3>
{img(fig_nand_s1(), '80%')}
<p class="paso">B̅ se obtiene con una NAND con las dos entradas unidas a B. Después, una NAND para cada producto y una NAND final.</p>
"""


def main():
    css = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
    for nombre, doc, pie in (('1k11-2023-05-18-resuelto.pdf', doc_1k11(), 'Arquitectura de Computadoras · 1º parcial 1K11 (18/05/2023) resuelto'),
                             ('1k4-2023-09-27-resuelto.pdf', doc_1k4(), 'Arquitectura de Computadoras · 1º parcial 1K4 (27/09/2023) resuelto')):
        destino = os.path.join(DEST, nombre)
        n = html_a_pdf(css + doc + '</body></html>', destino, pie, 'ACO · ' + pie.split(' · ', 1)[1])
        print(os.path.relpath(destino, RAIZ), n, 'páginas')


if __name__ == '__main__':
    main()
