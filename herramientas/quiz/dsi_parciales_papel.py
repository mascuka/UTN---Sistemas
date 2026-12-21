#!/usr/bin/env python3
"""DSI · los parciales resueltos del 1º, 2º y 3º en un solo PDF cada uno: primero el parcial «en papel», como lo entrega
la cátedra y anotado a mano, y a continuación la resolución, con el estilo de siempre (en colores).

La hoja copia el formato de los parciales de la cátedra (el ejercicio tipo y los recuperatorios de 2025): el escudo de
la UTN y «Diseño de Sistemas de Información / Primer Parcial» con el recuadro de fecha y nota en cada hoja, el recuadro del
alumno, «Se pide al Estudiante…» con la tabla de consignas, los títulos en azul (los de Word), el glosario y las reglas de
negocio con encabezado oscuro y filas grises, el caso de uso con bordes negros, letra Calibri (Carlito) y el pie con el
ciclo lectivo y «Página n de N». Los diagramas que da la cátedra van en gris, como impresos.

No se vuelve a escribir cada enunciado: cada parcial ya lo tiene en su HTML (dsi1_parciales.py, dsi1_mas_parciales.py,
dsi2_parciales.py y dsi3_parciales.py). Acá se corta ese HTML en dos con las marcas de PARCIALES: lo que es del examen va a
la hoja (con otro CSS: las preguntas de opción múltiple y las del teórico, sin las respuestas) y lo demás es la resolución.
Del recuperatorio FIA y del ejercicio tipo del Consultorio están las hojas originales de la cátedra: van esas, anotadas.

Las notas a mano: en los del 1º, las mismas de siempre (dsi1_anotados.py): las del enunciado van a la hoja y las de los
diagramas, a la resolución; en los del 2º y del 3º, las de NOTAS. Cada nota busca sola en qué hoja está su texto.

Desde la raíz:  python3 herramientas/quiz/dsi_parciales_papel.py [nombre…]   (sin nombres, todos)
"""
import os, re, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import pymupdf                                                    # noqa: E402
from aco import chromium, html_a_pdf, RAIZ                        # noqa: E402
import aco_parciales_2023 as A                                    # noqa: E402
import dsi1_parciales as P1                                       # noqa: E402
import dsi1_mas_parciales as M1                                   # noqa: E402
import dsi2_parciales as P2                                       # noqa: E402
import dsi3_parciales as P3                                       # noqa: E402
import dsi1_anotados as AN                                        # noqa: E402
import dsi1_2026_papel as Q26                                     # noqa: E402
import dsi_finales_papel as FP                                    # noqa: E402
from dsi_finales_papel import en_gris, escudo, repartir, CARLITO  # noqa: E402
from anotar import anotar_pdf, AZUL, ROJO, VERDE, GRIS           # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion')
V, C, R = 'verde', 'celeste', 'circulo'

CSS = """
@page { size: A4; margin: 31mm 18mm 20mm 18mm; }
@page horiz { size: A4 landscape; margin: 29mm 14mm 18mm 14mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Carlito, Calibri, sans-serif; font-size: 10.6pt; line-height: 1.25; color: #000; }
p { margin: 0 0 5pt; text-align: justify; }
b, strong { font-weight: 700; }
h2 { font-weight: 400; font-size: 17pt; color: #2f5496; margin: 14pt 0 6pt; line-height: 1.15; }
h3 { font-weight: 400; font-size: 12.5pt; color: #2f5496; margin: 11pt 0 4pt; }
ol, ul { margin: 2pt 0 6pt; padding-left: 22pt; } li { margin: 0 0 2pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 9pt; }
td, th { vertical-align: top; text-align: left; padding: 2pt 5pt; font-size: 10pt; border: .7pt solid #000; }
th { background: #d9d9d9; font-weight: 700; }
.chk { font-family: 'DejaVu Sans', sans-serif; font-size: 9.5pt; }
/* recuadro del alumno, consignas */
.alumno { margin: 0 0 10pt; } .alumno td { height: 13pt; font-size: 10pt; padding: 1pt 5pt; }
.alumno .nom { width: 66%; vertical-align: middle; }
.pide { font-size: 12pt; font-weight: 700; margin: 4pt 0 6pt; }
.cons th { background: #323e4f; color: #fff; text-align: center; }
.cons td.n { text-align: center; width: 13%; vertical-align: middle; }
.cons td.r { text-align: right; font-weight: 700; }
.parte { font-size: 11.5pt; font-weight: 700; margin: 12pt 0 4pt; }
/* glosario y reglas de negocio: encabezado oscuro y filas grises, como en las hojas de la cátedra */
table.glos td, table.glos th, table.rn td, table.rn th { border: 0; border-bottom: .6pt solid #fff; }
table.glos th, table.rn th { background: #323e4f; color: #fff; }
table.glos td:first-child, table.rn td:first-child { font-weight: 700; width: 23%; }
table.glos tr:nth-child(even) td, table.rn tr:nth-child(even) td { background: #dedede; }
table.glos tr:nth-child(odd) td, table.rn tr:nth-child(odd) td { background: #f2f2f2; }
/* caso de uso */
table.cu td:first-child { white-space: nowrap; }
/* lo que en la resolución es una caja de color, acá es texto del examen */
.enun { margin: 0 0 8pt; } .enun .t { display: block; font-size: 12pt; font-weight: 700; margin-bottom: 4pt; }
.tip, .porque, .horiz .nota, .horiz > p { display: none; }
/* opción múltiple y teórico: solo las preguntas */
.mc { margin: 7pt 0; break-inside: avoid; } .mc .n { font-weight: 700; }
.mc ol { list-style: none; counter-reset: op; padding-left: 16pt; margin: 3pt 0; }
.mc li { counter-increment: op; } .mc li::before { content: '☐  ' counter(op, lower-alpha) ')  '; font-family: 'DejaVu Sans', sans-serif; font-size: 8.5pt; }
.mc li.ok { font-weight: 400; color: #000; } .mc li.ok::after { content: none; }
.mc .res, .mc .pq { display: none; }
.preg { margin: 8pt 0; } .preg .en { font-weight: 700; } .preg .pts { float: right; font-style: italic; font-size: 9.5pt; margin-left: 8pt; }
.preg > *:not(.pts):not(.en) { display: none; }
/* diagramas: en su hoja apaisada, en gris */
.horiz { page: horiz; break-before: page; }
.svg { text-align: center; } .svg svg { max-width: 100%; height: auto; }
.horiz .svg svg { width: 100%; height: auto; max-height: 146mm; }
"""

# los títulos y notas nuestros que no son del examen (en la hoja de la cátedra no van)
LIMPIAR = [(r'Lo que da la cátedra · ', ''), (r' \(la dio la cátedra\)', ''), (r'La realización de análisis que da la cátedra', 'Realización de caso de uso de análisis'),
           (r'La realización de análisis que dio la cátedra', 'Realización de caso de uso de análisis'), (r' \(resumen\)', '')]


def glos_a_tabla(h):
    """<ul class="glos"><li><b>Término:</b> definición</li>… → la tabla de glosario de la cátedra"""
    def tabla(m):
        filas = re.findall(r'<li>\s*<b>(.*?):?</b>:?\s*(.*?)</li>', m.group(1), re.S)
        return ('<table class="glos"><tr><th>Concepto</th><th>Definición</th></tr>' +
                ''.join(f'<tr><td>{a.rstrip(":")}</td><td>{b[:1].upper() + b[1:]}</td></tr>' for a, b in filas) + '</table>')
    return re.sub(r'<ul class="glos">(.*?)</ul>', tabla, h, flags=re.S)


def svgs_en_gris(h):
    return re.sub(r'<svg.*?</svg>', lambda m: en_gris(m.group(0)), h, flags=re.S)


def recuadro():
    return ('<table class="alumno"><tr><td class="nom" rowspan="3">Apellido y Nombre:</td><td>Legajo:</td></tr>'
            '<tr><td>Curso:</td></tr><tr><td>Nro. Orden:</td></tr></table>')


def consigna_p1(clase, pts, lineas_extra=''):
    """la consigna del práctico del 1º parcial (máquina de estados, vista de análisis y secuencia)"""
    a, b, c = pts
    filas = [(f'1. Construya la máquina de estados de la clase <b>{clase}</b>, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control.', a),
             ('2. Modele la realización de caso de uso de análisis del escenario descripto aplicando los patrones GRASP:', ''),
             ('&nbsp;&nbsp;&nbsp; a) La vista de estructura de análisis con las clases necesarias para el escenario y para la máquina de estados del punto 1.', b),
             ('&nbsp;&nbsp;&nbsp; b) La vista dinámica del escenario con un diagrama de secuencia.', c)]
    return ('<div class="pide">Se pide al Estudiante que lea y analice atentamente la situación planteada y en base a ello:</div>'
            '<table class="cons"><tr><th>Consigna</th><th>Puntaje</th></tr>' +
            ''.join(f'<tr><td>{t}</td><td class="n">{p}</td></tr>' for t, p in filas) +
            f'<tr><td class="r">PUNTAJE TOTAL DEL PRÁCTICO</td><td class="n"><b>{a + b + c}</b></td></tr></table>{lineas_extra}')


MC_INTRO = ('<div class="parte">Parte 1 – Preguntas de opción múltiple (30 puntos)</div><p>Seis preguntas de 5 puntos. Pueden tener una o más respuestas correctas: '
            'con todas las correctas son 5 puntos; si elige solo algunas correctas suma 1 punto por cada una; si marca alguna incorrecta, la pregunta vale 0.</p>')

PARCIALES = {
    # ── 1º parcial ──
    '1p-2026-creditin-resuelto': dict(
        carpeta='p1', doc=P1.doc_2026, titulo2='Primer Parcial', fecha='30/05/2026', ciclo=2026,
        cortes=[('<h2>Parte 1 · Preguntas de opción múltiple</h2>', '<h2>Parte 2 · Enunciado', 'copiar'),
                ('<h2>Parte 2 · Enunciado', '<h2>Resolución del práctico</h2>', 'mover')],
        antes=lambda partes: '',
        # de este hay fotos del examen: la hoja va tal cual (dsi1_2026_papel.py), con el encabezado de la cátedra de 2026
        papel=lambda: Q26.papel(P1.doc_2026()), notas=Q26.NOTAS,
        catedra='Cátedra Diseño de Sistemas de Información', examen='PRIMER PARCIAL- 30/05/2026',
        titulo='DSI · 1º parcial 30/05/2026 (CreditIn), resuelto'),
    '1p-2025-cajas-de-seguridad-resuelto': dict(
        carpeta='p1', doc=P1.doc_2025, titulo2='Primer Parcial', fecha='17/05/2025', ciclo=2025,
        cortes=[('<h2>Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: consigna_p1('CajaDeSeguridad', (18, 25, 27)) + p[0].replace('<h2>Enunciado</h2>', '<h2>Dominio: Cajas de seguridad robotizadas</h2>'),
        titulo='DSI · 1º parcial 17/05/2025 (Cajas de seguridad), resuelto'),
    '1p-2024-draft-nba-resuelto': dict(
        carpeta='p1', doc=M1.doc_2024, titulo2='Primer Parcial', fecha='18/05/2024', ciclo=2024,
        cortes=[('<h2>Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: consigna_p1('Jugador', (20, 25, 25)) + p[0].replace('<h2>Enunciado</h2>', ''),
        titulo='DSI · 1º parcial 18/05/2024 (Draft de la NBA), resuelto'),
    '1p-2023-kits-de-comida-resuelto': dict(
        carpeta='p1', doc=M1.doc_2023, titulo2='Primer Parcial', fecha='', ciclo=2023,
        cortes=[('<h2>Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: consigna_p1('KitDeComida', (20, 25, 25)) + p[0].replace('<h2>Enunciado</h2>', ''),
        titulo='DSI · 1º parcial 2023 (PlateUp, kits de comida), resuelto'),
    '1p-2020-subtes-de-berlin-resuelto': dict(
        carpeta='p1', doc=M1.doc_2020, titulo2='Primer Parcial', fecha='', ciclo=2020,
        cortes=[('<h2>Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: consigna_p1('Ticket', (25, 35, 40)) + p[0].replace('<h2>Enunciado</h2>', ''),
        titulo='DSI · 1º parcial 2020 (BVG, subtes de Berlín), resuelto'),
    # ── 2º parcial ──
    '2p-2023-app-figuritas-resuelto': dict(
        carpeta='p2', doc=P2.doc_2023, titulo2='Segundo Parcial', fecha='16/09/2023', ciclo=2023,
        cortes=[('<h2>Teórico</h2>', '<h2>Práctico · Enunciado</h2>', 'copiar'), ('<h2>Práctico · Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: ('<div class="parte">Parte teórica (40 puntos): conteste tres de las cuatro preguntas, incluida la obligatoria.</div>' + p[0].replace('<h2>Teórico</h2>', '') +
                         '<div class="parte" style="break-before:page">Parte práctica (60 puntos)</div>' + p[1].replace('<h2>Práctico · Enunciado</h2>', '')),
        titulo='DSI · 2º parcial 16/09/2023 (App de figuritas), resuelto'),
    '2p-2024-control-de-acceso-resuelto': dict(
        carpeta='p2', doc=P2.doc_2024, titulo2='Segundo Parcial', fecha='14/09/2024', ciclo=2024,
        cortes=[('<h2>Teórico · Parte 1</h2>', '<h2>Práctico · Parte 2 · Enunciado</h2>', 'copiar'),
                ('<h2>Práctico · Parte 2 · Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: ('<div class="parte">Parte 1 – Teórico (40 puntos)</div>' + p[0].replace('<h2>Teórico · Parte 1</h2>', '') +
                         '<div class="parte" style="break-before:page">Parte 2 – Práctico (60 puntos)</div>' + p[1].replace('<h2>Práctico · Parte 2 · Enunciado</h2>', '')),
        titulo='DSI · 2º parcial 2024 (Sistema de control de acceso), resuelto'),
    '2p-2025-tipo-parcial-consultorio-resuelto': dict(
        carpeta='p2', doc=P2.doc_2025, titulo2='Ejercicio Tipo Segundo Parcial', fecha=None, ciclo=2025,
        cortes=[('<h2>Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: ('<div class="pide">Se pide al Estudiante que lea y analice atentamente la situación planteada y en base a ello:</div>' +
                         p[0].replace('<h2>Enunciado</h2>', '').replace('<p><b>Consigna de trabajo</b></p>', '', 1)
                         .replace('<p><b>Glosario</b></p>', '<h2>Dominio: Consultorio de Salud Mental</h2><h3>Glosario</h3>', 1)),
        titulo='DSI · Tipo parcial 2025 (Consultorio de Salud Mental), resuelto'),
    # ── 3º parcial ──
    '3p-2025-11-01-cajas-de-seguridad-resuelto': dict(
        carpeta='p3', doc=P3.doc_cajas, titulo2='Tercer Parcial', fecha='01/11/2025', ciclo=2025,
        cortes=[('<div class="enun"><b class="t">Consigna (parte 2, práctico: 60 puntos)</b>', '<h2>Enunciado</h2>', 'copiar'),
                ('<h2>Enunciado</h2>', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: (p[0].replace('<b class="t">Consigna (parte 2, práctico: 60 puntos)</b>', '<b class="t">Parte 2 – Práctico (60 puntos)</b>')
                         .replace('Se pide al estudiante que lea y analice atentamente la situación planteada y en base a ello:', '<b>Se pide al Estudiante que lea y analice atentamente la situación planteada y en base a ello:</b>')
                         .replace('<table>', '<table class="cons">', 1) + p[1].replace('<h2>Enunciado</h2>', '')),
        titulo='DSI · 3º parcial 01/11/2025 (Cajas de seguridad), resuelto'),
    '3p-2026-11-07-creditin-resuelto': dict(
        carpeta='p3', doc=P3.doc_creditin_2026, titulo2='Tercer Parcial', fecha='07/11/2026', ciclo=2026,
        cortes=[('<h2>El dominio de 2026', '<h2>Práctico del 07/11/2026 · Tema 1', 'mover'),
                ('<h2>Práctico del 07/11/2026 · Tema 1', '<h3>Lo que marcó la cátedra', 'mover'),
                ('<h2>Práctico del 07/11/2026 · Tema 2', '<section class="horiz"><h2>Tema 2 · Máquina de estados de la clase Préstamo', 'mover'),
                ('<section class="horiz"><h2>Máquina de estados de la clase Cuota', '<h2>Tema 2 · Resolución</h2>', 'mover')],
        antes=lambda p: (p[1].replace('Práctico del 07/11/2026 · ', 'Parte 2 – Práctico · ') + p[0].replace('El dominio de 2026 (común a los dos temas)', 'Dominio: CreditIn')
                         + p[2].replace('Práctico del 07/11/2026 · ', 'Parte 2 – Práctico · ') + p[3]),
        titulo='DSI · 3º parcial 07/11/2026 (CreditIn, temas 1 y 2), resuelto'),
    '3p-2025-12-16-recuperatorio-neumaticos-resuelto': dict(
        carpeta='p3', doc=P3.doc_f1_neumaticos, titulo2='Recuperatorio del Tercer Parcial', fecha='16/12/2025', ciclo=2025,
        cortes=[('<h2>Recuperatorio del 3º parcial', '<h2>Resolución</h2>', 'mover')],
        antes=lambda p: re.sub(r'<h2>Recuperatorio del 3º parcial[^<]*</h2>', '', p[0]).replace('<h3>El dominio</h3>', '<h2>Dominio: Fórmula 1</h2>'),
        limpiar=[(r'\s*\(Acá no dice qué patrón: hay que elegirlo\.\)', ''), (r'La hoja con la descripción del dominio no está en las fotos; lo que se ve: l', 'L')],
        titulo='DSI · Recuperatorio del 3º parcial 16/12/2025 (F1, neumáticos), resuelto'),
    '3p-2025-11-29-recuperatorio-fia-resuelto': dict(
        carpeta='p3', doc=P3.doc_fia, original='recuperatorio-2025-11-29-fia.pdf',
        titulo='DSI · Recuperatorio del 3º parcial 29/11/2025 (FIA Fórmula 1), resuelto'),
    '3p-2025-tipo-parcial-consultorio-resuelto': dict(
        carpeta='p3', doc=P3.doc_consultorio, original='tipo-parcial-3-2025-consultorio.pdf',
        titulo='DSI · Tipo 3º parcial 2025 (Consultorio de Salud Mental), resuelto'),
}

# las notas a mano de la hoja (las del 1º salen de dsi1_anotados.py)
NOTAS_P2 = [
    {'t': 'Justificar la elección de los casos de uso', 'm': 'hl', 'n': 'por qué cada CU es significativo: un RNF, un actor externo, el núcleo o el ABMC que representa a todos', 'c': ROJO},
    {'t': 'diagrama de componentes', 'm': 'subraya', 'n': 'subsistemas, componentes e interfaces: es lo que más pesa'},
    {'t': 'diagrama de despliegue', 'm': 'subraya', 'n': 'nodos de hardware y qué va en cada uno'},
]
NOTAS = {
    '2p-2023-app-figuritas-resuelto': NOTAS_P2 + [{'t': 'obligatoria', 'm': 'hl', 'n': 'la obligatoria no se saltea'}],
    '2p-2024-control-de-acceso-resuelto': NOTAS_P2,
    '2p-2025-tipo-parcial-consultorio-resuelto': [
        {'t': 'Identificar los subdominios', 'm': 'hl', 'n': 'núcleo, soporte y genéricos: cada uno será un microservicio', 'c': ROJO},
        {'t': 'arquitectura de microservicios', 'm': 'hl', 'n': 'un servicio por subdominio, cada uno con su base'},
        {'t': 'justificando por qué se incluye cada CU', 'm': 'subraya', 'n': 'RNF, actor externo o el que representa a los demás'}],
    '3p-2025-11-01-cajas-de-seguridad-resuelto': [
        {'t': 'Adapter', 'k': 0, 'm': R, 'n': 'un adaptador por servicio, todos con la misma interfaz', 'c': ROJO},
        {'t': 'transformar las fechas', 'm': 'hl', 'n': 'esto va adentro de cada adaptador'},
        {'t': 'comportamiento variable de la clase CajaDeSeguridad', 'm': 'hl', 'n': 'según el estado → <b>State</b>', 'c': ROJO},
        {'t': 'Puntaje total por patrón', 'm': 'subraya', 'n': 'Adapter pesa más (35)'}],
    '3p-2026-11-07-creditin-resuelto': [
        {'t': 'Adapter', 'k': 0, 'm': R, 'n': 'SENASA y AGIP: un adaptador por servicio', 'c': ROJO},
        {'t': 'Strategy', 'k': 0, 'm': R, 'n': 'porcentual o fijo: una estrategia por forma de calcular', 'c': ROJO},
        {'t': 'Observer', 'k': 0, 'm': R, 'n': 'avisar al cliente: el sujeto es el gestor', 'c': ROJO},
        {'t': 'comportamiento variable de la clase', 'm': 'hl', 'n': 'según el estado → <b>State</b>', 'c': ROJO},
        {'t': 'para completar', 'm': 'subraya', 'n': 'las cajas vienen vacías: atributos y signaturas completas'}],
    '3p-2025-12-16-recuperatorio-neumaticos-resuelto': [
        {'t': 'Observer', 'k': 0, 'm': R, 'n': 'informar a los miembros: observadores', 'c': ROJO},
        {'t': 'independientemente de su formato', 'm': 'hl', 'n': 'no dice el patrón: es <b>Adapter</b> (un proveedor, un adaptador)', 'c': ROJO},
        {'t': 'Total por patrón', 'm': 'subraya', 'n': 'el punto 2 pesa más (35)'}],
    '3p-2025-11-29-recuperatorio-fia-resuelto': [
        {'t': 'patrón Observer', 'm': R, 'n': 'informar al Jefe de Equipo: observador', 'c': ROJO},
        {'t': 'comportamiento', 'k': 0, 'm': 'hl', 'n': 'variable según la situación → <b>State</b>', 'c': ROJO},
        {'t': 'Máquina de Estado de la clase', 'm': 'subraya', 'n': 'cada transición /método() = una operación del Estado'}],
    '3p-2025-tipo-parcial-consultorio-resuelto': [
        {'t': 'vía correo y sms', 'm': 'hl', 'n': 'varios medios que se agregan → <b>Observer</b>', 'c': ROJO},
        {'t': 'patrón State', 'm': R, 'n': 'el turno cambia según su estado', 'c': ROJO}],
}


def encabezar(d, titulo2, fecha, ciclo):
    """el encabezado de los parciales de la cátedra (escudo, título, fecha y nota) y el pie (ciclo lectivo y página)"""
    reg, neg = pymupdf.Font(fontfile=CARLITO.format('Regular')), pymupdf.Font(fontfile=CARLITO.format('Bold'))
    img, n = escudo(), len(d)
    for i, pg in enumerate(d):
        W, H = pg.rect.width, pg.rect.height
        k = 1 if (abs(W - 595) < 3 or abs(W - 842) < 3) else (W / 842 if W > H else W / 595)
        pg.insert_font(fontname='CarR', fontfile=CARLITO.format('Regular')); pg.insert_font(fontname='CarB', fontfile=CARLITO.format('Bold'))
        cx = 80 * k
        pg.insert_image(pymupdf.Rect(cx - 7.5 * k, 16 * k, cx + 7.5 * k, 34.5 * k), stream=img)
        for j, t in enumerate(('Universidad Tecnológica Nacional', 'Facultad Regional Córdoba', 'Ing. en Sistemas de Información')):
            pg.insert_text((cx - reg.text_length(t, 5.4 * k) / 2, (41 + j * 6.4) * k), t, fontname='CarR', fontsize=5.4 * k)
        for j, t in enumerate(('Diseño de Sistemas de Información', titulo2)):
            pg.insert_text((W / 2 - neg.text_length(t, 13 * k) / 2, (33 + j * 17) * k), t, fontname='CarB', fontsize=13 * k)
        if fecha is not None:                               # el recuadro de fecha y nota, arriba a la derecha
            x0, x1 = W - 150 * k, W - 50 * k
            pg.draw_rect(pymupdf.Rect(x0, 18 * k, x1, 60 * k), color=(.55, .55, .55), width=.6 * k)
            pg.draw_line((x0, 39 * k), (x1, 39 * k), color=(.55, .55, .55), width=.6 * k)
            pg.insert_text((x0 + 4 * k, 30 * k), f'Fecha: {fecha}', fontname='CarR', fontsize=8.5 * k)
            pg.insert_text((x0 + 4 * k, 51 * k), 'Nota:', fontname='CarR', fontsize=8.5 * k)
        pg.draw_line((50 * k, 68 * k), (W - 50 * k, 68 * k), color=(.3, .3, .3), width=.6 * k)
        y = H - 40 * k
        pg.draw_line((50 * k, y), (W - 50 * k, y), color=(.55, .55, .55), width=.5 * k)
        pg.insert_text((56 * k, y + 13 * k), f'Ciclo lectivo {ciclo}', fontname='CarR', fontsize=9 * k)
        partes = [('Página ', 'CarR', reg), (str(i + 1), 'CarB', neg), (' de ', 'CarR', reg), (str(n), 'CarB', neg)]
        x = W - 56 * k - sum(f.text_length(t, 9 * k) for t, _, f in partes)
        for t, fn, f in partes:
            pg.insert_text((x, y + 13 * k), t, fontname=fn, fontsize=9 * k); x += f.text_length(t, 9 * k)
    return d


def _hoja_pdf(cuerpo, destino):
    doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cuerpo}</body></html>'
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'hoja.html'); open(h, 'w', encoding='utf-8').write(doc)
        subprocess_run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino}', 'file://' + h])
    return pymupdf.open(destino)


def subprocess_run(cmd):
    import subprocess
    subprocess.run(cmd, check=True, capture_output=True)


def cortar(cfg):
    """el HTML del parcial, en dos: lo del examen (para la hoja) y la resolución"""
    h = cfg['doc']()
    partes, res = [], h
    for a, b, modo in cfg['cortes']:
        i = h.index(a); j = h.index(b, i)
        partes.append(h[i:j])
        if modo == 'mover':
            res = res.replace(h[i:j], '', 1)
    papel = cfg['antes'](partes)
    for pat, rep in LIMPIAR + cfg.get('limpiar', []):
        papel = re.sub(pat, rep, papel)
    papel = svgs_en_gris(glos_a_tabla(papel))
    if '<html' not in res:                                    # los del 1º y del 2º devuelven solo el cuerpo
        css = A.CSS + P1.CSS_EXTRA + (P2.CSS_EXTRA if cfg['carpeta'] == 'p2' else '')
        res = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{res}</body></html>'
    return recuadro() + papel, avisar_resolucion(res)


def avisar_resolucion(res):
    """arriba de la resolución, que se note que de acá para abajo ya no es el examen"""
    i = res.index('<div class="cab">')
    j = res.index('<p>', i)
    return res[:j + 3] + '<b>Hasta acá, el parcial como te lo dan. Desde acá, la resolución.</b> ' + res[j + 3:]


def plan_p1(nombre, d_papel):
    """las notas de dsi1_anotados: las del enunciado, a la hoja; las de los diagramas, a la resolución (por el título de su hoja)"""
    viejo, _ = AN.PARCIALES[nombre]()
    papel, grupos = [], []
    for _, marcas in sorted(viejo.items()):
        ts = {m.get('t') for m in marcas}
        ancla = '· Máquina de estados de la clase' if '/new()' in ts else '· Vista de' if '«boundary»' in ts else '· Diagrama de secuencia' if 'habilitarVentana()' in ts else None
        if ancla:
            grupos.append((ancla, marcas))
        else:
            papel += marcas
    return (repartir(d_papel, papel) if d_papel is not None else {}), grupos


def notas_resolucion(d, grupos):
    plan = {}
    for ancla, marcas in grupos:
        i = next((i for i, p in enumerate(d) if p.search_for(ancla)), None)
        if i is None:
            print('  aviso: no está la hoja de', ancla); continue
        plan.setdefault(i, []).extend(marcas)
    return plan


def armar(nombre):
    cfg = PARCIALES[nombre]
    destino = os.path.join(MAT, cfg['carpeta'], 'parciales', nombre + '.pdf')
    pie = 'Diseño de Sistemas de Información · ' + cfg['titulo'].split('· ', 1)[1].replace(', resuelto', ' · Resolución')
    with tempfile.TemporaryDirectory() as tmp:
        if 'original' in cfg:                                 # la hoja original de la cátedra
            d = pymupdf.open(os.path.join(P3.FUENTES, cfg['original']))
            res = avisar_resolucion(cfg['doc']())
        elif 'papel' in cfg:                                  # la hoja pasada tal cual de las fotos, con el formato de 2026
            _, res = cortar(cfg)
            d = FP.encabezar(FP.html_a_pdf_papel(cfg['papel'](), os.path.join(tmp, 'crudo.pdf')), cfg['catedra'], cfg['examen'], 'hoja')
        else:
            cuerpo, res = cortar(cfg)
            d = encabezar(_hoja_pdf(cuerpo, os.path.join(tmp, 'crudo.pdf')), cfg['titulo2'], cfg['fecha'], cfg['ciclo'])
        limpio = os.path.join(tmp, 'limpio.pdf'); d.save(limpio)
        d = pymupdf.open(limpio)
        grupos = []
        if cfg['carpeta'] == 'p1':
            if 'notas' in cfg:                                # las notas de la hoja tal cual (y las de los diagramas, a la resolución)
                plan, grupos = repartir(d, cfg['notas']), plan_p1(nombre, None)[1]
            else:
                plan, grupos = plan_p1(nombre, d)
        else:
            plan = repartir(d, NOTAS.get(nombre, []))
        if d[0].search_for('Apellido y Nombre:'):            # arriba de todo: desde dónde empieza la resolución
            plan.setdefault(0, []).insert(0, {'t': 'Apellido y Nombre:', 'n': f'así te lo dan · la resolución sigue después de la hoja {len(d)}',
                                              'c': VERDE, 'lado': 'arriba', 'margen': True})
        escalas = {i: .84 for i, pg in enumerate(d) if pg.rect.width < 900}
        hoja = os.path.join(tmp, 'hoja.pdf')
        anotar_pdf(d, plan, hoja, cfg['titulo'], tam=10.5, escalas=escalas)
        resolucion = os.path.join(tmp, 'resolucion.pdf')
        html_a_pdf(res, resolucion, pie, cfg['titulo'])
        if grupos:
            r = pymupdf.open(resolucion)
            anotada = os.path.join(tmp, 'resolucion-anotada.pdf')
            anotar_pdf(r, notas_resolucion(r, grupos), anotada, cfg['titulo'])
            resolucion = anotada
        out = pymupdf.open(hoja)
        n = len(out)
        out.insert_pdf(pymupdf.open(resolucion))
        out.set_toc([[1, 'El parcial, como lo da la cátedra (anotado)', 1], [1, 'Resolución', n + 1]])
        out.set_metadata({'title': cfg['titulo'], 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        out.del_xml_metadata()
        out.save(destino, garbage=4, deflate=True)
        return n, len(out) - n


def main(nombres=None):
    for nombre in nombres or list(PARCIALES):
        e, r = armar(nombre)
        print(f'{nombre}: {e} hojas del parcial + {r} de resolución')


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if a in PARCIALES])
