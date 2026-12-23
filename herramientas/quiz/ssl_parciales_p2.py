# Sintaxis y Semántica · 2º parcial: los parciales de las fotos, pasados en limpio y resueltos (ver ssl_parciales.py).
import itertools, re
from ssl_maquinas import (acepta_ap, corre_mt, corre_ala, palabras, genera, reglas, mt_de, ap_de, asd_de, asa_de, LAM, BL)
from ssl_parciales_base import (m, tab, ul, ol, ok, p, nota, fig, dos, af, tabla_af, grafo_af, a_afd, tabla_T, def_af,
                                grafo_ap, tabla_operativa, movs_ap, def_ap, tabla_mt, grafo_mt, def_mt, quiz)


def comprobar_ap(ap, S, en_L, n):
    for w in palabras(S, n):
        if (acepta_ap(ap, w) is not None) != en_L(w): raise SystemExit(f'El AP falla con «{w}»')


def comprobar_parser(ap, gram, S, terminales, n=6):
    g = genera(reglas(gram), S, n + 1)
    for w in palabras(terminales, n):
        if (acepta_ap(ap, w) is not None) != (w in g): raise SystemExit(f'El analizador falla con «{w}»')


def estados_ap(ap):
    vistos = []
    for q, a, s, x, pn in ap['t']:
        for e in (q, x):
            if e not in vistos: vistos.append(e)
    return vistos


def rot_parser(a, saca, pone):
    if not saca: return f'{a}, z/z{a} (z ∈ Γ)'
    return f'{a}, {saca}/{pone or LAM}'


def parser_html(ap, nombre, S, G, gram_txt, rank='LR'):
    """Grafo del analizador: los desplazamientos del ASA (a, z/za para cada terminal) van en un solo rótulo."""
    t_desp = [x for x in ap['t'] if not x[2]]
    resto = [x for x in ap['t'] if x[2]]
    d = dict(ap, t=([(t_desp[0][0], '|'.join(x[1] for x in t_desp), '', t_desp[0][3], '·')] if t_desp else []) + resto)
    rot = lambda a, s, pn: '\n'.join(f'{x}, z/z{x}' for x in a.split('|')) if pn == '·' else rot_parser(a, s, pn)
    return fig(grafo_ap(d, estados_ap(ap), rank=rank, rotulos=rot)) + (p('(z es cualquier símbolo de Γ)') if t_desp else '') + def_ap(ap, estados_ap(ap), S, G)


def simplificar_mt_estados(mt):
    es = [mt['q0']]
    for (q, s), (x, e, mv) in mt['t'].items():
        for k in (q, x):
            if k not in es: es.append(k)
    return es


def mt_html(mt, simbolos, S, G, ala=False, rank='LR'):
    es = simplificar_mt_estados(mt)
    return fig(grafo_mt(mt, es, rank)) + tabla_mt(mt, es, simbolos) + def_mt(mt, es, S, G, ala)


def pares(w, par='11'):
    i = k = 0
    while i < len(w) - 1:
        if w[i:i + 2] == par: k += 1; i += 2
        else: i += 1
    return k


def reemplaza(w, nuevo):
    out, i = list(w), 0
    while i < len(w) - 1:
        if w[i:i + 2] == '11': out[i] = out[i + 1] = nuevo; i += 2
        else: i += 1
    return ''.join(out)


def examenes():
    X = []
    bits = lambda n: (''.join(t) for k in range(n + 1) for t in itertools.product('01', repeat=k))

    # ───────────────────────── 13/11/2024 · Tema B ─────────────────────────
    asa_r = asa_de(reglas('R := ZaY | aY, Z := aa | bY, Y := a'), 'R', 'ab')
    comprobar_parser(asa_r, 'R := ZaY | aY, Z := aa | bY, Y := a', 'R', 'ab')
    cam_r = acepta_ap(asa_r, 'baaa')
    mt9 = mt_de("""
q0: 0/0,D; 1/1,D->q1
q1: 0/0,D->q0; 1/0,I->q2
q2: 1/0,D->q3
q3: 0/0,D->r0
r0: 0/0,D; 1/1,D->r1; b/*,N->qf
r1: 0/0,D->r0; 1/0,I->q2; b/*,N->qf""", 'q0', ['qf'])
    for w in bits(10):
        ac, sal, _, _ = corre_mt(mt9, w)
        assert ac == ('11' in w) and (sal == reemplaza(w, '0') + '*' if ac else sal == w), w
    X.append(dict(t='13/11/2024 · Tema B', sub='Segunda evaluación parcial · 100 puntos', q=[
        ('1', '7 puntos', p('Defina la clase de problemas P.'),
         p('Son los problemas que una ' + ok('máquina de Turing determinista resuelve en tiempo polinómico') + ' (T(n) = O(n^{k})): los tratables.')),
        ('2', '5 puntos', p('Indique la opción correcta sobre la descripción instantánea de un AP. ¿Cuál es su configuración inicial y final?') +
         ul('a) K_{0} = (q_{0}, α, #) y K_{n} = (q, λ, β)', 'b) K_{0} = (q_{0}, λ, #) y K_{n} = (q, #, λ)', 'c) K_{0} = (q_{0}, #) y K_{n} = (q, β)', 'd) K_{0} = (q_{0}, α) y K_{n} = (q, λ)', 'e) K_{0} = (q_{0}, #, α) y K_{n} = (q, β, λ)'),
         p(ok('a)') + ': la configuración es (estado, lo que falta leer, pila). Arranca en q_{0} con toda la cadena α y solo # en la pila; termina con la cadena leída (λ) y lo que quede en la pila (β).')),
        ('3', '6 puntos', p('Una máquina de Turing generalizada se caracteriza por: a) disponer de varias cintas o varios cabezales b) interpretar otra MT descripta en su cinta c) ser la combinación de varias MT d) ser no determinista e) ninguna.'),
         p(ok('a)') + '. La b) es la MT universal, la c) la modular y la d) la MTND.')),
        ('4', '18 puntos', p('Dada G = ({a, b}, {R, Z, Y}, R, P), P = {R := ZaY | aY, Z := aa | bY, Y := a}, marcar SÍ o NO (2p cada una), construir la tabla operativa de «baaa» (4p) y responder si se puede necesitar preanálisis en los ASA (4p):') +
         ul('Una definición formal válida para un ASA es AP = ({a, b}, {a, b, R, Z, Y, #}, {p, q}, p, #, {q}, f).', 'Rótulo «a, X/Xa» desde el estado inicial p hacia q, X ∈ (Σ_{T} ∪ Σ_{N} ∪ {#}).', 'Rótulo «λ, ZaY/R» en el estado p.', 'Rótulo «λ, #R/#» desde p hacia q.', 'Rótulo «λ, #/#R» desde p hacia q.'),
         ul(ok('SÍ') + ': dos estados, Γ con terminales, no terminales y #, q de aceptación.', ok('NO') + ': desplazar (a, X/Xa) es un lazo en p, no va a q.', ok('SÍ') + ': reduce ZaY a R.', ok('SÍ') + ': cuando queda #R, acepta.', ok('NO') + ': apilar el axioma al empezar es del analizador descendente.')
         + parser_html(asa_r, 'ASA', 'ab', ['a', 'b', 'R', 'Z', 'Y', '#'], '') + tabla_operativa(cam_r)
         + p('¿Preanálisis? ' + ok('Sí') + ': el ASA es no determinista. Con #Za en la pila puede reducir la a a Y o seguir desplazando; solo mirando lo que viene sabe qué conviene (analizadores LR(k)).')),
        ('5', '10 puntos', p('En una gramática atribuida, defina e indique al menos un ejemplo de atributo. ¿Cómo se clasifican según su mecanismo de evaluación?'),
         p('Un atributo es una propiedad asociada a un símbolo de la gramática (A = {atributos de Σ_{T} ∪ Σ_{N}}), que se calcula con las reglas semánticas: por ejemplo el valor (val) de una expresión o el tipo de una variable.',
           'Según cómo se calculan: ' + ok('sintetizados') + ' (con los atributos de los hijos, de abajo hacia arriba, como un ASA) y ' + ok('heredados') + ' (con los del padre y los hermanos, como un ASD).')),
        ('6', '8 puntos', p('Describa formalmente el lenguaje de un AP que acepta cadenas por estado final y vaciado de pila.'),
         p(ok('L(AP) = {α ∈ Σ_{E}^{*} / (q_{0}, α, #) ⊢^{*} (q_{f}, λ, #), q_{f} ∈ A}') + ': se lee toda la cadena, se termina en un estado de aceptación y en la pila queda solo #.')),
        ('7', '10 puntos', p('La cadena α (|α| = n) está en la cinta de una MT ejecutora de procedimientos. Para resolver el problema, la MT tiene 12 estados, 3 símbolos de cinta, ocupa (n · 3) + 2 celdas y necesita n · 6 intervalos de tiempo. a) Fórmula y cálculo de la complejidad estructural de Shannon (5p). b) Defina complejidad espacial y temporal (5p).'),
         p('a) ' + ok('S = |Q| · |Γ| = 12 · 3 = 36') + ' (mide las conexiones posibles del grafo).',
           'b) Espacial E(n): cantidad de celdas de cinta que usa para una entrada de largo n (acá 3n + 2, lineal). Temporal T(n): cantidad de movimientos (unidades de tiempo) que hace (acá 6n, lineal).')),
        ('8', '12 puntos', p('Explique la interpretación que admiten los ALA como ejecutores de procedimientos y brinde un ejemplo. Explique brevemente.'),
         p('El ALA transforma la cadena de la cinta en otra, sin salirse de las celdas entre ├ y ┤: ' + ok('(q_{0}, ├α┤, 0) ⊢^{*} (q_{f}, ├β┤, k)') + ', con α ∈ Σ_{E}^{*} y β ∈ Γ^{*} (|β| = |α|). Si el proceso se repite sin fin, la máquina cicla.',
           'Ejemplo: negar una cadena de bits con un solo estado: q_{0}: ├/├,D; 0/1,D; 1/0,D; ┤/┤,P (y q_{0} de aceptación). ├0110┤ queda ├1001┤.')),
        ('9', '24 puntos', p('Diseñar una MT que, dada una cadena sin longitud fija, la reconozca siempre que contenga al menos una subtira «11», en cuyo caso deberá negarla reemplazándola/s por «00», y al leer un blanco grabe un asterisco y pare en un estado de aceptación; caso contrario, rechazar la cadena. a) Grafo (14p). b) Definición formal (4p). c) Complejidad estructural (3p). d) Orden de la complejidad espacial E(n) (3p). Ejemplos: 10110010 → 10000010* aceptada · 10000101 → 10000101 rechazada.'),
         p('Idea: q_{0} y q_{1} recorren sin haber encontrado «11» (q_{1}: el anterior fue un 1). Al ver el segundo 1 lo pasa a 0, vuelve uno para pasar a 0 el primero y sigue en r_{0}/r_{1} (ya encontró). Al llegar al blanco: desde r_{0}/r_{1} graba * y acepta; desde q_{0}/q_{1} no hay transición y la cadena se rechaza.')
         + mt_html(mt9, ['0', '1', '*', BL], ['0', '1'], ['0', '1', '*', BL])
         + p('c) ' + ok('S = |Q| · |Γ| = 7 · 4 = 28') + '. d) Usa las n celdas de la cadena y la del blanco donde graba *: E(n) = n + 1 → ' + ok('O(n), lineal') + '.')),
    ]))

    # ───────────────────────── 28/02/2024 · Simulacro ─────────────────────────
    ap1 = ap_de("""
q0: 0,#/#X->q1; 2,#/#Y->q3
q1: 0,X/XX; 1,X/λ->q2
q2: 1,X/λ; 2,#/#Y->q3
q3: 2,Y/YY; 0,Y/Y->q4
q4: 0,Y/Y->q5
q5: 0,Y/Y; 1,Y/λ->q6
q6: 1,Y/λ; λ,#/#->q7""", 'q0', ['q7'])
    def L_s(w):
        mm = re.fullmatch(r'(0*)(1*)(2+)(0{2,})(1+)', w)
        return bool(mm) and len(mm.group(1)) == len(mm.group(2)) and len(mm.group(3)) == len(mm.group(5))
    comprobar_ap(ap1, '012', L_s, 8)
    assert acepta_ap(ap1, '0011201') is None
    cam_s = acepta_ap(ap1, '00112001')
    trabado = [('q0', '0011201', '#'), ('q1', '011201', '#X'), ('q1', '11201', '#XX'), ('q2', '1201', '#X'), ('q2', '201', '#'), ('q3', '01', '#Y'), ('q4', '1', '#Y')]
    asd_s = asd_de(reglas('S := bAa | b, A := bBa | b, B := Ab | a'), 'S', 'ab')
    comprobar_parser(asd_s, 'S := bAa | b, A := bBa | b, B := Ab | a', 'S', 'ab')
    cam_b = acepta_ap(asd_s, 'bba')
    mt3 = mt_de("""
s0: a/X,D->s1
s1: a/a,D; b/b,D; c/c,D; _/_,I->s2
s2: c/Z,I->s3
s3: a/a,I; b/b,I; c/c,I; X/X,D->m0
m0: a/A,D->m1; B/B,D->v
m1: a/a,D; B/B,D; b/B,D->m2
m2: b/b,D; C/C,D; c/C,I->m3
m3: a/a,I; b/b,I; B/B,I; C/C,I; A/A,D->m0
v: B/B,D; C/C,D; Z/Z,D->v2
v2: _/_,N->qf""", 's0', ['qf'], blanco='_')
    Ls = {'a' * (n + 1) + 'b' * n + 'c' * (n + 1) for n in range(1, 4)}
    for w in palabras('abc', 9):
        assert corre_mt(mt3, w)[0] == (w in Ls), w
    X.append(dict(t='28/02/2024 · Simulacro', sub='Simulacro de la segunda evaluación parcial · ciclo 2024 (febrero 2025) · 4 consignas de 25 %', q=[
        ('1', '25 %', p('L = {0^{n} 1^{n} 2^{p} 0^{k} 1^{p} / n ≥ 0, p ≥ 1, k ≥ 2}. a) Diseñar un autómata con pila que reconozca el lenguaje. b) Construir la tabla operativa para la palabra 0011201.'),
         p('Idea: X por cada 0 del principio y se desapila con los 1; Y por cada 2, se ignoran los 0 del medio (al menos dos: q_{4} → q_{5}) y se desapila Y con los 1 finales.')
         + fig(grafo_ap(ap1, estados_ap(ap1))) + def_ap(ap1, estados_ap(ap1), ['0', '1', '2'], ['X', 'Y', '#'])
         + p('b) ' + ok('0011201 no está en L') + ': tiene un solo 0 en el medio (k = 1). El AP se traba en q_{4}: con un 1 y sin el segundo 0 no hay transición.') + tabla_operativa(trabado)
         + p('Con 00112001 (k = 2) sí acepta:') + tabla_operativa(cam_s)),
        ('2', '25 %', p('G2 = ({a, b}, {A, B, S}, S, P), P = {S := bAa | b, A := bBa | b, B := Ab | a}. a) Diseñar un ASD. b) Representar los primeros 3 movimientos del reconocimiento de la palabra bba.'),
         parser_html(asd_s, 'ASD', 'ab', ['a', 'b', 'S', 'A', 'B', '#'], '')
         + p('b) Las reglas entran reflejadas en la pila (S := bAa se apila #aAb, con la b arriba):', ok(movs_ap(cam_b[:4])), 'Y sigue hasta aceptar: ' + movs_ap(cam_b[3:]) + '.')),
        ('3', '25 %', p('Diseñar una MT que reconozca L = {a^{n+1} b^{n} c^{n+1} / n ≥ 1}.'),
         p('Idea: se tacha la primera a (X) y la última c (Z); lo que queda tiene que ser a^{n}b^{n}c^{n} con n ≥ 1, y se marca de a una a (A), una b (B) y una c (C) por vuelta. Al final, solo B, C y la Z.')
         + mt_html(mt3, ['a', 'b', 'c', 'X', 'A', 'B', 'C', 'Z', BL], ['a', 'b', 'c'], ['a', 'b', 'c', 'X', 'A', 'B', 'C', 'Z', BL])),
        ('4', '25 %', p('Responda:') + ol('Si una MT siempre graba en la cinta el doble de la cantidad de símbolos de entrada, su complejidad espacial es…',
                                         'Si un ALA cambia todas las A por B y todas las B por A, ¿qué complejidad temporal tendría diseñado de la manera más óptima?',
                                         'Una MT está en un estado y, al leer un símbolo, transita a otro estado escribiendo el mismo símbolo y mueve el cabezal a la derecha, o también lo puede mover a la izquierda. ¿Es determinista, no determinista o está mal definida? Justifique.',
                                         'El análisis semántico se ejecuta antes que el análisis léxico. ¿V o F?', 'Dado el movimiento (p, aaab, #) ⊢ (q, aaab, #S), donde p es el estado inicial, ¿de qué analizador sintáctico se trata?'),
         ol(ok('E(n) = 2n') + ': O(n), lineal.', ok('T(n) = n + 1') + ' (de ├ a ┤ en una pasada con un solo estado): O(n), lineal.',
            ok('No determinista') + ': para esa configuración hay dos configuraciones siguientes posibles, f: Q × Γ → P(Q × Γ × {I, D, N, P}).',
            ok('Falso') + ': primero va el léxico, después el sintáctico y por último el semántico.', ok('ASD') + ': apila el axioma sobre # sin leer nada, que es como arranca el descendente.')),
    ]))

    # ───────────────────────── 14/11/2023 · Tema A ─────────────────────────
    ap_b = ap_de("""
q0: 1,/->q1; 3,#/#X->q5
q1: 2,/->q2
q2: 1,/->q3; 3,#/#X->q5
q3: 2,/->q4
q4: 3,#/#X->q5
q5: 3,X/XX; 4,X/λ->q6
q6: 4,X/λ; λ,#/#->q7; 4,#/#->E; 3,X/X->E""", 'q0', ['q7'])
    def L_b(w):
        mm = re.fullmatch(r'(12){0,2}(3+)(4+)', w)
        return bool(mm) and len(mm.group(2)) == len(mm.group(3))
    comprobar_ap(ap_b, '1234', L_b, 7)
    cam_1234 = acepta_ap(ap_b, '1234')
    rot_b = lambda a, s, pn: f'{a}, {s or "z"}/{(pn or LAM) if s else "z"}'
    mtz = mt_de("""
s0: Z/Z',D->s1; X/X,D->s3
s1: Z/Z,D; X/X,D; Y'/Y',D; Y/Y',I->s2; b/b,I->s4
s2: Z/Z,I; X/X,I; Y'/Y',I; Z'/Z',D->s0
s3: X/X,D; Y'/Y',D; Y/Y,I->s4; b/=,I->s5
s4: Y'/Y,I; Y/Y,I; X/b,I; Z'/Z,I; Z/Z,I; b/b,D->qf
s5: Y'/Y,I; X/X,I; Z'/Z,I; b/b,D->qf""", 's0', ['qf'])
    for a_, b_, c_ in itertools.product(range(1, 5), range(1, 4), range(1, 5)):
        w = 'Z' * a_ + 'X' * b_ + 'Y' * c_
        ac, sal, _, _ = corre_mt(mtz, w)
        assert ac and sal == (w + '=' if a_ == c_ else 'Z' * a_ + BL * b_ + 'Y' * c_), w
    tabla_c = [(3, 8, 9), (4, 10, 12), (5, 12, 15), (6, 14, 18)]
    assert all(t == 2 * n + 2 and e == 3 * n for n, t, e in tabla_c)
    X.append(dict(t='14/11/2023 · Tema A', sub='Segunda evaluación parcial · 100 puntos', q=[
        ('1', '30 puntos', p('Dado Σ_{E} = {1, 2, 3, 4} y L = {(12)^{s} 3^{p} 4^{p} / s ≤ 2, p ≥ 1}, diseñar un autómata con pila que acepte las cadenas del lenguaje (incluya los casos de error de balanceo). a) Grafo del APD (20p). b) Definirlo formalmente (5p). c) Representar simbólica y prácticamente los movimientos luego de que el AP leyó la subcadena 12 de la cadena 1234 (5p).'),
         p('Idea: los «12» (cero, una o dos veces) se leen sin tocar la pila (q_{0} a q_{4}). Cada 3 apila X y cada 4 desapila una. Errores de balanceo: un 4 con # en el tope (más 4 que 3) o un 3 después de un 4 llevan al estado de error E; si faltan 4, la cadena termina con X en la pila y no llega a q_{7}.')
         + fig(grafo_ap(ap_b, estados_ap(ap_b), error=['E'], rotulos=rot_b)) + def_ap(ap_b, estados_ap(ap_b), ['1', '2', '3', '4'], ['X', '#'])
         + p('c) Después de leer 12 el AP está en (q_{2}, 34, #):', ok(movs_ap(cam_1234[2:]))) + tabla_operativa(cam_1234)),
        ('2', '5 puntos', p('Marque la opción correcta y justifíquela. La relación entre el alfabeto de entrada Σ_{E} y el de pila Γ en un AP es: a) Σ_{E} = Γ siempre b) Σ_{E} = Γ nunca c) Σ_{E} = Γ a veces d) Σ_{E} ≠ Γ a veces.'),
         p(ok('b) nunca') + ': # (el fondo de la pila) está siempre en Γ y nunca en Σ_{E}.')),
        ('3', '5 puntos', p('Siendo Σ_{E} = {0, 1}, indique la máquina más restrictiva capaz de reconocer cada lenguaje, y si es determinista o no: L1 = αα^{-1} · L2 = 10α·α01 · L3 = αα · L4 = α·α^{-1}.'),
         ul('L1 = αα^{-1} (palíndromos de largo par, sin marca en el medio): ' + ok('APND') + ' (no sabe cuándo empieza la segunda mitad).',
            'L2 = 10αα01: el «αα» es una copia, que no es independiente del contexto → ' + ok('ALA') + ' (alcanza uno determinista: marca y compara).',
            'L3 = αα → ' + ok('ALA') + ' (determinista).', 'L4 = α·α^{-1} → ' + ok('APND') + ', como L1.')),
        ('4', '25 puntos', p('Diseñar una MT que, al leer de su cinta una cadena de símbolos Z, X, Y dispuestos en ese orden, sin longitud fija y con al menos uno de cada uno, realice: I) si la cantidad de Z es igual a la de Y, grabar al final de la cadena un «=», dejar la cadena original y parar en un estado de aceptación; II) si es distinta, borrar todas las X grabando blancos sobre ellas y terminar en un estado de aceptación. Ejemplos: ZZXYY → ZZXYY= · ZZXXY → ZZb̂b̂Y. a) Grafo (20p). b) Definición formal (5p).'),
         p('Idea: se marca una Z (Z\') y la primera Y sin marcar (Y\'), y se vuelve. Si se acaban las Z y no quedan Y sin marcar, son iguales: se graba = y se vuelve restaurando las marcas. Si una Z no encuentra Y (s_{1} llega al blanco) o sobran Y (s_{3} ve una Y), son distintas: s_{4} vuelve a la izquierda restaurando y borrando las X.')
         + mt_html(mtz, ['Z', 'X', 'Y', "Z'", "Y'", '=', BL], ['Z', 'X', 'Y'], ['Z', 'X', 'Y', "Z'", "Y'", '=', BL])),
        ('5', '5 puntos', p('Defina la configuración instantánea k_{t} de una máquina de Turing y de un ALA, con el significado de cada símbolo.'),
         p('MT: ' + ok('K_{t} = (q_{t}, b̂α_{t}b̂, n)') + ': q_{t} ∈ Q el estado en el instante t, α_{t} ∈ Γ^{*} el contenido de la cinta (puede crecer) y n ∈ Z la posición del cabezal.',
           'ALA: ' + ok('K_{t} = (q_{t}, ├α_{t}┤, n)') + ', con 0 ≤ n ≤ |α_{t}| + 1 y |α_{t}| constante (no puede salirse de los marcadores).')),
        ('6', '10 puntos', p('Dada la tabla, dar la expresión de la complejidad temporal T(n) y la espacial E(n) de la MT.') + tab([['cadena β', 'abc', 'abca', 'abcac', 'abcacb'], ['T(n)', 8, 10, 12, 14], ['E(n)', 9, 12, 15, 18]]),
         p('n = 3, 4, 5, 6: T sube de a 2 y E de a 3. ' + ok('T(n) = 2n + 2') + ' y ' + ok('E(n) = 3n') + ' (las dos lineales).')),
        ('7', '10 puntos', p('Explique la diferencia entre el contenido inicial y final de la cinta en un AFDB, un ALA y una MT, indicando en símbolos la configuración de cada máquina.'),
         ul('<b>AFDB</b>: solo lee; la cinta termina igual que empezó. (q, ├α┤, n), inicial (q_{0}, ├α┤, 0).', '<b>ALA</b>: lee y escribe, pero entre ├ y ┤: cambia el contenido, no el largo. (q, ├α_{t}┤, n) con |α_{t}| = |α|.',
            '<b>MT</b>: lee y escribe en una cinta infinita: cambia el contenido y el largo. (q, b̂α_{t}b̂, n), inicial (q_{0}, b̂αb̂, 1).')),
        ('8', '10 puntos', p('¿Cuándo se dice que un problema está en la clase P y en la clase NP?'),
         p(ok('P') + ': lo resuelve una MT determinista en tiempo polinómico. ' + ok('NP') + ': lo resuelve una MT no determinista en tiempo polinómico (o sea, una solución propuesta se verifica en tiempo polinómico). P ⊆ NP; si son iguales todavía no se sabe.')),
    ]))

    # ───────────────────────── 01/07/2023 · Tema B ─────────────────────────
    G7 = 'S := AcB, A := cc | dB, B := c | dC, C := c | d'
    asa7 = asa_de(reglas(G7), 'S', 'cd')
    comprobar_parser(asa7, G7, 'S', 'cd')
    mt8 = mt_de("""
q0: 1/1,D->q1; 0/0,D; #/#,N->qf; b/b,N->qf
q1: 1/X,D->q2; 0/0,D->q0; #/#,N->qf; b/b,N->qf
q2: 0/0,D; 1/1,D; #/#,D; b/#,I->q3
q3: 0/0,I; 1/1,I; #/#,I; X/1,D->q0""", 'q0', ['qf'])
    for w in bits(9):
        ac, sal, _, _ = corre_mt(mt8, w)
        assert ac and sal == w + '#' * pares(w), w
    celdas = corre_mt(mt8, '1110101011')[3]
    X.append(dict(t='01/07/2023 · Tema B', sub='Segunda evaluación parcial · 100 puntos', q=[
        ('1', '10 puntos', p('Un autómata con pila recibe cadenas del alfabeto Σ = {a, b, •} y apila una letra «x» por cada «a» y una «y» por cada «b» hasta que llega a •. Siendo el estado inicial q_{0}, donde realiza todo el apilado, y con la cadena de entrada ababb•, represente en símbolos el segundo y el tercer movimiento.'),
         p('El primero es (q_{0}, ababb•, #) ⊢ (q_{0}, babb•, #x).', 'Segundo: ' + ok('(q_{0}, babb•, #x) ⊢ (q_{0}, abb•, #xy)'), 'Tercero: ' + ok('(q_{0}, abb•, #xy) ⊢ (q_{0}, bb•, #xyx)'))),
        ('2', '10 puntos', p('Defina y explique qué es una gramática con atributos y para qué se utiliza.'),
         p('Es una GIC a la que se le suman atributos, reglas semánticas y condiciones: ' + ok('GA = (Σ_{T}, Σ_{N}, S, P, A, R, C)') + '. A son los atributos de los símbolos, R las acciones o reglas semánticas que los calculan en cada producción y C las condiciones que tienen que cumplir.',
           'Se usa para especificar formalmente la semántica de un lenguaje y hacer el análisis semántico: chequear tipos, calcular valores, verificar declaraciones. Los atributos pueden ser sintetizados (de los hijos) o heredados (del padre y los hermanos).')),
        ('3', '10 puntos', p('Exprese simbólicamente las formas en que un autómata con pila acepta lenguajes.'),
         ol('Por vaciado de pila: L = {α ∈ Σ_{E}^{*} / (q_{0}, α, #) ⊢^{*} (q_{f}, λ, #), q_{f} ∈ Q}',
            'Por estado de aceptación: L = {α ∈ Σ_{E}^{*} / (q_{0}, α, #) ⊢^{*} (q_{f}, λ, δ), q_{f} ∈ A, δ ∈ Γ^{*}}',
            'Por vaciado de pila y estado de aceptación: L = {α ∈ Σ_{E}^{*} / (q_{0}, α, #) ⊢^{*} (q_{f}, λ, #), q_{f} ∈ A}') + p('En las tres se lee toda la cadena (λ).')),
        ('4', '10 puntos', p('Dado Σ = {0, 1, 2}, indique la máquina abstracta más restrictiva capaz de reconocer cada lenguaje y si debe ser determinista o no: a) L = {αψα / α, ψ ∈ Σ^{*} y α = ψ^{-1}} b) L = {δ / δ = (10)^{*} 2 (10)^{*} (10)^{*}}'),
         p('a) Con ψ = α^{-1} queda αα^{-1}α: hay que comparar tres partes y una pila no alcanza → ' + ok('ALA') + ' (determinista).', 'b) Es una expresión regular → ' + ok('AFD') + '.')),
        ('5', '10 puntos', p('Explique el funcionamiento del ALA y la MT como ejecutoras de procedimientos.'),
         p('Transforman la cadena de entrada en una de salida: ' + ok('(q_{0}, α, 1) ⊢^{*} (q_{f}, β, k)') + ', con α ∈ Σ_{E}^{*} y β ∈ Γ^{*}: el resultado es lo que queda en la cinta al detenerse (procedimiento efectivo). Si el proceso se repite sin fin, (p, α, 1) ⊢^{∞} … La diferencia es que el ALA trabaja dentro de ├α┤ y la MT puede usar más cinta.')),
        ('6', '5 puntos', p('Un ALA recibe cadenas del alfabeto Σ = {x, y, z}. Represente la transición que, estando en el estado A, con la cadena ├zzy┤ en la cinta y el cabezal en la posición 2, pasa al estado C, graba un 0 y mueve el cabezal a la derecha.'),
         p('En la posición 2 hay una z (├ es la posición 0). ' + ok('f(A, z) = (C, 0, D)'))),
        ('7', '15 puntos', p('Dada G = ({c, d}, {S, A, B, C}, S, P) con P = {S := AcB, A := cc | dB, B := c | dC, C := c | d}: a) construir el grafo del analizador sintáctico ascendente (10p); b) escribir su definición formal (5p).'),
         p('En p: desplazar cada terminal (c, z/zc y d, z/zd) y reducir cada regla (λ, α/A, con α como queda en la pila); de p a q: λ, #S/#.')
         + parser_html(asa7, 'ASA', ['c', 'd'], ['c', 'd', 'S', 'A', 'B', 'C', '#'], G7)
         + p('Por ejemplo, cccc: ' + movs_ap(acepta_ap(asa7, 'cccc')) + '.')),
        ('8', '30 puntos', p('Diseñar una MT que lea una cadena de bits y grabe a la derecha de la cadena un símbolo # por cada subcadena 11 encontrada, dejando la cadena originalmente como estaba. Ejemplo: entrada b̂b̂1110101011b̂b̂ → salida b̂b̂1110101011##b̂b̂. a) Grafo y definición formal (20p). b) Complejidad estructural (5p). c) Complejidad espacial (5p).'),
         p('El ejemplo da dos #: los «11» se cuentan sin solaparse (en 111 hay uno solo y el tercer 1 empieza de nuevo). q_{1} recuerda que el anterior fue un 1; al encontrar el segundo lo marca con X, va al final a grabar # y vuelve a la X para restaurarla.')
         + mt_html(mt8, ['0', '1', '#', 'X', BL], ['0', '1'], ['0', '1', '#', 'X', BL])
         + p('b) ' + ok('S = |Q| · |Γ| = 5 · 5 = 25') + '.', f'c) Usa las n celdas de la cadena más una por cada # (a lo sumo n/2) y un blanco: E(n) = n + k + 1 ≤ 3n/2 + 1 → ' + ok('O(n), lineal') + f'. Con el ejemplo (n = 10, k = 2) usa {celdas} celdas.')),
    ]))

    # ───────────────────────── 01/03/2023 · intensivo ─────────────────────────
    X.append(dict(t='01/03/2023 · Teórico', sub='Segunda evaluación parcial · ciclo 2022, turno unificado (intensivo) · 8 preguntas de 12,5 puntos', q=[
        ('1', '12,5 puntos', p('Dado el movimiento (p, aaab, #) ⊢ (p, aaab, #S), donde p es el estado inicial, ¿se puede determinar de qué analizador sintáctico se trata? Justifique.'),
         p(ok('Sí, un ASD') + ': apila el axioma sin leer nada, que es como arranca el descendente (el ascendente termina con el axioma, no empieza).')),
        ('2', '12,5 puntos', p('¿El lenguaje L = {1^{2n} 0^{n} 1^{3n} / n ≥ 1} puede ser reconocido por un autómata con pila? Justifique.'),
         p(ok('No') + ': hay que comparar n con los dos bloques de 1. Con una sola pila, lo que se gasta para controlar 2n contra n ya no está para controlar 3n. No es independiente del contexto (hace falta un ALA).')),
        ('3', '12,5 puntos', p('Defina formalmente el ALA y explique por qué se lo conoce como máquina ejecutora de procedimientos.'),
         p(ok('ALA = (Σ_{E}, Γ, Q, q_{0}, A, f)') + ', Γ = Σ_{E} ∪ {├, ┤} ∪ Ω, f: Q × Γ → Q × Γ × {I, D, N, P}.', 'Es ejecutora porque además de leer escribe sobre la cinta: transforma la cadena de entrada en otra (el resultado del procedimiento), (q_{0}, ├α┤, 0) ⊢^{*} (q_{f}, ├β┤, k).')),
        ('4', '12,5 puntos', p('¿La expresión regular 1^{*}01(01)^{*}1^{*} puede ser reconocida por un autómata con pila? Justifique.'),
         p(ok('Sí') + ': es regular, y los regulares están incluidos en los independientes del contexto. Un AF es un AP que no usa la pila.')),
        ('5', '12,5 puntos', p('Un AFD demora N unidades de tiempo en analizar una cadena de longitud N. ¿Se puede diseñar un ALA que demore menos unidades de tiempo?'),
         p(ok('No') + ': cualquier máquina tiene que leer los N símbolos, y lee uno por movimiento. N es el mínimo (el ALA, además, arranca en ├).')),
        ('6', '12,5 puntos', p('Una MT copia la cadena de entrada y la ubica al final, después de un «=» (0001 → 0001=0001). ¿Qué orden de complejidad temporal tiene? Justifique.'),
         p(ok('O(n^{2})') + ': por cada uno de los n símbolos va hasta el final (más de n celdas) y vuelve.')),
        ('7', '12,5 puntos', p('Una MT está en un estado y, al leer un símbolo de la entrada, transita a otro estado escribiendo otro símbolo y mueve el cabezal a la derecha y a la izquierda (ambos). ¿Es determinista, no determinista o está mal definida? Justifique.'),
         p(ok('No determinista') + ': para la misma configuración hay dos siguientes, f: Q × Γ → P(Q × Γ × {I, D, N, P}).')),
        ('8', '12,5 puntos', p('En una MT, la complejidad espacial está dada por E(n) = n + 5. ¿Podemos determinar la temporal? ¿Se podría dar una cota mínima de la temporal sabiendo que esos 5 elementos los escribe después de la cadena de entrada?'),
         p('La temporal no se deduce de la espacial. Pero, para escribir en la celda n + 5 arrancando en la 1, el cabezal tiene que pasar por todas: ' + ok('T(n) ≥ n + 4') + ' (y por lo tanto es por lo menos lineal).')),
    ]))
    ap_i = ap_de("""
q0: 0,#/#X->q1
q1: 0,X/XX; 1,X/λ->q2
q2: 1,X/λ; 2,#/#Y->q3; 0,#/#->q5
q3: 2,Y/YY; 0,Y/Y->q4
q4: 0,Y/Y; 1,Y/λ->q6
q6: 1,Y/λ; λ,#/#->q7
q5: 0,#/#; λ,#/#->q7""", 'q0', ['q7'])
    def L_i(w):
        mm = re.fullmatch(r'(0+)(1+)(2*)(0+)(1*)', w)
        return bool(mm) and len(mm.group(1)) == len(mm.group(2)) and len(mm.group(3)) == len(mm.group(5))
    comprobar_ap(ap_i, '012', L_i, 8)
    mt_neg = mt_de("""
a: 0/0,D; 1/1,D; b/=,I->b
b: 0/0,I; 1/1,I; b/b,D->c
c: 0/A,D->d0; 1/B,D->d1
d0: 0/0,D->e0; 1/1,D->e0; =/=,I->g
d1: 0/0,D->e1; 1/1,D->e1; =/=,I->g
e0: 0/0,D; 1/1,D; =/=,D; b/1,I->f
e1: 0/0,D; 1/1,D; =/=,D; b/0,I->f
f: 0/0,I; 1/1,I; =/=,I; A/A,D->c; B/B,D->c
g: A/0,I; B/1,I; b/b,D->qf""", 'a', ['qf'])
    neg = lambda s: s.translate(str.maketrans('01', '10'))
    for w in bits(8):
        if w: assert corre_mt(mt_neg, w)[:2] == (True, w + '=' + neg(w[:-1])), w
    ala_ab = mt_de('q0: ├/├,D; A/B,D; B/A,D; ┤/┤,P', 'q0', ['q0'])
    for w in palabras('AB', 6):
        assert corre_ala(ala_ab, w)[:2] == (True, w.translate(str.maketrans('AB', 'BA')))
    X.append(dict(t='01/03/2023 · Práctico · Tema A', sub='Segunda evaluación parcial · turno unificado (intensivo) · 30 % + 40 % + 30 %', q=[
        ('E1', '30 %', p('Dado el lenguaje G = {0^{n} 1^{n} 2^{p} 0^{k} 1^{p} / n ≥ 1, p ≥ 0, k ≥ 1}: a) diseñar un autómata con pila que lo reconozca; b) construir la tabla operativa para la palabra 01201.'),
         p('Con p = 0 no hay 2 ni 1 finales: después de los 1 se leen solo los 0 (q_{5}).') + fig(grafo_ap(ap_i, estados_ap(ap_i))) + def_ap(ap_i, estados_ap(ap_i), ['0', '1', '2'], ['X', 'Y', '#'])
         + p('b)') + tabla_operativa(acepta_ap(ap_i, '01201'))),
        ('E2', '40 %', p('Diseñar una MT que copie la cadena de entrada de forma negada y la ubique al final, después de un signo =, evitando que el último símbolo sea copiado. Σ = {0, 1}. Ejemplos: 0001001 → 0001001=111011 · 00001 → 00001=1111 · 11 → 11=0 · 1 → 1=.'),
         p('Idea: primero graba = al final. Después marca el símbolo de más a la izquierda sin copiar (0 → A, 1 → B) y mira el siguiente: si es =, ese era el último y no se copia (g restaura las marcas y acepta); si no, va al final y graba el negado.')
         + mt_html(mt_neg, ['0', '1', 'A', 'B', '=', BL], ['0', '1'], ['0', '1', 'A', 'B', '=', BL])),
        ('E3', '30 %', p('Diseñar un ALA con la mínima cantidad de estados posibles que cambie las letras A por B y las B por A. ¿Qué orden de complejidad temporal y espacial tiene? Justifique.'),
         p('Alcanza con ' + ok('un solo estado') + ', que además es de aceptación:') + mt_html(ala_ab, ['├', 'A', 'B', '┤'], ['A', 'B'], ['A', 'B', '├', '┤'], ala=True)
         + p('Temporal: una pasada de ├ a ┤, n + 1 movimientos → ' + ok('O(n)') + '. Espacial: las n celdas y los dos marcadores, n + 2 → ' + ok('O(n)') + '.')),
    ]))

    # ───────────────────────── 02/11/2022 · Teórico Tema A ─────────────────────────
    g2 = genera(reglas('S := 1A, A := 0A | 2 | 2B, B := 1 | 2 | 2C, C := 2 | 2C'), 'S', 9)
    assert g2 == {w for w in palabras('012', 9) if re.fullmatch(r'10*2(1|2*)', w)}
    X.append(dict(t='02/11/2022 · Teórico · Tema A', sub='Segunda evaluación parcial · ciclo 2022, contraturno unificado · 100 puntos', q=[
        ('1', '20 puntos', p('Dados cuatro pares de movimientos, correspondientes a cuatro autómatas finitos diferentes, diga en cada caso si corresponde a un AFD, un AFND o un AFND-λ y represente simbólicamente las transiciones a a h:') +
         tab([['', 'Movimiento 1', 'Movimiento 2'], ['A1', '(q_{1}, 1321) ⊢ (q_{2}, 321) · a', '(q_{2}, 1321) ⊢ (q_{3}, 321) · b'], ['A2', '(q_{1}, abda) ⊢ (q_{2}, bda) · c', '(q_{1}, abda) ⊢ (q_{3}, bda) · d'],
              ['A3', '(q_{1}, xxzy) ⊢ (q_{2}, xzy) · e', '(q_{2}, xxzy) ⊢ (q_{3}, xxzy) · f'], ['A4', '(q_{1}, 0010) ⊢ (q_{2}, 010) · g', '(q_{2}, 1011) ⊢ (q_{3}, 1011) · h']]),
         tab([['', 'Tipo', 'Transiciones'], ['A1', 'AFD', 'a: f(q_{1}, 1) = q_{2} · b: f(q_{2}, 1) = q_{3}'], ['A2', 'AFND (mismo estado y símbolo, dos destinos)', 'c y d: f(q_{1}, a) = {q_{2}, q_{3}}'],
              ['A3', 'AFND-λ (el 2º no consume nada)', 'e: q_{2} ∈ f(q_{1}, x) · f: q_{3} ∈ f(q_{2}, λ)'], ['A4', 'AFND-λ', 'g: q_{2} ∈ f(q_{1}, 0) · h: q_{3} ∈ f(q_{2}, λ)']], 't izq')),
        ('2', '20 puntos', p('Siendo la expresión regular 1 0^{*} 2 (1 + 2^{*}), dar la gramática G que genera el lenguaje que denota.'),
         p('Después de 1 0^{*} 2 viene «1», o 2^{*} (que puede ser vacío):', ok('G = ({0, 1, 2}, {S, A, B, C}, S, {S := 1A, A := 0A | 2 | 2B, B := 1 | 2 | 2C, C := 2 | 2C})'))),
        ('3', '20 puntos', p('Diga cuáles de estos lenguajes pueden ser reconocidos por autómatas con pila, aclarando si son APD o APND (Σ_{E} = {0, 1, 2, x}, α ∈ {0, 1, 2}^{*}, n, m, p ≥ 1): L1 = 0^{n} 1 2 1^{2n} · L2 = 0^{m} 2^{n} 1^{p} con n = m + p · L3 = α x α · L4 = α x α^{-1} · L5 = α α^{-1}.'),
         ul('L1: ' + ok('APD') + ' (apila dos por cada 0, o desapila una cada dos 1).', 'L2 = 0^{m} 2^{m+p} 1^{p}: ' + ok('APD') + ' (los 2 primero desapilan los 0 y después apilan para los 1).',
            'L3 = αxα: ' + ok('no') + ' es independiente del contexto (es una copia): hace falta un ALA.', 'L4 = αxα^{-1}: ' + ok('APD') + ' (la x marca el medio).', 'L5 = αα^{-1}: ' + ok('APND') + ' (no sabe dónde está el medio).')),
        ('4', '4 puntos', p('Entre el alfabeto de entrada Σ_{e} y el de pila Γ de un AP la relación es: a) Σ_{e} = Γ siempre b) Σ_{e} = Γ nunca c) Σ_{e} = Γ a veces d) Σ_{e} ≠ Γ a veces e) ninguna.'), p(ok('b)') + ': # ∈ Γ y # ∉ Σ_{e}.')),
        ('5', '4 puntos', p('La función de transición de un analizador sintáctico es definida a partir de: a) las palabras del lenguaje b) los símbolos de entrada c) las reglas de producción de la gramática d) a y b e) a y c f) b y c.'),
         p(ok('f) b y c') + ': una transición por cada terminal (a, a/λ en el ASD o desplazar en el ASA) y una por cada regla.')),
        ('6', '8 puntos', p('La o las diferencias en las definiciones formales del ALA y la MT son:'),
         p('ALA = (Σ_{E}, Γ, Q, q_{0}, A, f) con Γ = Σ_{E} ∪ {├, ┤} ∪ Ω. MT = (Σ_{E}, Γ, Q, q_{0}, A, f, b̂) con Γ = Σ_{E} ∪ {b̂} ∪ Ω. ' + ok('La MT tiene el blanco b̂ y el ALA los marcadores ├ y ┤') + '; la función de transición es igual.')),
        ('7', '8 puntos', p('Indique qué representa la complejidad temporal T(n) en una MT.'), p('La ' + ok('cantidad de movimientos') + ' (unidades de tiempo) que hace la MT para resolver el problema con una entrada de largo n.')),
        ('8', '8 puntos', p('Los problemas que pueden ser resueltos en tiempo polinómico por una MTND son de tipo:'), p(ok('NP'))),
        ('9', '8 puntos', p('Los atributos de una gramática con atributos, según su forma y el momento en que calculan sus valores, se pueden clasificar en:'),
         p('Según la forma: ' + ok('sintetizados y heredados') + '. Según el momento: ' + ok('estáticos') + ' (al compilar) y ' + ok('dinámicos') + ' (al ejecutar).')),
    ]))

    # ───────────────────────── 2022 · Práctico Tema A ─────────────────────────
    a1 = af({'t': {'a': 'tu', LAM: 'u'}, 'u': {'b': 'v', LAM: 'v'}, 'v': {'b': 'vw'}, 'w': {'a': 'u'}}, 't', 'w', 'ab')
    d1, t1 = a_afd(a1)
    G2 = 'S := DaE, D := aa | bE, E := a | bM, M := a | b'
    asd2 = asd_de(reglas(G2), 'S', 'ab')
    comprobar_parser(asd2, G2, 'S', 'ab')
    mt_aa = mt_de("""
q0: 0/0,D; 1/1,D->q1; b/#,N->qf
q1: 0/0,D->q0; 1/A,I->q2; b/#,N->qf
q2: 1/A,D->q3
q3: A/A,D->r0
r0: 0/0,D; 1/1,D->r1; b/b,N->qf
r1: 0/0,D->r0; 1/A,I->q2; b/b,N->qf""", 'q0', ['qf'])
    for t in itertools.product('01', repeat=8):
        w = ''.join(t); sal = corre_mt(mt_aa, w)[1]
        assert sal == (reemplaza(w, 'A') if '11' in w else w + '#'), w
    X.append(dict(t='2022 · Práctico · Tema A', sub='Segundo parcial práctico · 30 % + 35 % + 35 %', q=[
        ('E1', '30 %', p('Dado el AFND-λ de la tabla: a) construir los conjuntos T y T^{*} (5 %); b) convertirlo a AFD equivalente (20 %); c) dar la definición formal (5 %).') + tabla_af(a1),
         tabla_T(a1) + p('b)') + t1 + dos(tabla_af(d1, lam=False, det=True), fig(grafo_af(d1))) + p('c) ' + def_af(d1)[3:-4])),
        ('E2', '35 %', p('Dada G = ({a, b}, {S, D, E, M}, S, P), P = {S := DaE, D := aa | bE, E := a | bM, M := a | b}: a) construir el analizador sintáctico descendente a través de su grafo (15 %); b) definición formal del autómata (5 %); c) tabla operativa para la palabra «baaa» (15 %).'),
         parser_html(asd2, 'ASD', ['a', 'b'], ['a', 'b', 'S', 'D', 'E', 'M', '#'], G2) + p('c)') + tabla_operativa(acepta_ap(asd2, 'baaa'))),
        ('E3', '35 %', p('Diseñar una MT que reconozca las subtiras «11» que contenga un byte leído como cadena de entrada y las reemplace por «AA». Si al finalizar la cadena no encontró ninguna subtira «11», debe grabar un símbolo numeral a la derecha de la cadena y terminar; caso contrario, solo parar. Grafo y definición formal. Ejemplos: 10110011 → 10AA00AA · 11110101 → AAAA0101 · 10010100 → 10010100#.'),
         p('q_{0}/q_{1}: todavía no encontró ninguna (q_{1}: el anterior fue un 1); r_{0}/r_{1}: ya encontró. Con el segundo 1 graba A, vuelve a poner A en el primero y sigue. Al blanco: desde q graba #, desde r solo para.')
         + mt_html(mt_aa, ['0', '1', 'A', '#', BL], ['0', '1'], ['0', '1', 'A', '#', BL])),
    ]))

    # ───────────────────────── Práctico sin fecha · ejercicio 3 (foto de un compañero) ─────────────────────────
    mt_13 = mt_de("""
s0: 1/1,D->s1
s1: 1/1,D; 2/2,D; 3/3,D; b/b,I->s2
s2: 3/3,I->s3
s3: 1/1,I; 2/2,I; 3/3,I; b/b,D->m0
m0: X/X,D; 2/2,D; 1/X,D->m1; 3/X,D->m2; b/b,N->qf
m1: 1/1,D; 2/2,D; X/X,D; 3/X,I->v
m2: 3/3,D; 2/2,D; X/X,D; 1/X,I->v
v: 1/1,I; 2/2,I; 3/3,I; X/X,I; b/b,D->m0""", 's0', ['qf'])
    L13 = lambda w: w[:1] == '1' and w[-1:] == '3' and w.count('1') == w.count('3')
    for w in palabras('123', 8):
        assert corre_mt(mt_13, w)[0] == L13(w), w
    assert all(corre_mt(mt_13, w)[0] for w in ('13', '1233113')) and not any(corre_mt(mt_13, w)[0] for w in ('131', '213'))
    X.append(dict(t='Práctico (sin fecha) · Ejercicio 3', sub='Segundo parcial práctico · ejercicio 3 (35 %)', q=[
        ('E3', '35 %', p('Dado Σ_{E} = {1, 2, 3}, se pide diseñar una máquina de Turing que reconozca cadenas sin longitud fija que comiencen con un símbolo «1» y terminen con un símbolo «3». Las cadenas a ser reconocidas no vienen ordenadas ascendentemente, es decir, los símbolos 1, 2 y 3 pueden estar ubicados en cualquier orden, pero se respeta la condición de que siempre existe igual cantidad de símbolos «1» que de símbolos «3». Dar la definición formal de la máquina de Turing (25 %).',
                             'Cadenas a ser aceptadas: «13», «1233113». Cadenas a no ser aceptadas: «131», «213».'),
         p('Idea: primero controla los extremos (s_{0} exige un 1 al principio; s_{1} va hasta el final y s_{2} exige un 3 en el último lugar) y vuelve al principio. Después, en cada vuelta, m_{0} busca el primer 1 o 3 sin marcar y lo tacha con X: si es un 1, m_{1} busca un 3 a la derecha; si es un 3, m_{2} busca un 1. Los 2 se saltean. Si m_{0} llega al blanco sin encontrar ninguno, quedaron todos en pareja y acepta; si falta la pareja, no hay transición y rechaza.')
         + mt_html(mt_13, ['1', '2', '3', 'X', BL], ['1', '2', '3'], ['1', '2', '3', 'X', BL])
         + p('Con los ejemplos: 13 y 1233113 llegan a q_{f}; 131 se traba en s_{2} (el último es un 1) y 213 en s_{0} (empieza con 2).')),
    ]))

    # ───────────────────────── 25/06/2022 · Teórico Temas A y B ─────────────────────────
    X.append(dict(t='25/06/2022 · Teórico · Tema A', sub='2do parcial teórico · 100 puntos', q=[
        ('1', '20 puntos', p('¿Qué es la semántica en los lenguajes formales? ¿Qué serían los atributos en la gramática con atributos?'),
         p('La semántica estudia el ' + ok('significado') + ' de las expresiones sintácticamente correctas: el conjunto de reglas que dicen qué significa cada sentencia bien escrita.',
           'Los atributos son propiedades asociadas a los símbolos de la gramática (valor, tipo, dirección…) que se calculan con las reglas semánticas de cada producción; pueden ser sintetizados o heredados.')),
        ('2', '10 puntos', p('Defina en símbolos, y aclare cada uno de ellos, el lenguaje aceptado por un AP determinista.'),
         ol('Vaciado de pila: L = {α ∈ Σ_{E}^{*} / (q_{0}, α, #) ⊢^{*} (q, λ, #)}', 'Estado de aceptación: L = {α / (q_{0}, α, #) ⊢^{*} (q, λ, δ), q ∈ A, δ ∈ Γ^{*}}', 'Los dos: L = {α / (q_{0}, α, #) ⊢^{*} (q, λ, #), q ∈ A}')
         + p('q_{0} ∈ Q inicial, α la cadena (λ: se leyó toda), # ∈ Γ el fondo de la pila, A ⊆ Q los de aceptación.')),
        ('3', '10 puntos', p('Las relaciones entre el alfabeto de entrada Σ y el de pila Γ en un AP son (marcar las correctas): Σ y Γ nunca pueden ser iguales · Σ siempre está incluido en Γ · Σ y Γ pueden no tener elementos en común · Nunca Γ puede estar incluido en Σ.'),
         ul('Nunca pueden ser iguales: ' + ok('sí') + ' (# está en Γ y no en Σ).', 'Σ siempre incluido en Γ: no.', 'Pueden no tener elementos en común: ' + ok('sí') + '.', 'Nunca Γ incluido en Σ: ' + ok('sí') + ' (por el #).')),
        ('4', '10 puntos', p('Si un AP está en el estado p, lee 0 con x en el tope, pasa a q y apila y sobre x, ¿qué movimientos pueden representar la situación? (p, 00110, #xx) ⊢ (q, 0110, #xxy) · (p, 00110, #x) ⊢ (q, 0110, #xxy) · (p, 0110, #x) ⊢ (q, 110, #xy) · (p, 0110, #xx) ⊢ (q, 0110, #xxy).'),
         p('f(p, 0, x) = (q, xy): consume un 0 y cambia la x del tope por xy. ' + ok('Sirven el 1º y el 3º') + '. El 2º agrega dos símbolos y el 4º no consume el 0.')),
        ('5', '10 puntos', p('Escriba la configuración o descripción instantánea inicial y de aceptación de una MT determinista; explique cada símbolo utilizado.'),
         p('Inicial: ' + ok('(q_{0}, b̂αb̂, 1)') + ': estado inicial, la cadena entre blancos y el cabezal en la posición 1 (el primer símbolo).', 'De aceptación: ' + ok('(q_{f}, b̂βb̂, k) con q_{f} ∈ A') + ' y la MT detenida: β lo que quedó en la cinta y k la posición del cabezal.')),
        ('6', '10 puntos', p('¿Cuál es la definición formal de un APND? Explique cada símbolo; no se olvide de la función de transición.'),
         p(ok('APND = (Σ_{E}, Γ, Q, q_{0}, A, f, #)') + ': Σ_{E} alfabeto de entrada; Γ alfabeto de pila; Q estados (finito, no vacío); q_{0} ∈ Q inicial; A ⊆ Q de aceptación; # ∈ Γ el fondo de pila (# ∉ Σ_{E}); ' + ok('f: Q × (Σ_{E} ∪ {λ}) × Γ → P(Q × Γ^{*})') + '.')),
        ('7', '10 puntos', p('¿Qué significan las siglas LR(k)?'),
         p(ok('Left to right, Rightmost derivation') + ': lee la entrada de izquierda a derecha y arma la derivación por derecha (al revés), mirando k símbolos de preanálisis. Es la familia de los analizadores ascendentes.')),
        ('8', '10 puntos', p('Calcule la complejidad espacial, temporal y estructural: una MT que, al recibir una cadena de n dígitos, demora 2 veces el tamaño de la cadena en procesarla, pero el tamaño de la cadena siempre se mantiene constante. El alfabeto de entrada tiene 2 símbolos, usa 4 símbolos auxiliares y tiene 6 estados.'),
         p(ok('T(n) = 2n') + ' · ' + ok('E(n) = n') + ' (la cinta no crece) · ' + ok('S = |Q| · |Γ| = 6 · (2 + 4 + 1) = 42') + ' (Γ incluye el blanco).')),
        ('9', '10 puntos', p('¿A qué se llaman problemas tratables e intratables?'),
         p(ok('Tratables') + ': los que tienen solución con complejidad polinómica o menor (se resuelven en un tiempo razonable). ' + ok('Intratables') + ': los que solo tienen soluciones de orden mayor que polinómico (exponencial, factorial…).')),
    ]))
    X.append(dict(t='25/06/2022 · Teórico · Tema B', sub='2do parcial teórico · 100 puntos', q=[
        ('1', '20 puntos', p('¿Qué es una gramática con atributos? ¿Cómo se obtienen los valores de los atributos?'),
         p('GA = (Σ_{T}, Σ_{N}, S, P, A, R, C): una GIC con atributos (A), reglas semánticas (R) y condiciones (C). Los valores se calculan con las reglas semánticas de cada producción, recorriendo el árbol: los ' + ok('sintetizados') + ' con los atributos de los hijos (de abajo hacia arriba) y los ' + ok('heredados') + ' con los del padre y los hermanos.')),
        ('2', '10 puntos', p('Defina en símbolos, y aclare cada uno, el lenguaje aceptado por un AP no determinista.'),
         p('Las mismas tres formas que en el determinista (vaciado de pila, estado de aceptación, o las dos), con f: Q × (Σ_{E} ∪ {λ}) × Γ → P(Q × Γ^{*}): la cadena se acepta si ' + ok('alguna') + ' secuencia de movimientos llega a la configuración de aceptación.')),
        ('3', '10 puntos', p('Relaciones entre Σ y Γ en un AP (marcar las correctas): nunca pueden ser iguales · pueden no tener elementos en común · Γ siempre está incluido en Σ · Σ siempre está incluido en Γ · nunca Γ puede estar incluido en Σ.'),
         p(ok('Nunca iguales, pueden no tener elementos en común y nunca Γ incluido en Σ') + '.')),
        ('4', '10 puntos', p('El AP está en p, lee 0 con x en el tope, pasa a q y apila y sobre x. Opciones: (p, 00110, #xx) ⊢ (q, 0110, #xxy) · (p, 00110, #x) ⊢ (q, 0110, #xxy) · (p, 0110, #yx) ⊢ (q, 110, #yxy) · (p, 0110, #x) ⊢ (q, 110, #xy) · (p, 0110, #xx) ⊢ (q, 0110, #xxy).'),
         p(ok('Sirven la 1ª, la 3ª y la 4ª') + ': en todas se consume un 0 y la x del tope pasa a xy, sin importar lo que hay debajo.')),
        ('5', '10 puntos', p('Escriba la configuración o descripción instantánea inicial y de aceptación en un ALA; explique cada símbolo.'),
         p('Inicial: ' + ok('(q_{0}, ├α┤, 0)') + ' (cabezal sobre ├). De aceptación: ' + ok('(q_{n}, ├β┤, m) con q_{n} ∈ A y m = |α| + 1') + ' (el ALA detenido sobre ┤).')),
        ('6', '10 puntos', p('Una máquina de Turing acepta dos interpretaciones. Indique cuáles son y explique cada una.'),
         p(ok('Reconocedora de lenguajes') + ': acepta o rechaza la cadena (reconoce los lenguajes tipo 0). ' + ok('Ejecutora de procedimientos') + ' (transductora): transforma la cadena de entrada en un resultado que queda en la cinta.')),
        ('7', '10 puntos', p('¿Qué significan las siglas LL(k)?'),
         p(ok('Left to right, Leftmost derivation') + ': lee de izquierda a derecha y arma la derivación por izquierda, con k símbolos de preanálisis. Son los analizadores descendentes predictivos.')),
        ('8', '10 puntos', p('Una MT, al recibir una cadena de n dígitos, demora 3 veces el tamaño de la cadena, que se mantiene constante; el alfabeto de entrada tiene 4 símbolos, usa 2 auxiliares y tiene 5 estados. Complejidad espacial, temporal y estructural.'),
         p(ok('T(n) = 3n') + ' · ' + ok('E(n) = n') + ' · ' + ok('S = 5 · (4 + 2 + 1) = 35'))),
        ('9', '10 puntos', p('¿A qué se llaman problemas P, NP y NP-completos?'),
         p(ok('P') + ': resueltos por una MT determinista en tiempo polinómico. ' + ok('NP') + ': resueltos por una MT no determinista en tiempo polinómico. ' + ok('NP-completos') + ': los más difíciles de NP: cualquier problema de NP se reduce a ellos en tiempo polinómico; si uno estuviera en P, sería P = NP.')),
    ]))

    # ───────────────────────── Sin fecha ─────────────────────────
    G7b = 'S := cABc, A := aBb | b, B := bAa | a'
    asd7 = asd_de(reglas(G7b), 'S', 'abc')
    comprobar_parser(asd7, G7b, 'S', 'abc')
    mt_ab = mt_de("""
q0: A/A,D->q1; B/B,D; •/•,N->qA
q1: A/A,D; B/Y,D->q2; •/•,N->qA
q2: A/A,D; B/B,D; •/•,D; b/•,I->q3
q3: A/A,I; B/B,I; •/•,I; Y/B,D->q0""", 'q0', ['qA'])
    for w in palabras('AB', 8):
        ac, sal, _, _ = corre_mt(mt_ab, w)
        assert ac == ('AB' in w) and sal == w + '•' * w.count('AB'), w
    X.append(dict(t='2º parcial (sin fecha)', sub='Segunda evaluación parcial · 100 puntos', q=[
        ('1', '5 puntos', p('Expresar en símbolos la configuración inicial de un autómata con pila e indicar qué es cada componente.'),
         p(ok('(q_{0}, α, #)') + ': q_{0} el estado inicial, α ∈ Σ_{E}^{*} la cadena entera por leer y # el símbolo de fondo, solo en la pila.')),
        ('2', '14 puntos', p('Analizadores sintácticos: colocar una X en la casilla correcta (ASD o ASA), 2 puntos cada una.'),
         tab([['', 'ASD', 'ASA'], ['Comienza a operar a partir del axioma de la gramática', '✔', ''], ['Tiene una transición f(q, a, a) = {(q, λ)} por cada a ∈ Σ_{T}', '✔', ''],
              ['Tiene una transición f(p, λ, α) = {(p, A)} por cada regla A := α en P', '', '✔'], ['Procura desarrollar por la izquierda una derivación a medida que la sentencia es leída', '✔', ''],
              ['Tiene una transición f(p, λ, #) = {(q, #S)}, con S ∈ Σ_{N} el axioma', '✔', ''], ['Genera el árbol de análisis sintáctico desde las hojas hacia la raíz', '', '✔'],
              ['Tiene una transición f(p, a, z) = (p, za) para todo a ∈ Σ_{T} y z ∈ (Σ_{T} ∪ Σ_{N} ∪ {#})', '', '✔']], 't izq')),
        ('3', '5 puntos', p('¿En qué se diferencian el alfabeto de símbolos de cinta de un ALA y de una MT?'),
         p('ALA: ' + ok('Γ = Σ_{E} ∪ {├, ┤} ∪ Ω') + ' (marcadores de inicio y fin). MT: ' + ok('Γ = Σ_{E} ∪ {b̂} ∪ Ω') + ' (el blanco de la cinta infinita).')),
        ('4', '4 puntos', p('La máquina de Turing que agrega más hardware a la versión original se denomina…'), p(ok('MT generalizada') + ' (más cintas, cabezales, pilas, contadores…).')),
        ('5', '10 puntos', p('Defina una gramática con atributos e indique qué es cada uno de sus componentes.'),
         p(ok('GA = (Σ_{T}, Σ_{N}, S, P, A, R, C)') + ': Σ_{T} terminales, Σ_{N} no terminales, S axioma, P producciones, A atributos de los símbolos, R reglas o acciones semánticas asociadas a P, C condiciones que deben cumplir los atributos.')),
        ('6', '12 puntos', p('Marque con X los que son módulos conceptuales de un compilador: enlazador · depurador · adm. de tabla de símbolos · gen. de código intermedio · análisis léxico · administrador de librerías · gestor de variables · inspección de flujo · análisis isotópico · análisis sintáctico · análisis semántico · optimizador de código.'),
         p(ok('Análisis léxico, sintáctico y semántico, administración de la tabla de símbolos, generación de código intermedio y optimizador de código') + '. Enlazador, depurador y administrador de librerías son del contexto del compilador, no de él; los otros no existen como módulos.')),
        ('7', '25 puntos', p('Dado el dígrafo de un analizador sintáctico (p –λ, #; #S→ q; en q: λ, S; cABc · λ, A; aBb · λ, A; b · λ, B; bAa · λ, B; a · a, a; λ · b, b; λ · c, c; λ; q –λ, #; #→ r): a) escriba la definición formal de la gramática; b) ¿el lenguaje reconocido es finito o infinito? c) definición formal del AP y tipo de analizador; d) verifique con una tabla operativa que «caabac» pertenece al lenguaje; e) ¿se necesitó preanálisis para hacerlo de forma determinista?'),
         p('a) Cada rótulo λ, A; α es una regla: ' + ok('G = ({a, b, c}, {S, A, B}, S, {S := cABc, A := aBb | b, B := bAa | a})'),
           'b) ' + ok('Infinito') + ': A ⇒ aBb ⇒ abAab ⇒ … (A y B se llaman entre sí).', 'c) Es un ' + ok('ASD') + ' (apila el axioma y expande):')
         + parser_html(asd7, 'ASD', ['a', 'b', 'c'], ['a', 'b', 'c', 'S', 'A', 'B', '#'], G7b) + p('d)') + tabla_operativa(acepta_ap(asd7, 'caabac'))
         + p('e) ' + ok('Sí') + ': con A en el tope hay dos reglas (aBb o b) y con B también (bAa o a). Mirando el próximo símbolo (a o b) se elige siempre bien: preanálisis de 1 símbolo, LL(1).')),
        ('8', '15 puntos', p('Construir una MT que, al recibir cadenas sobre {A, B}: 1) por cada subcadena AB agregue un símbolo • al final del lado derecho; 2) acepte la cadena solo si presenta la subcadena AB al menos una vez. a) Definición formal. b) Complejidad estructural. c) Complejidad espacial. d) ¿Es ejecutora de procedimientos? e) ¿Es reconocedora de lenguajes?'),
         p('q_{1} recuerda que el anterior fue A. Al ver la B la marca (Y), graba • al final y vuelve. Al terminar la cadena: si encuentra un •, hubo al menos un AB y acepta; si encuentra el blanco, no hay transición y rechaza.')
         + mt_html(mt_ab, ['A', 'B', '•', 'Y', BL], ['A', 'B'], ['A', 'B', '•', 'Y', BL])
         + p('b) ' + ok('S = 5 · 5 = 25') + '. c) n + k + 1 celdas (k = cantidad de AB ≤ n/2): ' + ok('O(n)') + '.', 'd) ' + ok('Sí') + ': transforma la cinta (agrega los •). e) ' + ok('Sí') + ': acepta exactamente las cadenas con al menos un AB, L = {A, B}^{*}AB{A, B}^{*}.')),
    ]))
    return X


F = lambda s: '2º parcial · ' + s
QUIZ = [
    quiz('una', '¿Cuáles son la configuración inicial y la final de un autómata con pila?',
         [['K_{0} = (q_{0}, α, #) y K_{n} = (q, λ, β)', True], ['K_{0} = (q_{0}, λ, #) y K_{n} = (q, #, λ)', False], ['K_{0} = (q_{0}, #) y K_{n} = (q, β)', False], ['K_{0} = (q_{0}, #, α) y K_{n} = (q, β, λ)', False]],
         '(estado, lo que falta leer, pila): arranca con toda la cadena y solo # en la pila; termina con la cadena leída.', F('13/11/2024')),
    quiz('una', 'Una máquina de Turing generalizada se caracteriza por…', [['Disponer de varias cintas o varios cabezales', True], ['Interpretar otra MT descripta en su cinta', False], ['Ser la combinación de varias MT', False], ['Ser no determinista', False]],
         'Es una MT con más hardware. Interpretar otra MT es la universal; combinar varias, la modular.', F('13/11/2024')),
    quiz('varias', 'Para G = ({a, b}, {R, Z, Y}, R, P) con P = {R := ZaY | aY, Z := aa | bY, Y := a}, ¿qué rótulos van en el ASA (analizador sintáctico ascendente)?',
         [['λ, ZaY/R en el estado p', True], ['λ, #R/# de p a q', True], ['a, X/Xa de p a q', False], ['λ, #/#R de p a q', False]],
         'El ASA desplaza (a, X/Xa como lazo en p), reduce (λ, α/A en p) y acepta con λ, #R/#. Apilar el axioma al empezar (λ, #/#R) es del descendente.', F('13/11/2024')),
    quiz('vf', 'En los analizadores sintácticos ascendentes (ASA) se puede necesitar preanálisis.', [['Verdadero', True], ['Falso', False]],
         'El ASA es no determinista (desplazar o reducir); mirando los próximos símbolos decide (LR(k)).', F('13/11/2024')),
    quiz('una', 'Una MT tiene 12 estados y 3 símbolos de cinta. ¿Cuál es su complejidad estructural de Shannon?', [['36', True], ['15', False], ['4', False], ['12³', False]],
         'S = |Q| · |Γ| = 12 · 3.', F('13/11/2024')),
    quiz('una', 'Una MT siempre graba en la cinta el doble de la cantidad de símbolos de entrada. Su complejidad espacial es…', [['E(n) = 2n, lineal', True], ['E(n) = n², cuadrática', False], ['E(n) = 2ⁿ, exponencial', False], ['Constante', False]],
         'Las celdas crecen proporcionalmente a n: O(n).', F('simulacro 28/02/2024')),
    quiz('una', 'Una MT, al leer un símbolo en cierto estado, puede pasar a otro estado escribiendo el mismo símbolo y mover el cabezal a la derecha o también a la izquierda. Es…',
         [['No determinista', True], ['Determinista', False], ['Está mal definida', False], ['Un ALA', False]],
         'Para la misma configuración hay dos siguientes: f: Q × Γ → P(Q × Γ × {I, D, N, P}).', F('simulacro 28/02/2024')),
    quiz('vf', 'El análisis semántico se ejecuta antes que el análisis léxico.', [['Verdadero', False], ['Falso', True]], 'El orden es léxico, sintáctico y semántico.', F('simulacro 28/02/2024')),
    quiz('una', 'Dado el movimiento (p, aaab, #) ⊢ (q, aaab, #S), con p el estado inicial, ¿de qué analizador sintáctico se trata?', [['ASD (descendente)', True], ['ASA (ascendente)', False], ['No se puede saber', False], ['De ninguno: es una MT', False]],
         'Apila el axioma sobre # sin leer: así arranca el descendente.', F('simulacro 28/02/2024 y 01/03/2023')),
    quiz('una', 'La relación entre el alfabeto de entrada Σ_{E} y el de pila Γ de un AP es…', [['Σ_{E} = Γ nunca', True], ['Σ_{E} = Γ siempre', False], ['Σ_{E} = Γ a veces', False], ['Σ_{E} ≠ Γ a veces', False]],
         '# (el fondo de la pila) está siempre en Γ y nunca en Σ_{E}.', F('14/11/2023 y 02/11/2022')),
    quiz('varias', 'Con Σ_{E} = {0, 1}, ¿qué lenguajes reconoce como máquina más restrictiva un autómata con pila no determinista?', [['αα^{-1}', True], ['α·α^{-1}', True], ['αα', False], ['10αα01', False]],
         'Los palíndromos pares necesitan un APND (no se sabe dónde está el medio). αα y 10αα01 son copias: hace falta un ALA.', F('14/11/2023')),
    quiz('una', 'Una MT tiene T(n) = 8, 10, 12 y 14 y E(n) = 9, 12, 15 y 18 para cadenas de largo 3, 4, 5 y 6. Entonces…', [['T(n) = 2n + 2 y E(n) = 3n', True], ['T(n) = n + 2 y E(n) = 3n', False], ['T(n) = 2n y E(n) = 3n + 1', False], ['T(n) = 2n + 2 y E(n) = n + 6', False]],
         'T sube de a 2 (con n = 3 da 8) y E de a 3 (con n = 3 da 9).', F('14/11/2023')),
    quiz('una', '¿Cuándo un problema está en la clase NP?', [['Cuando lo resuelve una MT no determinista en tiempo polinómico', True], ['Cuando no tiene solución con una MT', False], ['Cuando lo resuelve una MT determinista en tiempo polinómico', False], ['Cuando su complejidad es exponencial', False]],
         'La clase P es la de la MT determinista en tiempo polinómico; P ⊆ NP.', F('14/11/2023')),
    quiz('una', 'Un autómata con pila apila x por cada a e y por cada b. Con ababb• y q_{0} haciendo todo el apilado, ¿cuál es el segundo movimiento?',
         [['(q_{0}, babb•, #x) ⊢ (q_{0}, abb•, #xy)', True], ['(q_{0}, ababb•, #) ⊢ (q_{0}, babb•, #x)', False], ['(q_{0}, abb•, #xy) ⊢ (q_{0}, bb•, #xyx)', False], ['f(q_{0}, b, x) = (q_{0}, xy)', False]],
         'El primero lee la a; el segundo, la b; el tercero, la otra a. Pedían el movimiento, no la transición.', F('01/07/2023')),
    quiz('una', 'Un ALA sobre {x, y, z} está en A con ├zzy┤ y el cabezal en la posición 2; pasa a C, graba un 0 y mueve a la derecha. ¿Cuál es la transición?',
         [['f(A, z) = (C, 0, D)', True], ['z/0, D', False], ['(A, ├zzy┤, 2) ⊢ (C, ├z0y┤, 3)', False], ['f(A, y) = (C, 0, D)', False]],
         '├ es la posición 0, así que en la 2 hay una z. «z/0,D» es el rótulo del grafo y lo otro es el movimiento.', F('01/07/2023')),
    quiz('una', '¿El lenguaje {1^{2n} 0^{n} 1^{3n} / n ≥ 1} puede ser reconocido por un autómata con pila?', [['No: hay que comparar n con dos bloques y una pila no alcanza', True], ['Sí, con un APD', False], ['Sí, con un APND', False], ['Sí, porque es regular', False]],
         'No es independiente del contexto: hace falta un ALA.', F('01/03/2023')),
    quiz('una', 'Un AFD demora N unidades de tiempo con una cadena de largo N. ¿Se puede diseñar un ALA que demore menos?', [['No: tiene que leer los N símbolos', True], ['Sí, porque puede moverse a los dos lados', False], ['Sí, porque escribe en la cinta', False], ['Solo si es no determinista', False]],
         'Se lee un símbolo por movimiento: N es el mínimo.', F('01/03/2023')),
    quiz('una', 'Una MT copia la cadena de entrada después de un «=» (0001 → 0001=0001). ¿Qué orden de complejidad temporal tiene?', [['O(n²)', True], ['O(n)', False], ['O(log n)', False], ['O(2ⁿ)', False]],
         'Por cada símbolo va hasta el final y vuelve: n recorridos de largo proporcional a n.', F('01/03/2023')),
    quiz('una', 'Una MT tiene E(n) = n + 5 y esos 5 símbolos los escribe después de la cadena. ¿Qué cota mínima tiene T(n)?', [['T(n) ≥ n + 4', True], ['T(n) ≥ n + 5', False], ['T(n) = n + 5', False], ['No se puede decir nada', False]],
         'Para llegar de la celda 1 a la n + 5 hacen falta por lo menos n + 4 movimientos.', F('01/03/2023')),
    quiz('una', 'La función de transición de un analizador sintáctico se define a partir de…', [['Los símbolos de entrada y las reglas de producción', True], ['Las palabras del lenguaje', False], ['Solo las reglas de producción', False], ['Las palabras y las reglas', False]],
         'Hay una transición por cada terminal y una por cada regla de la gramática.', F('02/11/2022')),
    quiz('una', '¿En qué se diferencian las definiciones formales del ALA y de la MT?', [['La MT tiene el blanco b̂; el ALA, los marcadores ├ y ┤', True], ['El ALA no tiene función de transición', False], ['La MT no tiene estados de aceptación', False], ['El ALA tiene pila', False]],
         'ALA = (Σ_{E}, Γ, Q, q_{0}, A, f) con ├, ┤ ∈ Γ; MT = (Σ_{E}, Γ, Q, q_{0}, A, f, b̂).', F('02/11/2022')),
    quiz('varias', 'Los atributos de una gramática con atributos se clasifican en…', [['Sintetizados y heredados (según cómo se calculan)', True], ['Estáticos y dinámicos (según cuándo)', True], ['Generalizados y particulares', False], ['Léxicos y sintácticos', False]],
         'Sintetizados: con los hijos (ASA); heredados: con el padre y los hermanos (ASD). Estáticos al compilar, dinámicos al ejecutar.', F('02/11/2022')),
    quiz('varias', 'Un AP está en p, lee 0 con x en el tope, pasa a q y apila y sobre x. ¿Qué movimientos representan la situación?', [['(p, 00110, #xx) ⊢ (q, 0110, #xxy)', True], ['(p, 0110, #x) ⊢ (q, 110, #xy)', True], ['(p, 0110, #yx) ⊢ (q, 110, #yxy)', True], ['(p, 00110, #x) ⊢ (q, 0110, #xxy)', False], ['(p, 0110, #xx) ⊢ (q, 0110, #xxy)', False]],
         'Consume un 0 y cambia la x del tope por xy; lo de abajo no importa.', F('25/06/2022')),
    quiz('varias', '¿Qué relaciones hay entre el alfabeto de entrada Σ y el de pila Γ de un autómata con pila?', [['Nunca pueden ser iguales', True], ['Pueden no tener elementos en común', True], ['Nunca Γ puede estar incluido en Σ', True], ['Σ siempre está incluido en Γ', False]],
         '# está siempre en Γ y nunca en Σ.', F('25/06/2022')),
    quiz('una', 'Una MT tiene 6 estados, un alfabeto de entrada de 2 símbolos y usa 4 auxiliares. ¿Cuál es su complejidad estructural?', [['42', True], ['36', False], ['24', False], ['12', False]],
         'S = |Q| · |Γ| = 6 · (2 + 4 + 1): Γ incluye el blanco. En el Tema B, con 5 estados y 4 + 2 auxiliares, da 5 · 7 = 35.', F('25/06/2022')),
    quiz('una', '¿Qué significan las siglas LR(k)?', [['Lectura de izquierda a derecha y derivación por derecha, con k símbolos de preanálisis', True], ['Lectura de izquierda a derecha y derivación por izquierda', False], ['Left Recursion de k niveles', False], ['Lenguaje regular de k estados', False]],
         'Es la familia de los analizadores ascendentes; LL(k) es la de los descendentes (derivación por izquierda).', F('25/06/2022')),
    quiz('varias', 'Marque los que son módulos conceptuales de un compilador:', [['Análisis léxico', True], ['Análisis semántico', True], ['Administración de la tabla de símbolos', True], ['Optimizador de código', True], ['Enlazador', False], ['Depurador', False]],
         'El enlazador y el depurador son del contexto del compilador, no módulos de él.', F('sin fecha')),
]
