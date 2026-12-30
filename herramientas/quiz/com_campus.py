#!/usr/bin/env python3
"""Comunicación de Datos (COM): los parciales que se rindieron en el aula virtual, «en papel».
  · 1º parcial 2020, curso 3K2 (18/08/2020): 20 preguntas de teoría de la información, señales, códigos de línea,
    modulación y multiplexación.
  · 2º parcial teórico/práctico 2020, curso 3K1 (16/09/2020): 20 preguntas de medios de transmisión, cableado
    estructurado, fibra óptica, telefonía celular y satélites. Del mismo parcial hay cuatro intentos con preguntas
    sorteadas del banco: va el que se puede pasar entero (los otros tienen figuras para arrastrar etiquetas cuya
    ubicación correcta la revisión no muestra).
  · 3º evaluación parcial 2021, curso 3K1 (10/11/2021): 20 preguntas de modelo OSI, conmutación y tecnologías de
    acceso de última milla. La copia está sin corregir; las respuestas se cotejaron con las revisiones de la cátedra.
Se rehace cada página como se ve en el campus (el recuadro «Pregunta N» con «Puntúa como», las opciones con su
círculo o su cuadradito, los casilleros y las palabras para arrastrar). Encima va la resolución a mano: el círculo
en la opción correcta, la cruz en los cuadraditos y lo que se completa, escrito adentro de cada casillero. Abajo,
después de la línea punteada, el desarrollo de las cuentas y los códigos de línea. Sin datos del intento.
Las figuras son las de la cátedra (quiz/img/com/); con --origen se vuelven a sacar de los PDF del campus.
Salida: material/comunicacion-de-datos/p1/parciales/parcial-1-2020-3k2-resuelto.pdf
        material/comunicacion-de-datos/p2/parciales/parcial-2-2020-3k1-resuelto.pdf
        material/comunicacion-de-datos/p3/parciales/parcial-3-2021-3k1-resuelto.pdf
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/com_campus.py [--origen CARPETA]
"""
import glob, math, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                                                     # noqa: E402
from led_campus import q, checks, radios, sel, inp, fichas, mt, nota, guardar_pdf   # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'comunicacion-de-datos')
IMG = os.path.join(RAIZ, 'quiz', 'img', 'com')

# figura → (patrón del PDF dentro de la carpeta de origen, xref de la imagen)
FIGURAS = {
    'p1-am-a.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 187),
    'p1-am-b.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 188),
    'p1-am-c.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 190),
    'p1-am-d.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 191),
    'p1-am-e.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 193),
    'p1-b8zs-estrategia.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 204),
    'p1-b8zs-a.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 205),
    'p1-b8zs-b.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 206),
    'p1-b8zs-c.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 207),
    'p1-b8zs-d.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 208),
    'p1-b8zs-e.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 209),
    'p1-mux-1.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 219),
    'p1-mux-2.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 220),
    'p1-mux-3.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 221),
    'p1-mux-4.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 222),
    'p1-log-e.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 235),
    'p1-log-10.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 236),
    'p1-log-2.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 237),
    'p1-constelacion.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 256),
    'p1-hdb3.png': ('1° Parcial/1P - Pregunteros - COM/1P - COM - Rejunte.pdf', 257),
    'p2-herramienta.png': ('2° Parcial/2P - Pregunteros - COM/2do Parcial teórico_Práctico - Curso 3K1_ Revisión del intento (2).pdf', 26),
    'p2-anext.png': ('2° Parcial/2P - Pregunteros - COM/2do Parcial teórico_Práctico - Curso 3K1_ Revisión del intento (2).pdf', 41),
}

CSS = """
.av .resp .caja .mano { white-space: nowrap; }
.av .cont .fig { display: block; margin: 5pt 0; }
.av .opc .fig { display: inline-block; margin: 0; vertical-align: top; }
.av .mux { display: flex; align-items: center; gap: 8pt; margin: 4pt 0; }
.av .mux .fig { margin: 0; }
.av b.op { font-weight: 700; }
.av .opc .circ { transform: rotate(-2deg); }   /* las opciones largas: sin inclinar tanto, para no pisar la de abajo */
.av .quitar { color: #0f6cbf; font-size: 8.8pt; margin: 3pt 0 0 30pt; }
.dev table.t td, .dev table.t th { padding: 1.5pt 4pt; text-align: center; }
.dev table.t td.izq, .dev table.t th.izq { text-align: left; }
.dev .mal { background: #fde68a; }
"""


def extraer(origen):
    import pymupdf
    pymupdf.TOOLS.mupdf_display_errors(False)
    os.makedirs(IMG, exist_ok=True)
    abiertos = {}
    for nombre, (rel, xref) in FIGURAS.items():
        ruta = os.path.join(origen, rel)
        assert os.path.exists(ruta), ruta
        doc = abiertos.setdefault(ruta, pymupdf.open(ruta))
        pix = pymupdf.Pixmap(doc, xref)
        if pix.n - pix.alpha > 3:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        smask = doc.extract_image(xref).get('smask')
        if smask:                                   # la transparencia va aparte: sin ella el fondo sale negro
            pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(doc, smask))
        pix.save(os.path.join(IMG, nombre))
    print('figuras:', len(FIGURAS), '→', os.path.relpath(IMG, RAIZ))


def fig(nombre, ancho):
    ruta = os.path.join(IMG, nombre)
    assert os.path.exists(ruta), f'falta {ruta}: correr con --origen'
    return f'<img class="fig" src="file://{ruta}" style="width:{ancho}pt" alt="">'


def resp(v, w=None):
    st = f' style="width:{w}pt"' if w else ''
    return f'<div class="resp">Respuesta: <span class="caja"{st}><span class="mano">{v}</span></span></div>'


def pagina(miga, titulo, fecha, bloques, dev=''):
    partes = miga.split(' / ')
    m = ' / '.join(partes[:-1]) + f' / <span>{partes[-1]}</span>'
    return f'<style>{CSS}</style><div class="av"><div class="miga">{m}</div><h1>{titulo}</h1><div class="fecha">{fecha}</div>' + ''.join(bloques) + '</div>' + dev


def desarrollo(titulo, filas):
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{titulo}</span></div><div class="filas">'
    for n, pts, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">{pts}</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


# ───────────────────────── códigos de línea (se comprueban las figuras) ─────────────────────────
def b8zs(bits, ultimo):
    """AMI con sustitución de 8 ceros: 000VB0VB (si el último pulso fue +: 000+-0-+; si fue -: 000-+0+-)"""
    out, i = [], 0
    while i < len(bits):
        if bits[i:i + 8] == '0' * 8:
            s = '000+-0-+' if ultimo == '+' else '000-+0+-'
            out += list(s); i += 8                 # el último pulso de la sustitución tiene la polaridad del anterior
            continue
        if bits[i] == '1':
            ultimo = '-' if ultimo == '+' else '+'
            out.append(ultimo)
        else:
            out.append('0')
        i += 1
    return out


def hdb3(bits, ultimo, pulsos=0):
    """AMI con sustitución de 4 ceros: 000V si hubo un número impar de pulsos desde la última V; si no, B00V"""
    out, i = [], 0
    while i < len(bits):
        if bits[i:i + 4] == '0000':
            if pulsos % 2:
                out += ['0', '0', '0', ultimo + 'V']                    # V repite la polaridad del último pulso
            else:
                b = '-' if ultimo == '+' else '+'
                out += [b + 'B', '0', '0', b + 'V']; ultimo = b
            pulsos = 0; i += 4
            continue
        if bits[i] == '1':
            ultimo = '-' if ultimo == '+' else '+'
            out.append(ultimo); pulsos += 1
        else:
            out.append('0')
        i += 1
    return out


def fila_codigo(bits, pulsos, marcar=()):
    cab = ''.join(f'<th>{k + 1}</th>' for k in range(len(bits)))
    b = ''.join(f'<td>{x}</td>' for x in bits)
    pulsos = [x.replace('-', '−') for x in pulsos]
    p = ''.join(f'<td class="mal">{x}</td>' if k in marcar else f'<td>{x}</td>' for k, x in enumerate(pulsos))
    return cab, b, p


# ───────────────────────── 1º parcial 2020 · 3K2 ─────────────────────────
def parcial1():
    b = []
    am = ''.join(f'<div><span class="radio{" si" if k == 0 else ""}"></span><span>{"<span class=circ>a.</span>" if k == 0 else chr(97 + k) + "."}</span>'
                 f'<span>{fig(f"p1-am-{chr(97 + k)}.png", w)}</span></div>' for k, w in enumerate((200, 150, 200, 150, 200)))
    b.append(q(1, '<p>Indique cuáles de los siguientes gráficos corresponde al <mark>espectro de una señal modulada en AM</mark>:</p>'
                  '<div class="sel1">Seleccione una:</div><div class="opc">' + am + '</div>' +
                  nota('la portadora en ±f<sub>c</sub> y las dos bandas laterales, de f<sub>c</sub> − W a f<sub>c</sub> + W'), '3,00'))
    bits2 = '1100000000110000010'
    p2 = b8zs(bits2, '-')
    assert ''.join(p2) == '+-000-+0+-+-00000+0', p2
    ops2 = ''.join(f'<div><span class="radio{" si" if k == 4 else ""}"></span><span>{"<span class=circ>e.</span>" if k == 4 else chr(97 + k) + "."}</span>'
                   f'<span>{fig(f"p1-b8zs-{chr(97 + k)}.png", 250)}</span></div>' for k in range(5))
    b.append(q(2, '<p>Teniendo en cuenta la secuencia de bits y la estrategia para construir el código <mark>B8ZS</mark>, indicar cuál de las opciones presentadas está correcta:</p>' +
                  fig('p1-b8zs-estrategia.png', 150) + '<div class="sel1">Seleccione una:</div><div class="opc">' + ops2 + '</div>' +
                  nota('los 8 ceros van después de un pulso − → 000−+0+− <span class="atras">(sigue atrás)</span>'), '3,00'))
    b.append(q(3, '<p>Se deben disminuir los niveles de cuantificación buscando de separa más la distancia entre cada uno de ellos para así, aumentar la calidad de la señal PCM</p>' +
                  radios(['Verdadero', 'Falso'], 1, 'sin') + nota('menos niveles → más error de cuantificación: la calidad baja'), '3,00'))
    b.append(q(4, '<p>Una manera de representar una señal periódica, es mediante su ' + inp('Serie de Fourier', 100) + '. Esta, tiene la ventaja de expresar la misma función como una ' +
                  inp('suma', 60) + ' de senos y cosenos.</p>' +
                  fichas(['Serie de Fourier', 'Transformada de Fourier', 'Integral de Fourier', 'suma', 'integral', 'derivada']), '6,00'))
    assert round(1 / 5e-6) == 200000
    b.append(q(5, '<p>¿Cuál es la <mark>tasa de bits</mark> que se logra por un canal si se utilizan símbolos equiprobables de 5μs? (utilizar sólo números, sin punto separador de miles)</p>' +
                  resp('200000'), '6,00'))
    mux = [('p1-mux-1.png', 230, 'TDM'), ('p1-mux-2.png', 95, 'CDM'), ('p1-mux-3.png', 160, 'FDM'), ('p1-mux-4.png', 230, 'WDM')]
    b.append(q(6, '<p>Identifique con sus siglas los diferentes tipos de <u>multiplexación</u>:</p>' +
                  ''.join(f'<div class="mux">{fig(f, w)}<span>→</span>{sel(s, 54)}</div>' for f, w, s in mux), '3,00'))
    b.append(q(7, '<p>Indique el nombre que recibe cada <mark>Unidad de información</mark></p>' +
                  ''.join(f'<div class="mux">{fig(f, 52)}{sel(s, 66)}</div>' for f, s in (('p1-log-e.png', 'nat'), ('p1-log-10.png', 'hartley'), ('p1-log-2.png', 'bit'))), '10,00'))
    b.append(q(8, '<p>Indique cuáles de las siguientes son <mark>fuentes de tensión contInua (DC)</mark>:</p>' +
                  checks(['Fuente de PC', 'Energía suministrada por la red eléctrica', 'Pila', 'UPS', 'Bateria de Auto', 'Panel solar compuesto por células fotovoltaicas',
                          'Dínamo (de un automóvil)'], {0, 2, 4, 5, 6}, 'abc') + nota('la red eléctrica y la salida de la UPS son alternas'), '4,00'))
    assert round(-10 * math.log10(0.5)) == 3
    b.append(q(9, '<p>Si a la salida de un circuito de comunicaciones se mide que la potencia es la mitad de la potencia suministrada en la entrada, se dice que hubo una '
                  '<mark>atenuación en dB</mark>, de (indicar sólo valores numéricos, sin signos ni unidades:</p>' + resp('3'), '6,00'))
    b.append(q(10, '<p>Si se desea convertir a digital una señal de audio de buena calidad con frecuencias entre 100 y 20.000 Hz, se deberá utilizar una <mark>frecuencia de muestreo</mark> '
                   '(en KHz) de al menos: (utilizar sólo números sin punto de separación y sin unidades)</p>' + resp('40'), '3,00'))
    b.append(q(11, '<p>¿Con qué siglas se conoce la banda del espectro radioeléctrico utilizado por las comunicaciones celulares móviles y las redes inalámbricas Wi-Fi? '
                   '(utilizar sólo letras mayúsculas sin espacio entre ellas)</p>' + resp('UHF') + nota('UHF: 300 MHz a 3 GHz (celulares, Wi-Fi 2,4 GHz)'), '6,00'))
    b.append(q(12, '<p>¿A qué tipo de modulación corresponde la siguiente constelación?</p>' + fig('p1-constelacion.png', 150) + resp('16PSK') +
                   nota('16 puntos, todos con la misma amplitud: solo cambia la fase'), '3,00'))
    b.append(q(13, '<p>La transmisión serie de la información digital (bits) a través de un cable único u otros medios es menos efectiva en cuanto a costo que la transmisión en paralelo a través de múltiples cables</p>' +
                   radios(['Verdadero', 'Falso'], 1, 'sin') + nota('un solo cable es más barato'), '4,00'))
    bits14 = '10000011000001'
    p14 = hdb3(bits14, '+')
    dibujado = ['-', '0', '0', '0', '-V', '0', '+', '-', '0', '0', '0', '+V', '0', '-']
    assert [x[0] for x in p14] == ['-', '0', '0', '0', '-', '0', '+', '-', '+', '0', '0', '+', '0', '-'], p14
    dif = [k for k in range(len(p14)) if p14[k][0] != dibujado[k][0]]
    assert dif == [8], dif                                                # solo el lugar 9: falta el pulso B positivo
    b.append(q(14, '<p>Indique si la siguiente secuencia de bits codificadas en <mark>HDB3</mark> es correcta o tiene algún error; en tal caso seleccione la opción correcta:</p>' +
                   fig('p1-hdb3.png', 300) +
                   radios(['Está incorrecta; falta un bit positivo en el lugar 9', 'Está incorrecta: hay un bit negativo de más en el lugar 1', 'Está incorrecta: hay un bit positivo de más en el lugar 7',
                           'Está incorrecta: hay un bit positivo de más en el lugar 12', 'Esta correcta'], 0) +
                   nota('9 a 12: dos pulsos desde la última V → B00V <span class="atras">(sigue atrás)</span>'), '3,00'))
    b.append(q(15, '<p>Indique cuáles de las siguientes opciones permiten <mark>aumentar la capacidad</mark> para transmitir bits, de una canal:</p>' +
                   checks(['Aumento de la Relación Señal a Ruido', 'Aumento del Ancho de Banda', 'Reducción del ancho de banda', 'Reducción de la relación señal a ruido presente en el canal',
                           'Disminución del ruido presente en el canal'], {0, 1, 4}, 'abc') + nota('Shannon: C = B · log₂(1 + S/N)'), '10,00'))
    b.append(q(16, '<p>La calidad de un sistema analógico se mide por la ' + inp('Relación Señal a Ruido (SNR)', 150) + '</p>' +
                   fichas(['Relación Señal a Ruido (SNR)', 'Tasa de error de bits', 'Direccionalidad']) + nota('la tasa de error de bits es la de un sistema digital'), '4,00'))
    b.append(q(17, '<p>Indique cuáles de las siguientes son <mark>fuentes de tensión contInua (DC)</mark>:</p>' +
                   checks(['Alternador (de un automóvil)', 'Fuente de PC', 'Panel solar compuesto por células fotovoltaicas', 'Pila', 'Centrales hidroeléctricas', 'Bateria de Auto',
                           'Energía suministrada por la red eléctrica'], {1, 2, 3, 5}, 'abc'), '4,00'))
    b.append(q(18, '<p>La finalidad de los transductores de salida es ' + inp('convertir', 66) + ' la señal procesada por el sistema en algún tipo de ' + inp('información', 74) +
                   ' capaz de ser interpretada por el receptor</p>' +
                   fichas(['convertir', 'modulación', 'modular', 'multiplexar', 'multiplexación', 'información', 'señal eléctrica', 'dato']), '5,00'))
    assert 2 * 10e6 * math.log2(4) == 40e6
    b.append(q(19, '<p>Un medio de transmisión de cables de cobre UTP tiene un ancho de banda de 10 MHz ¿Cuántos bits/s se pueden enviar si se utilizan señales digitales de cuatro niveles? '
                   'Supóngase que se trata de un canal ideal sin ruido</p>' +
                   radios(['20 Mb/s', '10 Mb/s', '10 Mb/s', '40 MBytes', '40 Mb/s'], 4) + nota('sin ruido → Nyquist <span class="atras">(sigue atrás)</span>'), '10,00'))
    b.append(q(20, '<p>¿Cuáles de los siguientes son <mark>estándares de transmisión de bits en paralelo</mark>?</p>' +
                   checks(['Centronics', 'USB', 'RS232-C', 'LPT', 'Cable Modem'], {0, 3}) + nota('USB y RS-232-C son serie'), '4,00'))

    cab, fb, fp = fila_codigo(bits2, p2)
    cab14, fb14, fp14 = fila_codigo(bits14, [x.replace('V', '<sup>V</sup>').replace('B', '<sup>B</sup>') for x in p14], marcar=(8,))
    dev = desarrollo('1er Parcial - 3k2 - 2020 · 18/08/2020', [
        (2, '3,00', '<p>B8ZS es AMI (los unos alternan + y −) y cada grupo de 8 ceros se reemplaza según el último pulso. Empezando con +:</p>' +
         f'<table class="t"><tr><th class="izq">lugar</th>{cab}</tr><tr><th class="izq">bit</th>{fb}</tr><tr><th class="izq">B8ZS</th>{fp}</tr></table>' +
         '<div class="mano">Los ceros 3 a 10 siguen a un pulso − → 000−+0+−; el 11 vuelve a alternar (+) y los 5 ceros del final quedan en 0 porque no llegan a 8: es el dibujo de la e.</div>'),
        (5, '6,00', '<div class="mano">Un bit por símbolo: R = 1 / T = 1 / 5 µs = 200.000 bits/s</div>'),
        (9, '6,00', '<div class="mano">A = 10 · log(P<sub>s</sub> / P<sub>e</sub>) = 10 · log(1/2) = −3 dB → se pierden 3 dB</div>'),
        (10, '3,00', '<div class="mano">Nyquist: f<sub>m</sub> ≥ 2 · f<sub>máx</sub> = 2 · 20.000 Hz = 40.000 muestras/s = 40 kHz</div>'),
        (14, '3,00', '<p>HDB3: AMI y cada grupo de 4 ceros se reemplaza por 000V (si desde la última V hubo un número impar de pulsos) o por B00V (si fue par); '
                     'V repite la polaridad del pulso anterior y B la alterna:</p>' +
         f'<table class="t"><tr><th class="izq">lugar</th>{cab14}</tr><tr><th class="izq">bit</th>{fb14}</tr><tr><th class="izq">HDB3</th>{fp14}</tr></table>' +
         '<div class="mano">2 a 5: un pulso antes (impar) → 000V, V = −. 9 a 12: dos pulsos desde esa V (+ y −, par) → B00V con B = + y V = +. '
         'En la figura el lugar 12 tiene la V positiva pero el 9 quedó en 0: falta el pulso B positivo del lugar 9.</div>'),
        (19, '10,00', '<div class="mano">C = 2 · B · log₂ M = 2 · 10 MHz · log₂ 4 = 2 · 10 MHz · 2 = 40 Mb/s</div>'),
    ])
    return pagina('Página Principal / Mis cursos / ISI_COM_3K1y3K2 / 1er Parcial / 1er Parcial - 3k2 - 2020', '1er Parcial - 3k2 - 2020',
                  'Aula virtual · martes 18 de agosto de 2020', b, dev)


# ───────────────────────── 2º parcial 2020 · 3K1 ─────────────────────────
def parcial2():
    b = []
    b.append(q(1, '<p>¿Cuáles de los siguientes se pueden considerar <mark>factores que aumentan la atenuación</mark> en un conductor de fibra óptica?</p>' +
                  checks(['Excesiva cantidad de canales multiplexados en WDM', 'Dispersión cromática', 'Radiación nuclear', 'Bandas de absorción', 'Interferencias electromagnéticas externas',
                          'Radios de curvatura inapropiados (demasiado pequeños)', 'Conductores de fibra óptica próximos que conducen otras señales de comunicaciones', 'Humedad ambiente'],
                         {1, 2, 3, 5}) + nota('la fibra no sufre EMI ni diafonía'), '1,00'))
    b.append(q(2, '<p>El nivel de protección del ' + inp('STP', 40) + ' ante perturbaciones externas es mayor al ofrecido por ' + inp('UTP', 40) +
                  '. Sin embargo es más costoso y requiere más instalación. Por esto, la pantalla del ' + inp('STP', 40) +
                  ' para que sea más eficaz requiere una configuración de interconexión con tierra (dotada de continuidad hasta el terminal).</p>' +
                  fichas(['Patch pannel', 'Wireless', 'STP', 'UTP', 'Multipar telefónico', 'Coaxil', 'Fibra Optica', 'Par telefónico']), '1,00'))
    b.append(q(3, '<p>¿Cuál es el conductor preferido para implentar el <mark>backbone de campus</mark>?</p>' + resp('Fibra Optica'), '1,00'))
    b.append(q(4, '<p>Indique qué factores pueden producir un <mark>aumento del NEXT</mark>:</p>' +
                  checks(['Demasiado retiro del plástico protector de los cables', 'Humedad en los conductor por los que pasan los cables',
                          'Terminaciones de cables mal armadas (demasiado destrenzado de los pares)', 'Disminución de la sección de los conductores', 'Mala conexión del blindaje',
                          'La frecuencia de la señal', 'Mal crimpeado de los conectores'], {2, 4, 5}) + nota('a más frecuencia, más acoplamiento entre pares'), '1,00'))
    b.append(q(5, '<p>La herramienta de la figura, se usa para:</p>' + fig('p2-herramienta.png', 200) +
                  checks(['Empalar dos fibras ópticas multimodo', 'Conectar los cables UTP a un panel de conexión (patch pannel) en el armario', 'Empalar dos fibras ópticas monomodo',
                          'Impactar un jack RJ45 en la toma de pared (roseta)', 'Crimpear un conector RJ45 a un cable UTP'], {1, 3}) +
                  nota('herramienta de impacto (110): el RJ45 se crimpea con la pinza'), '1,00'))
    b.append(q(6, '<p>¿Cuales de los siguientes son estándares de <mark>telefonía celular movil analógica</mark>?</p>' +
                  checks(['NMT', 'UMTS', 'CDMA 2000', 'GSM', 'Claro', 'Multicom', 'AMPS'], {0, 6}) + nota('1ª generación; GSM ya es digital (2G)'), '1,00'))
    b.append(q(7, '<p>¿Cómo se denomina el subsistema donde se conecta el acceso del proveedor de conectividad a Internet (o telefonía)?</p>' +
                  radios(['Subsistema troncal (backbone)', 'Cruzada telefónica', 'Area de Acceso', 'Armario de telecomunicaciones', 'Facilidad de Entrada'], 4, 'sin'), '1,00'))
    b.append(q(8, '<p>La categoría de mayor ancho de banda utilizada hoy en día en instalaciones de cableado estructurado, es la categoría 1</p>' +
                  radios(['Verdadero', 'Falso'], 1, 'sin') + nota('es la 6A (500 MHz)'), '1,00'))
    b.append(q(9, '<p>Las señales de radiocomunicaciones sólo se propagan por la atmósfera terrestre (o sea, donde hay aire) no existiendo propagación electromagnética en el vacío</p>' +
                  radios(['Verdadero', 'Falso'], 1, 'sin') + nota('las ondas electromagnéticas viajan en el vacío (satélites)'), '1,00'))
    b.append(q(10, '<p>Indique cuál de los siguientes conectores es usado en cableado estructurado para armar la <mark>toma de red del área de trabajo</mark>:</p>' +
                   radios(['ST', 'SC', 'RJ 36', 'FC', 'BNC', 'Jack RJ 45', 'Plug RJ 45', 'LC'], 5, 'sin'), '1,00'))
    b.append(q(11, '<p>¿Cuáles de las siguientes son normas de cableado estructurado para telecomunicaciones multipropósito? ' + inp('ISO/IEC 11801', 88) + ' , ' +
                   inp('ANSI/EIA/TIA 568', 104) + '</p>' + fichas(['ISO/IEC 11801', 'ISO', 'IEEE 802.3', 'IRAM 569', 'IEEE 802.11', 'ANSI/EIA/TIA 568']), '1,00'))
    b.append(q(12, '<p>¿Cuáles de las siguientes son <mark>causas que provocan la atenuación</mark> de una señal en un conductor de Fibra óptica?</p>' +
                   checks(['Humedad', 'Absorción intrínseca', 'Microcurvaturas en la instalación del conductor de fibra óptica', 'Profundidad de enterramiento del cable de fibra óptica',
                           'Material del revestimiento del cable de fibra óptica', 'Cantidad de longitudes de onda multiplexadas dentro de la Fibra Optica', 'Dispersión Rayleigh',
                           'Tipo de terreno donde se instala el conductor de fibra óptica'], {1, 2, 6}), '1,00'))
    b.append(q(13, '<p>¿Cuál de los siguientes, son instrumentos con los cuales se realiza la <mark>certificación</mark> de un cableado?</p>' +
                   radios(['Analizador de espectro', 'OTDR', 'Multímetro digital', 'Probadores de cable UTP', 'Certificadores de cableado'], 4, 'sin'), '1,00'))
    b.append(q(14, '<p>Indicar a qué tipo de perturbación hace referencia la siguiente figura:</p>' + fig('p2-anext.png', 230) +
                   radios(['Mapa de cableado incorrecto', 'Interferencias electromagnéticas externas (EMI)', 'PSNEXT', 'ANEXT', 'PSFEXT'], 3, 'sin') +
                   nota('los que perturban son los cables vecinos (alien NEXT)'), '1,00'))
    b.append(q(15, '<p>¿En qué aplicaciones de comunicaciones se prefiere utilizar <mark>cables coaxiles</mark>?</p>' +
                   checks(['Conexión entre servidores en un Data Center', 'Red telefónica', 'Redes de CATV',
                           'Conexión del transmisor a la antena en un sistema de comunicaciones inalámbricas (por ejemplo Wi-Fi)', 'Redes de computadoras'], {2, 3}), '1,00'))
    b.append(q(16, '<p>¿Qué factor limita principalmente la <mark>vida útil de un satélite</mark> de comunicaciones?</p>' +
                   radios(['La cantidad de combustible que puede llevar', 'La cantidad de canales de radio que puede utilizar', 'La cantidad de baterías que puede recargar',
                           'La cantidad de transponder que puede llevar', 'La velocidad de desplazamiento'], 0, 'sin') +
                   nota('sin combustible no puede corregir su órbita'), '1,00'))
    b.append(q(17, '<p>La forma en que se indica el tamaño de un conductor de comunicaciones es utilizando la nomenclatura AWG.</p>'
                   '<p>Indique cuál es el número con el que se expresa el grosor de un cable UTP utilizado en cableado estructurado que responda a la <mark>categoría 5</mark></p>' +
                   resp('24') + nota('las 6A, 7 y 8 son 23 AWG'), '1,00'))
    b.append(q(18, '<p>¿Cómo se llama el proceso de transferir una llamada en curso entre dos células cuando el móvil se desplaza?</p>' + resp('Hand Over'), '1,00'))
    b.append(q(19, '<p>Si necesito implementar un sistema de comunicaciones de gran ancho de banda y que posea estabilidad en la tasa de bits de funcionamiento, preferiré instalar una red '
                   'con cableado estructurado, en lugar de una red inalámbrica</p>' + radios(['Verdadero', 'Falso'], 0, 'sin'), '1,00'))
    b.append(q(20, '<p>Si debo armar 30 cables de conexión (patch cord) para un Laboratorio de informática; ¿cuántos conectores RJ45 necesitaré comprar (al menos)?</p>' +
                   resp('60') + nota('2 conectores por cable: 30 · 2 = 60'), '1,00'))
    return pagina('Página Principal / Mis cursos / ISI_COM_3K1y3K2 / UNIDAD 4 / 2do Parcial teórico/Práctico - Curso 3K1', '2do Parcial teórico/Práctico - Curso 3K1',
                  'Aula virtual · miércoles 16 de septiembre de 2020', b)


# ───────────────────────── 3º parcial 2021 · 3K1 ─────────────────────────
def negrita(ops):
    return [f'<b class="op">{o}</b>' for o in ops]


def quitar():
    return '<div class="quitar">Quitar mi elección</div>'


def parcial3():
    b = []
    b.append(q(1, '<p>Un Modem Dial Up está conectado, individualmente a la central telefónica, a través del tramo de red que se denomina última milla, por lo tanto, no es necesario establecer el enlace.</p>' +
                  radios(['Verdadero', 'Falso'], 1) + quitar() + nota('el dial up llama y establece el enlace cada vez'), '0,50'))
    b.append(q(2, '<p><b>Dentro de la capa OSI, la función de <mark>cifrado de datos</mark> se realiza en el nivel de:</b></p>' +
                  radios(negrita(['Presentación', 'Red', 'Transporte', 'Sesión']), 0) + quitar(), '0,50'))
    b.append(q(3, '<p>En los circuitos virtuales:</p>' +
                  radios(['No es necesario tener una ruta fijada', 'Cada estación tiene un solo circuito virtual', 'Se fija una ruta previa al envió de cada paquete'], 2) + quitar() +
                  nota('la ruta se arma antes y todos los paquetes la siguen'), '0,50'))
    b.append(q(4, '<p><b>¿A qué nivel OSI corresponden las funciones de <mark>encaminamiento</mark>?</b></p>' +
                  radios(negrita(['El nivel de red', 'El nivel de sesión', 'El nivel de transporte', 'El nivel de enlace']), 0) + quitar(), '0,50'))
    b.append(q(5, '<p>¿Cuáles son los parámetros que definen la <mark>velocidad de transmisión</mark> de los canales descendentes en las distintas tecnologías de acceso a internet de última milla?</p>' +
                  checks(['Ancho de banda del canal', 'Relación señal ruido del canal', 'Niveles de modulación de la señal transmitida', 'Distribución espectral de potencia de la señal recibida'],
                         {0, 1, 2}, 'abc') + nota('C = 2B · log₂ M; la S/N fija cuántos niveles se pueden usar'), '0,50'))
    b.append(q(6, '<p>ASDL utiliza, para la transmisión y recepción de datos, la porción del espectro que va desde:</p>' +
                  checks(['160 a 1100 [KHz]', '4 a 1100 [KHz]', '200 a 1100 [KHz]', '26 a 1100 [KHz]'], {3}, 'abc') +
                  nota('de 0 a 4 kHz va la voz (POTS) <span class="atras">(sigue atrás)</span>'), '0,50'))
    b.append(q(7, '<p>El modelo OSI es:</p>' +
                  radios(['Una norma de aplicación', 'Un estándar de comunicaciones', 'Un lineamiento funcional para las tareas de comunicaciones'], 2) + quitar() +
                  nota('dice qué hace cada capa, sin fijar protocolos'), '0,50'))
    assert 8e6 * math.log2(256) == 64e6
    b.append(q(8, '<p>Calcule la <mark>máxima capacidad de un canal descendente (SC-QAM)</mark> para DOCSIS 3.0, en Argentina</p>' +
                  radios(['64 Kbps', '32 Kbps', '32 Mbps', '64 Mbps'], 3) + quitar() + nota('256-QAM: 8 bits por símbolo <span class="atras">(sigue atrás)</span>'), '0,50'))
    b.append(q(9, '<p>¿A qué velocidad muestrean las compañías telefónicas?</p>' +
                  radios(['4800 [baudios]', '6000 [muestras/segundo]', '8000 [muestras/segundo]', '6000 [bits/segundo]', '8000 [baudios]'], 2) + quitar() +
                  nota('canal de voz de 4 kHz → 2 · 4000 = 8000 muestras/s'), '0,50'))
    b.append(q(10, '<p>En la conmutación de circuitos, si transmitimos datos, la línea esta inactiva gran parte del tiempo, y los nodos deben transmitir a la misma velocidad. '
                   'Esto puede resolverse con conmutación de paquetes</p>' + radios(['Falso', 'Verdadero'], 1) + quitar(), '0,50'))
    b.append(q(11, '<p>¿Cuál de estas aseveraciones es correcta?</p>' +
                   checks(['La función del DSLAM es multiplexar la transmisión de datos hacia la red de Última Milla',
                           'El DSLAM dispone de una menor cantidad de ATU-C para atender la demanda de los ATU-R, por lo tanto, primero se debe establecer el enlace entre el ATU-R y el ATU-C antes de enviar los datos.',
                           'El DSLAM es el dispositivo que permite interconectar la Última Milla con el ISP',
                           'El Splitter conecta las señales de alta frecuencia con el sistema POTS y las señales de baja frecuencia con el sistema ADSL'], {2}, 'abc') +
                   nota('ADSL queda siempre conectado (un ATU-C por línea); el splitter es al revés: lo bajo al teléfono'), '0,50'))
    assert 4312.5 * 15 == 64687.5
    b.append(q(12, '<p>Calcule la <mark>máxima capacidad de un canal DMT</mark></p>' +
                   radios(['64.68 Kbps', '32 Kbps', '64.68 Mbps', '32 Mbps'], 0) + quitar() + nota('4312,5 baudios · 15 bits <span class="atras">(sigue atrás)</span>'), '0,50'))
    b.append(q(13, '<p>¿Cuál de las siguientes opciones son ejemplo de <mark>conmutación asíncrona</mark>?</p>' +
                   checks(['Aplicaciones de mensajería', 'Correo electrónico', 'Chat', 'Video llamadas', 'Herramientas de administración de tareas'], {0, 1, 4}, 'abc') +
                   nota('el mensaje queda guardado hasta que el otro lo lee'), '0,50'))
    b.append(q(14, '<p><b>¿Cuál es el nombre de la PDU de capa 2 del modelo OSI?</b></p>' +
                   radios(negrita(['MAC', 'Trama', 'Segmento', 'Paquete']), 1) + quitar(), '0,50'))
    b.append(q(15, '<p>En el modelo OSI las capas se dividen en:</p>' +
                   radios(['Capas físicas, capas de control y capas de aplicación', 'Servicios de transporte capas 1, 2, 3 y 4, Servicios de soporte al usuario capas 5, 6, 7',
                           'Servicios de red, capas 1, 2 y 3, servicio de control capas 4 y5 y servicios de usuario capas 6 y 7'], 2) + quitar(), '0,50'))
    b.append(q(16, '<p><b>En el Modelo de referencia para la interconexión de sistemas abiertos (OSI), indicar cuál de los siguientes niveles <mark>no soporta</mark> la función o servicio de corrección de errores:</b></p>' +
                   radios(negrita(['Red', 'Enlace', 'Aplicación', 'Físico']), 3) + quitar() + nota('el físico solo pasa bits'), '0,50'))
    b.append(q(17, '<p>Se denomina <mark>última milla</mark> al tramo del enlace entre:</p>' +
                   checks(['El ATU-R y el DSLAM', 'Ninguna correcta', 'El ATU-C y el BAS', 'El ATU-R y el Gabinete de distribución', 'El ATU-C y el ISP', 'El ATU-C y el DSLAM'], {0, 3}, 'abc') +
                   nota('el par de cobre del abonado; el ATU-C está dentro del DSLAM'), '0,50'))
    b.append(q(18, '<p>¿Cuál de estas afirmaciones es correcta?</p>' +
                   checks(['La función del DSLAM es multiplexar la transmisión de datos hacia la red de Última Milla', 'La función del DSLAM es demultiplexar la transmisión de datos hacia la red de Última Milla',
                           'La función del DSLAM es demultiplexar la transmisión de datos hacia la red de Transporte (típicamente una red ATM)'], {2}, 'abc'), '0,50'))
    b.append(q(19, '<p><b>¿Qué nivel del modelo OSI subdividen los subniveles LLC y MAC especificados por el IEEE?</b></p>' +
                   radios(negrita(['El nivel de enlace', 'El nivel de transporte', 'El nivel físico', 'El nivel de red']), 0) + quitar(), '0,50'))
    b.append(q(20, '<p>La conmutación de circuitos implica:</p>' +
                   radios(['Hay un circuito previamente establecido', 'Establecimiento del circuito, transmisión de datos y desconexión', 'Camino virtual, transferencia y liberación'], 1) + quitar(), '0,50'))
    dev = desarrollo('3° Evaluación parcial curso 3K1 · 10/11/2021', [
        (6, '0,50', '<p>Espectro del par telefónico con ADSL:</p>' +
         mt(['tramo', 'de', 'a'], [['voz (POTS)', '0', '4 kHz'], ['banda de guarda', '4 kHz', '26 kHz'], ['subida (upstream)', '26 kHz', '138 kHz'],
                                   ['bajada (downstream)', '138 kHz', '1104 kHz']], 't') +
         '<div class="mano">Los datos (subida y bajada) van de 26 a 1104 kHz.</div>'),
        (8, '0,50', '<div class="mano">256-QAM → log₂ 256 = 8 bits por símbolo. Con canales de 8 MHz: C = B · log₂ M = 8 MHz · 8 = 64 Mbps.</div>'
                    '<p>Con el canal de 6 MHz que toma la clase de cable módem de 2024 da 6 MHz · 8 = 48 Mbps, que no está entre las opciones.</p>'),
        (12, '0,50', '<div class="mano">Cada canal DMT ocupa 1104 kHz / 256 = 4312,5 Hz y lleva hasta 15 bits por símbolo (32.768-QAM):<br>'
                     'C = 4312,5 · 15 = 64.687,5 bps ≈ 64,68 kbps</div>'),
    ])
    return pagina('Página Principal / Mis cursos / ISI COM 2021 / 3K1 / 3° EVALUACIÓN PARCIAL CURSO 3K1', '3° EVALUACIÓN PARCIAL CURSO 3K1',
                  'Aula virtual · miércoles 10 de noviembre de 2021', b, dev)


def main():
    if '--origen' in sys.argv:
        extraer(sys.argv[sys.argv.index('--origen') + 1])
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        guardar_pdf([parcial1()], os.path.join(MAT, 'p1', 'parciales', 'parcial-1-2020-3k2-resuelto.pdf'),
                    'COM · 1er parcial · 3K2 · 18/08/2020 (resuelto)', chromium, tmp)
        guardar_pdf([parcial2()], os.path.join(MAT, 'p2', 'parciales', 'parcial-2-2020-3k1-resuelto.pdf'),
                    'COM · 2do parcial teórico/práctico · 3K1 · 16/09/2020 (resuelto)', chromium, tmp)
        guardar_pdf([parcial3()], os.path.join(MAT, 'p3', 'parciales', 'parcial-3-2021-3k1-resuelto.pdf'),
                    'COM · 3° evaluación parcial · 3K1 · 10/11/2021 (resuelto)', chromium, tmp)


if __name__ == '__main__':
    main()
