#!/usr/bin/env python3
"""Inglés 1: la práctica para escribir (quiz/ingles-1.json), el resumen y los parciales y prácticas con su resolución.

El parcial es de lectocomprensión: un texto técnico en inglés y ejercicios que se responden en español
(preguntas, traducción de frases, referencia contextual, antónimos, sinónimos y conectores).

- La práctica son frases y palabras cortas para escribir: traducir frases nominales, vocabulario, conectores
  (traducción y relación), antónimos (también con prefijos), sinónimos y referentes. Cada una tiene las respuestas
  que valen ("resp"); la página las corrige sola (tipo "escribir").
- Cada parcial o práctica queda en un PDF «en papel» (ingles_papel.py): la hoja original de la cátedra en blanco y,
  a continuación, la misma hoja con las respuestas escritas a mano en su lugar (celdas, renglones, opciones
  encerradas). Lo que no entra en la hoja va a una hoja de desarrollo al final. Las respuestas son nuestras.
- La práctica del campus («Práctica primer parcial», primera ley de Newton) se vuelve a escribir (la impresión del
  campus no se publica): en blanco y después con las respuestas a mano.

Uso, desde la raíz del repo:
  python3 herramientas/quiz/ingles_1.py                                   (la práctica)
  python3 herramientas/quiz/ingles_1.py --pdf --fuente CARPETA_OPEN_SANS  (además, los PDF de material/ingles-1/)
"""
import argparse, html, json, os, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ingles_papel  # noqa: E402

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DESTINO = os.path.join(RAIZ, 'material', 'ingles-1')
FUENTES = os.path.join(RAIZ, 'herramientas', 'quiz', 'fuentes', 'ingles1')   # las hojas originales, en blanco y sin metadatos

# ───────────────────────── La práctica para escribir ─────────────────────────
ADI, CTR, CAU, CSQ, CND, FIN, EJE, TIE = (
    ['adición', 'suma', 'agregado'], ['contraste', 'oposición', 'contraposición', 'concesión'], ['causa', 'causalidad'],
    ['consecuencia', 'resultado', 'efecto', 'causa-efecto'], ['condición'], ['finalidad', 'propósito', 'objetivo', 'fin'],
    ['ejemplificación', 'ejemplo', 'ejemplificar'], ['tiempo', 'temporal', 'secuencia', 'simultaneidad'])
RELACIONES = 'adición, contraste, causa, consecuencia, condición, finalidad, ejemplificación o tiempo'

FRASES = [  # (inglés, respuestas, por qué)
    ('energy resources', ['recursos energéticos', 'recursos de energía'], 'Núcleo al final: <i>resources</i> (recursos).'),
    ('clean energy', ['energía limpia'], None),
    ('renewable energy sources', ['fuentes de energía renovable', 'fuentes de energía renovables', 'fuentes renovables de energía'], 'Núcleo: <i>sources</i> (fuentes) → de energía → renovable.'),
    ('solar panels', ['paneles solares', 'placas solares'], None),
    ('carbon footprint', ['huella de carbono'], None),
    ('long-term investment', ['inversión a largo plazo'], '<i>long-term</i> = a largo plazo.'),
    ('energy supply', ['suministro de energía', 'suministro energético', 'abastecimiento de energía', 'abastecimiento energético'], None),
    ('the energy grid', ['la red eléctrica', 'la red de energía', 'la red energética'], '<i>grid</i> = red (de distribución).'),
    ('processing ability', ['capacidad de procesamiento', 'habilidad de procesamiento', 'capacidad de procesar'], None),
    ('embedded systems', ['sistemas embebidos', 'sistemas integrados', 'sistemas incrustados'], None),
    ('increasingly powerful systems', ['sistemas cada vez más potentes', 'sistemas cada vez más poderosos'], '<i>increasingly</i> + adjetivo = cada vez más + adjetivo.'),
    ('more and more devices', ['cada vez más dispositivos'], '<i>more and more</i> = cada vez más.'),
    ('operating system', ['sistema operativo'], None),
    ('hard disk', ['disco rígido', 'disco duro'], None),
    ('computer system', ['sistema informático', 'sistema de computación', 'sistema computacional', 'sistema de computadora'], None),
    ('program files', ['archivos de programa', 'archivos de programas'], None),
    ('smart home', ['casa inteligente', 'hogar inteligente'], None),
    ('home appliances', ['electrodomésticos', 'aparatos del hogar', 'aparatos domésticos', 'artefactos del hogar'], None),
    ('wireless networks', ['redes inalámbricas'], '<i>wireless</i> = sin cable, inalámbrico.'),
    ('machine learning', ['aprendizaje automático', 'aprendizaje de máquina', 'aprendizaje de máquinas'], None),
    ('data exchange', ['intercambio de datos'], None),
    ('network security', ['seguridad de red', 'seguridad de redes', 'seguridad de la red'], None),
    ('user interface', ['interfaz de usuario', 'interfaz del usuario'], None),
    ('real-time monitoring', ['monitoreo en tiempo real', 'monitorización en tiempo real', 'control en tiempo real'], None),
    ('short-range devices', ['dispositivos de corto alcance'], None),
    ('software development', ['desarrollo de software'], None),
    ('power plant', ['central eléctrica', 'planta de energía', 'planta eléctrica', 'central de energía'], None),
    ('external force', ['fuerza externa'], None),
    ('reference frame', ['marco de referencia', 'sistema de referencia'], None),
    ('harmless joke', ['broma inofensiva'], None),
    ('man-machine interfaces', ['interfaces hombre-máquina', 'interfaces hombre máquina', 'interfaces humano-máquina'], 'Núcleo al final: <i>interfaces</i>.'),
    ('in the latter half of the 20th century', ['en la segunda mitad del siglo XX', 'en la segunda mitad del siglo 20', 'en la última mitad del siglo XX'], '<i>the latter</i> = el último de dos: la segunda mitad.'),
    ('unwanted signals', ['señales no deseadas', 'señales indeseadas'], None),
    ('labeled training data', ['datos de entrenamiento etiquetados'], 'Núcleo: <i>data</i> → de entrenamiento → etiquetados.'),
    ('natural language processing', ['procesamiento del lenguaje natural', 'procesamiento de lenguaje natural'], None),
    ('speech recognition', ['reconocimiento de voz', 'reconocimiento del habla'], None),
]
VOCABULARIO = [
    ('scarcity', ['escasez']), ('issue', ['tema', 'problema', 'cuestión', 'asunto']), ('trend', ['tendencia']),
    ('supply', ['suministro', 'abastecimiento', 'provisión']), ('growth', ['crecimiento']), ('device', ['dispositivo', 'aparato']),
    ('network', ['red']), ('concern', ['preocupación', 'inquietud']), ('investment', ['inversión']), ('storage', ['almacenamiento']),
    ('feature', ['característica', 'función', 'funcionalidad']), ('damage', ['daño']), ('host', ['huésped', 'anfitrión']),
    ('payload', ['carga útil', 'carga']), ('requirement', ['requisito', 'requerimiento']), ('goal', ['objetivo', 'meta']),
]
CONECTORES = [  # (conector, traducciones, relación)
    ('therefore', ['por lo tanto', 'por consiguiente', 'por ende', 'entonces', 'así que'], CSQ),
    ('however', ['sin embargo', 'no obstante'], CTR),
    ('although', ['aunque', 'si bien', 'a pesar de que'], CTR),
    ('because', ['porque', 'ya que', 'debido a que'], CAU),
    ('due to', ['debido a', 'a causa de'], CAU),
    ('unless', ['a menos que', 'salvo que', 'a no ser que', 'excepto que'], CND),
    ('if', ['si'], CND),
    ('in order to', ['para', 'con el fin de', 'a fin de'], FIN),
    ('such as', ['como', 'tales como', 'tal como', 'como por ejemplo'], EJE),
    ('for example', ['por ejemplo'], EJE),
    ('moreover', ['además', 'más aún', 'asimismo'], ADI),
    ('also', ['también', 'además'], ADI),
    ('whereas', ['mientras que', 'en tanto que'], CTR),
    ('so', ['así que', 'entonces', 'por lo tanto', 'por eso'], CSQ),
    ('this is why', ['es por esto que', 'por eso', 'por esto', 'es por eso que', 'por esta razón'], CSQ),
    ('since', ['ya que', 'dado que', 'puesto que'], CAU),
    ('meanwhile', ['mientras tanto', 'entretanto'], TIE),
    ('as a result', ['como resultado', 'como consecuencia', 'por consiguiente'], CSQ),
    ('as well as', ['así como', 'además de', 'y también'], ADI),
    ('but', ['pero', 'sino', 'aunque'], CTR),
]
ANTONIMOS = [  # (palabra, antónimos que valen, por qué)
    ('strong', ['weak'], None), ('scarcity', ['abundance', 'plenty'], None), ('cheap', ['expensive', 'costly'], None),
    ('begin', ['end', 'finish', 'stop'], None), ('increase', ['decrease', 'reduce', 'reduction'], None), ('internal', ['external'], None),
    ('success', ['failure'], None), ('before', ['after'], None), ('input', ['output'], None), ('upload', ['download'], None),
    ('always', ['never'], None), ('high', ['low'], None), ('large', ['small', 'little'], None), ('simple', ['complex', 'complicated'], None),
    ('public', ['private'], None), ('straight', ['curved', 'crooked'], None), ('moving', ['resting', 'still', 'stationary', 'static'], None),
    ('local', ['global'], None), ('dormant', ['active'], None), ('destructive', ['harmless', 'constructive'], None),
    ('in particular', ['in general', 'generally'], None), ('desired', ['unwanted', 'undesired', 'undesirable'], None),
    ('encouraging', ['suppressing', 'discouraging'], None), ('flexible', ['fixed', 'rigid'], None),
]
PREFIJOS = [
    ('possible', ['impossible'], '<i>im-</i> delante de p, b y m.'), ('connected', ['disconnected'], None),
    ('renewable', ['non-renewable', 'nonrenewable'], '<i>non-</i> se escribe con guion.'), ('secure', ['insecure', 'unsecure'], None),
    ('able', ['unable'], None), ('legal', ['illegal'], '<i>il-</i> delante de l.'), ('regular', ['irregular'], '<i>ir-</i> delante de r.'),
    ('advantage', ['disadvantage'], None), ('correct', ['incorrect'], None), ('visible', ['invisible'], None),
    ('accessible', ['inaccessible'], None), ('necessary', ['unnecessary'], None), ('known', ['unknown'], None),
    ('dependent', ['independent'], None), ('efficient', ['inefficient'], None), ('available', ['unavailable'], None),
    ('appear', ['disappear'], None), ('responsible', ['irresponsible'], None),
    ('harmful', ['harmless'], 'El sufijo <i>-ful</i> (con) se cambia por <i>-less</i> (sin).'), ('useful', ['useless'], 'De <i>-ful</i> a <i>-less</i>.'),
    ('wired', ['wireless'], '<i>-less</i> = sin: sin cable.'),
]
SINONIMOS = [
    ('guarantee', ['secure', 'ensure', 'assure', 'warrant']), ('announced', ['reported', 'declared', 'stated']),
    ('state-of-the-art', ['ultra modern', 'ultramodern', 'cutting-edge', 'modern', 'advanced', 'latest']),
    ('begin', ['start', 'commence']), ('finish', ['end', 'complete', 'conclude']), ('big', ['large', 'huge', 'great']),
    ('buy', ['purchase', 'acquire']), ('need', ['require']), ('use', ['utilize', 'utilise', 'employ']),
    ('get', ['obtain', 'receive', 'acquire', 'gain']), ('show', ['display', 'present', 'exhibit']), ('often', ['frequently', 'usually']),
    ('fast', ['quick', 'rapid', 'speedy']), ('main', ['principal', 'primary', 'chief', 'major']), ('damage', ['harm', 'injury']),
    ('enough', ['sufficient']), ('help', ['assist', 'aid', 'support']), ('whole', ['entire', 'complete', 'total']),
    ('particularly', ['especially', 'specially', 'in particular']), ('analyzing', ['reviewing', 'examining', 'studying']),
    ('give', ['provide', 'supply', 'offer']), ('divided into', ['separated into', 'split into']), ('for instance', ['for example', 'e.g.']),
]
REFERENTES = [  # (oración, palabra, respuestas)
    ('Companies want to secure THEIR own electricity supply.', 'THEIR', ['companies', 'empresas', 'compañías']),
    ('IKEA placed solar panels on the roofs of ITS buildings.', 'ITS', ['IKEA']),
    ('The virus copies ITSELF into other program files.', 'ITSELF', ['virus', 'the virus']),
    ('Devices do not need the public internet: THEY only need a network.', 'THEY', ['devices', 'dispositivos']),
    ('Kevin Ashton coined the term, though HE prefers another phrase.', 'HE', ['Kevin Ashton', 'Ashton']),
    ('Apple opened a new campus WHICH has 75,000 square metres of solar arrays.', 'WHICH', ['campus', 'new campus', 'nuevo campus']),
    ('Engineers test the sensors before installing THEM.', 'THEM', ['sensors', 'sensores']),
    ('When the user runs an infected program, IT is loaded into memory.', 'IT', ['infected program', 'program', 'programa infectado', 'programa']),
    ('IoT enables communication between people and things, and between things THEMSELVES.', 'THEMSELVES', ['things', 'cosas']),
    ('Consumers prefer companies THAT take care of the environment.', 'THAT', ['companies', 'empresas']),
    ('Solar panels are cheap, but THEY need sunlight.', 'THEY', ['solar panels', 'paneles solares', 'panels', 'paneles']),
    ('Peter Lewis gave a speech in 1985. HIS definition of IoT was published that year.', 'HIS', ['Peter Lewis', 'Lewis']),
]


def escribir(sec, en, resp, ph=None, ex=None):
    q = dict(sec=sec, tipo='escribir', en=en, resp=resp)
    if ph: q['ph'] = ph
    if ex: q['ex'] = ex
    return q


def practica():
    qs = []
    for ing, resp, ex in FRASES:
        qs.append(escribir('frases', f'Traducí al español: <b>{ing}</b>', resp, 'En español…', ex))
    for ing, resp in VOCABULARIO:
        qs.append(escribir('vocab', f'¿Qué significa <b>{ing}</b>?', resp, 'En español…'))
    for c, trad, rel in CONECTORES:
        qs.append(escribir('con', f'Traducí el conector <b>{c.upper()}</b>', trad, 'En español…'))
        qs.append(escribir('con', f'¿Qué relación establece el conector <b>{c.upper()}</b>?', rel, RELACIONES,
                           f'<b>{c}</b> = {trad[0]}: {rel[0]}.'))
    for w, resp, ex in ANTONIMOS:
        qs.append(escribir('ant', f'Escribí en inglés un antónimo de <b>{w.upper()}</b>', resp, 'En inglés…', ex))
    for w, resp, ex in PREFIJOS:
        qs.append(escribir('pref', f'Formá el antónimo de <b>{w.upper()}</b> con un prefijo o un sufijo', resp, 'En inglés…', ex))
    for w, resp in SINONIMOS:
        qs.append(escribir('sin', f'Escribí en inglés un sinónimo de <b>{w.upper()}</b>', resp, 'En inglés…'))
    for o, w, resp in REFERENTES:
        qs.append(escribir('ref', f'Referencia contextual: ¿a qué o a quién se refiere <b>{w}</b>?<br><i>«{html.escape(o)}»</i>', resp,
                           'La palabra del texto (en inglés o en español)…'))
    return qs


SECCIONES = [
    ('frases', 'Traducir frases'), ('vocab', 'Vocabulario'), ('con', 'Conectores'), ('ant', 'Antónimos'),
    ('pref', 'Antónimos con prefijos y sufijos'), ('sin', 'Sinónimos'), ('ref', 'Referencia contextual'),
]
GLOSARIO = [
    dict(t='Frase nominal', que='Un grupo de palabras cuyo núcleo es un sustantivo. En inglés los modificadores van <b>antes</b> del núcleo; en español, después: se traduce de derecha a izquierda (<i>renewable energy sources</i> → fuentes de energía renovable).', re=r'Traducí al español'),
    dict(t='Vocabulario técnico', que='Las palabras que más se repiten en los textos: <i>issue</i> (tema), <i>trend</i> (tendencia), <i>supply</i> (suministro), <i>device</i> (dispositivo), <i>network</i> (red), <i>scarcity</i> (escasez).', re=r'¿Qué significa'),
    dict(t='Conector (nexo lógico)', que='Une dos ideas y dice cómo se relacionan. En el cuadro del parcial: traducción, tipo de relación, idea uno (antes) e idea dos (después).', re=r'conector'),
    dict(t='Relaciones lógicas', que='<b>Adición</b>: and, also, moreover. <b>Contraste</b>: but, however, although, whereas. <b>Causa</b>: because, since, due to. <b>Consecuencia</b>: so, therefore, this is why, as a result. <b>Condición</b>: if, unless. <b>Finalidad</b>: to, in order to. <b>Ejemplificación</b>: such as, for example. <b>Tiempo</b>: when, meanwhile.', re=r'relación'),
    dict(t='Antónimo', que='La palabra de significado <b>opuesto</b>. En el parcial te dan una palabra que no está en el texto y tenés que encontrar su opuesta en la línea que indican.', re=r'antónimo de'),
    dict(t='Prefijos y sufijos negativos', que='<b>un-</b> (unable), <b>in-</b> (incorrect), <b>im-</b> delante de p/b/m (impossible), <b>il-</b> delante de l (illegal), <b>ir-</b> delante de r (irregular), <b>dis-</b> (disconnected), <b>non-</b> (non-renewable). Sufijos: <b>-ful</b> (con) ↔ <b>-less</b> (sin): harmful ↔ harmless.', re=r'con un prefijo'),
    dict(t='Sinónimo', que='La palabra de significado <b>parecido</b>: <i>guarantee</i> ≈ <i>secure</i>, <i>reported</i> ≈ <i>announced</i>.', re=r'sinónimo de'),
    dict(t='Referencia contextual', que='A qué o a quién reemplaza un pronombre. Casi siempre está <b>antes</b>, en la misma oración o en la anterior, y coincide en número.', re=r'Referencia contextual'),
    dict(t='Pronombres', que='<i>it / its / itself</i>: algo singular. <i>they / them / their / themselves</i>: plural. <i>he / him / his</i>: un hombre. <i>which / that</i>: que, el cual (retoman el sustantivo de antes).', re=r'se refiere\s+(ITSELF|ITS|IT|THEY|THEM|THEIR|THEMSELVES|HE|HIM|HIS|WHICH|THAT)\b'),
]


def armar_quiz():
    porsec = {k: [] for k, _ in SECCIONES}
    for q in practica():
        porsec[q['sec']].append({k: v for k, v in q.items() if k != 'sec'})
    return dict(
        titulo='Inglés 1 · Práctica para escribir',
        descripcion='Frases y palabras cortas como las del parcial: escribís la respuesta y te dice si está bien. No importan las mayúsculas, las tildes ni el artículo del principio. Si no la sabés, «Ver respuesta»; si tu traducción dice lo mismo con otras palabras, «Mi respuesta también vale».',
        secciones=[dict(titulo=t, preguntas=porsec[k]) for k, t in SECCIONES if porsec[k]],
        glosario=GLOSARIO,
    )


# ───────────────────────── Los parciales y prácticas, resueltos a mano sobre la hoja original ─────────────────────────
# Cada uno: (archivo de salida, título, hoja original en herramientas/quiz/fuentes/ingles1/, plan para ingles_papel.py).
# Plan: (hoja, tipo, ancla, texto, opciones); ver ingles_papel.py. 'ej' e 'item' sirven si la respuesta no entra y va al desarrollo.
def _e(n, item=''): return {'ej': f'Ejercicio {n}', 'item': item}


PARCIAL_2023 = [
    (1, 'abajo', 'sustentable?', 'Que la electricidad limpia se vuelva escasa: al pasar de la energía tradicional (barata y accesible) a la verde, puede faltar electricidad limpia. Por eso las empresas buscan asegurarse su propia energía (líneas 6 a 9).', dict(_e(1), w=400)),
    (1, 'der', 'Energy resources scarcity is a concerning issue.', 'La escasez de recursos energéticos es un tema preocupante.', _e(2, 'Energy resources scarcity…')),
    (1, 'cerca', 'machines and devices.', 'Hay todas las razones para creer que la sociedad seguirá usando cada vez más máquinas y dispositivos.', _e(2, 'There is every reason…')),
    (1, 'der', 'The self-generated clean energy trend', 'La tendencia de la energía limpia autogenerada.', _e(2, 'The self-generated…')),
    (1, 'der', 'Installing your own energy production is a long-term investment', 'Instalar tu propia producción de energía es una inversión a largo plazo.', _e(2, 'Installing your own…')),
    (1, 'der', 'Themselves (línea 3)', '<b>companies</b> (las empresas)', _e(3, 'themselves')),
    (1, 'der', 'Their (línea 9', '<b>companies</b> (las empresas)', _e(3, 'their')),
    (1, 'der', '(línea 13)', '<b>IKEA</b>', _e(3, 'which')),
    (1, 'der', '(línea 14)', '<b>IKEA</b>', _e(3, 'its')),
    (1, 'der', '(línea 20)', '<b>solar arrays</b> (los paneles solares)', _e(3, 'which')),
    (1, 'der', 'He (línea 27)', '<b>Mats Alvem</b>', _e(3, 'he')),
    (1, 'der', 'Abundance (línea 1)', '<b>scarcity</b>', _e(4)),
    (1, 'der', 'Finished (línea 11)', '<b>began</b>', _e(4)),
    (1, 'der', 'Weak (línea 28)', '<b>strong</b>', _e(4)),
    (1, 'der', 'Guarantee (línea 9)', '<b>secure</b>', _e(5)),
    (1, 'der', 'Reported (línea 15)', '<b>announced</b>', _e(5)),
    (1, 'der', 'Ultra modern (línea 19)', '<b>state-of-the-art</b>', _e(5)),
    (2, 'celda', 'therefore', {1: 'por lo tanto', 2: 'consecuencia', 3: 'La sociedad va a seguir usando cada vez más máquinas y dispositivos.', 4: 'Va a consumir más electricidad.'}, _e(6, 'therefore')),
    (2, 'celda', 'This is why', {1: 'es por esto que, por eso', 2: 'consecuencia', 3: 'La electricidad limpia podría volverse escasa.', 4: 'Las empresas buscan asegurarse su propia electricidad.'}, _e(6, 'this is why')),
    (2, 'celda', 'In order to', {1: 'para, con el fin de', 2: 'finalidad', 3: 'IKEA empezó a poner paneles solares en los techos.', 4: 'Reducir su huella de carbono.'}, _e(6, 'in order to')),
    (2, 'celda', 'Such as', {1: 'como, tales como', 2: 'ejemplificación', 3: 'Los grandes minoristas fueron de los primeros en generar su propia energía.', 4: 'Apple e IKEA.'}, _e(6, 'such as')),
]
MODELO_IOT = [
    (1, 'abajo', '¿Cuáles son las preocupaciones', 'Los riesgos para la privacidad y la seguridad. Por eso la industria y los gobiernos empezaron a desarrollar normas internacionales y locales, guías y marcos regulatorios.', dict(_e(1), w=420)),
    (1, 'der', 'Processing ability', 'Capacidad de procesamiento.', _e(2, 'a')),
    (1, 'der', 'Increasingly powerful embedded systems', 'Sistemas embebidos cada vez más potentes.', _e(2, 'b')),
    (1, 'der', 'smart home', 'El concepto de «casa inteligente».', _e(2, 'c')),
    (1, 'der', 'Short-range mobile transceivers', 'Transceptores móviles de corto alcance.', _e(2, 'd')),
    (1, 'der', '(línea 2)', '<b>physical objects</b> (los objetos físicos)', _e(3, 'that')),
    (1, 'der', '(línea 4)', '<b>devices</b> (los dispositivos)', _e(3, 'they')),
    (1, 'der', '(línea 17)', 'the term <b>«Internet of things»</b>', _e(3, 'itself')),
    (1, 'der', '(línea 19)', '<b>Peter T. Lewis</b>', _e(3, 'him')),
    (1, 'der', '(línea 22)', '<b>Kevin Ashton</b>', _e(3, 'he')),
    (1, 'der', '(línea 26)', '<b>things</b> (las cosas)', _e(3, 'themselves')),
    (1, 'celda', 'Due to (línea', {1: 'debido a', 2: 'causa', 3: 'El campo (de la IoT) evolucionó.', 4: 'La convergencia de múltiples tecnologías.'}, _e(4, 'due to')),
    (1, 'celda', 'Such as (línea', {1: 'como, tales como', 2: 'ejemplificación', 3: 'Dispositivos asociados a ese ecosistema.', 4: 'Teléfonos y parlantes inteligentes.'}, _e(4, 'such as')),
]
PRACTICA_VIRUS = [
    (0, 'cerca', 'How are computer viruses like biological viruses?', 'Los dos son muy chicos, infectan a un huésped (una célula o un sistema), usan sus recursos para reproducirse y suelen dañarlo.', _e(1, '1)')),
    (0, 'cerca', 'What is the effect of a virus patching the operating system?', 'Le permite detectar los archivos de programa (COM o EXE) para copiarse en ellos.', _e(1, '2)')),
    (0, 'cerca', 'Why are some viruses designed to be loaded into memory?', 'Para quedar residentes en memoria e infectar otros programas hasta que se apague la computadora.', _e(1, '3)')),
    (1, 'cerca', 'What examples of payload does the writer of the text provide?', 'Uno inofensivo: mostrar un mensaje en el monitor. Uno destructivo: borrar archivos del disco rígido.', _e(1, '4)')),
    (1, 'cerca', 'How does a Trojan differ from a virus?', 'El troyano tiene payload pero no rutina de reproducción: no se copia a otros programas.', _e(1, '5)')),
    (1, 'der', '=Misdirection', '→ <b>c)</b>', _e(2)),
    (1, 'der', '=Reproduction', '→ <b>b)</b>', _e(2)),
    (1, 'der', '=Trigger', '→ <b>d)</b>', _e(2)),
    (1, 'der', '=Payload', '→ <b>a)</b>', _e(2)),
    (1, 'celda', 'Such as', {1: 'como, tales como', 2: 'ejemplificación', 3: 'Archivos de programa.', 4: 'Archivos COM o EXE.'}, _e(3, 'such as')),
    (1, 'celda', '=Also', {1: 'también', 2: 'adición', 3: 'El virus queda en memoria e infecta otros programas.', 4: 'Puede tener un payload.'}, _e(3, 'also')),
    (1, 'celda', '=To', {1: 'para', 2: 'finalidad', 3: 'Ser un virus.', 4: 'Solo necesita una rutina de reproducción.'}, _e(3, 'to')),
    (2, 'celda', '=But', {1: 'pero', 2: 'contraste', 3: 'El programa tiene un payload.', 4: 'No tiene rutina de reproducción.'}, _e(3, 'but')),
    (2, 'der', '=Itself', '<b>a biological virus</b> (el virus biológico)', _e(4, 'itself')),
    (2, 'der', '=Them', '<b>living cells</b> (las células vivas)', _e(4, 'them')),
    (2, 'der', '=Its', '<b>a computer system</b> (el sistema informático)', _e(4, 'its')),
    (2, 'der', '=It', '<b>an infected program</b> (el programa infectado)', _e(4, 'it')),
    (2, 'der', '=Which', '<b>the host program</b> (el programa huésped)', _e(4, 'which')),
    (2, 'der', '-host computer system', 'sistema informático huésped (anfitrión)', _e(5)),
    (2, 'der', '-common programming techniques', 'técnicas de programación comunes', _e(5)),
    (2, 'der', '-normal sequence of instructions', 'secuencia normal de instrucciones', _e(5)),
    (2, 'der', '-harmless joke', 'broma inofensiva', _e(5)),
    (2, 'der', '-deleting files on the hard disk', 'borrar archivos del disco rígido', _e(5)),
]
PARCIAL_2022 = [
    (0, 'resalta', 'such as machine learning', '', _e(4)),
    (0, 'resalta', 'as well as', '', _e(4)),
    (0, 'resalta', '=because', '', _e(4)),
    (1, 'circulo', '=Simulation', 'va un sustantivo: «the … of»', _e(1, 'a')),
    (1, 'circulo', '=Requires', 'verbo con -s: «AI requires»', _e(1, 'b')),
    (1, 'circulo', '=Learn', 'después de «can», el verbo sin -s', _e(1, 'c')),
    (1, 'circulo', '=Continually', 'adverbio: modifica a «fine-tune»', _e(1, 'd')),
    (1, 'celda', 'Their (4)', {1: '<b>vendors</b> (los proveedores)'}, _e(2, 'their (4)')),
    (1, 'celda', 'Rules (14)', {1: 'las <b>rules</b> de la línea 13'}, _e(2, 'rules')),
    (1, 'celda', 'Which (14)', {1: '<b>the rules</b> (las reglas)'}, _e(2, 'which')),
    (1, 'celda', 'It (20)', {1: '<b>AI</b> (la IA)'}, _e(2, 'it')),
    (1, 'celda', 'They (20)', {1: '<b>enterprises</b> (las empresas)'}, _e(2, 'they')),
    (1, 'celda', 'Their (24)', {1: '<b>enterprises</b> (las empresas)'}, _e(2, 'their (24)')),
    (1, 'celda', 'Particularly (1)', {1: '<b>especially</b>'}, _e(3, 'particularly')),
    (1, 'celda', 'Analyzing (11)', {1: '<b>reviewing</b>'}, _e(3, 'analyzing')),
    (1, 'celda', 'In particular (8)', {1: '<b>in general</b>'}, _e(3, 'in particular')),
    (1, 'celda', 'Not adjust (18)', {1: '<b>fine-tune</b>'}, _e(3, 'not adjust')),
    (1, 'celda', 'Línea', {1: 'such as', 2: 'ejemplificación', 3: 'A menudo, lo que llaman IA es solo un componente de la IA, como el aprendizaje automático.'}, dict(_e(4, 'línea 5'), k=0)),
    (1, 'celda', 'Línea', {1: 'as well as', 2: 'adición', 3: 'La programación de IA se centra en tres habilidades: el aprendizaje y el razonamiento, así como la autocorrección.'}, dict(_e(4, 'línea 12'), k=1)),
    (1, 'celda', 'Línea', {1: 'because', 2: 'causa', 3: 'La IA es importante porque puede darles a las empresas información sobre sus operaciones que antes quizás no conocían.'}, dict(_e(4, 'línea 20'), k=2)),
    (2, 'celda', 'La programación de IA se centra', {-1: '<b>V</b>', 1: '12'}, _e(5, '1')),
    (2, 'celda', 'El proceso de aprendizaje se enfoca', {-1: '<b>F</b>', 1: '13-14 y 16'}, _e(5, '2')),
    (2, 'abajo', 'make predictions about future states.', 'Los sistemas de IA funcionan incorporando grandes cantidades de datos, analizándolos en busca de correlaciones y patrones, y usando esos patrones para hacer predicciones sobre estados futuros.', dict(_e(6, 'a'), w=470)),
    (2, 'abajo', 'gain advantage on their competitors.', 'Las empresas más grandes y exitosas de hoy usan la IA para mejorar sus operaciones y sacarles ventaja a sus competidores.', dict(_e(6, 'b'), w=470)),
    (2, 'abajo', '¿Qué es la inteligencia artificial?', 'Es la simulación de los procesos de la inteligencia humana por parte de máquinas, sobre todo sistemas informáticos; por ejemplo, sistemas expertos, procesamiento del lenguaje natural, reconocimiento de voz y visión artificial (líneas 1 y 2).', dict(_e(7), w=450)),
]
PRACTICA_SIGNALS = [
    (1, 'abajo', 'a) ¿A qué se dedica el campo', 'Al estudio formal del contenido de información de las señales (línea 11).', dict(_e(1, 'a'), w=420)),
    (1, 'abajo', 'b) ¿Cómo se define', 'Como una perturbación aleatoria no deseada; a veces también abarca las señales no deseadas que interfieren con la señal buscada, como la diafonía (líneas 12 y 13).', dict(_e(1, 'b'), w=420)),
    (1, 'celda', 'Such as', {1: 'como, tal como', 2: 'ejemplificación', 3: 'Cualquier cantidad que varía en el tiempo o en el espacio puede ser una señal.', 4: 'Una imagen.'}, _e(2, 'such as')),
    (1, 'celda', 'For example', {1: 'por ejemplo', 2: 'ejemplificación', 3: 'La señal se convierte en otra forma de energía con un transductor.', 4: 'Un micrófono convierte una señal acústica en voltaje (y un parlante, al revés).'}, _e(2, 'for example')),
    (1, 'celda', '=But', {1: 'pero', 2: 'contraste', 3: 'Ruido suele ser una perturbación aleatoria no deseada.', 4: 'Muchas veces incluye las señales no deseadas que chocan con la deseada.'}, _e(2, 'but')),
    (1, 'der', '=That', '<b>a signal</b> (una señal), línea 3', _e(3, 'that')),
    (1, 'der', '=Which', '<b>the output of a thermocouple</b> (la salida de una termocupla), línea 7', _e(3, 'which')),
    (1, 'der', '=which', '<b>signal recovery</b> (la recuperación de señales), línea 15', _e(3, 'which')),
    (1, 'der', 'give (línea 4)', '<b>provide</b>', _e(4)),
    (1, 'der', 'divided into (19)', '<b>separated into</b>', _e(4)),
    (1, 'der', 'for instance (23)', '<b>for example</b>', _e(4)),
    (2, 'der', 'desired (13)', '<b>unwanted</b>', _e(5)),
    (2, 'der', 'encouraging (16)', '<b>suppressing</b>', _e(5)),
    (2, 'der', 'flexible (25)', '<b>fixed</b>', _e(5)),
    (2, 'abajo', 'a) Any quantity exhibiting', 'Cualquier cantidad que presente variación en el tiempo o en el espacio.', dict(_e(6, 'a'), w=420)),
    (2, 'abajo', 'b) Unwanted signals conflicting', 'Señales no deseadas que entran en conflicto con la señal deseada.', dict(_e(6, 'b'), w=420)),
    (2, 'abajo', 'c) In the latter half', 'En la segunda mitad del siglo XX.', dict(_e(6, 'c'), w=420)),
    (2, 'abajo', 'd) Man-machine interfaces', 'Interfaces hombre-máquina.', dict(_e(6, 'd'), w=420)),
    (2, 'abajo', 'e) Digital signals often arise', 'Las señales digitales suelen surgir del muestreo de señales analógicas.', dict(_e(6, 'e'), w=420)),
]
EN_PAPEL = [
    ('02-parcial-2023-energia-renovable.pdf', 'Parcial 2023 · Energía renovable', 'parcial-2023-energia-renovable.pdf', PARCIAL_2023),
    ('03-modelo-de-parcial-internet-de-las-cosas.pdf', 'Modelo de parcial · Internet de las cosas', 'modelo-internet-de-las-cosas.pdf', MODELO_IOT),
    ('04-practica-the-anatomy-of-a-virus.pdf', 'Práctica de clase · The anatomy of a virus', 'practica-the-anatomy-of-a-virus.pdf', PRACTICA_VIRUS),
    ('06-parcial-2022-inteligencia-artificial.pdf', 'Parcial 2022 · Inteligencia artificial', 'parcial-2022-inteligencia-artificial.pdf', PARCIAL_2022),
    ('07-practica-las-senales.pdf', 'Práctica · Las señales (signals)', 'practica-signals.pdf', PRACTICA_SIGNALS),
]
NEWTON_TEXTO = [
    'Newton’s First Law states that an object will remain at rest or in uniform motion in a straight line unless acted upon by an external force. It may be seen as a statement about inertia, that objects will remain in their state of motion unless a force acts to change the motion. Any change in motion involves an acceleration, and then Newton’s Second Law applies. The First Law could be viewed as just a special case of the Second Law for which the net external force is zero, but that carries some presumptions about the frame of reference in which the motion is being viewed.',
    'The statements of both the Second Law and the First Law here are presuming that the measurements are being made in a reference frame which is not itself accelerating. Such a frame is often referred to as an “inertial frame”. The statement of these laws must be generalized if you are dealing with a rotating reference frame or any frame which is accelerating.',
    'Newton’s First Law contains implications about the fundamental symmetry of the universe in that a state of motion in a straight line must be just as “natural” as being at rest. If an object is at rest in one frame of reference, it will appear to be moving in a straight line to an observer in a reference frame which is moving by the object. There is no way to say which reference frame is “special”, so all constant velocity reference frames must be equivalent.',
]
PRACTICA_NEWTON = ('Práctica del campus · Primera ley de Newton', [
    ('1. Identificar y transcribir el nexo lógico de cada fragmento e indicar la relación lógica.', [
        ('«…an object will remain at rest or in uniform motion in a straight line unless acted upon by an external force.»', 'UNLESS (a menos que): condición'),
        ('«…objects will remain in their state of motion unless a force acts to change the motion.»', 'UNLESS (a menos que): condición'),
        ('«The statement of these laws must be generalized if you are dealing with a rotating reference frame…»', 'IF (si): condición'),
        ('«If an object is at rest in one frame of reference, it will appear to be moving in a straight line…»', 'IF (si): condición'),
        ('«There is no way to say which reference frame is “special”, so all constant velocity reference frames must be equivalent.»', 'SO (por lo tanto, así que): consecuencia')]),
    ('2. Título. Seleccionar el mejor título para el texto: a) La primera ley de Newton · b) Las fuerzas que actúan sobre el movimiento · c) El movimiento uniforme de los objetos · d) Las leyes de Newton.', [
        ('Título', 'a) La primera ley de Newton: los tres párrafos hablan de ella; «Las leyes de Newton» es demasiado amplio.')]),
    ('3. Señalar el antónimo de la palabra dada, en el párrafo indicado.', [
        ('CURVED (párrafo 1)', 'straight'), ('COMMONPLACE (párrafo 1)', 'special'), ('RESTING (párrafo 3)', 'moving'),
        ('STILLNESS (párrafo 3)', 'motion (también velocity)')]),
    ('4. Señalar el referente de la palabra dada.', [
        ('THEIR (párrafo 1: «…objects will remain in their state of motion…»)', 'objects (los objetos)'),
        ('FOR WHICH (párrafo 1: «…a special case of the Second Law for which the net external force is zero…»)', 'a special case (el caso especial de la segunda ley)'),
        ('IT (párrafo 3: «If an object is at rest […], it will appear to be moving…»)', 'an object (el objeto)')]),
    ('5. Leer el texto e indicar si la oración es verdadera o falsa.', [
        ('A menos que una fuerza externa actúe sobre un objeto, el mismo permanecerá en reposo o en movimiento uniforme en línea recta.', 'Verdadero.'),
        ('Ningún cambio de movimiento involucra una aceleración, por eso aplica la segunda ley de Newton.', 'Falso: any change = cualquier cambio (todo cambio de movimiento involucra una aceleración).'),
        ('El marco inercial es aquel marco de referencia que se asume no experimenta aceleración.', 'Verdadero.')]),
])

CSS = '''
@page { size: A4; margin: 16mm 16mm 16mm; }
* { -webkit-print-color-adjust: exact; print-color-adjust: exact; box-sizing: border-box; }
body { font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 10pt; line-height: 1.45; color: #1f1e1c; margin: 0; }
h1 { font-family: Georgia, 'DejaVu Serif', serif; font-weight: 400; font-size: 20pt; margin: 0 0 4pt; }
.bajada { color: #5b5a54; margin: 0 0 10pt; }
h2 { font-family: Georgia, 'DejaVu Serif', serif; font-weight: 400; font-size: 14pt; margin: 14pt 0 5pt; padding-top: 6pt; border-top: 1px solid #e3e1da; break-after: avoid; }
.resuelto { display: inline-block; background: #e8f0fb; color: #1f5fbf; font-weight: 700; font-size: 8pt; letter-spacing: .1em; padding: 2pt 8pt; border-radius: 99pt; margin-bottom: 6pt; }
.ej { margin: 10pt 0 4pt; font-weight: 700; break-after: avoid; }
.it { margin: 3pt 0 6pt 14pt; break-inside: avoid; }
.it .r { color: #1f5fbf; margin-top: 1pt; }
table { width: 100%; border-collapse: collapse; margin: 4pt 0 8pt; font-size: 9pt; }
th, td { border: 1px solid #b9b6ad; padding: 4pt 5pt; vertical-align: top; text-align: left; }
th { background: #f3f2ee; }
td.a { color: #1f5fbf; }
.texto p { margin: 0 0 6pt; text-align: justify; }
.paso { display: grid; grid-template-columns: 20pt 1fr; gap: 6pt; margin: 5pt 0; break-inside: avoid; }
.paso .n { width: 17pt; height: 17pt; border-radius: 50%; background: #2d8992; color: #fff; font-weight: 700; text-align: center; line-height: 17pt; font-size: 9pt; }
.paso b.t { display: block; }
.tip { background: #e4f3f5; border-left: 3pt solid #2d8992; border-radius: 4pt; padding: 5pt 9pt; margin: 6pt 0; break-inside: avoid; }
.salto { break-before: page; }
'''


def ejercicios_html(doc, resuelto):
    """los ejercicios de una práctica escrita en HTML: en blanco o con la respuesta escrita a mano debajo de cada ítem"""
    e = html.escape
    titulo, ejs = doc
    c = ''
    for ej in ejs:
        c += f'<div class="ej">{e(ej[0])}</div>'
        for it, r in ej[1]:
            c += f'<div class="it">• {e(it)}' + (f'<div class="mano">{e(r)}</div>' if resuelto else '<div style="height:16pt"></div>') + '</div>'
    return c


def doc_newton(css_fuentes):
    """la práctica del campus, pasada en limpio: en blanco y, en la hoja siguiente, la misma resuelta a mano"""
    e = html.escape
    texto = '<div class="texto">' + ''.join(f'<p>{e(p)}</p>' for p in NEWTON_TEXTO) + '</div>'
    hoja = lambda resuelta: f'<h1>{e(PRACTICA_NEWTON[0])}</h1>{texto}{ejercicios_html(PRACTICA_NEWTON, resuelta)}'
    cuerpo = hoja(False) + '<div class="salto"></div>' + hoja(True)
    mano = (f"@font-face{{font-family:Mano;src:url('file://{os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fuentes-mano', 'caveat-latin-500-normal.woff2')}')}}"
            ".mano{font-family:Mano;color:#1d4ed8;font-size:14pt;line-height:1.1;margin:1pt 0 4pt 6pt;transform:rotate(-.4deg)}")
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{e(PRACTICA_NEWTON[0])}</title><style>{css_fuentes}{CSS}{mano}</style></head><body>{cuerpo}</body></html>'


PASOS = [
    ('Preguntas de comprensión', 'Buscá el párrafo que habla de lo que preguntan y respondé <b>en español y con tus palabras</b>. No copies la oración en inglés.'),
    ('Traducción de frases', 'Casi siempre son frases nominales: encontrá el <b>núcleo</b> (el último sustantivo) y traducí de derecha a izquierda. <i>Increasingly powerful embedded systems</i> → sistemas embebidos cada vez más potentes.'),
    ('Referencia contextual', 'Buscá <b>hacia atrás</b> el sustantivo que el pronombre reemplaza y que coincide en número: <i>it/its</i> singular, <i>they/them/their</i> plural, <i>he/him/his</i> una persona. Probá reemplazarlo en la oración: si se entiende, está bien.'),
    ('Antónimos y sinónimos', 'Te dan una palabra que <b>no</b> está en el texto y una línea: buscá en esa línea la palabra opuesta (antónimo) o equivalente (sinónimo), de la misma clase (sustantivo, verbo, adjetivo).'),
    ('Cuadro de conectores', 'Por cada conector: su traducción, el <b>tipo de relación</b> y las dos ideas que une (la de antes y la de después), resumidas en español.'),
    ('Título y verdadero o falso', 'El título es el que cubre <b>todo</b> el texto, ni más amplio ni más chico. En el verdadero o falso mirá los detalles: <i>any</i> = cualquier, no «ningún».'),
    ('Afijos: la palabra correcta', 'Mirá qué clase de palabra pide el hueco: después de <i>the</i> o antes de <i>of</i>, un <b>sustantivo</b> (<i>-tion, -ment, -ness</i>); después de <i>can</i> o <i>to</i>, el <b>verbo</b> sin -s; con sujeto en tercera persona, el verbo con -s; delante de otro verbo, un <b>adverbio</b> (<i>-ly</i>).'),
]
CONECTORES_TABLA = [
    ('Adición', 'and, also, moreover, in addition, as well as', 'y, también, además'),
    ('Contraste', 'but, however, although, while, whereas, yet', 'pero, sin embargo, aunque, mientras que'),
    ('Causa', 'because, since, as, due to, because of', 'porque, ya que, debido a'),
    ('Consecuencia', 'so, therefore, thus, consequently, this is why, as a result', 'así que, por lo tanto, por eso, como resultado'),
    ('Condición', 'if, unless, provided that', 'si, a menos que, siempre que'),
    ('Finalidad', 'to, in order to, so that', 'para, con el fin de, para que'),
    ('Ejemplificación', 'such as, for example, for instance, like', 'como, tales como, por ejemplo'),
    ('Tiempo', 'when, then, after, before, until, meanwhile', 'cuando, luego, después, antes, hasta, mientras tanto'),
    ('Disyunción', 'either … or, neither … nor, whether … or', 'o … o, ni … ni, si … o'),
    ('Énfasis y aclaración', 'in fact, indeed, particularly · that is, i.e., in other words', 'de hecho, en particular · es decir, o sea'),
    ('Conclusión', 'in conclusion, to sum up', 'en conclusión, en resumen'),
]
PRONOMBRES = [
    ('it · its · itself', 'eso · su · sí mismo', 'algo singular'), ('they · them · their · themselves', 'ellos · los · sus · sí mismos', 'algo plural'),
    ('he · him · his', 'él · lo · su', 'un hombre'), ('she · her', 'ella · la, su', 'una mujer'),
    ('which · that', 'que · el cual', 'retoman el sustantivo de antes'), ('this · these', 'esto · estos', 'retoman una idea o algo cercano'),
]
PREFIJOS_TABLA = [
    ('un-', 'unable, unknown, unnecessary, unavailable'), ('in-', 'incorrect, invisible, inefficient, inaccessible'),
    ('im- (antes de p, b, m)', 'impossible, immobile'), ('il- (antes de l)', 'illegal'), ('ir- (antes de r)', 'irregular, irresponsible'),
    ('dis-', 'disconnected, disadvantage, disappear'), ('non-', 'non-renewable'), ('-ful ↔ -less', 'harmful ↔ harmless, useful ↔ useless, wired → wireless'),
]


def resumen_html(css_fuentes):
    tabla = lambda cab, filas: '<table><tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas) + '</table>'
    c = ('<h1>Inglés 1 · Cómo se encara el parcial</h1><p class="bajada">Es de lectocomprensión: un texto técnico en inglés y ejercicios que se responden en español. '
         'Con 7 o más, la materia queda aprobada. Los parciales y las prácticas resueltos están en los otros archivos.</p>')
    c += '<h2>Cada ejercicio</h2>' + ''.join(f'<div class="paso"><span class="n">{i}</span><div><b class="t">{t}</b>{x}</div></div>' for i, (t, x) in enumerate(PASOS, 1))
    c += '<h2>Conectores y su relación</h2>' + tabla(['Relación', 'En inglés', 'En español'], [(f'<b>{a}</b>', f'<i>{b}</i>', x) for a, b, x in CONECTORES_TABLA])
    c += '<div class="tip"><b>Idea uno e idea dos:</b> la idea uno es lo que está antes del conector y la idea dos, lo que viene después. Se escriben resumidas y en español.</div>'
    c += '<h2>Pronombres (referencia contextual)</h2>' + tabla(['En inglés', 'En español', 'Reemplaza a…'], [(f'<i>{a}</i>', b, x) for a, b, x in PRONOMBRES])
    c += ('<div class="tip"><b>Casos especiales:</b> <i>I, we</i> → <b>el autor</b>; <i>you</i> → <b>el lector</b>. En <i>It is important to study…</i> el <i>it</i> anticipa '
          'lo que viene después. <i>The former … the latter</i> = el primero … el segundo. <i>One</i> reemplaza un sustantivo (<i>the new one</i>).</div>')
    c += '<h2>Antónimos con prefijos y sufijos</h2>' + tabla(['Prefijo o sufijo', 'Ejemplos'], [(f'<b>{a}</b>', f'<i>{b}</i>') for a, b in PREFIJOS_TABLA])
    c += ('<h2>Frases nominales</h2><p>En inglés lo que describe va <b>antes</b> del sustantivo; en español, después. Encontrá el núcleo (el último sustantivo) y traducí de derecha a izquierda:</p>'
          + tabla(['En inglés', 'En español'], [(f'<i>{a}</i>', b) for a, b in (
              ('renewable energy sources', 'fuentes de energía renovable'), ('the self-generated clean energy trend', 'la tendencia de la energía limpia autogenerada'),
              ('short-range mobile transceivers', 'transceptores móviles de corto alcance'))]))
    apretado = 'h2{margin:9pt 0 4pt;padding-top:4pt} .paso{margin:3pt 0} td,th{padding:2.6pt 5pt} table{margin:3pt 0 5pt} .tip{margin:4pt 0}'   # que entre en dos hojas
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Inglés 1 · Cómo se encara el parcial</title><style>{css_fuentes}{CSS}{apretado}</style></head><body>{c}</body></html>'


def fuentes_css(carpeta):
    if not carpeta: return ''
    return ''.join(f"@font-face{{font-family:'Open Sans';font-weight:{p};src:url('file://{os.path.join(carpeta, f'open-sans-latin-{p}-normal.woff2')}') format('woff2')}}"
                   for p in (400, 600, 700) if os.path.exists(os.path.join(carpeta, f'open-sans-latin-{p}-normal.woff2')))


def imprimir(chromium, html_txt, pdf):
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'doc.html')
        open(h, 'w', encoding='utf-8').write(html_txt)
        subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--no-first-run', f'--print-to-pdf={pdf}', 'file://' + h], check=True, capture_output=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true')
    ap.add_argument('--fuente')
    a = ap.parse_args()
    q = armar_quiz()
    with open(os.path.join(RAIZ, 'quiz', 'ingles-1.json'), 'w', encoding='utf-8') as fh:
        json.dump(q, fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    print('práctica:', sum(len(s['preguntas']) for s in q['secciones']), 'ejercicios ·', ', '.join(f"{s['titulo']} {len(s['preguntas'])}" for s in q['secciones']))
    if not a.pdf:
        return
    import pymupdf
    chromium = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium')) if c and os.path.exists(c)), None)
    if not chromium: raise SystemExit('No encuentro Chromium (poné su ruta en la variable CHROMIUM).')
    css = fuentes_css(a.fuente)
    os.makedirs(DESTINO, exist_ok=True)
    meta = lambda t: {'title': t, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''}

    def guardar(doc, ruta, titulo):
        doc.set_metadata(meta(titulo))
        doc.save(ruta + '.tmp', garbage=3, deflate=True)
        doc.close()
        os.replace(ruta + '.tmp', ruta)

    with tempfile.TemporaryDirectory() as tmp:
        for nombre, html_txt, titulo in (('01-resumen-como-se-encara-el-parcial.pdf', resumen_html(css), 'Inglés 1 · Cómo se encara el parcial'),
                                         ('05-practica-del-campus-primera-ley-de-newton.pdf', doc_newton(css), f'Inglés 1 · {PRACTICA_NEWTON[0]}')):
            ruta = os.path.join(tmp, nombre)
            imprimir(chromium, html_txt, ruta)
            d = pymupdf.open(ruta)
            print(nombre, d.page_count, 'hojas')
            guardar(d, os.path.join(DESTINO, nombre), titulo)
        for nombre, titulo, fuente, plan in EN_PAPEL:
            n, atras = ingles_papel.anotar_pdf(os.path.join(FUENTES, fuente), plan, os.path.join(DESTINO, nombre), f'Inglés 1 · {titulo}', css, chromium)
            print(nombre, n, 'hojas' + (f' · {atras} respuestas en el desarrollo' if atras else ''))

if __name__ == '__main__':
    main()
