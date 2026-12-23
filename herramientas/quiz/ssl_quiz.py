# Sintaxis y Semántica de los Lenguajes (13): arma, con los cuestionarios del campus (ssl_datos_p1.py y ssl_datos_p2.py),
#  1) herramientas/cuestionarios-ssl/preguntas.json, con el que herramientas/cuestionarios-back/generar.py arma los PDF de la
#     sección Cuestionarios (uno por unidad, con el estilo de la revisión del campus), y
#  2) los quiz de cada parcial: quiz/ssl-1er-parcial.json (U1 a U4), quiz/ssl-2do-parcial.json (U5 a U7) y quiz/ssl-tpi.json
#     (la evaluación individual del TPI con JFLAP). A los de los parciales se les suma la sección «Parciales anteriores»
#     (las preguntas de teoría de las fotos, de ssl_parciales_p1.py y ssl_parciales_p2.py), y quiz/ssl-final.json junta las
#     de los finales (ssl_parciales_final.py).
# Las figuras de la cátedra están en quiz/img/ssl/ (son las de las preguntas; las tablas se pasaron a texto).
# Uso, desde la raíz:  python3 herramientas/quiz/ssl_quiz.py
#   y después:          python3 herramientas/cuestionarios-back/generar.py --fuente CARPETA_OPEN_SANS --datos herramientas/cuestionarios-ssl/preguntas.json
import glob, html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import ssl_datos_p1 as P1, ssl_datos_p2 as P2
import ssl_parciales_p1 as PP1, ssl_parciales_p2 as PP2, ssl_parciales_final as PFIN   # preguntas de los parciales y finales anteriores

UNIDADES = {
    'U1': ('Informática teórica', 'informatica-teorica', 'Máquinas abstractas, jerarquía de Chomsky, compiladores e intérpretes y sus fases.'),
    'U2': ('Lingüística matemática', 'linguistica-matematica', 'Alfabetos, palabras y lenguajes, gramáticas y su tipo, limpieza, formas normales y expresiones regulares.'),
    'U3': ('AFD y máquinas secuenciales', 'afd-maquinas-secuenciales', 'Mealy y Moore, autómatas finitos deterministas y bidireccionales, configuraciones y minimización.'),
    'U4': ('Autómatas finitos no deterministas', 'afnd', 'AFND y AFND-λ, paso a AFD por subconjuntos, T y T* y gramáticas isomorfas.'),
    'U5': ('Autómata con pila', 'automata-con-pila', 'AP determinista y no determinista, aceptación, tablas operativas y analizadores sintácticos descendente y ascendente.'),
    'U6': ('ALA y máquina de Turing', 'ala-maquina-de-turing', 'Autómata linealmente acotado, máquina de Turing, qué hace cada máquina y complejidad.'),
    'U7': ('Semántica', 'semantica', 'Especificación natural y formal, gramáticas atribuidas y atributos sintetizados, heredados, estáticos y dinámicos.'),
}

def imagen(nombre):
    f = glob.glob(os.path.join(RAIZ, 'quiz', 'img', 'ssl', nombre + '.*'))
    if len(f) != 1: raise SystemExit(f'No encuentro la imagen {nombre}')
    return 'quiz/img/ssl/' + os.path.basename(f[0])

def h(s):
    """Texto plano → HTML: escapa y convierte ^{x} en exponente y _{x} en subíndice."""
    s = html.escape(s, quote=False)
    s = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', s)
    return re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', s)

def tabla(filas):
    cab, *resto = filas
    t = '<tr>' + ''.join(f'<th>{h(c)}</th>' for c in cab) + '</tr>'
    t += ''.join('<tr>' + ''.join(f'<td>{h(c)}</td>' for c in f) + '</tr>' for f in resto)
    return f'<div class="qz-tabla"><table class="t">{t}</table></div>'

def opcion(o):
    if isinstance(o, str): return h(o)
    s = h(o['t']) if o.get('t') else ''
    if o.get('tabla'): s += tabla(o['tabla'])
    if o.get('img'): s += f'<img src="{imagen(o["img"])}" alt="" style="display:block;max-width:100%;max-height:150px;background:#fff;border-radius:6px">'
    return s

def enunciado(q):
    s = h(q['en'])
    for t in ([q['tabla']] if q.get('tabla') else []) + q.get('tablas', []): s += tabla(t)
    return s

def filas(q):
    return [{'t': f[0], 'r': f[1], 'ok': f[2] if len(f) > 2 else f[1]} for f in q['filas']]

ESTADO = {'C': 'Correcta', 'P': 'Parcialmente correcta', 'I': 'Incorrecta'}

def estado(q):
    if q.get('est'): return q['est']
    if q['t'] == 'filas': return 'C' if all(f['r'] == f['ok'] for f in filas(q)) else 'I'
    return 'C' if sorted(q['m']) == sorted(q['ok']) else 'I'

# ---------- 1) Los cuestionarios en PDF ----------
def cuestionarios(preguntas, intentos):
    salida = []
    for u, (titulo, slug, _) in UNIDADES.items():
        vistas, ps = set(), []
        for q in [q for q in preguntas if q['u'] == u]:
            if q['k'] in vistas: continue
            vistas.add(q['k'])
            est = estado(q)
            p = {'origen': '2024', 'intento': q['i'], 'en': enunciado(q), 'estado': ESTADO[est],
                 'puntos': [q.get('pts', 1.0 if est == 'C' else 0.0), 1.0], 'ex': h(q['ex'])}
            for k in ('img', 'img2'):
                if q.get(k): p[k] = imagen(q[k])
            if q.get('codigo'): p['codigo'] = q['codigo']
            if q.get('ojo'): p['ojo'] = h(q['ojo'])
            if q['t'] == 'filas':
                p['filas'] = [{k: h(v) for k, v in f.items()} for f in filas(q)]
                p.update(varias=False, vf=False, op=[], marcadas=[], ok=[])
            else:
                vf = q['t'] == 'vf'
                p.update(varias=q['t'] == 'varias', vf=vf, op=['Verdadero', 'Falso'] if vf else [opcion(o) for o in q['op']], marcadas=q['m'], ok=q['ok'])
            ps.append(p)
        n = u[1]
        salida.append({'n': u, 'archivo': f'cuestionario-u{n}-{slug}.pdf', 'titulo': f'U{n} · {titulo}', 'unidad': '1º Parcial' if int(n) <= 4 else '2º Parcial',
                       'intentos': [{'n': i, 'fecha': f, 'nota': nota, 'preguntas': cant} for i, f, nota, cant in intentos[u]], 'intento': None, 'otro': None, 'preguntas': ps})
    return {'materia': 'Sintaxis y Semántica de los Lenguajes', 'destino': 'material/sintaxis-y-semantica-de-los-lenguajes/cuestionarios', 'html': True, 'cuestionarios': salida}

# ---------- 2) Los quiz ----------
def al_quiz(q):
    fuente = f'Cuestionario {q["u"]} · 2024'
    mal = q.get('ojo') if q.get('ojo') and 'marcar de más no descontaba' not in q['ojo'] else None
    base = {'fuente': fuente, 'ex': h(q['ex'])}
    if mal: base['mal'] = h(mal)
    if q.get('quiz'):
        out = []
        for z in q['quiz']:
            d = dict(base, tipo=z['tipo'], en=h(z['en']))
            if z['tipo'] == 'escribir': d.update(resp=z['resp'], ph=z.get('ph', 'Tu respuesta'))
            elif z['tipo'] == 'modelo': d['modelo'] = h(z['modelo'])
            else: d['op'] = [[h(t), v] for t, v in z['op']]
            out.append(d)
        return out
    d = dict(base, en=enunciado(q))
    if q.get('img'): d['img'] = imagen(q['img'])
    if q.get('img2'): d['en'] += f'<img class="qz-img" src="{imagen(q["img2"])}" alt="">'
    if q.get('codigo'): d['code'] = '\n'.join(q['codigo'])
    if q['t'] == 'filas':
        fs = filas(q)
        if len(fs) < 2: raise SystemExit(f'{q["k"]}: una fila sola necesita "quiz"')
        opciones = q.get('opciones') or list(dict.fromkeys([f['ok'] for f in fs] + [f['r'] for f in fs if f['r'] != f['ok']]))
        out = []
        for f in fs:
            if f['ok'] not in opciones: raise SystemExit(f'{q["k"]}: «{f["ok"]}» no está entre las opciones')
            out.append(dict(d, tipo='una', en=d['en'] + f'<p><b>{h(f["t"]) or "…"}</b></p>', op=[[h(o), o == f['ok']] for o in opciones]))
        return out
    if q['t'] == 'vf':
        return [dict(d, tipo='vf', op=[['Verdadero', q['ok'] == [0]], ['Falso', q['ok'] == [1]]])]
    return [dict(d, tipo='varias' if len(q['ok']) > 1 or q['t'] == 'varias' else 'una', op=[[opcion(o), i in q['ok']] for i, o in enumerate(q['op'])])]

TPI = [
    dict(tipo='varias', en='En la simulación de un autómata con pila en JFLAP (marque las correctas):',
         op=[['JFLAP no permite usar el paso a paso para comprobar la aceptación o el rechazo de una cadena por un autómata con pila.', False],
             ['La simbología que usa JFLAP en los rótulos de las transiciones del autómata con pila es distinta de la usada en clase.', True],
             ['JFLAP permite configurar un autómata con pila que acepte una cadena al llegar al estado de aceptación, aunque la pila no esté vacía, habiendo terminado de leer la cadena.', True]],
         ex='JFLAP simula paso a paso (Step) y deja elegir si el AP acepta por estado final o por pila vacía. Sus rótulos se escriben «a, b; c» (lee a, desapila b, apila c), y lo que se apila queda con el tope a la izquierda, al revés que en clase.'),
    dict(tipo='varias', en='¿Cuáles son los modos de ejecución o de prueba de JFLAP?', op=[['Paso a paso', True], ['Corrida rápida', True], ['Corrida múltiple', True], ['Corrida lenta', False]],
         ex='En el menú Input están Step (paso a paso), Fast Run (corrida rápida) y Multiple Run (varias cadenas a la vez). No hay «corrida lenta».'),
    dict(tipo='una', en='En la simulación paso a paso de JFLAP, ¿con qué botón se ve el detalle de las configuraciones que llevaron a la configuración elegida?', op=[['Step', False], ['Thaw', False], ['Trace', True]],
         ex='Trace muestra el camino de configuraciones. Step avanza un paso, y Freeze y Thaw congelan y descongelan una configuración.'),
    dict(tipo='varias', en='El simulador JFLAP:', op=[['Permite colocar más de un estado de aceptación en un AFD.', True], ['Permite cambiar el nombre de un estado.', True], ['Permite cambiar el color de un estado.', False],
                                                  ['No permite realizar transiciones desde un estado de aceptación.', False], ['Permite realizar transiciones desde un estado de aceptación.', True]],
         ex='Se pueden marcar varios estados como finales, renombrarlos (Set Name) y sacar transiciones de un estado final, como en cualquier autómata. El color no se elige.'),
    dict(tipo='una', en='Para instalar JFLAP en su computadora, debe:', op=[['Descargarlo en forma gratuita desde www.jflap.org: es un ejecutable .JAR y también hace falta instalar Java.', True],
                                                                           ['Comprarlo en www.jflap.com: es un .JAR y no hace falta instalar nada más.', False], ['Descargarlo gratis desde www.jflap.org: es un ejecutable .JFF y también hace falta Java.', False]],
         ex='JFLAP es gratuito y es un .jar, así que necesita Java. .jff es la extensión de los archivos de autómatas que guarda.'),
    dict(tipo='varias', en='Al minimizar con JFLAP:', op=[['Lo primero que muestra es la primera partición de estados: los no finales y los finales, agrupados en un nodo cada uno.', True],
                                                       ['Solamente al terminar la minimización se pueden ver los grupos haciendo clic en cada nodo.', False], ['En el menú Convert, la única opción es la minimización.', False]],
         ex='El árbol arranca con dos hijos (finales y no finales) y en cualquier momento, al tocar un nodo, se marcan sus estados. Convert también pasa de AFND a AFD, a gramática y a expresión regular.'),
    dict(tipo='varias', en='En JFLAP, con un autómata finito hecho, al elegir «Convert → Minimize DFA»:', op=[['JFLAP devuelve directamente el grafo mínimo.', False], ['Se abre un panel a la derecha con un árbol de estados.', True],
                                                                                                         ['Se destacan solo los estados finales y no finales del autómata mínimo.', False], ['JFLAP abre un panel que permite graficar el autómata mínimo.', True]],
         ex='La ventana se divide: a la izquierda el AFD y a la derecha el árbol de grupos de estados. Al terminar de separar (Finish), abre el autómata mínimo con sus estados para completar las transiciones.'),
    dict(tipo='varias', en='En el TPI 2024 (Autómatas finitos no deterministas, con JFLAP), ¿qué tareas se pidieron?', practica=True,
         op=[['Formar T y T* y pasar el AFND-λ a un AFD paso a paso', True], ['Obtener la gramática regular a partir del AFD', True], ['Comprobar con JFLAP que el AFND y el AFD aceptan las mismas palabras', True],
             ['Calcular la complejidad de una máquina de Turing', False], ['Diseñar un autómata con pila que reconozca palíndromos', False]],
         ex='El TPI parte del AFND-λ asignado al grupo: T y T*, AFD equivalente, definición formal, grafo y tabla, gramática, comprobación en JFLAP, árbol de descripciones instantáneas y configuraciones inicial y final.'),
]

GLOSARIO = [
    dict(t='AF y AFD', sig='Autómata Finito (Determinista)', que='Lee la cadena de izquierda a derecha y cambia de estado; en el determinista, para cada estado y símbolo hay un solo estado siguiente: f : Q × Σ → Q. Reconoce lenguajes regulares.', re=r'\bAFD?\b|autómatas? finitos?'),
    dict(t='AFND', sig='Autómata Finito No Determinista', que='Para un estado y un símbolo puede haber varios estados siguientes: f : Q × Σ → P(Q). El AFND-λ además se mueve sin leer.', re=r'AFND|no determinista|no determinismo'),
    dict(t='AFDB', sig='Autómata Finito Determinista Bidireccional', que='Mueve el cabezal a izquierda o derecha (I, D, N) sobre una cinta acotada por ├ y ┤, sin escribir. Reconoce lo mismo que el AFD.', re=r'AFDB|AFB\b|bidireccional'),
    dict(t='Autómata con pila', sig='AP', que='Autómata finito con una pila (memoria LIFO) con # en el fondo. Reconoce los lenguajes independientes del contexto (tipo 2).', re=r'\bAPN?D?\b|autómatas? con pila|\bpila\b', i=True),
    dict(t='ALA', sig='Autómata Linealmente Acotado', que='Lee y escribe sobre su cinta, acotada por ├ y ┤, y mueve el cabezal a los dos lados. Reconoce los dependientes del contexto (tipo 1).', re=r'\bALA\b|linealmente acotado', i=True),
    dict(t='Máquina de Turing', sig='MT', que='Cinta ilimitada en la que lee, escribe y se mueve a los dos lados. Reconoce los estructurados por frases (tipo 0).', re=r'\bMTG?\b|máquinas? de Turing', i=True),
    dict(t='ASD y ASA', sig='Analizador Sintáctico Descendente / Ascendente', que='AP construidos desde una GIC. El descendente parte del axioma y expande (derivación por izquierda); el ascendente desplaza y reduce hasta llegar al axioma (derivación por derecha, al revés).', re=r'\bAS[DA]\b|analizador(es)? sintáctico|\bLL\b|\bLR\b', i=True),
    dict(t='GIC', sig='Gramática Independiente del Contexto', que='Cada regla tiene un solo no terminal a la izquierda (tipo 2 de Chomsky).', re=r'\bGIC\b|independientes? del contexto|contexto libre', i=True),
    dict(t='Jerarquía de Chomsky', que='Tipo 3 regulares ⊂ tipo 2 independientes del contexto ⊂ tipo 1 dependientes del contexto ⊂ tipo 0 estructurados por frases. Cada tipo tiene su máquina: AF, AP, ALA y MT.', re=r'Chomsky|\bTipo [0-3]|estructurad[oa]s? por frases?|dependientes? del contexto|irrestrict|sin restricciones', i=True),
    dict(t='Gramática formal', que='G = (Σ_T, Σ_N, S, P): terminales, no terminales, axioma S y producciones. Genera las palabras de terminales que se derivan del axioma.', re=r'gramáticas?|\bG = \(|producci[oó]n', i=True),
    dict(t='Axioma', que='El no terminal desde el que empiezan todas las derivaciones (S en general).', re=r'axioma', i=True),
    dict(t='Derivación', que='Aplicar una producción a una cadena (derivación directa, ⇒) o varias seguidas (⇒*). La reducción es lo inverso.', re=r'deriva|reducci|⇒', i=True),
    dict(t='Palabra vacía', sig='λ', que='La cadena de largo 0. Es el neutro de la concatenación y no es un símbolo de ningún alfabeto.', re=r'λ|palabra vacía|cadena vacía', i=True),
    dict(t='Alfabeto', sig='Σ', que='Conjunto finito y no vacío de símbolos.', re=r'alfabetos?|Σ', i=True),
    dict(t='Lenguaje', que='Un conjunto de palabras sobre un alfabeto (L ⊆ Σ*). Puede ser finito o infinito.', re=r'lenguajes?\b|\bL = |\bL\(', i=True),
    dict(t='Clausura de Kleene', sig='Σ* y Σ⁺', que='Σ* une todas las potencias del alfabeto desde la 0 (incluye λ); Σ⁺, desde la 1.', re=r'clausura|cierre|Kleene', i=True),
    dict(t='Expresión regular', sig='ER', que='Describe un lenguaje regular con símbolos, + (unión), concatenación y * (clausura). Por ejemplo, (0+1)*100.', re=r'expresi[oó]n(es)? regular|\bER\b|[a-z)]\*', i=True),
    dict(t='Prefijo, sufijo y subpalabra', que='Si ω = αχβ: α es prefijo, β sufijo y χ subpalabra. Propios son los que no son la palabra entera ni la vacía.', re=r'prefijo|sufijo|subpalabra|metapalabra|subcadena', i=True),
    dict(t='Gramática limpia', que='Sin reglas innecesarias (A := A) ni símbolos inaccesibles (no se alcanzan desde el axioma) o superfluos (nunca llegan a una cadena de terminales).', re=r'limpi|inaccesible|superflu|innecesaria', i=True),
    dict(t='Gramática bien formada', que='Limpia y, además, sin reglas no generativas (A := λ, salvo el axioma) ni de redenominación (A := B).', re=r'bien formada|redenominaci|no generativa|compresora', i=True),
    dict(t='FNC y FNG', sig='Formas normales de Chomsky y de Greibach', que='FNC: reglas A := BC o A := a (árboles binarios). FNG: A := aα, un terminal seguido solo de no terminales.', re=r'\bFN[CG]\b|forma normal', i=True),
    dict(t='Recursividad por izquierda', que='Una regla A := Aα. Se elimina con A := β | βX y X := α | αX (hace falta para Greibach y para el análisis descendente).', re=r'recursi', i=True),
    dict(t='Ambigüedad', que='Una cadena es ambigua si tiene más de un árbol de derivación; un lenguaje es inherentemente ambiguo si todas sus gramáticas son ambiguas.', re=r'ambigu', i=True),
    dict(t='Configuración', sig='Descripción instantánea', que='La situación de una máquina en un instante: en el AF (estado, lo que falta leer); en el AP se suma la pila; en ALA y MT, (estado, cinta, posición del cabezal).', re=r'configuraci|descripci[oó]n(es)? instant|\bK_|K<sub>', i=True),
    dict(t='Movimiento', sig='├', que='Pasar de una configuración a la siguiente en un paso (├); ├* son varios movimientos seguidos.', re=r'movimiento|├', i=True),
    dict(t='Estado de aceptación', que='Estado final: si la máquina termina ahí (habiendo leído la cadena), la acepta. En las tablas se marca con *.', re=r'aceptaci[oó]n|acepta\b|aceptad|final', i=True),
    dict(t='Minimización', que='Sacar los estados inaccesibles y juntar los equivalentes, separando clases (conjuntos cocientes Q/E) hasta que dos seguidos sean iguales.', re=r'minimiz|mínimo|cociente|Q/E|equivalen', i=True),
    dict(t='Estado no conexo', que='Un estado al que no se llega desde el inicial. Se saca antes de minimizar.', re=r'conexo', i=True),
    dict(t='Mealy y Moore', que='Máquinas secuenciales (traductoras): emiten una salida en vez de aceptar. En Mealy la salida depende del estado y la entrada; en Moore, solo del estado.', re=r'Mealy|Moore|máquinas? secuencial', i=True),
    dict(t='Función de transición', sig='f', que='Dice a qué estado (y en el AP qué se apila, o en la MT qué se escribe y adónde se mueve) pasa la máquina según el estado y lo que lee.', re=r'funci[oó]n de transici|transici[oó]n|\bf\(|\bf :|rótulo', i=True),
    dict(t='Tabla operativa', que='La tabla de configuraciones de un AP para una cadena: estado, lo que falta leer y la pila, fila por fila.', re=r'tabla operativa|tabla', i=True),
    dict(t='LIFO', sig='Last In, First Out', que='La memoria de la pila: sale primero lo último que entró. FIFO (la de una cola) es al revés.', re=r'LIFO|FIFO', i=True),
    dict(t='T y T*', que='En el AFND-λ: T es la relación de transición λ y T* su cierre (los estados a los que se llega con cualquier cantidad de transiciones λ).', re=r'\bT\*|\bT:|transici[oó]n lambda', i=True),
    dict(t='Isomorfismo', que='La correspondencia entre gramáticas y máquinas: cada estado es un no terminal y cada transición, una producción (y al revés).', re=r'isomorf', i=True),
    dict(t='Compilador e intérprete', que='El compilador traduce todo el programa fuente y genera un programa objeto; el intérprete ejecuta sentencia por sentencia sin generarlo.', re=r'compila|intérprete|decompilador|ensamblador', i=True),
    dict(t='Fases del análisis', que='Léxico (tokens, con un AF), sintáctico (estructura, con un AP) y semántico (significado, tipos). Los acompañan la tabla de símbolos y el gestor de errores.', re=r'análisis|léxic|sintáctic|semántic|tabla de símbolos', i=True),
    dict(t='Máquina abstracta', que='Modelo matemático de una máquina que lee símbolos, cambia de estado con su función de transición y, en algunos casos, escribe. El tiempo es discreto.', re=r'máquinas? abstractas?|máquinas? reconocedora|esquema|cinta|cabezal', i=True),
    dict(t='Gramática atribuida', sig='GA', que='Gramática a la que se le suman atributos (A), reglas semánticas para calcularlos (R) y condiciones (C): GA = (Σ_T, Σ_N, S, P, A, R, C).', re=r'atribu|\bGA\b', i=True),
    dict(t='Sintetizado y heredado', que='Sintetizado: el atributo del lado izquierdo se calcula con los del derecho (de abajo hacia arriba, como un ASA). Heredado: al revés (como un ASD).', re=r'sintetizad|heredad|antecedente|consecuente', i=True),
    dict(t='Estático y dinámico', que='Según cuándo se calcula el atributo: al compilar (estático) o al ejecutar (dinámico).', re=r'estátic|dinámic|ejecuci', i=True),
    dict(t='Especificación semántica', que='Natural (en lenguaje común) o formal: operacional (una máquina que ejecuta), denotacional (funciones matemáticas) o axiomática (lógica).', re=r'natural|operacional|denotacional|axiomátic|especificaci|semántica', i=True),
    dict(t='Complejidad', que='Cuánto crecen los movimientos (temporal) o las celdas (espacial) de una MT cuando crece el largo n de la entrada: lineal, cuadrática, exponencial…', re=r'complejidad|T\(n\)|\bP = NP', i=True),
    dict(t='JFLAP', que='Simulador gratuito de autómatas y máquinas (un .jar de Java): permite dibujarlas, probarlas paso a paso, minimizar y convertir.', re=r'JFLAP|\.JAR|Java', i=True),
    dict(t='Preanálisis', sig='lookahead', que='Mirar el próximo símbolo de la entrada antes de elegir la regla, para que un analizador no determinista funcione de forma determinista (analizadores LL(k)).', re=r'preanálisis|determinista', i=True),
]

def glosario_para(qz):
    # Lo mismo que mira herramientas/quiz/revisar-glosario.js: el enunciado, el código y las opciones
    texto = '\n'.join('\n'.join([p['en'], p.get('code', '')] + [o[0] for o in p.get('op', [])]) for s in qz['secciones'] for p in s['preguntas'])
    return [g for g in GLOSARIO if re.search(g['re'], texto, re.I if g.get('i') else 0)]

def main():
    preguntas = P1.PREGUNTAS + P2.PREGUNTAS
    intentos = {**P1.INTENTOS, **P2.INTENTOS}
    ks = [q['k'] for q in preguntas]
    datos = cuestionarios(preguntas, intentos)
    os.makedirs(os.path.join(RAIZ, 'herramientas', 'cuestionarios-ssl'), exist_ok=True)
    json.dump(datos, open(os.path.join(RAIZ, 'herramientas', 'cuestionarios-ssl', 'preguntas.json'), 'w'), ensure_ascii=False, indent=1)
    usadas = set(re.findall(r'quiz/img/ssl/[\w.-]+', json.dumps(datos)))
    for nombre, unidades, titulo, desc in [('ssl-1er-parcial', ['U1', 'U2', 'U3', 'U4'], 'Sintaxis y Semántica · 1º Parcial', 'Las preguntas de los cuestionarios del campus de las unidades 1 a 4, sin repetir, y las de teoría de los parciales anteriores, con la respuesta y por qué.'),
                                           ('ssl-2do-parcial', ['U5', 'U6', 'U7'], 'Sintaxis y Semántica · 2º Parcial', 'Las preguntas de los cuestionarios del campus de las unidades 5 a 7, sin repetir, y las de teoría de los parciales anteriores, con la respuesta y por qué.')]:
        secs = []
        for u in unidades:
            vistas, ps = set(), []
            for q in [q for q in preguntas if q['u'] == u]:
                if q['k'] in vistas: continue
                vistas.add(q['k']); ps += al_quiz(q)
            secs.append({'titulo': f'{u} · {UNIDADES[u][0]}', 'descripcion': UNIDADES[u][2], 'preguntas': ps})
        anteriores = PP1.QUIZ if nombre == 'ssl-1er-parcial' else PP2.QUIZ
        secs.append({'titulo': 'Parciales anteriores', 'descripcion': 'Las preguntas de teoría de los parciales de las fotos (2017 a 2024), con la respuesta y por qué.', 'preguntas': anteriores})
        qz = {'titulo': titulo, 'descripcion': desc, 'secciones': secs}
        qz['glosario'] = glosario_para(qz)
        json.dump(qz, open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w'), ensure_ascii=False, indent=1)
        usadas |= set(re.findall(r'quiz/img/ssl/[\w.-]+', json.dumps(qz)))
        print(nombre, sum(len(s['preguntas']) for s in secs), 'preguntas')
    qz = {'titulo': 'Sintaxis y Semántica · Final', 'descripcion': 'Las preguntas de los finales anteriores (2023 y 2024), con la respuesta y por qué.',
          'secciones': [{'titulo': 'Finales anteriores', 'descripcion': 'Preguntas de teoría y de los ejercicios de los finales de las fotos.', 'preguntas': PFIN.QUIZ}]}
    qz['glosario'] = glosario_para(qz)
    json.dump(qz, open(os.path.join(RAIZ, 'quiz', 'ssl-final.json'), 'w'), ensure_ascii=False, indent=1)
    print('ssl-final', len(PFIN.QUIZ), 'preguntas')
    qz = {'titulo': 'Sintaxis y Semántica · TPI con JFLAP', 'descripcion': 'La evaluación individual del TPI: JFLAP y lo que se hizo en el trabajo.',
          'secciones': [{'titulo': 'Evaluación individual del TPI', 'descripcion': 'Preguntas de la evaluación individual sobre JFLAP y el trabajo.', 'preguntas': [dict(p, en=h(p['en']), ex=h(p['ex']), fuente='Evaluación del TPI') for p in TPI]}]}
    qz['glosario'] = glosario_para(qz)
    json.dump(qz, open(os.path.join(RAIZ, 'quiz', 'ssl-tpi.json'), 'w'), ensure_ascii=False, indent=1)
    print('ssl-tpi', len(TPI), 'preguntas ·', len(set(ks)), 'preguntas de cuestionarios sin repetir')
    sobran = sorted(set('quiz/img/ssl/' + os.path.basename(f) for f in glob.glob(os.path.join(RAIZ, 'quiz', 'img', 'ssl', '*'))) - usadas)
    if sobran: print('Imágenes sin usar:', ' '.join(sobran))

if __name__ == '__main__':
    main()
