#!/usr/bin/env python3
"""DSI · los dos finales de 2026: el enunciado «en papel», como lo entrega la cátedra y anotado a mano, y a continuación,
en el mismo PDF, la resolución (con el estilo de siempre, en colores), para que se note qué es lo que te dan y qué es la
resolución.

- material/diseno-de-sistemas-de-informacion/final/final-2026-08-04-state-resuelto.pdf
- material/diseno-de-sistemas-de-informacion/final/final-2026-04-21-ipcam-resuelto.pdf

La hoja copia el formato del examen: el encabezado de la cátedra en cada hoja (escudo de la UTN, «EXAMEN FINAL – fecha»),
el recuadro para el nombre, la tabla de consignas con el puntaje, las tablas del glosario, las reglas de negocio y el caso
de uso con casilleros, letra Calibri (Carlito, que mide igual) y el pie con el ciclo lectivo y el número de hoja. Los
diagramas de la cátedra van en gris, como impresos. Encima, con anotar.py, lo que marcaría alguien que lo estudia:
resaltador, círculos y notas al costado (por eso las hojas se achican un poco: para que entren las notas).

Los textos están pasados de las fotos y el escaneo que circularon (en blanco, sin datos de nadie). El escudo sale del
encabezado de un parcial de la cátedra (fuentes/dsi3). En el del 04/08, la vista dinámica de análisis no se lee entera en
la foto: está rearmada con lo que se lee y con los métodos de la vista estática (y lo dice una nota a mano).

Las resoluciones (el HTML) están en dsi_final_state.py (State) y dsi_final.py (IP CAM). El PDF tiene marcadores para saltar
a cada parte, y la primera hoja dice, a mano, desde qué hoja empieza la resolución.
Desde la raíz:  python3 herramientas/quiz/dsi_finales_papel.py [state|ipcam]
"""
import os, re, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import pymupdf                                                    # noqa: E402
from aco import chromium, html_a_pdf, RAIZ                        # noqa: E402
import dsi_final_state as ST                                      # noqa: E402
import dsi_final as IP                                            # noqa: E402
from anotar import anotar_pdf, AZUL, ROJO, VERDE, GRIS            # noqa: E402

DIR = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'final')
ESCUDO_DE = os.path.join(AQUI, 'fuentes', 'dsi3', 'recuperatorio-2025-11-29-fia.pdf')
CARLITO = '/usr/share/fonts/truetype/crosextra/Carlito-{}.ttf'
V, C, R, D = 'verde', 'celeste', 'circulo', 'caja'

CSS = """
@page { size: A4; margin: 30mm 18mm 21mm 18mm; }
@page apaisada { size: A4 landscape; margin: 27mm 14mm 19mm 14mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Carlito, Calibri, sans-serif; font-size: 10.6pt; line-height: 1.22; color: #000; }
p { margin: 0 0 4pt; text-align: justify; }
b, strong { font-weight: 700; }
.ind p { text-indent: 1.1cm; }
.amplio p { line-height: 1.5; margin: 0; }
.dom { font-size: 14.5pt; font-weight: 700; margin: 0 0 5pt; }
.tit { font-size: 11pt; font-weight: 700; margin: 10pt 0 4pt; }
.tit2 { font-size: 12.5pt; font-weight: 700; margin: 12pt 0 5pt; }
.salto { break-before: page; }
table { border-collapse: collapse; width: 100%; }
td, th { vertical-align: top; text-align: left; }
.chk { font-family: 'DejaVu Sans', sans-serif; font-size: 10pt; }
/* recuadro del alumno y consignas */
.alumno { margin: 2pt 0 12pt; }
.alumno td { border: .8pt solid #000; padding: 2pt 5pt; font-size: 10.3pt; height: 15pt; }
.alumno .nom { width: 58%; font-size: 12.5pt; }
.alumno .nom small { display: block; font-size: 6.5pt; }
.pide { font-size: 11.5pt; font-weight: 700; margin: 6pt 0 2pt; text-align: left; }
.cons th { border: .8pt solid #000; padding: 3pt 5pt; text-align: center; font-weight: 700; font-size: 10.5pt; }
.cons td { border: .8pt solid #000; padding: 3pt 5pt; }
.cons td.n { text-align: center; font-weight: 700; vertical-align: middle; }
.cons td.r { text-align: right; font-weight: 700; }
.cons .lst { padding-left: 14pt; text-indent: -11pt; }
/* glosario */
.glos { margin-bottom: 6pt; }
.glos th { font-weight: 700; padding: 1.5pt 5pt; }
.glos td { padding: 1.5pt 5pt; }
.glos.claro th { background: #bfbfbf; } .glos.claro td { border-bottom: .5pt solid #9a9a9a; }
.glos.claro td:first-child { font-weight: 700; width: 22%; }
.glos.oscuro th { background: #3f3f3f; color: #fff; }
.glos.oscuro td:first-child { background: #5b5b5b; color: #fff; font-weight: 700; width: 24%; border-bottom: .5pt solid #fff; }
.glos.oscuro tr:nth-child(odd) td:last-child { background: #d4d4d4; } .glos.oscuro tr:nth-child(even) td:last-child { background: #e9e9e9; }
/* proceso */
.proc { display: flex; align-items: stretch; gap: 3pt; margin: 6pt 0 8pt; }
.etapa { flex: 1; border: .8pt solid #808080; padding: 4pt 5pt; font-size: 8.2pt; line-height: 1.15; background: #f5f5f5; }
.etapa b { display: block; font-size: 8.6pt; margin-bottom: 3pt; text-transform: uppercase; }
.flecha { align-self: center; font-family: 'DejaVu Sans', sans-serif; font-size: 18pt; color: #9a9a9a; }
/* listas */
ul.guion { margin: 2pt 0 6pt; padding-left: 28pt; list-style: none; }
ul.guion li { position: relative; margin: 0 0 1pt; } ul.guion li::before { content: '-'; position: absolute; left: -12pt; }
ul.punta { margin: 2pt 0 6pt; padding-left: 40pt; list-style: none; }
ul.punta li { position: relative; margin: 0 0 1pt; }
ul.punta li::before { content: '➥'; font-family: 'DejaVu Sans', sans-serif; font-size: 8pt; position: absolute; left: -15pt; top: 1pt; }
/* reglas de negocio */
.rn td { padding: 2pt 4pt 6pt; }
.rn td:first-child { width: 24%; }
.rn th { font-weight: 400; padding: 1pt 4pt 3pt; }
.rn .num { display: inline-block; width: 16pt; }
/* caso de uso */
.cu td { border: .8pt solid #000; padding: 1pt 4pt; font-size: 10.2pt; }
.cu .banda { background: #d9d9d9; font-weight: 700; text-align: center; }
.cu .paso { padding-left: 22pt; text-indent: -16pt; }
.cu ul { margin: 0; padding-left: 26pt; list-style: none; } .cu ul li { position: relative; }
.cu ul li::before { content: '-'; position: absolute; left: -12pt; }
.cu ul ul li::before { content: 'o'; font-size: 7pt; top: 2pt; }
.cu ol { margin: 0; padding-left: 18pt; } .cu ol ol { list-style: lower-alpha; padding-left: 30pt; }
/* tablas de casos de uso y no funcionales */
.lcu th, .lcu td, .rnf th, .rnf td { border: .7pt solid #8c8c8c; padding: 2pt 5pt; font-size: 10.2pt; }
.lcu th, .rnf th { background: #e3e3e3; text-align: center; font-weight: 700; }
.lcu td:first-child { font-weight: 700; width: 27%; padding-left: 20pt; text-indent: -15pt; }
.lcu td:last-child { font-weight: 700; width: 15%; }
.rnf td:first-child { width: 4%; font-weight: 700; } .rnf td:nth-child(2) { font-weight: 700; text-align: center; width: 13%; }
.rnf td:nth-child(4) { width: 5%; text-align: center; }
/* subdominios */
.scs { border: 1pt solid #9a9a9a; border-radius: 6pt; padding: 6pt 8pt 14pt; background: #fbfbfb; }
.scs h4 { margin: 0 0 10pt; text-align: center; font-size: 9pt; font-weight: 700; line-height: 1.15; }
.scs .elips { display: flex; flex-wrap: wrap; justify-content: space-around; gap: 12pt 10pt; }
.scs .elips span { display: flex; align-items: center; justify-content: center; text-align: center; width: 92pt; height: 46pt;
                   border: 1pt solid #4d4d4d; border-radius: 50%; font-size: 9pt; background: #fff; box-shadow: 2pt 2pt 0 #d0d0d0; }
/* diagramas impresos: en gris */
.dib { text-align: center; }
.dib svg { width: 100%; height: auto; }
"""


def _pagina(nombre, ancho_mm, alto_mm, margen_mm):
    """una hoja con su tamaño (para los diagramas grandes, que en el examen vienen solos en su hoja)"""
    return f'@page {nombre} {{ size: {ancho_mm:.0f}mm {alto_mm:.0f}mm; margin: {margen_mm[0]}mm {margen_mm[1]}mm {margen_mm[2]}mm; }}'


def en_gris(svg):
    """los colores del diagrama pasados a gris, como impreso en blanco y negro (cambiando los colores y no con un filtro de CSS,
    que haría que Chromium lo pase a imagen: así el texto sigue siendo texto)"""
    def gris(m):
        h = m.group(1)
        if len(h) == 3:
            h = ''.join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        L = .299 * r + .587 * g + .114 * b
        if L > .995:
            return '#ffffff'
        v = round(255 * L) if L > .82 else round(255 * L * .5)
        v = min(v, 228) if L > .82 else v                   # los rellenos claros, en un gris que se ve (como la fotocopia)
        return f'#{v:02x}{v:02x}{v:02x}'
    return re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b', gris, svg)


def hoja_diagrama(nombre, titulo, svg, ancho_mm, apaisada=True):
    """el diagrama en su propia hoja, ancha para que se lea; el encabezado se agranda en proporción (como una hoja escaneada)"""
    svg = en_gris(svg)
    W = float(re.search(r"width='([\d.]+)'", svg).group(1)); H = float(re.search(r"height='([\d.]+)'", svg).group(1))
    esc = ancho_mm / (297 if apaisada else 210)
    sup, inf, lat = 27 * esc, 19 * esc, 14 * esc
    renglones = 0 if not titulo else (2 if len(titulo) * 12.5 * esc * .5 / 2.835 > ancho_mm - 2 * lat else 1)
    alto = sup + inf + 8 * esc * renglones + 4 * esc + H * (ancho_mm - 2 * lat) / W + 6
    if ancho_mm in (210, 297):                                     # una A4 de verdad: no puede ser más baja que la hoja
        alto = max(alto, ancho_mm * (210 / 297 if apaisada else 297 / 210))
    estilo = _pagina(nombre, ancho_mm, alto, (round(sup), round(lat), round(inf)))
    t = f'<div class="tit2" style="font-size:{12.5 * esc:.1f}pt">{titulo}</div>' if titulo else ''
    return f'<style>{estilo}</style><section style="page: {nombre}; break-before: page">{t}<div class="dib">{svg}</div></section>'


def recuadro_alumno():
    return ('<table class="alumno"><tr><td class="nom" rowspan="3"><b>Apellido y Nombre:</b><small>(Escribir en mayúscula imprenta)</small></td>'
            '<td>Legajo:</td></tr><tr><td>Curso:</td></tr><tr><td>Docente con el que regularizó:</td></tr></table>')


def html_a_pdf_papel(cuerpo, destino_crudo):
    doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cuerpo}</body></html>'
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'doc.html'); open(h, 'w', encoding='utf-8').write(doc)
        subprocess.run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino_crudo}', 'file://' + h], check=True, capture_output=True)
    return pymupdf.open(destino_crudo)


def escudo():
    d = pymupdf.open(ESCUDO_DE)
    info = min(d[0].get_image_info(xrefs=True), key=lambda i: i['width'] * i['height'])     # el escudo es la imagen chica del encabezado
    return d.extract_image(info['xref'])['image']


def encabezar(d, catedra, examen, pie):
    """el encabezado y el pie de la cátedra en cada hoja (con pymupdf, encima de lo que dibujó Chromium)"""
    reg, neg = pymupdf.Font(fontfile=CARLITO.format('Regular')), pymupdf.Font(fontfile=CARLITO.format('Bold'))
    img = escudo()
    n = len(d)
    for i, pg in enumerate(d):
        W, H = pg.rect.width, pg.rect.height
        a4 = abs(W - 595) < 3 or abs(W - 842) < 3
        k = 1 if a4 else (W / 842 if W > H else W / 595)
        pg.insert_font(fontname='CarR', fontfile=CARLITO.format('Regular'))
        pg.insert_font(fontname='CarB', fontfile=CARLITO.format('Bold'))
        cx = 74 * k
        pg.insert_image(pymupdf.Rect(cx - 7.5 * k, 20 * k, cx + 7.5 * k, 38.5 * k), stream=img)
        for j, t in enumerate(('Universidad Tecnológica Nacional', 'Facultad Regional Córdoba', 'Ing. en Sistemas de Información')):
            pg.insert_text((cx - reg.text_length(t, 5.4 * k) / 2, (45 + j * 6.4) * k), t, fontname='CarR', fontsize=5.4 * k)
        for j, t in enumerate((catedra, examen)):
            pg.insert_text((W / 2 + 8 * k - neg.text_length(t, 12.6 * k) / 2, (36 + j * 16) * k), t, fontname='CarB', fontsize=12.6 * k)
        if pie == 'pagina':                  # el del 04/08: línea, ciclo y turno, código del formulario y «Página | n»
            y = H - 44 * k
            pg.draw_line((50 * k, y), (W - 50 * k, y), color=(.25, .25, .25), width=.6 * k)
            pg.insert_text((52 * k, y + 11 * k), 'Ciclo lectivo: 2026 Turno: Todos', fontname='CarR', fontsize=9 * k)
            pg.insert_text((52 * k, y + 17.5 * k), 'F0025-W-201102', fontname='CarR', fontsize=4.6 * k)
            t2 = f'| {i + 1}'
            x2 = W - 52 * k - neg.text_length(t2, 9 * k)
            pg.insert_text((x2, y + 11 * k), t2, fontname='CarB', fontsize=9 * k)
            pg.insert_text((x2 - reg.text_length('Página ', 9 * k), y + 11 * k), 'Página ', fontname='CarR', fontsize=9 * k)
        else:                                # el del 21/04: línea bajo el encabezado, «Ciclo lectivo» y «Hoja: n de N»
            pg.draw_line((52 * k, 70 * k), (W - 52 * k, 70 * k), color=(.2, .2, .2), width=.7 * k)
            pg.insert_text((54 * k, H - 30 * k), 'Ciclo lectivo: 2026', fontname='CarR', fontsize=8.2 * k)
            t = f'Hoja: {i + 1} de {n}'
            pg.insert_text((W - 58 * k - neg.text_length(t, 10.5 * k), H - 36 * k), t, fontname='CarB', fontsize=10.5 * k)
    d.set_metadata({'title': '', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
    d.del_xml_metadata()
    return d


# ───────────────────────── Final 04/08/2026 · Gestión de solicitudes de servicio (State) ─────────────────────────
ST_CONS = [('A', 'Vista de diseño de la <b>estructura completa</b> utilizando un diagrama de clases que incluya la especificación de la signatura de los métodos utilizados y la especificación completa de los atributos, que muestre el rediseño resultante de la aplicación del patrón que resuelve el problema de diseño.', '35 / 17'),
           ('B', 'Vista dinámica utilizando un diagrama de secuencia, que modele el comportamiento resultante del rediseño del escenario de la realización de caso de uso de análisis, <b><i>incluyendo todos los cambios necesarios</i></b>, como consecuencia de la aplicación del patrón elegido.', '45 / 22'),
           ('C', 'Especificación del comportamiento. Para ello deberá describir y explicar la utilidad del patrón, su estructura aplicada al caso en concreto, los principios de diseño involucrados y la implementación de cada uno de los métodos definidos en la estructura con una descripción textual o pseudocódigo.', '20 / 10')]

ST_NEGOCIO = [
    (None, ['La Gerencia de Sistemas de una empresa cuenta con un área de soporte dedicada a la atención de los empleados de la empresa, que funciona de forma continua, las 24 horas del día, los 7 días de la semana. Esta área recibe <b>solicitudes de servicio</b> vinculadas al soporte técnico requerido por los empleados.',
            'La necesidad planteada por la Gerencia de Sistemas refiere al desarrollo del <b>Sistema de Soporte Técnico (SST)</b> que tendrá por objetivo la gestión integral de las mencionadas solicitudes de servicio.',
            '<i>SST</i> contará con la información de todos los empleados de la empresa, considerando la estructura jerárquica, esto significa que por cada empleado se mantendrá:']),
]
ST_EMPLEADO = ['legajo, nombre y apellido, puesto que posee y gerencia en la que trabaja,', 'nombre de usuario y contraseña, asignado al momento de crear el usuario en SST,',
               'los empleados a su cargo (si en la jerarquía organizacional tiene empleados a cargo).']
ST_ETAPAS = [('Carga de solicitud', ['El informador carga la solicitud en SST.']),
             ('Análisis de factibilidad y asignación a técnico de soporte', ['El Gestor de servicio acepta o rechaza la solicitud.', 'Cada solicitud con solución factible se le asigna a un Técnico de soporte.']),
             ('Resolución', ['La solicitud es resuelta por el Técnico de soporte.']),
             ('Conformidad', ['El informador acepta o rechaza la resolución de la solicitud.'])]
ST_SECCIONES = [
    ('Carga de solicitud de servicio', ['Para cargar una solicitud de servicio, el empleado deberá estar logueado en SST.',
        'La solicitud de servicio se registrará con los siguientes datos: informador, descripción de la solicitud de servicio, fecha de creación, código de solicitud de servicio, Servicio y Subservicio, título de la solicitud de servicio, Nivel de urgencia, Estado, Plazo de respuesta y Archivo/s adjunto/s.']),
    ('Análisis de factibilidad y asignación a técnico de soporte', ['El Gestor de servicio se encargará de consultar las solicitudes de servicio creadas o reabiertas. Para las solicitudes de servicio creadas, evaluará la factibilidad de resolución, indicando en SST si la solicitud de servicio tiene solución posible. A las solicitudes de servicio reabiertas deberá analizarlas y asignarlas a un técnico de soporte.',
        'En el momento en que analiza la factibilidad de resolución, el Gestor de servicio asignará la solicitud de servicio con solución posible a un empleado con el puesto “Técnico de soporte”, responsable de su resolución. El Gestor de servicio debe incluir un comentario para el técnico de soporte, a fin de informar posibles formas de resolución. La asignación al técnico de soporte provocará que en la bandeja de trabajo del técnico de soporte asignado aparezca una notificación informando la situación, y se envíe un email al técnico de soporte para informar sobre la nueva asignación.']),
    ('Resolución', ['El técnico de soporte podrá consultar cada solicitud de servicio asignada a él, para determinar las tareas necesarias para avanzar con la resolución de la solicitud de servicio. Una vez resuelta la necesidad planteada, el técnico de soporte deberá ingresar en SST los comentarios que describan la metodología utilizada y las actividades realizadas.']),
    ('Conformidad', ['El empleado <i>informador</i> dispone de 48 horas para aceptar o rechazar la resolución brindada. El empleado <i>informador</i> deberá calificar la calidad del servicio brindado, con una escala de entre 1 y 5 estrellas.',
        'Cuando el informador rechaza la resolución, puede ingresar información adicional si fuera necesario.',
        'El rechazo provocará que la solicitud de servicio quede reabierta, para una nueva asignación a técnico de soporte (que puede ser el mismo que intervino antes u otro), quien recibirá una notificación informando la situación. También se notificará por email al Gestor del servicio informando sobre la necesidad de analizar nuevamente la solicitud de servicio, tal como se indicó en <i>Análisis de factibilidad</i>.']),
]
ST_SEGUIMIENTO = ['Información definida al momento de la creación de la solicitud de servicio.',
                  'Cada uno de los comentarios realizados por el Gestor de servicio o el técnico de soporte, con su fecha y hora de registro y responsable.',
                  'Cada una de las asignaciones de técnico de soporte efectuadas hasta el momento. Esto puede deberse a que una solicitud de servicio podrá ser reabierta por el <i>informador</i>.',
                  'El estado actual y los estados previos de la solicitud de servicio.']
ST_ALCANCES = ['Administrar servicios y subservicios', 'Administrar empleados', 'Administrar estructura jerárquica', 'Administrar nivel de urgencia',
               'Administrar plazos de respuesta', 'Gestionar solicitudes de servicio', 'Administrar usuarios']

X, O = '<span class="chk">☒</span>', '<span class="chk">☐</span>'
ST_CU_PASOS = [
    '<b>GS</b>: selecciona la opción para evaluar una solicitud de servicio.',
    '<b>Sistema</b>: determina, a partir del usuario logueado, cada uno de los servicios para los cuales es gestor de servicio (GS).',
    '<b>Sistema</b>: busca las solicitudes de servicio por cada uno de los servicios asociados al GS, que se encuentren pendientes de análisis (<b>Leer Observación 2</b>) y hay solicitudes de servicio. El sistema calcula la cantidad de solicitudes de servicio por servicio y subservicio.',
    '<b>Sistema</b>: por cada solicitud de servicio encontrada:<ul><li>obtiene los datos a mostrar de la solicitud de servicio: número de solicitud, título y nivel de urgencia</li>'
    '<li>determina si se excedió el plazo de respuesta a partir del cálculo de la demora de respuesta (<b>Leer Observación 3</b>)</li></ul>',
    '<b>Sistema</b>: ordena las solicitudes de servicio por servicio y subservicio, y muestra<ul><li>nombre de cada servicio y cantidad total de solicitudes de servicio</li>'
    '<li>nombre de cada subservicio. Por cada subservicio muestra<ul><li>Cantidad total de solicitudes de servicio</li><li>Cantidad de solicitudes que exceden el plazo de respuesta</li>'
    '<li>Solicitudes de servicio con su número de solicitud, título, nivel de urgencia y estado; ordenadas por demora de respuesta (<b>Leer Observación 4</b>)</li></ul></li></ul>',
    '<b>GS</b>: selecciona una solicitud de servicio a analizar.',
    '<b>Sistema</b>: determina que la solicitud de servicio se encuentra en estado creada. El sistema busca y muestra información complementaria: descripción de la solicitud, fecha de creación y archivos adjuntos si posee.',
    '<b>Sistema</b>: muestra los estados posibles a los que puede pasar la solicitud de servicio. (<b>Leer Observación 5</b>)',
    '<b>GS</b>: selecciona el estado que implica asignación de técnico de soporte a la solicitud de servicio.',
    '<b>Sistema</b>: busca empleados cuyo puesto es Técnico de soporte, que se encuentren disponibles para una nueva asignación, y hay al menos un técnico de soporte (<b>Leer Observación 6</b>). El sistema muestra nombre y apellido de cada técnico de soporte y cantidad de solicitudes de servicio asignadas actualmente.',
    '<b>GS</b>: selecciona el técnico de soporte a que le asignará la solicitud de servicio.',
    '<b>Sistema</b>: solicita confirmación de la asignación de técnico de soporte para la resolución de la solicitud de servicio.',
    '<b>GS</b>: confirma la asignación de técnico de soporte para resolver la solicitud de servicio.',
    '<b>Sistema</b>: registra la asignación del técnico de soporte a la solicitud y actualiza el estado de la solicitud a “Asignada”. Fin del caso de uso.']
ST_CU_ALT = ['No existen solicitudes de servicio pendientes de análisis.', 'La solicitud de servicio seleccionada se encuentra reabierta.',
             'El estado seleccionado implica la cancelación de la solicitud de servicio.', 'No hay técnicos de soporte disponibles para asignar la solicitud de servicio.',
             'El GS ingresa comentarios.', 'Se decide enviar una notificación por mail al Informador.', 'Búsqueda de solicitud de servicio por código.']
ST_CU_OBS = ['El Gestor de servicio puede cancelar la ejecución del caso de uso en cualquier momento previo a la confirmación.',
             '<u>Solicitud pendiente de análisis</u>: se considera cualquier solicitud de servicio en estado creada o reabierta.',
             '<u>Demora de respuesta</u>: tiempo transcurrido desde la fecha/hora de carga o reapertura de la solicitud, y la fecha/hora actual.',
             'Las solicitudes se ordenan según demora de respuesta, de mayor a menor tiempo.',
             'Los estados posibles a los que puede pasar la solicitud de servicio que está en estado creada son:<ol><li><b>Asignada</b>: La solicitud cuenta con una solución factible y se asignará a un técnico de soporte para su resolución.</li>'
             '<li><b>Cancelada</b>: La solicitud de servicio se cancelará por no contar con solución factible.</li></ol>',
             'Referirse a Regla de negocio 6. Asignaciones de técnico de soporte.']


def cu_state():
    f = lambda c, cs=4, cl='': f'<tr><td colspan="{cs}" class="{cl}">{c}</td></tr>'
    h = '<table class="cu">'
    h += ('<tr><td style="width:22%">Nro. de orden: 05</td><td colspan="3">Nombre Caso de Uso: <b>Registrar factibilidad de resolución de solicitud de servicio</b></td></tr>'
          f'<tr><td>Prioridad</td><td>{X} Alta</td><td>{O} Media</td><td>{O} Baja</td></tr>')
    h += f(f'Complejidad {O} Simple {X} Mediano {O} Complejo {O} Muy Complejo {O} Extremadamente Complejo')
    h += ('<tr><td colspan="2">Actor Principal: <b>Gestor de servicio (GS)</b></td><td colspan="2">Actor Secundario: <b>Servicio de correo electrónico</b></td></tr>'
          f'<tr><td colspan="2">Tipo de caso de uso&nbsp;&nbsp;&nbsp; {X} <b>Concreto</b></td><td colspan="2">{O} <b>Abstracto</b></td></tr>')
    h += f('Objetivo: <b>Registrar el resultado del análisis de factibilidad de una solicitud de servicio y la asignación de esta a un técnico de soporte cuando sea factible.</b><br>'
           '<b>Flujo descripto: Existen solicitudes pendientes de análisis, la solicitud seleccionada está en estado Creada, es factible de resolución y existen técnicos de soporte disponibles para realizar la asignación.</b>')
    h += ''.join(f(f'{i}.&nbsp;&nbsp;{p}', cl='paso') for i, p in enumerate(ST_CU_PASOS, 1))
    h += f('Flujos Alternativos', cl='banda')
    h += f('<br>'.join(f'<b>A{i}.</b> {a}' for i, a in enumerate(ST_CU_ALT, 1)))
    h += f('<b>Observaciones</b><ol>' + ''.join(f'<li>{o}</li>' for o in ST_CU_OBS) + '</ol>')
    return h + '</table>'


def doc_state():
    h = recuadro_alumno()
    h += ('<div class="pide">Se pide al Estudiante que lea y analice atentamente la situación planteada y en base a ello:</div>'
          '<div class="ind"><p>Rediseñe la realización de caso de uso de análisis presentada aplicando el patrón de diseño adecuado, para resolver la siguiente problemática de diseño:</p>'
          '<p>Diseñar un mecanismo que permita modificar el comportamiento variable de la clase <i>SolicitudDeServicio</i>, de acuerdo con la situación en la que se encuentra. Modelar la dinámica del escenario del caso de uso descripto.</p></div>')
    h += ('<table class="cons" style="margin-top:8pt"><tr><th style="width:66%">Consigna</th><th>Puntaje /<br>Mínimo requerido</th><th>Puntaje<br>alcanzado</th></tr>'
          + ''.join(f'<tr><td class="lst">{l}. {t}</td><td class="n">{p}</td><td></td></tr>' for l, t, p in ST_CONS)
          + '<tr><td style="border:0"></td><td class="r">TOTAL</td><td></td></tr><tr><td style="border:0"></td><td class="r">NOTA</td><td></td></tr></table>')
    h += '<div class="salto"></div><div class="dom">Dominio: Gestión de solicitudes de servicio</div><div class="tit" style="margin-top:2pt">Glosario</div>'
    h += ('<table class="glos claro"><tr><th>Término</th><th>Definición</th></tr>'
          + ''.join(f'<tr><td>{a}</td><td>{b[0].upper() + b[1:]}</td></tr>' for a, b in ST.GLOS) + '</table>')
    h += '<div class="tit">Descripción del negocio</div><div class="ind">' + ''.join(f'<p>{p}</p>' for p in ST_NEGOCIO[0][1]) + '</div>'
    h += '<ul class="guion">' + ''.join(f'<li>{x}</li>' for x in ST_EMPLEADO) + '</ul>'
    h += '<div class="tit">Proceso de gestión de solicitudes de servicio</div><div class="ind"><p>El proceso al que le dará soporte SST se presenta en el siguiente esquema:</p></div>'
    etapas = ['<div class="etapa"><b>' + t + '</b>' + ''.join(f'•&nbsp;{x}<br>' for x in xs) + '</div>' for t, xs in ST_ETAPAS]
    h += '<div class="proc">' + '<span class="flecha">➜</span>'.join(etapas) + '</div>'
    for t, ps in ST_SECCIONES:
        h += f'<div class="tit">{t}</div><div class="ind">' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'
    h += ('<div class="tit">Seguimiento de la solicitud de servicio</div><div class="ind"><p>El empleado informador y el Gestor de servicio podrán consultar en todo momento el estado de la solicitud de servicio.</p>'
          '<p>La consulta en SST permitirá conocer:</p></div><ul class="guion">' + ''.join(f'<li>{x}</li>' for x in ST_SEGUIMIENTO) + '</ul>')
    h += ('<div class="tit2">Definición del Producto de Software</div><div class="tit" style="margin-top:2pt">Objetivo</div>'
          '<div class="ind"><p>Gestionar las solicitudes de servicio para brindar soporte técnico a empleados de una empresa. Brindar información vinculada a la gestión de solicitudes de servicio.</p></div>'
          '<div class="tit">Alcances</div><ul class="guion">' + ''.join(f'<li>{x}</li>' for x in ST_ALCANCES) + '</ul>')
    h += ('<div class="tit">Reglas de negocio</div><div class="ind"><p>Se presentan a continuación algunas de las reglas de negocio aplicables al dominio presentado:</p></div>'
          '<table class="rn"><tr><th>Regla de negocio</th><th>Descripción</th></tr>')
    for nombre, desc in ST.RN:
        num, resto = nombre.split('. ', 1)
        h += f'<tr><td><span class="num">{num}.</span>{resto}</td><td>{desc}</td></tr>'
    h += '</table>'
    h += '<div class="tit2" style="break-before:page">Descripción del caso de uso 05. Registrar factibilidad de resolución de solicitud de servicio</div>' + cu_state()
    h += hoja_diagrama('maq', 'Máquina de Estado de la clase SolicitudDeServicio:', ST.maquina_ss(), 297)
    titulo = 'Realización de caso de uso de análisis para el escenario descripto del caso de uso Registrar factibilidad de resolución de solicitud de servicio'
    h += hoja_diagrama('est', titulo + ' - Vista Estática', ST.clases_analisis(), 330, apaisada=False)
    din = ST.secuencia_analisis()
    for i, s in enumerate(din):
        h += hoja_diagrama(f'din{i}', titulo + ' - Vista dinámica' if i == 0 else '', s, 480)
    return h


# ───────────────────────── Final 21/04/2026 · Sistema de alarma y monitoreo IP CAM ─────────────────────────
IP_CONS = [('1', 'Dada la Vista arquitectónica de la funcionalidad presentada, justifique la inclusión de cada caso de uso en esta vista.', '20/10'),
           ('2', 'Vista de diseño detallada, utilizando un diagrama de componentes', '50/25'),
           ('3', 'Vista de despliegue: Distribución de software en hardware', '30/15')]
IP_GLOS = [('Movimiento', 'Grabación de duración finita en la que se observan cambios en los fotogramas de vídeo según una configuración de sensibilidad establecida.'),
           ('Algoritmo de Machine Learning', 'Algoritmos que reciben y analizan datos de entrada para predecir los valores de salida. El algoritmo identifica patrones en los datos, aprende de las observaciones y hace predicciones.'),
           ('Interfaz de Programación de Aplicaciones (API)', 'La interfaz de programación de aplicaciones, conocida también por la sigla API, es un conjunto de métodos que ofrece cierta biblioteca para ser utilizado por otro software como una capa de abstracción.'),
           ('Producto de software', 'Término utilizado como sinónimo de sistema y de aplicación. Es indistinta la referencia con cualquiera de estos términos.'),
           ('Smartphone', 'Un smartphone o teléfono inteligente, es un teléfono móvil con capacidades de computación avanzadas que permite realizar tareas como navegar por internet, ejecutar aplicaciones, y usar múltiples funciones multimedia, similar a una computadora personal. También referenciado como dispositivo.'),
           ('App', 'Aplicación'), ('N/A', 'No aplica'), ('AP', 'Actor Principal'), ('AS', 'Actor Secundario'), ('SPA', 'Significativo para la arquitectura')]
IP_DESC = [
    ('Descripción del Caso de Estudio', [
        'Una empresa emergente de la ciudad de Córdoba decidió invertir en el desarrollo de una solución económica alternativa a los sistemas de alarma y monitoreo privados de costo elevado. Para eso implementará una aplicación móvil denominada <i>IPCam</i>, que convierte un smartphone en una cámara de vigilancia.',
        'La idea consiste en desarrollar una aplicación de cámara IP de vigilancia utilizando un teléfono inteligente con Android o IOS, que será utilizado como una cámara de vigilancia, lo que permitirá llevar a cabo el seguimiento de lo que sucede en un espacio determinado en tiempo real, como una habitación de una casa o un negocio comercial. Los datos que capturará la aplicación a través de la cámara y micrófono del smartphone deben enviarse a un servidor central, y desde cualquier dispositivo o página web se podrá consultar los datos capturados. La aplicación requerirá acceso a una red Wi-Fi, 3G o 4G para enviar en tiempo real lo que está capturando.',
        'IPCam deberá estar disponible para descargarse desde el Store correspondiente, según sea SO Android y/o IoS. Una vez descargada e instalada se deberá crear una cuenta de usuario, esto permitirá acceder desde cualquier otro dispositivo en tiempo real al video de la cámara y demás opciones de configuración. Los datos solicitados para crear la cuenta son: email, nombre y apellido.',
        'La App tendrá disponibles inicialmente 2 tipos de planes de usuario para utilizar la aplicación: free o premium. El plan de usuario free es gratuito y solo permite 1 dispositivo funcionando como cámara y un máximo de 12s de grabación por movimiento, y un único plan de vigilancia. El plan de usuario premium tiene definido un precio anual, la cantidad de dispositivos es ilimitada y permite resolución HD y un máximo de 30 s de grabación por movimiento y hasta 30 planes de vigilancia. En ambos casos la aplicación solicita permisos de almacenamiento, acceso a cámara y micrófono.',
        'Una vez creada y validada su cuenta el usuario deberá realizar la configuración de la vigilancia. Cabe aclarar que al momento de iniciar sesión se valida que en caso de que sea gratuita, que no supere el máximo de dispositivos permitido, sino falla el inicio de sesión.']),
    ('App Monitor', [
        'El dispositivo monitor es quien puede controlar y ver cada uno de los dispositivos establecidos como cámara y asociados a la cuenta. Si el dispositivo donde se instaló la aplicación se establece como monitor, el sistema solicitará registrar y configurar un sitio de vigilancia.',
        'Para cada sitio a ser monitoreado será necesario indicar nombre, descripción, dirección y tipo de sitio de vigilancia (Hogar, Comercio o Depósito). Los sitios podrán ser sectorizados en una o más zonas indicando un número, superficie y nivel de sensibilidad al movimiento (alta, media o baja).',
        'Será posible automatizar el proceso de vigilancia, definiendo en base a los planes de vigilancia disponibles para una cuenta, un período de vigilancia, es decir, definiendo un horario por cada día de la semana donde se encontrará habilitada la detección de movimiento en cada sitio de vigilancia.',
        'Desde el dispositivo monitor se debe poder seleccionar cualquiera de las cámaras asociadas a la cuenta y activar el streaming en tiempo real del video que la cámara está capturando y cambiar entre la cámara trasera o delantera del dispositivo.']),
    ('App Cámara', [
        'Si al iniciar la aplicación en un dispositivo, se establece como cámara, el sistema debe solicitar que se indique un nombre de la cámara, se seleccione el sitio de vigilancia y la zona de vigilancia en la cual será ubicado. Además, podrá establecer la cámara activa (delantera o trasera), habilitar o deshabilitar el uso del micrófono, habilitar la resolución HD, habilitar la detección y registro de movimiento.']),
    ('Detección de movimientos', [
        'Una vez finalizada la configuración de los dispositivos, y en caso de estar activada la función de detección de movimiento, IPCam comenzará la grabación. Estos videos son analizados cada 10 segundos en busca de cambios en los fotogramas de vídeo mediante un algoritmo de inteligencia artificial que utilizando determinados umbrales establece si se ha producido o no un movimiento. Estos umbrales varían según la opción de sensibilidad configurada para cada zona. En caso de que no se identifique movimiento los últimos 10 segundos no se guardan y son descartados. Por otro lado, si se detecta movimiento, se guarda el video donde se visualiza ese movimiento. La duración del video puede variar entre 2 segundos hasta el máximo de segundos permitido para el tipo de plan.',
        'Todos los videos permanecen en la memoria del dispositivo hasta que puedan ser enviados al servidor central. En caso de no tener acceso a internet los videos serán descartados luego del 3er. intento de sincronización y nunca será registrado un video para ese movimiento. En caso de tener conexión o una vez restablecida, el video se envía al servidor central para crear un movimiento que se registra como Detectado indicando la url a la ubicación del video dentro de un repositorio de archivos, además se envía una notificación push al dispositivo Monitor (solo en caso de que las notificaciones estén habilitadas para la zona de vigilancia asociada). Cada movimiento queda asociado a la zona de vigilancia donde se produjo, registrando además fecha y hora de creación, duración y la cámara que lo detectó.',
        'Al recibir una notificación de un movimiento en el dispositivo monitor, el usuario podrá acceder a reproducir el video quedando registro de que ha sido visto. Además se habilita la opción para marcarlo como un “negativo”, en caso de que se trate, por ejemplo, de la mascota, de algún cambio en la iluminación o de un reflejo. Al marcarlo como negativo se entrenará un algoritmo de machine learning que contribuye a disminuir el registro de eventos que no deberían considerarse movimientos.',
        'Si pasados 3 días de visto el movimiento no es clasificado como negativo, pasa a considerarse automáticamente como positivo para poder alimentar al algoritmo con casos positivos también.',
        'Todos los videos de los movimientos serán mantenidos en el servidor por 7 días, desde donde podrán ser consultados y reproducidos o eliminados. Si un usuario decide guardar un movimiento, se registra la fecha y hora desde que se guarda y será marcado para que no sea eliminado a los 7 días, pero permanecerá así un máximo de 1 mes cuando será eliminado automáticamente. Al guardar un movimiento, el usuario podrá incluir un mensaje descriptivo y un título.',
        'Los movimientos guardados pueden ser compartidos desde la cuenta del usuario para eso se le generará un link público que podrá ser compartido a cualquier persona. Es necesario que quede registrada la fecha y hora en que se comparte un movimiento.',
        'En caso de que un movimiento no haya sido guardado y/o compartido, se eliminará el video automáticamente a los 7 días desde su creación.']),
    ('Estado de salud de las cámaras', [
        'Cada dispositivo establecido como cámara registrará cada 5 minutos su estado de salud, eso implica medir el nivel de batería, nivel de señal de conexión, cantidad de fotogramas registrados por segundo y cantidad de decibeles por segundo.']),
    ('Reporte requeridos', [
        'El usuario no sólo podrá acceder a ver sus movimientos desde el dispositivo Monitor, sino también desde la Web iniciando sesión. Desde ambas opciones, podrá obtener reportes de los movimientos detectados en un periodo de tiempo para cada sitio o zona, y el estado de salud de cada dispositivo indicando cantidad de desconexiones.']),
]
IP_ALCANCE = ['Administrar sitios de vigilancia y sus tipos.', 'Administrar zonas de vigilancia.', 'Administrar niveles de sensibilidad', 'Gestionar planes de vigilancia.',
              'Gestionar dispositivos.', 'Gestionar movimientos.', 'Administrar usuarios con sus perfiles y permisos.',
              'Generar reportes relacionados a movimientos detectados y salud de los dispositivos utilizados.']
_ADM, _VIG, _USU = 'AP: Administrador de APP IPCAM', 'AP: Vigilante', 'AP: Usuario'
IP_CU = [
    ('Registrar nivel de sensibilidad', 'Dar de alta un valor posible de sensibilidad para permitir la configuración de sensibilidad en la detección de un movimiento.', _ADM),
    ('Modificar nivel de sensibilidad', 'Actualizar los datos permitidos de un nivel de sensibilidad.', _ADM),
    ('Consultar nivel de sensibilidad', 'Visualizar los datos de un nivel de sensibilidad.', _ADM),
    ('Eliminar nivel de sensibilidad', 'Dar de baja un valor de nivel de sensibilidad para que no pueda ser usado en las siguientes configuraciones.', _ADM),
    ('Registrar tipo de sitio de vigilancia', 'Dar de alta un tipo de sitio de vigilancia para permitir la configuración de sitios de vigilancia.', _ADM),
    ('Modificar tipo de sitio de vigilancia', 'Actualizar los datos permitidos de un tipo de sitio de vigilancia.', _ADM),
    ('Consultar tipo de sitio de vigilancia', 'Visualizar los datos de un tipo de sitio de vigilancia.', _ADM),
    ('Eliminar tipo de sitio de vigilancia', 'Dar de baja un tipo de sitio de vigilancia para que no pueda ser usado en las siguientes configuraciones.', _ADM),
    ('Registrar sitio de vigilancia', 'Registrar un lugar y su ubicación para ser identificado como sitio de vigilancia.', _VIG),
    ('Modificar sitio de vigilancia', 'Actualizar los datos permitidos de un sitio de vigilancia.', _VIG),
    ('Consultar sitio de vigilancia', 'Visualizar los datos de un sitio de vigilancia.', _VIG),
    ('Eliminar sitio de vigilancia', 'Marcar un sitio de vigilancia como eliminado, para que no pueda ser monitoreado.', _VIG),
    ('Registrar zona de vigilancia', 'Registrar los datos de una zona de vigilancia para un sitio de vigilancia prexistente.', _VIG),
    ('Modificar zona de vigilancia', 'Actualizar los datos permitidos de una zona de vigilancia.', _VIG),
    ('Consultar zona de vigilancia', 'Visualizar los datos de una zona de vigilancia.', _VIG),
    ('Eliminar zona de vigilancia', 'Dar de baja una zona de vigilancia para que ya no pueda ser monitoreada.', _VIG),
    ('Registrar periodo de vigilancia', 'Registrar el periodo de vigilancia para un sitio de vigilancia, indicando hora desde y hasta para cada día de la semana.', _VIG),
    ('Modificar periodo de vigilancia', 'Modificar los datos permitidos para un periodo de vigilancia para un sitio de vigilancia.', _VIG),
    ('Consultar periodo de vigilancia', 'Visualizar los datos de un periodo de vigilancia.', _VIG),
    ('Eliminar periodo de vigilancia', 'Dar de baja los datos de un periodo de vigilancia', _VIG),
    ('Registrar cuenta', 'Registrar una cuenta con los datos del usuario seleccionando el tipo de plan deseado.', _USU),
    ('Modificar cuenta', 'Actualizar los datos permitidos de la cuenta del usuario.', _USU),
    ('Consultar cuenta', 'Visualizar los datos de la cuenta del usuario y el tipo plan elegido.', _USU),
    ('Eliminar cuenta', 'Dar de baja una cuenta para que no pueda ser usada para monitoreo.', _USU),
    ('Registrar cuenta con Google', 'Registrar cuenta de usuario, validando las credenciales a través del servicio provisto por Google.', 'AP: Usuario<br>AS: Autenticación Google'),
    ('Iniciar sesión', 'Iniciar una sesión del sistema validando los permisos del usuario. Alternativamente el inicio de sesión puede hacerse con la cuenta de Google del usuario.', 'AP: Usuario<br>AS: Servicio Autenticación Google'),
    ('Cerrar sesión.', 'Cerrar la sesión del usuario.', _USU),
    ('Establecer dispositivo como cámara.', 'Configurar dispositivo en modo cámara asociándole un sitio y zona donde estará ubicado. Solicitar permisos de acceso a cámara y micrófono.', _VIG),
    ('Establecer cámara activa de dispositivo', 'Seleccionar la cámara activa para un dispositivo en caso de que el dispositivo posea cámara delantera y trasera.', _VIG),
    ('Establecer dispositivo como monitor', 'Configurar un dispositivo en modo monitor para que pueda acceder a cada sitio de vigilancia y monitorear las cámaras.', _VIG),
    ('Registrar plan de vigilancia', 'Dar de alta un plan de vigilancia indicando las limitaciones de uso y precio.', _ADM),
    ('Modificar plan de vigilancia', 'Actualizar los datos permitidos de un plan de vigilancia.', _ADM),
    ('Consultar plan de vigilancia', 'Visualizar los datos de un plan de vigilancia.', _ADM),
    ('Eliminar plan de vigilancia', 'Dar de baja un plan de vigilancia para que no pueda ser seleccionado en las futuras cuentas.', _ADM),
    ('Activar streaming de vigilancia', 'Acceder al video que se está grabando en ese momento de una cámara particular.', _VIG),
    ('Detectar movimiento', 'Analizar los cuadros de video y según niveles de sensibilidad registrar en el dispositivo cámara un video con fecha y hora actual. Llama al CU 37. Sincronizar Movimiento para enviar y registrar el movimiento en el servidor.', 'AP: N/A<br>AS: Dispositivo Cámara.'),
    ('Sincronizar movimiento', 'Registrar un movimiento en el servidor asignándole una url privada, notificando al dispositivo monitor por los medios habilitados. Llama al CU 38. Almacenar video de movimiento para guardar el video del movimiento.', 'AS: Dispositivo Monitor'),
    ('Almacenar video de movimiento', 'Guardar el video del movimiento en el repositorio de archivos asignándole una url privada.', 'N/A'),
    ('Visualizar movimiento', 'Abrir y reproducir el video de un movimiento.', _VIG),
    ('Clasificar movimiento', 'Marcar un movimiento según sea positivo o falso positivo, de esta forma se va entrenando un algoritmo de machine learning que contribuye a disminuir el registro de eventos que no deberían considerarse movimientos.', _VIG),
    ('Guardar movimiento', 'Marcar el movimiento para que no sea eliminado dentro de los 7 días incluyendo un título y descripción', _VIG),
    ('Generar url pública del movimiento', 'Generar una url pública para el movimiento registrado. Se extiende con el caso de uso 49. Publicar movimiento en redes sociales.', _VIG),
    ('Caducar movimientos', 'Eliminar el video del movimiento que tenga más de 7 días de antigüedad (la historia del movimiento no se pierde, sí el video)', 'N/A'),
    ('Medir salud de dispositivo', 'Registrar los valores censados (nivel de batería, nivel de señal de conexión, cantidad de fotogramas registrados por segundo y cantidad de decibeles por segundo) para un dispositivo cámara cada 5 minutos.', 'AP: N/A<br>AS: Dispositivo Cámara.'),
    ('Verificar movimiento positivo', 'Marcar aquellos movimientos como positivos si ya han sido vistos por el usuario pasados 3 días desde su creación', 'N/A'),
    ('Generar reporte de salud por dispositivo', 'Mostrar gráficas para cada variable censada de un dispositivo cámara en un periodo de tiempo.', _VIG),
    ('Generar reporte de movimientos por sitio', 'Mostrar listado de movimientos por sitio de vigilancia en un periodo de tiempo, excluyendo los falsos positivos.', _VIG),
    ('Generar reporte de movimientos “falso positivo”', 'Mostrar listado de movimientos marcados como falso positivos en un periodo de tiempo', _VIG),
    ('Publicar movimiento en redes sociales', 'Publicar el link de público del movimiento en una publicación para compartir por redes sociales de Meta (Facebook, Instagram y/o WhatsApp).', 'AP: Vigilante<br>AS: Servicio Publicación Meta'),
]
IP_SCS = [('Dominios Core', ['Aprendizaje Sobre Movimientos', 'Gestión de movimientos']),
          ('Dominios de Soporte', ['Lugares de vigilancia', 'Cámaras', 'Planes de Vigilancia', 'Tipos de cuentas de usuario']),
          ('Dominios genéricos', ['Integración con Google', 'Integración con Meta', 'Notificaciones Push', 'Usuarios'])]


def doc_ipcam():
    h = recuadro_alumno()
    h += ('<div class="pide">Se pide al Estudiante que lea y analice atentamente la situación planteada y en base a ello diseñe las siguientes vistas arquitectónicas utilizando un estilo arquitectónico de microservicios:</div>'
          '<table class="cons" style="margin-top:4pt"><tr><th style="width:68%">Consigna</th><th>Puntaje<br>Máx./Mín.</th><th>Puntaje<br>alcanzado</th></tr>'
          + ''.join(f'<tr><td class="lst">{n}.&nbsp; {t}</td><td class="n">{p}</td><td></td></tr>' for n, t, p in IP_CONS)
          + '<tr><td class="r">TOTAL</td><td class="n">100</td><td></td></tr><tr><td style="border:0"></td><td class="r">NOTA</td><td></td></tr></table>')
    h += '<div class="tit" style="margin-top:18pt">Sistema de alarma y monitoreo – IP CAM</div><div class="tit" style="margin:10pt 0 0">Glosario</div>'
    h += '<table class="glos oscuro"><tr><th>Término</th><th>Definición</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in IP_GLOS) + '</table>'
    for i, (t, ps) in enumerate(IP_DESC):
        salto = ' style="break-before:page"' if i == 0 else ''
        h += f'<div class="tit"{salto}>{t}</div><div class="amplio">' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'
    h += ('<div class="tit">Definición del Producto de Software</div><div class="tit">Objetivo del Producto de Software:</div>'
          '<div class="amplio"><p>Gestionar movimientos detectados en zonas de vigilancia utilizando dispositivos como cámaras y obtener reportes relacionados con los movimientos y los dispositivos.</p></div>'
          '<p style="margin-top:8pt"><b>Alcance:</b> El producto deberá contemplar los siguientes alcances:</p><ul class="punta">' + ''.join(f'<li>{x}</li>' for x in IP_ALCANCE) + '</ul>')
    h += ('<div class="tit">Listado de Casos de Uso:</div><p>A continuación, se muestra un listado <b>no exhaustivo</b> de los CU de la aplicación descripta:</p>'
          '<table class="lcu"><tr><th>Caso de uso</th><th>Objetivo o Breve Descripción</th><th>Actor</th></tr>'
          + ''.join(f'<tr><td>{i}.&nbsp; {n}</td><td>{d}</td><td>{a}</td></tr>' for i, (n, d, a) in enumerate(IP_CU, 1)) + '</table>')
    h += ('<div class="tit" style="break-before:page">Requerimientos no funcionales:</div><table class="rnf"><tr><th>Nº</th><th>Nombre</th><th>Descripción</th><th>SPA</th><th>Justificación</th></tr>'
          + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in IP.RNF) + '</table>')
    cajas = [f'<div class="scs"><h4>Service Containment Space<br>{t}</h4><div class="elips">' + ''.join(f'<span>{x}</span>' for x in xs) + '</div></div>' for t, xs in IP_SCS]
    h += ('<div class="tit" style="break-before:page">Descomposición por subdominios</div>'
          f'<div style="display:flex;gap:12pt;margin:10pt 0 14pt"><div style="flex:1">{cajas[0]}</div><div style="flex:1.4">{cajas[1]}</div></div>{cajas[2]}')
    h += hoja_diagrama('func', 'Vista Arquitectónica de la Funcionalidad', IP.cu_ipcam(), 297)
    return h


# ───────────────────────── lo anotado a mano ─────────────────────────
# Cada marca va a la primera hoja donde está su texto (o la frase de «en», si se da; «desde» = desde qué hoja buscar, -1 = la última).
def repartir(d, marcas):
    plan = {}
    for m in marcas:
        m = dict(m)
        desde, clave = m.pop('desde', 0), m.pop('en', None) or m.get('t') or m.get('r')
        desde = desde % len(d)
        i = next((i for i in range(desde, len(d)) if d[i].search_for(clave)), None)
        if i is None:
            print('  aviso: no está en ninguna hoja:', clave); continue
        if d[i].rect.width < 600:
            m.setdefault('margen', True)          # en las hojas de texto, la nota va al costado, fuera del texto
        plan.setdefault(i, []).append(m)
    return plan


def plan_state(d):
    """lo que marcaría alguien que estudia el final"""
    return repartir(d, [
        {'t': 'Apellido y Nombre:', 'n': f'así te lo dan · la resolución sigue después de la hoja {len(d)}', 'c': VERDE, 'lado': 'arriba'},
        {'t': 'modificar el comportamiento variable de la clase', 'm': 'hl', 'n': 'comportamiento que cambia según el estado → patrón <b>STATE</b>', 'c': ROJO},
        {'t': 'de acuerdo con la situación en la que se encuentra', 'm': 'hl'},
        {'t': 'incluyendo todos los cambios necesarios', 'm': R, 'n': 'no alcanza con dibujar: marcar qué mensajes cambian'},
        {'t': '45 / 22', 'm': R, 'n': 'la secuencia es lo que más pesa', 'c': ROJO},
        {'t': '35 / 17', 'm': 'subraya', 'n': 'mínimo en <b>cada</b> consigna, no solo en el total'},
        {'t': 'principios de diseño involucrados', 'm': 'hl', 'n': 'abierto/cerrado, SRP, polimorfismo…'},
        {'t': 'con una descripción textual o pseudocódigo', 'm': 'subraya', 'n': 'pseudocódigo de cada método nuevo'},
        {'t': 'El estado actual y los estados previos', 'm': V, 'n': 'historial: el CambioDeEstado se queda', 'c': VERDE},
        {'t': 'quede reabierta', 'm': V, 'n': '→ <b>Reabierta</b>', 'c': VERDE},
        {'t': 'hasta 3 veces', 'm': V, 'n': 'rechazos &lt; 4 → Reabierta · = 4 → <b>NoResuelta</b>', 'c': VERDE},
        {'t': 'obligado a asignar', 'm': 'hl', 'n': 'Reabierta solo puede ir a Asignada'},
        {'t': 'pendiente de conformidad', 'm': V, 'n': '→ Pendiente&shy;DeConformidad', 'c': VERDE},
        {'t': 'queda finalizada de manera definitiva', 'm': V, 'n': 'sin respuesta en 48 h → <b>Finalizada</b> (controlar&shy;Plazo&shy;Respuesta)', 'c': VERDE},
        {'t': 'pendientes de análisis', 'en': 'Flujos Alternativos', 'k': 1, 'm': 'hl', 'n': 'creada o reabierta: lo contesta el estado', 'c': ROJO},
        {'t': 'se encuentra en estado creada', 'm': 'hl', 'n': 'depende del estado'},
        {'t': 'muestra los estados posibles', 'm': 'hl', 'n': 'a dónde puede pasar: lo sabe cada estado', 'c': ROJO},
        {'t': 'actualiza el estado de la solicitud a', 'm': R, 'n': 'la transición la hace el estado: Creada crea la Asignada', 'c': ROJO},
        {'t': 'Máquina de Estado de la clase', 'm': 'subraya', 'n': 'cada estado → una clase que hereda de Estado (7)', 'c': ROJO},
        {'t': '/asignarATecnico()', 'en': 'Máquina de Estado de la clase', 'k': 0, 'm': 'hl', 'n': 'cada /método() = una operación de Estado; la redefine el estado que la permite'},
        {'t': 'esPendienteDeAnalisis()', 'en': 'Vista Estática', 'm': R, 'n': 'estos se van: ahora pregunta el estado', 'c': ROJO},
        {'t': 'tieneEstadoAsignada()', 'en': 'Vista Estática', 'm': R},
        {'t': 'esReabierta()', 'en': 'Vista Estática', 'm': 'hl', 'n': 'Estado pasa a ser <b>abstracta</b>; los esX() ya no hacen falta', 'c': ROJO},
        {'t': 'finalizarCEActual()', 'en': 'Vista Estática', 'm': 'hl', 'n': 'la solicitud: + estadoActual y le delega'},
        {'t': 'estoyPendienteDeAnalisis()', 'en': 'mientras haya servicios del gestor', 'm': R, 'n': 'loop de CambioDeEstado → esto cambia con State', 'c': ROJO},
        {'t': 'sigue en la hoja siguiente', 'n': 'la foto no se leía entera: rearmada con lo que se lee y la vista estática', 'c': GRIS, 'lado': 'izq'},
        {'t': 'finalizarCEActual()', 'en': 'mientras haya empleados', 'm': R, 'n': 'el cambio de estado lo hace la solicitud → con State, su estado', 'c': ROJO},
        {'t': 'estaEnEstadoAsignada()', 'en': 'mientras haya empleados', 'm': 'hl', 'n': 'otra pregunta al estado'},
    ])


def plan_ipcam(d):
    return repartir(d, [
        {'t': 'Apellido y Nombre:', 'n': f'así te lo dan · la resolución sigue después de la hoja {len(d)}', 'c': VERDE, 'lado': 'arriba'},
        {'t': 'estilo arquitectónico de microservicios', 'm': 'hl', 'n': 'un servicio por subdominio, cada uno con su BD', 'c': ROJO},
        {'t': 'justifique la', 'm': 'hl', 'n': 'por qué es SPA: RNF, actor externo, núcleo o el que define a los demás (ABMC, reporte)'},
        {'t': '50/25', 'm': R, 'n': 'lo que más pesa', 'c': ROJO},
        {'t': 'Vista de despliegue', 'm': 'subraya', 'n': 'ver RNF 10'},
        {'t': 'Wi-Fi, 3G o 4G', 'm': 'hl', 'n': 'RNF 3'},
        {'t': 'free o premium', 'm': V, 'n': 'subdominio: tipos de cuenta', 'c': VERDE},
        {'t': 'no supere el máximo de dispositivos', 'm': 'hl', 'n': 'lo valida el iniciar sesión (CU 26)'},
        {'t': 'activar el streaming', 'm': V, 'n': 'servicio de cámaras', 'c': VERDE},
        {'t': 'cada 10 segundos', 'm': 'hl', 'n': 'corre <b>en el celular</b> (CU 36)', 'c': ROJO},
        {'t': '3er. intento de sincronización', 'm': 'hl', 'n': 'RNF 7: reintentos en la app', 'c': ROJO},
        {'t': 'notificación push', 'm': V, 'n': 'genérico: notificaciones push', 'c': VERDE},
        {'t': 'algoritmo de machine learning', 'm': V, 'n': '<b>núcleo</b>: aprendizaje', 'c': VERDE},
        {'t': 'por 7 días', 'm': 'hl', 'n': 'proceso automático: caducar (43)'},
        {'t': 'cada 5 minutos', 'm': 'hl', 'n': 'CU 44: mucho volumen'},
        {'t': 'no exhaustivo', 'm': 'hl'},
        {'t': 'Registrar nivel de', 'en': 'no exhaustivo', 'm': C, 'n': 'en celeste: los 13 que están en la vista (hay que justificarlos)'},
        {'t': 'Modificar nivel de', 'en': 'no exhaustivo', 'm': C}, {'t': 'Consultar nivel de', 'en': 'no exhaustivo', 'm': C},
        {'t': 'Eliminar nivel de', 'en': 'no exhaustivo', 'm': C, 'n': 'ABMC: uno representa a todos', 'c': ROJO},
        {'t': 'Iniciar sesión', 'en': 'Cerrar sesión.', 'm': C},
        {'t': 'Detectar movimiento', 'en': 'Activar streaming', 'm': C, 'n': 'sin actor: lo dispara el dispositivo', 'c': ROJO},
        {'t': 'Sincronizar movimiento', 'en': 'Activar streaming', 'k': 1, 'm': C}, {'t': 'Almacenar video de', 'en': 'Activar streaming', 'k': 1, 'm': C},
        {'t': 'Clasificar movimiento', 'en': 'Activar streaming', 'm': C, 'n': 'núcleo', 'c': ROJO},
        {'t': 'Generar url pública del', 'en': 'Activar streaming', 'm': C}, {'t': 'Medir salud de', 'en': 'Activar streaming', 'm': C},
        {'t': 'Generar reporte de salud', 'en': 'Activar streaming', 'm': C}, {'t': 'Publicar movimiento en', 'en': 'Activar streaming', 'k': 1, 'm': C},
        {'t': 'Requerimientos no funcionales', 'm': 'subraya', 'n': 'cada RNF con SPA «Sí» se tiene que ver en el diseño'},
        {'t': 'Multiple Service Per Host', 'm': R, 'n': 'despliegue: todo en un solo servidor', 'c': ROJO},
        {'t': 'Dominios Core', 'm': 'hl', 'n': 'core = lo que diferencia al negocio', 'c': ROJO},
        {'t': 'Dominios genéricos', 'm': 'hl', 'n': 'cada círculo = un microservicio'},
        {'t': 'Vista Arquitectónica de la Funcionalidad', 'desde': -1, 'm': 'subraya', 'n': 'justificar cada uno de estos 13 CU (consigna 1)', 'c': ROJO},
    ])


FINALES = {
    'state': dict(doc=doc_state, plan=plan_state, res=ST.doc, catedra='Cátedra Diseño de Sistemas de Información', examen='EXAMEN FINAL – 04/08/2026', pie='pagina',
                  destino='final-2026-08-04-state-resuelto.pdf', titulo='DSI · Final 04/08/2026 (solicitudes de servicio, State), resuelto',
                  pie_res='Diseño de Sistemas de Información · Final 04/08/2026 (solicitudes de servicio, State) · Resolución'),
    'ipcam': dict(doc=doc_ipcam, plan=plan_ipcam, res=IP.doc, catedra='Cátedra de Diseño de Sistemas de Información', examen='EXAMEN FINAL – 21/04/2026', pie='hoja',
                  destino='final-2026-04-21-ipcam-resuelto.pdf', titulo='DSI · Final 21/04/2026 (IP CAM, microservicios), resuelto',
                  pie_res='Diseño de Sistemas de Información · Final 21/04/2026 (IP CAM) · Resolución'),
}


def armar(cual):
    """el enunciado en la hoja de la cátedra, anotado, y detrás la resolución, en un solo PDF"""
    f = FINALES[cual]
    with tempfile.TemporaryDirectory() as tmp:
        d = encabezar(html_a_pdf_papel(f['doc'](), os.path.join(tmp, 'crudo.pdf')), f['catedra'], f['examen'], f['pie'])
        limpio = os.path.join(tmp, 'limpio.pdf'); d.save(limpio)
        d = pymupdf.open(limpio)
        escalas = {i: .84 for i, pg in enumerate(d) if pg.rect.width < 900}        # las hojas de texto se achican para las notas
        anotado, resolucion = os.path.join(tmp, 'enunciado.pdf'), os.path.join(tmp, 'resolucion.pdf')
        anotar_pdf(d, f['plan'](d), anotado, f['titulo'], tam=10.5, escalas=escalas)
        html_a_pdf(f['res'](), resolucion, f['pie_res'], f['titulo'])
        out = pymupdf.open(anotado)
        n_enun = len(out)
        out.insert_pdf(pymupdf.open(resolucion))
        out.set_toc([[1, 'El examen, como lo da la cátedra (anotado)', 1], [1, 'Resolución', n_enun + 1]])
        out.set_metadata({'title': f['titulo'], 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        out.del_xml_metadata()
        destino = os.path.join(DIR, f['destino'])
        out.save(destino, garbage=4, deflate=True)
        return n_enun, len(out) - n_enun


def main(cuales=None):
    for c in cuales or list(FINALES):
        e, r = armar(c)
        print(os.path.relpath(os.path.join(DIR, FINALES[c]['destino']), RAIZ), f'{e} hojas de enunciado + {r} de resolución')


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if a in FINALES])
