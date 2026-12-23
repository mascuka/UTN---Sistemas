# Sintaxis y Semántica · finales: los de las fotos, pasados en limpio y resueltos (ver ssl_parciales.py).
import itertools, re
from ssl_maquinas import (acepta_afnd, acepta_ap, corre_mt, corre_ala, palabras, genera, reglas, mt_de, ap_de, LAM, BL)
from ssl_parciales_base import (m, tab, ul, ol, ok, p, nota, fig, dos, af, afd_de, tabla_af, grafo_af, a_afd, tabla_T, minimo, def_af,
                                arbol, grafo_ap, tabla_operativa, movs_ap, def_ap, quiz)
from ssl_parciales_p1 import misma_gramatica, acepta_lo_mismo
from ssl_parciales_p2 import comprobar_ap, estados_ap, mt_html

CHOMSKY = tab([['Tipo', 'Nombre', 'Formato de las producciones', 'Máquina'],
               ['0', 'Estructurados por frases (sin restricciones)', 'αAβ := γ, A ∈ Σ_{N}, α, β, γ ∈ (Σ_{T} ∪ Σ_{N})^{*}', 'MT'],
               ['1', 'Dependientes del contexto', 'αAβ := αγβ o S := λ, γ ∈ (Σ_{T} ∪ Σ_{N})^{+}', 'ALA'],
               ['2', 'Independientes del contexto', 'A := α o S := λ, α ∈ (Σ_{T} ∪ Σ_{N})^{+}', 'AP'],
               ['3', 'Regulares', 'A := a | aB (o A := a | Ba) y S := λ', 'AF']], 't izq')


def examenes():
    X = []

    # ───────────────────────── 19/12/2024 ─────────────────────────
    g1 = sorted(genera(reglas('S := BQ0, Q := C0 | 2 | 21, B := 1, C := 01 | 2'), 'S', 9), key=lambda w: (len(w), w))
    assert g1 == ['120', '1200', '1210', '10100']
    g2 = af({'S': {'2': 'A'}, 'A': {'0': 'C', '1': 'B'}, 'B': {'1': 'C', '0': 'F'}, 'C': {'1': 'F', '2': 'F'}, 'F': {}}, 'S', 'F', '012')
    acepta_lo_mismo(g2, 'S := 2A, A := 0C | 1B, B := 1C | 0, C := 1 | 2', 'S')
    ap9 = ap_de("""
q0: 0,#/#->q1
q1: 1,#/#X->q2
q2: 1,X/XX; 2,X/X->q3
q3: 2,X/X; 3,X/λ->q4
q4: 3,X/λ; 4,X/λ->q5; 3,#/#->E; 4,#/#->E
q5: 4,X/λ; λ,#/#->q6; 4,#/#->E""", 'q0', ['q6'])
    def L9(w):
        mm = re.fullmatch(r'0(1+)(2+)(3+)(4+)', w)
        return bool(mm) and len(mm.group(1)) == len(mm.group(3)) + len(mm.group(4))
    comprobar_ap(ap9, '01234', L9, 7)
    X.append(dict(t='19/12/2024', sub='Examen final · 100 puntos', q=[
        ('1', '10 puntos', p('Autómata con pila: a) exprese con sus palabras qué debe suceder en un AP para que acepte una cadena (5p); b) exprese en símbolos la aceptación por estado final y pila vacía (5p).'),
         p('a) Tiene que ' + ok('leer toda la cadena') + ' y quedar en la configuración que pide el criterio: en un estado de aceptación, con la pila vacía (solo #), o las dos cosas.',
           'b) ' + ok('(q_{0}, α, #) ⊢^{*} (q_{f}, λ, #), con α ∈ Σ_{E}^{*}, q_{f} ∈ A y # ∈ Γ'))),
        ('2', '8 puntos', p('Exprese en símbolos el movimiento generalizado desde la configuración inicial a la de aceptación de una máquina de Turing, indicando qué significa cada símbolo.'),
         p(ok('(q_{0}, b̂αb̂, 1) ⊢^{*} (q_{f}, b̂βb̂, k)') + ': q_{0} el estado inicial, α ∈ Σ_{E}^{*} la cadena de entrada entre blancos, 1 la posición inicial del cabezal; ⊢^{*} una cantidad finita de movimientos; q_{f} ∈ A, β ∈ Γ^{*} lo que quedó en la cinta y k ∈ Z la posición final, con la MT detenida.')),
        ('3', '6 puntos', p('Minimización de un autómata finito: ¿cuál es el propósito de minimizar? ¿Cuándo decimos que un AF es conexo?'),
         p('Obtener el ' + ok('AFD equivalente con la menor cantidad de estados') + ' (más simple de implementar y de entender). Es ' + ok('conexo') + ' cuando todos sus estados son accesibles desde el estado inicial.')),
        ('4', '6 puntos', p('Semántica de lenguajes: a) defina qué es la semántica de un lenguaje de programación (3p); b) ¿qué se realiza en la fase de análisis semántico del proceso de compilación? (3p)'),
         p('a) El ' + ok('significado') + ' de las sentencias sintácticamente correctas: las reglas que dicen qué hace cada una.', 'b) Se controla que lo que está bien escrito tenga sentido: compatibilidad de tipos, que los identificadores estén declarados y se usen bien, cantidad y tipo de parámetros. Usa la tabla de símbolos y deja anotado lo necesario para generar el código.')),
        ('5', '5 puntos', p('Dada una gramática G = (Σ_{T}, Σ_{NT}, S, P), defina en símbolos el lenguaje generado por G.'), p(ok('L(G) = {α ∈ Σ_{T}^{*} / S ⇒^{*} α}'))),
        ('6', '5 puntos', p('a) ¿Qué es y para qué se utiliza el algoritmo de Thompson? (2p) b) ¿Qué máquina abstracta se obtiene? (1p) c) ¿Puede el compilador usarla en forma directa o es necesario trabajar sobre ella? (2p)'),
         p('a) Es un método para ' + ok('construir un autómata a partir de una expresión regular') + ', armando autómatas chicos para cada símbolo y combinándolos para la unión, la concatenación y la clausura. Se usa para pasar de las ER de los tokens al analizador léxico.',
           'b) Un ' + ok('AFND-λ') + '. c) ' + ok('Hay que trabajarlo') + ': pasarlo a AFD (subconjuntos) y minimizarlo, para que el analizador léxico sea determinista y eficiente.')),
        ('7', '10 puntos', p('Exprese qué fases del proceso de compilación realizan las actividades que se detallan.'),
         tab([['Actividad', 'Fase'], ['Lee los caracteres del código fuente y los agrupa en unidades lógicas o tokens', 'Análisis léxico'], ['Convierte el programa fuente en un lenguaje intermedio', 'Generación de código intermedio'],
              ['Comprueba que las sentencias estén escritas en forma correcta', 'Análisis sintáctico'], ['Mejora el código intermedio para que se ejecute más rápido u ocupe menos espacio, o ambos', 'Optimización de código'],
              ['Contiene un registro por cada identificador y sus atributos', 'Tabla de símbolos']], 't izq')),
        ('8', '18 puntos', p('Ejercicio 1. Dadas G1 = ({0, 1, 2}, {S, Q, B, C}, S, P1), P1 = {S := BQ0, Q := C0 | 2 | 21, B := 1, C := 01 | 2}; G2 = ({0, 1, 2}, {S, A, B, C}, S, P2), P2 = {S := 2A, A := 0C | 1B, B := 1C | 0, C := 1 | 2}; G3 = ({0, 1}, {S, D, B}, S, P3), P3 = {S := 1D1 | 1B0, 1B0 := 100 | 110, 1D1 := 1111 | 101}; G4 = ({0, 2}, {S, A, B}, S, P4), P4 = {S := 0A, 0A := 1 | 002B, 2B := 21 | 2 | λ}. a) Clasifíquelas según Chomsky con número de tipo y nombre (5p). b) Obtenga el lenguaje que generan las tipo 1 y 2, con la derivación para la tipo 1 y árboles para la tipo 2; expréselo por enumeración (8p). c) Con la tipo 3, construya el grafo del autómata finito isomorfo y dé su definición formal (5p).'),
         p('a) G1: ' + ok('tipo 2') + ', independiente del contexto (un no terminal a la izquierda, S := BQ0 no es regular). G2: ' + ok('tipo 3') + ', regular por derecha. G3: ' + ok('tipo 1') + ', dependiente del contexto (1B0 := 100 cambia B por 0 con el contexto 1…0). G4: ' + ok('tipo 0') + ' (0A := 1 y 2B := λ achican la cadena).',
           'b) G3: S ⇒ 1D1 ⇒ 1111 · S ⇒ 1D1 ⇒ 101 · S ⇒ 1B0 ⇒ 100 · S ⇒ 1B0 ⇒ 110 → ' + ok('L(G3) = {1111, 101, 100, 110}') + '. G1: Q ⇒ 010 | 20 | 2 | 21 y S ⇒ 1Q0 → ' + ok('L(G1) = {' + ', '.join(g1) + '}') + '. Árboles de G1:')
         + dos(fig(arbol(('S', [('B', ['1']), ('Q', ['2']), '0']))), fig(arbol(('S', [('B', ['1']), ('Q', ['2', '1']), '0']))), fig(arbol(('S', [('B', ['1']), ('Q', [('C', ['2']), '0']), '0']))), fig(arbol(('S', [('B', ['1']), ('Q', [('C', ['0', '1']), '0']), '0']))))
         + p('c) Cada no terminal es un estado y se agrega F (de aceptación): A := aB da A –a→ B y A := a da A –a→ F.') + dos(fig(grafo_af(g2)), tabla_af(g2, det=True)) + def_af(g2, 'AF')),
        ('9', '15 puntos', p('Ejercicio 2. Diseñe un autómata con pila que acepte las cadenas de L = {0 1^{n+m} 2^{p} 3^{n} 4^{m} / n ≥ 1, m ≥ 1, p ≥ 1}. a) El grafo, especificando las condiciones de error de la pila (10 %). b) La definición formal (5 %).'),
         p('Idea: el 0 inicial no toca la pila; cada 1 apila X (n + m en total); los 2 se ignoran; cada 3 y cada 4 desapilan una X. Como hay al menos un 3 y un 4, quedan controlados n ≥ 1 y m ≥ 1. Errores: leer un 3 o un 4 con # en el tope (sobran 3 o 4) lleva a E; si sobran X al terminar, no se llega a q_{6}.')
         + fig(grafo_ap(ap9, estados_ap(ap9), error=['E'])) + def_ap(ap9, estados_ap(ap9), ['0', '1', '2', '3', '4'], ['X', '#'])
         + p('Por ejemplo, 01111223344 (n = 2, m = 2, p = 2):') + tabla_operativa(acepta_ap(ap9, '01111223344'))),
        ('10', '17 puntos', p('Ejercicio 3. Diseñe una máquina de Turing que, al leer de su cinta una cadena de bits sin longitud fija, realice … los «0» los cambie por símbolos «C». Si la cadena …'),
         nota('La foto corta el enunciado en esa línea y no hay otra hoja con el resto, así que no se resuelve. Para practicar una parecida, mirá en el 2º parcial las MT que reemplazan «11» por «AA» o por «00».')),
    ]))

    # ───────────────────────── 08/08/2024 ─────────────────────────
    r1 = [w for w in palabras('de', 6) if re.fullmatch(r'ed(e*d|e)', w)]
    r2 = [w for w in palabras('de', 6) if re.fullmatch(r'e(dee*d|de*d)', w)]
    assert 'ede' in r1 and 'ede' not in r2 and r1[0] in ('edd', 'ede') and r2[0] == 'edd' and set(r2) < set(r1)
    tabla5 = [(3, 8, 8), (4, 10, 11), (5, 12, 14), (6, 14, 17)]
    assert all(t == 2 * n + 2 and e == 3 * n - 1 for n, t, e in tabla5)
    P6 = 'S := 0A11 | 00A1 | 011, A := 00A | A1 | 0D | λ, B := 0A | 01 | 1D | B, C := 10D, D := 1D | D01'
    misma_gramatica(P6, 'S', 'S := 0A11 | 00A1 | 011, A := 00A | A1 | λ', 'S', 9)
    misma_gramatica(P6, 'S', 'S := 0A11 | 00A1 | 011 | 001, A := 00A | 00 | A1 | 1', 'S', 9)
    misma_gramatica(P6, 'S', 'S := 0AUU | 0ZAU | 0UU | 0ZU, A := 0ZA | 0Z | 1 | 0ZAX | 0ZX | 1X, X := 1 | 1X, Z := 0, U := 1', 'S', 9)
    mt7 = mt_de("""
s0: 1/1,D; 2/2,D; A/A,I->a0; B/B,I->e
e: 1/b,I; 2/b,I; b/b,D->qf
a0: 1/1,I; 2/2,I; b/b,D->u0
u0: 1/X,D->u1; 2/2,D; X/X,D; A/A,I->w0
u1: 1/1,D; 2/2,D; X/X,D; A/A,D; b/1,I->u2
u2: 1/1,I; 2/2,I; A/A,I; X/X,D->u0
w0: 2/2,I; X/X,I; b/b,D->v0
v0: 2/Y,D->v1; X/X,D; Y/Y,D; A/A,I->r0
v1: 1/1,D; 2/2,D; X/X,D; Y/Y,D; A/A,D; b/2,I->v2
v2: 1/1,I; 2/2,I; A/A,I; X/X,I; Y/Y,D->v0
r0: X/1,I; Y/2,I; b/b,D->qf""", 's0', ['qf'])
    for n in range(0, 7):
        for t in itertools.product('12', repeat=n):
            w = ''.join(t)
            assert corre_mt(mt7, w + 'A')[:2] == (True, w + 'A' + ''.join(sorted(w))), w
            assert corre_mt(mt7, w + 'B')[1].replace(BL, '') == 'B', w
    pasos = [corre_mt(mt7, '12' * k + 'A')[2] for k in (2, 4, 8)]
    X.append(dict(t='08/08/2024', sub='Examen final · 100 puntos', q=[
        ('1', '10 puntos', p('Un AP recibe cadenas del alfabeto Σ_{e} = {0, 1, *} y apila una z por cada cero y una w por cada uno hasta que llega *. Siendo el estado inicial q_{0}, donde hace todo el apilado, y la cadena de entrada 01011*, represente el segundo y el tercer movimiento.'),
         p('El primero es (q_{0}, 01011*, #) ⊢ (q_{0}, 1011*, #z).', 'Segundo: ' + ok('(q_{0}, 1011*, #z) ⊢ (q_{0}, 011*, #zw)'), 'Tercero: ' + ok('(q_{0}, 011*, #zw) ⊢ (q_{0}, 11*, #zwz)'))),
        ('2', '10 puntos', p('¿Son iguales los lenguajes de R_{1} = ed(e^{*}d + e) y R_{2} = e(dee^{*}d + de^{*}d)? Fundamente. Indique la cadena más corta de cada una.'),
         p('R_{2} = edee^{*}d + ede^{*}d = ede^{*}d (el primer término está incluido en el segundo). R_{1} = ede^{*}d + ede. ' + ok('No son iguales') + ': R_{1} genera ede, que R_{2} no.',
           'Más cortas: R_{1} → edd y ede (largo 3) · R_{2} → edd.')),
        ('3', '10 puntos', p('Explique en símbolos el funcionamiento de la MT como ejecutora de procedimientos.'),
         p(ok('(q_{0}, b̂αb̂, 1) ⊢^{*} (q_{f}, b̂βb̂, k)') + ', con α ∈ Σ_{E}^{*} la entrada y β ∈ Γ^{*} el resultado que queda en la cinta cuando la MT se detiene (procedimiento efectivo). Si el proceso se repite sin fin: (p, b̂αb̂, 1) ⊢^{∞} …')),
        ('4', '10 puntos', p('Dado Σ = {a, b, c, d}, indique la máquina más restrictiva capaz de reconocer cada lenguaje y si debe ser determinista o no: a) L = {δψδaabb / δ, ψ ∈ Σ^{*} y δ = ψ^{-1}} b) L = {α / α = (dc)^{*}c(dc)^{*}(dc)^{*}}'),
         p('a) Con ψ = δ^{-1} queda δδ^{-1}δaabb: tres partes que se comparan entre sí, una pila no alcanza → ' + ok('ALA') + ' (determinista).', 'b) Es una expresión regular → ' + ok('AFD') + '.')),
        ('5', '10 puntos', p('Dada la tabla, dar la expresión de T(n) y E(n) de la MT.') + tab([['cadena β', 'abc', 'abca', 'abcac', 'abcacb'], ['T(n)', 8, 10, 12, 14], ['E(n)', 8, 11, 14, 17]]),
         p('Con n = 3, 4, 5, 6: ' + ok('T(n) = 2n + 2') + ' y ' + ok('E(n) = 3n − 1') + '.')),
        ('6', '24 puntos', p('G = ({0, 1, 2, 3}, {S, A, B, C, D}, S, P), P = {S := 0A11 | 00A1 | 011, A := 00A | A1 | 0D | λ, B := 0A | 01 | 1D | B, C := 10D, D := 1D | D01}. a) Limpiarla, especificando los símbolos eliminados, y definirla formalmente (8 %). b) Expresarla como gramática bien formada, especificando las producciones que se eliminan y las que se agregan (8 %). c) Llevar la bien formada a la forma normal de Greibach (eliminando, si hubiese, la recursividad por izquierda) (8 %).'),
         p('a) Innecesaria: B := B. Superfluos: D (D := 1D | D01 nunca termina) y C (C := 10D); se van A := 0D y B := 1D. Inaccesibles: B, y los terminales 2 y 3.', ok('G\' = ({0, 1}, {S, A}, S, {S := 0A11 | 00A1 | 011, A := 00A | A1 | λ})'),
           'b) Se elimina la no generativa A := λ y se agregan las versiones sin A: S := 011 (ya estaba) y S := 001, A := 00, A := 1. No hay redenominaciones.', ok('G\'\' = ({0, 1}, {S, A}, S, {S := 0A11 | 00A1 | 011 | 001, A := 00A | 00 | A1 | 1})'),
           'c) A := A1 es recursiva por izquierda: A := 00A | 00 | 1 | 00AX | 00X | 1X con X := 1 | 1X. Después, los terminales que no van primero se cambian por Z := 0 y U := 1:',
           ok('S := 0AUU | 0ZAU | 0UU | 0ZU, A := 0ZA | 0Z | 1 | 0ZAX | 0ZX | 1X, X := 1 | 1X, Z := 0, U := 1'), 'Comprobado: las tres generan las mismas palabras (hasta largo 9).')),
        ('7', '26 puntos', p('Diseñar una MT que, dada una cadena sin longitud fija formada por «1» y «2», si termina con «A» la ordene en forma ascendente, y si termina con «B» la borre. La subcadena ordenada se escribe a la derecha de la «A»; si termina con «B», solo se borra la subcadena de «1» y «2», dejando la «B». a) Grafo y definición formal (18p). b) Complejidad temporal y espacial (8p). Ejemplos: 12112A → 12112A11122 · 12112B → b̂b̂b̂b̂b̂B.'),
         p('Idea: s_{0} recorre hasta la letra. Con B, e vuelve borrando. Con A: u_{0} marca cada 1 (X) y u_{1} lo copia al final; cuando no quedan 1, v_{0} hace lo mismo con los 2 (Y); r_{0} restaura las marcas.')
         + mt_html(mt7, ['1', '2', 'A', 'B', 'X', 'Y', BL], ['1', '2', 'A', 'B'], ['1', '2', 'A', 'B', 'X', 'Y', BL])
         + p(f'b) Temporal: por cada uno de los n símbolos va hasta el final y vuelve → ' + ok('O(n^{2})') + f' (con 12…12A de largo 5, 9 y 17 hace {pasos[0]}, {pasos[1]} y {pasos[2]} movimientos). Espacial: con A usa la cadena y la copia, unas 2n celdas → ' + ok('O(n)') + '; con B, n.')),
    ]))

    # ───────────────────────── 25/07/2024 ─────────────────────────
    th = af({'1': {LAM: '28'}, '2': {LAM: '35'}, '3': {'0': '4'}, '4': {LAM: '7'}, '5': {'1': '6'}, '6': {LAM: '7'}, '7': {LAM: '28'}, '8': {}}, '1', '8', '01')
    assert all(acepta_afnd(th, w) for w in palabras('01', 7))
    nd = af({'q': {'d': 'ur'}, 'u': {'d': 'u'}, 'r': {'d': 'r', 'p': 's'}, 's': {'d': 't'}, 't': {'d': 't'}}, 'q', 'ut', 'dp')
    for w in palabras('dp', 8): assert acepta_afnd(nd, w) == bool(re.fullmatch(r'd+(pd+)?', w))
    ndd, tnd = a_afd(nd)
    acepta_lo_mismo(nd, 'S := dA | d, A := dA | d | pB, B := dB | d', 'S', 8)
    mt_mas = mt_de("""
s0: 0/0,D; 1/1,D; b/b,I->s1
s1: 0/0,I->s2; 1/1,I->s2
s2: 0/1,I->s3; 1/0,I; b/1,I->s3
s3: 0/0,I; 1/1,I; b/b,D->qf""", 's0', ['qf'])
    for v in range(0, 300):
        w = bin(v)[2:]
        assert int(corre_mt(mt_mas, w)[1], 2) == v + 2, w
    X.append(dict(t='25/07/2024', sub='Examen final · 100 puntos · hoja de un alumno corregida (41,5)', q=[
        ('1', '10 puntos', p('Algoritmo de Thompson: a) defina qué es; b) dada la expresión L = (0 + 1)^{*}, aplíquelo.'),
         p('a) Construye un AFND-λ a partir de una expresión regular: un autómata chico por cada símbolo y reglas fijas para la unión, la concatenación y la clausura, con un solo estado inicial y uno final.',
           'b) 0 y 1 son dos autómatas de una transición (3 –0→ 4 y 5 –1→ 6); la unión agrega 2 y 7 con transiciones λ; la clausura agrega 1 y 8, la vuelta 7 –λ→ 2 y el salto 1 –λ→ 8 (para la palabra vacía).')
         + fig(grafo_af(th)) + p('Acepta {0, 1}^{*}, como la expresión.') + nota('En la hoja corregida la b) estaba mal: faltaban las transiciones λ de la clausura.')),
        ('2', '10 puntos', p('Complejidad de la máquina de Turing: a) ¿qué estudia la teoría de la computabilidad? b) Nombrar, explicar y dar un ejemplo de cada indicador o parámetro de la complejidad computacional.'),
         p('a) Qué problemas se pueden resolver con un procedimiento efectivo (un algoritmo, una MT) y cuáles no: qué es computable.',
           'b) ' + ok('Complejidad temporal T(n)') + ': movimientos que hace la MT con una entrada de largo n (una MT que recorre la cadena una vez: T(n) = n + 1, lineal). ' + ok('Complejidad espacial E(n)') + ': celdas de cinta que usa (una MT que copia la cadena: E(n) = 2n + 1). Se comparan por su orden: O(1), O(n), O(n^{2}), O(2^{n})…')),
        ('3', '10 puntos', p('Analizadores sintácticos: a) exprese en símbolos cómo se construye un ASA a partir de una GIC; b) ¿qué significa LL(k)? c) Los analizadores sintácticos se caracterizan por ser no deterministas. Explique por qué.'),
         p('a) AP = (Σ_{T}, Σ_{T} ∪ Σ_{N} ∪ {#}, {p, q}, p, {q}, f, #) con ' + ok('f(p, a, z) = (p, za)') + ' para todo a ∈ Σ_{T} y z ∈ Γ (desplazar), ' + ok('f(p, λ, α) = (p, A)') + ' por cada A := α (reducir) y ' + ok('f(p, λ, #S) = (q, #)') + ' (aceptar).',
           'b) Left to right, Leftmost derivation, con k símbolos de preanálisis: analizador descendente predictivo.',
           'c) En el ASD, un no terminal con varias reglas da varias transiciones posibles con el mismo tope; en el ASA, en cada paso puede desplazar o reducir (y a veces reducir de varias formas). Hay más de un movimiento posible: se resuelve con preanálisis.')
         + nota('En la hoja corregida la a) estaba mal.')),
        ('4', '5 puntos', p('En el proceso de minimización de un AF, ¿qué se debe verificar para que finalice el proceso?'),
         p('Que ' + ok('Q/E_{k+1} = Q/E_{k}') + ': una pasada no separa ninguna clase.')),
        ('5', '15 puntos', p('Exprese qué etapas y/o fases del proceso de compilación realizan estas actividades.'),
         tab([['Actividad', 'Etapa o fase'], ['Su salida es apropiada al recurso máquina en el que va a operar y al sistema operativo sobre el que se ejecutará', 'Generación de código (objeto), etapa de síntesis'],
              ['Reúne información sobre las declaraciones y verificación de tipos de variables', 'Análisis semántico'], ['Registra los nombres de los símbolos, es completada en varias fases', 'Tabla de símbolos'],
              ['Se dice que tiene fuerte dependencia del programa fuente', 'Etapa de análisis'], ['Se identifican uno o más lexemas de cada cadena de caracteres', 'Análisis léxico']], 't izq')
         + nota('En la hoja corregida, para la primera, «etapa de síntesis» a secas no alcanzó: es la generación de código.')),
        ('6', '30 puntos', p('Dado el dígrafo de un AFND (q inicial; q –dígito→ u, de aceptación con lazo dígito; q –dígito→ r, con lazo dígito; r –punto→ s; s –dígito→ t, de aceptación con lazo dígito), se pide: a) con sus palabras, qué lenguaje reconoce (3p); b) por qué es no determinista (2p); c) la tabla de la función de transición (5p); d) el AFD equivalente, tabla y grafo (10p); e) una gramática regular que describa el mismo lenguaje (10p). (d = dígito, p = punto)'),
         p('a) ' + ok('Números naturales o números con parte decimal') + ': uno o más dígitos, o dígitos, un punto y dígitos.', 'b) Desde q, con un dígito, puede ir a u o a r.')
         + dos(fig(grafo_af(nd)), tabla_af(nd)) + p('d)') + tnd + dos(tabla_af(ndd, lam=False, det=True), fig(grafo_af(ndd)))
         + p('e) Del AFD: ' + ok('G = ({d, p}, {S, A, B}, S, {S := dA | d, A := dA | d | pB, B := dB | d})') + '.') + nota('En la hoja corregida, d) y e) estaban sin hacer o mal.')),
        ('7', '15 puntos', p('Construya una MT que sume 10 (dos, en binario) a la cadena binaria de cualquier longitud no vacía que reciba como entrada. Ejemplo: 11011 → 11101. (5p) Escriba su definición formal.'),
         p('Idea: ir al final, saltear el último bit (sumar 10 es sumar 1 al penúltimo) y sumar 1 ahí con acarreo: un 1 pasa a 0 y sigue a la izquierda; un 0 o un blanco pasan a 1 y termina.')
         + mt_html(mt_mas, ['0', '1', BL], ['0', '1'], ['0', '1', BL]) + p('Comprobado con todos los números del 0 al 299: 1 → 11, 11011 → 11101.')),
    ]))

    # ───────────────────────── 27/07/2023 ─────────────────────────
    P7 = 'S := xTV | yU | zxW | λ, T := xT | yUV | zyVy | λ, U := yU | W, V := xyV | zW | λ, W := yWx | zUx'
    misma_gramatica(P7, 'S', 'S := xTV | xT | xV | x | λ, T := xT | x | zyVy | zyy, V := xyV | xy', 'S', 8)
    misma_gramatica(P7, 'S', 'S := xTV | xT | xV | x | λ, T := xT | x | zYVY | zYY, V := xYV | xY, Y := y', 'S', 8)
    ap8 = ap_de("""
q0: 0,#/#X->q1
q1: 0,X/XX->q2
q2: 0,X/XX->q1; 1,X/λ->q3
q3: 1,X/λ; 1,#/#->q4
q4: 1,#/#->q5
q5: λ,#/#->q6""", 'q0', ['q6'])
    comprobar_ap(ap8, '01', lambda w: any(w == '0' * (2 * n) + '11' * (n + 1) for n in range(1, 6)), 12)
    ala9 = mt_de("""
q0: ├/├,D->q1
q1: a/*,D->ra; b/*,D->rb; A/A,D; B/B,D; ┤/┤,I->c
ra: a/a,D; b/b,D; A/A,I->pa; B/B,I->pa; ┤/┤,I->pa
rb: a/a,D; b/b,D; A/A,I->pb; B/B,I->pb; ┤/┤,I->pb
pa: a/A,I->la; b/A,I->lb; */A,D->q1
pb: a/B,I->la; b/B,I->lb; */B,D->q1
la: a/a,I; b/b,I; */A,D->q1
lb: a/a,I; b/b,I; */B,D->q1
c: A/a,I; B/b,I; ├/├,N->d
d: ├/├,D->e
e: a/a,D; b/b,D; ┤/┤,P->qf""", 'q0', ['qf'], blanco='_')
    for w in palabras('ab', 8): assert corre_ala(ala9, w)[:2] == (True, w[::-1]), w
    X.append(dict(t='27/07/2023', sub='Examen final · 100 puntos · hoja de un alumno corregida', q=[
        ('1', '8 puntos', p('Siendo el AFD = (Σ_{e} = {0, 1}, Q = {p, q, r, s}, q_{0} = p, A = {p, s}, f), complete escribiendo INI (si es inicial), FIN (si es final), NIN (si no es ni inicial ni final) o XXX (si no es configuración): (r, 001) · (p, λ) · (r, 0) · (s, λ). ¿En este caso el AFD reconoce la palabra vacía λ? SÍ, NO o no se puede saber. Justifique.'),
         tab([['(r, 001)', '(p, λ)', '(r, 0)', '(s, λ)'], ['NIN', 'FIN (y es la inicial si la entrada es λ)', 'NIN', 'FIN']])
         + p('Una configuración inicial es (p, α) con toda la cadena por leer; una final, (q, λ). ¿Reconoce λ? ' + ok('Sí') + ': el estado inicial p es de aceptación, así que (p, λ) es a la vez inicial y de aceptación.')
         + nota('En la hoja corregida, «no, porque es determinista» se marcó mal.')),
        ('2', '8 puntos', p('Complete: una cadena es ambigua cuando… y una gramática es ambigua cuando…'),
         p('Una cadena es ambigua cuando ' + ok('tiene más de un árbol de derivación') + ' (o más de una derivación por izquierda). Una gramática es ambigua cuando ' + ok('genera al menos una cadena ambigua') + '.')
         + nota('«Tiene dos derivaciones desde el axioma» no alcanza: casi toda cadena tiene varias derivaciones; lo que importa son los árboles.')),
        ('3', '10 puntos', p('Describa en símbolos la aceptación de lenguajes solo por vaciado de pila de un AP. Indique un ejemplo de un lenguaje que solo pueda ser reconocido por un AP y no por un AF.'),
         p(ok('L = {α ∈ Σ_{E}^{*} / (q_{0}, α, #) ⊢^{*} (q, λ, #), q ∈ Q}') + ' (no importa si q es de aceptación). Ejemplo: {0^{n}1^{n} / n ≥ 1}: hay que contar los 0, y un AF no tiene memoria para eso.')),
        ('4', '10 puntos', p('Si en la minimización de un AFD los estados A y B resultan equivalentes de longitud n > 0, entonces: ¿A y B son equivalentes de longitud n − 1? ¿Y de longitud n + 1? Si B no es de aceptación y A es el inicial, ¿λ es aceptada? (SÍ / NO / no se puede saber)'),
         ul('¿Equivalentes de longitud n − 1? ' + ok('SÍ') + ': la equivalencia de longitud n incluye a todas las palabras más cortas.', '¿De longitud n + 1? ' + ok('No se puede saber') + ': una palabra más larga los puede separar.',
            '¿λ es aceptada? ' + ok('NO') + ': como son equivalentes de longitud 0, A y B son los dos de aceptación o los dos no; B no lo es, así que A (el inicial) tampoco, y λ no se acepta.')),
        ('5', '6 puntos', p('Dé las medidas de complejidad estudiadas. ¿Cuál podría ser útil y cuál no para determinar la complejidad de un problema resuelto con un ALA? Explique la medida y justifique.'),
         p('Temporal T(n), espacial E(n) y estructural de Shannon (|Q| · |Γ|). Con un ALA ' + ok('sirven la temporal y la estructural') + '; la ' + ok('espacial no aporta') + ': el ALA no puede salirse de ├α┤, así que siempre usa n + 2 celdas.')),
        ('6', '8 puntos', p('En una gramática con atributos: a) ¿qué es un atributo? b) ¿Cómo se clasifican según la forma de calcular sus valores? c) ¿Y según cuándo se determinan?'),
         p('a) Una propiedad asociada a un símbolo de la gramática (terminal o no terminal), como su valor, su tipo o su dirección, que se calcula con las reglas semánticas de las producciones.', 'b) ' + ok('Sintetizados y heredados') + '. c) ' + ok('Estáticos') + ' (al compilar) y ' + ok('dinámicos') + ' (al ejecutar).')
         + nota('El docente pidió ser más específico que «está relacionado con Σ_{T} y Σ_{N}».')),
        ('7', '20 puntos', p('G = ({x, y, z}, {S, T, U, V, W}, S, P), P = {S := xTV | yU | zxW | λ, T := xT | yUV | zyVy | λ, U := yU | W, V := xyV | zW | λ, W := yWx | zUx}. a) Obtener la gramática bien formada equivalente (10). b) Definirla formalmente (2,5). c) Obtener la equivalente en forma normal de Greibach (5). d) Definirla formalmente (2,5).'),
         p('a) Limpieza: U y W son superfluos (U := yU | W y W := yWx | zUx se llaman entre sí y ninguno termina); se van S := yU, S := zxW, T := yUV y V := zW. No hay inaccesibles ni redenominaciones.',
           'Reglas λ: S := λ se queda (S es el axioma y no aparece a la derecha). T := λ y V := λ se eliminan agregando las versiones sin T o sin V: S := xT | xV | x, T := x, T := zyy, V := xy.',
           'b) ' + ok('G\' = ({x, y, z}, {S, T, V}, S, {S := xTV | xT | xV | x | λ, T := xT | x | zyVy | zyy, V := xyV | xy})'),
           'c) No hay recursividad por izquierda y todas empiezan con terminal; solo hay que cambiar las y que no van primero por Y := y.',
           'd) ' + ok('G\'\' = ({x, y, z}, {S, T, V, Y}, S, {S := xTV | xT | xV | x | λ, T := xT | x | zYVY | zYY, V := xYV | xY, Y := y})'), 'Comprobado: las tres generan lo mismo (hasta largo 8).')),
        ('8', '15 puntos', p('Dado L = {0^{2n} (11)^{n+1} / n ≥ 1}: a) obtener las 3 cadenas de menor longitud (2,5); b) construir un autómata con pila que acepte las cadenas del lenguaje (10); c) definirlo formalmente (2,5).'),
         p('a) n = 1: ' + ok('001111') + ' · n = 2: ' + ok('0000111111') + ' · n = 3: ' + ok('00000011111111') + '.',
           'b) Apila una X por cada 0, controlando que sean pares (q_{1}/q_{2}). Cada 1 desapila una X: los 2n primeros 1 vacían la pila y tienen que sobrar exactamente dos más (q_{3} → q_{4} → q_{5}).')
         + fig(grafo_ap(ap8, estados_ap(ap8))) + def_ap(ap8, estados_ap(ap8), ['0', '1'], ['X', '#']) + tabla_operativa(acepta_ap(ap8, '001111'))),
        ('9', '15 puntos', p('Diseñar y definir formalmente un ALA que, dada una cadena sobre Σ = {a, b}, invierta la cadena. Ejemplos: ├ab┤ → ├ba┤ · ├baaba┤ → ├abaab┤.'),
         p('Idea: el ALA no tiene cinta extra, así que intercambia los extremos. q_{1} busca el primer símbolo sin procesar, lo cambia por * y lo «lleva» en el estado (r_{a} o r_{b}) hasta el último sin procesar; ahí escribe el que lleva (en mayúscula, ya procesado) y vuelve con el que levantó (l_{a}/l_{b}) hasta el *. Al terminar, c pasa las mayúsculas a minúsculas y e lleva el cabezal hasta ┤.')
         + mt_html(ala9, ['├', 'a', 'b', 'A', 'B', '*', '┤'], ['a', 'b'], ['a', 'b', 'A', 'B', '*', '├', '┤'], ala=True)
         + p('Comprobado con todas las cadenas de hasta 8 símbolos.')),
    ]))

    # ───────────────────────── Sin fecha (A) ─────────────────────────
    P8 = 'T := Qb | Sa, Q := Qb | bR | S, R := a | b | λ, S := a | bF, E := a | E, F := aF'
    misma_gramatica(P8, 'T', 'T := Qb | Sa, Q := Qb | bR | S, R := a | b | λ, S := a', 'T', 8)
    misma_gramatica(P8, 'T', 'T := Qb | Sa, Q := Qb | bR | b | a, R := a | b, S := a', 'T', 8)
    misma_gramatica(P8, 'T', 'T := Qb | Sa, Q := bR | b | a | bRX | bX | aX, X := b | bX, R := a | b, S := a', 'T', 8)
    misma_gramatica(P8, 'T', 'T := bRZ | bZ | aZ | bRXZ | bXZ | aXZ | aU, R := a | b, X := b | bX, Z := b, U := a', 'T', 8)
    mt9 = mt_de("""
s0: 1/1,D; 2/2,D; 3/3,D; 4/4,D; b/*,I->s1
s1: 1/1,I; 2/2,I; 3/3,I; 4/4,I; b/b,D->u0
u0: 2/X,D->u1; 1/1,D; 3/3,D; 4/4,D; X/X,D; */*,I->w0
u1: 1/1,D; 2/2,D; 3/3,D; 4/4,D; X/X,D; */*,D; b/2,I->u2
u2: 1/1,I; 2/2,I; 3/3,I; 4/4,I; */*,I; X/X,D->u0
w0: 1/1,I; 3/3,I; 4/4,I; X/X,I; b/b,D->v0
v0: 4/Y,D->v1; 1/1,D; 3/3,D; X/X,D; Y/Y,D; */*,I->r0
v1: 1/1,D; 2/2,D; 3/3,D; 4/4,D; X/X,D; Y/Y,D; */*,D; b/4,I->v2
v2: 1/1,I; 2/2,I; 3/3,I; 4/4,I; */*,I; X/X,I; Y/Y,D->v0
r0: X/2,I; Y/4,I; 1/1,I; 3/3,I; b/b,D->qf""", 's0', ['qf'])
    for w in palabras('1234', 5):
        assert corre_mt(mt9, w)[:2] == (True, w + '*' + ''.join(sorted(c for c in w if c in '24'))), w
    X.append(dict(t='Final (sin fecha) · A', sub='Examen final · la foto no muestra la cabecera (empieza en la consigna 1)', q=[
        ('1', '6 puntos', p('Minimización de un AF: ¿cuál es el propósito de minimizar? ¿Cuándo decimos que un AF es conexo?'),
         p('Obtener el AFD equivalente con menos estados. Es conexo cuando todos sus estados son accesibles desde el inicial.')),
        ('2', '8 puntos', p('Exprese qué tareas realiza un analizador sintáctico (en la etapa de análisis sintáctico del compilador).'),
         p('Recibe los tokens del léxico y ' + ok('verifica que su secuencia respete la gramática') + ' del lenguaje; arma el árbol de análisis sintáctico (la derivación), informa los errores de sintaxis e intenta seguir, y le pasa la estructura al análisis semántico.')),
        ('3', '10 puntos', p('Una de las características de los analizadores sintácticos descendentes es ser no deterministas. Explique por qué y dé un ejemplo.'),
         p('Cuando en el tope hay un no terminal con varias producciones, hay varias transiciones λ posibles (una por regla) y no sabe cuál conviene. Ejemplo: A := aB | b da λ, A/Ba y λ, A/b; la correcta depende del próximo símbolo de la entrada, y se elige con preanálisis (LL(1)).')),
        ('4', '10 puntos', p('Exprese en símbolos el movimiento generalizado desde la configuración inicial a la de aceptación de una MT, indicando qué significa cada símbolo.'),
         p(ok('(q_{0}, b̂αb̂, 1) ⊢^{*} (q_{f}, b̂βb̂, k), q_{f} ∈ A') + ' (ver el final del 19/12/2024).') + nota('En la hoja, poner solo (q_{0}, b̂αb̂, b̂c) no sumó.')),
        ('5', '6 puntos', p('Enumere las características de una máquina abstracta.'),
         ul('Lee símbolos de una cinta de entrada dividida en celdas, con un cabezal.', 'Tiene un conjunto finito de estados, uno inicial y (si reconoce) estados de aceptación.', 'La rige una función de transición: según el estado y lo que lee, pasa a otro estado (y, según la máquina, escribe, apila o mueve el cabezal).',
            'El tiempo es discreto: un movimiento por intervalo.', 'Puede tener memoria auxiliar (pila, cinta) y salida (las traductoras).')),
        ('6', '10 puntos', p('Semántica de lenguajes: a) explique qué entiende por atributos sintetizados en las gramáticas con atributos y dé un ejemplo (5p); b) ¿qué tipo de analizador sintáctico debe construir para evaluar atributos sintetizados? (5p)'),
         p('a) El atributo del lado izquierdo de una regla se calcula con los atributos de los símbolos del lado derecho (los hijos en el árbol): se evalúa de abajo hacia arriba. Ejemplo: E := E_{1} + T con E.val = E_{1}.val + T.val.', 'b) Un ' + ok('analizador ascendente (ASA)') + ', que arma el árbol desde las hojas hacia la raíz.')),
        ('7', '6 puntos', p('a) ¿Qué es el algoritmo de Thompson? b) ¿Para qué se utiliza? c) ¿Qué características tiene la máquina abstracta que se obtiene? d) ¿Puede el compilador usarla en forma directa o es necesario trabajar sobre ella?'),
         p('a) Un método para construir un autómata a partir de una expresión regular. b) Para pasar de las ER de los tokens al analizador léxico.',
           'c) Es un ' + ok('AFND-λ') + ' con un solo estado inicial y uno solo final (sin transiciones que salgan), muchas transiciones λ y a lo sumo dos transiciones salientes por estado.', 'd) Hay que pasarlo a AFD y minimizarlo antes de usarlo.')),
        ('8', '25 puntos', p('G = ({a, b, c}, {T, Q, R, S, E, F}, T, P), P = {T := Qb | Sa, Q := Qb | bR | S, R := a | b | λ, S := a | bF, E := a | E, F := aF}. a) Gramática limpia equivalente G\' y su definición formal (5p). b) Desde la anterior, una bien formada equivalente G\'\' y su definición (5p). c) Eliminarle las reglas recursivas por izquierda (5p). d) Llevarla a la forma normal de Greibach (10p).'),
         p('a) Innecesaria: E := E. Superfluo: F (F := aF nunca termina) → se va S := bF. Inaccesible: E, y el terminal c.', ok('G\' = ({a, b}, {T, Q, R, S}, T, {T := Qb | Sa, Q := Qb | bR | S, R := a | b | λ, S := a})'),
           'b) No generativa R := λ → Q := bR | b. Redenominación Q := S → Q := a.', ok('G\'\' = ({a, b}, {T, Q, R, S}, T, {T := Qb | Sa, Q := Qb | bR | b | a, R := a | b, S := a})'),
           'c) Q := Qb es recursiva por izquierda: ' + ok('Q := bR | b | a | bRX | bX | aX, X := b | bX'),
           'd) En T se reemplaza Q por sus alternativas y S por a; las b y a que no van primero pasan a Z := b y U := a (Q y S quedan inaccesibles):', ok('T := bRZ | bZ | aZ | bRXZ | bXZ | aXZ | aU, R := a | b, X := b | bX, Z := b, U := a'),
           'Comprobado: todas generan las mismas palabras (hasta largo 8).')),
        ('9', '25 puntos', p('Dado Σ_{E} = {1, 2, 3, 4}, diseñar una MT que, al leer una cadena, grabe a su derecha un asterisco y a continuación copie todos los símbolos pares que contenga, en orden creciente. Dar su definición formal. Ejemplo: 31242 → 31242*224.'),
         p('Idea: graba * al final. Después, de izquierda a derecha, marca cada 2 (X) y lo copia al final; cuando no quedan 2, hace lo mismo con los 4 (Y). Al terminar restaura las marcas.')
         + mt_html(mt9, ['1', '2', '3', '4', '*', 'X', 'Y', BL], ['1', '2', '3', '4'], ['1', '2', '3', '4', '*', 'X', 'Y', BL])
         + p('Comprobado con todas las cadenas de hasta 5 símbolos.')),
    ]))

    # ───────────────────────── Sin fecha (B) ─────────────────────────
    misma_gramatica('S := A1 | 0B, A := 1A | A0 | 0, B := B1 | 0', 'S', 'S := A1 | 0B, A := 1A | 0 | 1AX | 0X, X := 0 | 0X, B := 0 | 0Y, Y := 1 | 1Y', 'S', 8)
    ala7 = mt_de("""
q0: ├/├,D->q1
q1: 0/0,D->q2; 1/N,D->q4
q2: 1/1,D->q3; 0/O,I->q5
q3: 0/1,D; 1/0,D; ┤/┤,P->qf
q4: 0/O,D->q6; 1/O,D->q6
q5: 0/N,D->q6
q6: 0/0,D; 1/1,D; O/O,D; ┤/┤,P->qf""", 'q0', ['qf'])
    for t in itertools.product('01', repeat=8):
        w = ''.join(t)
        assert corre_ala(ala7, w)[:2] == (True, '01' + w[2:].translate(str.maketrans('01', '10')) if w.startswith('01') else 'NO' + w[2:]), w
    X.append(dict(t='Final (sin fecha) · B', sub='Examen final teórico-práctico · la foto está torcida y no se ve la fecha', q=[
        ('1', '9 puntos', p('Estructura conceptual del compilador: para la etapa de análisis, complete por fase la máquina abstracta relacionada y los errores que aparecen en cada una (puede usar ejemplos de shell script, SOP o algoritmos).'),
         tab([['Fase', 'Máquina abstracta', 'Errores'], ['1: Análisis léxico', 'Autómata finito (AFD)', 'Símbolos que no son del alfabeto, identificadores o números mal formados (3x, 1.2.3)'],
              ['2: Análisis sintáctico', 'Autómata con pila', 'Estructura incorrecta: falta un ;, paréntesis o llaves desbalanceados, un if sin condición'],
              ['3: Análisis semántico', 'Gramática con atributos, evaluada sobre el analizador sintáctico (AP)', 'Identificador sin declarar, tipos incompatibles, cantidad de parámetros equivocada']], 't izq')
         + nota('En la hoja corregida, poner «analizador lexicográfico» o «analizador sintáctico» como máquina se marcó mal: pedían el autómata.')),
        ('2', '9 puntos', p('Explique la jerarquía de lenguajes de Chomsky: indique tipo, nombre y formato de las reglas de producción.'), CHOMSKY + p('Es inclusiva: tipo 3 ⊂ tipo 2 ⊂ tipo 1 ⊂ tipo 0.')),
        ('3', '12 puntos', p('Complete la tabla para AFND-λ, APD y MT: lenguaje aceptado (tipo y nombre, 3p), definición formal (3p) y función de transición (6p).'),
         tab([['Máquina', 'Lenguaje', 'Definición formal', 'Función de transición'], ['AFND-λ', 'Tipo 3, regulares', '(Σ_{E}, Q, q_{0}, A, f)', 'f: Q × (Σ_{E} ∪ {λ}) → P(Q)'],
              ['APD', 'Tipo 2, independientes del contexto (los deterministas)', '(Σ_{E}, Γ, Q, q_{0}, A, f, #)', 'f: Q × (Σ_{E} ∪ {λ}) × Γ → Q × Γ^{*}'],
              ['MT', 'Tipo 0, estructurados por frases', '(Σ_{E}, Γ, Q, q_{0}, A, f, b̂)', 'f: Q × Γ → Q × Γ × {I, D, N, P}']], 't izq')),
        ('4', '10 puntos', p('a) Explique qué son las expresiones regulares. b) Indique 2 de las operaciones que intervienen en su definición.'),
         p('a) Son expresiones que describen ' + ok('lenguajes regulares') + ' a partir de los símbolos del alfabeto, λ y ∅, combinados con operaciones; cada una tiene un AF equivalente.', 'b) ' + ok('Unión (+), concatenación (·)') + ' y clausura de Kleene (*).')),
        ('5', '20 puntos', p('Dada G = ({1, 0}, {S, A, B}, S, P), P = {S := A1 | 0B, A := 1A | A0 | 0, B := B1 | 0}: a) indique en símbolos cómo eliminar la recursividad por izquierda y resuelva el ejercicio generando la gramática sin reglas recursivas (15p); b) explique por qué es necesario eliminarla, es decir, qué problema genera su presencia (5p).'),
         p('a) A := Aα_{1} | … | β_{1} | … se reemplaza por A := β_{1} | … | β_{1}X | … y X := α_{1} | … | α_{1}X | ….',
           'A := A0 | 1A | 0 → A := 1A | 0 | 1AX | 0X, X := 0 | 0X. B := B1 | 0 → B := 0 | 0Y, Y := 1 | 1Y.', ok('P\' = {S := A1 | 0B, A := 1A | 0 | 1AX | 0X, X := 0 | 0X, B := 0 | 0Y, Y := 1 | 1Y}'),
           'b) Un analizador descendente, con A := A0, expande A otra vez sin leer nada y entra en un ' + ok('lazo infinito') + '. Además la forma normal de Greibach no la admite.')),
        ('6', '10 puntos', p('Semántica de los lenguajes: escriba la definición formal de una gramática con atributos e indique el significado de cada una de sus partes.'),
         p(ok('GA = (Σ_{T}, Σ_{N}, S, P, A, R, C)') + ': terminales, no terminales, axioma, producciones, atributos asociados a los símbolos, reglas (acciones) semánticas asociadas a las producciones y condiciones que deben cumplir los atributos.')),
        ('7', '30 puntos', p('Diseñe un ALA que, dado un byte en su cinta: a) verifique si comienza con la subcadena 01, en cuyo caso deberá negar los símbolos restantes siguientes a la subcadena 01; b) si no inicia con 01, deberá reemplazar la subcadena de inicio de longitud 2 por N y O. Ejemplos: ├01001100┤ → ├01110011┤ · ├00110011┤ → ├NO110011┤. Se pide: a) construir el ALA a través de su digrafo (15p); b) definirlo formalmente (6p); c) expresar en símbolos la descripción instantánea del ALA, indicando qué significa cada componente (5p); d) ¿podría construirse con una MT? (3p); e) ¿podría construirse con un AP? (3p).'),
         p('Idea: si empieza con 1, escribe N y después O. Si empieza con 0 y sigue 1, niega el resto (q_{3}). Si empieza con 00, escribe O sobre el segundo y vuelve a poner N en el primero.')
         + mt_html(ala7, ['├', '0', '1', 'N', 'O', '┤'], ['0', '1'], ['0', '1', 'N', 'O', '├', '┤'], ala=True)
         + p('c) ' + ok('K_{t} = (q_{t}, ├α_{t}┤, n)') + ': estado actual, contenido de la cinta entre los marcadores (largo constante) y posición del cabezal, 0 ≤ n ≤ |α_{t}| + 1.',
             'd) ' + ok('Sí') + ': la MT puede hacer todo lo que hace un ALA. e) ' + ok('No') + ': el AP no escribe en la cinta de entrada (solo la lee y usa la pila), así que no puede transformar la cadena.')),
    ]))
    return X


F = lambda s: 'Final · ' + s
QUIZ = [
    quiz('una', '¿Qué debe suceder para que un autómata con pila acepte una cadena por estado final y pila vacía?', [['(q_{0}, α, #) ⊢^{*} (q_{f}, λ, #) con q_{f} ∈ A', True], ['(q_{0}, α, #) ⊢^{*} (q_{f}, α, #) con q_{f} ∈ A', False], ['(q_{0}, α, #) ⊢^{*} (q_{f}, λ, δ) con δ ∈ Γ^{*}', False], ['(q_{0}, λ, #) ⊢^{*} (q_{f}, α, #)', False]],
         'Tiene que leer toda la cadena (λ), quedar en un estado de aceptación y con solo # en la pila.', F('19/12/2024')),
    quiz('una', '¿Qué máquina abstracta se obtiene al aplicar el algoritmo de Thompson a una expresión regular?', [['Un AFND-λ', True], ['Un AFD mínimo', False], ['Un autómata con pila', False], ['Una gramática regular', False]],
         'Después hay que pasarlo a AFD y minimizarlo para usarlo en el analizador léxico.', F('19/12/2024')),
    quiz('vf', 'El compilador puede usar en forma directa el autómata que da el algoritmo de Thompson.', [['Verdadero', False], ['Falso', True]],
         'Es un AFND-λ: hay que pasarlo a AFD (subconjuntos) y minimizarlo.', F('19/12/2024')),
    quiz('una', '¿Qué fase de la compilación «lee los caracteres del código fuente y los agrupa en tokens»?', [['Análisis léxico', True], ['Análisis sintáctico', False], ['Análisis semántico', False], ['Tabla de símbolos', False]],
         'El analizador léxico, que se implementa con autómatas finitos.', F('19/12/2024')),
    quiz('una', '¿Qué fase de la compilación «mejora el código intermedio para que se ejecute más rápido u ocupe menos espacio»?', [['Optimización de código', True], ['Generación de código intermedio', False], ['Análisis semántico', False], ['Generación de código objeto', False]],
         'La optimización trabaja sobre el código intermedio, en la etapa de síntesis.', F('19/12/2024')),
    quiz('una', '¿De qué tipo es una gramática con P = {S := 1D1 | 1B0, 1B0 := 100 | 110, 1D1 := 1111 | 101}?', [['Tipo 1, dependiente del contexto', True], ['Tipo 0, sin restricciones', False], ['Tipo 2, independiente del contexto', False], ['Tipo 3, regular', False]],
         '1B0 := 100 cambia B por 0 manteniendo el contexto 1…0, y ninguna regla acorta la cadena.', F('19/12/2024')),
    quiz('una', '¿De qué tipo es una gramática con P = {S := 0A, 0A := 1 | 002B, 2B := 21 | 2 | λ}?', [['Tipo 0, sin restricciones', True], ['Tipo 1, dependiente del contexto', False], ['Tipo 2', False], ['Tipo 3', False]],
         '0A := 1 y 2B := λ acortan la cadena: solo lo permite el tipo 0.', F('19/12/2024')),
    quiz('una', 'Un AP apila z por cada 0 y w por cada 1. Con 01011* y q_{0} haciendo todo el apilado, ¿cuál es el tercer movimiento?', [['(q_{0}, 011*, #zw) ⊢ (q_{0}, 11*, #zwz)', True], ['(q_{0}, 1011*, #z) ⊢ (q_{0}, 011*, #zw)', False], ['(q_{0}, 01011*, #) ⊢ (q_{0}, 1011*, #z)', False], ['(q_{0}, 11*, #zwz) ⊢ (q_{0}, 1*, #zwzw)', False]],
         'El primero lee el 0, el segundo el 1 y el tercero el otro 0.', F('08/08/2024')),
    quiz('una', '¿Son iguales los lenguajes de R_{1} = ed(e^{*}d + e) y R_{2} = e(dee^{*}d + de^{*}d)?', [['No: R_{1} genera ede y R_{2} no', True], ['Sí: las dos son ede^{*}d', False], ['No: R_{2} genera edd y R_{1} no', False], ['Sí, porque las dos empiezan con ed', False]],
         'R_{2} = ede^{*}d y R_{1} = ede^{*}d + ede. Las más cortas: edd y ede (R_{1}) y edd (R_{2}).', F('08/08/2024')),
    quiz('una', 'Una MT tiene T(n) = 8, 10, 12, 14 y E(n) = 8, 11, 14, 17 para cadenas de largo 3, 4, 5 y 6. Entonces…', [['T(n) = 2n + 2 y E(n) = 3n − 1', True], ['T(n) = 2n + 2 y E(n) = 3n', False], ['T(n) = 2n y E(n) = 3n − 1', False], ['T(n) = n + 5 y E(n) = 3n − 1', False]],
         'T sube de a 2 (8 con n = 3) y E de a 3 (8 con n = 3).', F('08/08/2024')),
    quiz('una', '¿Qué debe verificarse para que termine la minimización de un autómata finito?', [['Q/E_{k+1} = Q/E_{k}', True], ['Que queden dos clases', False], ['Que Q/E_{0} tenga un solo estado', False], ['Que todos los estados sean de aceptación', False]],
         'Cuando una pasada no separa ninguna clase, se termina.', F('25/07/2024')),
    quiz('una', '¿Qué etapa o fase «tiene su salida apropiada al recurso máquina y al sistema operativo» donde se va a ejecutar?', [['Generación de código objeto', True], ['Análisis semántico', False], ['Optimización de código intermedio', False], ['Análisis léxico', False]],
         'Es la generación de código, en la etapa de síntesis. «Etapa de síntesis» a secas no alcanzó en la corrección.', F('25/07/2024')),
    quiz('una', 'Se dice que tiene fuerte dependencia del programa fuente:', [['La etapa de análisis', True], ['La etapa de síntesis', False], ['La optimización', False], ['El enlazador', False]],
         'El análisis depende del lenguaje fuente; la síntesis, de la máquina destino.', F('25/07/2024')),
    quiz('varias', 'En el AFND con q –dígito→ u (u acepta, lazo dígito), q –dígito→ r (lazo dígito), r –punto→ s y s –dígito→ t (t acepta, lazo dígito), ¿qué es cierto?',
         [['Reconoce números naturales y números con parte decimal', True], ['Es no determinista porque desde q, con un dígito, va a u y a r', True], ['El AFD equivalente tiene un estado {r, u} de aceptación', True], ['Acepta «1.»', False]],
         'L = d^{+}(pd^{+})^{?}. Para «1.» faltan dígitos después del punto.', F('25/07/2024')),
    quiz('una', 'En un AFD con q_{0} = p y A = {p, s}, ¿se reconoce la palabra vacía λ?', [['Sí, porque el estado inicial es de aceptación', True], ['No, porque es determinista', False], ['No se puede saber', False], ['Solo si hay transiciones λ', False]],
         '(p, λ) es a la vez la configuración inicial y una de aceptación.', F('27/07/2023')),
    quiz('una', 'Una gramática es ambigua cuando…', [['Genera al menos una cadena con más de un árbol de derivación', True], ['Tiene dos derivaciones posibles desde el axioma', False], ['Tiene recursividad por izquierda', False], ['Tiene reglas λ', False]],
         'Casi toda cadena tiene varias derivaciones; lo que la hace ambigua son los árboles distintos (o las derivaciones por izquierda distintas).', F('27/07/2023')),
    quiz('varias', 'En la minimización de un AFD, A y B son equivalentes de longitud n > 0. Entonces:', [['A y B son equivalentes de longitud n − 1', True], ['Si B no es de aceptación y A es el inicial, λ no se acepta', True], ['A y B son equivalentes de longitud n + 1', False], ['A es de aceptación y B no', False]],
         'La equivalencia de longitud n incluye a todas las palabras más cortas (incluida λ). De la n + 1 no se puede saber.', F('27/07/2023')),
    quiz('una', 'Para medir un problema resuelto con un ALA, ¿qué medida de complejidad no aporta?', [['La espacial: el ALA siempre usa n + 2 celdas', True], ['La temporal', False], ['La estructural de Shannon', False], ['Ninguna aporta', False]],
         'El ALA no puede salirse de ├α┤: su espacio es siempre el de la entrada.', F('27/07/2023')),
    quiz('una', '¿Qué analizador sintáctico se construye para evaluar atributos sintetizados?', [['Un ascendente (ASA)', True], ['Un descendente (ASD)', False], ['Un autómata finito', False], ['Una MT universal', False]],
         'Los sintetizados se calculan con los hijos, de abajo hacia arriba, como arma el árbol un ASA.', F('sin fecha')),
    quiz('vf', 'Un ALA que transforma un byte (niega bits o los reemplaza) podría construirse con un autómata con pila.', [['Verdadero', False], ['Falso', True]],
         'El AP no escribe en la cinta de entrada: no puede transformar la cadena. Una MT sí podría.', F('sin fecha')),
    quiz('una', '¿Qué función de transición tiene una máquina de Turing?', [['f: Q × Γ → Q × Γ × {I, D, N, P}', True], ['f: Q × (Σ_{E} ∪ {λ}) → P(Q)', False], ['f: Q × (Σ_{E} ∪ {λ}) × Γ → Q × Γ^{*}', False], ['f: Q × Σ_{E} → Q', False]],
         'La segunda es del AFND-λ y la tercera del APD.', F('sin fecha')),
]
