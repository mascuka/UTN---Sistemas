#!/usr/bin/env python3
"""Lógica y Estructuras Discretas (LED): los quiz del 1º y del 2º parcial, el del final (todo junto) y los bancos en PDF.

Arma, desde una sola lista de preguntas:
- quiz/led-1er-parcial.json   Lógica proposicional, predicados, inducción y divisibilidad, conjuntos (unidades 1 a 4).
- quiz/led-2do-parcial.json   Combinatoria, relaciones y funciones, estructuras algebraicas y Boole, grafos y árboles (unidad 4
                              en lo de conteo y unidades 5 a 7).
- quiz/led-final.json         Las dos cosas juntas.
- material/logica-y-estructuras-discretas/p1/teorico/banco-de-preguntas.pdf y p2/teorico/banco-de-preguntas.pdf.

De dónde sale: el recuperatorio del 1º parcial y los tres temas del 2º parcial del campus (2023), las capturas de otro
1º parcial hecho en máquina, los cuestionarios U1, U2, U4 (combinatoria), U5, U6 y U7 (grafos y árboles) del campus y las
preguntas de opción múltiple de los 1º parciales escritos (temas A y B, 13/05/2023). No se publican las capturas ni las revisiones: van transcriptas, sin los datos del
intento. Las figuras de la cátedra (grafos, árboles, el circuito) están en quiz/img/led/; los diagramas de Venn se
dibujan acá. Cada respuesta se revisó con la teoría de los apuntes de la cátedra, y las de tablas y cuentas se
comprueban al correr el script. Las tablas para completar del campus quedan como preguntas de una o varias respuestas.

Desde la raíz:
  python3 herramientas/quiz/led_quiz.py           (los tres quiz)
  python3 herramientas/quiz/led_quiz.py --pdf     (además, los dos bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, itertools, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'logica-y-estructuras-discretas')
sys.path.insert(0, AQUI)
import aco  # noqa: E402  (las mismas formas de escribir las preguntas y el mismo banco en PDF)
from aco import varias, vf, escribir  # noqa: E402


def una(en, ops, ex, f, **k):
    """como la de ACO (mezcla fija por enunciado), pero «Ninguna de las otras…» también queda al final"""
    fin = [o for o in ops if 'ninguna de las' in o.lower()]
    return aco.una(en, [o for o in ops if o not in fin], ex, f, **k) if not fin else _al_final(aco.una(en, [o for o in ops if o not in fin], ex, f, **k), fin)


def _al_final(q, fin):
    q['op'] += aco._ops(fin)
    return q

# Fuentes
REC = '1º parcial · recuperatorio · campus 26/07/2023'
P1C = '1º parcial en máquina · campus'
CU1, CU2 = 'Cuestionario U1 · campus', 'Cuestionario U2 · campus'
TA, TB = '1º parcial · Tema A · 13/05/2023', '1º parcial · Tema B · 13/05/2023'
P2 = '2º parcial · campus 01/07/2023'
PRAC = aco.PRAC

VF = (True, False)
imp = lambda a, b: (not a) or b
bic = lambda a, b: a == b
filas2 = list(itertools.product(VF, VF))
filas3 = list(itertools.product(VF, VF, VF))
LV = {True: 'V', False: 'F'}


# ───────────────────────── Figuras ─────────────────────────
def fig(nombre, alt, alto=240):
    return (f'<img src="quiz/img/led/{nombre}" alt="{alt}" style="display:block;max-width:100%;max-height:{alto}px;'
            'background:#fff;border-radius:6px;margin:8px 0">')


def venn(sombra, uid, color='#cbd5e1'):
    """Diagrama de Venn de A, B y C con las regiones de «sombra» pintadas; cada región es (en A, en B, en C)."""
    circ = {'A': (112, 96), 'B': (182, 96), 'C': (147, 152)}
    r = 62
    defs = ''
    for k, (x, y) in circ.items():
        defs += (f'<clipPath id="{uid}{k}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'
                 f'<mask id="{uid}m{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="294" height="236">'
                 f'<rect width="294" height="236" fill="#fff"/><circle cx="{x}" cy="{y}" r="{r}" fill="#000"/></mask>')
    pint = ''
    for reg in sombra:
        h = f'<rect x="3" y="3" width="288" height="230" fill="{color}"/>'
        for dentro, k in zip(reg, 'ABC'):
            h = f'<g clip-path="url(#{uid}{k})">{h}</g>' if dentro else f'<g mask="url(#{uid}m{k})">{h}</g>'
        pint += h
    bordes = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y in circ.values())
    return (f'<svg viewBox="0 0 294 236" width="250" style="display:block;margin:8px 0;max-width:100%" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{defs}</defs><rect x="1" y="1" width="292" height="234" fill="#fff" stroke="#334155" stroke-width="2"/>{pint}'
            f'<g fill="none" stroke="#334155" stroke-width="1.8">{bordes}</g>'
            '<g font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0f172a">'
            '<text x="70" y="70">A</text><text x="214" y="70">B</text><text x="142" y="200">C</text><text x="270" y="224">U</text></g></svg>')


def tt(cab, filas):
    """tabla de verdad chica (todas las celdas iguales)"""
    h = '<div class="qz-tabla"><table><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '</table></div>'


def neg(s):
    return f'<span style="text-decoration:overline">{s}</span>'


# ───────────────────────── Comprobaciones (tablas y cuentas) ─────────────────────────
def comprobar():
    # Recuperatorio: (p ∧ ~q) ∧ (p → q) es contradicción
    assert not any((p and not q) and imp(p, q) for p, q in filas2)
    # (p → q) ↔ (~p ∨ q) y ~(p ∧ q) ↔ (~p ∨ ~q): tautologías
    assert all(bic(imp(p, q), (not p) or q) for p, q in filas2)
    assert all(bic(not (p and q), (not p) or (not q)) for p, q in filas2)
    # P1: p → q y su contraria P2: ~p → ~q
    P1 = lambda p, q: imp(p, q)
    P2_ = lambda p, q: imp(not p, not q)
    assert all(bic(bic(P1(p, q), P2_(p, q)), bic(q, p)) for p, q in filas2)
    assert len({P1(p, q) and P2_(p, q) for p, q in filas2}) == 2           # contingencia
    assert all(P1(p, q) or P2_(p, q) for p, q in filas2)                     # tautología
    # Recuperatorio, tabla del razonamiento p → ~q, q ↔ (p ∨ r) ∴ q ∧ r
    c7 = [bic(q, p or r) for p, q, r in filas3]
    assert c7 == [True, True, False, False, True, False, False, True]       # la tabla dada tenía F en la fila 8
    c9 = [imp(p, not q) and bic(q, p or r) for p, q, r in filas3]
    c10 = [imp(a, q and r) for a, (p, q, r) in zip(c9, filas3)]
    assert c10[3] is True and c10[7] is False                                # fila 4 mal en la dada; falla en la 8
    # Máquina: P = ~(p ∨ r) → (q ↔ ~p)
    B = [p or r for p, q, r in filas3]
    D = [bic(q, not p) for p, q, r in filas3]
    Pp = [imp(not b, d) for b, d in zip(B, D)]
    assert B == [True, True, True, True, True, False, True, False]
    assert D == [False, False, True, True, True, True, False, False]
    assert Pp == [True] * 7 + [False]
    # Cuestionario U1: p ∧ (q ∨ r), q ↔ (~r ∨ p) ∴ q → p es válido
    assert all(imp((p and (q or r)) and bic(q, (not r) or p), imp(q, p)) for p, q, r in filas3)
    # Máquina: ~p → q, ~q ↔ (p ∨ r) ∴ q ∧ ~r es falacia y falla con p = V, q = F
    malas = [(p, q, r) for p, q, r in filas3 if imp(not p, q) and bic(not q, p or r) and not (q and not r)]
    assert malas == [(True, False, True), (True, False, False)]
    # Tema A 10: P ↔ Q, Q → Q, P ∴ Q válido; Tema B 10: P → Q, Q → P ∴ P inválido
    assert all(imp(bic(p, q) and imp(q, q) and p, q) for p, q in filas2)
    assert not all(imp(imp(p, q) and imp(q, p), p) for p, q in filas2)
    # Conjuntos del recuperatorio
    U = set('abcdefghij'); A, Bc, C = set('abefg'), set('bcde'), set('ahij')
    assert (U - C) - (A & Bc) == set('cdfg') and (A | Bc) - (Bc & C) == set('abcdefg')
    # Partición de A = {a, b, c, {a,d}, d, e, f, g}
    ad = frozenset('ad')
    Aset = {'a', 'b', 'c', ad, 'd', 'e', 'f', 'g'}
    def es_particion(fam):
        return all(fam) and set().union(*fam) == Aset and sum(len(x) for x in fam) == len(Aset)
    ops = [[{'e', 'b', ad}, {'c', 'a', 'd', 'f'}, {'g'}], [{'g', 'f'}, {ad, 'b', 'e'}, {'c'}],
           [{'a', 'b'}, {'d', 'e', 'f', 'g'}, {'c'}, {ad}, set()], [{'a', 'b'}, {'d', 'e', 'f', 'g'}, {'c'}, {'a', 'd'}],
           [{'g', 'd', 'f'}, {ad, 'b', 'e'}, {'a', 'f', 'c'}], [{'a', 'b'}, {'d', 'e', 'f', 'g'}, {'c'}, {ad}],
           [{'g', 'd'}, {'c', ad, 'b', 'e'}, {'f', 'a'}], [{'a', 'b'}, {'g', 'f', 'e'}, {'c'}, {frozenset('a'), frozenset('d')}]]
    assert [es_particion(f) for f in ops] == [True, False, False, False, False, True, True, False]
    # Composición R ∘ S (primero S, después R)
    R = {('a', 'd'), ('c', 'b'), ('c', 'a'), ('b', 'd'), ('d', 'd'), ('d', 'c')}
    S = {('a', 'd'), ('c', 'a'), ('b', 'c'), ('b', 'b')}
    assert {(x, z) for x, y in S for y2, z in R if y == y2} == {('b', 'd'), ('a', 'c'), ('b', 'a'), ('c', 'd'), ('b', 'b'), ('a', 'd')}
    # Clausuras de R = {(a,b),(b,c),(a,a),(d,d),(d,b),(c,c)} en {a,b,c,d}
    R2 = {('a', 'b'), ('b', 'c'), ('a', 'a'), ('d', 'd'), ('d', 'b'), ('c', 'c')}
    assert {(x, x) for x in 'abcd'} - R2 == {('b', 'b')}
    assert {(y, x) for x, y in R2} - R2 == {('b', 'a'), ('c', 'b'), ('b', 'd')}
    assert {(x, z) for x, y in R2 for y2, z in R2 if y == y2} - R2 == {('a', 'c'), ('d', 'c')}
    # Función booleana f(a, b, c) = ~(a(b + c)) + b(~c + a)
    f = [int((not (a and (b or c))) or (b and ((not c) or a))) for a, b, c in itertools.product((0, 1), repeat=3)]
    assert f == [1, 1, 1, 1, 1, 0, 1, 1]
    # Circuito: f = ~(~(ab)·c) · ~((~a + c)(~b + ~c)) = a(b + ~c); la otra opción es a + b + c
    for a, b, c in itertools.product((0, 1), repeat=3):
        circ = (not ((not (a and b)) and c)) and (not (((not a) or c) and ((not b) or (not c))))
        assert bool(circ) == bool(a and (b or not c))
    assert any(bool(a and (b or not c)) != bool(a or b or c) for a, b, c in itertools.product((0, 1), repeat=3))
    # Grafo ponderado G (2º parcial)
    import heapq
    W = {('a', 'b'): 2, ('b', 'c'): 4, ('a', 'f'): 5, ('c', 'h'): 3, ('f', 'g'): 4, ('g', 'h'): 7, ('a', 'd'): 6, ('d', 'b'): 2,
         ('d', 'f'): 4, ('d', 'g'): 5, ('b', 'g'): 6, ('b', 'e'): 1, ('e', 'c'): 3, ('e', 'g'): 3, ('e', 'h'): 5}
    ady = {}
    for (u, v), w in W.items():
        ady.setdefault(u, {})[v] = w; ady.setdefault(v, {})[u] = w
    assert len(ady['a']) == 3 and len(ady['g']) == 5
    dist = {'a': 0}; cola = [(0, 'a')]
    while cola:
        d, u = heapq.heappop(cola)
        for v, w in ady[u].items():
            if d + w < dist.get(v, 99): dist[v] = d + w; heapq.heappush(cola, (d + w, v))
    assert dist['h'] == 8
    peso = lambda aristas: sum(W.get((u, v), W.get((v, u))) for u, v in aristas)
    A_ = [('a', 'b'), ('b', 'c'), ('a', 'f'), ('b', 'd'), ('b', 'e'), ('e', 'g'), ('e', 'h')]
    C_ = [('a', 'd'), ('d', 'g'), ('f', 'g'), ('b', 'g'), ('b', 'e'), ('e', 'c'), ('c', 'h')]
    E_ = [('a', 'b'), ('b', 'd'), ('b', 'e'), ('e', 'g'), ('f', 'g'), ('e', 'c'), ('c', 'h')]
    assert (peso(A_), peso(C_), peso(E_)) == (22, 28, 18)
    # Kruskal: el mínimo pesa 18
    padre = {x: x for x in ady}
    def raiz(x):
        while padre[x] != x: x = padre[x]
        return x
    total = 0
    for (u, v), w in sorted(W.items(), key=lambda t: t[1]):
        if raiz(u) != raiz(v): padre[raiz(u)] = raiz(v); total += w
    assert total == 18
    # Divisibilidad: a | b y b | c no implica b | (a − c)
    assert (2 % 1 == 0) and (4 % 2 == 0) and ((1 - 4) % 2 != 0)
    # Conteo
    assert 2 ** 5 == 32 and 4 * 4 == 16
    assert all(sum(3 * i + 2 for i in range(1, n + 1)) * 2 == n * (3 * n + 7) for n in range(1, 50))
    assert all(sum(4 * i + 1 for i in range(1, n + 1)) == n * (2 * n + 3) for n in range(1, 50))
    assert all(sum(i * i for i in range(1, n + 1)) * 6 == n * (n + 1) * (2 * n + 1) for n in range(1, 50))
    # Cuestionarios U4 a U7
    from math import comb, perm
    assert comb(40, 25) == 40225345056 and 3 * perm(6, 4) == 1080 and perm(26, 3) * 10 ** 2 == 1560000

    def props(R, A):
        refl = all((x, x) in R for x in A)
        sim = all((y, x) in R for x, y in R)
        anti = all(x == y or (y, x) not in R for x, y in R)
        trans = all((x, w) in R for x, y in R for z, w in R if y == z)
        return refl, sim, anti, trans
    A4 = range(1, 5)
    assert props({(2, 2), (3, 3), (1, 1)}, A4) == (False, True, True, True)
    assert props({(1, 2), (2, 2), (3, 1), (1, 1), (3, 4), (3, 2), (4, 4), (3, 3)}, A4) == (True, False, True, True)
    assert props({(x, y) for x in (1, 3, 5, 7, 9) for y in (1, 3, 5, 7, 9) if x >= y}, (1, 3, 5, 7, 9)) == (True, False, True, True)
    f, g = {1: 1, 2: 3, 3: 4, 4: 2}, {1: 4, 2: 1, 3: 2, 4: 2}
    assert {x: f[g[x]] for x in A4} == {1: 2, 2: 1, 3: 3, 4: 3} and {x: g[f[x]] for x in A4} == {1: 4, 2: 2, 3: 2, 4: 1}
    col = lambda h: ''.join(str(int(bool(h(a, b, c)))) for a, b, c in itertools.product((0, 1), repeat=3))
    assert col(lambda a, b, c: (not a and not b and not c) or (a and not b and c) or (a and b and not c) or (a and b and c)) == '10000111'
    assert col(lambda a, b, c: (not (a and b or b and c)) and a and not c) == '00001000'
    fT, gT = '01000011', '11000011'
    mint = lambda t: {i for i, v in enumerate(t) if v == '1'}
    assert mint(fT) == {0b001, 0b110, 0b111} and {i for i in range(8) if gT[i] == '0'} == {0b010, 0b011, 0b100, 0b101}
    # 5 ceros y 4 con x = 0: los 3 unos llevan x
    for t in ([(1, 0, 1), (1, 1, 0), (1, 1, 1)], [(1, 0, 0), (1, 0, 1), (1, 1, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1)]):
        ceros = [r for r in itertools.product((0, 1), repeat=3) if r not in t]
        assert len(ceros) == 5 and sum(r[0] == 0 for r in ceros) == 4
    # salidas en 1 cuando a = 0
    opciones = [lambda a, b, c: a or (b and not c), lambda a, b, c: a or (not b and not c), lambda a, b, c: (not b and c) or not a,
                lambda a, b, c: (b and c) or a, lambda a, b, c: (not b and c) or a, lambda a, b, c: (not a) or (b and not c)]
    assert [all(h(0, b, c) for b, c in itertools.product((0, 1), repeat=2)) for h in opciones] == [False, False, True, False, False, True]
    # circuito 2: la fórmula que se lee de las compuertas
    for a, b, c in itertools.product((0, 1), repeat=3):
        arriba = (not (a and b)) or c
        abajo = not ((not ((not a) and c)) and ((not b) or (not c)))
        assert (arriba and abajo) == (((not (a and b)) or c) and not ((not ((not a) and c)) and ((not b) or (not c))))
    # grafo ponderado A a F: Kruskal da 24 y los pesos de las opciones A, B y D
    W2 = {('A', 'C'): 7, ('A', 'E'): 4, ('A', 'F'): 7, ('B', 'C'): 8, ('C', 'E'): 6, ('B', 'E'): 7, ('B', 'F'): 5, ('B', 'D'): 3, ('D', 'F'): 4}
    padre2 = {k: k for k in 'ABCDEF'}

    def raiz2(x):
        while padre2[x] != x: x = padre2[x]
        return x
    total = 0
    for (u, v), w in sorted(W2.items(), key=lambda t: t[1]):
        if raiz2(u) != raiz2(v): padre2[raiz2(u)] = raiz2(v); total += w
    assert total == 24
    peso = lambda aristas: sum(W2[tuple(sorted(e))] for e in aristas)
    assert peso(['CA', 'CB', 'BE', 'BF', 'FD']) == 31 and peso(['AE', 'CE', 'EB', 'BD', 'DF']) == 24 and peso(['AC', 'AE', 'AF', 'CB', 'BD']) == 29
    # árbol con raíz a
    hijos = {'a': 'be', 'b': 'cd', 'c': 'x', 'x': 'yz', 'e': 'f', 'f': 'gpr', 'p': 'qs'}
    nodos = set(hijos) | {h for v in hijos.values() for h in v}
    nivel = {'a': 0}
    for v in 'abcxefp':
        for h in hijos[v]: nivel[h] = nivel[v] + 1
    assert len(hijos) == 7 and len(nodos - set(hijos)) == 7 and max(map(len, hijos.values())) == 3
    assert nivel['x'] == 3 and max(nivel.values()) == 4 and sum(n == 4 for n in nivel.values()) == 4


# ───────────────────────── 1º parcial ─────────────────────────
S1 = [  # Proposiciones y lenguaje simbólico
    una('¿Cuál es la <b>recíproca</b> de la proposición «<b>Si compro las entradas, voy al cine</b>»?',
        ['Si no compro las entradas, no voy al cine', '*Si voy al cine, compro las entradas', 'Si no voy al cine, no compro las entradas'],
        'La recíproca da vuelta el condicional: de p → q pasa a q → p. «Si no compro…, no voy…» es la contraria (~p → ~q) y «Si no voy…, no compro…» es la contrarrecíproca (~q → ~p), la única equivalente a la original.', CU1),
    una('¿Cuál es la <b>contraria</b> de «<b>Si gano la beca, entonces viajaré a Canadá</b>» (p → q)?',
        ['No gané la beca, igual me voy a Canadá', 'Si no viajé a Canadá, entonces no gané la beca', 'Si viajo a Canadá, entonces gané la beca', '*Si no gano la beca, entonces no viajaré a Canadá'],
        'La contraria niega antecedente y consecuente sin darlos vuelta: ~p → ~q. «Si no viajé…, no gané…» es la contrarrecíproca y «Si viajo…, gané…» es la recíproca.', CU1),
    una('Con <b>p</b>: la figura es cuadrilátero, <b>q</b>: la figura tiene cuatro lados, <b>r</b>: la figura es triángulo y <b>s</b>: la figura tiene tres lados, ¿cuál es la forma simbólica de «<b>Si tiene cuatro lados, entonces es un cuadrilátero y no tiene tres lados</b>»?',
        ['*q → (p ∧ ~s)', 'p → (q ∧ ~s)', 'q ↔ (p ∧ ~r)', '(q → p) ∧ ~s'],
        '«Si tiene cuatro lados» es el antecedente (q). El consecuente junta dos cosas con «y»: es cuadrilátero (p) y no tiene tres lados (~s). La r (triángulo) no aparece en la frase.', CU1),
    una('¿Qué expresión corresponde a «<b>Viajaré a París o a Roma si y sólo si no es cierto que dejo de trabajar y pierdo mis acciones</b>» (p: viajo a París, q: viajo a Roma, r: dejo de trabajar, s: pierdo mis acciones)?',
        ['*(p ⊻ q) ↔ ~(r ∧ s)', '(p ⊻ q) → ~(r ∧ s)', '(p ⊻ q) ↔ (~r ∧ s)', '(p ∧ q) ↔ ~(r ∨ s)'],
        'Viajar a una de las dos ciudades es la disyunción (la cátedra la toma excluyente, ⊻); «si y sólo si» es el bicondicional, y «no es cierto que dejo de trabajar y pierdo mis acciones» niega la conjunción entera: ~(r ∧ s).', CU1),
    una('Con <b>p</b>: la computación es difícil y <b>q</b>: los ingenieros deben saber computación, ¿cuál es la forma simbólica de «<b>Si la computación es difícil, entonces los ingenieros deben saber computación</b>»?',
        ['p ∧ q', 'p → ~q', '~p ∧ ~q', '~q → p', '*p → q', 'p ∨ q'],
        '«Si… entonces…» es el condicional, con el antecedente primero: p → q.', CU1),
    una('En «<b>Si no es cierto que las estrellas emiten luz y que los planetas la reflejan, entonces éstos no giran alrededor de ellas</b>», ¿cuáles son las proposiciones simples?',
        ['p: las estrellas // q: los planetas // r: los planetas giran alrededor de las estrellas',
         '*p: las estrellas emiten luz // q: los planetas reflejan la luz // r: los planetas giran alrededor de las estrellas',
         'p: las estrellas no emiten luz // q: los planetas no reflejan la luz // r: los planetas no giran alrededor de las estrellas',
         'p: las estrellas emiten luz y los planetas la reflejan // q: los planetas giran alrededor de las estrellas'],
        'Las proposiciones simples son afirmativas y tienen valor de verdad (un sujeto suelto como «las estrellas» no lo tiene). Las negaciones y el «y» son conectivos: la frase queda ~(p ∧ q) → ~r.', CU1),
    una('Con <b>p</b>: el planeta Kamino existe, <b>q</b>: el planeta Kamino figura en los archivos, <b>r</b>: un planeta existe, <b>s</b>: alguien borró el planeta de los archivos, <b>t</b>: un planeta figura en los archivos y <b>u</b>: alguien borró al planeta Kamino de los archivos, ¿cómo se escribe «<b>El planeta Kamino no figura en los archivos. Si un planeta no figura en los archivos, es porque no existe o bien porque alguien lo borró. El planeta Kamino existe. Por lo tanto, alguien borró al planeta Kamino del archivo.</b>»?',
        ['*~q ; ~t → (~r ∨ s) ; p ∴ u', '~q ; ~t → (~r ∧ s) ; p ∴ u', '~q ; t → (r ∨ ~s) ; p ∴ u', 'q ; ~t → (~r ∨ s) ; p ∴ s'],
        'Cada oración es una premisa: ~q («no figura»), ~t → (~r ∨ s) («si no figura, no existe o alguien lo borró») y p («existe»). Lo que sigue a «por lo tanto» es la conclusión: u.', P1C),
    una('Con <b>p</b>: pago mis impuestos, <b>q</b>: evito multas y <b>r</b>: obtengo descuentos, ¿cuál es la notación simbólica de «<b>Si pago mis impuestos, evito multas. Obtengo descuentos si, y sólo si, pago mis impuestos y evito multas. Pago mis impuestos u obtengo descuentos. Por lo tanto, si evito multas y obtengo descuentos, entonces pago mis impuestos.</b>»?',
        ['*p → q ; r ↔ (p ∧ q) ; p ∨ r ∴ (q ∧ r) → p', 'p → q ; (p ∧ q) → r ; p ∨ r ∴ (q ∧ r) → p', 'q → p ; r ↔ (p ∧ q) ; p ∧ r ∴ p → (q ∧ r)', 'p → q ; r ↔ (p ∨ q) ; p ∨ r ∴ (q ∧ r) → p'],
        '«Si, y sólo si» es bicondicional (no un condicional), «u» es disyunción y la conclusión es un condicional con antecedente «evito multas y obtengo descuentos».', P1C),
    una('«<b>El Álgebra de Boole y la Teoría de Conjuntos son temas de Matemática Discreta. Una función booleana se convierte en formas normales o por la tabla de verdad o por métodos algebraicos. Una función booleana se convierte en formas normales por método algebraico si y solo si aplico las leyes del Álgebra de Boole. Por lo tanto, si convierto en formas normales una función booleana por tabla de verdad, no aplico las leyes del Álgebra de Boole.</b>» Con p: el Álgebra de Boole es tema de MD, q: la Teoría de Conjuntos es tema de MD, r: se convierte por tabla de verdad, s: se convierte por métodos algebraicos y t: aplico las leyes del Álgebra de Boole, ¿cuál es el razonamiento en símbolos?',
        ['*P1: p ∧ q · P2: r ⊻ s · P3: s ↔ t · Q: r → ~t', 'P1: p ∨ q · P2: r ⊻ s · P3: s → t · Q: r ↔ ~t', 'P1: p ∨ q · P2: r ⊻ s · P3: t → s · Q: r ↔ ~t', 'P1: p ∧ q · P2: r ⊻ s · P3: s → t · Q: r ↔ ~t'],
        '«…y…» es conjunción (p ∧ q); «o por… o por…» es la disyunción excluyente (r ⊻ s); «si y solo si» es bicondicional (s ↔ t), y la conclusión «si… por tabla, no aplico las leyes» es un condicional: r → ~t.', CU1 + ' y ' + P1C),
    una('«<b>Si el consumo de energía es excesivo, entonces los costos no se reducen. Si los costos se reducen, invertiremos en nuevas tecnologías. Por lo tanto, no es cierto que, si el consumo de energía es excesivo, los costos se reducen e invertiremos en nuevas tecnologías.</b>» ¿Cuál es el razonamiento?',
        ['*P1: p → ~q · P2: q → r · Q: ~(p → (q ∧ r))', 'P1: p → ~q · P2: q → r · Q: ~(p → q) ∧ r', 'P1: p → q · P2: q → r · Q: ~(p → (q ∧ r))', 'P1: p → ~q · P2: q → r · Q: p → (q ∧ r)'],
        '«Los costos no se reducen» es ~q. En la conclusión, «no es cierto que» niega todo el condicional, y su consecuente es la conjunción «se reducen e invertiremos»: ~(p → (q ∧ r)).', CU1),
    una('«<b>Si la suma goza de la propiedad conmutativa, el orden de los sumandos no altera la suma. Si el orden de los sumandos altera la suma, entonces la suma no goza de la propiedad conmutativa. Por lo tanto, el orden de los sumandos no altera la suma, si y solo si, la suma goza de la propiedad conmutativa.</b>» Con p: la suma es conmutativa y q: el orden altera la suma, ¿cuál es la expresión correcta?',
        ['*P1: p → ~q · P2: q → ~p · Q: ~q ↔ p', 'P1: p ↔ ~q · P2: q → ~p · Q: ~q ↔ p', 'P1: p → q · P2: q → ~p · Q: ~q ↔ p', 'P1: p → ~q · P2: q → ~p · Q: ~q → p'],
        '«No altera» es ~q. Las dos premisas son condicionales (la segunda es la contrarrecíproca de la primera) y la conclusión es un bicondicional: ~q ↔ p.', CU1),
    una('«<b>Si el pueblo trabaja, entonces el país crece. La pobreza se reduce si y sólo si el pueblo trabaja. Por lo tanto, no es cierto que, si el pueblo no trabaja y la pobreza se reduce, entonces la calidad de vida no mejora.</b>» ¿Cuál es el razonamiento (p: el pueblo trabaja, q: el país crece, r: la pobreza se reduce, s: la calidad de vida mejora)?',
        ['P1: p → q · P2: p ↔ r · Q: ~((p ∧ r) → ~s)', '*P1: p → q · P2: r ↔ p · Q: ~((~p ∧ r) → ~s)', 'P1: q → p · P2: r ↔ p · Q: ~((~q ∧ r) → ~s)', 'P1: p → q · P2: r ↔ p · Q: ~((~p ∧ ~r) → ~s)'],
        'En la conclusión el antecedente es «el pueblo no trabaja y la pobreza se reduce» (~p ∧ r), el consecuente «no mejora» (~s), y el «no es cierto que» niega todo el condicional.', CU1),
    varias('Sean <b>P1: p → q</b> y <b>P2</b> la proposición <b>contraria</b> de P1. Indique las opciones correctas:',
           ['*P1 ↔ P2 ≡ q ↔ p', 'P1 ∧ P2 es una tautología', 'P1 ∧ P2 es una contradicción', 'P1 ∨ P2 es una contingencia', '*P1 ∧ P2 es una contingencia', '*P1 ∨ P2 es una tautología'],
           'La contraria es P2: ~p → ~q ≡ q → p. Entonces P1 ∧ P2 ≡ p ↔ q (a veces V, a veces F: contingencia), P1 ∨ P2 siempre es V (si p → q es F, es porque p = V y q = F, y ahí q → p es V) y P1 ↔ P2 da la misma tabla que q ↔ p.', REC),
]

S2 = [  # Tablas de verdad, equivalencia e implicación
    escribir('La equivalencia lógica de las proposiciones P y Q se cumple precisamente cuando la implicación doble entre ellas (P ↔ Q) es una… (una palabra)',
             ['tautología', 'tautologia', 'una tautología'], 'P ≡ Q significa que P ↔ Q es tautología: las dos tienen la misma tabla de verdad.', CU1, ph='Una palabra'),
    una('Sean P1(p, q, …, r) y P2(p, q, …, r) dos proposiciones compuestas. Se dice que P1 es <b>lógicamente equivalente</b> a P2 cuando:',
        ['P1 ↔ P2 es una contingencia', 'P1 → P2 es una tautología', 'P1 → P2 es una contingencia', '*P1 ↔ P2 es una tautología', 'P1 ↔ P2 es una contradicción'],
        'Equivalencia lógica (≡): el bicondicional es tautología. Si solo el condicional P1 → P2 es tautología, lo que hay es implicación lógica (P1 ⟹ P2).', CU1),
    vf('Sean P1 y P2 dos proposiciones compuestas. Si P1 ≡ P2, se cumple que P1 ∧ P2 es una tautología.', False,
       'Lo que es tautología es P1 ↔ P2. Si P1 y P2 son, por ejemplo, dos contradicciones equivalentes, P1 ∧ P2 es una contradicción.', CU1),
    vf('Sean P1 y P2 dos proposiciones compuestas. Si P1 ⟹ P2, se cumple que P2 → P1 es una tautología.', False,
       'La implicación lógica no se puede dar vuelta: p ∧ q ⟹ p, pero p → (p ∧ q) es F cuando p = V y q = F.', CU1),
    varias('¿Cuáles de las siguientes afirmaciones son verdaderas sabiendo que existe <b>implicación lógica</b> entre dos proposiciones compuestas P(p, q, …) y Q(p, q, …), en ese orden?',
           ['El condicional doble entre P y Q es una tautología', '*El condicional simple entre P y Q es una tautología', 'Son proposiciones diferentes sintácticamente pero con el mismo significado',
            '*Toda vez que P es verdadera, Q es verdadera', 'Ambas proposiciones tienen la misma tabla de verdad'],
           'P ⟹ Q quiere decir que P → Q es tautología: nunca pasa que P sea V y Q sea F. Las otras tres describen la equivalencia (P ≡ Q), que pide más.', CU1),
    una('Siendo <b>P: ~(p ∧ q)</b> y <b>Q: ~p ∨ ~q</b>, ¿son equivalentes?' + tt(['p', 'q', '~(p ∧ q)', '~p ∨ ~q', 'P ↔ Q'],
        [[LV[p], LV[q], LV[not (p and q)], LV[(not p) or (not q)], 'V'] for p, q in filas2]),
        ['*Sí: P ↔ Q es V en las cuatro filas (ley de De Morgan)', 'No: difieren cuando p = V y q = F', 'No: difieren cuando p = q = F', 'Solo cuando p y q son verdaderas'],
        'Las dos columnas son iguales (F, V, V, V), así que el bicondicional es tautología: P ≡ Q. Es la ley de De Morgan.', CU1),
    una('La proposición <b>P: (p → q) ↔ (~p ∨ q)</b> es:', ['*Una tautología', 'Una contradicción', 'Una contingencia'],
        'p → q y ~p ∨ q tienen la misma tabla (V, F, V, V): el bicondicional da V en todas las filas. Es la equivalencia que define el condicional.', P1C),
    una('La proposición <b>P: (p ∧ ~q) ∧ (p → q)</b> es:', ['Una tautología', '*Una contradicción', 'Una contingencia'],
        'p ∧ ~q es V solo con p = V y q = F, y justo ahí p → q es F. La conjunción da F en las cuatro filas.', REC),
    una('La proposición <b>((p ∧ q) ∨ q) → p</b>, sabiendo que p y q son proposiciones falsas, es:',
        ['Una proposición lógica simple', 'Una proposición lógica falsa', '*Una proposición lógica verdadera', 'Una regla de inferencia', 'Ninguna de las anteriores es correcta'],
        '(F ∧ F) ∨ F = F, y F → F = V.', TA),
    una('La proposición <b>((p ∧ q) ∨ q) → p</b>, sabiendo que q es verdadera y p es falsa, es:',
        ['Una proposición lógica simple', '*Una proposición lógica falsa', 'Una proposición lógica verdadera', 'Una regla de inferencia', 'Ninguna de las anteriores es correcta'],
        '(F ∧ V) ∨ V = V, y V → F = F.', TB),
    una('Una proposición lógica compuesta P que se sabe que es una contingencia, es también:',
        ['Una tautología', 'Una contradicción', '*Una proposición satisfacible', 'Una proposición no satisfacible', 'Ninguna de las anteriores es correcta'],
        'Satisfacible es la que tiene al menos una fila V. La contingencia tiene filas V y filas F, así que es satisfacible.', TA),
    varias('Dada la proposición <b>T: p → p</b>, indique las opciones correctas:',
           ['*T es una tautología', 'T es una contradicción', '*T es una proposición satisfacible', 'T es una contingencia', 'Ninguna de las anteriores es correcta'],
           'V → V = V y F → F = V: siempre es V. Toda tautología es además satisfacible.', TB),
    una('Sean R = (p → q) y S = (~p ∧ ~q). Indique la respuesta correcta:',
        ['R ⟹ S', '*S ⟹ R', 'R ≡ S', 'R es la contrarrecíproca de S', 'Ninguna de las anteriores es correcta'],
        'S solo es V con p = q = F, y en esa fila R también es V: S → R es tautología. Al revés no (con p = q = V, R es V y S es F).', TA),
    una('Sean R = (p → q) y S = (p ∨ ~q). Indique la respuesta correcta:',
        ['R ⟹ S', 'S ⟹ R', 'R ≡ S', 'R es la contrarrecíproca de S', '*Ninguna de las anteriores es correcta'],
        'S ≡ ~q ∨ p ≡ q → p: es la recíproca de R. No hay implicación en ningún sentido (R es V y S es F con p = F, q = V; S es V y R es F con p = V, q = F).', TB),
    varias('Dada <b>P(p,q,r) = ~(p ∨ r) → (q ↔ ~p)</b>, se armó esta tabla. ¿Qué es cierto?' +
           tt(['p', 'q', 'r', 'A: ~p', 'B: p ∨ r', 'C: ~(p ∨ r)', 'D: q ↔ ~p', 'P'],
              [['V', 'V', 'V', 'F', 'V', 'F', 'F', 'V'], ['V', 'V', 'F', 'F', 'V', 'F', 'F', 'V'], ['V', 'F', 'V', 'F', 'F', 'F', 'V', 'V'], ['V', 'F', 'F', 'F', 'F', 'F', 'V', 'V'],
               ['F', 'V', 'V', 'V', 'V', 'F', 'F', 'V'], ['F', 'V', 'F', 'V', 'F', 'V', 'V', 'V'], ['F', 'F', 'V', 'V', 'V', 'F', 'V', 'V'], ['F', 'F', 'F', 'V', 'F', 'V', 'F', 'F']]),
           ['*La columna B tiene errores en las filas 3 y 4', 'La columna C tiene errores', '*La columna D tiene errores en las filas 5 y 7', '*P es una contingencia', 'P es una tautología'],
           'Con p = V, p ∨ r es V siempre (filas 3 y 4 mal). La C sale bien de la B correcta. q ↔ ~p: en la fila 5 (q = V, ~p = V) es V y en la 7 (q = F, ~p = V) es F. P es F solo en la última fila: contingencia.', P1C),
    varias('Para el razonamiento <b>P1: p → ~q</b>, <b>P2: q ↔ (p ∨ r)</b>, <b>Q: q ∧ r</b> se armó esta tabla. ¿Qué es cierto?' +
           tt(['p', 'q', 'r', 'p → ~q', 'p ∨ r', '7: q ↔ (p ∨ r)', '8: q ∧ r', '9', '10: (P1 ∧ P2) → Q'],
              [['V', 'V', 'V', 'F', 'V', 'V', 'V', 'F', 'V'], ['V', 'V', 'F', 'F', 'V', 'V', 'F', 'F', 'V'], ['V', 'F', 'V', 'V', 'V', 'F', 'F', 'F', 'V'], ['V', 'F', 'F', 'V', 'V', 'F', 'F', 'F', 'F'],
               ['F', 'V', 'V', 'V', 'V', 'V', 'V', 'V', 'V'], ['F', 'V', 'F', 'V', 'F', 'F', 'F', 'F', 'V'], ['F', 'F', 'V', 'V', 'V', 'F', 'F', 'F', 'V'], ['F', 'F', 'F', 'V', 'F', 'F', 'F', 'V', 'F']]),
           ['*La columna 9 es (p → ~q) ∧ (q ↔ (p ∨ r))', '*La columna 7 tiene un error en la fila 8', '*La columna 8 es correcta', '*La columna 10 tiene un error en la fila 4', 'El razonamiento es válido'],
           'La 9 es P1 ∧ P2. En la fila 8 q = F y p ∨ r = F, así que q ↔ (p ∨ r) es V. En la fila 4, P1 ∧ P2 es F y el condicional da V. Con la tabla corregida, la fila 8 tiene P1 ∧ P2 = V y Q = F: el razonamiento es una falacia.', REC),
    una('¿El razonamiento <b>P1: p ∧ (q ∨ r)</b>, <b>P2: q ↔ (~r ∨ p)</b>, <b>Q: q → p</b> es válido?',
        ['*Sí: en las filas donde P1 ∧ P2 es V (p = V, q = V), Q también es V', 'No: falla cuando p = F, q = V y r = V', 'No: falla cuando p = V, q = F y r = V', 'No se puede saber sin conocer el valor de r'],
        'P1 obliga a p = V, y con p = V la conclusión q → p ya es V. La última columna (P1 ∧ P2) → Q da V en las 8 filas: es válido.', CU1),
    una('¿El razonamiento <b>~p → q</b>, <b>~q ↔ (p ∨ r)</b> ∴ <b>q ∧ ~r</b> es válido?',
        ['Sí: (P1 ∧ P2) → Q es tautología', '*No: con p = V y q = F las premisas son V y la conclusión F', 'No: falla solo cuando p = q = r = F', 'Sí: las premisas nunca son V a la vez'],
        'Con p = V y q = F: ~p → q es V (antecedente F), ~q ↔ (p ∨ r) es V ↔ V = V, y q ∧ ~r es F. Esas dos filas (r = V y r = F) hacen F el condicional: es una falacia.', P1C),
]

S3 = [  # Leyes, principios y razonamientos
    varias('Indique cuáles de los siguientes son <b>Principios Fundamentales de la Lógica Clásica</b>:',
           ['Falacia', '*Tercero Excluido', 'Consecuencia Lógica', 'Equivalencia Lógica', 'Inducción', '*No Contradicción', '*Identidad'],
           'Los tres principios: identidad (toda proposición es idéntica a sí misma), no contradicción (p ∧ ~p nunca es V) y tercero excluido (p ∨ ~p siempre es V).', CU1),
    una('Completá: «El principio de (1) establece que dadas dos proposiciones contradictorias entre sí, no pueden ser ambas verdaderas. El principio de (2) dice que dos proposiciones contradictorias entre sí no pueden ser ambas falsas. El principio de (3) establece que toda proposición es idéntica sólo a sí misma.»',
        ['*(1) No contradicción · (2) Tercero excluido · (3) Identidad', '(1) Tercero excluido · (2) No contradicción · (3) Identidad', '(1) Identidad · (2) Tercero excluido · (3) No contradicción', '(1) No contradicción · (2) Identidad · (3) Tercero excluido'],
        'No contradicción: p y ~p no son V a la vez. Tercero excluido: no hay una tercera opción, una de las dos es V (no pueden ser ambas F). Identidad: p ≡ p.', REC + ' y ' + CU1),
    varias('¿Cuáles de estas equivalencias son leyes lógicas válidas (V₀: tautología, F₀: contradicción)?',
           ['*p ∧ (p ∨ q) ≡ p', '*p ∨ (q ∧ p) ≡ p', '*p ∨ F₀ ≡ p', '*p ∧ V₀ ≡ p', '*p ∨ ~p ≡ V₀', 'p ∧ F₀ ≡ p', 'p ∨ ~p ≡ p', 'p ∨ V₀ ≡ p'],
           'Las dos primeras son absorción; p ∨ F₀ ≡ p y p ∧ V₀ ≡ p son las leyes de neutro (identidad) y p ∨ ~p ≡ V₀ es complemento (tercero excluido). Las otras están mal: p ∧ F₀ ≡ F₀ y p ∨ V₀ ≡ V₀ (dominación o acotación), y p ∨ ~p ≡ V₀, no p.', P1C + ' y ' + CU1),
    una('¿Qué ley es <b>p ∧ (p ∨ q) ≡ p</b>?', ['*Absorción', 'De Morgan', 'Distributiva', 'Idempotencia'],
        'Absorción: p ∧ (p ∨ q) ≡ p y p ∨ (p ∧ q) ≡ p. De Morgan es la de negar una conjunción o una disyunción.', P1C),
    una('¿Qué ley es <b>p ∧ V₀ ≡ p</b>?', ['*Neutro (identidad)', 'Dominación o acotación', 'Complemento', 'Absorción'],
        'V₀ es el neutro de la conjunción (como F₀ lo es de la disyunción). Dominación sería p ∧ F₀ ≡ F₀ o p ∨ V₀ ≡ V₀.', P1C),
    una('Una proposición <b>compuesta</b> como ~(p ∧ ~p), que <b>siempre es verdadera</b>, se denomina según su tabla de verdad:',
        ['*Tautología', 'Contradicción', 'Contingencia', 'Paradoja'], 'Siempre V: tautología. (Es el principio de no contradicción.)', P1C),
    varias('¿Cuáles de estas formas son reglas de inferencia (con su nombre bien puesto)?',
           ['*p, p → q ∴ q (modus ponens)', 'p → q, ~p ∴ ~q (modus tollens)', '*p → q, ~q ∴ ~p (modus tollens)', 'p → q, q ∴ p (modus ponens)',
            'p → q, q → r ∴ r → p (silogismo hipotético)', '*p → q, q → r ∴ p → r (silogismo hipotético)'],
           'Negar el antecedente (p → q, ~p ∴ ~q) y afirmar el consecuente (p → q, q ∴ p) son falacias, no reglas. r → p tampoco sale de p → q y q → r: lo que sale es p → r.', REC),
    una('¿Qué regla de inferencia representa este razonamiento? <b>P1:</b> Si el jueves se toma el examen, el viernes viajo. <b>P2:</b> El viernes no viajo. <b>Q:</b> El jueves no se tomará el examen.',
        ['*Modus tollens', 'Modus hipotético', 'Modus ponens'], 'p → q, ~q ∴ ~p: se niega el consecuente y se concluye la negación del antecedente.', CU1),
    una('«<b>Si se encuentra la vacuna, entonces podremos salir del aislamiento. Si podemos salir del aislamiento, podremos volver a nuestra vida normal. Por lo tanto, si se encuentra la vacuna, podremos volver a nuestra vida normal.</b>» ¿Qué regla de inferencia está presente?',
        ['Ley de involución', 'Modus tollens o ley de contradicción', '*Silogismo hipotético', 'Modus ponens o ley de separación'], 'p → q, q → r ∴ p → r: se encadenan dos condicionales.', CU1),
    vf('Un razonamiento es válido si su forma o estructura es válida, independientemente de la verdad o falsedad de las hipótesis: pueden existir razonamientos válidos con premisas falsas y conclusión también falsa.', True,
       'La validez depende de la forma: (P1 ∧ … ∧ Pn) → Q tiene que ser tautología. Con premisas falsas el condicional es V igual.', CU1),
    una('En un razonamiento deductivo, si la conjunción de las premisas implicando (→) la conclusión es una <b>tautología</b>, el razonamiento resulta:',
        ['*Válido', 'Falacia', 'Contingencia', 'Contradicción'], 'Es la definición de razonamiento válido.', CU1),
    una('En un razonamiento deductivo, si la conjunción de las premisas implicando a la conclusión es una <b>contingencia</b>, el razonamiento resulta:',
        ['Contradicción', 'Consecuencia lógica', 'Contingencia', '*Falacia', 'Válido'], 'Si (P1 ∧ … ∧ Pn) → Q no es tautología, hay una fila con premisas V y conclusión F: es una falacia.', CU1),
    vf('Si todas las premisas son tautologías y la conclusión es una contradicción, entonces el razonamiento es una falacia.', True,
       'Las premisas son siempre V y la conclusión siempre F: el condicional es siempre F.', CU1),
    varias('Dado el razonamiento deductivo P1, P2, P3 ∴ Q, será válido si (seleccione las correctas):',
           ['*P1 ≡ F₀ (la premisa P1 es una contradicción)', '*(P1 ∧ P2 ∧ P3) ⟹ Q', 'P2 ≡ V₀ (la premisa P2 es una tautología)', 'Q ≡ F₀ (Q es una contradicción)', '*(P1 ∧ P2 ∧ P3) ≡ F₀ (la conjunción de las premisas es una contradicción)'],
           'Válido es que (P1 ∧ P2 ∧ P3) → Q sea tautología. Si la conjunción de las premisas es siempre F (por ejemplo, porque P1 es una contradicción), el condicional es siempre V: válido. Que una premisa sea tautología no alcanza, y si Q es contradicción el razonamiento es válido solo si las premisas nunca son V a la vez.', P1C),
    una('La expresión <b>P ↔ Q, Q → Q, P ∴ Q</b>, siendo P y Q proposiciones compuestas, es:',
        ['Una falacia', '*Un razonamiento deductivo válido', 'Es siempre verdadero', 'Se llama Silogismo Hipotético', 'Ninguna de las anteriores es correcta'],
        'De P ↔ Q y P sale Q (Q → Q es una tautología y no cambia nada).', TA),
    una('La expresión <b>P → Q, Q → P ∴ P</b>, siendo P y Q proposiciones compuestas, es:',
        ['Una equivalencia lógica', 'Se llama Silogismo Hipotético', 'Un razonamiento deductivo válido', '*Un razonamiento inválido o falacia', 'Ninguna de las anteriores es correcta'],
        'Con P = Q = F las dos premisas son V y la conclusión es F.', TB),
]

S4 = [  # Lógica de predicados
    una('Asociado a un predicado P(x) siempre existe un dominio D, constituido por:',
        ['Todos los objetos que no son factibles de asignarse a la variable indeterminada x', 'Todos los objetos instanciados que hicieron falso al predicado', 'Todos los objetos que hagan verdadero al predicado',
         '*Todos los objetos factibles de reemplazar la variable indeterminada del predicado', 'El conjunto de los números naturales'],
        'El dominio son los valores que puede tomar x. Los que hacen V al predicado son solo una parte (su conjunto de verdad).', CU2),
    una('Si <b>∀x: P(x)</b> es verdadera en un dominio D, entonces P(a) es verdadera:',
        ['Para algunos elementos del dominio, pero no todos', '∃x/ P(x) es verdadera sólo en x = c tomado al azar', 'Sólo para un elemento del dominio', '*Para cada elemento a del dominio', 'Para cada elemento que no pertenezca al dominio'],
        'Es la especificación universal: lo que vale para todos vale para cada uno.', CU2),
    vf('Si es verdadera «todos los números naturales son números enteros» en el dominio de los enteros, se puede asegurar que «10 es un número entero» es verdadera por aplicación de la Regla de Especificación Universal.', True,
       'Especificación universal: de ∀x: P(x) se pasa a P(a) para un a cualquiera del dominio (acá, 10).', CU2),
    una('«Si una función proposicional P(x) se convierte en proposición verdadera al reemplazar x con un elemento cualquiera del dominio elegido de forma arbitraria, entonces la proposición “para todo x se verifica P(x)” es verdadera.» ¿Qué regla de inferencia de la lógica de primer orden es?',
        ['Especificación general', 'Generalización específica', 'Modus tollens', '*Generalización universal', 'Especificación universal'],
        'Generalización universal: de P(a) para un a arbitrario se pasa a ∀x: P(x). La especificación universal es el camino inverso.', CU2),
    vf('Si existe un x (al menos uno, del dominio) que verifica P(x), esto implica lógicamente que para todo x del dominio se cumple P(x).', False,
       'Es al revés: ∀x: P(x) ⟹ ∃x/ P(x) (si el dominio no es vacío). Que uno cumpla no dice nada de los demás.', CU2),
    varias('Al <b>negar</b> un predicado cuantificado universalmente <b>∀x: P(x)</b> se obtiene:', ['*~[∀x: P(x)]', '*∃x/ ~P(x)', '~[∃x/ P(x)]', '∀x: ~P(x)'],
           'Negar «todos cumplen» es decir «hay alguno que no cumple»: ~∀x P(x) ≡ ∃x ~P(x). ∀x: ~P(x) («ninguno cumple») es otra cosa.', P1C + ' y ' + CU2),
    varias('Siendo P(x): x es argentino y Q(x): x es europeo, con x un hombre, ¿qué expresiones corresponden a «<b>Existen algunos hombres que no son argentinos</b>»?',
           ['∃x/ ~Q(x)', '*~(∀x: P(x))', '~(∃x: Q(x))', '~(∀x/ ~P(x))', '*∃x/ ~P(x)'],
           '«Algunos no son argentinos» es ∃x/ ~P(x), que es lo mismo que negar «todos son argentinos»: ~(∀x: P(x)).', CU2),
    una('Siendo P(x): x es argentino y Q(x): x es europeo, con x un hombre, ¿qué expresión corresponde a «<b>No es cierto que todos los hombres son argentinos o europeos</b>»?',
        ['~(∃x/ ~Q(x))', '∀x: P(x) ∨ Q(x)', '~(∃x/ (~P(x) ∧ Q(x)))', '*~(∀x: P(x) ∨ Q(x))'], 'El «no es cierto que» niega toda la universal: ~(∀x: P(x) ∨ Q(x)).', CU2),
    varias('Siendo P(x): x es argentino y Q(x): x es europeo, con x un hombre, ¿qué enunciados son <b>verdaderos</b>?',
           ['∀x: P(x)', '~(∃x/ ~P(x))', '*∃x/ ~Q(x)', '*~(∀x: P(x) ∨ Q(x))'],
           'No todos los hombres son argentinos, así que ∀x: P(x) es F, y ~(∃x/ ~P(x)) dice lo mismo. Hay hombres no europeos, y hay hombres que no son ni argentinos ni europeos.', CU2),
    una('Siendo x e y enteros positivos y R(x,y): (x + 3y) es divisible por dos, ¿qué dice <b>~(∃x/ ∀y: R(x,y))</b>?',
        ['No es cierto que cualquier número entero positivo sumado con el triple de cualquier otro sea divisible por dos', 'Es cierto que cualquier número entero positivo sumado con el triple de cualquier otro sea divisible por dos',
         '*No es cierto que existe un número entero positivo que sumado con el triple de cualquier otro sea divisible por dos', 'Es cierto que existe un número entero positivo que sumado con el triple de cualquier otro sea divisible por dos'],
        'Se lee de afuera hacia adentro: «no es cierto que existe un x tal que, para todo y, x + 3y es par».', CU2),
    una('Sea P(x): x es un número natural y Q(x): x es un número natural divisible por 2. ¿Qué dice <b>∃x/ P(x) ∧ Q(x)</b>?',
        ['Todos los números naturales son divisibles por 2', '*Algunos números naturales son divisibles por 2', 'Existen números divisibles por 2 que no son números naturales', 'Algunos números naturales no son divisibles por 2', 'Ningún número natural es divisible por 2'],
        'El existencial con conjunción es la particular afirmativa: «algunos… son…».', CU2),
    varias('«<b>Todos los mamíferos son vertebrados</b>». ¿A qué tipo de proposición categórica pertenece y cuál es su expresión simbólica?',
           ['∀x: x ∈ A → x ∉ B', '*∀x: x ∈ A → x ∈ B', '∃x/ x ∈ A ∧ x ∉ B', 'Proposición particular negativa', 'Proposición particular afirmativa', '∃x/ x ∈ A ∧ x ∈ B', '*Proposición universal afirmativa', 'Proposición universal negativa'],
           'Universal afirmativa («todo A es B»): ∀x: x ∈ A → x ∈ B. La universal lleva condicional; la particular, conjunción.', CU2),
    una('«<b>Algunos seres vivos son vegetales</b>». ¿Cuál es la expresión simbólica?', ['∀x: x ∈ A → x ∈ B', '∃x/ x ∈ A ∧ x ∉ B', '*∃x/ x ∈ A ∧ x ∈ B', '∀x: x ∈ A → x ∉ B'],
        'Particular afirmativa: existe algún x que es A y es B.', CU2),
    varias('«<b>Algunos hongos no son comestibles</b>». ¿A qué tipo de proposición categórica pertenece y cuál es su expresión simbólica?',
           ['Proposición universal afirmativa', 'Proposición universal negativa', '∀x: x ∈ A → x ∈ B', 'Proposición particular afirmativa', '*Proposición particular negativa', '∀x: x ∈ A → x ∉ B', '∃x/ x ∈ A ∧ x ∈ B', '*∃x/ x ∈ A ∧ x ∉ B'],
           'Particular negativa («algún A no es B»): ∃x/ x ∈ A ∧ x ∉ B.', CU2),
    una('El enunciado «<b>Algunas mascotas son mamíferos</b>» es:', ['Una proposición categórica universal afirmativa', '*Una proposición categórica particular afirmativa', 'Una función proposicional', 'Una proposición cuyo universo del discurso son los mamíferos'],
        '«Algunos A son B», sin negación: particular afirmativa. Es una proposición (tiene valor de verdad), no una función proposicional.', P1C),
    una('La oración «<b>algunos hombres son mortales</b>», para la Lógica Matemática es:',
        ['Una función proposicional', 'No es una proposición lógica', 'Un predicado cuantificado universalmente', '*Una proposición particular afirmativa', 'Ninguna de las anteriores es correcta'], '«Algunos A son B»: particular afirmativa (∃x/ x ∈ A ∧ x ∈ B).', TA),
    una('La oración «<b>Todos los hombres son mortales</b>», para la Lógica Matemática es:',
        ['Una función proposicional', 'No es una proposición lógica', '*Una proposición universal afirmativa', 'Un predicado cuantificado existencialmente', 'Ninguna de las anteriores es correcta'], '«Todo A es B»: universal afirmativa (∀x: x ∈ A → x ∈ B).', TB),
    una('¿Qué proposiciones categóricas expresan que dos conjuntos A y B son <b>disjuntos</b>?', ['Universales afirmativas', 'Particulares afirmativas', '*Universales negativas', 'Particulares negativas'],
        '«Ningún A es B» (∀x: x ∈ A → x ∉ B) dice que no hay elementos en común: A ∩ B = ∅.', REC),
    una('Sabiendo que P(x): x es un animal, Q(x): x es un vegetal y R(x): x es un humano, con dominio los seres vivos, ¿qué dice <b>~(∀x: (P(x) ∨ Q(x)) ∧ ~R(x))</b>?',
        ['Todos los seres vivos no son animales, ni vegetales ni humanos', '*No es cierto que todos los seres vivos son animales o vegetales y no son humanos', 'Existen seres vivos que son animales o vegetales y no son humanos',
         'Es falso que todos los seres vivos no son animales ni vegetales o son humanos', 'No es verdad que algunos seres vivos son animales o vegetales y no son humanos'],
        'La negación de afuera abarca todo el universal: «no es cierto que todos… son animales o vegetales y no son humanos».', P1C),
]

S5 = [  # Divisibilidad e inducción
    varias('Dados los enteros <b>a, b, c y d</b> no nulos, ¿cuáles son propiedades de la división en ℤ?',
           ['Si a | b y b | c entonces b | (a − c)', '*Si d | a entonces d | n·a para cualquier n ∈ ℤ', '*1 | a, a | a y a | 0', '0 | a y a | 1', '*Si a | b y b | c entonces a | c'],
           'Valen: d | a ⟹ d | na, 1 | a, a | a, a | 0 y la transitiva. La primera falla (1 | 2 y 2 | 4, pero 2 no divide a 1 − 4 = −3); lo cierto es que si a | b y a | c, entonces a | (b − c). 0 no divide a nadie y a | 1 solo si a = ±1.', P1C),
    una('Según la división exacta en ℤ, si el entero <b>a</b> divide al entero <b>b</b>:',
        ['*a no puede ser cero, el cociente q cumple b = a·q y el resto es cero', 'a puede ser cero, b = a·q y el resto es cero', 'a no puede ser cero, b = q + a y el resto es uno', 'a no puede ser cero, b = a·q y el resto es menor que a'],
        'a | b quiere decir que existe q entero con b = a·q: la división es exacta (resto 0) y no se divide por 0.', P1C),
    una('La inducción matemática se basa en propiedades de los números naturales. ¿Cuáles?',
        ['*0 ∈ ℕ; si n ∈ ℕ, entonces n + 1 ∈ ℕ; y todo subconjunto no vacío de ℕ tiene un mínimo (buen orden)', 'Todo natural es par o impar, y la suma de dos naturales es natural',
         'ℕ es finito y está ordenado', 'Todo natural tiene un antecesor natural'],
        'La base (empezar en un natural), el paso al siguiente (n → n + 1) y el principio del buen orden sostienen la demostración por inducción.', TA),
    una('Para demostrar por inducción <b>S(n): 5 + 8 + 11 + … + (3n + 2) = n(3n + 7)/2</b>, en el paso inductivo se supone S(k). ¿Qué hay que probar?',
        ['*Que k(3k + 7)/2 + (3k + 5) = (k + 1)(3k + 10)/2', 'Que 5 = 1·(3 + 7)/2', 'Que k(3k + 7)/2 = (k + 1)(3k + 7)/2', 'Que (3k + 2) + (3k + 5) = (k + 1)(3k + 10)/2'],
        'A la suma hasta k se le agrega el término k + 1, que es 3(k + 1) + 2 = 3k + 5, y tiene que dar la fórmula con n = k + 1: (k + 1)(3k + 10)/2. Las dos cuentas dan (3k² + 13k + 10)/2. (5 = 1·(3 + 7)/2 es la base.)', TA),
    una('¿Cuál de estas fórmulas es verdadera para todo n ≥ 1 (se demuestra por inducción)?',
        ['*5 + 9 + 13 + … + (4n + 1) = n(2n + 3)', '5 + 9 + 13 + … + (4n + 1) = n(2n + 1)', '5 + 9 + 13 + … + (4n + 1) = 2n² + 4', '5 + 9 + 13 + … + (4n + 1) = (n + 1)(2n + 3)'],
        'Base: n = 1 da 5 = 1·5. Paso: k(2k + 3) + (4k + 5) = 2k² + 7k + 5 = (k + 1)(2k + 5), que es la fórmula con n = k + 1.', TB),
    una('¿Qué dice la fórmula de la suma de los primeros n cuadrados, que se prueba por inducción?',
        ['*1² + 2² + … + n² = n(n + 1)(2n + 1)/6', '1² + 2² + … + n² = n²(n + 1)²/4', '1² + 2² + … + n² = n(n + 1)/2', '1² + 2² + … + n² = (2n + 1)²/6'],
        'Para n = 1 da 1·2·3/6 = 1, y el paso suma (k + 1)² a la fórmula de k. n²(n + 1)²/4 es la de los cubos y n(n + 1)/2 la de 1 + 2 + … + n.', 'Simulacro del 1º parcial'),
]

VENN1 = venn([(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 1)], 'v1')
VENN2 = venn([(1, 0, 0), (1, 1, 0), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 'v2', color='#fde68a')
S6 = [  # Conjuntos, particiones y conteo
    varias('¿Qué expresiones representan la parte sombreada del diagrama?' + VENN1,
           ['*[(A − C) ∪ (B − C)] ∪ (A ∩ B)', '*[(A − C) ∪ (B − C)] ∪ (A ∩ B ∩ C)', '[~(A ∪ B) − C] ∪ (A ∩ B ∩ C)', '[(A − B) ∩ B] ∪ (A ∩ B ∩ C)', '*[(A ∪ B) − C] ∪ (A ∩ B ∩ C)'],
           'Está pintado A ∪ B fuera de C, más el centro A ∩ B ∩ C. Las tres marcadas dan eso: (A ∩ B) − C ya está dentro de (A − C), así que agregar A ∩ B o solo A ∩ B ∩ C es lo mismo. (A − B) ∩ B es vacío.', P1C),
    una('¿Qué operación corresponde al diagrama?' + VENN2, ['*(B ∩ C) ∪ A', '(B ∪ C) ∩ A', '(C − B) ∪ (A ∩ B)', '(A − B) ∪ C', '(B − C) ∪ A'],
        'Está pintado todo A y además la parte común de B y C.', P1C),
    varias('Dado el conjunto <b>A = {a, b, c, {a, d}, d, e, f, g}</b>, ¿cuáles son <b>particiones</b> de A?',
           ['*{ {e, b, {a, d}}, {c, a, d, f}, {g} }', '{ {g, f}, {{a, d}, b, e}, {c} }', '{ {a, b}, {d, e, f, g}, {c}, {{a, d}}, { } }', '{ {a, b}, {d, e, f, g}, {c}, {a, d} }',
            '{ {g, d, f}, {{a, d}, b, e}, {a, f, c} }', '*{ {a, b}, {d, e, f, g}, {c}, {{a, d}} }', '*{ {g, d}, {c, {a, d}, b, e}, {f, a} }', '{ {a, b}, {g, f, e}, {c}, {{a}, {d}} }'],
           'A tiene 8 elementos, y {a, d} es uno de ellos (distinto de a y de d). Una partición: bloques no vacíos, sin elementos repetidos entre bloques y que juntos den A. La 2ª deja afuera a y d; la 3ª tiene el vacío; la 4ª repite a y no tiene {a, d}; la 5ª repite f; la última no tiene a d y {a}, {d} no son elementos de A.', P1C),
    varias('Sea A un conjunto finito y B, C y D tres subconjuntos de A que entre los tres contienen todos los elementos de A. Si <b>D es un subconjunto propio de C</b> y <b>B ∩ C = ∅</b>, ¿qué afirmaciones son verdaderas?',
           ['*B ∩ D = ∅', '{B, D} es una partición de A', '*|B ∪ C| = |A|', '*{B, C} es una partición de A', '|D| = |C|'],
           'Como D ⊂ C, B ∪ C ∪ D = B ∪ C = A, y B y C son disjuntos: {B, C} es partición (si ninguno es vacío) y |B ∪ C| = |A|. D ⊂ C y B ∩ C = ∅ dan B ∩ D = ∅. {B, D} no cubre C − D, y |D| < |C| por ser propio.', REC),
    varias('Con U = {a, b, c, d, e, f, g, h, i, j}, A = {a, b, e, f, g}, B = {b, c, d, e} y C = {a, h, i, j}, ¿qué resultados son correctos?',
           ['*~C − (A ∩ B) = {c, d, f, g}', '∅ ∩ (A ∩ B) = {∅}', '*∅ ∩ (A ∩ B) = ∅', '*(A ∪ B) − (B ∩ C) = {a, b, c, d, e, f, g}', '(A ∪ B) − (B ∩ C) = {a, f, g}'],
           '~C = {b, c, d, e, f, g} y A ∩ B = {b, e}. La intersección con el vacío es el vacío (no el conjunto que tiene al vacío). B ∩ C = ∅, así que a A ∪ B no se le saca nada.', REC),
    varias('Con U = {x / x es una vocal} y <b>A = {a, u, {e, i}, e, i, {a}, {o}}</b>, ¿cuáles son verdaderas?',
           ['No es cierto que {a, u} ⊂ A', '*{{a}} ⊂ A', '*∅ ⊂ A', '{a, i} ∈ A', '*{a, u, e} ⊂ U', '{o} ⊂ A', '*{a} ∈ A', '*a ∈ A'],
           'a y u son elementos de A, así que {a, u} ⊂ A es V (y su negación F). {a} es elemento, entonces {{a}} ⊂ A. {a, i} no es un elemento de A. o no es elemento de A (lo es {o}), así que {o} ⊄ A. El vacío es subconjunto de todos.', REC),
    varias('Sean A, B y C conjuntos no vacíos con <b>B ∪ C = A</b>, <b>B ∩ C ≠ ∅</b> y <b>B ≠ C</b>. ¿Qué es cierto?',
           ['|A| = |C|', '|B ∪ C| = |C|', '|A ∩ B| + |A ∩ C| = |A|', '*|A ∩ B| + |A ∩ C| − |B ∩ C| = |A|', '*|A − (B ∪ C)| = 0'],
           'B y C están dentro de A, así que A ∩ B = B y A ∩ C = C, y por inclusión-exclusión |B| + |C| − |B ∩ C| = |B ∪ C| = |A|. Sin restar la intersección se cuenta dos veces: la 3ª es falsa. A − (B ∪ C) = ∅.', P1C),
    varias('¿Qué afirmaciones son ciertas sobre la <b>inclusión de conjuntos</b>?',
           ['*Cualquier conjunto, inclusive el vacío, es subconjunto de sí mismo', 'Es una operación entre conjuntos', 'Si A ⊆ B y B ⊆ A, puede suceder que |B| > |A|', '*Si A y B son finitos y B es subconjunto propio de A, entonces |A| > |B|', 'Es una relación de equivalencia'],
           'La inclusión es una relación (no una operación): reflexiva, antisimétrica y transitiva, o sea de orden, no de equivalencia (no es simétrica). Si A ⊆ B y B ⊆ A, A = B.', P1C),
    una('Si ℒ = {A, B, C} es una partición del conjunto Q, ¿cuál es <b>INCORRECTA</b>?', ['A ∩ B = ∅', 'ℒ − B = ℒ', 'Q ∩ C = C', '*A ∪ B ∪ C = ℒ', 'B ∩ C = ∅'],
        'La unión de los bloques da el conjunto Q, no la partición ℒ. (ℒ − B = ℒ porque los elementos de ℒ son conjuntos y ninguno pertenece a B.)', TA),
    una('Sea A un conjunto no vacío, ℒ(A) una partición de A y 𝒫(A) su conjunto potencia. Entonces ℒ(A) = 𝒫(A):',
        ['Sólo si A es un conjunto unitario', 'Siempre', '*Nunca', 'Sólo si A es un conjunto finito', 'Ninguna de las anteriores es correcta'],
        '∅ ∈ 𝒫(A) siempre, y una partición nunca tiene al vacío como bloque.', TA),
    varias('Sabiendo que <b>[∀x: x ∈ A → x ∈ B] ∧ [∀x: x ∈ B → x ∈ A]</b> es verdadera, ¿cuáles son correctas?',
           ['*A = B', 'A es un subconjunto propio de B', '*B ⊆ A', 'A es un superconjunto propio de B', 'Ninguna de las anteriores es correcta'],
           'Dice A ⊆ B y B ⊆ A: A = B. Entonces B ⊆ A, pero ninguno es propio.', TB),
    varias('Con A = {1, 2, 4, 6, 9}, B = {3, 5, 7, 9} y C = {5, 10}, ¿qué es correcto?',
           ['*A ∩ (B − C) = {9}', '*|𝒫(A)| = 32', '*|B × B| = 16', '*𝒫(C) = {∅, {5}, {10}, {5, 10}}', '|C × C| = 2', '(B ∪ C) ∩ (A − C) = {5, 9}'],
           'B − C = {3, 7, 9}. |𝒫(A)| = 2⁵ = 32 y |B × B| = 4 · 4 = 16. C × C tiene 2 · 2 = 4 pares. (B ∪ C) ∩ (A − C) = {3, 5, 7, 9, 10} ∩ {1, 2, 4, 6, 9} = {9}.', TA),
    varias('Sea R una relación de equivalencia sobre A. Respecto de sus <b>clases de equivalencia</b>, ¿qué es cierto?',
           ['*La clase de un elemento a es un subconjunto de A', '*La familia de todas las clases es una partición de A', 'Las clases de dos elementos distintos son siempre disjuntas', 'La clase de un elemento puede ser vacía', '*Puede haber a y b distintos cuyas clases no sean disjuntas'],
           'Cada clase está dentro de A y contiene al menos a su elemento (por reflexividad), y las clases forman una partición. Dos elementos distintos relacionados entre sí (a R b) tienen la misma clase: no son disjuntas.', REC),
]

# ───────────────────────── 2º parcial ─────────────────────────
T1 = [  # Relaciones binarias
    una('En A = {a, b, c, d} está R = {(a,b), (b,c), (a,a), (d,d), (d,b), (c,c)}. ¿Qué par hay que agregar para que R sea <b>reflexiva</b>?',
        ['*(b, b)', '(a, a)', '(b, b) y (c, c)', '(b, a)'], 'Reflexiva: todos los (x, x). Ya están (a,a), (c,c) y (d,d); falta (b,b).', P2),
    una('En A = {a, b, c, d} está R = {(a,b), (b,c), (a,a), (d,d), (d,b), (c,c)}. ¿Qué pares hay que agregar para que R sea <b>simétrica</b>?',
        ['*(b, a), (c, b) y (b, d)', '(b, a) y (c, b)', '(a, b), (b, c) y (d, b)', '(b, a), (c, b), (b, d) y (a, c)'],
        'Por cada (x, y) con x ≠ y tiene que estar (y, x): (a,b) pide (b,a), (b,c) pide (c,b) y (d,b) pide (b,d).', P2),
    una('En A = {a, b, c, d} está R = {(a,b), (b,c), (a,a), (d,d), (d,b), (c,c)}. ¿Qué pares hay que agregar para que R sea <b>transitiva</b>?',
        ['*(a, c) y (d, c)', '(a, c)', '(c, a) y (c, d)', '(a, d) y (d, c)'],
        '(a,b) y (b,c) piden (a,c); (d,b) y (b,c) piden (d,c). Con esos dos ya no aparece otro par faltante.', P2),
    varias('Sea A = {a, b, c} y R una relación <b>reflexiva</b> sobre A con |R| = 4. ¿Qué es cierto?',
           ['*R es una relación de orden parcial', 'R es simétrica', '*R es transitiva', '*R es antisimétrica', 'R es una relación de equivalencia'],
           'Los tres (x, x) ya ocupan 3 lugares: queda un único par (x, y) con x ≠ y. Sin su (y, x) no es simétrica (ni de equivalencia); es antisimétrica, y es transitiva porque ese par solo se combina con los (x, x). Reflexiva, antisimétrica y transitiva: orden parcial.', P2),
    varias('En las <b>relaciones simétricas</b>, al representarlas gráficamente o por matriz, ¿qué características se observan?',
           ['*En una gráfica cartesiana, los puntos de los pares están espejados respecto de la diagonal del primer y tercer cuadrante', 'En una gráfica cartesiana están todos los elementos de la diagonal',
            '*En la matriz binaria, los unos están espejados respecto de la diagonal de la matriz', 'En el digrafo todos los nodos tienen lazos', '*En el digrafo, si hay un arco de un nodo a otro, hay otro arco de ese último hacia el primero'],
           'Simétrica: si está (x, y), está (y, x). Eso se ve como espejo respecto de la recta y = x, matriz simétrica y arcos de ida y vuelta. Toda la diagonal y los lazos en todos los nodos son de la reflexiva.', P2),
    varias('Con A = {a, b, c, d}, <b>R = {(a,d), (c,b), (c,a), (b,d), (d,d), (d,c)}</b> y <b>S = {(a,d), (c,a), (b,c), (b,b)}</b>, ¿qué pares forman la composición <b>R ∘ S</b>?',
           ['*(b, d)', '*(a, c)', '*(b, a)', '*(c, d)', '(a, b)', '(a, a)', '*(b, b)', '*(a, d)'],
           'R ∘ S se arma con S primero y R después: (x, z) si x S y e y R z. (a,d) con (d,d) y (d,c) da (a,d) y (a,c); (c,a) con (a,d) da (c,d); (b,c) con (c,b) y (c,a) da (b,b) y (b,a); (b,b) con (b,d) da (b,d).', P2),
    una('Para una relación R de A en B, con A y B finitos no vacíos, |A| = n y |B| = m, ¿cuántas relaciones distintas se pueden definir de A en B?',
        ['*2^(n·m)', '2^(n+m)', 'n·m', 'n^m'], 'Cada relación es un subconjunto de A × B, que tiene n·m pares: hay 2^(n·m) subconjuntos.', P2),
    varias('Para una relación R de A en B, con A y B finitos no vacíos, |A| = n y |B| = m, ¿qué es cierto?',
           ['*La cardinalidad mínima de R es 0', '*La cardinalidad máxima de R es n·m', 'La cardinalidad mínima de R es 1', '*Si R es una relación de equivalencia, m = n'],
           'R puede ser vacía (0 pares) o todo A × B (n·m pares). Una relación de equivalencia se define sobre un conjunto (de A en A), así que m = n.', P2),
    varias('Con A = {a, b, c}, B = {1, 2, 3, 4} y C = {v, w, x, y, z}, ¿qué <b>rangos</b> son correctos?',
           ['*S = {(w,3), (v,2), (w,4), (x,1), (z,2)} ⊆ C × B tiene rango {1, 2, 3, 4}', '*T = {(a,b), (b,c), (b,a)} ⊆ A × A tiene rango {a, b, c}', '*R = {(a,2), (b,4), (c,2)} ⊆ A × B tiene rango {1, 2, 3, 4}',
            'R = {(a,2), (b,4), (c,2)} ⊆ A × B tiene rango {2, 4}', 'U = {(v,a), (z,b), (x,b), (z,b)} ⊆ C × A tiene rango {v, w, x, y, z}', '*U = {(v,a), (z,b), (x,b), (z,b)} ⊆ C × A tiene rango {a, b, c}'],
           'En la cátedra, el rango es el conjunto de llegada (todas las segundas componentes posibles) y la imagen, las que aparecen de verdad. El rango de R es B = {1, 2, 3, 4} (su imagen, {2, 4}); el de U es A = {a, b, c}. {v, w, x, y, z} es el alcance de U (conjunto de partida).', P2),
]

T2 = [  # Funciones y recurrencia
    varias('Sobre A = {1, 2, 3}: f = {(1,3), (2,3), (3,1)}, g = {(1,2), (3,1)}, h = {(1,1), (2,2), (3,3)}, i = {(1,3), (2,1), (1,2), (3,1)} y j = {(1,3), (2,2), (3,3)}. ¿Qué es cierto?',
           ['*f es función, pero no es inyectiva ni suryectiva', '*g no es función', '*h es función biyectiva', '*i no es función', 'j es inyectiva', 'f es suryectiva'],
           'g no le da imagen al 2 e i le da dos imágenes al 1: no son funciones. f repite el 3 (no inyectiva) y nadie va al 2 (no suryectiva). j repite el 3. h es la identidad.', P2),
    varias('Dada una función f de A en B, ¿qué afirmaciones son ciertas si f es <b>biyectiva</b>?',
           ['La función f puede no tener función inversa', 'La función f debe ser reflexiva', 'Si f tiene una función inversa, ella no es la relación inversa de f', '*La función f tiene una función inversa', '*La función es inyectiva y suprayectiva', '*Si f⁻¹ es la función inversa de f, entonces f⁻¹ es biyectiva'],
           'Biyectiva = inyectiva y suryectiva, y eso es justo lo que hace falta para que la relación inversa sea función. La inversa también es biyectiva. Reflexiva es una propiedad de relaciones sobre un conjunto, no de funciones de A en B.', P2),
    varias('Para las funciones f, g y h del diagrama, ¿qué es cierto?' + fig('funciones-fgh.png', 'Diagrama de flechas de f, g y h', 220),
           ['*f es inyectiva pero no suryectiva', '*g es suryectiva pero no inyectiva', '*h es biyectiva y tiene inversa', 'g tiene inversa', 'f es biyectiva'],
           'f lleva a, b, c, d a elementos distintos, pero a T no llega nadie. g lleva T y U al 2 (no inyectiva) y llega a 1, 2 y 3. h es una biyección de {1, 2, 3} en sí mismo. Solo las biyectivas tienen inversa.', P2),
    una('Dada una sucesión a₀, a₁, …, aₙ, … definida recursivamente: (1) la ecuación que calcula un término con los anteriores; (2) una fórmula no recursiva para calcular cualquier aₙ; (3) los primeros valores conocidos de la sucesión. ¿Cómo se llaman?',
        ['*(1) relación de recurrencia · (2) solución de la relación (fórmula explícita) · (3) condiciones iniciales', '(1) ecuación homogénea · (2) fórmula de oro · (3) premisas',
         '(1) condiciones iniciales · (2) relación de recurrencia · (3) casos recursivos', '(1) relación de recurrencia · (2) condiciones iniciales · (3) solución'],
        'La relación (o ecuación) de recurrencia da aₙ en función de los anteriores; su solución da aₙ solo en función de n; las condiciones iniciales (casos base) son los primeros valores.', P2),
    varias('Sobre la relación de recurrencia <b>aₙ = k₁·aₙ₋₁ + k₂·aₙ₋₂</b>, ¿qué es cierto?',
           ['Se denomina ecuación áurea', '*Sin condiciones iniciales no genera una sucesión específica', 'Si los coeficientes y las condiciones iniciales son 1, genera la sucesión de Euler', '*Es de segundo orden',
            'Si los coeficientes son 0 y las condiciones iniciales son 1, genera la sucesión de Fibonacci', 'Es una solución de la sucesión homogénea', '*Si los coeficientes y las condiciones iniciales son 1, genera la sucesión de Fibonacci'],
           'Es lineal homogénea de segundo orden (usa los dos anteriores) y necesita dos condiciones iniciales. Con k₁ = k₂ = 1 y a₀ = a₁ = 1 da 1, 1, 2, 3, 5…: Fibonacci. Con coeficientes 0, desde a₂ todo es 0.', P2),
]

T3 = [  # Estructuras algebraicas y Boole
    varias('Sea (B, 0, 1, +, ×, ′) un álgebra de Boole y con los mismos componentes se arma la estructura <b>(B, ×)</b>. ¿Qué tipos de estructura algebraica puede ser (B, ×)?',
           ['*Un semigrupo abeliano', '*Un semigrupo', 'Ninguna de las estructuras nombradas', '*Un magma', '*Un monoide', 'Un grupo'],
           '× es cerrada (magma), asociativa (semigrupo), conmutativa (abeliano) y tiene neutro 1 (monoide). No es grupo: 0 no tiene inverso (0 × a = 0 ≠ 1).', P2),
    varias('Dada un álgebra de Boole (B, 0, 1, +, *, ′), ¿qué afirmaciones son <b>verdaderas</b>?',
           ['La operación ′ (complemento) es distributiva respecto de +', '*La estructura (B, +) es un semigrupo', "Todo elemento a de B tiene inverso aditivo a′ tal que a + a′ = 0", '*La operación * es conmutativa',
            'Cualquier función booleana f: Bⁿ → B tiene como máximo dos expresiones booleanas', 'La operación * es distributiva respecto de la división'],
           '+ es asociativa (semigrupo) y * es conmutativa. El complemento no distribuye: (a + b)′ = a′·b′ (De Morgan). a + a′ = 1, no 0. Una función booleana tiene infinitas expresiones equivalentes, y en un álgebra de Boole no hay división.', P2),
    una('¿Cuál es la columna de <b>f(a, b, c) = ' + neg('a·(b + c)') + ' + b·(' + neg('c') + ' + a)</b>, con las filas de 000 a 111?',
        ['*1 1 1 1 1 0 1 1', '1 1 1 1 1 1 1 1', '1 0 1 1 1 0 1 1', '0 0 0 0 0 1 0 0'],
        'El primer término vale 0 solo cuando a = 1 y b + c = 1 (filas 101, 110 y 111). En 110 y 111 el segundo término es b·1 = 1; en 101, b = 0. Queda 0 solo en la fila 101.', P2),
    una('¿Cuál es la función lógica de este circuito combinatorio?' + fig('circuito.png', 'Circuito con dos NAND de entrada, dos OR, un NAND y un AND de salida', 230),
        ["*f(a,b,c) = ((a·b)′·c)′ · ((a′ + c)·(b′ + c′))′",
         "f(a,b,c) = (a′·(b + c)′)′ + a·b·c′ + (a + b′)′",
         'Ninguna de las otras opciones es correcta'],
        '(′ es el complemento, la barra de arriba.) Arriba, un NAND da (a·b)′ y otro NAND lo combina con c: ((a·b)′·c)′. Abajo, las OR dan a′ + c y b′ + c′, y el NAND los niega juntos. El AND final multiplica las dos ramas. Simplificada: f = a·b + a·c′ = a·(b + c′); la segunda opción vale a + b + c, que no es lo mismo.', P2),
]

T4 = [  # Grafos
    una('Dado el grafo G de la figura, ¿qué opción describe sus características?' + fig('grafo-inconexo.png', 'Grafo con dos componentes', 200),
        ['*No dirigido, inconexo, no trivial, no multigrafo, no completo, plano y no rotulado', 'No dirigido, conexo, no trivial, no multigrafo, no completo, plano y no rotulado', 'No dirigido, inconexo, no trivial, multigrafo, no completo, plano y no rotulado',
         'No dirigido, inconexo, trivial, no multigrafo, no completo, plano y no rotulado', 'Dirigido, inconexo, no trivial, multigrafo, no completo, no plano y no rotulado'],
        'Tiene dos partes sin conexión entre sí (inconexo), más de un nodo (no trivial), ninguna arista repetida ni lazos, no todos los pares están unidos, se dibuja sin cruces y las aristas no tienen pesos ni flechas.', P2),
    varias('Considerando el grafo G de la figura (para la conexidad, tomado como no dirigido), ¿qué es cierto?' + fig('digrafo-g.png', 'Grafo dirigido de seis nodos', 150),
           ['*G es conexo', '*G es plano', 'G es un multigrafo', 'G es completo', 'G es rotulado', 'G es un árbol maximal'],
           'Todos los nodos se alcanzan, y se puede redibujar sin cruces. No tiene aristas paralelas ni lazos (no es multigrafo), le faltan pares (no completo), no tiene pesos (no rotulado) y tiene ciclos (no es un árbol).', P2),
    una('¿Qué concepto corresponde a cada definición?',
        ['*Circuito: camino cerrado sin aristas repetidas · Ciclo: camino cerrado sin nodos repetidos salvo el primero y el último · Trayectoria: camino sin nodos repetidos · Sendero: camino sin aristas repetidas',
         'Circuito: camino cerrado sin nodos repetidos · Ciclo: camino cerrado sin aristas repetidas · Trayectoria: camino sin aristas repetidas · Sendero: camino sin nodos repetidos',
         'Circuito: camino sin aristas repetidas · Ciclo: camino cerrado sin nodos repetidos · Trayectoria: camino cerrado · Sendero: camino sin nodos repetidos',
         'Circuito: camino cerrado sin aristas repetidas · Ciclo: camino cerrado · Trayectoria: camino sin aristas repetidas · Sendero: camino sin nodos repetidos'],
        'Sendero: no repite aristas; trayectoria: no repite nodos (y por eso tampoco aristas). Circuito es un sendero cerrado y ciclo, una trayectoria cerrada.', P2),
    varias('En el grafo ponderado G, ¿qué es cierto sobre estas sucesiones de nodos?' + fig('grafo-ponderado.png', 'Grafo ponderado G con nodos a a h', 220),
           ['*a, b, c, e, g, h es una trayectoria (y por lo tanto un sendero)', '*a, b, d, a, b, g, h es solo un camino abierto (repite la arista a–b)', '*a, d, b, c, e, g, f, a es un ciclo',
            '*a, g, b, c, e, h no es un camino (no hay arista a–g)', 'a, f, d, g, b, d, a es un ciclo', 'a, d, g, b, c, h es un sendero pero no una trayectoria'],
           'a, b, c, e, g, h no repite nodos: es trayectoria, y toda trayectoria es sendero. a, f, d, g, b, d, a no repite aristas pero pasa dos veces por d: es un circuito, no un ciclo. a, d, g, b, c, h no repite nodos: es trayectoria.', P2),
    una('En el mismo grafo ponderado G, ¿cuánto valen gr(a) y gr(g)?', ['*gr(a) = 3 y gr(g) = 5', 'gr(a) = 3 y gr(g) = 4', 'gr(a) = 2 y gr(g) = 5', 'gr(a) = 4 y gr(g) = 5'],
        'a toca b, d y f. g toca f, d, b, e y h.', P2),
    una('En el mismo grafo ponderado G, ¿cuál es la trayectoria de peso mínimo entre a y h?', ['*a, b, e, h, con peso 8', 'a, b, c, h, con peso 9', 'a, b, e, c, h, con peso 9', 'a, f, g, h, con peso 16'],
        'a–b (2) + b–e (1) + e–h (5) = 8. Por c sale 2 + 4 + 3 = 9 o 2 + 1 + 3 + 3 = 9.', P2),
    una('En cualquier grafo o multigrafo <b>dirigido</b>: «La suma de los (1) de entrada de todos los nodos es igual a la suma de los grados de (2) de todos los nodos, e igual a la cantidad de (3)».',
        ['*(1) grados · (2) salida · (3) arcos', '(1) arcos · (2) salida · (3) caminos', '(1) grados · (2) entrada · (3) nodos', '(1) caminos · (2) salida · (3) arcos'],
        'Cada arco suma 1 al grado de entrada de un nodo y 1 al de salida de otro: las dos sumas dan la cantidad de arcos.', P2),
    una('En un grafo dirigido, un nodo n con ge(n) no nulo y gs(n) nulo se llama (1), y uno con ge(n) nulo y gs(n) no nulo se llama (2):',
        ['*(1) sumidero · (2) fuente', '(1) fuente · (2) sumidero', '(1) hoja · (2) raíz', '(1) aislado · (2) colgante'], 'Al sumidero solo llegan arcos; de la fuente solo salen.', P2),
    varias('Para todo grafo G = (N, S), se dice que G′ = (N′, S′) es un <b>subgrafo</b> de G si:',
           ['Las aristas de S′ son incidentes en los nodos de N', '*Las aristas de S′ son incidentes en los nodos de N′', 'G′ es una parte de G que es un árbol', '*N′ ⊆ N y S′ ⊆ S', 'N′ ⊂ N y S′ ⊂ S'],
           'Un subgrafo toma nodos y aristas de G (pueden ser todos), y cada arista elegida tiene que tener sus dos extremos entre los nodos elegidos. No hace falta que sea un árbol ni que la inclusión sea propia.', P2),
]

T5 = [  # Árboles
    varias('¿Cuáles de las siguientes afirmaciones son verdaderas respecto de los <b>árboles</b>?',
           ['*Un árbol general con 4 nodos siempre tendrá al menos 2 nodos colgantes', '*Un árbol con raíz con 4 nodos y altura 3 tendrá al menos 2 nodos internos', 'Si a un árbol con raíz con 4 nodos le agregamos una arista tendrá al menos dos nodos colgantes y seguirá siendo un árbol',
            'Un árbol con raíz con 4 nodos siempre tendrá 2 nodos internos', 'Un árbol con raíz y solo una arista es un árbol binario completo'],
           'Todo árbol con 2 o más nodos tiene al menos 2 hojas. Con 4 nodos y altura 3 es un camino: raíz, 2 internos y una hoja. Agregar una arista a un árbol arma un ciclo. Con 4 nodos puede ser una estrella (sin internos). En el binario completo cada nodo tiene 0 o 2 hijos, y la raíz con un hijo no cumple.', P2),
    una('Dado el árbol ordenado con raíz (+), ¿cuál es la expresión algebraica?' + fig('arbol-expresion.png', 'Árbol de expresión con raíz +', 240),
        ['7 ^ (2 / Z) + (4 * Y) − 5 + (3 * X)', '(3 + X) * (5 − 4 * Y) * 7 + (2 / Z)', '(3 + X) * (5 − 4 * Y) + 7 ^ (2 * Z)', '*(3 + X) * (5 − 4 * Y) + 7 ^ (2 / Z)', '(X + 3) * (4 * Y − 5) + 7 ^ (2 / Z)'],
        'La raíz + suma sus dos subárboles. A la izquierda, * multiplica (3 + X) por (5 − 4 * Y); a la derecha, ^ eleva 7 a (2 / Z). En un árbol ordenado importa el orden de los hijos: 5 − 4Y no es 4Y − 5.', P2),
    una('Dado el árbol de la figura, ¿cuáles son sus recorridos?' + fig('arbol-recorridos.png', 'Árbol con raíz a', 230),
        ['*Profundidad: a b c x y z d e f g h p q s r · Anchura: a b e c d f x g p y z h q r s', 'Profundidad: a b e c d f x g p y z h q r s · Anchura: a b c x y z d e f g h p q s r',
         'Profundidad: a b c d x y z e f g p h q r s · Anchura: a b e c d f x g p y z h q r s', 'Profundidad: a b c x y z d e f g h p q s r · Anchura: a b c d e f g p x y z h q r s'],
        'En profundidad (preorden) se baja por cada rama hasta el fondo antes de pasar a la siguiente. En anchura se recorre por niveles, de izquierda a derecha.', P2),
    varias('Desde una expresión aritmética se construyó un árbol con raíz que la representa. ¿Qué es cierto?',
           ['*El árbol con raíz es además un árbol ordenado', 'La raíz se etiqueta con la operación que se debe realizar primero', 'Las hojas contienen operandos y operadores de la expresión', '*Todos los nodos internos corresponden a operaciones de la expresión',
            '*La raíz se etiqueta con la operación que se realiza en última instancia', 'El árbol con raíz es además un digrafo con al menos un ciclo'],
           'Las hojas son los operandos y los nodos internos, los operadores. La raíz es la última operación (la que junta todo). El orden de los hijos importa (a − b no es b − a) y un árbol nunca tiene ciclos.', P2),
    varias('En el grafo ponderado G, ¿cuáles de los subgrafos A a F son <b>árboles maximales</b> (generadores) de G?' + fig('grafo-ponderado.png', 'Grafo ponderado G', 200) + fig('subgrafos-a-f.png', 'Subgrafos A a F', 260),
           ['*Opción A', 'Opción B', '*Opción C', 'Opción D', '*Opción E', 'Opción F'],
           'Un árbol maximal toca los 8 nodos con 7 aristas y sin ciclos. B (a–d–f), D (d–b–e–g) y F (a–b–c–e–g–d–f) tienen ciclos.', P2),
    una('De los árboles maximales A, C y E del grafo ponderado G, ¿cuál es el <b>mínimo</b> y cuánto pesa?', ['*E, con peso 18', 'A, con peso 22', 'C, con peso 28', 'E, con peso 15'],
        'A pesa 2 + 4 + 5 + 2 + 1 + 3 + 5 = 22; C, 6 + 5 + 4 + 6 + 1 + 3 + 3 = 28; E, 2 + 2 + 1 + 3 + 4 + 3 + 3 = 18. Con Kruskal también sale 18, el mínimo posible.', P2),
]

# ───────────────────────── Cuestionarios U4 a U7 del campus (2023) ─────────────────────────
CU4, CU5, CU6 = 'Cuestionario U4 Combinatoria · campus', 'Cuestionario U5 · campus', 'Cuestionario U6 · campus'
CU7G, CU7A = 'Cuestionario U7 Grafos · campus', 'Cuestionario U7 Árboles · campus'

T0 = [  # Combinatoria (unidad 4, entra en el 2º parcial)
    una('¿Cuál es la fórmula general del <b>principio de inclusión y exclusión</b> para tres conjuntos A, B y C?',
        ['|A ∪ B ∪ C| = |A| + |B| + |C|', '|A ∪ B ∪ C| = |A| + |B| − |A ∩ B| − |A ∩ C| + |A ∩ B ∩ C|', '|A ∪ B ∪ C| = |A| − |B| + |C|',
         '*|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|', '|A ∪ B ∪ C| = |A| + |B| + |C| + |A ∩ B| + |A ∩ C| + |B ∩ C| − |A ∩ B ∩ C|'],
        'Se suman los tres, se restan las tres intersecciones de a dos (cada elemento de ahí se contó dos veces) y se vuelve a sumar la intersección de los tres, que con las restas quedó sin contar.', CU4),
    una('El principio de inclusión y exclusión es un teorema que se utiliza para:',
        ['contar los elementos de la unión entre el conjunto vacío y el universo de discurso', 'contar los elementos de la unión de conjuntos, pero solo si son disjuntos',
         'contar los elementos de una intersección de conjuntos', '*contar los elementos de una unión de conjuntos'],
        'Sirve para contar |A ∪ B ∪ …| cuando los conjuntos se pisan: suma los cardinales y corrige lo contado de más con las intersecciones. Si fueran disjuntos alcanzaría con sumar.', CU4),
    una('En una organización quedan vacantes <b>cinco puestos jerárquicos</b>. Se postulan <b>7 aspirantes</b>, pero solo <b>3</b> de ellos pueden ocupar el puesto número 1 (y pueden ocupar los demás si no toman el primero). ¿Cuántas formas distintas de ocupar los puestos hay?',
        ['360', '210', '*1080', '70', '40'],
        'Primero el puesto 1: 3 opciones. Quedan 6 personas para los otros 4 puestos, y el orden importa (son puestos distintos): 6 · 5 · 4 · 3 = 360. En total, 3 · 360 = 1080.', CU4),
    escribir('Una biblioteca tiene <b>40 libros distintos</b> y su dueño se queda solo con <b>25</b>. Si no le importa el orden en que los acomoda, ¿de cuántas maneras distintas puede elegirlos?',
             ['40225345056', '40.225.345.056', '40 225 345 056'],
             'No importa el orden: es una combinación, C(40, 25) = 40! / (25! · 15!) = C(40, 15) = 40 225 345 056.', CU4, ph='Un número'),
    escribir('Una clave tiene <b>3 letras</b> (de un alfabeto de 26) y <b>2 dígitos</b>. Las letras no se pueden repetir, pero los dígitos sí. ¿Cuántas claves distintas se pueden armar?',
             ['1560000', '1.560.000', '1 560 000'],
             'Letras sin repetir y en orden: 26 · 25 · 24 = 15 600. Dígitos con repetición: 10 · 10 = 100. Por el principio de multiplicación, 15 600 · 100 = 1 560 000.', CU4, ph='Un número'),
]

T1 += [
    varias('Sean A y B dos conjuntos no vacíos y R una relación binaria de A en B. ¿Qué afirmaciones son verdaderas?',
           ['*Si y es la segunda componente de un par de R, y pertenece a la imagen y al rango de R', '*Los elementos del dominio de R forman un conjunto ampliamente incluido en A',
            'Los elementos del dominio de R forman siempre un conjunto estrictamente incluido en A', '*Los elementos de la imagen de R forman siempre un conjunto ampliamente incluido en B',
            'Los elementos de la imagen de R forman siempre un conjunto estrictamente incluido en B'],
           'La imagen son las segundas componentes que aparecen, y está dentro del rango (B, el conjunto de llegada). Dominio ⊆ A e imagen ⊆ B, pero pueden ser iguales: si R = A × B, el dominio es todo A. Por eso la inclusión es amplia y no estricta.', CU5),
    varias('En A = {1, 3, 5, 7, 9} está la relación <b>R = {(x, y) / x ≥ y}</b>. ¿Qué es correcto?',
           ['R no es transitiva', 'R no es antisimétrica', 'R es una relación de equivalencia', '*R es una relación de orden parcial', '*R es reflexiva y también transitiva'],
           'x ≥ x (reflexiva); si x ≥ y e y ≥ x, x = y (antisimétrica); si x ≥ y e y ≥ z, x ≥ z (transitiva): orden parcial. No es simétrica (5 ≥ 3 pero no 3 ≥ 5), así que no es de equivalencia.', CU5),
    vf('En una relación antisimétrica definida en A, si hay pares cuya primera componente es distinta de la segunda, tienen que estar también todos los pares dados vuelta, y además puede haber pares con las dos componentes iguales.', False,
       'Eso describe una relación simétrica. En la antisimétrica pasa lo contrario: si (a, b) está con a ≠ b, (b, a) no puede estar.', CU5),
    varias('En A = {1, 2, 3, 4} está <b>R = {(2,2), (3,3), (1,1)}</b>. ¿Qué propiedades cumple R?',
           ['*Transitiva', 'De equivalencia', 'Reflexiva', 'De orden parcial', '*Simétrica', '*Antisimétrica'],
           'Le falta (4,4), así que no es reflexiva (ni de equivalencia, ni de orden). Solo tiene pares (x, x): es simétrica y antisimétrica a la vez, y transitiva (no hay dos pares que encadenar que den uno nuevo).', CU5),
    varias('En A = {1, 2, 3, 4} está <b>R = {(1,2), (2,2), (3,1), (1,1), (3,4), (3,2), (4,4), (3,3)}</b>. ¿Qué propiedades cumple R?',
           ['*Transitiva', 'De equivalencia', '*De orden parcial', 'Simétrica', '*Antisimétrica', '*Reflexiva'],
           'Están los cuatro (x, x): reflexiva. Ningún par aparece dado vuelta (no está (2,1), ni (1,3), ni (4,3), ni (2,3)): antisimétrica. (3,1) y (1,2) dan (3,2), que está; los demás encadenamientos pasan por un (x, x): transitiva. Reflexiva, antisimétrica y transitiva es orden parcial.', CU5),
    vf('Dada la relación R ⊆ A × B, la relación inversa R⁻¹ ⊆ B × A siempre existe.', True,
       'R⁻¹ se arma dando vuelta cada par de R, y eso siempre se puede (si R es vacía, R⁻¹ también). Lo que no siempre existe es la función inversa de una función.', CU5),
    una('¿Cuáles son los elementos de la relación <b>M</b> del diagrama cartesiano?' + fig('relacion-cartesiana-m.png', 'Diagrama cartesiano de M con a, b, c, d en el eje horizontal y 1 a 4 en el vertical', 200),
        ['M = {(a,1), (a,3), (b,2), (d,4)}', 'M = {(1,a), (2,b), (3,c), (d,3)}', '*M = {(a,1), (c,3), (a,3), (b,2), (d,1)}', 'M = {(a,3), (2,b), (a,1), (c,3)}', 'M = {(1,a), (1,d), (2,b), (3,1), (3,c)}'],
        'Cada punto es un par (x, y) con x en el eje horizontal: sobre a hay puntos en 1 y en 3, sobre b en 2, sobre c en 3 y sobre d en 1.', CU5),
]

T2 += [
    una('Sea f : ℝ → ℝ una función. Pensando en su gráfico cartesiano, ¿cuál es verdadera?',
        ['Toda recta horizontal corta al gráfico de f en un solo punto', 'Ninguna recta vertical corta al gráfico de f', 'Alguna recta vertical puede cortar al gráfico de f en más de un punto',
         '*Toda recta vertical corta al gráfico de f en un solo punto', 'Alguna recta vertical puede no cortar al gráfico de f'],
        'Función: cada x de ℝ tiene una y solo una imagen. La recta vertical por x corta al gráfico justo en (x, f(x)): en un punto, ni más ni menos. Lo de las horizontales tiene que ver con inyectiva y suryectiva.', CU5),
    vf('Una función f: ℕ → ℝ está definida recursivamente si: 1) se dan los valores de f(0), f(1), …, f(n₀); 2) para todo n < n₀, f(n) se define en función de f(0), f(1), …, f(n − 1).', False,
       'La condición 2 es para todo n > n₀: los primeros valores se dan como condiciones iniciales y, de ahí en adelante, cada f(n) se calcula con los anteriores.', CU5),
    una('Con las funciones f y g sobre A del diagrama, ¿cuánto da <b>f ∘ g</b>?' + fig('funciones-f-g.png', 'Diagrama de flechas: f y g sobre A = {1, 2, 3, 4}', 200),
        ['f ∘ g = {(1,1), (2,3), (3,4), (4,2)}', '*f ∘ g = {(1,2), (2,1), (3,3), (4,3)}', 'f ∘ g = {(1,4), (2,2), (3,2), (4,1)}', 'f ∘ g = {(1,4), (2,1), (3,2), (4,2)}'],
        'f ∘ g (x) = f(g(x)): primero g y después f. En el diagrama, f = {(1,1), (2,3), (3,4), (4,2)} y g = {(1,4), (2,1), (3,2), (4,2)}. Entonces 1 → g → 4 → f → 2; 2 → 1 → 1; 3 → 2 → 3; 4 → 2 → 3. {(1,4), (2,2), (3,2), (4,1)} es g ∘ f: sigue el orden en que está dibujado.', CU5),
]

T3 += [
    varias('Una función booleana f(x, y, z) tiene <b>5 salidas iguales a 0</b>, y <b>4 de ellas se dan cuando x vale 0</b>. ¿Cuáles pueden ser su forma completa como suma de productos?',
           ['*(x·y′·z) + (x·y·z′) + (x·y·z)', '(x·y′·z′) + (x·y′·z) + (x′·y′·z)', '(x·y′·z′) + (x·y′·z) + (x′·y′·z′)', '(x·y′·z′) + (x·y′·z) + (x′·y·z′)',
            '*(x·y′·z′) + (x·y′·z) + (x·y·z)', '*(x·y′·z′) + (x·y·z′) + (x·y·z)'],
           '(′ es el complemento.) Las 4 filas con x = 0 dan 0, así que los 1 están todos con x = 1: son 8 − 5 = 3 minitérminos, cada uno con x sin negar. Sirven las tres opciones que no tienen x′.', CU6),
    una('¿Cuál de los circuitos corresponde a una función booleana en su <b>forma normal disyuntiva</b> (suma de minitérminos)?' + fig('circuitos-1-a-4.png', 'Cuatro circuitos numerados del 1 al 4', 260),
        ['El 1', '*El 2', 'El 3', 'El 4'],
        'La FND es una suma (OR) de productos (AND): compuertas AND con las variables o sus negaciones, y todas a una OR final. El 2 es así. El 3 (OR y después AND) es una productoria, como la FNC; el 1 y el 4 no son ninguna de las dos.', CU6),
    una('Completá: «Una estructura algebraica con un conjunto no vacío y una operación binaria cerrada se llama <b>(1)</b> si además la operación es <b>(2)</b>, tiene un elemento <b>(3)</b> que cumple la identidad y cada elemento tiene un <b>(4)</b> respecto de la operación».',
        ['*(1) grupo · (2) asociativa · (3) neutro · (4) inverso', '(1) monoide · (2) asociativa · (3) neutro · (4) inverso', '(1) grupo · (2) conmutativa · (3) inverso · (4) neutro', '(1) semigrupo · (2) asociativa · (3) neutro · (4) simétrico'],
        'Cerrada es magma; asociativa, semigrupo; con neutro, monoide; y si además todos tienen inverso, grupo. Si encima es conmutativa, es un grupo abeliano.', CU6),
    una('Con la tabla de f y g, ¿cuál es la <b>FND de f</b>?' + tt(['a', 'b', 'c', 'f(a,b,c)', 'g(a,b,c)'],
        [['0', '0', '0', '0', '1'], ['0', '0', '1', '1', '1'], ['0', '1', '0', '0', '0'], ['0', '1', '1', '0', '0'], ['1', '0', '0', '0', '0'], ['1', '0', '1', '0', '0'], ['1', '1', '0', '1', '1'], ['1', '1', '1', '1', '1']]),
        ["*a′·b′·c + a·b·c′ + a·b·c", "a′·b′·c′ + a′·b′·c + a·b·c′ + a·b·c", "a·b·c + a·b′·c′ + a′·b·c + a′·b·c′", "(a + b + c)·(a + b′ + c)·(a + b′ + c′)·(a′ + b + c)·(a′ + b + c′)"],
        'La FND suma un minitérmino por cada fila donde f vale 1 (001, 110 y 111), con la variable negada si vale 0. La que tiene cuatro minitérminos es la FND de g, y la productoria es la FNC de f (un maxitérmino por cada 0).', CU6),
    una('Con la misma tabla, ¿cuál es la <b>FNC de g</b>?',
        ["*(a + b′ + c)·(a + b′ + c′)·(a′ + b + c)·(a′ + b + c′)", "(a′ + b′ + c)·(a′ + b + c′)·(a + b + c′)·(a + b + c)", "a′·b′·c′ + a′·b′·c + a·b·c′ + a·b·c", "(a′ + b′ + c′)·(a′ + b′ + c)·(a + b + c′)"],
        'La FNC multiplica un maxitérmino por cada fila donde g vale 0 (010, 011, 100 y 101), con la variable negada si vale 1: en la fila 010 queda (a + b′ + c). La suma de productos es la FND de g.', CU6),
    una('Dadas n variables que toman valores en B = {0, 1}, las funciones f : Bⁿ → B representadas por una expresión booleana asignan <b>___</b>. Se llaman funciones booleanas de n variables.',
        ['*sólo los elementos 0 y 1', 'cualquier número natural', '2ⁿ valores distintos', 'n valores distintos'],
        'El conjunto de llegada es B = {0, 1}: la salida de una función booleana siempre es 0 o 1. Lo que vale 2ⁿ es la cantidad de filas de su tabla.', CU6),
    vf('Una compuerta NOR de dos entradas entrega el complemento de la salida que entregaría una OR con las mismas entradas.', True,
       'NOR es NOT-OR: (a + b)′. Da 1 solo cuando las dos entradas son 0.', CU6),
    una('¿Cuál es la columna de <b>f(a, b, c) = a′·b′·c′ + a·b′·c + a·b·c′ + a·b·c</b>, con las filas de 000 a 111?',
        ['1 1 0 0 0 1 0 1', '1 1 1 0 0 0 0 1', '*1 0 0 0 0 1 1 1', '0 1 1 0 1 1 0 0', '0 1 1 1 1 0 0 0'],
        'Cada minitérmino pone un 1 en su fila: a′·b′·c′ en la 000, a·b′·c en la 101, a·b·c′ en la 110 y a·b·c en la 111. El resto da 0.', CU6),
    una('¿Qué función corresponde a este circuito combinatorio?' + fig('circuito-2.png', 'Circuito con una NAND y una OR arriba, una NAND, una OR y una NAND abajo, y una AND de salida', 230),
        ["*f(a,b,c) = ((a·b)′ + c) · ((a′·c)′ · (b′ + c′))′", "f(a,b,c) = ((a + b)′ · c) · ((a′·c)′ · (b′ + c′))′", "f(a,b,c) = ((a + b)′ · c) + ((a′·c)′ + (b′ + c′))′"],
        'Arriba, la NAND de a y b da (a·b)′ y la OR le suma c. Abajo, la NAND de a′ y c da (a′·c)′, la OR de b′ y c′ da b′ + c′, y la otra NAND niega el producto de las dos. La AND final multiplica las dos ramas.', CU6),
    una('¿Cuál es la columna de <b>f(a, b, c) = (a·b + b·c)′ · a·c′</b>, con las filas de 000 a 111?',
        ['1 1 0 0 1 1 0 0', '*0 0 0 0 1 0 0 0', '1 1 0 1 1 1 0 1', 'Ninguna de las otras es correcta'],
        'a·c′ vale 1 solo con a = 1 y c = 0 (filas 100 y 110). En la 110, a·b = 1 y la negación da 0. Queda un 1 solo en la fila 100.', CU6),
    varias('¿Cuáles de estas funciones f(a, b, c) dan <b>1 siempre que a vale 0</b>?',
           ['f(a, b, c) = a + (b·c′)', 'f(a, b, c) = a + (b′·c′)', '*f(a, b, c) = (b′·c) + a′', 'f(a, b, c) = (b·c) + a', 'f(a, b, c) = (b′·c) + a', '*f(a, b, c) = a′ + (b·c′)'],
           'Con a = 0, a′ = 1, y cualquier suma que tenga a′ da 1. En las que tienen a sin negar, con a = 0 queda solo el otro término, que no siempre es 1.', CU6),
]

T4 += [
    varias('¿Cuáles son definiciones válidas de <b>caminos dirigidos</b> en un digrafo?',
           ['*Es una sucesión alternada de nodos y arcos v₀, a₁, v₁, …, aₙ, vₙ donde cada arco aᵢ es incidente en vᵢ₋₁ y en vᵢ', '*Un camino cerrado es un camino donde el nodo inicial es igual al nodo final',
            'Todo camino dirigido es una trayectoria dirigida', '*Es una sucesión de arcos tal que el extremo final de cada uno, salvo el último, coincide con el extremo inicial del siguiente',
            'Todo camino dirigido es un sendero dirigido', '*Es cerrado si es una sucesión de arcos donde el final de cada uno coincide con el inicial del siguiente y el final del último coincide con el inicial del primero'],
           'Un camino puede repetir arcos y nodos: por eso no todo camino es un sendero (sin arcos repetidos) ni una trayectoria (sin nodos repetidos). Las otras cuatro son las dos formas de definirlo, abierto o cerrado.', CU7G),
    varias('En un grafo no dirigido G = (N, S), ¿qué es el <b>grado</b> de un nodo n?',
           ['*La cantidad de segmentos que inciden en n', '*La cantidad de aristas que inciden en n', 'El conjunto de segmentos no adyacentes que inciden en n', 'Los vértices del grafo que inciden en él', 'La cantidad de segmentos no adyacentes que inciden en él'],
           'Segmento y arista son lo mismo: gr(n) cuenta las aristas que tocan n (un lazo cuenta dos veces). Es un número, no un conjunto.', CU7G),
    varias('Con los grafos <b>G</b> y <b>G′</b> de la figura, ¿qué es cierto?' + fig('grafos-g-gprima.png', 'Grafos G y G′', 170),
           ['G′ es un subgrafo de G', '*G es un multigrafo', 'G′ es un árbol', '*G es conexo', '*G′ tiene una sola componente conexa', 'G′ es un árbol maximal de G'],
           'G tiene aristas paralelas (las curvas unen nodos que ya estaban unidos): multigrafo, y todos sus nodos se alcanzan. G′ es de una sola pieza, pero tiene un ciclo (no es árbol) y aristas que no están en G (no es subgrafo).', CU7G),
    una('En el grafo dirigido de la figura, ¿cuál es la trayectoria de <b>a a c de longitud 3</b>?' + fig('digrafo-abcde.png', 'Grafo dirigido con nodos a, b, c, d y e', 220),
        ['aec', 'adec', '*abdc', 'No hay una trayectoria de longitud 3 entre a y c'],
        'Hay que seguir las flechas: a → b → d → c (tres arcos, sin repetir nodos). aec no sirve porque el arco va de e a a, y adec tampoco: el arco entre a y d va de d a a.', CU7G),
    una('En el grafo de la figura se suprimen los nodos a, e y g. ¿Qué es el grafo resultante?' + fig('grafo-abcdefg.png', 'Grafo con nodos a a g', 180) + fig('grafo-sin-a-e-g.png', 'El grafo sin a, e ni g', 170),
        ['*Un subgrafo del grafo dado', 'Un punto de corte', 'Un grafo disconexo', 'Un grafo completo'],
        'Al sacar nodos (con sus aristas) se obtiene un subgrafo. Sigue siendo conexo (b–c–f y c–d) y no es completo (b y d no están unidos). Un punto de corte es un nodo, no un grafo.', CU7G),
    varias('Respecto de grafo completo, grafo plano y mapa, ¿qué es correcto?',
           ['*Un grafo completo K₅ nunca será un grafo plano', 'Un grafo completo K₅ será un grafo plano dependiendo de cómo se lo dibuje', 'Un grafo completo K₄ será un grafo plano dependiendo de cómo se lo dibuje',
            '*Un grafo completo K₄ siempre es un grafo plano', '*Un mapa siempre es un grafo plano'],
           'Un grafo es plano si se puede dibujar sin cruces, aunque un dibujo dado los tenga: no depende del dibujo. K₄ se puede y K₅ no, de ninguna forma. El mapa es justamente el dibujo plano sin cruces, con sus regiones.', CU7G),
    una('En el grafo de la figura, al suprimir el nodo c el grafo queda partido en dos. ¿Qué es el nodo c?' + fig('grafo-abcdefg.png', 'Grafo con nodos a a g', 180) + fig('grafo-sin-c.png', 'El grafo sin c: dos partes', 170),
        ['*Un punto de corte', 'Un nodo aislado', 'Un punto de recorte', 'Un bosque'],
        'Un punto de corte es un nodo que, al sacarlo con sus aristas, deja el grafo inconexo (con más componentes). c une la parte a–b–d con la parte e–f–g.', CU7G),
    una('¿De qué tipo es el grafo de la figura?' + fig('multigrafo-v123.png', 'Circunferencia con los nodos v1, v2 y v3, y una cuerda entre v1 y v2', 220),
        ['Digrafo', '*Multigrafo', 'Grafo', 'Árbol'],
        'Los arcos de la circunferencia unen v1–v3, v3–v2 y v2–v1, y además está la cuerda v1–v2: hay dos aristas entre v1 y v2 (paralelas). No tiene flechas.', CU7G),
]

T5 += [
    una('Un árbol que tiene un solo nodo se denomina:', ['*Trivial', 'Vacío', 'Colgante', 'Binario'],
        'El árbol trivial tiene un nodo y ninguna arista. Sigue cumpliendo que las aristas son los nodos menos 1 (0 = 1 − 1).', CU7A),
    una('En el grafo dirigido de la figura, ¿cuál es la <b>distancia de A a D</b>?' + fig('digrafo-abcd.png', 'Grafo dirigido con nodos A, B, C y D', 210),
        ['(A-B-C-D) = 3', '(A-B-D) = 2', '(A-C-D) = 2', '(A-C-B-D) = 3', '*(A-D) = 1'],
        'La distancia es la longitud de la trayectoria más corta. Hay un arco directo de A a D (la diagonal), así que vale 1.', CU7A),
    una('Dado el árbol con raíz (−), ¿cuál es la expresión algebraica?' + fig('arbol-expresion-resta.png', 'Árbol de expresión con raíz −', 240),
        ['*((x + 3) * (y − (x + 2))) − (z * 5)', '((x + 3) * (y − (x²))) − (z * 5)', '((x + 3) + (y − (x + 2))) − (z * 5)', '((x + 3) * (y − (x + 2))) * (z * 5)'],
        'La raíz − resta sus dos subárboles. A la izquierda, * multiplica (x + 3) por (y − (x + 2)); a la derecha, * multiplica z por 5.', CU7A),
    vf('En un árbol, un nodo es interno si y solo si tiene grado dos.', False,
       'Interno es el que no es hoja: grado mayor que 1 (en un árbol con raíz, el que tiene hijos). Puede tener grado 3 o más.', CU7A),
    varias('En el grafo ponderado G, ¿qué es cierto sobre los subgrafos A a D (con los mismos pesos que en G)?' + fig('grafo-ponderado-af.png', 'Grafo ponderado G con nodos A a F', 200) + fig('subgrafos-a-d.png', 'Subgrafos A a D', 150),
           ['A es el árbol maximal mínimo de G', '*A es un árbol maximal de G', '*B es el árbol maximal mínimo de G, con peso 24', 'C es un árbol maximal de G', '*C es solo un subgrafo de G', '*D es un árbol maximal de G'],
           'Un árbol maximal toca los 6 nodos con 5 aristas y sin ciclos: A, B y D. C tiene 6 aristas y el ciclo B–D–F. Pesos: A = 7 + 8 + 7 + 5 + 4 = 31, B = 4 + 6 + 7 + 3 + 4 = 24 y D = 7 + 4 + 7 + 8 + 3 = 29. Con Kruskal también sale 24.', CU7A),
    una('Si en un árbol con raíz la cantidad de descendientes en cada nivel n es m = 2ⁿ, entonces el árbol es:', ['*Binario completo', 'Binario', 'Trivial', 'Un bosque'],
        'Con 2ⁿ nodos en cada nivel, cada nodo tiene exactamente 2 hijos hasta el último nivel: binario completo.', CU7A),
    varias('Dado un <b>árbol</b>, ¿qué se verifica?',
           ['*Existe una única trayectoria entre cualquier par de nodos', 'Es un grafo conexo con no más de un ciclo', 'No existe un sendero entre cualquier par de nodos', '*Es un grafo plano',
            '*El número de aristas es igual a la cantidad de nodos menos 1', '*Cada nodo o es colgante o es un punto de corte'],
           'Un árbol es conexo y sin ciclos (ninguno): por eso entre dos nodos hay una sola trayectoria, tiene n − 1 aristas y se dibuja sin cruces. Si sacás un nodo que no es hoja, el árbol se parte: es punto de corte.', CU7A),
    varias('En el árbol con raíz de la figura, ¿qué es cierto?' + fig('arbol-m-ario.png', 'Árbol con raíz a', 220),
           ['Tiene 8 nodos internos y 6 terminales', '*Tiene 7 nodos internos y 7 terminales', '*Es 3-ario (m = 3)', 'Es un árbol binario', '*Los descendientes de f son g, p, q, s y r',
            '*Los ancestros de f son e y a', 'x está en el nivel 4 y la altura del árbol es 5', '*x está en el nivel 3 y la altura del árbol es 4', '*Desde la raíz hay 4 caminos de longitud 4'],
           'Internos: a, b, c, e, f, p y x; hojas: d, g, q, r, s, y, z. El que más hijos tiene es f (3): m = 3, así que no es binario. Con a en el nivel 0, x está en el 3, y y, z, q, s en el 4 (la altura): a cada uno llega un camino de longitud 4.', CU7A),
    varias('Dado un grafo pesado G, ¿qué condiciones tiene que cumplir A para ser un <b>árbol maximal mínimo</b> de G?',
           ['A debe tener menos nodos que G', '*La suma de los pesos de A es la menor entre todos los subgrafos conexos de G que tienen todos los nodos de G', 'A debe tener menos aristas que G para cualquier G conexo',
            'La suma de los pesos de A es menor que la de cualquier subgrafo de G', '*A es un subgrafo de G', '*A es un árbol', '*A tiene todos los nodos de G'],
           'Es un subgrafo, árbol y con todos los nodos (maximal), y de todos esos, el más liviano. La cuarta está mal: un subgrafo con pocas aristas pesa menos aunque no sea generador. Si G ya es un árbol, A = G (no tiene menos aristas).', CU7A),
]

P1 = [('Proposiciones y lenguaje simbólico', 'Unidad 1: pasar del lenguaje natural a símbolos, recíproca, contraria y contrarrecíproca.', S1),
      ('Tablas de verdad, equivalencia e implicación', 'Unidad 1: tautología, contradicción y contingencia; ≡ y ⟹; tablas para revisar.', S2),
      ('Leyes, principios y razonamientos', 'Unidad 1: leyes lógicas, principios, reglas de inferencia y validez.', S3),
      ('Lógica de predicados', 'Unidad 2: cuantificadores, negación, proposiciones categóricas y reglas de primer orden.', S4),
      ('Divisibilidad e inducción', 'Unidad 3: propiedades de la división en ℤ y demostraciones por inducción.', S5),
      ('Conjuntos, particiones y conteo', 'Unidad 4: operaciones, diagramas de Venn, particiones, inclusión y cardinalidad.', S6)]
P2_ = [('Combinatoria', 'Unidad 4 (entra en el 2º parcial): principio de inclusión y exclusión, permutaciones y combinaciones.', T0),
       ('Relaciones binarias', 'Unidad 5: propiedades, clausuras, composición, rango e imagen.', T1),
       ('Funciones y recurrencia', 'Unidad 5: inyectiva, suryectiva, biyectiva e inversa; relaciones de recurrencia.', T2),
       ('Estructuras algebraicas y álgebra de Boole', 'Unidad 6: magma, semigrupo, monoide y grupo; funciones booleanas y circuitos.', T3),
       ('Grafos', 'Unidad 7: tipos de grafo, caminos, grados, peso mínimo y subgrafos.', T4),
       ('Árboles', 'Unidad 7: propiedades, árboles de expresión, recorridos y árbol maximal mínimo.', T5)]


def armar():
    sec = lambda lista: [dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in lista]
    p1, p2 = sec(P1), sec(P2_)
    return {
        'led-1er-parcial': dict(titulo='LED · 1º parcial', descripcion='Lógica proposicional, predicados, inducción y conjuntos: las preguntas del campus y de los parciales, con el porqué.', secciones=p1),
        'led-2do-parcial': dict(titulo='LED · 2º parcial', descripcion='Combinatoria, relaciones, funciones, estructuras algebraicas, Boole, grafos y árboles: las preguntas del campus, con el porqué.', secciones=p2),
        'led-final': dict(titulo='LED · Final', descripcion='Las preguntas de los dos parciales juntas, para repasar toda la materia.', secciones=p1 + p2),
    }


def documento(q, cual):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Lógica y Estructuras Discretas · ')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de los parciales del campus (recuperatorio del 1º y los tres temas del 2º, 2023), de otro 1º parcial hecho en máquina, de los cuestionarios U1, U2 y U4 a U7 y las de opción múltiple de los 1º parciales escritos, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con los apuntes de la cátedra; las tablas y las cuentas se comprobaron una por una. Las tablas para completar del campus quedaron como preguntas de una o varias respuestas.')
    doc = doc.replace('<span class="chip">0 de práctica</span>', '')
    doc = doc.replace('src="quiz/', f'src="file://{RAIZ}/quiz/')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    comprobar()
    qs = armar()
    for nombre, q in qs.items():
        for s in q['secciones']:
            for p in s['preguntas']:
                if p['tipo'] != 'escribir':
                    assert sum(v for _, v in p['op']) >= 1, p['en'][:60]
                    if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        total = sum(len(s['preguntas']) for s in q['secciones'])
        print(f'quiz/{nombre}.json', total, 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, carpeta in (('led-1er-parcial', '1º parcial', 'p1'), ('led-2do-parcial', '2º parcial', 'p2')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, carpeta, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Lógica y Estructuras Discretas · Banco de preguntas del {cual}', f'LED · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
