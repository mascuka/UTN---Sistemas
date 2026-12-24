#!/usr/bin/env python3
"""Lógica y Estructuras Discretas (LED): el «Modelo de Parcial N° 2» de la cátedra, en papel y resuelto a mano.
La cátedra lo pasó con las respuestas escritas a máquina. Acá va la hoja pasada en limpio sin esas respuestas (con su letra,
sus negritas, sus cuadraditos para la X, sus tablas y sus figuras) y, encima, la resolución a mano: la cruz en el cuadradito,
los pares en la línea, las tablas completadas y la respuesta debajo de cada ítem. Las respuestas de la cátedra se
revisaron una por una (estaban bien) y el ejercicio 7, que no la tenía, está resuelto. En las hojas siguientes, el
desarrollo: el digrafo redibujado sin cruces, el árbol de la expresión, el circuito y las cuentas de la 6 y la 7.
No va el encabezado con el nombre de la docente.
Las figuras de la cátedra están recortadas en herramientas/quiz/fuentes/led/ (sin metadatos).
Salida: material/logica-y-estructuras-discretas/p2/parciales/modelo-parcial-2-resuelto.pdf
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/led_modelo.py
"""
import heapq, itertools, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ssl_papel as SP             # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'logica-y-estructuras-discretas')
FUE = os.path.join(AQUI, 'fuentes', 'led')
AZUL = '#1d4ed8'

CSS = """
@page { size: A4; margin: 16mm 18mm 16mm 20mm; }
.hm { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 11.4pt; line-height: 1.32; color: #000; }
.hm h1 { font-size: 12pt; text-align: center; text-decoration: underline; margin: 10pt 0 14pt; }
.hm .ej { margin: 0 0 12pt; break-inside: avoid; }
.hm .ej > p { margin: 0 0 3pt; } .hm .ej > p.en { padding-left: 18pt; text-indent: -18pt; }
.hm .it { margin: 3pt 0 3pt 24pt; }
.hm .ind { margin-left: 40pt; }
.hm table.sn { border-collapse: collapse; margin: 4pt 0 4pt 24pt; }
.hm table.sn td { padding: 2.5pt 5pt; vertical-align: middle; white-space: nowrap; }
.hm .cb { display: inline-block; width: 15pt; height: 15pt; border: .8pt solid #000; vertical-align: middle; position: relative; }
.hm .cb .x { position: absolute; left: 2pt; top: -7pt; font-family: Mano; color: #1d4ed8; font-size: 21pt; font-weight: 700; line-height: 1; }
.hm .linea { display: inline-block; min-width: 140pt; border-bottom: .7pt solid #000; height: 15pt; vertical-align: bottom; position: relative; }
.hm .linea .mano { position: absolute; left: 4pt; bottom: -1pt; margin: 0; white-space: nowrap; font-size: 15pt; }
.hm table.op { border-collapse: collapse; margin: 6pt 0 0 4pt; }
.hm table.op td { padding: 3pt 8pt 3pt 4pt; vertical-align: middle; }
.hm table.tb { border-collapse: collapse; font-size: 10pt; background: #fff; }
.hm table.tb th, .hm table.tb td { border: .7pt solid #000; padding: 1pt 7pt; text-align: center; height: 13pt; }
.hm table.tb td .mano { margin: 0; font-size: 15pt; line-height: 13pt; }
.hm .fila2 { display: flex; gap: 14pt; align-items: center; margin: 6pt 0; }
.hm .caja { border: .7pt solid #000; padding: 6pt; }
.hm .der { float: right; margin: 0 0 6pt 12pt; }
.hm .mano.r { margin: 1pt 0 2pt 40pt; font-size: 15pt; }
.hm .f { white-space: nowrap; }
.hm .ov { text-indent: 0; display: inline-block; border-top: .8pt solid #000; padding-top: 1pt; line-height: 1.05; }
.hm .clear { clear: both; }
.dev { font-family: Carlito, Calibri, sans-serif; }
.dev .c .mano { margin: 2pt 0 3pt; font-size: 14.5pt; }
.dev .rot { font-weight: 700; margin: 4pt 0 2pt; }
"""


def cb(x=False):
    return f'<span class="cb">{"<span class=x>X</span>" if x else ""}</span>'


def linea(t='', w=None):
    st = f' style="min-width:{w}pt"' if w else ''
    return f'<span class="linea"{st}>{f"<span class=mano>{t}</span>" if t else ""}</span>'


def mano(t, cls='r'):
    return f'<div class="mano {cls}">{t}</div>'


def img(nombre, ancho):
    return f'<img src="file://{FUE}/{nombre}" style="width:{ancho}pt;display:block" alt="">'


# ───────────────────────── comprobaciones ─────────────────────────
def comprobar():
    A_ = {1, 2, 3}
    R = {(1, 1), (1, 3), (2, 2), (2, 1), (2, 3)}
    assert {(x, x) for x in A_} - R == {(3, 3)}
    assert {(y, x) for x, y in R} - R == {(3, 1), (1, 2), (3, 2)}
    assert all(not ((y, x) in R and x != y) for x, y in R)                                     # antisimétrica
    assert all((x, z) in R for x, y in R for y2, z in R if y == y2)                            # transitiva
    R2 = R | {(3, 3), (1, 2), (3, 2), (3, 1)}
    assert R2 == {(x, y) for x in A_ for y in A_}                                              # A × A: de equivalencia, no antisimétrica
    # 2: los diagramas de flechas
    f = {'a': 2, 'b': 1, 'c': 2, 'd': 3, 'e': 4}
    assert len(set(f.values())) < len(f) and set(f.values()) == {1, 2, 3, 4}
    g = [(1, 'j'), (3, 'f'), (3, 'h'), (4, 'g')]                                               # el 2 sin imagen y el 3 con dos
    assert len({x for x, _ in g}) < 4
    h = {'f': 7, 'g': 5, 'h': 6, 'j': 8}
    assert sorted(h.values()) == [5, 6, 7, 8]
    i = {5: 'm', 6: 'j', 7: 'l', 8: 'n'}
    assert len(set(i.values())) == 4 and 'k' not in i.values()
    # 3: el digrafo
    S = {('F', 'B'): 7, ('B', 'D'): 3, ('E', 'B'): 3, ('E', 'F'): 3, ('E', 'D'): 5, ('D', 'F'): 9, ('A', 'C'): 1, ('A', 'D'): 5, ('C', 'D'): 2}
    ge = lambda n: sum(1 for (u, v) in S if v == n); gs = lambda n: sum(1 for (u, v) in S if u == n)
    assert (ge('D'), gs('D'), ge('B'), gs('B')) == (4, 1, 2, 1)
    N = 'ABCDEF'
    assert [n for n in N if gs(n) == 0 and ge(n) > 0] == [] and [n for n in N if ge(n) == 0] == ['A', 'E']
    def trayectorias(u, v, camino):
        if u == v: yield camino; return
        for (x, y) in S:
            if x == u and y not in camino: yield from trayectorias(y, v, camino + y)
    assert sorted(trayectorias('A', 'B', 'A')) == ['ACDFB', 'ADFB']
    dist = {'A': 0}; cola = [(0, 'A')]
    while cola:
        d, u = heapq.heappop(cola)
        for (x, y), w in S.items():
            if x == u and d + w < dist.get(y, 99): dist[y] = d + w; heapq.heappush(cola, (d + w, y))
    assert dist['F'] == 12
    assert 6 - 9 + 5 == 2
    # 4: el árbol binario
    hijos = {5: [3, 10], 3: [1, 4], 10: [8, 11], 8: [7, 9], 7: [6]}
    pre = lambda n: [n] + [x for h in hijos.get(n, []) for x in pre(h)]
    assert pre(5) == [5, 3, 1, 4, 10, 8, 7, 6, 9, 11]
    nivel, cola = [], [5]
    while cola: n = cola.pop(0); nivel.append(n); cola += hijos.get(n, [])
    assert nivel == [5, 3, 10, 1, 4, 8, 11, 7, 9, 6]
    # 5 (tabla): FND y FNC
    tabla = {(1, 1, 1): 0, (1, 1, 0): 1, (1, 0, 1): 1, (1, 0, 0): 0, (0, 1, 1): 1, (0, 1, 0): 1, (0, 0, 1): 0, (0, 0, 0): 1}
    assert [k for k, v in tabla.items() if v] == [(1, 1, 0), (1, 0, 1), (0, 1, 1), (0, 1, 0), (0, 0, 0)]
    assert [k for k, v in tabla.items() if not v] == [(1, 1, 1), (1, 0, 0), (0, 0, 1)]
    # 6: f = ~(a.b) + ~(~a.d), por (a.d): queda a.d
    for a, b, c, d in itertools.product((0, 1), repeat=4):
        assert bool(((not (a and b)) or (not ((not a) and d))) and (a and d)) == bool(a and d)
    # 7: a + b.c
    unos = [(a, b, c) for a, b, c in itertools.product((1, 0), repeat=3) if a or (b and c)]
    assert unos == [(1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0), (0, 1, 1)]


# ───────────────────────── la hoja ─────────────────────────
def hoja():
    h = '<div class="hm"><h1>Ejercicios modelo de Parcial N° 2</h1>'
    # 1
    filas = [('a) La relación R es reflexiva?', False, '( 3 , 3 )'), ('b) La relación R es simétrica?', False, '(1, 2), (3, 2) y (3, 1)'),
             ('c) La relación R es antisimétrica?', True, ''), ('d) La relación R es transitiva?', True, '')]
    h += ('<div class="ej"><p class="en"><b>1.&nbsp;&nbsp; Sea A={1,2,3}</b> y sea <b>R</b> la relación sobre A definida por: <b>R</b>= {(1,1), (1,3), (2,2), (2,1), (2,3)}</p>'
          '<p style="margin-left:22pt">(marque con una X la opción correcta)</p><table class="sn">' +
          ''.join(f'<tr><td>{t}</td><td>Sí</td><td>{cb(s)}</td><td>No</td><td>{cb(not s)}</td><td>Falta el/los pares: {linea(p, 128)}</td></tr>' for t, s, p in filas) +
          '</table><div class="it">e) Si completa la relación <b>R</b> agregando los pares detectados como faltantes en los puntos “<b>a</b>” a “<b>d</b>”</div>'
          '<div class="ind">R={ (1,1), (1,3), (2,2), (2,1), (2,3), <span class="mano" style="margin:0;font-size:15pt">(3,3), (1,2), (3,2), (3,1)</span> }</div>'
          '<div class="ind">La relación resultante es: &nbsp; (marque con una <b>X</b> la opción correcta)</div>'
          '<table class="op"><tr><td>' + cb() + '</td><td>Una relación de equivalencia y de orden parcial</td><td>' + cb() + '</td><td>No es ni de equivalencia ni de orden parcial</td></tr>'
          '<tr><td>' + cb() + '</td><td>Sólo de orden parcial</td><td>' + cb(True) + '</td><td>Sólo de equivalencia</td></tr></table>' +
          mano('queda A × A: reflexiva, simétrica y transitiva, pero no antisimétrica (está (1,2) y (2,1))', 'r') + '</div>')
    # 2
    X = '<span class="mano">X</span>'; G = '<span class="mano">—</span>'
    t2 = [('f', X, G, X, G), ('g', G, G, G, G), ('h', X, X, X, X), ('i', X, X, G, G)]
    h += ('<div class="ej"><p class="en"><b>2.&nbsp;&nbsp; Indique para cada una de las relaciones (<i>f</i>, <i>g</i>, <i>h</i>, <i>i</i>) si son funciones, si lo son, verifique si son inyectiva, suryectiva y biyectiva.</b></p>'
          '<div class="fila2">' + img('modelo-p2-funciones.png', 245) +
          '<div class="caja"><table class="tb"><tr><th></th><th>Función</th><th>Inyectiva</th><th>Suryectiva</th><th>Biyectiva</th></tr>' +
          ''.join(f'<tr><th>{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in t2) +
          '</table><div style="text-align:center;font-size:10pt;margin-top:3pt">(marque con una <b>X</b> la opción correcta)</div></div></div>' +
          mano('g: el 2 no tiene imagen y el 3 tiene dos · f: a y c van al 2 · i: a la k no llega nadie', 'r') + '</div>')
    # 3
    h += ('<div class="ej"><div class="der">' + img('modelo-p2-digrafo.png', 150) + '</div>'
          '<p class="en"><b>3.&nbsp;&nbsp; Teniendo en cuenta el digrafo de la <u>Figura</u>:</b></p>'
          '<div class="it"><b>a)</b> Encontrar el grado de entrada y salida de los nodos <b>D</b> y <b>B</b>.</div>'
          '<table class="tb" style="margin-left:40pt"><tr><th>Ge(D)</th><th>Gs(D)</th><th>Ge(B)</th><th>Gs(B)</th></tr>'
          '<tr><td><span class="mano">4</span></td><td><span class="mano">1</span></td><td><span class="mano">2</span></td><td><span class="mano">1</span></td></tr></table>'
          '<div class="it"><b>b)</b> Indique (si hubiera) los sumideros y fuentes.</div>' + mano('sumideros: ninguno · fuentes: A y E') +
          '<div class="it"><b>c)</b> Encuentre todas las trayectorias de A a B.</div>' + mano('A C D F B &nbsp;y&nbsp; A D F B') +
          '<div class="it"><b>d)</b> Buscar la trayectoria de peso mínimo entre A y F:</div>' + mano('A C D F, peso 1 + 2 + 9 = 12') +
          '<div class="it"><b>e)</b> El digrafo es plano?</div><div class="ind">Si su respuesta es afirmativa, redibújelo y verifique el Teorema de Euler.</div>' +
          mano('Sí: la arista (D, F) se pasa por fuera · 6 − 9 + 5 = 2 <span class="atras">(sigue atrás)</span>') + '<div class="clear"></div></div>')
    # 4
    h += ('<div class="ej"><div class="der">' + img('modelo-p2-arbol.png', 140) + '</div>'
          '<p class="en"><b>4.&nbsp;&nbsp; Considere el árbol binario con raíz de la figura e identifique:</b></p>'
          '<div class="it"><b>a)</b> El camino desde la raíz 5 hasta el nodo 9. ' + '<span class="mano" style="margin:0">5, 10, 8, 9</span></div>'
          '<div class="it"><b>b)</b> Los hijos de 8. <span class="mano" style="margin:0">7 y 9</span></div>'
          '<div class="it"><b>c)</b> Las hojas del árbol. <span class="mano" style="margin:0">1, 4, 6, 9, 11</span></div>'
          '<div class="it"><b>d)</b> Altura del nodo 7. <span class="mano" style="margin:0">3 (5 → 10 → 8 → 7)</span></div>'
          '<div class="it"><b>e)</b> Cuántos caminos diferentes de longitud 4 hay? Identifíquelos.</div>' + mano('uno solo: 5, 10, 8, 7, 6') +
          '<div class="it"><b>f)</b> Identificar cuáles de los siguientes recorridos corresponden a los recorridos: &nbsp;Profundidad “' + linea('1', 22) + '” , &nbsp;Anchura “' + linea('5', 22) +
          '” &nbsp;(Indicar el número correspondiente en cada caso).</div>'
          '<table class="op" style="margin-left:40pt;font-size:10.6pt"><tr><td><b>1)</b> 5,3,1,4,10,8,7,6,9,11</td><td><b>2)</b> 1,6,5,4,3,10,7,9,8,11</td><td><b>3)</b> 1,3,4,5,6,7,8,9,10,11</td></tr>'
          '<tr><td><b>4)</b> 1,6,7,4,3,8,9,10,11,5</td><td><b>5)</b> 5,3,10,1,4,8,11,7,9,6</td><td><b>6)</b> 1,7,6,5,3,4,9,8,10,11</td></tr></table></div>')
    # 5 (árbol de la expresión)
    h += ('<div class="ej"><p class="en"><b>5.&nbsp;&nbsp; Dibuje el árbol binario correspondiente a la siguiente expresión: &nbsp;[(( 2x+5 ) .z) + 3y ]<sup>2</sup>. (6+w)</b></p>' +
          mano('la raíz es el último producto: * con [ … ]² a la izquierda y (6 + w) a la derecha <span class="atras">(sigue atrás)</span>') + '</div>')
    # 5 (tabla)
    tabla = [(1, 1, 1, 0), (1, 1, 0, 1), (1, 0, 1, 1), (1, 0, 0, 0), (0, 1, 1, 1), (0, 1, 0, 1), (0, 0, 1, 0), (0, 0, 0, 1)]
    h += ('<div class="ej"><div class="der"><table class="tb"><tr><th>a</th><th>b</th><th>c</th><th>f<sub>a,b,c</sub></th></tr>' +
          ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td><b>{f}</b></td></tr>' for a, b, c, f in tabla) + '</table></div>'
          '<p class="en"><b>5.&nbsp;&nbsp; Dada la siguiente tabla, obtener las funciones canónicas:</b></p>'
          '<div class="it">FND (∑) &nbsp;f(a,b,c)= ' + '<span class="mano" style="margin:0">a.b.c′ + a.b′.c + a′.b.c + a′.b.c′ + a′.b′.c′</span></div>'
          '<div class="it">FNC (∏) &nbsp;f(a,b,c)= ' + '<span class="mano" style="margin:0">(a′+b′+c′) . (a′+b+c) . (a+b+c′)</span></div>'
          '<div class="it">(las tildes representan la variable complementada)</div>' +
          mano('FND: una suma por cada fila con 1 · FNC: un factor por cada fila con 0') + '<div class="clear"></div></div>')
    # 6
    h += ('<div class="ej"><p class="en"><b>6.&nbsp;&nbsp; Dada la siguiente expresión</b> &nbsp;<span class="f">f(a, b, c, d) = (<span class="ov">a.b</span> + <span class="ov"><span class="ov">a</span>.d</span>).(a.d)</span></p>'
          '<div class="it"><b>a)</b> Dibuje el circuito combinatorio de la función original.</div>' +
          mano('dos NAND (a, b) y (a′, d) → OR; un AND (a, d); un AND final <span class="atras">(sigue atrás)</span>') + '</div>')
    # 7
    h += ('<div class="ej"><p class="en"><b>7.&nbsp;&nbsp; Dada la función <i>f(a,b,c) = a + b.c</i>.</b> - Complete algebraicamente la función y determine la FND y FNC.</p>' +
          mano('FND = a.b.c + a.b.c′ + a.b′.c + a.b′.c′ + a′.b.c') + mano('FNC = (a + b + c) . (a + b + c′) . (a + b′ + c) <span class="atras">(sigue atrás)</span>') + '</div>')
    return h + '</div>'


# ───────────────────────── desarrollo ─────────────────────────
def svg_digrafo():
    """el digrafo de la 3 redibujado: la arista (D, F) pasa por fuera, a la derecha de E"""
    P = {'B': (50, 40), 'F': (215, 32), 'E': (282, 150), 'A': (48, 140), 'C': (125, 222), 'D': (240, 226)}
    rectas = [('F', 'B', 7), ('B', 'D', 3), ('E', 'B', 3), ('E', 'F', 3), ('E', 'D', 5), ('A', 'C', 1), ('A', 'D', 5), ('C', 'D', 2)]
    s = (f'<svg viewBox="0 0 380 270" width="250" xmlns="http://www.w3.org/2000/svg"><defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{AZUL}"/></marker></defs><g stroke="{AZUL}" stroke-width="1.6" fill="none">')
    etis = ''
    for u, v, w in rectas:
        (x1, y1), (x2, y2) = P[u], P[v]
        dx, dy = x2 - x1, y2 - y1; L = (dx * dx + dy * dy) ** .5
        s += f'<line x1="{x1 + dx / L * 7:.1f}" y1="{y1 + dy / L * 7:.1f}" x2="{x2 - dx / L * 8:.1f}" y2="{y2 - dy / L * 8:.1f}" marker-end="url(#fl)"/>'
        mx, my = (x1 + x2) / 2 - dy / L * 11, (y1 + y2) / 2 + dx / L * 11
        etis += f'<text x="{mx:.0f}" y="{my + 5:.0f}">{w}</text>'
    s += f'<path d="M248,232 C360,262 372,-14 222,26" marker-end="url(#fl)"/></g>'
    etis += '<text x="352" y="118">9</text>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{AZUL}"/>' for x, y in P.values())
    nombres = {'B': (-22, -6), 'F': (-4, -12), 'E': (10, 4), 'A': (-24, 6), 'C': (-6, 24), 'D': (6, 22)}
    s += f'<g font-family="Mano" font-size="20" fill="{AZUL}">' + etis + ''.join(f'<text x="{P[k][0] + dx}" y="{P[k][1] + dy}">{k}</text>' for k, (dx, dy) in nombres.items())
    s += '</g></svg>'
    return s


def svg_arbol():
    """el árbol de [((2x + 5)·z) + 3y]² · (6 + w): x por recorrido en orden, y por nivel"""
    arbol = ('*', ('^', ('+', ('*', ('+', ('*', ('2',), ('x',)), ('5',)), ('z',)), ('*', ('3',), ('y',))), ('2',)), ('+', ('6',), ('w',)))
    pos, aristas = [], []
    cont = itertools.count()
    def recorrer(n, nivel):
        hijos = n[1:]
        xs = []
        if hijos: xs.append(recorrer(hijos[0], nivel + 1))
        mio = (next(cont) * 32 + 22, nivel * 42 + 22)
        if len(hijos) > 1: xs.append(recorrer(hijos[1], nivel + 1))
        pos.append((mio, n[0]))
        aristas.extend((mio, x) for x in xs)
        return mio
    recorrer(arbol, 0)
    ancho = max(p[0][0] for p in pos) + 24; alto = max(p[0][1] for p in pos) + 24
    s = f'<svg viewBox="0 0 {ancho} {alto}" width="{ancho * .72:.0f}" xmlns="http://www.w3.org/2000/svg"><g stroke="{AZUL}" stroke-width="1.4">'
    s += ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in aristas) + '</g>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{AZUL}" stroke-width="1.4"/>' for (x, y), _ in pos)
    s += f'<g font-family="Mano" font-size="19" fill="{AZUL}" text-anchor="middle">' + ''.join(f'<text x="{x}" y="{y + 6}">{t}</text>' for (x, y), t in pos) + '</g></svg>'
    return s


def desarrollo():
    fila = lambda n, c: f'<div class="fila"><div class="n">{n}</div><div class="pt">—</div><div class="c">{c}</div></div>'
    h = '<div class="dev" style="break-before:page"><div class="devcab"><b>Desarrollo</b><span>Modelo de Parcial N° 2</span></div><div class="filas">'
    h += fila(3, '<div class="rot">e) El digrafo redibujado sin cruces</div>' + svg_digrafo() +
              '<div class="mano">La arista (D, F) cruzaba a (E, B): se lleva por fuera, por la derecha de E.<br>Euler (grafo plano y conexo): N − S + R = 2 → 6 nodos − 9 arcos + 5 regiones (4 adentro y la de afuera) = 2 ✓</div>')
    h += fila(5, '<div class="rot">Árbol de [((2x + 5)·z) + 3y]² · (6 + w)</div>' + svg_arbol() +
              '<div class="mano">Las hojas son los operandos (2, x, 5, z, 3, y, 2, 6, w) y los nodos internos, las operaciones. La raíz es la que se hace última: el producto de [ … ]² por (6 + w).</div>')
    h += fila(6, '<div class="rot">a) El circuito</div>' + img('modelo-p2-circuito.png', 240) +
              '<div class="mano">(a.b)′ y (a′.d)′ son dos NAND (la segunda con a negada), van a una OR, y el resultado entra a un AND con a.d.<br>'
              'Simplificando: (a.b)′ + (a′.d)′ = a′ + b′ + a + d′ = 1 (porque a + a′ = 1), así que f = 1 . (a.d) = a.d.</div>')
    h += fila(7, '<div class="mano">Completar: a = a.(b + b′).(c + c′) = a.b.c + a.b.c′ + a.b′.c + a.b′.c′ &nbsp;y&nbsp; b.c = b.c.(a + a′) = a.b.c + a′.b.c<br>'
                 'FND (sin repetir a.b.c): a.b.c + a.b.c′ + a.b′.c + a.b′.c′ + a′.b.c &nbsp;(las filas 111, 110, 101, 100 y 011)<br>'
                 'FNC: a + b.c = (a + b).(a + c) = (a + b + c.c′).(a + c + b.b′) = (a + b + c).(a + b + c′).(a + b′ + c) &nbsp;(las filas 000, 001 y 010, donde f = 0)</div>')
    return h + '</div></div>'


def main():
    comprobar()
    chromium = A.chromium()
    destino = os.path.join(MAT, 'p2', 'parciales', 'modelo-parcial-2-resuelto.pdf')
    with tempfile.TemporaryDirectory() as tmp:
        import pymupdf
        crudo = os.path.join(tmp, 'm.pdf')
        SP.a_pdf(hoja() + desarrollo(), crudo, chromium, CSS)
        d = pymupdf.open(crudo)
        d.set_metadata({'title': 'LED · Modelo de Parcial N° 2 (resuelto)', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
        d.del_xml_metadata()
        d.save(destino, garbage=4, deflate=True)
        print(os.path.relpath(destino, RAIZ), len(d), 'páginas')


if __name__ == '__main__':
    main()
