#!/usr/bin/env python3
"""Arquitectura de Computadoras · las preguntas de repaso de la cátedra, cada una con su respuesta abajo.

Antes estaban por separado: la lista de preguntas de la cátedra en un PDF y las respuestas (mías) en otros.
Acá van juntas, pregunta y a continuación la respuesta, para leer de corrido:

- material/arquitectura-de-computadoras/p1/teorico/cuestionario-con-respuestas.pdf
  Unidad 1 (12 preguntas, respondidas acá) · Unidad 2: las preguntas 1 a 13 son mis respuestas tal cual las armé
  (las 5 hojas de herramientas/quiz/fuentes/aco-cuestionario-u2-respondido.pdf, con sus tablas y circuitos) y las 14 a 16,
  respondidas acá con los circuitos dibujados.
- material/arquitectura-de-computadoras/p2/teorico/preguntas-de-repaso-con-respuestas.pdf
  Las dos listas de la cátedra para el 2º parcial juntas y sin repetir (la «por unidad» más las que solo estaban en la
  otra), ordenadas por unidad. Las de memorias y discos salen de mi resumen de la Unidad 3; las demás, de mis resúmenes
  de las unidades 4 y 5 y de la teoría. Al final, las cuentas que se toman.

Desde la raíz:  python3 herramientas/quiz/aco_cuestionarios.py   (necesita Chromium y pymupdf)
"""
import os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import RAIZ, chromium  # noqa: E402
from aco_parciales_2023 import Svg, img, fig_sumador  # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'arquitectura-de-computadoras')
FUENTE_U2 = os.path.join(AQUI, 'fuentes', 'aco-cuestionario-u2-respondido.pdf')

CSS = """
@page { size: A4; margin: 14mm 15mm 17mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, 'DejaVu Sans', sans-serif; font-size: 9.6pt; color: #1e293b; line-height: 1.45; margin: 0; }
.cab { background: linear-gradient(120deg, #1e3a5f, #0f766e); color: #fff; border-radius: 10pt; padding: 14pt 18pt 12pt; }
.cab small { display: block; font-size: 8pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; opacity: .85; }
.cab h1 { font-size: 19pt; font-weight: 800; margin: 4pt 0 2pt; }
.cab p { margin: 0; opacity: .92; }
.intro { background: #f1f5f9; border-radius: 8pt; padding: 8pt 12pt; margin: 10pt 0; font-size: 9pt; }
.intro p { margin: 3pt 0; }
h2 { break-after: avoid; background: #1e3a5f; color: #fff; font-size: 11pt; border-radius: 6pt; padding: 5pt 10pt; margin: 14pt 0 6pt; }
h3 { break-after: avoid; color: #0f766e; font-size: 10pt; margin: 10pt 0 2pt; }
.qa { border-left: 3pt solid #cbd5e1; padding: 1pt 0 1pt 9pt; margin: 7pt 0 9pt; }
.q { font-weight: 700; color: #0f172a; break-after: avoid; }
.q b.n { color: #0f766e; margin-right: 3pt; }
.a { font-size: 9pt; color: #334155; margin-top: 2pt; }
.a p { margin: 2pt 0; }
.a ul { margin: 2pt 0; padding-left: 14pt; } .a li { margin: 1pt 0; }
.mio { display: inline-block; font-size: 7pt; font-weight: 700; letter-spacing: .04em; color: #7c3aed; background: #ede9fe; border-radius: 4pt; padding: 0 5pt; margin-left: 4pt; vertical-align: 1pt; }
table { border-collapse: collapse; margin: 4pt 0; font-size: 8.6pt; break-inside: avoid; }
td, th { border: 1px solid #cbd5e1; padding: 1pt 6pt; text-align: center; } th { background: #e2e8f0; }
td.l, th.l { text-align: left; }
.fig { display: block; margin: 5pt 0; border: 1px solid #cbd5e1; border-radius: 6pt; break-inside: avoid; background: #fff; }
.dos { display: flex; gap: 12pt; flex-wrap: wrap; } .dos > * { flex: 1 1 200pt; }
code, .mono { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.6pt; }
.cuentas { background: #fef3c7; border-radius: 8pt; padding: 8pt 12pt; font-size: 9pt; }
.cuentas p { margin: 3pt 0; }
sub, sup { font-size: .72em; line-height: 0; }
"""


def qa(n, q, a, mio=False):
    return (f'<div class="qa"><div class="q"><b class="n">{n})</b>{q}{"<span class=mio>DE MIS RESÚMENES</span>" if mio else ""}</div>'
            f'<div class="a">{a}</div></div>')


def ul(*items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def tabla(cab, filas, izq=()):
    h = '<table><tr>' + ''.join(f'<th{" class=l" if i in izq else ""}>{c}</th>' for i, c in enumerate(cab)) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td{" class=l" if i in izq else ""}>{c}</td>' for i, c in enumerate(f)) + '</tr>'
    return h + '</table>'


# ───────────────────────── Dibujos ─────────────────────────
def fig_sumador_total():
    s = Svg(510, 215)
    xa, xb, xc = 50, 72, 94
    for x, t in ((xa, 'A'), (xb, 'B'), (xc, 'Cᵢₙ')):
        s.texto(x, 14, t, size=12); s.linea((x, 20), (x, 200))
    e1, o1 = s.compuerta(150, 28, '=1')
    e3, o3 = s.compuerta(150, 150, '&')
    for (ex, ey), x in ((e1[0], xa), (e1[1], xb), (e3[0], xa), (e3[1], xb)):
        s.punto(x, ey); s.linea((x, ey), (ex, ey))
    e2, o2 = s.compuerta(285, 48, '=1')
    e4, o4 = s.compuerta(285, 108, '&')
    s.linea(o1, (250, o1[1]), (250, e4[0][1]), e4[0])
    s.punto(232, o1[1]); s.linea((232, o1[1]), (232, e2[0][1]), e2[0])
    s.punto(xc, e2[1][1]); s.linea((xc, e2[1][1]), e2[1])
    s.punto(xc, e4[1][1]); s.linea((xc, e4[1][1]), e4[1])
    e5, o5 = s.compuerta(385, 128, '≥1')
    s.linea(o4, (360, o4[1]), (360, e5[0][1]), e5[0])
    s.linea(o3, (370, o3[1]), (370, e5[1][1]), e5[1])
    s.linea(o2, (462, o2[1])); s.texto(467, o2[1] + 5, 'S', anchor='start', size=13)
    s.linea(o5, (462, o5[1])); s.texto(467, o5[1] + 5, 'Cₒᵤₜ', anchor='start', size=13)
    s.texto(260, 208, 'S = A ⊕ B ⊕ Cᵢₙ  ·  Cₒᵤₜ = A·B + Cᵢₙ·(A ⊕ B)', size=11, peso=400)
    return s


def fig_sumador_restador():
    s = Svg(610, 235)
    my = 92
    s.linea((22, my), (585, my)); s.texto(16, my + 4, 'M', anchor='end', size=13)
    for k in range(4):
        x = 465 - k * 132
        s.caja(x, 122, 80, 52, 'FA', f'bit {k}', color='#dcfce7')
        s.linea((x + 8, 22), (x + 8, 122)); s.texto(x + 8, 16, f'A{k}', size=11)
        e, o = s.compuerta(x + 44, 40, '=1', ancho=32)
        s.linea((x + 30, 22), (x + 30, e[0][1]), e[0]); s.texto(x + 30, 16, f'B{k}', size=11)
        s.punto(x + 37, my); s.linea((x + 37, my), (x + 37, e[1][1]), e[1])
        s.linea(o, (x + 90, o[1]), (x + 90, 106), (x + 62, 106), (x + 62, 122))
        s.linea((x + 40, 174), (x + 40, 200)); s.texto(x + 40, 214, f'S{k}', size=11)
        if k: s.linea((x + 80, 160), (x + 132, 160)); s.texto(x + 106, 154, f'C{k}', size=10, peso=400)
    s.linea((585, my), (585, 160), (545, 160)); s.texto(592, 130, 'C₀ = M', anchor='end', size=9, peso=400)
    s.linea((69, 160), (30, 160)); s.texto(30, 178, 'C₄', size=11)
    s.texto(300, 230, 'M = 0: S = A + B  ·  M = 1: S = A + B̅ + 1 = A − B (complemento a dos)', size=11, peso=400)
    return s


def fig_contador(sinc):
    s = Svg(470, 170)
    s.texto(20, 150, 'CLK', anchor='start', size=11)
    for k, x in enumerate((120, 300)):
        s.caja(x, 40, 90, 80, f'JK {k}', f'Q{k}', color='#e0f2fe')
        s.texto(x + 8, 62, 'J', anchor='start', size=10); s.texto(x + 8, 104, 'K', anchor='start', size=10)
        s.texto(x + 8, 84, '▷', anchor='start', size=10)
        s.linea((x + 90, 60), (x + 120, 60)); s.texto(x + 124, 64, f'Q{k}', anchor='start', size=12)
    # FF0: J = K = 1
    s.linea((90, 58), (120, 58)); s.linea((90, 100), (120, 100)); s.linea((90, 58), (90, 100)); s.texto(84, 82, '1', anchor='end', size=12)
    s.linea((60, 145), (100, 145), (100, 80), (120, 80))
    if sinc:   # FF1: J = K = Q0, mismo reloj
        s.linea((228, 60), (228, 30), (270, 30), (270, 58), (300, 58)); s.punto(228, 60)
        s.linea((270, 58), (270, 100), (300, 100)); s.punto(270, 58)
        s.linea((100, 145), (285, 145), (285, 80), (300, 80)); s.punto(100, 145)
        s.texto(380, 158, 'mismo reloj para los dos', size=10, peso=400)
    else:      # FF1: J = K = 1, el reloj es Q0
        s.linea((275, 58), (300, 58)); s.linea((275, 100), (300, 100)); s.linea((275, 58), (275, 100)); s.texto(270, 82, '1', anchor='end', size=12)
        s.linea((228, 60), (228, 130), (290, 130), (290, 80), (300, 80)); s.punto(228, 60)
        s.texto(380, 158, 'el reloj del 2º es Q0 (rizado)', size=10, peso=400)
    return s


def fig_von_neumann():
    s = Svg(500, 200)
    s.caja(20, 20, 200, 110, '', color='#e0f2fe'); s.texto(120, 38, 'CPU', size=13)
    s.caja(32, 50, 84, 34, 'UC', color='#fff'); s.caja(124, 50, 84, 34, 'ALU', color='#fff')
    s.caja(32, 90, 176, 32, 'Registros', 'PC · IR · MAR · MDR · AC', color='#fff')
    s.caja(260, 20, 100, 70, 'Memoria', 'programa y datos', color='#fef3c7')
    s.caja(380, 20, 100, 70, 'E/S', 'periféricos', color='#fce7f3')
    for y, t in ((150, 'bus de direcciones'), (166, 'bus de datos'), (182, 'bus de control')):
        s.linea((20, y), (480, y)); s.texto(484, y + 4, '', size=1)
        s.texto(250, y - 3, t, size=9, peso=400, color='#475569')
    for x in (120, 310, 430):
        s.linea((x, 130 if x == 120 else 90), (x, 182))
    return s


def fig_memoria():
    s = Svg(480, 228)
    s.caja(150, 20, 70, 120, 'Deco', 'de filas', color='#fef9c3')
    s.caja(240, 20, 150, 120, 'Matriz de celdas', '2ⁿ palabras × m bits', color='#e0f2fe')
    s.caja(240, 160, 150, 34, 'E/S de datos', 'buffers', color='#dcfce7')
    s.linea((20, 80), (150, 80)); s.texto(24, 72, 'Dirección (n bits)', anchor='start', size=10, peso=400)
    s.linea((220, 80), (240, 80))
    s.linea((315, 140), (315, 160)); s.linea((390, 177), (472, 177)); s.texto(472, 196, 'Datos (m bits) ⇄', anchor='end', size=10, peso=400)
    s.caja(20, 130, 100, 58, 'Control', 'CS · OE · WE', color='#fce7f3')
    s.linea((120, 177), (240, 177))
    return s


# ───────────────────────── 1º parcial ─────────────────────────
P1_U1 = [
    ('Explique qué significado tienen los distintos elementos que forman parte del polinomio que representa un número natural en un sistema de numeración posicional.',
     '<p>N = d<sub>n</sub>·B<sup>n</sup> + d<sub>n−1</sub>·B<sup>n−1</sup> + … + d<sub>1</sub>·B<sup>1</sup> + d<sub>0</sub>·B<sup>0</sup></p>'
     + ul('<b>B</b>, la base: la cantidad de símbolos del sistema (2, 8, 10, 16).', '<b>d<sub>i</sub></b>, cada dígito: un símbolo con 0 ≤ d<sub>i</sub> ≤ B − 1.',
          '<b>i</b>, la posición, contada desde la derecha y desde 0; <b>B<sup>i</sup></b> es el peso de esa posición: el mismo dígito vale distinto según dónde está.',
          '<b>n + 1</b>, la cantidad de dígitos. Ej.: 1011₂ = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ = 11₁₀.')),
    ('Explique qué significado tienen los distintos elementos que forman parte del polinomio que representa una fracción en un sistema de numeración posicional.',
     '<p>0,d<sub>−1</sub>d<sub>−2</sub>…d<sub>−m</sub> = d<sub>−1</sub>·B<sup>−1</sup> + d<sub>−2</sub>·B<sup>−2</sup> + … + d<sub>−m</sub>·B<sup>−m</sup></p>'
     '<p>Lo mismo que en los enteros, pero las posiciones a la derecha de la coma tienen exponente negativo (pesos B<sup>−1</sup>, B<sup>−2</sup>…). <b>m</b> es la cantidad de dígitos fraccionarios y fija la precisión. Ej.: 0,101₂ = 1·2⁻¹ + 0·2⁻² + 1·2⁻³ = 0,625. Una fracción finita en una base puede ser periódica en otra (0,1₁₀ en binario).</p>'),
    ('Explique qué significado tienen los distintos elementos que forman parte del polinomio que representa un número en un sistema de numeración posicional.',
     '<p>N = Σ d<sub>i</sub>·B<sup>i</sup>, con i desde −m hasta n: la parte entera (exponentes 0 a n) más la fraccionaria (−1 a −m). La coma separa los exponentes positivos o cero de los negativos. Ej.: 12,5₈ = 1·8¹ + 2·8⁰ + 5·8⁻¹ = 10,625₁₀.</p>'),
    ('¿Cuál es la ventaja o conveniencia tecnológica de utilizar el sistema de numeración binaria?',
     '<p>Solo necesita dos estados físicos, fáciles de distinguir y de mantener: tensión alta o baja, transistor conduciendo o cortado, zona magnetizada en un sentido o en otro, pozo o meseta en un disco óptico. Eso hace los circuitos más simples, baratos, confiables y menos sensibles al ruido; las operaciones aritméticas son muy sencillas, y se diseñan con el álgebra de Boole.</p>'),
    ('¿Qué se entiende por palabra o palabra de máquina?',
     '<p>La cantidad de bits que la CPU procesa o transfiere como una unidad en una operación: el tamaño de sus registros y, en general, del bus de datos (8, 16, 32 o 64 bits). De ella dependen el rango de los números que se operan de una vez y la cantidad de memoria direccionable.</p>'),
    ('¿Cómo se define un número en complemento a la base?',
     '<p>C<sub>B</sub>(x) = B<sup>n</sup> − x, con n la cantidad de dígitos con que se trabaja. Ej.: complemento a 10 de 0347 (n = 4): 10⁴ − 347 = <b>9653</b>. Sirve para restar sumando: A − B = A + C<sub>B</sub>(B), descartando el acarreo final.</p>'),
    ('¿Cómo se define un número en complemento a la base menos uno?',
     '<p>C<sub>B−1</sub>(x) = (B<sup>n</sup> − 1) − x: cada dígito se resta de B − 1. Ej.: complemento a 9 de 0347: 9999 − 347 = <b>9652</b>. Es el de la base menos 1: C<sub>B</sub> = C<sub>B−1</sub> + 1. Al restar con él, el acarreo final se suma al resultado (acarreo circular).</p>'),
    ('¿Cómo se define un número en complemento a dos y en complemento a uno?',
     '<p>Son los complementos a la base y a la base − 1 en binario. <b>Complemento a uno:</b> (2<sup>n</sup> − 1) − x: se invierten todos los bits. <b>Complemento a dos:</b> 2<sup>n</sup> − x: se invierten los bits y se suma 1 (o se copian los bits desde la derecha hasta el primer 1 inclusive y se invierte el resto).</p>'
     + tabla(['x (8 bits)', 'C₁', 'C₂'], [['0001 0110 (22)', '1110 1001', '1110 1010']])
     + '<p>Con n bits en C₂ el rango es −2<sup>n−1</sup> a 2<sup>n−1</sup> − 1 y hay un solo cero; en C₁ hay dos ceros (+0 y −0).</p>'),
    ('¿Qué es un código?',
     '<p>Una regla o correspondencia que asigna a cada elemento de un conjunto (números, letras, símbolos) una combinación de bits, para representarlo, transmitirlo o procesarlo. Ej.: BCD natural (cada dígito decimal en 4 bits), XS-3, Aiken, Gray, ASCII, EBCDIC. Los códigos con bits de más (paridad, Hamming) permiten detectar o corregir errores.</p>'),
    ('¿Qué diferencias existen entre los códigos de longitud fija y los de longitud variable?',
     ul('<b>Longitud fija:</b> todas las combinaciones tienen la misma cantidad de bits (BCD, 4; ASCII, 7 u 8). Son fáciles de decodificar y de manejar en hardware.',
        '<b>Longitud variable:</b> la cantidad de bits cambia según el símbolo (Morse, Huffman): los más frecuentes llevan menos bits, así que ocupan menos, pero hay que saber dónde termina cada uno y decodificar es más complejo.')),
    ('Describa las características del formato de representación de números en coma flotante de la norma IEEE 754 en precisión simple.',
     tabla(['Signo', 'Exponente', 'Mantisa (fracción)'], [['1 bit', '8 bits, en exceso 127', '23 bits']])
     + '<p>32 bits en total. Valor = (−1)<sup>s</sup> · 1,f · 2<sup>e − 127</sup>: la mantisa está normalizada con un 1 entero que no se guarda (bit implícito u oculto). El exponente 0 se reserva para el cero y los desnormalizados, y el 255 para infinito y NaN. Rango ≈ ±1,2·10⁻³⁸ a ±3,4·10³⁸, unas 7 cifras decimales.</p>'),
    ('Describa las características del formato de representación de números en coma flotante de la norma IEEE 754 en precisión doble.',
     tabla(['Signo', 'Exponente', 'Mantisa (fracción)'], [['1 bit', '11 bits, en exceso 1023', '52 bits']])
     + '<p>64 bits. Valor = (−1)<sup>s</sup> · 1,f · 2<sup>e − 1023</sup>, también con el 1 implícito; exponentes 0 y 2047 reservados. Rango ≈ ±2,2·10⁻³⁰⁸ a ±1,8·10³⁰⁸, unas 15 o 16 cifras decimales.</p>'),
]

P1_U2_RESTO = [
    (14, 'Cuál es el símbolo lógico, la tabla de verdad, la función lógica y el circuito o diagrama lógico de un sumador total.',
     '<p>Suma tres bits: A, B y el acarreo que viene de la posición anterior (C<sub>in</sub>). Salidas: la suma S y el acarreo C<sub>out</sub>. Se arma con dos semisumadores y una OR.</p>'
     + '<div class="dos"><div>' + tabla(['A', 'B', 'Cᵢₙ', 'S', 'Cₒᵤₜ'], [[a, b, ci, (a + b + ci) % 2, (a + b + ci) // 2] for a in (0, 1) for b in (0, 1) for ci in (0, 1)]) + '</div>'
     + f'<div>{img(fig_sumador_total(), "100%")}</div></div>'),
    (15, 'Construya un sumador de 4 bits con sumadores totales.',
     '<p>Cuatro sumadores totales en cascada: cada uno suma A<sub>k</sub>, B<sub>k</sub> y el acarreo del anterior, y pasa su acarreo al siguiente (sumador paralelo con acarreo serie, «ripple carry»). El primero entra con C₀ = 0 y el último deja C₄ (el acarreo final, o desborde sin signo).</p>'
     + img(fig_sumador(), '82%')),
    (16, 'Construya un sumador-restador de 4 bits en complemento a dos.',
     '<p>El sumador de 4 bits con una XOR en cada entrada B, controladas por la línea <b>M</b>, que además entra como acarreo inicial C₀. Con M = 0, la XOR deja pasar B y C₀ = 0: suma. Con M = 1, la XOR invierte B (complemento a uno) y C₀ = 1 suma el 1: queda A + C₂(B) = A − B. El desborde con signo se detecta con C₄ ⊕ C₃.</p>'
     + img(fig_sumador_restador(), '100%')),
]


def doc_p1_a():
    h = '''<div class="cab"><small>Arquitectura de Computadoras · 1º parcial</small><h1>Cuestionario de la cátedra, con las respuestas</h1>
      <p>Cada pregunta y, abajo, su respuesta: para repasar la teoría de las unidades 1 y 2 de corrido</p></div>
    <div class="intro"><p>Son las preguntas del cuestionario de autoevaluación que da la cátedra para el 1º parcial.</p>
      <p><b>Unidad 1:</b> respondidas acá, cortas. <b>Unidad 2, preguntas 1 a 13:</b> mis respuestas, tal cual las armé, con las tablas y los circuitos (en la lista de la cátedra, la 11 repite la 10). <b>14 a 16:</b> respondidas acá, con los circuitos dibujados.</p>
      <p>Para practicar con corrección al instante está el quiz del 1º parcial (en Parciales).</p></div>
    <h2>Unidad 1 · Sistemas numéricos, complementos, códigos e IEEE 754</h2>'''
    h += ''.join(qa(i, q, a) for i, (q, a) in enumerate(P1_U1, 1))
    h += '<h2>Unidad 2 · Álgebra de Boole y circuitos combinacionales</h2><div class="intro"><p>Las preguntas 1 a 13 siguen en las próximas hojas, con mis respuestas.</p></div>'
    return h


def doc_p1_b():
    h = '<h2>Unidad 2 · Preguntas 14 a 16</h2>'
    h += ''.join(qa(n, q, a) for n, q, a in P1_U2_RESTO)
    return h


# ───────────────────────── 2º parcial ─────────────────────────
TR = tabla
P2 = []

P2.append(('Unidad 2 · Circuitos secuenciales', [
    ('Mencione cuáles son las características de un circuito lógico secuencial.',
     '<p>Sus salidas dependen de las entradas actuales <b>y</b> de la historia anterior, que guarda en elementos de memoria (biestables). Tiene realimentación de las salidas a las entradas, un conjunto finito de estados internos (es un autómata finito) y, en los síncronos, un reloj que marca cuándo cambia de estado.</p>'),
    ('¿Qué variables definen el comportamiento o funcionamiento de un circuito secuencial?',
     '<p>Las <b>entradas</b> (X<sub>1</sub>…X<sub>n</sub>, 2<sup>n</sup> combinaciones), los <b>estados internos</b> guardados en la memoria (Q<sub>1</sub>…Q<sub>k</sub>, 2<sup>k</sup> estados) y las <b>salidas</b> (S<sub>1</sub>…S<sub>m</sub>). El próximo estado es función de las entradas y del estado actual; y en los síncronos, también el reloj.</p>'),
    ('¿Qué diferencia existe entre un circuito secuencial asíncrono y uno síncrono?',
     '<p><b>Asíncrono:</b> cambia de estado apenas cambian las entradas (sin reloj); es más rápido pero puede tener carreras y estados inestables. <b>Síncrono:</b> los cambios ocurren solo con el pulso (o el flanco) de un reloj común, así todos los biestables cambian juntos y el diseño es más ordenado.</p>'),
    ('¿Qué es un biestable?',
     '<p>El elemento básico de memoria: un circuito con dos estados estables (0 y 1) que se mantiene en uno de ellos hasta que las entradas lo hacen cambiar. Guarda un bit; tiene la salida Q y su negada Q̅. Latch o flip-flop.</p>'),
    ('¿Qué diferencia existe entre un latch o cerrojo y un flip-flop?',
     '<p>El <b>latch</b> responde al <b>nivel</b>: mientras la habilitación (o el reloj) está activa, la salida sigue a las entradas. El <b>flip-flop</b> responde al <b>flanco</b> del reloj (de subida o de bajada): toma las entradas solo en ese instante, así que cambia una sola vez por pulso.</p>'),
    ('Construya las tablas de transición de los biestables R-S, J-K, D y T. Grafique los símbolos lógicos de dichos biestables.',
     '<div class="dos"><div>' + TR(['S', 'R', 'Qₙ₊₁'], [[0, 0, 'Qₙ (mantiene)'], [0, 1, '0 (reset)'], [1, 0, '1 (set)'], [1, 1, 'prohibido']])
     + TR(['D', 'Qₙ₊₁'], [[0, 0], [1, 1]]) + '</div><div>'
     + TR(['J', 'K', 'Qₙ₊₁'], [[0, 0, 'Qₙ'], [0, 1, '0'], [1, 0, '1'], [1, 1, 'Q̅ₙ (cambia)']])
     + TR(['T', 'Qₙ₊₁'], [[0, 'Qₙ'], [1, 'Q̅ₙ']]) + '</div></div>'
     '<p>Símbolo: un rectángulo con las entradas (S y R, J y K, D o T) a la izquierda, la entrada de reloj marcada con un triángulo (▷; con un círculo si es por flanco de bajada) y las salidas Q y Q̅ a la derecha. Pueden tener entradas asíncronas de preset y clear.</p>'),
    ('Construya a partir de un R-S los biestables J-K, D y T.',
     ul('<b>J-K:</b> se realimentan las salidas: S = J·Q̅ y R = K·Q. Así nunca se activan S y R juntos y con J = K = 1 cambia de estado.',
        '<b>D:</b> S = D y R = D̅ (un inversor entre las dos entradas): nunca se da el caso prohibido y Q copia a D con el reloj.',
        '<b>T:</b> un J-K con J = K = T (o S = T·Q̅, R = T·Q): con T = 1 cambia en cada pulso; con T = 0 se mantiene.')),
    ('Dibuje un contador asíncrono o de rizado módulo 4.',
     '<p>Dos flip-flops J-K con J = K = 1 (cambian en cada pulso). El reloj entra al primero y la salida Q0 hace de reloj del segundo: cada uno cambia cuando el anterior pasa de 1 a 0, como una onda («rizado»). Cuenta 00 → 01 → 10 → 11 → 00.</p>' + img(fig_contador(False), '74%')),
    ('Dibuje un contador síncrono módulo 4.',
     '<p>Los dos flip-flops reciben el mismo reloj. El primero tiene J = K = 1 y cambia siempre; el segundo tiene J = K = Q0: cambia solo cuando Q0 = 1. Todos los bits cambian juntos, sin el retardo acumulado del asíncrono. (La pregunta de la cátedra dice «síncrono o de rizado»: el de rizado es el asíncrono, el de arriba.)</p>' + img(fig_contador(True), '74%')),
    ('¿De qué depende la capacidad de un registro de acumulación, almacenamiento o simplemente registro?',
     '<p>De la <b>cantidad de biestables</b> que tiene: cada flip-flop guarda un bit, así que un registro de n flip-flops guarda una palabra de n bits (2<sup>n</sup> valores posibles).</p>'),
    ('Explique las diferencias entre los distintos tipos de registros de desplazamiento.',
     '<p>Se clasifican por cómo entra y sale la información: <b>serie-serie</b> (entra un bit por pulso y sale por el otro extremo: una línea de retardo), <b>serie-paralelo</b> (entra en serie y se leen todos los bits juntos: convierte serie a paralelo), <b>paralelo-serie</b> (se cargan todos juntos y salen de a uno) y <b>paralelo-paralelo</b> (carga y lectura simultáneas: un registro de almacenamiento). Pueden desplazar a la izquierda, a la derecha o en los dos sentidos (bidireccionales); desplazar a la izquierda multiplica por 2 y a la derecha divide por 2.</p>'),
]))

P2.append(('Unidad 3 · Memorias y almacenamiento', [
    ('¿Para qué se utilizan las memorias y cómo se clasifican? Dé un ejemplo de cada tipo.',
     '<p>Guardan datos e instrucciones en celdas, cada una con una dirección (en cada celda se lee o escribe un byte por vez). Se clasifican según:</p>'
     + ul('<b>Duración de la información:</b> volátiles (RAM) y no volátiles (ROM, SSD, disco).', '<b>Operaciones que aceptan:</b> lectura-escritura (RAM), solo lectura (ROM), principalmente de lectura (flash).',
          '<b>Modo de acceso:</b> aleatorio (RAM, ROM, caché), directo (disco rígido), secuencial (cinta).', '<b>Ubicación:</b> principal (RAM, ROM-BIOS) y secundaria o de almacenamiento (SSD, disco).',
          '<b>Tecnología:</b> de semiconductores (SRAM, DRAM, flash), magnéticas (discos, cintas) y ópticas (CD, DVD, Blu-ray).'), True),
    ('¿Por qué se establece una jerarquía de memorias y de qué parámetros depende? Realice una gráfica de al menos 5 niveles.',
     '<p>Para lograr un sistema rápido y con mucha capacidad a un costo razonable: ninguna memoria es a la vez rápida, grande y barata. Depende de la <b>velocidad (tiempo de acceso)</b>, la <b>capacidad</b>, el <b>costo por bit</b> y la cercanía al procesador. Funciona por el principio de localidad: lo que se usa ahora se copia al nivel más rápido.</p>'
     + TR(['Nivel', 'Ejemplo', 'Velocidad', 'Capacidad y costo/bit'], [['1', 'Registros de la CPU', 'la más alta', 'bytes · el más caro'], ['2', 'Caché L1 · L2 · L3 (SRAM)', '↓', '↓'], ['3', 'Memoria principal (DRAM)', '↓', '↓'], ['4', 'Almacenamiento: SSD, disco rígido', '↓', '↓'], ['5', 'Respaldo: cinta, discos ópticos', 'la más baja', 'terabytes · el más barato']], izq=(1,)), True),
    ('Realice un diagrama con la configuración o arquitectura básica de una memoria de semiconductores.',
     '<p>Una matriz de celdas (2<sup>n</sup> palabras de m bits), un decodificador que con los n bits de dirección elige la palabra (fila), los buffers de entrada/salida de datos (m bits, bidireccional) y las señales de control: CS (selección del chip) y R/W (o OE y WE).</p>' + img(fig_memoria(), '80%')),
    ('Realice un cuadro que muestre una clasificación de las memorias de semiconductores.',
     TR(['Tipo', 'Subtipos', 'Característica'], [['RAM (lectura y escritura, volátil)', 'SRAM (estática) · DRAM (dinámica): asíncronas y síncronas (SDRAM, DDR…)', 'La SRAM es un flip-flop; la DRAM, un capacitor que hay que refrescar'],
                                               ['ROM (solo lectura, no volátil)', 'ROM de máscara · PROM · EPROM · EEPROM · Flash (NOR y NAND)', 'Se diferencian en cómo y cuántas veces se graban y se borran']], izq=(0, 1, 2))),
    ('¿Qué características tiene una memoria dinámica y cómo se diferencia de las estáticas?',
     '<p><b>DRAM:</b> cada celda es un transistor y un capacitor: cargado es un 1 y descargado un 0. La carga se pierde, así que hay que <b>refrescarla</b> cada pocos milisegundos; la lectura es destructiva. Es más lenta, pero más densa y barata: se usa para la memoria principal. <b>SRAM:</b> cada celda es un flip-flop de 4 o 6 transistores: no necesita refresco, es más rápida y más cara y de menor capacidad: se usa para la caché.</p>', True),
    ('¿En qué tipo de memoria se necesita una operación de refresco y en qué consiste dicha operación?',
     '<p>En la <b>DRAM</b>. Como los capacitores se descargan solos, cada 10 a 20 ms (como mucho 64 ms) se leen todas las filas y se reescriben, reponiendo la carga. Lo hace un controlador de refresco, fila por fila; mientras tanto esa memoria no se puede usar.</p>', True),
    ('¿En qué tipo de memoria la lectura es destructiva y por qué?',
     '<p>En la <b>DRAM</b>: para leer, el capacitor de la celda se descarga sobre la línea de bit, así que pierde el dato. Después de cada lectura hay que restituir la carga (precarga); por eso el tiempo de ciclo es mayor que el de acceso.</p>', True),
    ('¿Qué señales o entradas son necesarias en las memorias dinámicas y que no están presentes en las estáticas? ¿Cuál es la función que cumplen?',
     '<p><b>RAS</b> (Row Address Strobe) y <b>CAS</b> (Column Address Strobe). En la DRAM la dirección se manda en dos mitades por los mismos pines (multiplexada): primero la fila, que se toma con RAS, y después la columna, con CAS. Así el chip necesita la mitad de pines de dirección. En la SRAM la dirección entra completa de una vez.</p>', True),
    ('Describa el procedimiento para una operación de lectura de una memoria estática.',
     '<p>1) Se pone la dirección en el bus de direcciones. 2) Se activa la selección del chip (CS). 3) Se activa la lectura (OE, con WE inactiva). 4) Pasado el tiempo de acceso, el dato aparece en el bus de datos y se toma. 5) Se desactivan las señales. Como la celda es un flip-flop, el dato no se pierde y no hace falta reescribirlo.</p>'),
    ('Qué se entiende por factor de forma para las memorias dinámicas.',
     '<p>El formato físico del módulo: tamaño, cantidad y disposición de los contactos. Ej.: SIMM (contactos de un solo lado), DIMM (contactos en las dos caras, para PC de escritorio) y SO-DIMM (más chico, para notebooks). Determina en qué zócalo entra cada módulo.</p>'),
    ('Describa cómo se organizan jerárquicamente las memorias dinámicas.',
     '<p>De lo grande a lo chico: <b>canal</b> (cada uno con su bus al controlador) → <b>módulo</b> (DIMM) → <b>rango</b> (rank: el grupo de chips que llena el ancho del bus, 64 bits) → <b>chip</b> → <b>banco</b> (cada chip tiene varios, que trabajan en paralelo) → <b>filas y columnas</b> → la celda.</p>'),
    ('¿Cuáles son los principales tipos de memorias síncronas? Explique las principales diferencias entre ellos.',
     '<p><b>SDRAM</b> (SDR): DRAM que trabaja al ritmo del reloj del bus; una transferencia por ciclo. <b>DDR</b> (Double Data Rate): transfiere en los dos flancos del reloj, el doble de datos sin subir la frecuencia. <b>DDR2, DDR3, DDR4, DDR5:</b> cada generación duplica el prebúfer (cuántos bits se leen por acceso), sube la frecuencia y baja la tensión; no son compatibles entre sí (distinta muesca).</p>', True),
    ('Realice un cuadro de la clasificación de las memorias de solo lectura.',
     TR(['Tipo', 'Cómo se graba', 'Cómo se borra'], [['ROM (de máscara)', 'En la fábrica', 'No se borra'], ['PROM', 'Una sola vez, por el usuario (se queman fusibles)', 'No se borra'],
                                                      ['EPROM', 'Eléctricamente, con un programador', 'Con luz ultravioleta, todo el chip (≈ 15 min)'], ['EEPROM', 'Eléctricamente, en el circuito', 'Eléctricamente, byte por byte (100 mil a 1 millón de veces)'],
                                                      ['Flash', 'Eléctricamente', 'Eléctricamente, por bloques; NOR (código, acceso rápido) y NAND (SSD, pendrives)']], izq=(0, 1, 2)), True),
    ('¿Qué diferencias y similitudes hay entre una memoria EPROM y una EEPROM?',
     '<p><b>Similitudes:</b> las dos son no volátiles, se graban eléctricamente y se pueden borrar y regrabar. <b>Diferencias:</b> la EPROM se borra con luz ultravioleta (tiene una ventanita), toda entera y fuera del circuito; la EEPROM se borra eléctricamente, byte por byte y sin sacarla del circuito.</p>', True),
    ('¿Qué diferencias y similitudes hay entre una memoria EEPROM y una FLASH?',
     '<p><b>Similitudes:</b> no volátiles, se graban y borran eléctricamente en el circuito, con un número limitado de ciclos. <b>Diferencias:</b> la EEPROM borra byte por byte; la flash borra por <b>bloques</b>, lo que la hace más simple, más densa, más rápida para grandes volúmenes y más barata: por eso se usa en SSD, pendrives y tarjetas.</p>', True),
    ('¿Qué es una memoria caché, cuál es su estructura y en qué principios se fundamenta su utilización?',
     '<p>Una memoria SRAM chica y muy rápida entre la CPU y la memoria principal, que guarda copias de los datos e instrucciones más usados. Está organizada en <b>líneas o bloques</b> con su etiqueta (tag), en niveles L1 (dentro del núcleo, separada en datos e instrucciones), L2 y L3. Se fundamenta en el <b>principio de localidad</b>: <b>temporal</b> (lo que se usó se vuelve a usar pronto) y <b>espacial</b> (se usan direcciones cercanas). Si el dato está, es un acierto (hit); si no, un fallo (miss) y se trae el bloque.</p>', True),
    ('Realice un esquema con las principales partes de un disco duro.',
     ul('<b>Platos</b> con superficie magnética, sobre un <b>eje</b> que gira con el <b>motor</b> (5400 a 15000 rpm).', '<b>Cabezales</b> de lectura/escritura (uno por cara), en un <b>brazo</b> movido por un <b>actuador</b>.',
        'Cada cara se divide en <b>pistas</b> (círculos concéntricos) y cada pista en <b>sectores</b> (512 bytes o 4 KB); las pistas iguales de todas las caras forman un <b>cilindro</b>.', 'La <b>controladora</b> (placa electrónica) con su caché y la interfaz con el host.')),
    ('Explique cómo es el proceso de escritura y de lectura de la información en un disco duro. ¿Cómo se diferencia entre un uno y un cero?',
     '<p><b>Escritura:</b> la corriente en la bobina del cabezal ordena los dominios magnéticos de la pista en un sentido; según el sentido de la corriente queda grabado un 1 o un 0 (en la práctica, el cambio de sentido de magnetización representa un 1). <b>Lectura:</b> al pasar la pista bajo el cabezal, los cambios de magnetización inducen una corriente; su sentido (o el hecho de que haya cambio) se interpreta como 1 o 0.</p>', True),
    ('¿Qué diferencias hay entre el formato físico y el formato lógico de un disco duro?',
     '<p><b>Formato físico (de bajo nivel):</b> lo hace el fabricante; divide los platos en pistas y sectores, con sus marcas de dirección y de control de errores. <b>Formato lógico (de alto nivel):</b> lo hace el sistema operativo; crea las particiones y el sistema de archivos (FAT32, NTFS, ext4): directorios, tabla de asignación, clusters.</p>', True),
    ('¿Cómo se calcula la capacidad de un disco duro y en qué unidades se mide?',
     '<p>Capacidad = cilindros × caras (cabezas) × sectores por pista × bytes por sector. Se mide en bytes: GB y TB (los fabricantes usan potencias de 10: 1 TB = 10¹² bytes).</p>', True),
    ('¿Cómo se define el tiempo de acceso y en qué unidades se mide?',
     '<p>Es lo que tarda el disco desde que recibe un pedido hasta que empieza a transferir el dato: tiempo de <b>búsqueda</b> (mover el brazo a la pista, 3 a 14 ms) + <b>latencia rotacional</b> (esperar que el sector pase bajo el cabezal: media vuelta en promedio; a 15000 rpm, 2 ms) + tiempo de la controladora; a eso se suma el de <b>transferencia</b>. Se mide en milisegundos.</p>', True),
    ('¿Qué funciones cumple la controladora?',
     '<p>Es la interfaz entre el disco y el sistema: recibe los comandos del host, traduce las direcciones lógicas a cilindro-cabeza-sector, mueve el brazo y controla el motor, codifica y decodifica los datos, detecta y corrige errores, reubica sectores dañados y administra la caché del disco.</p>', True),
    ('¿Cuáles son las principales interfaces entre el disco y el host?',
     '<p><b>IDE/ATA (PATA)</b>: paralela, la vieja. <b>SATA</b>: serie, la más común en PC (I, II y III, hasta 6 Gb/s). <b>SCSI y SAS</b>: para servidores, más rápidas y con más funciones de administración. <b>NVMe</b> (sobre PCI Express): para SSD, de muy baja latencia. También USB para los externos.</p>', True),
    ('¿Cuál es el tiempo de acceso de un disco de estado sólido? ¿Qué arquitectura de memoria flash se usa en los SSD? ¿Qué significan las siglas SLC y MLC?',
     '<p>El SSD no tiene partes móviles: su tiempo de acceso es de unos <b>0,1 ms</b> (decenas de microsegundos), cien veces menor que el de un disco rígido. Usa flash <b>NAND</b>. <b>SLC</b> (Single Level Cell) guarda 1 bit por celda: más rápida, más durable y cara. <b>MLC</b> (Multi Level Cell) guarda 2 bits por celda (TLC, 3; QLC, 4): más capacidad y más barata, pero más lenta y con menos ciclos de escritura.</p>'),
    ('Describa brevemente las partes principales de una unidad de almacenamiento óptica y cómo se lleva a cabo el proceso de lectura y escritura.',
     '<p>Partes: el <b>disco</b> (policarbonato con una capa grabable y una reflectante), el <b>láser</b> y el sistema óptico con un fotodetector, el motor que gira el disco y el mecanismo que mueve el cabezal. La información va en una pista en espiral. <b>Escritura:</b> un láser de potencia graba pozos (pits) y mesetas (lands). <b>Lectura:</b> un láser de menor potencia ilumina la pista y el fotodetector recibe la luz reflejada; los cambios entre pozo y meseta se interpretan como unos y ceros.</p>', True),
    ('¿Qué diferencias existen entre un CD y un DVD?',
     '<p>El DVD usa un láser de menor longitud de onda (650 nm, rojo, contra 780 nm, infrarrojo del CD), con pozos más chicos y pistas más juntas, y puede tener dos capas y dos caras: guarda 4,7 GB por capa contra 700 MB del CD. El Blu-ray va más allá con láser azul (405 nm): 25 GB por capa. A menor longitud de onda, más densidad.</p>', True),
]))

P2.append(('Unidad 4 · Arquitectura del computador', [
    ('Realice un esquema o diagrama de la arquitectura de von Neumann. Describa qué unidades funcionales componen cada parte, sus características y qué funciones cumplen.',
     img(fig_von_neumann(), '82%')
     + ul('<b>CPU:</b> la <b>unidad de control</b> busca, decodifica las instrucciones y genera las señales de control; la <b>ALU</b> hace las operaciones aritméticas y lógicas (es pasiva: no da órdenes); los <b>registros</b> guardan datos y direcciones temporalmente.',
          '<b>Memoria principal:</b> guarda juntos los datos y las instrucciones (programa almacenado); la CPU accede directamente.', '<b>Entrada/salida:</b> comunica con los periféricos a través de puertos.',
          '<b>Buses</b> que los unen: direcciones, datos y control. Que datos e instrucciones compartan memoria y bus es el «cuello de botella» de von Neumann (Harvard los separa).'), True),
    ('¿Cuál es el formato de una instrucción?',
     '<p>Un <b>código de operación</b> (qué hacer: sumar, mover, saltar) y uno o más <b>operandos</b> o campos de dirección (con qué datos: un registro, una dirección de memoria o un valor inmediato, y dónde guardar el resultado). Ej.: <code>ADD AX, BX</code>.</p>', True),
    ('¿Qué se entiende por ciclo de instrucción y cuáles son las partes o fases que lo componen?',
     '<p>La secuencia de pasos que hace la CPU para ejecutar cada instrucción, una y otra vez: 1) <b>búsqueda</b> (fetch) de la instrucción en memoria, con la dirección del PC, y PC + 1; 2) <b>decodificación</b> del código de operación; 3) <b>búsqueda de los operandos</b>; 4) <b>ejecución</b> en la ALU; 5) <b>escritura del resultado</b> en un registro o en memoria. Al final se atienden las interrupciones pendientes.</p>', True),
    ('¿Qué funciones cumplen los registros de una arquitectura genérica denominados puntero de instrucciones, registro de instrucción, registro de direcciones de memoria y registro de datos o buffer de memoria?',
     ul('<b>PC o IP</b> (contador de programa, puntero de instrucciones): la dirección de la próxima instrucción.', '<b>IR</b> (registro de instrucción): la instrucción que se está decodificando y ejecutando.',
        '<b>MAR</b> (registro de direcciones de memoria): la dirección que se pone en el bus de direcciones.', '<b>MDR o MBR</b> (registro de datos o buffer de memoria): el dato leído de memoria o el que se va a escribir.'), True),
    ('¿Qué funciones cumple la Unidad de Control?',
     '<p>Dirige todo el procesador: busca las instrucciones, las decodifica, genera en el orden correcto las señales de control para la ALU, los registros, la memoria y la E/S, actualiza el contador de programa y atiende las interrupciones.</p>'),
    ('¿Cuáles son las principales partes de una Unidad de Control cableada? Mencione brevemente qué función cumple cada parte.',
     ul('<b>Registro de instrucción</b>: guarda la instrucción.', '<b>Decodificador</b>: identifica el código de operación.', '<b>Generador de tiempos</b> (contador con el reloj): marca cada paso del ciclo.',
        '<b>Lógica de control</b> (compuertas): combina instrucción, paso y banderas para generar las señales de control.')
     + '<p>Es rápida, pero cambiarla obliga a cambiar el hardware.</p>', True),
    ('¿Cuál es el contenido de la Memoria de control de una Unidad de Control Microprogramada?',
     '<p>Los <b>microprogramas</b>: cada palabra es una <b>microinstrucción</b>, que dice qué señales de control activar en un paso, y cada instrucción de máquina corresponde a una secuencia de microinstrucciones. Un <b>secuenciador</b> elige la próxima. Es más flexible (se cambia el microprograma) pero más lenta que la cableada.</p>', True),
    ('Explique el ciclo de instrucción de una instrucción de lectura de un operando en memoria.',
     '<p>Ej.: <code>MOV AX, [200]</code>. 1) Búsqueda: PC → MAR, lectura, MDR → IR, PC + 1. 2) Decodificación. 3) La dirección del operando (200) → MAR; la UC activa lectura; el dato llega al MDR. 4) MDR → AX.</p>'),
    ('Explique el ciclo de instrucción de una instrucción de escritura de un operando en memoria.',
     '<p>Ej.: <code>MOV [200], AX</code>. 1) Búsqueda y 2) decodificación, igual que siempre. 3) La dirección (200) → MAR y el dato de AX → MDR. 4) La UC activa la señal de escritura y el contenido del MDR se guarda en esa dirección.</p>'),
    ('Explique el ciclo de instrucción de una instrucción aritmética.',
     '<p>Ej.: <code>ADD AX, BX</code>. Búsqueda y decodificación; los operandos (AX y BX) van a la ALU; la UC le indica sumar; el resultado vuelve a AX y se actualizan las banderas (cero, signo, acarreo, desborde). Si un operando está en memoria, antes hay un ciclo de lectura.</p>'),
    ('¿Qué se entiende por arquitectura de 16, 32 o 64 bits?',
     '<p>El tamaño de la palabra del procesador: el ancho de sus registros de uso general y de la ALU (cuántos bits opera de una vez) y, por lo general, de las direcciones. Una arquitectura de 32 bits direcciona hasta 2³² bytes (4 GB); una de 64 bits, mucho más.</p>'),
    ('En la denominada arquitectura de 16 bits (IA16) mencione los registros de propósito general y los utilizados en las operaciones de direccionamiento de memoria.',
     '<p><b>Generales:</b> AX (acumulador), BX (base), CX (contador), DX (datos), cada uno divisible en dos de 8 bits (AH y AL…). <b>Para direccionar memoria:</b> los de segmento CS, DS, SS y ES; los punteros IP, SP y BP; y los índices SI y DI (BX también se usa como base). La dirección física es segmento × 16 + desplazamiento (20 bits, 1 MB). Además, el registro de banderas.</p>'),
    ('¿Cómo se clasifican las instrucciones de acuerdo a la operación que realizan? Dé un ejemplo de cada una en lenguaje ensamblador.',
     TR(['Tipo', 'Ejemplo'], [['Transferencia de datos', '<code>MOV AX, BX</code> · <code>PUSH AX</code>'], ['Aritméticas', '<code>ADD AX, 5</code> · <code>SUB</code> · <code>INC</code> · <code>MUL</code>'], ['Lógicas', '<code>AND AL, 0Fh</code> · <code>OR</code> · <code>XOR</code> · <code>NOT</code>'],
                              ['Desplazamiento y rotación', '<code>SHL AX, 1</code> · <code>ROR</code>'], ['Comparación', '<code>CMP AX, BX</code>'], ['Control de flujo (ruptura de secuencia)', '<code>JMP</code> · <code>JZ etiqueta</code> · <code>CALL</code> · <code>RET</code> · <code>INT 21h</code>'],
                              ['Entrada/salida', '<code>IN AL, 60h</code> · <code>OUT 43h, AL</code>'], ['Control del procesador', '<code>NOP</code> · <code>HLT</code> · <code>CLC</code>']], izq=(0, 1)), True),
    ('¿Qué características tiene el registro de estado o de código de condiciones? Explique cuándo se activan al menos 3 de sus banderas.',
     '<p>Cada bit es una bandera que la ALU pone según el resultado de la última operación (y algunas de control). Las usan los saltos condicionales.</p>'
     + ul('<b>Z</b> (cero): 1 si el resultado es 0.', '<b>S</b> (signo): copia el bit más significativo del resultado (1 = negativo).', '<b>C</b> (acarreo): 1 si hubo acarreo o préstamo en el bit más significativo (desborde sin signo).',
          '<b>O</b> (overflow): 1 si el resultado con signo no entra (sumar dos positivos y que dé negativo).', '<b>P</b> (paridad), <b>A</b> (acarreo auxiliar), y de control: <b>I</b> (interrupciones habilitadas), <b>D</b> (dirección), <b>T</b> (paso a paso).')),
    ('Explique el ciclo de instrucción de una instrucción de salto incondicional.',
     '<p><code>JMP destino</code>: búsqueda y decodificación como siempre, y en la ejecución se carga la dirección destino en el PC (IP). La próxima búsqueda se hace desde ahí: se rompe la secuencia.</p>'),
    ('Explique el ciclo de instrucción de una instrucción de salto condicional. Dé dos ejemplos.',
     '<p>Igual que el incondicional, pero en la ejecución la UC mira las banderas: si la condición se cumple, carga la dirección destino en el PC; si no, el PC sigue con la instrucción siguiente. Ej.: <code>CMP AX, BX</code> + <code>JE iguales</code> (salta si Z = 1) · <code>DEC CX</code> + <code>JNZ ciclo</code> (salta si Z = 0).</p>'),
    ('¿Cuál es el proceso de ejecución de una llamada a procedimiento o subrutina? ¿Qué diferencias y similitudes tiene con los saltos?',
     '<p><code>CALL</code>: guarda en la <b>pila</b> la dirección de retorno (el PC de la instrucción siguiente; SP − 2) y carga en el PC la dirección del procedimiento. Al terminar, <code>RET</code> saca de la pila la dirección y la vuelve a poner en el PC. <b>Similitud:</b> los dos rompen la secuencia cargando el PC. <b>Diferencia:</b> el salto no guarda por dónde iba ni vuelve; la llamada sí (y se puede anidar).</p>'),
    ('¿Qué diferencias existen entre las arquitecturas CISC y RISC?',
     TR(['CISC', 'RISC'], [['Muchas instrucciones, complejas y de longitud variable', 'Pocas instrucciones, simples y de longitud fija'], ['Varios ciclos por instrucción; unidad de control microprogramada', 'Casi una instrucción por ciclo (segmentación); control cableado'],
                           ['Operan directamente con memoria', 'Load-store: solo LOAD y STORE acceden a memoria; muchos registros'], ['Programas más cortos; ej.: x86', 'Más instrucciones por programa, más simples de ejecutar; ej.: ARM, MIPS']], izq=(0, 1))),
]))

P2.append(('Unidad 5 · El lenguaje ensamblador', [
    ('¿Cuáles son las principales diferencias y similitudes entre un compilador y un intérprete?',
     '<p><b>Similitud:</b> los dos traducen un lenguaje de alto nivel a algo que la máquina ejecuta. <b>Diferencia:</b> el compilador traduce todo el programa de una vez y genera un archivo objeto o ejecutable que después corre solo (más rápido al ejecutar); el intérprete traduce y ejecuta instrucción por instrucción cada vez, sin generar un ejecutable (más lento, pero más flexible para probar y modificar).</p>', True),
    ('¿Cuáles son las entradas y salidas de un ensamblador y cuáles las de un enlazador o linker?',
     ul('<b>Ensamblador:</b> entra el código fuente en lenguaje ensamblador (.asm); sale el archivo objeto en código de máquina (.obj), con las referencias externas sin resolver.',
        '<b>Enlazador:</b> entran uno o más archivos objeto y bibliotecas (.lib); resuelve las referencias entre ellos y sale el ejecutable (.exe, .com).'), True),
    ('¿Qué funciones realiza un cargador o loader?',
     '<p>Es la parte del sistema operativo que lleva el ejecutable del disco a la memoria principal: le asigna memoria, ajusta (reubica) las direcciones según dónde quedó, inicializa los registros (segmentos, pila) y le pasa el control a la primera instrucción.</p>', True),
    ('Mencione y explique los modos de direccionamiento de la arquitectura de 16 bits. Dé un ejemplo con una operación aritmética para cada uno.',
     TR(['Modo', 'Dónde está el operando', 'Ejemplo'], [['Inmediato', 'En la misma instrucción', '<code>ADD AX, 5</code>'], ['Registro', 'En un registro', '<code>ADD AX, BX</code>'], ['Directo', 'En memoria, en la dirección que da la instrucción', '<code>ADD AX, [2000]</code>'],
                                                 ['Indirecto por registro', 'En memoria, en la dirección que hay en un registro', '<code>ADD AX, [SI]</code>'], ['Relativo a base', 'Base (BX o BP) + desplazamiento', '<code>ADD AX, [BX + 4]</code>'],
                                                 ['Indexado', 'Índice (SI o DI) + desplazamiento', '<code>ADD AX, [SI + 10]</code>'], ['Base + índice', 'Base + índice (+ desplazamiento)', '<code>ADD AX, [BX + SI + 5]</code>'], ['Implícito', 'Lo da el código de operación', '<code>INC</code>, <code>CLC</code>, <code>NOP</code>']], izq=(0, 1, 2)), True),
]))

P2.append(('Unidad 6 · Buses', [
    ('¿Qué es un bus y cómo está formado?',
     '<p>Un camino de comunicación <b>compartido</b> que une los componentes (CPU, memoria, E/S). Está formado por un conjunto de líneas (pistas o conductores), cada una lleva un bit (dos valores lógicos), más el protocolo que dice cómo se usa.</p>', True),
    ('En la clasificación de los buses según su función, explique la función de cada uno de ellos.',
     ul('<b>De direcciones</b> (unidireccional, sale de la CPU): indica la posición de memoria o el puerto con que se quiere operar.', '<b>De datos</b> (bidireccional): transporta los datos y las instrucciones.',
        '<b>De control:</b> líneas individuales con distintas funciones: lectura/escritura, reloj, pedidos de interrupción y de DMA, reset, señales de sincronización.'), True),
    ('¿Qué importancia tiene o qué determina el número de líneas en los buses de datos y de direcciones?',
     '<p>Las líneas del <b>bus de datos</b> dicen cuántos bits se transfieren a la vez (y pesan en el rendimiento). Las del <b>bus de direcciones</b> determinan la memoria máxima direccionable: con n líneas, 2<sup>n</sup> posiciones (20 líneas → 1 MB; 32 → 4 GB).</p>'),
    ('¿Qué diferencia hay entre un bus paralelo y uno serie?',
     '<p>El <b>paralelo</b> manda varios bits a la vez, uno por línea: muchos conductores, problemas de sincronización y de interferencia entre líneas a alta frecuencia. El <b>serie</b> manda los bits de a uno por la misma línea: menos conductores y se puede llegar a frecuencias mucho más altas (USB, SATA, PCI Express).</p>'),
    ('¿Qué es una transacción y qué significado tiene cada fase? ¿Cuáles son las principales operaciones que se llevan a cabo en un bus?',
     '<p>Una transacción es una operación completa en el bus entre un maestro (el que la inicia) y un esclavo. Fases: 1) <b>arbitraje</b> (el maestro obtiene el bus), 2) <b>direccionamiento</b> (pone la dirección y el tipo de operación), 3) <b>transferencia</b> del dato y 4) <b>confirmación</b> o fin. Operaciones típicas: lectura y escritura de memoria, lectura y escritura de E/S, reconocimiento de interrupción y transferencias en bloque (ráfaga).</p>'),
    ('¿Qué diferencia hay entre un bus síncrono y uno asíncrono?',
     '<p><b>Síncrono:</b> todo se coordina con una señal de reloj común: cada fase dura un número fijo de ciclos (simple y rápido, pero todos van al ritmo del más lento). <b>Asíncrono:</b> sin reloj; cada paso se confirma con señales de control (handshaking): se adapta a dispositivos de distintas velocidades, con lógica más compleja.</p>'),
    ('¿Por qué es necesario el arbitraje en algunos buses?',
     '<p>Porque cuando hay varios maestros (CPU, controlador de DMA, otros procesadores) que pueden querer usar el bus a la vez, y solo uno puede tenerlo por vez. El árbitro decide quién lo usa (por prioridad o por turnos), en forma centralizada o distribuida.</p>'),
    ('¿Qué se entiende por ancho de banda, de qué depende y en qué unidades se mide?',
     '<p>La cantidad de información que el bus puede transferir por unidad de tiempo. Depende del <b>ancho</b> del bus (bits por transferencia), de la <b>frecuencia</b> y de las transferencias por ciclo (DDR = 2). Ancho de banda = frecuencia × bits / 8, en <b>bytes por segundo</b> (MB/s, GB/s). Ej.: 100 MHz × 64 bits / 8 = 800 MB/s.</p>'),
    ('¿Por qué razón se establece una jerarquía de buses y cuál es el elemento principal para establecerla?',
     '<p>Porque si todos los dispositivos compartieran un solo bus, los lentos frenarían a los rápidos y habría mucho retardo y congestión. Se arma una jerarquía: bus local o del procesador, bus de memoria, bus de expansión de alta velocidad y bus para los periféricos lentos. El elemento que los vincula es el <b>puente</b> (chipset: north bridge y south bridge, hoy el controlador de memoria y el PCH).</p>'),
]))

P2.append(('Unidad 6 · Entrada/salida', [
    ('¿Por qué es necesario el subsistema de E/S?',
     '<p>Porque los periféricos son muy distintos entre sí (en velocidad, formato de datos, señales y electrónica) y mucho más lentos que la CPU y la memoria. El módulo de E/S hace de intermediario: adapta, sincroniza y le da a la CPU una forma uniforme de comunicarse con cada uno.</p>', True),
    ('¿Cuáles son las funciones que cumple dicho subsistema?',
     ul('<b>Transferencia</b> de datos entre los periféricos y la CPU o la memoria (con buffers).', '<b>Direccionamiento:</b> seleccionar el dispositivo con el que se opera.', '<b>Sincronización:</b> adaptar las velocidades (las transferencias son asíncronas).',
        'Control y temporización, comunicación con la CPU (comandos y estado) y detección de errores.'), True),
    ('¿Qué son los puertos? ¿Qué tipos de registros hay en los módulos o interfaces de E/S y qué funciones cumplen?',
     '<p>Los <b>puertos</b> son los registros de la interfaz que la CPU lee o escribe para comunicarse con el periférico. Pueden ser de lectura, de escritura o de lectura-escritura:</p>'
     + ul('<b>De datos:</b> el dato que se transfiere entre el periférico y la CPU o la memoria.', '<b>De estado:</b> banderas con el estado del dispositivo (listo, ocupado, error).', '<b>De comando o control:</b> las órdenes y el modo de operación del periférico.'), True),
    ('¿Cuáles son las formas de direccionamiento de las unidades de E/S? ¿Cómo se denominan?',
     '<p><b>E/S aislada</b> (mapeada en un espacio de E/S separado): los puertos tienen su propio espacio de direcciones y se usan instrucciones especiales <code>IN</code> y <code>OUT</code>, con una línea de control que distingue memoria de E/S (x86). <b>E/S mapeada en memoria:</b> los puertos ocupan direcciones de memoria y se usan las instrucciones comunes (<code>MOV</code>), restando espacio a la memoria.</p>'),
    ('¿Cómo se sincronizan las transferencias en una transmisión asíncrona?',
     '<p>Sin reloj común: el emisor y el receptor se coordinan con señales de control. En una transmisión serie asíncrona cada carácter va encuadrado con un <b>bit de inicio</b> y uno o más <b>bits de parada</b> (y opcionalmente paridad), a una velocidad acordada. En paralelo se usa <b>handshaking</b> o un pulso de strobe.</p>'),
    ('Explique qué se entiende por handshaking. Dé un ejemplo.',
     '<p>«Apretón de manos»: un diálogo con dos señales de control en el que cada paso se confirma. Ej.: el emisor pone el dato y activa <i>dato válido</i> (strobe); el receptor lo toma y responde con <i>dato recibido</i> (acknowledge); el emisor baja su señal y recién ahí manda el siguiente. Así lo hace la interfaz Centronics de la impresora (STROBE, ACK y BUSY).</p>'),
    ('¿Cuáles son los métodos de control de las transferencias de datos en las operaciones de E/S? Explique brevemente cada uno.',
     ul('<b>E/S programada</b> (por encuesta o polling): la CPU pregunta una y otra vez el estado del periférico hasta que está listo. Simple, pero desperdicia tiempo de CPU.',
        '<b>Por interrupciones:</b> la CPU sigue con lo suyo y el periférico le avisa con una interrupción cuando está listo; recién ahí la CPU transfiere el dato.',
        '<b>Por acceso directo a memoria (DMA):</b> un controlador de DMA transfiere bloques enteros entre el periférico y la memoria sin pasar por la CPU, que solo inicia la operación y recibe una interrupción al final.')),
    ('¿Qué se entiende por interrupción? ¿Cómo se clasifican?',
     '<p>Una señal que hace que la CPU suspenda lo que está haciendo, ejecute una rutina de servicio y después vuelva al programa donde estaba. Se clasifican en: <b>de hardware externas</b> (de los periféricos; enmascarables, por la línea INTR, o no enmascarables, NMI), <b>internas o excepciones</b> (las genera la CPU: división por cero, código inválido) y <b>de software</b> (instrucción <code>INT n</code>, para pedir servicios al sistema operativo o la BIOS, como <code>INT 21h</code>).</p>'),
    ('Describa el procedimiento de atención de una interrupción o ciclo de interrupción.',
     '<p>1) El dispositivo pide la interrupción. 2) La CPU termina la instrucción en curso y, si están habilitadas, la reconoce. 3) Guarda en la pila las banderas y la dirección de retorno (CS e IP). 4) Deshabilita otras interrupciones. 5) Obtiene el número de la interrupción y busca en la <b>tabla de vectores</b> la dirección de la rutina. 6) Ejecuta la rutina de servicio. 7) Con <code>IRET</code> recupera de la pila el PC y las banderas y sigue con el programa.</p>'),
    ('¿Qué funciones cumple el Controlador de Interrupciones?',
     '<p>(El PIC, como el 8259.) Recibe los pedidos de varios dispositivos por líneas separadas, los <b>prioriza</b>, los <b>enmascara</b> si hace falta, le pide la interrupción a la CPU por una sola línea (INTR) y, cuando la CPU la reconoce, le entrega el número o vector del dispositivo. Se pueden poner varios en cascada.</p>'),
    ('¿Qué se entiende por interrupciones vectorizadas?',
     '<p>Las que, al ser reconocidas, entregan a la CPU un número (vector) que identifica al dispositivo; ese número es el índice en la tabla de vectores de interrupción, donde está la dirección de su rutina de servicio. Así la CPU salta directo a la rutina correcta sin tener que preguntar a cada dispositivo quién fue (como en la encuesta).</p>'),
    ('¿Qué se entiende por acceso directo a memoria? ¿Cuáles son sus ventajas y desventajas?',
     '<p>Una técnica en la que un <b>controlador de DMA</b> transfiere bloques de datos entre un periférico y la memoria sin la CPU: la CPU le indica la dirección, la cantidad y el sentido, el DMA toma el bus (por ráfagas o robando ciclos) y al terminar avisa con una interrupción. <b>Ventajas:</b> transferencias rápidas de mucho volumen y la CPU queda libre. <b>Desventajas:</b> hardware adicional y competencia por el bus con la CPU (que puede tener que esperar).</p>'),
    ('Explique la E/S a través del puerto paralelo (interfaz Centronics).',
     '<p>El puerto paralelo de las impresoras: manda los 8 bits de un byte a la vez por 8 líneas de datos, con un conector de 25 o 36 pines. Usa handshaking: la PC pone el dato y da un pulso de <b>STROBE</b>; la impresora responde con <b>ACK</b> cuando lo tomó y mantiene <b>BUSY</b> mientras está ocupada; además hay líneas de estado (sin papel, error, seleccionada). En la PC se maneja con tres puertos: de datos, de estado y de control.</p>'),
    ('¿Cómo está compuesto el subsistema de video?',
     '<p>La <b>placa o controlador de video</b> (GPU, que hace los cálculos gráficos), la <b>memoria de video</b> (el frame buffer, con el color de cada píxel), el conversor y la interfaz de salida (VGA analógica, o DVI, HDMI y DisplayPort digitales) y el <b>monitor</b>. La resolución, la profundidad de color y la frecuencia de refresco determinan cuánta memoria y ancho de banda hacen falta.</p>'),
    ('Mencione qué partes componen un monitor LCD y cómo funciona.',
     '<p>Una <b>retroiluminación</b> (luz de fondo, hoy LED), dos <b>filtros polarizadores</b> cruzados, entre ellos la capa de <b>cristal líquido</b>, una matriz de transistores (TFT) que controla cada subpíxel y <b>filtros de color</b> rojo, verde y azul. Con la tensión de cada celda, los cristales giran más o menos la luz polarizada y dejan pasar más o menos luz; mezclando los tres subpíxeles se forma cada color.</p>'),
    ('Explique las partes que componen una impresora.',
     '<p>El <b>mecanismo de impresión</b> (el cabezal o el tambor, según el tipo), el <b>arrastre del papel</b> (rodillos, bandejas), el <b>carro o sistema de desplazamiento</b> del cabezal, la <b>electrónica de control</b> con su memoria (buffer) y la <b>interfaz</b> con la PC (paralela, USB, red), además de los consumibles: cinta, tinta o tóner.</p>'),
    ('Describa cómo se forma la impresión en una impresora matricial, de inyección de tinta y láser.',
     ul('<b>Matricial</b> (de impacto): un cabezal con una matriz de agujas golpea una cinta entintada contra el papel; cada carácter se forma con puntos. Ruidosa, pero imprime copias con papel carbónico.',
        '<b>Inyección de tinta:</b> el cabezal lanza gotitas de tinta por pequeñas boquillas, calentándolas (burbuja térmica) o con un cristal piezoeléctrico.',
        '<b>Láser:</b> un láser «dibuja» la página con carga eléctrica sobre un tambor fotosensible; el tóner se pega a las zonas cargadas, pasa al papel y un fusor lo fija con calor y presión.')),
]))

CUENTAS = '''<h2>Las cuentas que se toman</h2>
<div class="cuentas">
<p><b>Contador de n bits:</b> n flip-flops; cuenta hasta 2<sup>n</sup> − 1 (módulo 2<sup>n</sup>). Para un módulo M hacen falta n = ⌈log₂ M⌉ flip-flops.</p>
<p><b>Memoria:</b> con n líneas de dirección y palabras de m bits, capacidad = 2<sup>n</sup> × m bits. Para armar una memoria de A × B con chips de a × b: (A/a) × (B/b) chips.</p>
<p><b>Ancho de banda:</b> frecuencia × ancho del bus en bits / 8 × transferencias por ciclo (2 en DDR) = bytes por segundo. Ej.: DDR a 200 MHz, 64 bits → 200 · 10⁶ × 64 / 8 × 2 = 3,2 GB/s.</p>
<p><b>Disco:</b> capacidad = cilindros × caras × sectores por pista × bytes por sector. Latencia rotacional media = media vuelta = 0,5 × 60 / rpm (15 000 rpm → 4 ms por vuelta → 2 ms). Tiempo de acceso medio = búsqueda + latencia + transferencia (+ controladora).</p>
<p><b>Monitor:</b> frecuencia horizontal = líneas horizontales × frecuencia vertical. Memoria de video = resolución horizontal × vertical × bits por píxel / 8.</p>
</div>'''


def doc_p2():
    total = sum(len(ps) for _, ps in P2)
    mias = sum(1 for _, ps in P2 for p in ps if len(p) > 2 and p[2])
    h = f'''<div class="cab"><small>Arquitectura de Computadoras · 2º parcial</small><h1>Preguntas de repaso, con las respuestas</h1>
      <p>Las {total} preguntas de la cátedra para el 2º parcial, cada una con su respuesta abajo, por unidad</p></div>
    <div class="intro"><p>La cátedra dio dos listas que se repetían casi enteras («preguntas de repaso» y la de autoevaluación por unidad): acá están juntas, sin repetir, ordenadas por unidad.</p>
      <p>Las {mias} marcadas <span class="mio">DE MIS RESÚMENES</span> salen de mis resúmenes de las unidades 3, 4 y 5 (pasadas en limpio y cortas); las demás, de la teoría. Al final, las cuentas que se toman.</p>
      <p>Para practicar con corrección al instante está el quiz del 2º parcial (en Parciales).</p></div>'''
    n = 0
    for titulo, ps in P2:
        h += f'<h2>{titulo}</h2>'
        for p in ps:
            n += 1
            h += qa(n, p[0], p[1], len(p) > 2 and p[2])
    return h + CUENTAS


# ───────────────────────── Armado ─────────────────────────
def a_pdf_crudo(cuerpo, destino):
    html = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cuerpo}</body></html>'
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'doc.html'); open(h, 'w', encoding='utf-8').write(html)
        subprocess.run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino}', 'file://' + h], check=True, capture_output=True)


def terminar(d, destino, pie, titulo):
    import pymupdf
    for i, pag in enumerate(d):
        r = pag.rect
        pag.insert_text((40, r.height - 22), pie, fontsize=6.5, color=(.39, .45, .55))
        t = f'{i + 1} / {len(d)}'
        pag.insert_text((r.width - 40 - pymupdf.get_text_length(t, fontsize=6.5), r.height - 22), t, fontsize=6.5, color=(.39, .45, .55))
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
    d.del_xml_metadata()
    d.save(destino, garbage=4, deflate=True)
    return len(d)


def main():
    import pymupdf
    with tempfile.TemporaryDirectory() as tmp:
        a, b = os.path.join(tmp, 'a.pdf'), os.path.join(tmp, 'b.pdf')
        a_pdf_crudo(doc_p1_a(), a); a_pdf_crudo(doc_p1_b(), b)
        d = pymupdf.open(a)
        mias = pymupdf.open(FUENTE_U2)
        for p in mias:   # mis hojas van en A4, igual que las demás
            nueva = d.new_page(width=595.28, height=841.89)
            nueva.show_pdf_page(pymupdf.Rect(20, 16, 575.28, 808), mias, p.number)   # deja lugar al pie
        d.insert_pdf(pymupdf.open(b))
        destino = os.path.join(MAT, 'p1', 'teorico', 'cuestionario-con-respuestas.pdf')
        n = terminar(d, destino, 'Arquitectura de Computadoras · 1º parcial · cuestionario de la cátedra con las respuestas', 'ACO · Cuestionario del 1º parcial con respuestas')
        print(os.path.relpath(destino, RAIZ), n, 'páginas')
        c = os.path.join(tmp, 'c.pdf'); a_pdf_crudo(doc_p2(), c)
        destino = os.path.join(MAT, 'p2', 'teorico', 'preguntas-de-repaso-con-respuestas.pdf')
        n = terminar(pymupdf.open(c), destino, 'Arquitectura de Computadoras · 2º parcial · preguntas de repaso con las respuestas', 'ACO · Preguntas de repaso del 2º parcial con respuestas')
        print(os.path.relpath(destino, RAIZ), n, 'páginas,', sum(len(ps) for _, ps in P2), 'preguntas')


if __name__ == '__main__':
    main()
