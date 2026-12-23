# Sintaxis y Semántica · 1º parcial: los parciales de las fotos, pasados en limpio y resueltos (ver ssl_parciales.py).
import re
from ssl_maquinas import acepta_afnd, palabras, genera, reglas, LAM
from ssl_parciales_base import (m, tab, ul, ol, ok, p, nota, fig, dos, af, afd_de, tabla_af, grafo_af, a_afd, tabla_T, minimo,
                                def_af, arbol, quiz)


def igual_a_er(a, er, n=8):
    """Comprueba que el autómata acepte exactamente las palabras (hasta largo n) de la expresión regular (sintaxis de Python)."""
    for w in palabras(a['S'], n):
        if acepta_afnd(a, w) != bool(re.fullmatch(er, w)): raise SystemExit(f'El autómata no coincide con {er} en «{w}»')


def misma_gramatica(g1, s1, g2, s2, n=7):
    a, b = genera(reglas(g1), s1, n), genera(reglas(g2), s2, n)
    if a != b: raise SystemExit(f'Las gramáticas no generan lo mismo: {sorted(a ^ b)[:5]}')
    return sorted(a, key=lambda w: (len(w), w))


def acepta_lo_mismo(a, gram, s, n=7):
    g = genera(reglas(gram), s, n)
    if g != {w for w in palabras(a['S'], n) if acepta_afnd(a, w)}: raise SystemExit('El AF no acepta lo que genera la gramática')


def subconj_completo(a, rank='LR'):
    afd, t = a_afd(a)
    return afd, tabla_T(a) + p('Se arranca con T*(estado inicial) y, para cada conjunto y cada símbolo, se juntan los destinos y se les aplica T*:') + t + \
        p('Es de aceptación todo conjunto que contiene un estado de aceptación.') + dos(tabla_af(afd, lam=False, det=True), fig(grafo_af(afd, rank)))


def examenes():
    X = []

    # ───────────────────────── 08/10/2024 · Tema A ─────────────────────────
    ej = afd_de({'p': 'q', 'q': 'r', 'r': 'r'}, 'p', 'qr', 'a')
    h_ej, _ = minimo(ej)
    a6 = afd_de({'q0': ['q1', '-', '-'], 'q1': ['-', 'q2', 'q3'], 'q2': ['q1', '-', '-'], 'q3': ['-', '-', 'q4'], 'q4': ['-', '-', '-']}, 'q0', ['q4'], 'abc')
    igual_a_er(a6, r'a(ba)*cc')
    n1 = af({'A': {'0': 'AB'}, 'B': {'1': 'AD', LAM: 'BD'}, 'D': {'0': 'B', '1': 'A'}}, 'A', 'D', '01')
    n2 = af({'P': {'a': 'PQ', 'b': 'Q'}, 'Q': {'b': 'PQ'}}, 'P', 'Q', 'ab')
    for w in ('ab',): assert acepta_afnd(n2, w)
    for r1, r2 in [(r'ba(b*a|b)a', r'b(ab|ab*a)*a'), (r'yx(y*x|y)x', r'y(xy|xy*x)*x')]:
        S = 'ab' if r1.startswith('b') else 'xy'
        c1 = [w for w in palabras(S, 6) if re.fullmatch(r1, w)]; c2 = [w for w in palabras(S, 6) if re.fullmatch(r2, w)]
        assert c1[:2] == (['baaa', 'baba'] if S == 'ab' else ['yxxx', 'yxyx']) and c2[0] == ('ba' if S == 'ab' else 'yx')
    misma_gramatica('A := 0B | 2F | A, B := 12D | 0 | F | E, C := 0 | λ | C, D := D2 | 20, E := 1 | 2 | 0C, F := 1F | 2F, G := 2 | 11', 'A',
                    'A := 0B, B := 12D | 0 | E, C := 0 | λ, D := D2 | 20, E := 1 | 2 | 0C', 'A')
    X.append(dict(t='08/10/2024 · Tema A', sub='Primera evaluación parcial · teórico-práctico · 100 puntos', q=[
        ('1', '10 puntos', p('Dado un AFND con |Q| = 3, en el proceso de minimización, ¿puede ocurrir que Q/E_{0} = Q/E_{1}? Si indica NO, fundamente su respuesta; si es SÍ, dé un ejemplo de un AFND.'),
         p(ok('Sí.') + ' Q/E_{0} separa los de aceptación de los que no: {A, Q − A}. Si todos los estados de cada grupo van, con cada símbolo, al mismo grupo, la primera pasada no separa nada y Q/E_{1} = Q/E_{0}: se termina ahí. Ejemplo (es determinista, que es un caso particular de AFND; para minimizar un AFND primero se lo pasa a AFD):')
         + dos(tabla_af(ej, det=True), fig(grafo_af(ej))) + h_ej + p('El mínimo tiene 2 estados: [p] y [qr].')),
        ('2', '12 puntos', p('Un AFND recibe cadenas del alfabeto Σ_{e} = {x, y, z, w}. Represente la transición y el movimiento de acuerdo con la siguiente situación: el autómata se encuentra en el estado N, con la cadena yzx en la cinta y el cabezal en la posición 2, pasa a los estados Q y M, y lee el símbolo correspondiente. Transición: ____ Movimiento/s: ____'),
         p('Con el cabezal en la posición 2 se lee la z (la y ya se leyó y falta zx).', 'Transición: ' + ok('f(N, z) = {Q, M}'), 'Movimientos: ' + ok('(N, zx) ⊢ (Q, x)') + ' y ' + ok('(N, zx) ⊢ (M, x)') + ' (dos, porque es no determinista).')),
        ('3', '10 puntos', p('Exprese con símbolos el formato de las producciones de una gramática en forma normal de Greibach.'),
         p(ok('A := aα') + ', con A ∈ Σ_{N}, a ∈ Σ_{T} y α ∈ Σ_{N}^{*} (un terminal seguido solo de no terminales).', 'Además se permite S := λ si S es el axioma. La gramática tiene que estar limpia, bien formada y sin recursividad por izquierda antes de pasarla.')),
        ('4', '14 puntos', p('¿Son iguales los lenguajes que denotan las expresiones regulares R_{1} = ba(b^{*}a + b)a y R_{2} = b(ab + ab^{*}a)^{*}a? Fundamente su respuesta. Además, indique la cadena más corta que puede generarse con cada expresión.'),
         p(ok('No son iguales.') + ' R_{2}, con la estrella repetida 0 veces, genera ba. R_{1} no puede: empieza con ba, sigue con b^{*}a o con b y termina con a, así que toda cadena suya tiene 4 símbolos o más.',
           'Más cortas: R_{1} → baaa y baba (largo 4) · R_{2} → ba (largo 2).')),
        ('5', '20 puntos', p('Tema: Gramática.') + ol('¿A qué tipos de gramáticas se puede aplicar Gramática Limpia? Escribir el tipo y nombre. (4p)', 'Indicar las reglas y/o símbolos que se eliminan para que una gramática se considere limpia. (4p)',
                                                   'Dada G = ({0, 1, 2}, {A, B, C, D, E, F, G}, S, P), P = {A := 0B | 2F | A, B := 12D | 0 | F | E, C := 0 | λ | C, D := D2 | 20, E := 1 | 2 | 0C, F := 1F | 2F, G := 2 | 11}: a) clasificar la gramática según Chomsky y definir simbólicamente el tipo (3p); b) limpiarla (5p); c) definir formalmente la gramática limpia (4p).'),
         ol('A las <b>tipo 2</b> (independientes del contexto) y, como las regulares son un caso particular, a las <b>tipo 3</b> (regulares).',
            'Las <b>reglas innecesarias</b> (A := A), los <b>símbolos inaccesibles</b> (no se llega a ellos desde el axioma) y los <b>superfluos</b> (desde ellos nunca se llega a una cadena de terminales), con todas las reglas donde aparecen.',
            'a) El enunciado pone S como axioma pero no hay reglas de S: se toma A. Todas las reglas tienen un solo no terminal a la izquierda: <b>tipo 2, independiente del contexto</b>, A := α con A ∈ Σ_{N} y α ∈ (Σ_{T} ∪ Σ_{N})^{+}. No es tipo 3: B := 12D tiene dos terminales y D := D2 es lineal por izquierda mientras E := 0C es por derecha. (C := λ no respeta el formato estricto, que solo deja λ en el axioma; se saca al dejarla bien formada y no cambia el tipo.)<br>'
            'b) Innecesarias: A := A y C := C. Superfluos: F (F := 1F | 2F nunca termina) → se van A := 2F y B := F. Inaccesibles: G (ninguna regla lo nombra). C sí es accesible: A ⇒ 0B ⇒ 0E ⇒ 00C.<br>'
            'c) ' + ok('G\' = ({0, 1, 2}, {A, B, C, D, E}, A, P\'), P\' = {A := 0B, B := 12D | 0 | E, C := 0 | λ, D := D2 | 20, E := 1 | 2 | 0C}'))),
        ('6', '18 puntos', p('Tema: Autómata finito determinista. a) Definir teórica y simbólicamente los componentes de un AFD (4p). b) Construir un AFD, a través de su grafo, que reconozca el lenguaje cuyo prefijo sea {a}{ba}^{*} y como sufijo la subcadena «cc» (10p). c) Definir formalmente el autómata obtenido (4p).'),
         p('a) AFD = (Σ, Q, q_{0}, A, f): Σ alfabeto de entrada; Q conjunto finito y no vacío de estados; q_{0} ∈ Q estado inicial; A ⊆ Q estados de aceptación; f: Q × Σ → Q función de transición (a lo sumo un estado por par).',
           'b) El lenguaje es a(ba)^{*}cc: a, después «ba» cero o más veces y al final cc.') + dos(fig(grafo_af(a6)), tabla_af(a6, det=True)) + p('c) ' + def_af(a6)[3:-4])),
        ('7', '16 puntos', p('Dados los siguientes autómatas finitos no deterministas, se pide. AFND-1 (A inicial con lazo 0; A –0→ B; B –1→ A; B con lazo λ; D –0→ B; B –1, λ→ D; D –1→ A; D de aceptación): a) escribir la función de transición (2p); b) construir T^{*} (5p). AFND-2 (P inicial con lazo a; P –a, b→ Q; Q –b→ P; Q con lazo b; Q de aceptación): a) escribir la función de transición (2p); b) construir el árbol de descripciones instantáneas de la palabra «ab» (5p); c) ¿la cadena es reconocida por el AFND? (2p)'),
         p('<b>AFND-1</b>') + dos(fig(grafo_af(n1)), tabla_af(n1)) + tabla_T(n1)
         + p('<b>AFND-2</b>') + dos(fig(grafo_af(n2)), tabla_af(n2))
         + p('Árbol de «ab»:') + '<div class="mono">(P, ab) ├─ (P, b) ── (Q, λ) ✔ acepta<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─ (Q, b) ─┬ (P, λ) ✘ (P no es de aceptación)<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└ (Q, λ) ✔ acepta</div>'
         + p('c) ' + ok('Sí') + ': hay al menos una rama que termina de leer en Q, que es de aceptación.')),
    ]))

    # ───────────────────────── 08/10/2024 · Tema B ─────────────────────────
    b6 = afd_de({'q0': ['q1', 'q0', 'q3'], 'q1': ['-', 'q2', '-'], 'q2': ['q1', '-', 'q3'], 'q3': ['-', '-', 'q4'], 'q4': ['-', '-', '-']}, 'q0', ['q4'], 'abc')
    igual_a_er(b6, r'b*(ab)*cc')
    misma_gramatica('Q := aR | cV, R := bcT | a | V | U, S := a | λ, T := Tc | ca | S, U := b | c | aS, V := bV | cV, W := c | bb', 'Q',
                    'Q := aR, R := bcT | a | U, S := a | λ, T := Tc | ca | S, U := b | c | aS', 'Q')
    X.append(dict(t='08/10/2024 · Tema B', sub='Primera evaluación parcial · teórico-práctico · 100 puntos · la misma estructura que el Tema A', q=[
        ('1', '10 puntos', p('Describa formalmente (simbólicamente) lo que es un «movimiento de aceptación» de un AFND.'),
         p(ok('(q_{0}, α) ⊢^{*} (q, λ) con q ∈ A') + ': desde la configuración inicial, con una cantidad finita de movimientos, se termina de leer α en un estado de aceptación. En el AFND alcanza con que haya un camino así.')),
        ('2', '12 puntos', p('Un AFND recibe cadenas del alfabeto Σ_{e} = {a, b, c, d}. Está en el estado N con la cadena «bca» en la cinta y el cabezal en la posición 2, pasa a los estados Q y M y lee el símbolo correspondiente. Transición y movimiento/s.'),
         p('En la posición 2 está la c.', 'Transición: ' + ok('f(N, c) = {Q, M}') + ' · Movimientos: ' + ok('(N, ca) ⊢ (Q, a)') + ' y ' + ok('(N, ca) ⊢ (M, a)'))),
        ('3', '10 puntos', p('Dado un AFD con |Q| = 3, en el proceso de minimización, ¿puede ocurrir que Q/E_{0} = Q/E_{1}? Si indica NO, fundamente; si es SÍ, dé un ejemplo de un AFD.'),
         p(ok('Sí') + ', con el mismo ejemplo del Tema A: p –a→ q –a→ r –a→ r, con q y r de aceptación. Q/E_{0} = {{p}, {q, r}} y con a, q y r van a la misma clase: Q/E_{1} = Q/E_{0}.')),
        ('4', '14 puntos', p('¿Son iguales los lenguajes de R_{1} = yx(y^{*}x + y)x y R_{2} = y(xy + xy^{*}x)^{*}x? Fundamente. Indique la cadena más corta de cada una.'),
         p(ok('No') + ': R_{2} genera yx (estrella 0 veces) y R_{1} no, porque toda cadena de R_{1} tiene largo 4 o más. Más cortas: R_{1} → yxxx y yxyx · R_{2} → yx.')),
        ('5', '20 puntos', p('1) y 2) como en el Tema A. 3) G = ({a, b, c}, {Q, R, S, T, U, V, W}, Q, P), P = {Q := aR | cV, R := bcT | a | V | U, S := a | λ, T := Tc | ca | S, U := b | c | aS, V := bV | cV, W := c | bb}: a) clasificar (Chomsky) y definir simbólicamente el tipo; b) limpiarla; c) definir formalmente la gramática limpia.'),
         p('1) Tipo 2 y tipo 3. 2) Reglas innecesarias, símbolos inaccesibles y superfluos.',
           'a) Un solo no terminal a la izquierda en todas: <b>tipo 2, independiente del contexto</b> (A := α, α ∈ (Σ_{T} ∪ Σ_{N})^{+}). No es regular: R := bcT, T := Tc (por izquierda) junto con Q := aR (por derecha). S := λ no es del axioma (ver la nota del Tema A).',
           'b) No hay reglas innecesarias. Superfluo: V (V := bV | cV nunca termina) → se van Q := cV y R := V. Inaccesible: W. Los demás terminan: S ⇒ a, T ⇒ ca, U ⇒ b.',
           'c) ' + ok('G\' = ({a, b, c}, {Q, R, S, T, U}, Q, {Q := aR, R := bcT | a | U, S := a | λ, T := Tc | ca | S, U := b | c | aS})'))),
        ('6', '18 puntos', p('a) Componentes del AFD. b) AFD, a través de su grafo, del lenguaje cuyo prefijo sea {b}^{*}{ab}^{*} y como sufijo la subcadena «cc». c) Definición formal.'),
         p('a) Como en el Tema A. b) El lenguaje es b^{*}(ab)^{*}cc.') + dos(fig(grafo_af(b6)), tabla_af(b6, det=True)) + p('c) ' + def_af(b6)[3:-4])),
        ('7', '16 puntos', p('Los mismos AFND-1 y AFND-2 del Tema A: escribir simbólicamente la función de transición del AFND-λ, construir T^{*}, la función del AFND-2, el árbol de «ab» y decir si la reconoce.'),
         p('Igual que en el Tema A: la función del AFND-1 (con la columna λ), T^{*} = {(A, A), (B, B), (B, D), (D, D)}, la función del AFND-2, el árbol de «ab» con dos ramas que aceptan, y ' + ok('sí la reconoce') + '.')),
    ]))

    # ───────────────────────── 11/05/2024 · Temas A y B ─────────────────────────
    a7 = af({'s': {'b': 'tu', LAM: 'u'}, 't': {'a': 't', 'b': 'sw'}, 'u': {'a': 'uw', LAM: 'w'}, 'w': {'a': 'w', 'b': 'w'}}, 's', 'w', 'ab')
    d7, h7 = subconj_completo(a7)
    assert all(acepta_afnd(a7, w) for w in palabras('ab', 7))
    b7 = af({'p': {'1': 'qr', LAM: 'r'}, 'q': {'0': 'q', '1': 'pv'}, 'r': {'0': 'rv', LAM: 'v'}, 'v': {'0': 'v', '1': 'v'}}, 'p', 'v', '01')
    e7, hb7 = subconj_completo(b7)
    assert all(acepta_afnd(b7, w) for w in palabras('01', 7))
    misma_gramatica('A := BC | C, B := aBA | Ca | λ, C := Ca | b', 'A', 'A := BC | C, B := aBA | aA | Ca | λ, C := b | bX, X := a | aX', 'A', 7)
    X.append(dict(t='11/05/2024 · Tema A', sub='Parcial 1 · teórico-práctico · 100 puntos', q=[
        ('1', '10 puntos', p('Defina en símbolos lo que es un movimiento en un AFD.'),
         p(ok('(q, aβ) ⊢ (p, β) si f(q, a) = p') + ', con q, p ∈ Q, a ∈ Σ_{E} y β ∈ Σ_{E}^{*}: lee un símbolo, lo consume y pasa al estado que dice f.')),
        ('2', '10 puntos', p('Describa formalmente (en símbolos) el lenguaje generado por una gramática G independiente del contexto.'),
         p(ok('L(G) = {α ∈ Σ_{T}^{*} / S ⇒^{*} α}') + ': las cadenas de terminales que se derivan del axioma.')),
        ('3', '10 puntos', p('Dado un AFND-λ con Σ = {x, y, z} y Q = {q_{0}, q_{1}, q_{2}, q_{3}}, q_{0} inicial y q_{3} de aceptación, indique cuál/es de estos movimientos podrían ser válidos:') +
         ul('(q_{2}, xyxyzx) ⊢ (q_{1}, xyzx)', '(q_{2}, xyxyzx) ⊢ (q_{2}, xyxyzx)', '(q_{0}, xyxy) ⊢ (q_{1}, yxy) y (q_{0}, xyxy) ⊢ (q_{2}, yxy)', '(q_{0}, xyxyzx) ⊢ (q_{2}, xyxyz) y (q_{0}, xyxyzx) ⊢ (q_{2}, xyxyz)', '(q_{3}, xyxyzx) ⊢ (q_{3}, xyxyzx) y (q_{3}, xyxyzx) ⊢ (q_{2}, xyxyzx)'),
         ul('✘ Consume dos símbolos (xy) en un solo movimiento.', '✔ Transición λ de q_{2} a q_{2}: no lee nada.', '✔ Lee la x y va a dos estados: no determinismo.', '✘ Se come el último símbolo: la cadena se lee de izquierda a derecha.', '✔ Dos transiciones λ desde q_{3} (que sea de aceptación no le impide tener transiciones).')),
        ('4', '10 puntos', p('¿Cómo se denomina a la función f^{*}(q, β) = p, para p, q ∈ Q y β ∈ Σ_{e}^{*}? Explique.'),
         p(ok('Función de transición extendida a palabras') + ' (f^{*}: Q × Σ_{E}^{*} → Q): desde q, leyendo toda la palabra β, el autómata termina en p. Se define f^{*}(q, λ) = q y f^{*}(q, aβ) = f^{*}(f(q, a), β).')),
        ('5', '10 puntos', p('Exprese con símbolos el formato de las producciones de una gramática tipo 1 según Chomsky, a qué conjunto pertenece cada elemento y con qué máquina se corresponde.'),
         p(ok('αAβ := αγβ') + ' con A ∈ Σ_{N}, α, β ∈ (Σ_{T} ∪ Σ_{N})^{*} y γ ∈ (Σ_{T} ∪ Σ_{N})^{+}; además S := λ si S es el axioma. Es la gramática dependiente (sensible) del contexto y su máquina es el <b>ALA</b> (autómata linealmente acotado).')),
        ('6', '20 puntos', p('Dada G = ({a, b}, {A, B, C}, A, P), P = {A := BC | C, B := aBA | Ca | λ, C := Ca | b}, seleccione la opción correcta en cada par:') +
         ul('«La gramática no está limpia: tiene una regla innecesaria y un símbolo superfluo» / «La gramática está limpia».',
            'Producciones que se agregan para eliminar la no generativa B := λ: «A := C | λ, B := aA | a» / «A := C, B := aA».',
            'Para eliminar la redenominación A := C: «A := Cb» / «A := Cb | b».', 'B := aBA pasada a FNC: «B := MA, M := YB, Y := a» / «B := Ma, M := YB, Y := a».',
            'Escriba todas las reglas con recursividad directa por izquierda y agregue las producciones para eliminarlas.'),
         ul(ok('Está limpia') + ': no hay A := A, todos se alcanzan desde A y todos terminan (C ⇒ b, B ⇒ λ, A ⇒ C ⇒ b).',
            ok('A := C, B := aA') + ': donde aparece B se agrega la versión sin B (A := BC da A := C, que ya estaba; B := aBA da B := aA).',
            ok('Ninguna de las dos') + ': A := C se reemplaza por las reglas de C, A := Ca | b. (En el Tema B el docente corrigió lo mismo: hay que poner las alternativas de verdad.)',
            ok('B := MA, M := YB, Y := a') + ': Y := a deja la regla como B := YBA y M := YB la parte en dos.',
            'C := Ca | b tiene recursividad directa por izquierda → ' + ok('C := b | bX, X := a | aX') + '.')),
        ('7', '30 puntos', p('Dado el AFND-λ = ({a, b}, {s, t, u, w}, s, {w}, f) de la tabla, resolverlo hasta un AFD equivalente, paso a paso: 1) indique por enumeración (al menos 3 elementos) el lenguaje (10p); 2) calcule T y T^{*} (10p); 3) la función de transición del autómata resultante (10p).') + tabla_af(a7),
         p('1) Como T^{*}(s) contiene a w, λ ya se acepta, y todos los estados del AFD que sale son de aceptación y tienen las dos transiciones: ' + ok('L = {a, b}^{*} = {λ, a, b, aa, ab, ba, bb, …}') + '.') + h7),
    ]))
    X.append(dict(t='11/05/2024 · Tema B', sub='Parcial 1 · teórico-práctico · 100 puntos · la misma estructura que el Tema A', q=[
        ('1', '10 puntos', p('Defina en símbolos lo que es un movimiento en un AFND.'),
         p(ok('(q, aβ) ⊢ (p, β) si p ∈ f(q, a)') + ', con f: Q × Σ_{E} → P(Q): puede haber varios movimientos posibles desde la misma configuración.')),
        ('2', '10 puntos', p('Describa formalmente el lenguaje generado por una gramática G dependiente del contexto.'), p(ok('L(G) = {α ∈ Σ_{T}^{*} / S ⇒^{*} α}') + ' (la definición es la misma para cualquier tipo de gramática).')),
        ('3', '10 puntos', p('AFND-λ con Σ = {a, b, c}, Q = {q_{0}, …, q_{3}}, q_{0} inicial, q_{3} de aceptación. ¿Cuáles podrían ser válidos?') +
         ul('(q_{0}, ababca) ⊢ (q_{2}, ababc) y (q_{0}, ababca) ⊢ (q_{2}, ababc)', '(q_{2}, ababca) ⊢ (q_{1}, abca)', '(q_{2}, ababca) ⊢ (q_{2}, ababca)', '(q_{1}, ababca) ⊢ (q_{1}, ababca) y (q_{1}, ababca) ⊢ (q_{2}, ababca)', '(q_{0}, abab) ⊢ (q_{1}, bab) y (q_{0}, abab) ⊢ (q_{2}, bab)'),
         ul('✘ Lee desde la derecha.', '✘ Consume dos símbolos.', '✔ Transición λ.', '✔ Dos transiciones λ.', '✔ No determinismo con la a.')),
        ('4', '10 puntos', p('¿Cómo se denomina a la función f^{*}(p, β) = q? Explique.'), p(ok('Función de transición extendida a palabras') + ', como en el Tema A.')),
        ('5', '10 puntos', p('Formato de las producciones de una gramática tipo 0, a qué conjunto pertenece cada elemento y con qué máquina se corresponde.'),
         p(ok('αAβ := γ') + ' con A ∈ Σ_{N} y α, β, γ ∈ (Σ_{T} ∪ Σ_{N})^{*}: a la izquierda tiene que haber al menos un no terminal; la derecha puede ser cualquier cosa, incluso λ. Son las estructuradas por frases (sin restricciones) y su máquina es la <b>máquina de Turing</b>.')),
        ('6', '20 puntos', p('G = ({d, e}, {D, E, F}, D, P), P = {D := EF | F, E := dED | Fd | λ, F := Fd | e}: elegir en cada par (limpia o no; reglas para sacar E := λ: «D := F | λ, E := dD | d» / «D := F, E := dD»; para sacar D := F: «D := Fe» / «D := Fe | e»; FNC de E := dED: «E := MD, M := YE, Y := d» / «E := Md, M := YE, Y := d») y eliminar la recursividad directa por izquierda.'),
         ul(ok('Está limpia') + '.', ok('D := F, E := dD') + '.', ok('Ninguna') + ': D := F se reemplaza por las reglas de F, ' + ok('D := Fd | e') + ' (lo que marcó el docente).', ok('E := MD, M := YE, Y := d') + '.', 'F := Fd | e → ' + ok('F := e | eX, X := d | dX') + '.')),
        ('7', '30 puntos', p('AFND-λ = ({0, 1}, {p, q, r, v}, p, {v}, f): 1) el lenguaje por enumeración (3 o más); 2) T y T^{*}; 3) la función de transición del AFD.') + tabla_af(b7),
         p('1) T^{*}(p) contiene a v, así que λ se acepta, y el AFD que sale tiene todos sus estados de aceptación y completos: ' + ok('L = {0, 1}^{*} = {λ, 0, 1, 00, 01, …}') + '.') + hb7),
    ]))

    # ───────────────────────── 14/02/2024 · Simulacro ─────────────────────────
    G_s = 'S := 01 | 1E | 0A, A := B | λ | 000 | C, B := 0 | 1 | B1, C := 1 | 0 | C2 | 1A, D := 1E | 3E | 0C | D, E := 2E | 1E | E1'
    for g in ('S := 01 | 0A, A := B | λ | 000 | C, B := 0 | 1 | B1, C := 1 | 0 | C2 | 1A',
              'S := 01 | 0A | 0, A := 000 | 0 | 1 | B1 | C2 | 1A, B := 0 | 1 | B1, C := 0 | 1 | C2 | 1A',
              'S := 01 | 0A | 0, A := 000 | 0 | 1 | B1 | C2 | 1A, B := 0 | 1 | 0X | 1X, X := 1 | 1X, C := 0 | 1 | 1A | 0Y | 1Y | 1AY, Y := 2 | 2Y',
              'S := 0U | 0A | 0, A := 0ZZ | 0 | 1 | 1A | 0U | 1U | 0XU | 1XU | 0W | 1W | 1AW | 0YW | 1YW | 1AYW, X := 1 | 1X, Y := 2 | 2Y, Z := 0, U := 1, W := 2',
              'S := ZU | ZA | 0, A := ZM | 0 | 1 | BU | CW | UA, M := ZZ, B := 0 | 1 | BU, C := 0 | 1 | CW | UA, Z := 0, U := 1, W := 2'):
        misma_gramatica(G_s, 'S', g, 'S', 8)
    assert '011000' in genera(reglas(G_s), 'S', 8)
    sim = afd_de({'A': 'BC', 'B': 'EE', 'C': 'DD', 'D': 'FF', 'E': 'FF', 'F': 'AG', 'G': 'FF', 'H': 'II', 'I': 'GG'}, 'A', 'F', '01')
    h_sim, m_sim = minimo(sim)
    g_reg = genera(reglas('S := 0B | 1B, B := 0D | 1D, D := 0F | 1F | 0 | 1, F := 0S | 1D'), 'S', 9)
    assert g_reg == {w for w in palabras('01', 9) if acepta_afnd(sim, w)}
    er3 = afd_de({'q0': ['q0', 'q1', '-'], 'q1': ['-', 'q1', 'q2'], 'q2': ['-', '-', 'q3'], 'q3': ['-', 'q4', '-'], 'q4': ['q2', '-', '-']}, 'q0', ['q2'], '012')
    igual_a_er(er3, r'0*11*2(210)*', 9)
    nd4 = af({'q0': {'0': ['q0', 'q1'], '1': ['q0']}, 'q1': {'1': ['q2']}, 'q2': {}}, 'q0', ['q2'], '01')
    igual_a_er(nd4, r'(0|1)*01', 8)
    X.append(dict(t='14/02/2024 · Simulacro', sub='Simulacro de la primera evaluación parcial · ciclo 2024 (febrero 2025) · 4 ejercicios de 25 %',
                  intro='Es el simulacro que está publicado en blanco en esta misma sección. Una resolución a mano de un alumno circulaba en fotos; esta es propia y comprobada con el programa.', q=[
        ('E1', '25 %', p('G = ({0, 1, 2, 3}, {S, A, B, C, D, E}, S, P), P = {S := 01 | 1E | 0A, A := B | λ | 000 | C, B := 0 | 1 | B1, C := 1 | 0 | C2 | 1A, D := 1E | 3E | 0C | D, E := 2E | 1E | E1}.')
         + ol('Sin modificar nada, qué tipo de gramática es; justifique.', 'Una gramática limpia equivalente, con los pasos.', 'Una bien formada equivalente a la de (b), con los pasos.', 'Si la hubiere, eliminar la recursividad por izquierda de (c).',
              'Pasar la de (d) a la forma normal de Greibach.', 'Pasar la de (c) a la forma normal de Chomsky.', 'Con la de (f), un árbol sintáctico de alguna palabra de más de 5 caracteres que termine con 3 ceros.',
              'Si generamos los árboles de todas las palabras de la gramática de (f), ¿cada nodo nunca tendrá más de dos hijos? V o F; justifique.'),
         ol('Todas las reglas tienen un solo no terminal a la izquierda: ' + ok('tipo 2, independiente del contexto') + '. No es regular: S := 01 tiene dos terminales y hay reglas lineales por izquierda (B := B1, E := E1) junto con otras por derecha (C := 1A). (A := λ no es del axioma: se saca al dejarla bien formada.)',
            'Innecesaria: D := D. Superfluo: E (E := 2E | 1E | E1 nunca termina) → se van S := 1E, D := 1E y D := 3E. Inaccesible: D (nadie lo nombra desde S), y con él el terminal 3.<br>'
            + ok('G\' = ({0, 1, 2}, {S, A, B, C}, S, {S := 01 | 0A, A := B | λ | 000 | C, B := 0 | 1 | B1, C := 1 | 0 | C2 | 1A})'),
            'No generativa A := λ: donde aparece A se agrega la versión sin A (S := 0A da S := 0; C := 1A da C := 1, que ya estaba). Redenominaciones: A := B pasa a A := 0 | 1 | B1 y A := C a A := 0 | 1 | C2 | 1A.<br>'
            + ok('G\'\' = ({0, 1, 2}, {S, A, B, C}, S, {S := 01 | 0A | 0, A := 000 | 0 | 1 | B1 | C2 | 1A, B := 0 | 1 | B1, C := 0 | 1 | C2 | 1A})'),
            'B := B1 y C := C2 son recursivas por izquierda: ' + ok('B := 0 | 1 | 0X | 1X, X := 1 | 1X') + ' y ' + ok('C := 0 | 1 | 1A | 0Y | 1Y | 1AY, Y := 2 | 2Y') + ' (A no tiene recursividad, ni directa ni indirecta).',
            'En A se reemplazan B y C (A := B1 y A := C2) por sus alternativas, para que todo empiece con terminal; después los terminales que no van primero pasan a Z := 0, U := 1 y W := 2 (B y C quedan inaccesibles):<br>'
            + ok('S := 0U | 0A | 0, A := 0ZZ | 0 | 1 | 1A | 0U | 1U | 0XU | 1XU | 0W | 1W | 1AW | 0YW | 1YW | 1AYW, X := 1 | 1X, Y := 2 | 2Y, Z := 0, U := 1, W := 2'),
            'Desde (c): los terminales acompañados pasan a Z := 0, U := 1 y W := 2, y A := 000 se parte con M := ZZ:<br>'
            + ok('S := ZU | ZA | 0, A := ZM | 0 | 1 | BU | CW | UA, M := ZZ, B := 0 | 1 | BU, C := 0 | 1 | CW | UA, Z := 0, U := 1, W := 2'),
            'La palabra 011000 (6 caracteres, termina en 000): S ⇒ ZA ⇒ 0A ⇒ 0UA ⇒ 01A ⇒ 01UA ⇒ 011A ⇒ 011ZM ⇒ 0110M ⇒ 0110ZZ ⇒ 011000.',
            ok('Verdadero') + ': en FNC las reglas son A := BC (dos hijos) o A := a (uno), así que ningún nodo tiene más de dos hijos.')
         + fig(arbol(('S', [('Z', ['0']), ('A', [('U', ['1']), ('A', [('U', ['1']), ('A', [('Z', ['0']), ('M', [('Z', ['0']), ('Z', ['0'])])])])])])))
         + p('Comprobado: las cinco gramáticas generan las mismas palabras que la original (hasta largo 8).')),
        ('E2', '25 %', p('AFD = ({0, 1}, {A, B, C, D, E, F, G, H, I}, A, {F}, f).') + tabla_af(sim, det=True)
         + ol('Si los hubiere, eliminar los estados no conexos.', '¿El autómata es determinista o no determinista? Justifique.', '¿Se cumple siempre para este autómata la función de transición f(q, a) = Q, con q ∈ Q y a ∈ Σ? Justifique.',
              'Construir el AFD mínimo equivalente y dibujar su grafo.', 'Construir la gramática regular por derecha.'),
         p('a) Desde A se llega a B, C, D, E, F y G; ' + ok('H e I no son conexos') + ' y se eliminan.',
           'b) ' + ok('Determinista') + ': para cada estado y cada símbolo hay un solo estado siguiente, y no hay transiciones λ.',
           'c) Si se lee como f: Q × Σ → Q (cada par (q, a) va a un único estado de Q), ' + ok('sí') + ': la tabla está completa y en cada celda hay un estado. Si se lee al pie de la letra como f(q, a) = q (quedarse en el mismo estado), no: por ejemplo f(A, 0) = B.',
           'd)') + h_sim + dos(tabla_af(m_sim, det=True), fig(grafo_af(m_sim)))
         + p('e) Con S = [A], B = [BC], D = [DEG] y F = [F] (de aceptación: cada transición que llega a F da también la regla con el terminal solo):', ok('G = ({0, 1}, {S, B, D, F}, S, {S := 0B | 1B, B := 0D | 1D, D := 0F | 1F | 0 | 1, F := 0S | 1D})'),
             'Comprobado: genera exactamente lo que acepta el AFD (hasta largo 9).')),
        ('E3', '25 %', p('Diseñar un AFD o AFND que acepte el lenguaje de la expresión regular 0^{*}11^{*}2(210)^{*}: a) su grafo; b) su definición formal; c) 3 cadenas de ejemplo.'),
         dos(fig(grafo_af(er3)), tabla_af(er3, det=True)) + p('b) ' + def_af(er3)[3:-4], 'c) ' + ok('12') + ', ' + ok('00112') + ' y ' + ok('012210210') + '.')),
        ('E4', '25 %', p('Responda:') + ol('La etapa de ____ en el proceso de compilación está relacionada con los autómatas finitos.',
                                         'Dada una gramática G y una palabra generada por ella: si esa palabra puede ser derivada por diferentes caminos, entonces es ambigua. ¿V o F?',
                                         '¿Una gramática que tenga reglas recursivas por derecha puede estar en FNC y en FNG al mismo tiempo?', 'Dar un ejemplo de autómata finito no determinista con su digrafo y su función de transición.',
                                         'Las reglas P = {S := 0A | 1 | 12C, A := 01X | 0, B := 0B | 12, C := 2, X := 1}, ¿en qué forma normal están?', '¿Es posible convertir la gramática anterior a FNC sin agregar un no terminal nuevo?'),
         ol(ok('Análisis léxico') + ' (dentro de la etapa de análisis).',
            ok('Falso') + ': casi toda palabra tiene varias derivaciones (por izquierda, por derecha…) con el mismo árbol. Es ambigua si tiene más de un árbol de derivación (o más de una derivación por izquierda).',
            ok('No') + ': para estar en las dos, todas las reglas tendrían que ser A := a (la FNC pide A := BC o A := a y la FNG pide A := aα, y A := BC no empieza con terminal). Con solo reglas A := a no puede haber recursividad.',
            'Uno que acepta las cadenas que terminan en 01: desde q_{0}, con 0, puede quedarse o pasar a q_{1}.' + dos(fig(grafo_af(nd4)), tabla_af(nd4)),
            ok('En ninguna') + ': no es FNC (S := 0A mezcla terminal y no terminal) ni FNG (S := 12C, A := 01X y B := 12 tienen terminales después del primero). Además B es inaccesible.',
            ok('No') + ': ya hay X := 1 y C := 2, pero falta un no terminal que dé solo 0 (para S := 0A y A := 01X), y las reglas de tres símbolos (S := 12C, A := 01X) hay que partirlas con no terminales nuevos.')),
    ]))

    # ───────────────────────── 13/05/2023 · Temas A y B ─────────────────────────
    a7g = af({'S': {'0': 'DF', '1': 'DEF'}, 'E': {'0': 'EF', '1': 'EF'}, 'D': {'0': 'EF'}, 'F': {}}, 'S', 'F', '01')
    acepta_lo_mismo(a7g, 'S := 0 | 1 | 1E | 0D | 1D, E := 0E | 1E | 0 | 1, D := 0E | 0', 'S')
    a8 = afd_de({'P': '-Q', 'Q': 'RQ', 'R': '-S', 'S': 'RT', 'T': '-T'}, 'P', 'QST', '01')
    igual_a_er(a8, r'1+(01)*1*', 10)
    clave = afd_de({'P': '-Q', 'Q': 'RQ', 'R': '-S', 'S': 'RS'}, 'P', 'QS', '01')
    assert acepta_afnd(clave, '101101') and not re.fullmatch(r'1+(01)*1*', '101101')
    b7g = af({'S': {'x': 'BF', 'y': 'ABF'}, 'A': {'x': 'AF', 'y': 'AF'}, 'B': {'x': 'AF'}, 'F': {}}, 'S', 'F', 'xy')
    acepta_lo_mismo(b7g, 'S := x | y | yA | xB | yB, A := xA | yA | x | y, B := xA | x', 'S')
    b8 = afd_de({'P': '-Q', 'Q': 'RQ', 'R': '-S', 'S': 'RT', 'T': '-T'}, 'P', 'QST', 'ab')
    igual_a_er(b8, r'b+(ab)*b*', 10)
    misma_gramatica('S := 0A1, A := 1B1, B := 0 | 1', 'S', 'S := 0AC, A := 1BC, B := 0 | 1, C := 1', 'S')
    misma_gramatica('S := 0A1, A := 1B1, B := 0 | 1', 'S', 'S := UX, X := AV, A := VY, Y := BV, B := 0 | 1, U := 0, V := 1', 'S')
    chomsky = tab([['#', 'Nombre', 'Formato de las producciones', 'Máquina'],
                   ['0', 'Estructurados por frases, sin restricciones (recursivamente enumerables)', 'αAβ := γ, α, β, γ ∈ (Σ_{T} ∪ Σ_{N})^{*}, A ∈ Σ_{N}', 'MT'],
                   ['1', 'Dependientes (sensibles) del contexto', 'αAβ := αγβ o S := λ, γ ∈ (Σ_{T} ∪ Σ_{N})^{+}', 'ALA'],
                   ['2', 'Independientes del contexto (de contexto libre)', 'A := α o S := λ, α ∈ (Σ_{T} ∪ Σ_{N})^{+}', 'AP'],
                   ['3', 'Regulares (lineales)', 'A := a | aB (por derecha) o A := a | Ba (por izquierda), S := λ', 'AF']], 't izq')
    X.append(dict(t='13/05/2023 · Temas A y B', sub='Primera evaluación parcial · las consignas 1 a 6 eran iguales en los dos temas; de las 7 a 9 hay una de cada tema',
                  intro='Las respuestas de 1 a 6 y del práctico del Tema A son las de la clave de la cátedra (salvo un error en la 8, que se marca). Del Tema B hay una hoja corregida (8): se cuenta qué marcó el docente.', q=[
        ('1', '5 puntos', p('Al compilar un programa, el compilador informa: «error: suma de cadena y número». Este error es: a) lexicográfico b) sintáctico c) semántico d) de ejecución e) aritmético f) falla del compilador.'),
         p(ok('c) semántico') + ': la sentencia está bien escrita (léxico y sintaxis), pero sumar una cadena y un número no tiene sentido: es un error de tipos, que se detecta en el análisis semántico.')),
        ('2', '5 puntos', p('Explique las diferencias entre un compilador y un intérprete.'),
         p('El <b>compilador</b> traduce el programa fuente (alto nivel) entero a un programa objeto (bajo nivel), que después se ejecuta. El <b>intérprete</b> interpreta y ejecuta las sentencias del fuente una tras otra, sin generar un programa objeto completo.')),
        ('3', '10 puntos', p('¿Qué inconveniente se busca evitar cuando se elimina en una GIC la recursión por izquierda? Indique cómo se elimina en un paso.'),
         p('Que el análisis sintáctico (descendente) entre en un <b>lazo infinito</b>: con A := Aα, el analizador expande A otra vez sin leer nada.',
           'A := Aα_{1} | … | Aα_{n} | β_{1} | … | β_{m} se reemplaza por ' + ok('A := β_{1} | … | β_{m} | β_{1}X | … | β_{m}X y X := α_{1} | … | α_{n} | α_{1}X | … | α_{n}X') + ' (X es un no terminal nuevo).')
         + nota('En la hoja corregida, «problemas de codificación» no alcanzó: hay que decir el lazo infinito.')),
        ('4', '10 puntos', p('Sobre la jerarquía de Chomsky, complete la tabla (número, nombre del lenguaje, formato de producciones, autómata reconocedor).'),
         chomsky + nota('En la hoja corregida le marcaron el tipo 3 escrito como A := α: el formato regular es A := a | aB (o A := a | Ba).')),
        ('5', '10 puntos', p('Pensando en la conversión de AFND-λ a AFD: a) ¿qué característica debe tener el estado inicial del AFD si el lenguaje reconocido tiene la palabra vacía λ? b) ¿Para todo AFND existe un AFND-λ equivalente? SÍ / NO. Explique.'),
         p('a) El estado inicial del AFD tiene que ser ' + ok('también de aceptación') + ' (T^{*} del inicial contiene un estado de aceptación).',
           'b) ' + ok('Sí') + ': todo AFND ya es un AFND-λ (con f(q, λ) = ∅, o con las transiciones λ reflexivas de cada estado sobre sí mismo).')),
        ('6', '10 puntos', p('En un proceso de minimización de AFD: a) ¿qué significa que dos autómatas son equivalentes? b) ¿Qué es el conjunto cociente Q/E_{0} y qué contiene?'),
         p('a) Que ' + ok('aceptan el mismo lenguaje') + ' (A_{1} ≡ A_{2} ⟺ L(A_{1}) = L(A_{2})); dicho de otra forma, sus estados iniciales son equivalentes.',
           'b) Es el conjunto de las clases de equivalencia de longitud 0: ' + ok('Q/E_{0} = {A, Q − A}') + ', los de aceptación por un lado y los demás por otro (con la palabra vacía solo se distingue si un estado acepta o no).')),
        ('7 · Tema A', '20 puntos', p('G = ({0, 1}, {S, E, D}, S, {S := 0 | 1 | 1E | 0D | 1D, E := 0E | 1E | 0 | 1, D := 0E | 0}). a) Construir el AF que reconoce el mismo lenguaje (10p). b) Dar su definición formal (5p). c) ¿Qué tipo de AF se puede construir? (5p)'),
         p('a) Cada no terminal es un estado y se agrega F de aceptación: A := aB da A –a→ B y A := a da A –a→ F.') + dos(fig(grafo_af(a7g)), tabla_af(a7g))
         + p('b) ' + def_af(a7g, 'AF')[3:-4], 'c) Según las producciones puede salir AFD, AFND o AFND-λ; acá es un ' + ok('AFND') + ' (desde S con 0 hay dos destinos).')),
        ('8 · Tema A', '20 puntos', p('L = {1^{t} (01)^{p} 1^{q} / t ≥ 1, p ≥ 0, q ≥ 0}, Σ = {0, 1}. a) Diseñar el AFD que acepte el lenguaje (10p). b) Su definición formal (5p). c) La aceptación de 10111 a través del árbol de configuraciones (5p).'),
         nota('La clave de la cátedra daba P –1→ Q, Q con lazo 1, Q –0→ R, R –1→ S, S –0→ R y S con lazo 1 (Q y S finales). Ese AFD acepta 101101, que no está en L: después de los 1 del final no puede volver a aparecer 01. Hace falta un estado más para los 1 finales.')
         + dos(fig(grafo_af(a8)), tabla_af(a8, det=True)) + p('b) ' + def_af(a8)[3:-4], 'c) (P, 10111) ⊢ (Q, 0111) ⊢ (R, 111) ⊢ (S, 11) ⊢ (T, 1) ⊢ (T, λ): termina en T, que es de aceptación → ' + ok('acepta') + ' (t = 1, p = 1, q = 2).')),
        ('9 · Tema A', '10 puntos', p('G = ({0, 1}, {S, A, B}, S, {S := 0A1, A := 1B1, B := 0 | 1}): llevarla a la forma normal de Greibach, indicando los pasos.'),
         p('Está limpia, bien formada y sin recursividad por izquierda. Las reglas empiezan con terminal; solo sobra el 1 del final, que se cambia por un no terminal nuevo C := 1:', ok('S := 0AC, A := 1BC, B := 0 | 1, C := 1'))),
        ('7 · Tema B', '20 puntos', p('G = ({x, y}, {S, A, B}, S, {S := x | y | yA | xB | yB, A := xA | yA | x | y, B := xA | x}). a) AF que reconoce el mismo lenguaje. b) Definición formal. c) ¿Qué tipo de AF es posible construir?'),
         dos(fig(grafo_af(b7g)), tabla_af(b7g)) + p('b) ' + def_af(b7g, 'AF')[3:-4], 'c) ' + ok('AFND') + ' (S con y va a A, B y F). Acepta todas las cadenas no vacías salvo las que empiezan con xy.')),
        ('8 · Tema B', '20 puntos', p('L = {b^{m} (ab)^{n} b^{p} / m ≥ 1, n ≥ 0, p ≥ 0}, Σ = {a, b}. a) AFD. b) Definición formal. c) Aceptación de α = babbb con el árbol de configuraciones.'),
         dos(fig(grafo_af(b8)), tabla_af(b8, det=True)) + p('b) ' + def_af(b8)[3:-4], 'c) (P, babbb) ⊢ (Q, abbb) ⊢ (R, bbb) ⊢ (S, bb) ⊢ (T, b) ⊢ (T, λ) → ' + ok('acepta') + '.')),
        ('9 · Tema B', '10 puntos', p('La misma gramática del Tema A, llevada a la forma normal de Chomsky indicando los pasos.'),
         p('FNC: reglas A := BC o A := a. Se cambian los terminales que están acompañados por U := 0 y V := 1, y las reglas de tres símbolos se parten en dos:', ok('S := UX, X := AV, A := VY, Y := BV, B := 0 | 1, U := 0, V := 1'))),
    ]))

    # ───────────────────────── Ciclo 2022 (turno unificado) · teóricos ─────────────────────────
    co = afd_de({'q0': ['q1', 'T'], 'q1': ['q2', 'T'], 'q2': ['q2', 'q3'], 'q3': ['q2', 'q4'], 'q4': ['q2', 'q4'], 'T': ['T', 'T']}, 'q0', ['q0', 'q1', 'q2', 'q4', 'T'], 'xy')
    co['d'] = {}
    for q, (x, y) in {'q0': ('q1', 'T'), 'q1': ('q2', 'T'), 'q2': ('q2', 'q3'), 'q3': ('q2', 'q4'), 'q4': ('q2', 'q4'), 'T': ('T', 'T')}.items():
        co['d'][(q, 'x')] = {x}; co['d'][(q, 'y')] = {y}
    for w in palabras('xy', 9):
        assert acepta_afnd(co, w) != bool(re.fullmatch(r'xx((x|y)*x)?y', w)), w
    X.append(dict(t='18/02/2023 · Teórico', sub='Primera evaluación parcial · ciclo 2022, turno unificado · 8 preguntas de 12,5 puntos', q=[
        ('1', '12,5 puntos', p('En un AFDB, ¿la cantidad de unidades de tiempo para reconocer una cadena siempre es mayor a su longitud? Justifique.'),
         p(ok('Sí') + ': arranca con el cabezal sobre ├ (posición 0) y, para aceptar, tiene que llegar a ┤ (posición n + 1), así que hace por lo menos n + 1 movimientos. Como puede ir y volver, en general son más.')),
        ('2', '12,5 puntos', p('Una máquina de Mealy es traductora. ¿Se podría diseñar una donde la salida sea más larga que la entrada? Explique.'),
         p(ok('No') + ': por cada símbolo que lee emite exactamente un símbolo de salida (f_{S}: Q × Σ_{E} → Σ_{S}); la salida tiene el mismo largo que la entrada.')),
        ('3', '12,5 puntos', p('«A veces no es posible convertir un AFND en un AFD.» ¿Es cierto? Justifique.'),
         p(ok('Falso') + ': siempre se puede, con la construcción de subconjuntos (cada estado del AFD es un conjunto de estados del AFND). AFD, AFND y AFND-λ reconocen la misma clase: los lenguajes regulares.')),
        ('4', '12,5 puntos', p('Las reglas S := aSb | bSa | λ, ¿a qué tipo de gramática corresponden? ¿Podría reconocerlas un AFD o un AFND? Justifique.'),
         p('Un solo no terminal a la izquierda y λ solo en el axioma: ' + ok('tipo 2, independiente del contexto') + '. Ni un AFD ni un AFND: el lenguaje tiene, entre otras, a^{n}b^{n}, que obliga a contar (no es regular). Hace falta un autómata con pila.')),
        ('5', '12,5 puntos', p('¿Una gramática de tipo 1 puede representar lenguajes regulares? Explique.'),
         p(ok('Sí') + ': la jerarquía es inclusiva (tipo 3 ⊂ tipo 2 ⊂ tipo 1 ⊂ tipo 0). Las reglas regulares A := a | aB ya cumplen el formato αAβ := αγβ con α = β = λ.')),
        ('6', '12,5 puntos', p('La etapa de ____ en el proceso de compilación está relacionada con los autómatas finitos.'),
         p(ok('Análisis léxico') + ' (primera fase de la etapa de análisis): el analizador léxico reconoce los tokens con autómatas finitos.')),
        ('7', '12,5 puntos', p('Defina simbólicamente a un símbolo superfluo y dé un ejemplo.'),
         p(ok('X ∈ Σ_{N} es superfluo si ∄ α ∈ Σ_{T}^{*} / X ⇒^{*} α') + ': desde él nunca se llega a una cadena de terminales. Ejemplo: F := aF | bF.')),
        ('8', '12,5 puntos', p('Represente el movimiento de un AFD que, en la configuración inicial y recibiendo un 1, transita al estado D, con α = 1100.'),
         p(ok('(q_{0}, 1100) ⊢ (D, 100)') + ', porque f(q_{0}, 1) = D.')),
    ]))
    X.append(dict(t='Ciclo 2022 · Teórico (otro tema)', sub='Primera evaluación parcial · turno unificado', q=[
        ('1', '25 puntos', p('L sobre Σ = {x, y}: las palabras de Σ^{*} que comienzan con dos o más x y terminan con una sola y. a) (8p) La expresión regular de L. b) (17p) El grafo de un AFD que reconozca ~L (el complemento).'),
         p('a) Empieza con xx y termina en y, con una x justo antes de esa y (si no, terminaría en yy): ' + ok('L = xx(λ + (x + y)^{*}x)y') + '. La más corta es xxy.',
           'b) Se arma el AFD completo de L (con el pozo T para lo que no empieza con xx) y se dan vuelta los estados de aceptación: en L solo q_{3} acepta (último símbolo y, anterior x); en ~L aceptan todos menos q_{3}.') + dos(fig(grafo_af(co)), tabla_af(co, det=True))),
        ('2', '12,5 puntos', p('¿Qué relación hay entre el alfabeto de entrada y el alfabeto de cinta de un AFDB?'),
         p(ok('Γ = Σ_{E} ∪ {├, ┤}') + ': la cinta tiene los símbolos de entrada más los marcadores de inicio y fin.')),
        ('3', '12,5 puntos', p('Formato de las producciones de una gramática de contexto libre, con el conjunto al que pertenece cada símbolo.'),
         p(ok('A := α') + ', A ∈ Σ_{N}, α ∈ (Σ_{T} ∪ Σ_{N})^{+}; y S := λ si S es el axioma.')),
        ('4', '12,5 puntos', p('Al pasar de un AFND-λ a un AFD se obtienen dos conjuntos relacionados con las transiciones λ. Nombre y explique sus elementos.'),
         p(ok('T') + ', la relación de transición λ: los pares (p, q) con q ∈ f(p, λ). ' + ok('T^{*}') + ', su clausura reflexiva y transitiva: (p, q) si se llega de p a q con cero o más transiciones λ.')),
        ('5', '12,5 puntos', p('¿Al terminar qué fase y etapa de la compilación se considera que el programa fuente está bien escrito?'),
         p('Al terminar el ' + ok('análisis semántico') + ', la última fase de la ' + ok('etapa de análisis') + ' (después del léxico y del sintáctico).')),
        ('6', '12,5 puntos', p('Escriba la configuración de un AFDB, aclarando cada símbolo.'),
         p(ok('(q, ├α┤, n)') + ': q ∈ Q es el estado actual, ├α┤ la cadena en la cinta (no cambia: el AFDB no escribe) y n la posición del cabezal, 0 ≤ n ≤ |α| + 1.')
         + nota('El docente marcó en una hoja que q es el estado actual, no el inicial.')),
        ('7', '12,5 puntos', p('Escriba el movimiento de un AFD que, desde la configuración inicial, recibe un 0 y transita a q_{3}, con α = 0010.'),
         p(ok('(q_{0}, 0010) ⊢ (q_{3}, 010)'))),
    ]))

    # ───────────────────────── 14/09/2022 · teórico y práctico T1 ─────────────────────────
    misma_gramatica('S := 0B | 0A, A := 12D | 0 | F, B := 1 | E, C := 0, D := 1 | 02 | λ, F := 0F | 1F, E := 0 | 1 | 2, G := 0 | 11', 'S',
                    'S := 0B | 0A, A := 12D | 12 | 0, B := 0 | 1 | 2, D := 1 | 02', 'S', 8)
    e2 = afd_de({'q0': ['q2', 'q1', '-'], 'q1': ['-', 'q0', '-'], 'q2': ['-', '-', 'q2']}, 'q0', ['q2'], 'abc')
    igual_a_er(e2, r'(bb)*ac*')
    e3 = afd_de({'P': 'QR', 'Q': 'PR', 'R': 'TP', 'S': 'PQ', 'T': 'TR', 'U': 'UT'}, 'P', 'RT', '12')
    h3, m3 = minimo(e3)
    X.append(dict(t='14/09/2022 · Teórico', sub='Parcial I · 2º cuatrimestre · 100 puntos', q=[
        ('1', '12 puntos', p('Verdadero o falso, y justifique: «Si L tiene una cantidad infinita de palabras, entonces L no es un lenguaje regular».'),
         p(ok('Falso') + ': hay lenguajes regulares infinitos, por ejemplo a^{*} o (0 + 1)^{*}. Lo que hace que no sea regular es tener que contar sin límite (como a^{n}b^{n}).')),
        ('2', '10 puntos', p('Escriba la función de transición del AFDB y diga la diferencia entre Γ y Σ_{e}.'),
         p(ok('f: Q × Γ → Q × {I, D, N}') + ' (pasa a un estado y mueve el cabezal a izquierda, derecha o lo deja). Γ = Σ_{E} ∪ {├, ┤}: la cinta suma los marcadores de inicio y fin.')),
        ('3', '5 puntos', p('Formato de las producciones de una gramática tipo 0, con el conjunto de cada elemento.'),
         p(ok('αAβ := γ') + ' con A ∈ Σ_{N} y α, β, γ ∈ (Σ_{T} ∪ Σ_{N})^{*}.') + nota('En la hoja corregida faltaba decir a qué conjunto pertenece el no terminal.')),
        ('4', '10 puntos', p('¿Cómo se denomina f^{*}(q, β) = p? Explique.'), p(ok('Función de transición extendida a palabras') + ': desde q, leyendo toda β, termina en p.')),
        ('5', '15 puntos', p('V o F: existe un AFD M tal que en su minimización |Q/E_{k}| = s y |Q/E_{k+1}| = p con p &lt; s.'),
         p(ok('Falso') + ': cada paso solo parte clases (Q/E_{k+1} refina a Q/E_{k}), así que la cantidad de clases nunca baja: |Q/E_{k+1}| ≥ |Q/E_{k}|.')),
        ('6', '5 puntos', p('¿Cómo es la función de transición en la máquina de Moore?'),
         p(ok('f: Q × Σ_{E} → Q') + ', igual que en Mealy. Lo que cambia es la de salida, que en Moore depende solo del estado: g: Q → Σ_{S}.')),
        ('7', '15 puntos', p('¿Son iguales R_{1} = (1^{*} + 1)0 y R_{2} = (1^{*})0 + 1? ¿Con qué tipo de gramática se corresponde cada una?'),
         p(ok('No') + ': R_{1} = 1^{*}0 (todas terminan en 0) y R_{2} = 1^{*}0 + 1 tiene además la palabra «1». Las dos son expresiones regulares: gramáticas ' + ok('tipo 3') + '.')),
        ('8', '8 puntos', p('La fase y la etapa de la compilación en que se usan los AFD.'), p(ok('Análisis léxico') + ', en la ' + ok('etapa de análisis') + '.')),
        ('9', '10 puntos', p('Represente simbólicamente un «movimiento de aceptación» de un AFD.'), p(ok('(q_{0}, α) ⊢^{*} (q, λ) con q ∈ A'))),
        ('10', '5 puntos', p('En una gramática, los símbolos X tales que ∄ X ⇒^{*} α con α ∈ Σ_{T}^{*} se denominan…'), p(ok('superfluos') + '.')),
        ('11', '5 puntos', p('Dos diferencias entre un compilador y un intérprete.'),
         ul('El compilador genera un programa objeto y el intérprete no: ejecuta sentencia por sentencia.', 'El programa compilado corre más rápido; con el intérprete se traduce cada vez que se ejecuta, pero se ve el error justo donde ocurre.')),
    ]))
    X.append(dict(t='14/09/2022 · Práctico T1', sub='Primer parcial práctico · 100 %', q=[
        ('E1', '45 %', p('G = ({0, 1, 2}, {S, A, B, C, D, E, F, G}, S, P), P = {S := 0B | 0A, A := 12D | 0 | F, B := 1 | E, C := 0, D := 1 | 02 | λ, F := 0F | 1F, E := 0 | 1 | 2, G := 0 | 11}. a) Limpiarla (10 %) y definirla formalmente (5 %). b) Pasarla a bien formada (10 %) y definirla (5 %). c) El lenguaje de la gramática (15 %).'),
         p('a) No hay innecesarias. Superfluo: F (F := 0F | 1F nunca termina) → se va A := F. Inaccesibles: C y G.', ok('G\' = ({0, 1, 2}, {S, A, B, D, E}, S, {S := 0B | 0A, A := 12D | 0, B := 1 | E, D := 1 | 02 | λ, E := 0 | 1 | 2})'),
           'b) No generativa D := λ → A := 12D | 12. Redenominación B := E → B := 1 | 0 | 2. E queda inaccesible.', ok('G\'\' = ({0, 1, 2}, {S, A, B, D}, S, {S := 0B | 0A, A := 12D | 12 | 0, B := 0 | 1 | 2, D := 1 | 02})'),
           'c) S ⇒ 0B ⇒ 00 | 01 | 02 · S ⇒ 0A ⇒ 00 | 012 | 0121 | 01202 → ' + ok('L = {00, 01, 02, 012, 0121, 01202}'))),
        ('E2', '30 %', p('L = {(bb)^{n} a c^{p} / n ≥ 0, p ≥ 0}, Σ = {a, b, c}: a) resolver la fórmula (al menos 2 pasos y 3 cadenas); b) AFD que lo reconozca.'),
         p('a) n = 0, p = 0 → a · n = 1, p = 0 → bba · n = 0, p = 1 → ac · n = 1, p = 2 → bbacc · … → ' + ok('L = {a, bba, ac, bbacc, bbbba, …}')) + dos(fig(grafo_af(e2)), tabla_af(e2, det=True))),
        ('E3', '25 %', p('Minimizar paso a paso, definir formalmente el mínimo y dar su tabla y grafo: AFD = ({1, 2}, {P, Q, R, S, T, U}, P, {R, T}, f).') + tabla_af(e3, det=True),
         h3 + dos(tabla_af(m3, det=True), fig(grafo_af(m3))) + def_af(m3)),
    ]))

    # ───────────────────────── 07/05/2022 · Práctico (y otra versión) ─────────────────────────
    misma_gramatica('E := E+E | E*E | T, T := (E) | n | F | T, F := nF | (E)F, A := a | b | λ', 'E', 'E := (EC | n | (ECX | nX, X := +E | *E | +EX | *EX, C := )', 'E', 7)
    p2 = afd_de({'A': 'BD', 'B': 'CD', 'C': 'CD', 'D': 'FE', 'E': 'EE', 'F': 'EE', 'G': 'EA'}, 'A', 'BCEF', '01')
    hp2, mp2 = minimo(p2)
    p3 = af({'D': {'0': 'D', '1': 'E', LAM: 'F'}, 'E': {'0': 'D', '1': 'EF'}, 'F': {'0': 'E', '1': 'E'}}, 'D', 'F', '01')
    dp3, hp3 = subconj_completo(p3)
    misma_gramatica('E := E+T | T | E, T := F | T*F, F := n | A, A := aA | bA', 'E', 'E := nMF | nYMF | n | nMFX | nYMFX | nX, X := +T | +TX, T := n | nY, Y := *F | *FY, F := n, M := *', 'E', 7)
    v2 = afd_de({'A': 'BD', 'B': 'CB', 'C': 'DB', 'D': 'FB', 'E': 'EF', 'F': 'FE', 'G': 'EA'}, 'A', 'BCEF', '01')
    hv2, mv2 = minimo(v2)
    v3 = af({'D': {'1': 'DE', LAM: 'F'}, 'E': {'0': 'DE', '1': 'F'}, 'F': {'0': 'E', '1': 'E'}}, 'D', 'F', '01')
    dv3, hv3 = subconj_completo(v3)
    X.append(dict(t='07/05/2022 · Práctico · Tema A', sub='Primer parcial práctico · tres ejercicios', q=[
        ('E1', '30 %', p('G = ({*, +, (, ), n, a, b}, {E, T, A, F}, E, P), P = {E := E+E | E*E | T, T := (E) | n | F | T, F := nF | (E)F, A := a | b | λ}. a) Gramática limpia. b) Bien formada. c) Eliminar la recursividad por izquierda. d) Forma normal de Greibach.'),
         p('a) Innecesaria: T := T. Superfluo: F (F := nF | (E)F nunca termina) → se va T := F. Inaccesibles: A, y con él los terminales a y b.', ok('G\' = ({*, +, (, ), n}, {E, T}, E, {E := E+E | E*E | T, T := (E) | n})'),
           'b) No hay reglas λ; redenominación E := T → E := (E) | n, y T queda inaccesible:', ok('G\'\' = ({*, +, (, ), n}, {E}, E, {E := E+E | E*E | (E) | n})'),
           'c) E := E+E | E*E (recursivas) | (E) | n:', ok('E := (E) | n | (E)X | nX, X := +E | *E | +EX | *EX'),
           'd) Todas empiezan con terminal; el «)» que queda en el medio se cambia por C := ):', ok('E := (EC | n | (ECX | nX, X := +E | *E | +EX | *EX, C := )'))),
        ('E2', '35 %', p('AFD = ({0, 1}, {A, B, C, D, E, F, G}, A, {B, C, E, F}, f): a) eliminar los no conexos; b) conjunto cociente; c) AFD mínimo.') + tabla_af(p2, det=True),
         hp2 + dos(tabla_af(mp2, det=True), fig(grafo_af(mp2)))),
        ('E3', '35 %', p('AFND-λ = ({0, 1}, {D, E, F}, D, {F}, f): a) grafo; b) T y T^{*}; c) AFD equivalente.') + tabla_af(p3),
         p('a)') + fig(grafo_af(p3)) + p('b) y c)') + hp3),
    ]))
    X.append(dict(t='Práctico · otra versión (sin fecha)', sub='La misma estructura que el del 07/05/2022, con otros datos', q=[
        ('E1', '30 %', p('G = ({*, +, n, a, b}, {E, T, A, F}, E, P), P = {E := E+T | T | E, T := F | T*F, F := n | A, A := aA | bA}: a) limpia, con pasos; b) bien formada; c) sin recursividad por izquierda; d) FNG.'),
         p('a) Innecesaria E := E. Superfluo: A (A := aA | bA nunca termina) → se va F := A; a y b quedan sin usar.', ok('G\' = ({*, +, n}, {E, T, F}, E, {E := E+T | T, T := F | T*F, F := n})'),
           'b) Redenominaciones: T := F da T := n; E := T da E := T*F | n.', ok('G\'\' = ({*, +, n}, {E, T, F}, E, {E := E+T | T*F | n, T := T*F | n, F := n})'),
           'c) ' + ok('E := T*F | n | T*FX | nX, X := +T | +TX, T := n | nY, Y := *F | *FY, F := n'),
           'd) En E se reemplaza la T del principio por n | nY y el * del medio por M := *:', ok('E := nMF | nYMF | n | nMFX | nYMFX | nX, X := +T | +TX, T := n | nY, Y := *F | *FY, F := n, M := *'))),
        ('E2', '35 %', p('AFD = ({0, 1}, {A, …, G}, A, {B, C, E, F}, f): no conexos, conjunto cociente y mínimo.') + tabla_af(v2, det=True),
         hv2 + dos(tabla_af(mv2, det=True), fig(grafo_af(mv2)))),
        ('E3', '35 %', p('AFND-λ = ({0, 1}, {D, E, F}, D, {F}, f): grafo, T y T^{*}, AFD equivalente con pasos.') + tabla_af(v3),
         fig(grafo_af(v3)) + hv3),
    ]))

    # ───────────────────────── Sin fecha · práctico corto ─────────────────────────
    s1 = af({'s': {'1': 'tu', LAM: 't'}, 't': {'0': 't', LAM: 'v'}, 'u': {'0': 's', '1': 'su'}, 'v': {}}, 's', 'u', '01')
    ds1, hs1 = subconj_completo(s1)
    X.append(dict(t='Práctico (sin fecha)', sub='Dos ejercicios del 1º parcial (las otras partes de la hoja eran del 2º parcial)', q=[
        ('E1', '25 %', p('AFND-λ = ({0, 1}, {s, t, u, v}, s, {u}, f): a) T y T^{*}; b) AFD equivalente; c) definir formalmente el AFD.') + tabla_af(s1),
         hs1 + def_af(ds1)),
        ('E2', '30 %', p('G = ({a, c, m, n}, {A, X, P, D}, A, P), P = {A := aXa, X := cXc | mPm | X | a, P := c | m | a, D := a | ma}: a) clasificar según Chomsky; b) gramática limpia (innecesarias, inaccesibles, superfluos).'),
         p('a) ' + ok('Tipo 2') + ' (independiente del contexto): un no terminal a la izquierda, pero X := cXc no es regular.',
           'b) Innecesaria: X := X. Inaccesibles: D y el terminal n. Superfluos: ninguno.', ok('G\' = ({a, c, m}, {A, X, P}, A, {A := aXa, X := cXc | mPm | a, P := c | m | a})'))),
    ]))

    # ───────────────────────── Formato viejo · práctico y teórico ─────────────────────────
    l2 = misma_gramatica('S := AB | ba, A := aaab | Cba, B := a | b, C := b | ab, D := Fa, E := a | b, F := Fa | aFb', 'S', 'S := aUUVB | bVUB | aVVUB | bU, B := a | b, U := a, V := b', 'S', 8)
    f3 = afd_de({'q0': ['q1', '-', '-', '-'], 'q1': ['q2', 'q3', 'q4', '-'], 'q2': ['-', 'q3', 'q4', '-'], 'q3': ['-', 'q3', 'q4', '-'], 'q4': ['-', '-', 'q4', 'q5'], 'q5': ['-', '-', '-', 'q5']}, 'q0', ['q5'], 'ABCD')
    igual_a_er(f3, r'(A|AA)B*C+D+', 7)
    X.append(dict(t='Práctico (formato viejo, sin fecha)', sub='Primer parcial práctico · tres ejercicios', q=[
        ('E1', '60 %', p('Gramáticas con Σ_{N} = {S, A, B, C, D, E, F}, Σ_{T} = {a, b} y S axioma:') + ul('G1: S := Aa | bB, Aa := Ca | ba, bB := bbb | ab, Ca := aa | ba', 'G2: S := AB | ba, A := aaab | Cba, B := a | b, C := b | ab, D := Fa, E := a | b, F := Fa | aFb',
                                                                                                 'G3: S := bA | aB, A := a | b, B := b | aC, C := b | aD, D := a | b', 'G4: S := λ | bA, abC := a | b, bA := λ | abC | B, B := aabb | bA')
         + p('a) Clasificarlas (10 %). b) El lenguaje de la tipo 0 por derivaciones, por enumeración (15 %). c) De la tipo 2, la gramática limpia y su definición formal (15 %). d) Tres árboles sintácticos (10 %). e) FNG de la obtenida en c) (10 %).'),
         p('a) G1 ' + ok('tipo 1') + ' (Aa := Ca: el contexto «a» se conserva) · G2 ' + ok('tipo 2') + ' · G3 ' + ok('tipo 3') + ' (regular por derecha) · G4 ' + ok('tipo 0') + ' (abC := a acorta la cadena y bA := λ borra).',
           'b) S ⇒ λ · S ⇒ bA ⇒ λ · S ⇒ bA ⇒ abC ⇒ a · S ⇒ bA ⇒ abC ⇒ b · S ⇒ bA ⇒ B ⇒ aabb (B ⇒ bA vuelve al principio) → ' + ok('L(G4) = {λ, a, b, aabb}'),
           'c) F es superfluo (F := Fa | aFb nunca termina) y con él D (D := Fa); E es inaccesible.', ok('G2\' = ({a, b}, {S, A, B, C}, S, {S := AB | ba, A := aaab | Cba, B := a | b, C := b | ab})'),
           'Genera ' + ok('{' + ', '.join(l2) + '}') + '.', 'd) Tres árboles:')
         + dos(fig(arbol(('S', [('A', ['a', 'a', 'a', 'b']), ('B', ['a'])]))), fig(arbol(('S', [('A', [('C', ['b']), 'b', 'a']), ('B', ['b'])]))), fig(arbol(('S', [('A', [('C', ['a', 'b']), 'b', 'a']), ('B', ['a'])]))))
         + p('e) Se reemplaza A en S := AB (A := aaab | Cba, y C := b | ab) y los terminales del medio por U := a y V := b:', ok('S := aUUVB | bVUB | aVVUB | bU, B := a | b, U := a, V := b') + ' (A y C quedan inaccesibles).')),
        ('E2', '15 %', p('El lenguaje de la expresión regular a^{*}(bb)^{*}c, Σ = {a, b, c}, con al menos 4 pasos.'),
         p('a^{*}(bb)^{*}c = {a^{n}(bb)^{m}c / n, m ≥ 0}: n = m = 0 → c · n = 1, m = 0 → ac · n = 0, m = 1 → bbc · n = 2, m = 1 → aabbc → ' + ok('L = {c, ac, bbc, aac, abbc, aabbc, bbbbc, …}'))),
        ('E3', '25 %', p('F = {A^{r} B^{s} C^{n} D^{p} / r ∈ {1, 2}, n ≥ 1, s ≥ 0, p > 0}, Σ = {A, B, C, D}: a) AFD (grafo); b) definirlo formalmente.'),
         dos(fig(grafo_af(f3)), tabla_af(f3, det=True)) + def_af(f3)),
    ]))
    X.append(dict(t='Teórico T1 (formato viejo, sin fecha)', sub='Primer parcial teórico · 10 preguntas', q=[
        ('1', '', p('Escribí en símbolos el lenguaje generado por una gramática.'), p(ok('L(G) = {α ∈ Σ_{T}^{*} / S ⇒^{*} α}'))),
        ('2', '', p('Una palabra α derivable desde el axioma es forma sentencial si: a) α ∈ Σ_{t}^{*} b) α ∈ Σ_{n}^{*} c) α ∈ (Σ_{t} ∪ Σ_{n})^{*} d) α ∈ (Σ_{t} ∩ Σ_{n})^{*}'),
         p(ok('c)') + ': puede tener terminales y no terminales mezclados. Si solo tiene terminales es, además, una sentencia.')),
        ('3', '', p('Definí la FNG (estructura de las reglas, condiciones, procedimiento).'),
         p('Reglas A := aα (a ∈ Σ_{T}, α ∈ Σ_{N}^{*}) y S := λ. Condiciones: limpia, bien formada y sin recursividad por izquierda. Procedimiento: ordenar los no terminales, reemplazar el primer no terminal de cada regla por sus alternativas hasta que empiece con terminal, y cambiar los terminales que no van primero por no terminales nuevos (X := a).')),
        ('4', '', p('Se llama producción o regla de reescritura a … con el formato (simbología):'), p('Un par ordenado (α, β) que se escribe ' + ok('α := β') + ', con α ∈ (Σ_{T} ∪ Σ_{N})^{*} Σ_{N} (Σ_{T} ∪ Σ_{N})^{*} y β ∈ (Σ_{T} ∪ Σ_{N})^{*}: indica que α se puede reemplazar por β.')),
        ('5', '', p('Definí simbólicamente, nombrá y explicá una gramática de tipo 1.'), p('Dependiente del contexto: ' + ok('αAβ := αγβ') + ' (y S := λ), γ ∈ (Σ_{T} ∪ Σ_{N})^{+}: A se reemplaza por γ solo con α a la izquierda y β a la derecha, y las cadenas nunca se acortan.')),
        ('6', '', p('Escribí las funciones de transición y de salida de una Mealy y de una Moore.'),
         p('Mealy: f: Q × Σ_{E} → Q y g: Q × Σ_{E} → Σ_{S}. Moore: f: Q × Σ_{E} → Q y ' + ok('g: Q → Σ_{S}') + ' (la salida depende solo del estado).')),
        ('7', '', p('Escribí la configuración inicial de un AFD y explicá cada componente.'), p(ok('(q_{0}, α)') + ': q_{0} el estado inicial y α ∈ Σ^{*} la cadena entera que falta leer.')),
        ('8', '', p('Escribí y describí los componentes de un AFD traductor y de un AFD reconocedor.'),
         p('Reconocedor: AFD = (Σ, Q, q_{0}, A, f). Traductor (máquina secuencial): (Σ_{E}, Σ_{S}, Q, q_{0}, f, g); no tiene estados de aceptación, tiene alfabeto y función de salida.')),
        ('9', '', p('¿Qué significa autómata mínimo? ¿Cómo sé que es mínimo? Para minimizar, ¿qué se busca en los estados?'),
         p('Es el AFD equivalente con menos estados. Es mínimo cuando no tiene estados inaccesibles y ningún par de estados es equivalente (Q/E_{k+1} = Q/E_{k} sin juntar nada). Se buscan estados equivalentes: los que, con cualquier palabra, llevan los dos a aceptación o los dos a no aceptación.')),
        ('10', '', p('Describí formalmente lo que es un «movimiento de aceptación» de un AFD.'), p(ok('(q_{0}, α) ⊢^{*} (q, λ), q ∈ A'))),
    ]))

    # ───────────────────────── ~2017 · Teórico ─────────────────────────
    X.append(dict(t='Teórico · Temas A y B (2017)', sub='Primer examen parcial · 20 preguntas (las 7, 9, 14 y 16 valían 11 puntos; las demás, 3,5) · el Tema A tenía las mismas en otro orden', q=[
        ('1', '', p('Un AF en el que todos sus estados son accesibles desde el inicial se denomina…'), p(ok('conexo') + '.')),
        ('2', '', p('El cierre o clausura de un lenguaje: a) incluye la cadena vacía b) no la incluye c) puede incluirla d) ninguna'), p(ok('a)') + ': L^{*} = ⋃ L^{i} desde i = 0, y L^{0} = {λ}.')),
        ('3', '', p('La aplicación de varias reglas de producción para obtener una cadena se llama: a) derivación directa b) derivación c) reducción d) movimiento'), p(ok('b) derivación') + ' (⇒^{*}); con una sola regla es derivación directa.')),
        ('4', '', p('Una sentencia contiene: a) solo terminales b) terminales y no terminales c) solo no terminales d) ninguna'), p(ok('a)') + '. Con no terminales es una forma sentencial.')),
        ('5', '', p('Una gramática es ambigua cuando: a) genera distintas cadenas con el mismo árbol b) genera la misma cadena con distintos árboles c) distintas cadenas con distintos árboles d) ninguna'), p(ok('b)'))),
        ('6', '', p('¿Qué significa describir un lenguaje por comprensión?'), p('Dar la propiedad que cumplen sus palabras en vez de enumerarlas: L = {a^{n}b^{n} / n ≥ 1}.')),
        ('7', '11 puntos', p('¿Cuál es la diferencia entre una máquina de Moore y una de Mealy en relación a su función de transición?'), p('La de transición es la misma (f: Q × Σ_{E} → Q). Cambia la de salida: en Mealy depende del estado y de la entrada; en Moore, solo del estado.')),
        ('8', '', p('¿Qué máquina se usa para implementar un analizador léxico? a) AF b) MT c) AP d) ninguna'), p(ok('a) AF'))),
        ('9', '11 puntos', p('Esquematice la estructura de un compilador (etapas, fases y otros componentes).'),
         p('Etapa de <b>análisis</b>: léxico → sintáctico → semántico. Etapa de <b>síntesis</b>: generación de código intermedio → optimización → generación de código. Al costado, en todas las fases: la tabla de símbolos y el manejo (gestor) de errores.')),
        ('10', '', p('La jerarquía de Chomsky clasifica: a) los lenguajes formales b) los regulares c) las máquinas abstractas d) los naturales'), p(ok('a)'))),
        ('11', '', p('Una gramática está limpia cuando se eliminan… (explicar cada uno)'), p('Las reglas innecesarias (A := A), los símbolos inaccesibles (no se llega desde el axioma) y los superfluos (no llegan a terminales).')),
        ('12', '', p('Dada α, p es accesible desde q si: a) f^{*}(p, α) = q b) f^{*}(q, α) = p c) f^{*}(α, q) = p d) f^{*}(α, p) = q e) ninguna'), p(ok('b) f^{*}(q, α) = p'))),
        ('13', '', p('Un compilador que genera código para un procesador diferente se denomina: a) metacompilador b) decompilador c) compilador cruzado d) autocompilador'), p(ok('c) compilador cruzado'))),
        ('14', '11 puntos', p('Forma de las reglas en FNC (en símbolos).'), p(ok('A := BC o A := a') + ' (A, B, C ∈ Σ_{N}, a ∈ Σ_{T}), y S := λ.')),
        ('15', '', p('¿Por qué debe eliminarse la recursividad por izquierda en las GIC?'), p('Porque un analizador descendente entraría en un lazo infinito (expande A := Aα sin leer) y porque la FNG no la admite.')),
        ('16', '11 puntos', p('Producciones de una gramática tipo 1 (en símbolos).'), p(ok('αAβ := αγβ') + ', γ ∈ (Σ_{T} ∪ Σ_{N})^{+}, y S := λ.')),
        ('17', '', p('¿Qué condiciones están presentes en los autómatas no deterministas? a) único próximo estado b) más de un próximo estado para cada estado y entrada c) transición sin leer d) transita solo si lee'), p(ok('b) y c)'))),
        ('18', '', p('La función de transición a palabras de un AFD es: a) f^{*}: Q × Σ_{S}^{*} → Q b) f^{*}: Q × Σ_{E}^{*} → Q c) f^{*}: Q × Σ_{E}^{+} → Q'), p(ok('b)') + ' (incluye λ: f^{*}(q, λ) = q).')),
        ('19', '', p('Configuración inicial y de aceptación de un AFD en símbolos.'), p('Inicial: ' + ok('(q_{0}, α)') + ' · de aceptación: ' + ok('(q, λ) con q ∈ A'))),
        ('20', '', p('Todo AFDB tiene un AFD equivalente (V/F).'), p(ok('Verdadero') + ': moverse a los dos lados no agrega poder; reconocen los mismos lenguajes (regulares).')),
    ]))
    return X


F = lambda s: '1º parcial · ' + s
QUIZ = [
    quiz('vf', 'Dado un AFND con |Q| = 3, en la minimización puede ocurrir que Q/E_{0} = Q/E_{1}.', [['Verdadero', True], ['Falso', False]],
         'Pasa cuando los estados de cada clase van, con cada símbolo, a la misma clase: la primera pasada no separa nada y el mínimo tiene 2 estados.', F('08/10/2024')),
    quiz('una', 'Un AFND está en N con la cadena yzx y el cabezal en la posición 2; lee el símbolo y pasa a Q y a M. ¿Cuál es la transición?',
         [['f(N, z) = {Q, M}', True], ['f(N, y) = {Q, M}', False], ['f(N, x) = {Q, M}', False], ['f(N, zx) = {Q, M}', False]],
         'En la posición 2 está la z (la y ya se leyó). Los movimientos son (N, zx) ⊢ (Q, x) y (N, zx) ⊢ (M, x).', F('08/10/2024')),
    quiz('una', '¿Son iguales los lenguajes de las expresiones regulares R_{1} = ba(b^{*}a + b)a y R_{2} = b(ab + ab^{*}a)^{*}a?',
         [['No: R_{2} genera ba y R_{1} no', True], ['Sí, generan lo mismo', False], ['No: R_{1} genera ba y R_{2} no', False], ['Sí, las dos empiezan con b y terminan con a', False]],
         'Con la estrella 0 veces, R_{2} da ba. Las cadenas de R_{1} tienen largo 4 o más: las más cortas son baaa y baba.', F('08/10/2024')),
    quiz('varias', 'En un AFND-λ con Σ = {x, y, z} y estados q_{0} a q_{3}, ¿cuáles de estos movimientos podrían ser válidos?',
         [['(q_{2}, xyxyzx) ⊢ (q_{2}, xyxyzx)', True], ['(q_{0}, xyxy) ⊢ (q_{1}, yxy) y (q_{0}, xyxy) ⊢ (q_{2}, yxy)', True], ['(q_{3}, xyxyzx) ⊢ (q_{3}, xyxyzx) y (q_{3}, xyxyzx) ⊢ (q_{2}, xyxyzx)', True],
          ['(q_{2}, xyxyzx) ⊢ (q_{1}, xyzx)', False], ['(q_{0}, xyxyzx) ⊢ (q_{2}, xyxyz)', False]],
         'Un movimiento consume un símbolo (por la izquierda) o ninguno si es una transición λ. Consumir dos, o leer desde la derecha, no es un movimiento.', F('11/05/2024 · Tema A')),
    quiz('una', '¿Cómo se denomina la función f^{*}(q, β) = p, con p, q ∈ Q y β ∈ Σ_{E}^{*}?',
         [['Función de transición extendida a palabras', True], ['Función de salida', False], ['Clausura de la función de transición λ', False], ['Función de movimiento', False]],
         'Desde q, leyendo toda la palabra β, el autómata termina en p: f^{*}(q, λ) = q y f^{*}(q, aβ) = f^{*}(f(q, a), β).', F('11/05/2024')),
    quiz('una', 'G = ({a, b}, {A, B, C}, A, P), P = {A := BC | C, B := aBA | Ca | λ, C := Ca | b}. Para eliminar la regla no generativa B := λ, ¿qué producciones se agregan?',
         [['A := C, B := aA', True], ['A := C | λ, B := aA | a', False], ['B := aB', False], ['No se agrega nada: alcanza con borrarla', False]],
         'Donde aparece B se agrega la variante sin B: A := BC da A := C y B := aBA da B := aA. B no es el axioma, así que no queda ninguna λ.', F('11/05/2024 · Tema A')),
    quiz('una', 'En la misma gramática, B := aBA pasada a forma normal de Chomsky queda:',
         [['B := MA, M := YB, Y := a', True], ['B := Ma, M := YB, Y := a', False], ['B := aM, M := BA', False], ['B := YBA, Y := a', False]],
         'En FNC las reglas son A := BC o A := a: Y := a reemplaza al terminal y M := YB parte la regla en dos.', F('11/05/2024 · Tema A')),
    quiz('vf', 'Si una palabra generada por una gramática puede derivarse por caminos distintos, entonces es ambigua.', [['Verdadero', False], ['Falso', True]],
         'Casi toda palabra tiene varias derivaciones con el mismo árbol. Es ambigua cuando tiene más de un árbol (o más de una derivación por izquierda).', F('simulacro 14/02/2024')),
    quiz('una', '¿Una gramática con reglas recursivas puede estar a la vez en forma normal de Chomsky (FNC) y de Greibach (FNG)?',
         [['No: para estar en las dos, todas sus reglas tendrían que ser A := a', True], ['Sí, si la recursividad es por derecha', False], ['Sí, siempre que esté limpia', False], ['Solo si no tiene reglas λ', False]],
         'La FNC pide A := BC o A := a; la FNG, A := aα. Lo único que cumple las dos es A := a, y así no hay recursividad.', F('simulacro 14/02/2024')),
    quiz('una', 'P = {S := 0A | 1 | 12C, A := 01X | 0, B := 0B | 12, C := 2, X := 1}. ¿En qué forma normal está la gramática?',
         [['En ninguna', True], ['Forma normal de Greibach', False], ['Forma normal de Chomsky', False], ['En las dos', False]],
         'No es FNC (S := 0A) ni FNG (S := 12C, A := 01X y B := 12 tienen terminales después del primero).', F('simulacro 14/02/2024')),
    quiz('vf', 'En los árboles de derivación de una gramática en forma normal de Chomsky, ningún nodo tiene más de dos hijos.', [['Verdadero', True], ['Falso', False]],
         'Las reglas son A := BC (dos hijos) o A := a (uno).', F('simulacro 14/02/2024')),
    quiz('una', 'Al compilar, el compilador informa «error: suma de cadena y número». ¿Qué tipo de error es?',
         [['Semántico', True], ['Lexicográfico', False], ['Sintáctico', False], ['De ejecución', False], ['Aritmético', False]],
         'La sentencia está bien formada, pero los tipos no son compatibles: lo detecta el análisis semántico.', F('13/05/2023')),
    quiz('una', 'Al pasar de AFND-λ a AFD, si el lenguaje reconocido tiene la palabra vacía λ, el estado inicial del AFD:',
         [['Tiene que ser también de aceptación', True], ['No puede tener transiciones', False], ['Tiene que ser el pozo', False], ['Tiene que tener un lazo λ', False]],
         'T^{*} del estado inicial contiene un estado de aceptación, así que el conjunto inicial del AFD es de aceptación.', F('13/05/2023 · clave de la cátedra')),
    quiz('vf', 'Para todo AFND existe un AFND-λ equivalente.', [['Verdadero', True], ['Falso', False]],
         'Todo AFND ya es un AFND-λ: basta con que f(q, λ) sea vacía (o las transiciones λ reflexivas).', F('13/05/2023 · clave de la cátedra')),
    quiz('una', 'En la minimización de un AFD, ¿qué contiene el conjunto cociente Q/E_{0}?',
         [['Dos clases: los estados de aceptación y los que no lo son', True], ['Una clase por estado', False], ['Los estados inaccesibles', False], ['Los estados que tienen transición con λ', False]],
         'Q/E_{0} = {A, Q − A}: con la palabra vacía solo se distingue si el estado acepta o no.', F('13/05/2023 · clave de la cátedra')),
    quiz('vf', '«A veces no es posible convertir un AFND en un AFD.»', [['Verdadero', False], ['Falso', True]],
         'Siempre se puede con la construcción de subconjuntos: AFND y AFD reconocen la misma clase de lenguajes, los regulares.', F('18/02/2023')),
    quiz('una', 'Las reglas S := aSb | bSa | λ corresponden a una gramática…',
         [['Tipo 2: la reconoce un autómata con pila, no un AF', True], ['Tipo 3: la reconoce un AFD', False], ['Tipo 3: la reconoce un AFND pero no un AFD', False], ['Tipo 1: hace falta un ALA', False]],
         'Un no terminal a la izquierda y λ solo en el axioma. Genera, entre otras, a^{n}b^{n}: hay que contar, y eso no lo hace un autómata finito.', F('18/02/2023')),
    quiz('una', 'Una máquina de Mealy, ¿puede dar una salida más larga que la entrada?',
         [['No: emite exactamente un símbolo por cada símbolo que lee', True], ['Sí, si tiene más estados que símbolos de entrada', False], ['Sí, cuando el alfabeto de salida es más grande', False], ['Solo si se la pasa a Moore', False]],
         'Su función de salida es g: Q × Σ_{E} → Σ_{S}: un símbolo de salida por cada uno de entrada.', F('18/02/2023')),
    quiz('una', '¿Qué relación hay entre el alfabeto de entrada y el de cinta de un AFDB?',
         [['Γ = Σ_{E} ∪ {├, ┤}', True], ['Γ = Σ_{E}', False], ['Γ = Σ_{E} ∪ {b̂}', False], ['Γ ∩ Σ_{E} = ∅', False]],
         'La cinta del AFDB tiene la cadena entre los marcadores de inicio y fin.', F('ciclo 2022 · turno unificado')),
    quiz('una', '¿Al terminar qué fase se considera que el programa fuente está bien escrito?',
         [['El análisis semántico (fin de la etapa de análisis)', True], ['El análisis léxico', False], ['El análisis sintáctico', False], ['La generación de código intermedio', False]],
         'Léxico, sintáctico y semántico forman la etapa de análisis; al terminar el semántico se sabe que el fuente es correcto.', F('ciclo 2022 · turno unificado')),
    quiz('vf', '«Si un lenguaje L tiene infinitas palabras, entonces no es regular.»', [['Verdadero', False], ['Falso', True]],
         'Hay lenguajes regulares infinitos, como a^{*} o (0 + 1)^{*}.', F('14/09/2022')),
    quiz('vf', 'Existe un AFD en cuya minimización |Q/E_{k}| = s y |Q/E_{k+1}| = p con p &lt; s.', [['Verdadero', False], ['Falso', True]],
         'Cada paso solo parte clases: la cantidad de clases nunca baja.', F('14/09/2022')),
    quiz('una', '¿Son iguales R_{1} = (1^{*} + 1)0 y R_{2} = (1^{*})0 + 1?',
         [['No: R_{2} tiene la palabra 1, que no termina en 0', True], ['Sí: 1^{*} ya incluye al 1', False], ['No: R_{1} tiene la palabra vacía', False], ['Sí, las dos son regulares', False]],
         'R_{1} = 1^{*}0 y R_{2} = 1^{*}0 + 1. Las dos se corresponden con gramáticas tipo 3, pero no generan lo mismo.', F('14/09/2022')),
    quiz('una', 'Una palabra α derivable desde el axioma es forma sentencial si:',
         [['α ∈ (Σ_{T} ∪ Σ_{N})^{*}', True], ['α ∈ Σ_{T}^{*}', False], ['α ∈ Σ_{N}^{*}', False], ['α ∈ (Σ_{T} ∩ Σ_{N})^{*}', False]],
         'Puede mezclar terminales y no terminales. Si tiene solo terminales es una sentencia.', F('teórico T1')),
    quiz('una', 'El cierre o clausura de un lenguaje…', [['incluye la cadena vacía', True], ['no incluye la cadena vacía', False], ['puede incluirla o no', False], ['ninguna de las anteriores', False]],
         'L^{*} une todas las potencias desde L^{0} = {λ}.', F('2017')),
    quiz('una', 'Una gramática es ambigua cuando…', [['genera la misma cadena con distintos árboles de derivación', True], ['genera distintas cadenas con el mismo árbol', False], ['genera distintas cadenas con distintos árboles', False], ['tiene recursividad por izquierda', False]],
         'Basta con una cadena que tenga dos árboles (o dos derivaciones por izquierda) distintos.', F('2017')),
    quiz('una', 'Dada α, en un autómata finito el estado p es accesible desde q si…', [['f^{*}(q, α) = p', True], ['f^{*}(p, α) = q', False], ['f^{*}(α, q) = p', False], ['f^{*}(α, p) = q', False]],
         'Desde q, leyendo α, se llega a p.', F('2017')),
    quiz('una', 'Un compilador que genera código para un procesador distinto del que lo ejecuta se llama…', [['compilador cruzado', True], ['metacompilador', False], ['decompilador', False], ['autocompilador', False]],
         'El metacompilador genera compiladores; el decompilador va de objeto a fuente.', F('2017')),
    quiz('varias', '¿Qué condiciones están presentes en los autómatas finitos no deterministas?', [['Más de un próximo estado para un estado y una entrada', True], ['Transiciones sin leer (λ)', True], ['Un único próximo estado', False], ['Transita solo si lee', False]],
         'El AFND puede ir a varios estados con el mismo símbolo, y el AFND-λ además se mueve sin leer.', F('2017')),
    quiz('vf', 'Todo AFDB tiene un AFD equivalente.', [['Verdadero', True], ['Falso', False]], 'Mover el cabezal a los dos lados no agrega poder: reconocen los lenguajes regulares.', F('2017')),
]
