#!/usr/bin/env python3
"""Lógica y Estructuras Discretas (LED): los parciales que se rindieron en el aula virtual, «en papel».
  · Recuperatorio del 1º parcial (26/07/2023).
  · 2º parcial (01/07/2023), temas A, B y C: tres juegos de preguntas distintos del mismo parcial.
Se rehace cada página como se ve en el campus: el bloque de cada pregunta («Pregunta N», «Puntúa como 1,00»), las
opciones con su cuadradito o su círculo, los desplegables, los casilleros y las tablas para completar. Encima va la
resolución a mano: la cruz en el cuadradito de las correctas, el círculo en la opción correcta y lo que se completa,
escrito adentro de cada casillero. No van los datos del intento ni la corrección del campus. Cuando la respuesta que
dio por buena el campus estaba mal, va directamente la correcta. Abajo, después de la línea punteada, el desarrollo
de lo que no entra en los casilleros. Cada examen es una sola página del alto que haga falta.
Las figuras son las de la cátedra (quiz/img/led/). Las tablas y cuentas se comprueban al correr el script.
Salida: material/logica-y-estructuras-discretas/p1/parciales/recuperatorio-1-parcial-2023-resuelto.pdf
        material/logica-y-estructuras-discretas/p2/parciales/parcial-2-2023-temas-a-b-c-resuelto.pdf
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/led_campus.py
"""
import itertools, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ssl_papel as SP             # noqa: E402
from aed_parciales import CSS_AV   # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'logica-y-estructuras-discretas')
IMG = os.path.join(RAIZ, 'quiz', 'img', 'led')

CSS = """
.av p { text-align: left; }
.av .sel1 { margin: 6pt 0 2pt; }
.av .opc div { grid-template-columns: 15pt 15pt 1fr; }
.av .opc.sin div { grid-template-columns: 15pt 1fr; }
.av .chk { width: 9pt; height: 9pt; border: .8pt solid #6a737b; border-radius: 1.5pt; margin-top: 2.5pt; position: relative; background: #fff; }
.av .chk .x { position: absolute; left: -1pt; top: -9pt; font-family: Mano; color: #1d4ed8; font-size: 19pt; font-weight: 700; line-height: 1; }
.av .sel, .av .inp { display: inline-block; vertical-align: middle; position: relative; min-width: 46pt; height: 19pt; border: .8pt solid #8f959e;
  border-radius: 3pt; background: #fff; padding: 0 16pt 0 6pt; margin: 1.5pt 2pt; box-sizing: border-box; text-align: left; }
.av .inp { padding-right: 6pt; }
.av .sel::after { content: '▾'; position: absolute; right: 4pt; top: 2pt; color: #6a737b; font-size: 9pt; }
.av .sel .mano, .av .inp .mano { margin: 0; font-size: 14.5pt; line-height: 18pt; white-space: nowrap; display: inline-block; }
.av .fichas { margin: 6pt 0 2pt; } .av .ficha { display: inline-block; border: .8pt solid #555; border-radius: 2pt; padding: 1pt 9pt; margin: 2pt 4pt 2pt 0; background: #fff; font-size: 9pt; }
.av table.mt { border-collapse: collapse; margin: 5pt 0; font-size: 8.8pt; background: #fff; }
.av table.mt th, .av table.mt td { border: .7pt solid #8f959e; padding: 2pt 5pt; text-align: center; vertical-align: middle; }
.av table.mt th { font-weight: 700; }
.av table.mt td .sel { min-width: 34pt; margin: 0; }
.av table.sinborde td { border: none; text-align: left; padding: 2pt 6pt 2pt 0; }
.av .fig { display: block; margin: 6pt 0; background: #fff; }
.av .lin { display: block; margin: 3pt 0; }
.av .f { font-family: 'Times New Roman', serif; font-size: 12pt; }
.av .ov { display: inline-block; border-top: .8pt solid #111; padding-top: 1.3pt; line-height: 1.05; }
.av .rec .inp { min-width: 15pt; padding: 0 3pt; margin: 1.5pt 1pt; text-align: center; }
.av .rec .inp .mano { font-size: 14pt; }
.dev .c .mano { margin: 2pt 0; }
.dev table.t { font-size: 9pt; }
"""

E_ = lambda s: s


# ───────────────────────── piezas de la página del campus ─────────────────────────
def q(n, cuerpo, pts='1,00'):
    return (f'<div class="que"><div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Puntúa como {pts}</div></div>'
            f'<div class="cont">{cuerpo}</div></div>')


def checks(ops, ok, letras='sin'):
    """«Seleccione una o más de una»: cuadraditos; la cruz a mano en las correctas"""
    h = '<div class="sel1">Seleccione una o más de una:</div><div class="opc' + (' sin' if letras == 'sin' else '') + '">'
    for i, o in enumerate(ops):
        x = '<span class="x">X</span>' if i in ok else ''
        let = '' if letras == 'sin' else f'<span>{i + 1 if letras == "num" else chr(97 + i)}.</span>'
        h += f'<div><span class="chk">{x}</span>{let}<span>{o}</span></div>'
    return h + '</div>'


def radios(ops, ok, letras='abc', titulo='Seleccione una:'):
    """«Seleccione una»: el círculo lleno y la letra encerrada a mano"""
    h = f'<div class="sel1">{titulo}</div><div class="opc' + (' sin' if letras == 'sin' else '') + '">'
    for i, o in enumerate(ops):
        r = f'<span class="radio{" si" if i == ok else ""}"></span>'
        if letras == 'sin':
            h += f'<div>{r}<span>{"<span class=circ>" + o + "</span>" if i == ok and len(o) < 60 else o}</span></div>'
        else:
            let = chr(97 + i) + '.'
            h += f'<div>{r}<span>{"<span class=circ>" + let + "</span>" if i == ok else let}</span><span>{o}</span></div>'
    return h + '</div>'


def sel(v, w=None):
    st = f' style="min-width:{w}pt"' if w else ''
    return f'<span class="sel"{st}><span class="mano">{v}</span></span>'


def inp(v, w=None):
    st = f' style="min-width:{w}pt"' if w else ''
    return f'<span class="inp"{st}><span class="mano">{v}</span></span>'


def fichas(palabras):
    return '<div class="fichas">' + ''.join(f'<span class="ficha">{p}</span>' for p in palabras) + '</div>'


def fig(nombre, ancho):
    return f'<img class="fig" src="file://{IMG}/{nombre}" style="width:{ancho}pt" alt="">'


def mt(cab, filas, clase='mt'):
    h = f'<table class="{clase}">'
    if cab: h += '<tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas: h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'


def nota(t):
    return f'<div class="mano it">{t}</div>'


def pagina(miga, titulo, fecha, bloques, dev):
    return (f'<div class="av"><div class="miga">Página Principal / Mis cursos / LED (2023) / {miga} / <span>{titulo}</span></div>'
            f'<h1>{titulo}</h1><div class="fecha">{fecha}</div>' + ''.join(bloques) + '</div>' + dev)


def desarrollo(titulo, filas):
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{titulo}</span></div><div class="filas">'
    for n, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">1,00</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


VF = (True, False)
L = {True: 'V', False: 'F'}
imp = lambda a, b: (not a) or b
F3 = list(itertools.product(VF, VF, VF))
F2 = list(itertools.product(VF, VF))
B3 = list(itertools.product((0, 1), repeat=3))


# ───────────────────────── 1º parcial · recuperatorio ─────────────────────────
def recuperatorio():
    b = []
    b.append(q(1, '<p>Sea <b>A</b> un conjunto finito y sean <b>3</b> subconjuntos de <b>A</b>: <b>B</b>, <b>C</b> y <b>D</b> que entre los tres contienen todos los elementos de <b>A</b>. '
                  'Sabiendo que <b>D</b> es un subconjunto propio de <b>C</b> y la intersección entre <b>B</b> y <b>C</b> es el conjunto vacío ¿Cuáles de las siguientes afirmaciones son '
                  '<mark>verdaderas</mark> respecto de las relaciones entre estos 4 conjuntos?</p>' +
                  checks(['La intersección entre B y D es el conjunto vacío.', '(B, D) es una partición de A', 'La cardinalidad de la unión de B y C es igual a la cardinalidad de A',
                          '(B, C) es una partición de A', 'La cardinalidad de D es igual a la cardinalidad de C'], {0, 2, 3}, 'num') +
                  nota('D ⊂ C → B ∪ C ∪ D = B ∪ C = A, con B ∩ C = ∅')))
    b.append(q(2, '<p>El principio de ' + sel('No contradicción', 96) + ' establece que dadas dos proposiciones ' + sel('contradictorias', 86) +
                  ' entre si, no pueden ser ambas verdaderas.</p><p>El principio de ' + sel('Tercero Excluido', 96) + ' dice que dos proposiciones contradictorias entre si no pueden ser ambas ' +
                  sel('falsas', 60) + '</p><p>El principio de ' + sel('Identidad', 80) + ' establece que toda ' + sel('proposición', 80) + ' es idéntica sólo a sí misma</p>' +
                  fichas(['No contradicción', 'Tercero Excluido', 'Identidad', 'contradictorias', 'no contradictorias', 'equivalentes', 'opuestas', 'falsas', 'verdaderas', 'proposición'])))
    b.append(q(3, '<p>Dada una <b>relación de equivalencia <i>R</i></b> definida sobre un conjunto finito y no vacío <b>A</b>, indique las afirmaciones que considere <mark>correctas</mark>:</p>' +
                  checks(['La clase de equivalencia de un elemento <b>a</b> de <b>A</b> es un subconjunto de A.', 'Las clases de equivalencia de dos elementos distintos <b>a</b> y <b>b</b> de <b>A</b>, son siempre disjuntas.',
                          'La familia formada por todas las clases de equivalencia de elementos de <b>A</b>, es una partición de <b>A</b>.', 'Una clase de equivalencia de algún elemento de <b>A</b> puede ser vacía.',
                          'Pueden existir elementos <b>a</b> y <b>b</b> en <b>A</b> cuyas clases de equivalencia no sean disjuntas.'], {0, 2, 4}) +
                  nota('si a R b, [a] = [b]: no son disjuntas')))
    b.append(q(4, '<p>Dadas dos clases <b>A</b> y <b>B</b>, sobre las cuales podemos definir proposición categóricas, ¿Cuál de ellas (Proposiciones Categóricas) indican que <b>A</b> y <b>B</b> son <mark>disjuntas</mark>?:</p>' +
                  checks(['Proposiciones particulares afirmativas', 'Proposiciones particulares negativas', 'Proposiciones universales negativas', 'Proposiciones universales afirmativas'], {2}, 'abc') +
                  nota('«ningún A es B»: ∀x: x ∈ A → x ∉ B')))
    U, A_, B_, C_ = set('abcdefghij'), set('abefg'), set('bcde'), set('ahij')
    assert (U - C_) - (A_ & B_) == set('cdfg') and (A_ | B_) - (B_ & C_) == set('abcdefg')
    b.append(q(5, '<p>Dados los siguientes conjuntos: &nbsp;<b>U</b> = { a,b,c,d,e,f,g,h,i,j } &nbsp; <b>Ø</b> = { }<br><b>A</b> = { a,b,e,f,g } &nbsp; <b>B</b> = { b,c,d,e} &nbsp; <b>C</b> = { a,h,i,j }</p>'
                  '<p><mark>Expresar por enumeración</mark> el resultado de las siguientes operaciones:</p>' +
                  mt(None, [['~ C - ( A ∩ B ) =', inp('{ c, d, f, g }', 110)], ['Ø ∩ (A ∩ B) =', inp('{ } = Ø', 110)], ['( A U B ) - ( B ∩ C) =', inp('{ a, b, c, d, e, f, g }', 110)]], 'mt sinborde')))
    filas6 = [('p, p → q ∴ q', 'Modus ponens'), ('p → q , ¬p ∴ ¬q', 'No es regla de inferencia'), ('p → q , ¬q ∴ ¬p', 'Modus tollens'),
              ('p → q, q ∴ p', 'No es regla de inferencia'), ('p → q , q → r ∴ r → p', 'No es regla de inferencia'), ('p → q , q → r ∴ p → r', 'Silogismo hipotético')]
    b.append(q(6, '<p>Indique el <mark>nombre de las reglas de inferencia</mark> que corresponden a las expresiones simbólicas dadas:</p>' +
                  mt(None, [[f'<b>{e}</b>', sel(v, 150)] for e, v in filas6])))
    filas7 = [('No es cierto que: {a,u} ⊂ A', 'F'), ('{ {a} } ⊂ A', 'V'), ('Ø ⊂ A', 'V'), ('{a, i} ∈ A', 'F'), ('{a,u,e} ⊂ U', 'V'), ('{o} ⊂ A', 'F'), ('{a} ∈ A', 'V'), ('a ∈ A', 'V')]
    b.append(q(7, '<p>Dado los conjuntos <b>U</b> = {x / x es una vocal del alfabeto español} &nbsp; <b>Ø</b> ={ } &nbsp; <b>A</b> = { a, u, {e, i}, e, i, {a}, {o}}.</p>'
                  '<p>Establecer el <mark>valor de verdad</mark> ( <b>V</b> (verdadero) o <b>F</b> (Falso) ) de las siguientes expresiones:</p>' +
                  mt(None, [[e, sel(v, 40)] for e, v in filas7], 'mt sinborde') + nota('o no es elemento de A (lo es {o}); {a, i} tampoco')))
    t8 = [[L[p], L[qq], sel(L[p and not qq], 30), sel(L[imp(p, qq)], 30), sel(L[(p and not qq) and imp(p, qq)], 30)] for p, qq in F2]
    assert not any((p and not qq) and imp(p, qq) for p, qq in F2)
    b.append(q(8, '<p>Dada la siguiente proposición compuesta: <b>P: (p^~q)^(p→q)</b> &nbsp;completar su tabla de verdad e indicar si es <mark>tautología, contradicción o contingencia</mark>.</p>' +
                  mt(['p', 'q', 'p^~q', 'p→q', '(p^~q)^(p→q)'], t8) + '<p><u>Rta:</u> <b>P</b> es una : ' + sel('CONTRADICCIÓN', 100) + '</p>'))
    # 9: columnas 1 a 4 y 7 a 10 vienen dadas (con errores en la 7 y en la 10); se completan la 5 y la 6
    dadas7 = ['V', 'V', 'F', 'F', 'V', 'F', 'F', 'F']; dadas8 = ['V', 'F', 'F', 'F', 'V', 'F', 'F', 'F']
    dadas9 = ['F', 'F', 'F', 'F', 'V', 'F', 'F', 'V']; dadas10 = ['V', 'V', 'V', 'F', 'V', 'V', 'V', 'F']
    c7 = [L[qq == (p or r)] for p, qq, r in F3]
    assert [i for i in range(8) if c7[i] != dadas7[i]] == [7]
    assert dadas8 == [L[qq and r] for p, qq, r in F3]
    c10 = [L[imp(a == 'V', qq and r)] for a, (p, qq, r) in zip(dadas9, F3)]
    assert [i for i in range(8) if c10[i] != dadas10[i]] == [3]
    t9 = [[L[p], L[qq], L[r], L[not qq], sel(L[imp(p, not qq)], 26), sel(L[p or r], 26), dadas7[i], dadas8[i], dadas9[i], f'<b>{dadas10[i]}</b>'] for i, (p, qq, r) in enumerate(F3)]
    b.append(q(9, '<p>Teniendo en cuenta la tabla de verdad del siguiente razonamiento,</p><p class="f" style="line-height:1.3"><b>P<sub>1</sub>: p → ~q<br><u>P<sub>2</sub>: q ↔ (p ∨ r)</u><br>Q: &nbsp;q ∧ r</b></p>'
                  '<p>Complete la tabla de verdad con <b>V</b> o <b>F</b></p>' +
                  mt(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], [['<b>p</b>', '<b>q</b>', '<b>r</b>', '<b>~q</b>', '<b>p → ~q</b>', '<b>p ∨ r</b>', '<b>q ↔ (p ∨ r)</b>', '<b>q ∧ r</b>', '<b>P1 ∧ P2</b>', '<b>(P1 ∧ P2) → Q</b>']] + t9) +
                  '<p>Indique según corresponda:</p>'
                  '<p>Seleccione de las siguientes operaciones, cuál corresponde a la columna 9? ' + sel('(p → ~q) ∧ (q ↔ (p ∨ r))', 150) + '</p>'
                  '<p>El bicondicional que está en la <u>columna 7</u> es correcto o tiene algún error en los valores que muestra? ' + sel('Error en fila 8', 86) + '</p>'
                  '<p>La conjunción que está en la <u>columna 8</u> es correcto o tiene algún error en los valores que muestra? ' + sel('Correcto', 86) + '</p>'
                  '<p>El condicional que está en la <u>columna 10</u> es correcto o tiene algún error en los valores que muestra? ' + sel('Error en fila 4', 86) + ' <span class="mano" style="display:inline">(sigue atrás)</span></p>'))
    P1 = lambda p, qq: imp(p, qq); P2 = lambda p, qq: imp(not p, not qq)
    assert all((P1(p, qq) == P2(p, qq)) == (qq == p) for p, qq in F2) and all(P1(p, qq) or P2(p, qq) for p, qq in F2)
    b.append(q(10, '<p>Sean <b>P<sub>1</sub>: p→q</b> &nbsp;y &nbsp;<b>P<sub>2</sub></b> la proposición <b>contraria de P<sub>1</sub></b>. Indique las <mark>opciones correctas</mark>:</p>' +
                   checks(['P<sub>1</sub> ↔ P<sub>2</sub> ≡ q ↔ p', 'P<sub>1</sub> ∧ P<sub>2</sub> es una tautología', 'P<sub>1</sub> ∧ P<sub>2</sub> es una contradicción', 'P<sub>1</sub> ∨ P<sub>2</sub> es una contingencia',
                           'P<sub>1</sub> ∧ P<sub>2</sub> es una contingencia', 'P<sub>1</sub> ∨ P<sub>2</sub> es una tautología'], {0, 4, 5}, 'abc') +
                   nota('P<sub>2</sub>: ~p → ~q ≡ q → p, así que P<sub>1</sub> ∧ P<sub>2</sub> ≡ p ↔ q')))
    c9 = [L[imp(p, not qq) and (qq == (p or r))] for p, qq, r in F3]
    c10b = [L[imp(x == 'V', qq and r)] for x, (p, qq, r) in zip(c9, F3)]
    assert c10b == ['V'] * 7 + ['F']
    dev = desarrollo('Parcial 1 - Recuperatorio · 26/07/2023', [
        (9, '<p>Columnas 7, 9 y 10 corregidas (en <b>negrita</b> lo que cambia):</p>' +
            mt(['p', 'q', 'r', '7: q ↔ (p ∨ r)', '9: P1 ∧ P2', '10: (P1 ∧ P2) → Q'],
               [[L[p], L[qq], L[r], f'<b>{c7[i]}</b>' if c7[i] != dadas7[i] else c7[i], f'<b>{c9[i]}</b>' if c9[i] != dadas9[i] else c9[i], f'<b>{c10b[i]}</b>' if c10b[i] != dadas10[i] else c10b[i]]
                for i, (p, qq, r) in enumerate(F3)], 't') +
            '<div class="mano">Fila 8: q = F y p ∨ r = F → q ↔ (p ∨ r) = V. Fila 4: P1 ∧ P2 = F → el condicional da V.<br>'
            'Con la tabla bien hecha, en la fila 8 P1 ∧ P2 = V y Q = F: el razonamiento es una falacia.</div>'),
    ])
    return pagina('Recuperación Primero', 'Parcial 1 - Recuperatorio', 'Aula virtual · miércoles 26 de julio de 2023', b, dev)


# ───────────────────────── 2º parcial: piezas que se repiten entre temas ─────────────────────────
FUNC_A = ('<p>Considerando las siguientes relaciones sobre el conjunto A = { 1, 2, 3 }</p>'
          '<p>Identificar en cada caso si la relación es una <mark>función</mark>, si es <mark>inyectiva</mark> (uno a uno) y/o si es <mark>suryectiva</mark> (suprayectiva).</p>')
FUNC_F = [('f = { (1,3), (2,3), (3,1) }', 'SI', 'NO', 'NO'), ('g = { (1,2), (3,1) }', 'NO', 'NO', 'NO'), ('h = { (1,1), (2,2), (3,3) }', 'SI', 'SI', 'SI'),
          ('i = { (1,3), (2,1), (1,2), (3,1) }', 'NO', 'NO', 'NO'), ('j = { (1,3), (2,2), (3,3) }', 'SI', 'NO', 'NO')]


def funciones_a():
    return (FUNC_A + mt(['Relación', '¿Función?', '¿Inyectiva?', '¿Suryectiva?'], [[r, sel(a, 34), sel(b, 34), sel(c, 34)] for r, a, b, c in FUNC_F], 'mt sinborde') +
            nota('g: el 2 no tiene imagen · i: el 1 tiene dos'))


def tabla_boole():
    f = lambda a, b, c: int((not (a and (b or c))) or (b and ((not c) or a)))
    filas = []
    for a, b, c in B3:
        bc = int(b or c); abc = int(a and bc); nabc = 1 - abc; nc = 1 - c; nca = int(nc or a); bnca = int(b and nca)
        assert f(a, b, c) == int(nabc or bnca)
        vals = [bc, abc, nabc, nc, nca, bnca, f(a, b, c)]
        completar = c == 1 and (a, b) in ((0, 0), (0, 1), (1, 0))       # las filas 001, 011 y 101 se completan
        filas.append([a, b, c] + [sel(v, 22) if completar else v for v in vals])
    return ('<p>Complete la tabla de verdad de la función booleana dada: &nbsp;<span class="f"><i>f</i>(<i>a, b, c</i>) = <span class="ov"><i>a</i>.(<i>b</i> + <i>c</i>)</span> + <i>b</i>.(<span class="ov"><i>c</i></span> + <i>a</i>)</span></p>'
            '<p><b>(tener en cuenta que <u>el símbolo "~"</u> en la tabla, representa el <u>complemento</u> de la variable o expresión)</b></p>' +
            mt(['a', 'b', 'c', 'b+c', 'a.(b+c)', '~[a.(b+c)]', '~c', '~c+a', 'b.(~c+a)', '~[a.(b+c)] + b.(~c+a)'], filas))


ARBOLES = ['Un árbol general con 4 nodos siempre tendrá al menos 2 nodos colgantes', 'Un árbol con raíz con 4 nodos y altura 3 tendrá al menos 2 nodos internos',
           'Si a un árbol con raíz con 4 nodos le agregamos una aristas tendrá al menos dos nodos colgantes y seguirá siendo un árbol',
           'Un árbol con raíz con 4 nodos siempre tendrá 2 nodos internos', 'Un árbol con raíz y solo una arista es un árbol binario completo']
BOOLE = [("1. La operación ′ (complemento) es distributiva respecto de <b>+</b> (adición):", 'Falso'), ('2. La estructura <b>(B, +)</b> es un semigrupo ......................................', 'Verdadero'),
         ("3. Todo elemento <b>a</b> en <b>B</b> tiene inverso aditivo <b>a′</b> tal que <b>a + a′ = 0</b> ........:", 'Falso'), ('4. La operación * (multiplicación) es conmutativa..............................:', 'Verdadero'),
         ('5. Cualquier función booleana <b><i>f</i>:B<sup>n</sup>→B</b> tiene como máximo dos expresiones booleanas:', 'Falso'), ('6. La operación * (multiplicación) es distributiva respecto de la división:', 'Falso')]


def boole_vf():
    return ('<p>Dada un álgebra de Boole <b>(B, 0, 1, +, *, ′)</b> responda por <mark>verdadero o falso</mark> las siguientes afirmaciones:</p>' +
            ''.join(f'<p>{t} {sel(v, 66)}</p>' for t, v in BOOLE) + nota('a + a′ = 1 · (a + b)′ = a′·b′ (no distribuye)'))


# ───────────────────────── 2º parcial · tema A ─────────────────────────
def tema_a():
    b = []
    b.append(q(1, '<p>¿Cuáles de las siguientes afirmaciones son <mark>verdaderas</mark> respecto de los grafos denominados árboles?</p>' + checks(ARBOLES, {0, 1}) +
                  nota('binario completo: cada nodo con 0 o 2 hijos')))
    b.append(q(2, funciones_a()))
    b.append(q(3, '<p>Dado el siguiente <b>árbol ordenado con raíz (+)</b>, identificar la <mark><b>expresión algebraica</b></mark> correspondiente</p>' + fig('arbol-expresion.png', 290) +
                  radios(['7 <sup>(2 / Z)</sup> + (4 * Y) - 5 + (3 * X)', '(3 + X) * (5 - 4 * Y) * 7 &nbsp;+ (2 / &nbsp;Z)', '(3 + X) * (5 - 4 * Y) + 7 <sup>(2 * Z)</sup>',
                          '(3 + X) * (5 - 4 * Y) + 7 <sup>(2 / Z)</sup>', '(X + 3) * (4 * Y) - 5) + 7 <sup>(2 / Z)</sup>'], 3)))
    b.append(q(4, '<p>Dada una relación <b><i>f</i></b> de <b>A</b> en <b>B</b>, que cumple con las condiciones de ser <b>función</b>, ¿Cuáles de las siguientes afirmaciones son <mark>ciertas</mark> si la función es <b>biyectiva</b>?:</p>' +
                  checks(['La función f puede no tener función inversa', 'La función f debe ser reflexiva.', 'Si f tiene una función inversa, ella no es la relación inversa de f', 'La función f tiene una función inversa.',
                          'La función es inyectiva y suprayectiva.', 'Si f<sup>-1</sup> es la función inversa de f, entonces f<sup>-1</sup> es biyectiva.'], {3, 4, 5})))
    b.append(q(5, '<p>Sea <b>(B, 0, 1, +, x , ¯ )</b> un álgebra de Boole, y suponga que con los mismos componentes se construye la estructura <b>(B, x)</b>. ¿Cuáles de los siguientes tipos de estructura algebraica <mark>puede ser (B, x)</mark> según sus propiedades?</p>' +
                  checks(['Un Semigrupo Abeliano', 'Un Semigrupo', 'Ninguna de las estructuras nombradas', 'Un Magma', 'Un Monoide', 'Un Grupo'], {0, 1, 3, 4}, 'num') +
                  nota('x: cerrada, asociativa, conmutativa, neutro 1; el 0 no tiene inverso → no es grupo')))
    b.append(q(6, tabla_boole()))
    b.append(q(7, '<p>En las <b>relaciones simétricas</b>, al ser representadas gráficamente o por matriz, se pueden observar ciertas características. Indique <mark>cuáles de las siguientes pertenecen</mark> a este tipo de relaciones.</p>' +
                  checks(['En una gráfica cartesiana los puntos que representan a los pares ordenados de la relación están espejados respecto de &nbsp;la diagonal en el primer y tercer cuadrante.',
                          'En una gráfica cartesiana están presentes todos los elementos de la diagonal.', 'En una matriz binaria los unos que representan a los pares ordenados de la relación están espejados respecto de &nbsp;la diagonal de la matriz.',
                          'En una representación por medio de grafos dirigidos todos los nodos tienen lazos.', 'En una representación por medio de grafos dirigidos si hay un arco que va de un nodo a otro nodo entonces habrá un arco de este último hacia el primero.'], {0, 2, 4}) +
                  nota('la diagonal completa y los lazos son de la reflexiva')))
    b.append(q(8, '<p>Dado el siguiente grafo G, <mark>seleccionar la opción correcta</mark> que describa sus características:</p>' + fig('grafo-inconexo.png', 250) +
                  radios(['No dirigido, Inconexo, No Trivial, No Multigrafo, No Completo, Plano y No Rotulado.', 'No dirigido, Conexo, No Trivial, No Multigrafo, No Completo, Plano y No Rotulado.',
                          'No dirigido, Inconexo, No Trivial, Multigrafo, No Completo, Plano y No Rotulado.', 'No dirigido, Inconexo, Trivial, No Multigrafo, No Completo, Plano y No Rotulado.',
                          'Dirigido, Inconexo, No Trivial, Multigrafo, No Completo, &nbsp;No Plano y No Rotulado.'], 0)))
    b.append(q(9, '<p>Seleccione cuáles conceptos corresponden a las <mark>definiciones dadas</mark>.</p>' +
                  mt(None, [['Camino cerrado donde todas las aristas son diferentes', sel('Circuito', 76)], ['Camino cerrado donde todos los nodos son diferentes excepto el primero y el último', sel('Ciclo', 76)],
                            ['Camino donde todos los nodos son diferentes', sel('Trayectoria', 76)], ['Camino donde todas las aristas son diferentes', sel('Sendero', 76)]], 'mt sinborde')))
    b.append(q(10, '<p>Dado el conjunto <b>A={a,b,c,d}</b> y dos relaciones en A :</p><p><b>R={(a,d),(c,b),(c,a),(b,d),(d,d),(d,c)}</b><br><b>S={(a,d),(c,a),(b,c),(b,b)}</b></p>'
                   '<p>Indicar <mark>qué pares ordenados forman la composición</mark> (R ∘ S):</p>' +
                   checks(['(b, d)', '(a, c)', '(b, a)', '(c, d)', '(a, b)', '(a, a)', '(b, b)', '(a, d)'], {0, 1, 2, 3, 6, 7}) + nota('R ∘ S: primero S, después R <span class="atras">(sigue atrás)</span>')))
    R = [('a', 'd'), ('c', 'b'), ('c', 'a'), ('b', 'd'), ('d', 'd'), ('d', 'c')]
    S = [('a', 'd'), ('c', 'a'), ('b', 'c'), ('b', 'b')]
    filas = []
    for x, y in S:
        sig = [z for y2, z in R if y2 == y]
        filas.append([f'({x}, {y})', ', '.join(f'({y}, {z})' for z in sig), ', '.join(f'({x}, {z})' for z in sig)])
    assert {p for f in filas for p in f[2].split(', (')} != set()
    dev = desarrollo('Parcial 2 - 13:30 · Tema A · 01/07/2023', [
        (10, '<p>(x, z) ∈ R ∘ S si hay un y con (x, y) ∈ S y (y, z) ∈ R:</p>' + mt(['par de S', 'sigue con R', 'par de R ∘ S'], filas, 't') +
             '<div class="mano">R ∘ S = {(a,d), (a,c), (c,d), (b,b), (b,a), (b,d)}: (a, b) y (a, a) no aparecen.</div>'),
    ])
    return pagina('PARCIALES', 'Parcial 2 - 13:30', 'Aula virtual · sábado 1 de julio de 2023 · Tema A', b, dev)


# ───────────────────────── 2º parcial · tema B ─────────────────────────
def tema_b():
    b = []
    b.append(q(1, boole_vf()))
    b.append(q(2, '<p>Dado el conjunto &nbsp;A = {a, b, c, d} &nbsp;y la relación R: A → A</p><p><b>R</b> = { (a,b), (b,c), (a,a), (d,d), (d,b), (c,c) }</p>'
                  '<p>Qué par/es ordenado debería agregar para que R sea <mark>reflexiva</mark>? ' + inp('(b, b)', 90) + '</p>'
                  '<p>Qué par/es ordenado debería agregar para que R sea <mark>simétrica</mark>? ' + inp('(b, a), (c, b), (b, d)', 120) + '</p>'
                  '<p>Qué par/es ordenado debería agregar para que R sea <mark>transitiva</mark>? ' + inp('(a, c), (d, c)', 100) + '</p>'))
    b.append(q(3, funciones_a()))
    b.append(q(4, tabla_boole()))
    b.append(q(5, '<p>Dada una sucesión <b>a<sub>0</sub>, a<sub>1</sub>, ..., a<sub>n</sub>, ...</b> definida recursivamente:</p>'
                  '<p>La ecuación que permite calcular un término de la sucesión en base a anteriores valores de la misma se llama: ' + sel('Relación de recurrencia', 130) + '</p>'
                  '<p>Una fórmula no recursiva para calcular cualquier <b>a<sub>i</sub></b> recibe el nombre de: ' + sel('Solución (fórmula explícita)', 140) + '</p>'
                  '<p>Ejemplos conocidos de los primeros valores de la sucesión se denominan: ' + sel('Condiciones iniciales', 130) + '</p>'))
    b.append(q(6, '<p>¿Cuáles de las siguientes afirmaciones son <mark>verdaderas</mark> respecto de los grafos denominados árboles?</p>' +
                  checks([ARBOLES[1], ARBOLES[0], ARBOLES[4], ARBOLES[3], ARBOLES[2]], {0, 1}) + nota('agregar una arista a un árbol arma un ciclo')))
    prof = 'a b c x y z d e f g h p q s r'.split(); anch = 'a b e c d f x g p y z h q r s'.split()
    b.append(q(7, '<p>Dado el siguiente árbol, <mark>determine</mark>:</p>' + fig('arbol-recorridos.png', 200) +
                  '<p class="rec"><b>Recorrido en profundidad:</b> ' + ''.join(inp(x) for x in prof) + '</p>'
                  '<p class="rec"><b>Recorrido en anchura:</b> ' + ''.join(inp(x) for x in anch) + '</p>'))
    b.append(q(8, '<p>Sea <b>A</b> = {a, b, c} y <b><i>R</i></b> una relación binaria <b>reflexiva</b> definida sobre <b>A</b>. Entonces, <mark>seleccione las respuestas correctas</mark>:</p>' +
                  checks(['Si la cardinalidad de |R| = 4, R es una relación de orden parcial', 'Si la cardinalidad de |R| = 4, R es simétrica', 'Si la cardinalidad de |R| = 4, R es transitiva',
                          'Si la cardinalidad de |R| = 4, R es antisimétrica', 'Si la cardinalidad de |R| = 4, R es una relación de equivalencia'], {0, 2, 3}, 'abc') +
                  nota('3 pares (x, x) + un solo par (x, y): sin su vuelta')))
    sec = [('a, b, c, e, g, h', 'camino abierto - sendero - trayectoria'), ('a, b, d, a, b, g, h', 'sólo camino abierto'), ('a, d, b, c, e, g, f, a', 'camino cerrado - circuito - ciclo'),
           ('a, g, b, c, e, h', 'no es camino'), ('a, d, g, b, c, h', 'camino abierto - sendero - trayectoria'), ('a, f, d, g, b, d, a', 'camino cerrado - circuito')]
    b.append(q(9, '<p>Dado el siguiente grafo ponderado...</p>' + fig('grafo-ponderado.png', 200) +
                  '<p><b>a)</b> <mark>Identificar el concepto</mark> que mejor se ajuste a las siguientes sucesiones de nodos:</p>' +
                  mt(None, [[s, sel(v, 190)] for s, v in sec], 'mt sinborde') +
                  '<p><b>b)</b> Indicar: &nbsp; <b>gr(a)</b> = ' + inp('3', 24) + ' &nbsp; &nbsp; <b>gr(g)</b> = ' + inp('5', 24) + '</p>'
                  '<p><b>c)</b> Identificar la <u>trayectoria de peso mínimo</u> entre <b>a</b> y <b>h</b> y su peso.</p>'
                  '<p><b>Trayectoria:</b> ' + inp('a, b, e, h', 70) + ' &nbsp; &nbsp; <b>Peso</b> = ' + inp('8', 24) + ' <span class="mano" style="display:inline">(sigue atrás)</span></p>'))
    b.append(q(10, '<p>En cualquier <b>grafo o multigrafo dirigido</b>, se cumple la siguiente propiedad (<mark>completar</mark>):</p>'
                   '<p>La suma de los ' + inp('grados', 60) + ' de entrada de todos los nodos es igual a la suma de los grados de ' + inp('salida', 56) + ' de todos los nodos, e igual a la cantidad de ' + inp('arcos', 56) + ' .</p>'
                   '<p>Además, un nodo <b>n</b> con <b>ge(n)</b> no nulo y <b>gs(n)</b> nulo se denomina: ' + inp('sumidero', 64) + ' , mientras que un nodo con <b>ge(n)</b> nulo y <b>gs(n)</b> no nulo se llama: ' + inp('fuente', 56) + '</p>'))
    dev = desarrollo('Parcial 2 - 13:30 · Tema B · 01/07/2023', [
        (2, '<div class="mano">Reflexiva: faltan los (x, x) que no están → (b, b).<br>Simétrica: por cada (x, y) con x ≠ y, su vuelta: (a,b) → (b,a); (b,c) → (c,b); (d,b) → (b,d).<br>'
            'Transitiva: (a,b) y (b,c) piden (a,c); (d,b) y (b,c) piden (d,c). Con esos dos no aparece ningún otro par.</div>'),
        (9, '<p><b>a)</b></p><div class="mano">a, b, c, e, g, h: no repite nodos → trayectoria (toda trayectoria es sendero).<br>a, b, d, a, b, g, h: repite la arista a–b → ni sendero ni trayectoria.<br>'
            'a, d, b, c, e, g, f, a: cerrado, sin repetir nodos → ciclo.<br>a, g, b, …: no hay arista a–g.<br>a, f, d, g, b, d, a: cerrado sin repetir aristas, pero pasa dos veces por d → circuito, no ciclo.</div>'
            '<p><b>c)</b> Distancias desde a (Dijkstra):</p>' +
            mt(['nodo', 'a', 'b', 'e', 'd', 'f', 'c', 'g', 'h'], [['distancia', '0', '2', '3', '4', '5', '6', '6', '8'], ['llega desde', '—', 'a', 'b', 'b', 'a', 'b o e', 'e', 'e']], 't') +
            '<div class="mano">h: por e (3 + 5 = 8), por c (6 + 3 = 9), por g (6 + 7 = 13) → a, b, e, h con peso 8.</div>'),
    ])
    return pagina('PARCIALES', 'Parcial 2 - 13:30', 'Aula virtual · sábado 1 de julio de 2023 · Tema B', b, dev)


# ───────────────────────── 2º parcial · tema C ─────────────────────────
def tema_c():
    b = []
    b.append(q(1, '<p>Considerando el grafo <b>G</b> de la figura:</p>' + fig('digrafo-g.png', 120) +
                  '<table class="mt sinborde"><tr><td><b><u>Determine:</u></b></td><td>G es conexo? ' + sel('SI', 34) + ' (considérelo no dirigido)</td></tr>'
                  '<tr><td>El grafo G es: ' + sel('Dirigido', 70) + '</td><td>G es un grafo Rotulado? ' + sel('NO', 34) + '</td></tr>'
                  '<tr><td>G es Completo? ' + sel('NO', 34) + '</td><td>G está representado como mapa? ' + sel('NO', 34) + '</td></tr>'
                  '<tr><td>G es Plano? ' + sel('SI', 34) + '</td><td>G es un Árbol maximal? ' + sel('NO', 34) + '</td></tr></table>' +
                  nota('tiene flechas y ninguna arista repetida: no es multigrafo')))
    b.append(q(2, boole_vf()))
    b.append(q(3, '<p>La relación de recurrencia: <b>a<sub>n</sub> = k<sub>1</sub> . a<sub>n-1</sub> + k<sub>2</sub> . a<sub>n-2</sub></b></p>' +
                  checks(['Se denomina ecuación áurea', 'Sin condiciones iniciales no genera una sucesión específica', 'Si los coeficientes y condiciones iniciales son 1 (uno) genera la sucesión de Eüler', 'Es de segundo orden',
                          'Si los coeficientes son 0 (cero) y las condiciones iniciales son 1 (uno) genera la sucesión de Fibonacci', 'Es una solución de la sucesión homogénea',
                          'Si los coeficientes y condiciones iniciales son 1 (uno) genera la sucesión de Fibonacci'], {1, 3, 6}, 'abc') +
                  nota('k₁ = k₂ = 1, a₀ = a₁ = 1 → 1, 1, 2, 3, 5, 8…')))
    b.append(q(4, '<p>Para todo grafo <b>G = (N, S)</b>, se dice que <b>G′ = (N′, S′)</b> es un subgrafo de <b>G</b> si (<mark>indique condición o condiciones que deben cumplirse</mark>):</p>' +
                  checks(['Las aristas de S′ son incidentes en los nodos de N.', 'Las aristas de S′ son incidentes en los nodos de N′.', 'G′ es una parte de G, que es un árbol', 'N′⊆N y S′⊆S', 'N′⊂N y S′⊂S'], {1, 3}, 'abc')))
    o1 = ('<span class="f">f (a,b,c) = <span class="ov">((<span class="ov">a.b</span>).c)</span>.<span class="ov">((<span class="ov">a</span>+c).(<span class="ov">b</span>+<span class="ov">c</span>))</span></span>')
    o2 = ('<span class="f">f(a, b, c) = <span class="ov"><span class="ov">a</span>.<span class="ov">(b + c)</span></span> + a.b.<span class="ov">c</span> + <span class="ov">(a + <span class="ov">b</span>)</span></span>')
    for a, b_, c in B3:
        cir = (not ((not (a and b_)) and c)) and (not (((not a) or c) and ((not b_) or (not c))))
        assert bool(cir) == bool(a and (b_ or not c))
    h5 = ('<div class="sel1">Seleccione una:</div><div class="opc sin">'
          f'<div><span class="radio si"></span><span style="display:inline-block;justify-self:start;border:1.3pt solid #1d4ed8;border-radius:45%;padding:2pt 8pt;transform:rotate(-1deg)">{o1}</span></div>'
          f'<div><span class="radio"></span><span>{o2}</span></div><div><span class="radio"></span><span>Ninguna de las otras opciones es correcta</span></div></div>')
    b.append(q(5, '<p>Dado el siguiente circuito combinatorio, <mark>seleccionar la respuesta correcta de su función lógica</mark>:</p>' + fig('circuito.png', 250) + h5 +
                  nota('= a·b + a·c̄ = a·(b + c̄) <span class="atras">(sigue atrás)</span>')))
    b.append(q(6, '<p>Para una relación binaria <b><i>R</i></b> definida de <b>A</b> en <b>B</b>, suponga que los conjuntos son finitos y no vacíos y que <b>|A|=n</b> y <b>|B|=m</b>. Indique las respuestas que considere <mark>correctas</mark>:</p>'
                  '<p>a) La cardinalidad mínima de <b><i>R</i></b> es: ' + inp('0', 40) + '</p><p>b) La cardinalidad máxima de <b><i>R</i></b> es: ' + inp('n . m', 60) + '</p>'
                  '<p>c) La cantidad de relaciones <b><i>R</i></b> distintas que pueden definirse de <b>A</b> en <b>B</b> es: ' + inp('2^(n . m)', 64) + '</p>'
                  '<p>d) Si <b><i>R</i></b> es una relación de equivalencia, ¿Qué relación existe entre <b>m</b> y <b>n</b>?: ' + inp('m = n', 54) + '</p><p><u>NOTA:</u> ^ significa potenciación</p>'))
    b.append(q(7, '<p>Indique para cada uno de las funciones (f,g,h) si son <mark>inyectiva, suryectiva, biyectiva y si tiene inversa</mark>:</p>' + fig('funciones-fgh.png', 300) +
                  mt(['', 'Inyectiva', 'Suryectiva', 'Biyectiva', 'Inversa'], [['f', sel('SI', 34), sel('NO', 34), sel('NO', 34), sel('NO', 34)], ['g', sel('NO', 34), sel('SI', 34), sel('NO', 34), sel('NO', 34)],
                                                                             ['h', sel('SI', 34), sel('SI', 34), sel('SI', 34), sel('SI', 34)]], 'mt sinborde')))
    b.append(q(8, '<p>Dados los conjuntos <b>A</b> = {a, b, c}, &nbsp;<b>B</b> = {1, 2, 3, 4} &nbsp;y <b>C</b> = {v, w, x, y, z} y considerando las relaciones presentadas a continuación, definidas en el producto cartesiano de dos de ellos, identifique el <mark><b>Rango</b></mark> para cada una de ellas.</p>' +
                  mt(None, [['S = { (w,3), (v,2), (w,4), (x,1), (z,2) }', inp('{1, 2, 3, 4}', 80)], ['T = { (a,b), (b,c), (b,a) }', inp('{a, b, c}', 80)], ['R = { (a,2), (b,4), (c,2) }', inp('{1, 2, 3, 4}', 80)],
                            ['U = { (v,a), (z,b), (x,b), (z,b) }', inp('{a, b, c}', 80)]], 'mt sinborde') + nota('rango = conjunto de llegada (la imagen de U es {a, b})')))
    b.append(q(9, '<p>Suponga que desde una expresión aritmética se ha construido un árbol con raíz que la representa. Indique las afirmaciones que considere <mark>correctas</mark>:</p>' +
                  checks(['El árbol con raíz es además un árbol ordenado.', 'La raíz del árbol se etiqueta con la operación que se debe realizar primero', 'Las hojas del árbol contienen operandos y operadores de la expresión',
                          'Todos los nodos internos del árbol corresponden a operaciones de la expresión', 'La raíz del árbol se etiqueta con la operación que se realiza en última instancia',
                          'El árbol con raíz es además un digrafo con al menos un ciclo'], {0, 3, 4})))
    b.append(q(10, '<p>Teniendo en cuenta el grafo ponderado <i>G (N,S)</i> de la figura y los subgrafos de G indicados en las opciones A a F:</p>' + fig('grafo-ponderado.png', 170) + fig('subgrafos-a-f.png', 290) +
                   '<p><b>a)</b> &nbsp;<mark>Identifique cuáles de los subgrafos son árboles maximales de G.</mark></p><p style="padding-left:14pt"><b>Coloque las opciones en orden alfabético.</b> ' + inp('Opción A', 54) + inp('Opción C', 54) + inp('Opción E', 54) + '</p>'
                   '<p><b>b)</b> &nbsp;¿Cuál de ellos es un árbol maximal minimal de G? ' + inp('Opción E', 54) + '</p>'
                   '<p><b>c)</b> &nbsp;Indique el peso del árbol maximal minimal de G: ' + inp('Peso = 18', 60) + ' <span class="mano" style="display:inline">(sigue atrás)</span></p>' +
                   fichas(['Opción A', 'Opción B', 'Opción C', 'Opción D', 'Opción E', 'Opción F']) + fichas(['Peso = 12', 'Peso = 14', 'Peso = 15', 'Peso = 18', 'Peso = 22', 'Peso = 28'])))
    dev = desarrollo('Parcial 2 - 13:30 · Tema C · 01/07/2023', [
        (5, '<div class="mano">Arriba: NAND(a, b) = (a·b)′ → NAND con c: ((a·b)′·c)′ = a·b + c′.<br>Abajo: OR(a′, c) y OR(b′, c′) → NAND: ((a′ + c)(b′ + c′))′ = a·c′ + b·c.<br>'
            'AND final: (a·b + c′)(a·c′ + b·c) = a·b·c′ + a·b·c + a·c′ = a·b + a·c′ = a·(b + c′).<br>La segunda opción da a + b + c (por ejemplo, con a = 0, b = 1 vale 1 y el circuito 0).</div>'),
        (10, '<p><b>a)</b> 8 nodos → un árbol maximal tiene 7 aristas y ningún ciclo.</p><div class="mano">B: ciclo a–d–f · D: ciclo d–b–e–g · F: ciclo a–b–c–e–g–d–f → quedan A, C y E.</div>'
             '<p><b>b) y c)</b></p>' + mt(['opción', 'aristas (peso)', 'total'], [['A', 'ab 2, bc 4, af 5, bd 2, be 1, eg 3, eh 5', '22'], ['C', 'ad 6, dg 5, fg 4, bg 6, be 1, ec 3, ch 3', '28'],
                                                                                    ['E', 'ab 2, bd 2, be 1, eg 3, fg 4, ec 3, ch 3', '18']], 't') +
             '<div class="mano">Kruskal: be 1, ab 2, bd 2, ce 3, ch 3, eg 3, y una de peso 4 (fg o df) → 18: E es el mínimo.</div>'),
    ])
    return pagina('PARCIALES', 'Parcial 2 - 13:30', 'Aula virtual · sábado 1 de julio de 2023 · Tema C', b, dev)


def guardar_pdf(partes, destino, titulo, chromium, tmp):
    import pymupdf
    final = pymupdf.open()
    for i, cuerpo in enumerate(partes):
        crudo = os.path.join(tmp, f'p{i}.pdf')
        SP.a_pdf_largo(cuerpo, crudo, chromium, CSS_AV + CSS)
        final.insert_pdf(pymupdf.open(crudo))
    final.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    final.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    final.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(final), 'página(s)')


def main():
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        guardar_pdf([recuperatorio()], os.path.join(MAT, 'p1', 'parciales', 'recuperatorio-1-parcial-2023-resuelto.pdf'),
                    'LED · Recuperatorio del 1º parcial · 26/07/2023 (resuelto)', chromium, tmp)
        guardar_pdf([tema_a(), tema_b(), tema_c()], os.path.join(MAT, 'p2', 'parciales', 'parcial-2-2023-temas-a-b-c-resuelto.pdf'),
                    'LED · 2º parcial · 01/07/2023 · temas A, B y C (resuelto)', chromium, tmp)


if __name__ == '__main__':
    main()
