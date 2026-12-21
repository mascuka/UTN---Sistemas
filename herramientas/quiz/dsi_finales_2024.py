#!/usr/bin/env python3
"""DSI · los dos finales de 2024, con el mismo formato que los de 2026: el examen «en papel», como lo entrega la cátedra y
anotado a mano, y a continuación, en el mismo PDF, la resolución (con el estilo de siempre, en colores).

- material/diseno-de-sistemas-de-informacion/final/final-2024-11-26-bolsines-resuelto.pdf
  26/11/2024 · Bolsines (envío de documentación entre comisiones médicas): CU 19 «Generar bolsín».
- material/diseno-de-sistemas-de-informacion/final/final-2024-12-03-concursos-resuelto.pdf
  03/12/2024 · Concursos y control de gestión docente: CU 7 «Asignar tribunal docente a un concurso».

Los dos son el práctico del 1º parcial: la vista de análisis (45 puntos) y la secuencia (55) del caso de uso que se da en
el examen. La descripción del caso (el dominio, sin el caso de uso) se había publicado días antes.

Los textos están pasados de las fotos que circularon y de la descripción del caso de la cátedra. Las fotos no se publican:
una tiene el nombre, el legajo, la nota y la docente de quien rindió, y todas, alrededor, la resolución a mano de alumnos.
La hoja copia el formato del examen de 2024: el encabezado en recuadro (escudo, «Diseño de Sistemas de Información /
Examen Final», «Fecha / Nota»), el recuadro del alumno, la tabla de consignas, el glosario sombreado, las reglas de negocio
con la primera columna gris, el caso de uso con casilleros y el pie con el ciclo lectivo, el turno y «Hoja: n de N».
Desde la raíz:  python3 herramientas/quiz/dsi_finales_2024.py [bolsines|concursos]
"""
import os, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import pymupdf                                                    # noqa: E402
from aco import html_a_pdf, RAIZ                                  # noqa: E402
import aco_parciales_2023 as A                                    # noqa: E402
import dsi1_parciales as P1                                       # noqa: E402
import dsi_finales_papel as FP                                    # noqa: E402
from dsi_finales_papel import X, O, CARLITO, escudo, repartir, V, C, R  # noqa: E402
from dsi_diagramas import clases, secuencia                       # noqa: E402
from anotar import anotar_pdf, ROJO, VERDE, GRIS                  # noqa: E402

DIR = FP.DIR

# ───────────────────────── la hoja de 2024 ─────────────────────────
CSS24 = """
.alumno24 { margin: 4pt 0 12pt; }
.alumno24 td { border: .8pt solid #000; padding: 2pt 5pt; font-size: 9.6pt; height: 14pt; }
.alumno24 td.sello { width: 13%; text-align: center; vertical-align: middle; }
.alumno24 td.sello span { display: inline-block; width: 40pt; height: 40pt; border: .8pt solid #000; border-radius: 50%; font-size: 4.5pt; line-height: 1.1; padding-top: 12pt; box-sizing: border-box; }
.alumno24 td.nom { width: 50%; }
.pide24 { font-size: 11.6pt; font-weight: 700; margin: 4pt 12pt 8pt; line-height: 1.25; }
.cons24 { width: 94%; margin: 0 auto 12pt; }
.cons24 td { border: .8pt solid #000; padding: 2pt 6pt; font-size: 11pt; vertical-align: top; }
.cons24 td.p { width: 22%; font-weight: 700; text-align: right; vertical-align: middle; }
.cons24 td.n { padding-left: 18pt; text-indent: -13pt; }
.cons24 tr.tot td { text-align: right; font-weight: 700; }
.dom24 { font-size: 13pt; color: #404040; margin: 4pt 0 6pt; }
.dom24b { font-size: 11.5pt; font-weight: 700; margin: 4pt 0 6pt; }
.sub24 { font-size: 11pt; color: #404040; margin: 10pt 0 3pt; }
.subb24 { font-size: 10.6pt; font-weight: 700; text-decoration: underline; margin: 9pt 0 3pt; letter-spacing: .3pt; }
.gris24 { background: #e6e6e6; padding: 3pt 6pt 5pt; margin: 2pt 0 8pt; }
.gris24 ul { margin: 0; padding-left: 16pt; } .gris24 li { margin: 0 0 1pt; }
.campos24 { width: 92%; margin: 4pt auto 8pt; }
.campos24 td { border: .6pt solid #000; padding: 1pt 5pt; font-size: 9.6pt; }
.campos24 td:first-child { font-weight: 700; width: 26%; }
.campos24.der td:first-child { text-align: right; }
.rn24 td, .rn24 th { border: .6pt solid #fff; padding: 2pt 5pt 4pt; font-size: 10pt; }
.rn24 th { background: #595959; color: #fff; text-align: left; font-weight: 700; }
.rn24 td:first-child { width: 20%; background: #595959; color: #fff; font-weight: 700; }
.rn24 td:last-child { background: #e8e8e8; } .rn24 tr:nth-child(even) td:last-child { background: #d9d9d9; }
.rn24 ul { margin: 0; padding-left: 14pt; list-style: square; }
.cu24 td { border: .8pt solid #000; padding: 1pt 4pt; font-size: 9.8pt; }
.cu24 .banda { background: #bfbfbf; font-weight: 700; }
.cu24 .paso { padding-left: 20pt; text-indent: -14pt; }
.nota24 { font-weight: 700; margin-top: 6pt; }
.vacia { break-before: page; height: 200mm; }
"""


def recuadro24():
    return ('<table class="alumno24"><tr><td class="sello" rowspan="3"><span>LA UTN HOY UNE<br>LA EDUCACIÓN<br>PÚBLICA</span></td>'
            '<td class="nom" rowspan="3">APELLIDO Y NOMBRE:</td><td>Legajo:</td></tr><tr><td>Año de Regularización:</td></tr>'
            '<tr><td>Docente con quién cursó:</td></tr></table>')


def consigna24():
    return ('<div class="pide24">Se pide al Estudiante que lea y analice atentamente la situación planteada y en base a ello modele la '
            'realización de caso de uso de análisis para el escenario del caso de uso descripto, para ello:</div>'
            '<table class="cons24"><tr><td class="n">1. Construya la <b>vista de análisis</b> que incluye las clases necesarias para dar '
            'soporte al escenario descripto y a la máquina de estados construida en el punto 1</td><td class="p">/45 pts.</td></tr>'
            '<tr><td class="n">2. Complete el modelado del escenario descripto en el caso de uso, realizado con <b>diagrama de secuencia</b>. '
            'Considere en el modelado la aplicación de los patrones GRASP de Análisis.</td><td class="p">/55 pts.</td></tr>'
            '<tr class="tot"><td>Puntaje total obtenido</td><td class="p">/100 pts.</td></tr></table>')


def cu24(nombre, nro, actor, objetivo, pasos, alternativos, observaciones, complejidad='Mediano', obs_tit=None):
    f = lambda c, cl='': f'<tr><td colspan="4" class="{cl}">{c}</td></tr>'
    comp = ' '.join(f'{X if c == complejidad else O} {c}' for c in ('Simple', 'Mediano', 'Complejo', 'Muy Complejo', 'Extremadamente Complejo'))
    h = '<table class="cu24">'
    h += (f'<tr><td colspan="3" class="banda">Nombre del Caso de uso: <span style="font-weight:400">{nombre}</span></td><td class="banda">Nro. de orden: {nro}</td></tr>'
          f'<tr><td style="width:18%"><b>Prioridad:</b></td><td>{X} Alta</td><td>{O} Media</td><td>{O} Baja</td></tr>')
    h += f(f'<b>Complejidad:</b> {comp}')
    h += (f'<tr><td colspan="2"><b>Actor Principal:</b> {actor}</td><td colspan="2"><b>Actor Secundario:</b> no aplica</td></tr>'
          f'<tr><td colspan="2"><b>Tipo de Caso de uso:</b> &nbsp;&nbsp;{X} Concreto</td><td colspan="2">{O} Abstracto</td></tr>')
    h += f(f'<b>Objetivo:</b> {objetivo}')
    h += f('Flujo Descripto:' if obs_tit is None else 'Flujo Básico', cl='banda')
    h += ''.join(f(f'{i}.&nbsp; {p}', cl='paso') for i, p in enumerate(pasos, 1))
    h += f('Flujos Alternativos', cl='banda')
    h += ''.join(f(f'<b>A{i}:</b> {a}') for i, a in enumerate(alternativos, 1))
    if obs_tit is None:
        h += ''.join(f(f'<b>Observación {i}:</b> {o}') for i, o in enumerate(observaciones, 1))
    else:
        h += f('<b>Observaciones:</b><ol style="margin:0;padding-left:16pt">' + ''.join(f'<li>{o}</li>' for o in observaciones) + '</ol>')
    return h + '</table>'


def encabezar24(d, fecha, pie_turno, formulario=False):
    """el encabezado de 2024 (en recuadro: escudo, título, fecha y nota) y el pie (ciclo, turno y «Hoja: n de N»)"""
    reg, neg = pymupdf.Font(fontfile=CARLITO.format('Regular')), pymupdf.Font(fontfile=CARLITO.format('Bold'))
    img, n = escudo(), len(d)
    for i, pg in enumerate(d):
        W, H = pg.rect.width, pg.rect.height
        k = 1 if (abs(W - 595) < 3 or abs(W - 842) < 3) else (W / 842 if W > H else W / 595)
        pg.insert_font(fontname='CarR', fontfile=CARLITO.format('Regular')); pg.insert_font(fontname='CarB', fontfile=CARLITO.format('Bold'))
        x0, x1, y0, y1 = 48 * k, W - 48 * k, 22 * k, 66 * k
        xa, xb = x0 + 118 * k, x1 - 98 * k
        for r in (pymupdf.Rect(x0, y0, xa, y1), pymupdf.Rect(xa, y0, xb, y1), pymupdf.Rect(xb, y0, x1, y1)):
            pg.draw_rect(r, color=(.3, .3, .3), width=.6 * k)
        pg.draw_line((xb, (y0 + y1) / 2), (x1, (y0 + y1) / 2), color=(.3, .3, .3), width=.6 * k)
        cx = (x0 + xa) / 2
        pg.insert_image(pymupdf.Rect(cx - 6.5 * k, y0 + 3 * k, cx + 6.5 * k, y0 + 19 * k), stream=img)
        for j, t in enumerate(('Universidad Tecnológica Nacional', 'Facultad Regional Córdoba', 'Ing. en Sistemas de Información')):
            pg.insert_text((cx - reg.text_length(t, 5.2 * k) / 2, y0 + (25 + j * 6.2) * k), t, fontname='CarR', fontsize=5.2 * k)
        for j, t in enumerate(('Diseño de Sistemas de Información', 'Examen Final')):
            pg.insert_text(((xa + xb) / 2 - neg.text_length(t, 12.5 * k) / 2, y0 + (17 + j * 16) * k), t, fontname='CarB', fontsize=12.5 * k)
        pg.insert_text((xb + 4 * k, y0 + 13 * k), f'Fecha: {fecha}', fontname='CarR', fontsize=9 * k)
        pg.insert_text((xb + 4 * k, y0 + 35 * k), 'Nota:', fontname='CarR', fontsize=9 * k)
        y = H - 40 * k
        pg.draw_line((52 * k, y), (W - 52 * k, y), color=(.35, .35, .35), width=.6 * k)
        pg.insert_text((54 * k, y + 11 * k), 'Ciclo lectivo 2024', fontname='CarR', fontsize=9.5 * k)
        if formulario:
            pg.insert_text((54 * k, y + 17 * k), 'F0026-W-201102', fontname='CarR', fontsize=4.6 * k)
        pg.insert_text((W / 2 - reg.text_length(pie_turno, 9.5 * k) / 2, y + 13 * k), pie_turno, fontname='CarR', fontsize=9.5 * k)
        t = f'Hoja: {i + 1} de {n}'
        pg.insert_text((W - 56 * k - neg.text_length(t, 9.5 * k), y + 20 * k), t, fontname='CarB', fontsize=9.5 * k)
    d.set_metadata({'title': '', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
    d.del_xml_metadata()
    return d


def html_papel(cuerpo):
    return f'<style>{CSS24}</style>' + cuerpo


# ═════════════════════════ 26/11/2024 · Bolsines ═════════════════════════
B_GLOS = ['EB: Encargado de Bolsines', 'CM: Comisión médica.', 'CMJ: Comisión médica jurisdiccional.', 'CMC: Comisión médica central.',
          'C.A.B.A.: Ciudad autónoma de Buenos Aires',
          'Bolsín: bolsa o saco de tela utilizado para transportar documentos de un organismo a otro. Estas bolsas suelen ser resistentes '
          'y duraderas, diseñadas específicamente para proteger los documentos que contiene durante el transporte.',
          'Precinto: dispositivo físico numerado que se coloca sobre mecanismos de cierre para asegurar que éstos no se abran sin autorización.']
B_DOC = [('Tipo Documento', 'Es el tipo de documento que se envía, como, por ejemplo: expediente, dictamen, estudio médico, carta documento, etc.'),
         ('Fecha de Pase', 'Es la fecha a partir de la cual la documentación deberá ser enviada.'),
         ('Comisión Asignada', 'CM en la que la documentación está en el momento actual.'),
         ('Enviado por', 'Trabajador de la Comisión Médica Origen que envía la documentación.'),
         ('Dirigido a', 'Trabajador de la Comisión Médica Destino al que se le envía la documentación.'),
         ('Asunto', 'Descripción relevante de la documentación que se envía'),
         ('Archivo', 'Se puede asociar más de un archivo a la documentación admitiendo diferentes formatos como PDF o imágenes en formato BMP, TIFF, JPEG, PNG, GIF, entre otros.')]
B_BOLSIN = [('Fecha', 'Fecha de generación de Bolsín.'), ('Comisión Médica Origen', 'CM que genera el bolsín a enviar.'),
            ('Comisión Médica Destino', 'CM que recibirá el bolsín.'), ('Peso', 'Peso expresado en gramos.'),
            ('Nro. precinto', 'Número del precinto con el que se cierra el bolsín.'), ('Remitos que contiene', 'Nro. de los Remitos que contiene el bolsín.')]
B_RN = [
    ('Contenido de un Bolsín', 'Un bolsín puede contener documentación para una o más CM’s destino. Se puede agregar al bolsín uno o más remitos que agrupan documentación. '
     'Un bolsín puede modificarse quitando remitos con toda la documentación asociada al remito, es decir remito completo.<br>Mientras el bolsín está en la CM de origen '
     'podrá eliminarse o modificarse. En este caso el remito que se quita del bolsín vuelve al estado <i>creado</i> y la documentación asociada vuelva al estado en remito.'),
    ('Trazabilidad del bolsín', 'Se debe poder informar en qué estado está cada bolsín en todo momento y qué empleado es el responsable de efectuar cada cambio de estado.'),
    ('Remito por CM', 'Se genera un remito para cada CM destino que describe la documentación dirigida a esa CM. Se debe generar un remito por cada Comisión médica destino. '
     'Esto es, el trabajador de la CM selecciona documentación para enviar, que tienen destinos diferentes, por ejemplo, CM Tucumán, CM Rosario, y CM La Plata. '
     'El sistema deberá generar 3 (tres) remitos distintos con la documentación correspondiente según el destino.'),
    ('Movimiento de la Documentación', 'Al ingresar la documentación al sistema quedará en estado <i>registrada</i> y luego cuando se la incluye en un remito, pasa del estado '
     '<i>registrada</i> al estado <i>en remito</i>.<br>Al cancelar un remito, la documentación vuelve al estado registrada, hasta que vuelva a incorporarse a un nuevo remito.<br>'
     'Al eliminar un bolsín la documentación asociada a los remitos que contiene pasa al estado en remito.'),
    ('Agregar Documentación a un Bolsín', 'Cuando la documentación incluida en un remito se agrega a un bolsín se actualiza su estado a <i>bolsín saliente</i>.'),
    ('Retiro de un Bolsín', 'Cuando el correo retira el bolsín de la CM se actualizará:<ul><li>El estado del bolsín de cerrado a <i>enviado</i></li>'
     '<li>El estado de los remitos de <i>bolsín saliente</i> a <i>enviado</i></li><li>El estado de la documentación de cada remito de bolsín saliente a bolsín enviado.</li></ul>'),
    ('Recepción de un Bolsín en una CM destino', '<ul><li>El contenido del bolsín es igual al registrado: se registra el bolsín como recibido, los remitos y la documentación '
     'asociada pasa al estado recibida y aceptada.</li><li>No se recibe toda la documentación asociada a los remitos que contiene el bolsín, en ese caso la documentación '
     'queda como no recibida. Se notifica a la CM origen para que la documentación vuelve al estado registrada, y pueda vincularse nuevamente a un remito. También puede '
     'darse de baja porque se considera que ya no es relevante su envío.</li><li>Documentación que no corresponde al destino: se marca como recibida y rechazada. Esta '
     'documentación debe ser enviada de vuelta al origen. Esto es, debe poder asociarse esta documentación a un nuevo remito para enviar.</li><li>Se recibe documentación '
     'para redirigir a otra área: acá la CM de destino es la CMC y en este caso la debe redirigir la documentación a un área dentro de la sede central. En este caso la '
     'documentación se registra como para redirigir. Cuando el área correspondiente recibe la documentación debe registrarla como recibida y aceptada.</li></ul>'),
]
B_PASOS = [
    '<b>EB:</b> selecciona la opción para registrar un bolsín a enviar.',
    '<b>Sistema:</b> busca la CM del usuario logueado.',
    '<b>Sistema:</b> busca las comisiones existentes y solicita que se seleccionen la/s comisiones médicas de destino. <b>(Leer observación 2)</b>',
    '<b>EB:</b> selecciona la o las comisiones médicas de destino.',
    '<b>Sistema:</b> busca y muestra todos los remitos con su documentación, que estén en estado generado cuyo origen sea la CM del usuario logueado y cuyo destino sea '
    'alguna de las comisiones médicas seleccionadas y por lo menos existe un remito. Solicita se seleccione aquellos remitos que desea incluir en el bolsín.',
    '<b>EB: Para cada CM de destino</b> selecciona los remitos que desea incluir en el bolsín.',
    '<b>Sistema:</b> solicita se ingrese el número de precinto con el que se cerrará el bolsín.',
    '<b>EB:</b> ingresa el número de precinto.',
    '<b>Sistema:</b> muestra los datos del bolsín: número de precinto, remitos y documentación asociada para cada CM destino, fecha y usuario logueado. Pide confirmación '
    'para registrar el bolsín.',
    '<b>EB:</b> confirma la registración.',
    '<b>Sistema:</b> genera un número único secuencial correlativo para el bolsín y lo registra con el estado creado y actualiza el estado de los remitos a <i>en bolsín</i> '
    'y actualiza la documentación asociada con el estado en bolsín saliente. <b>Fin del caso de uso.</b>']


def doc_bolsines():
    tabla = lambda filas, cl='': f'<table class="campos24 {cl}">' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in filas) + '</table>'
    h = recuadro24() + consigna24()
    h += '<div class="dom24">Dominio: Bolsines</div><div class="sub24">Glosario:</div>'
    h += '<div class="gris24"><ul>' + ''.join(f'<li>{g}</li>' for g in B_GLOS) + '</ul></div>'
    h += ('<div class="sub24">Descripción del Caso de Estudio</div><p>Un organismo controlador que depende del Estado Nacional, cuya sede central se encuentra en la '
          'Ciudad Autónoma de Buenos Aires (C.A.B.A.), para poder cumplir con sus funciones necesita enviar, a través del servicio de correo y en bolsines, documentación '
          'entre las diferentes comisiones médicas ubicadas en distintos puntos del País. Se ha solicitado el desarrollo de un producto de software que gestione el '
          'registro, envío y seguimiento de dicha documentación en bolsines.</p>'
          '<div class="sub24">Estructura del Organismo Contralor</div><p>El Organismo Contralor se encuentra en C.A.B.A. y tiene más de 80 Comisiones Médicas '
          'Jurisdiccionales (CMJ) distribuidas por todo el país, y una Comisión Médica Central (CMC) que funciona en C.A.B.A.</p>'
          '<p>Las CMJ llevan el nombre de la localidad en la que se encuentra, por ej.: Comisión Médica Mendoza, Comisión Médica Paraná, Comisión Médica Córdoba, '
          'Comisión Médica Villa María, Comisión Médica Rosario.</p>')
    h += ('<div class="sub24 salto">Documentación</div><p>La documentación se envía en bolsines, entre las distintas comisiones médicas (CM’s). Para poder enviar la '
          'documentación física, desde una CM a otra, primero debe poder registrarse en el sistema, los siguientes datos, referidos a la documentación además de un '
          '<b><i>número secuencial y único</i></b> que debe generar el sistema</p>' + tabla(B_DOC))
    h += ('<div class="sub24">Remitos</div><p>En el bolsín junto con la documentación se debe enviar un remito que describe la documentación que se enviará. Cuando desde '
          'una comisión médica se desea enviar documentación a otra comisión médica, el Trabajador de la CM debe generar un remito que contenga el detalle de la '
          'documentación que se envía, la que debe estar previamente registrada en el sistema para que sea incluida en el remito. Se debe generar un remito por cada '
          'Comisión médica destino. Esto es, el trabajador de la CM selecciona documentación para enviar, que tienen destinos diferentes, por ejemplo, CM Tucumán, '
          'CM Rosario, y CM La Plata. El sistema deberá generar 3 (tres) remitos distintos con la documentación correspondiente según el destino.</p>'
          '<div class="sub24">Bolsines</div><p>La documentación junto al remito generado se envía en bolsines los cuales deben registrarse en el sistema, tanto al '
          'enviar como al recibir el mismo. Esto es, el sistema debe permitir registrar envío y recepción de bolsines en cada CMJ y CMC.</p>'
          '<div class="sub24">Registro de bolsines salientes</div><p>El Encargado de Bolsines de cada CM debe armar el bolsín con la documentación que desea enviar y '
          'el o los remitos correspondientes. Si decide modificar el contenido de un bolsín debe quitar documentación por remitos completos, esto es, se quita del '
          'bolsín un remito y toda su documentación asociada. Si el remito es uno solo, puede optar por cancelar dicho remito y generar uno nuevo con solo la '
          'documentación que decide enviar.</p><p>El bolsín saliente se registra en el sistema con los siguientes datos que se muestran en la siguiente tabla, además '
          'de un <b><i>número secuencial y único</i></b> que debe generar el sistema. El bolsín se cierra con un precinto.</p>' + tabla(B_BOLSIN, 'der') +
          '<p>A final de la jornada laboral el Encargado de Bolsines responsable debe separar los bolsines cerrados, debido a que a primera hora del día siguiente pasa '
          'el correo a retirarlos.</p><p>Se puede modificar un bolsín eliminando uno o más de los remitos que contiene. Si el bolsín tenía el precinto colocado y se '
          'lo cambia por otro al reabrir el bolsín, deberá actualizarse el nro. de precinto con el que se cierra el bolsín modificado.</p>'
          '<div class="sub24">Recepción de bolsines</div><p>Cuando el Encargado de Bolsines (EB) de una CM destino recibe del correo los bolsines, debe registrar dicha '
          'recepción. Para ello, buscará cada bolsín por el número de precinto y/o dependencia origen/destino. El EB debe corroborar que el contenido físico del bolsín '
          'recibido sea igual al registrado en el sistema. Pueden presentarse las siguientes situaciones:</p><ul style="list-style:square">'
          '<li>El contenido coincide con el registrado en el sistema.</li><li>El contenido no coincide con el registrado en el sistema.</li>'
          '<li>Se recibe documentación que no corresponde al destino.</li><li>Se recibe documentación para redirigir a otra área: ocurre cuando la CM destino es la '
          'CMC que recibe documentación que debe ser enviada a un área dentro de la sede central.</li></ul>')
    h += ('<div class="sub24">Definición del Producto de Software a construir:</div><div class="sub24" style="margin-top:2pt">Objetivo</div>'
          '<p>Gestión de envío y recepción de bolsines que contienen documentación, entre las distintas comisiones médicas del Organismo Contralor, incluyendo la '
          'administración de la documentación y la gestión de los remitos asociados. Emisión de informes relacionados con bolsines y documentación.</p>'
          '<div class="sub24">Alcances del producto de software</div><ul>' + ''.join(f'<li>{a}</li>' for a in (
              'Administración de documentación.', 'Administración de Comisiones médicas.', 'Gestión de envío y recepción de bolsines.', 'Gestión de remitos de documentación.',
              'Administración de usuarios.', 'Generación de reportes de trazabilidad de bolsines y la documentación contenida en ellos.')) + '</ul>'
          '<div class="sub24">No contempla</div><ul><li>Gestión de convenios con el correo.</li><li>Gestión de extravío de Bolsines.</li></ul>')
    h += ('<div class="sub24 salto">Reglas de Negocio</div><table class="rn24"><tr><th>Regla de negocio</th><th>Descripción</th></tr>'
          + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in B_RN) + '</table>')
    h += '<div class="sub24 salto">Descripción del Caso de Uso</div>' + cu24(
        'Generar bolsín', 19, 'Encargado de Bolsines (EB)', 'Dar de alta un bolsín asociando los remitos y la documentación correspondiente a enviar.', B_PASOS,
        ['No existen remitos en estado generado para las comisiones médicas seleccionadas.', 'El EB no confirma la registración.'],
        ['El EB puede cancelar el caso de uso cuando lo decida, seleccionando la opción para tal fin.',
         'Al mostrar las CM’s de destino se debe excluir la CM del usuario logueado, que es la CM de origen.'])
    return html_papel(h)


def plan_bolsines(d):
    return repartir(d, [
        {'t': 'APELLIDO Y NOMBRE:', 'n': f'así te lo dan · la resolución sigue después de la hoja {len(d)}', 'c': VERDE, 'lado': 'arriba'},
        {'t': 'y a la máquina de estados construida en el', 'm': 'hl', 'n': 'acá no hay máquina: es el texto de la plantilla. Lo que sí: <b>Estado</b> y el historial', 'c': ROJO},
        {'t': 'diagrama de secuencia', 'm': R, 'n': 'la que más pesa: 55', 'c': ROJO},
        {'t': 'Bolsín: bolsa o saco', 'm': V, 'n': 'entidad', 'c': VERDE},
        {'t': 'Precinto: dispositivo', 'm': 'hl', 'n': 'para el CU: nroPrecinto es un atributo del bolsín'},
        {'t': 'número secuencial y único', 'm': R, 'n': 'lo genera el sistema: el gestor busca el último y suma 1'},
        {'t': 'Comisión Asignada', 'm': 'hl', 'n': 'documentación → CM (dónde está)'},
        {'t': 'Enviado por', 'm': 'hl', 'n': 'y → Empleado (enviado por / dirigido a)'},
        {'t': 'Se debe generar un remito por cada', 'm': V, 'n': 'Remito: 1 destino, con su documentación', 'c': VERDE},
        {'t': 'Nro. precinto', 'en': 'Registro de bolsines salientes', 'm': V, 'n': 'atributos de Bolsín', 'c': VERDE},
        {'t': 'Remitos que contiene', 'm': 'hl', 'n': 'Bolsín ◇— Remito (agregación)'},
        {'t': 'qué empleado es el responsable', 'm': R, 'n': '<b>CambioEstado</b> con su Estado y el Empleado responsable', 'c': ROJO},
        {'t': 'cada bolsín en todo momento', 'm': 'hl'},
        {'t': 'bolsín saliente', 'en': 'Agregar Documentación a un', 'm': V, 'n': 'el estado nuevo de la documentación', 'c': VERDE},
        {'t': 'busca la CM del usuario logueado', 'm': 'hl', 'n': 'Sesión → Empleado → ComisionMedica'},
        {'t': 'Leer observación 2', 'm': 'subraya', 'n': 'excluir la CM de origen'},
        {'t': 'que estén en estado generado', 'm': R, 'n': '3 filtros: estado, origen y destino', 'c': ROJO},
        {'t': 'número único secuencial correlativo', 'm': 'hl'},
        {'t': 'lo registra con el estado creado', 'm': V, 'n': 'new Bolsín + su primer CambioEstado (creado)', 'c': VERDE},
        {'t': 'actualiza el estado de los remitos', 'm': 'hl', 'n': 'el remito cambia su estado y el de su documentación', 'c': ROJO},
        {'t': 'No existen remitos en estado generado', 'm': 'subraya', 'n': 'alternativo: no se modela'},
    ])


def clases_bolsines():
    C = {
        'PantallaGenerarBolsin': dict(x=8, y=8, w=190, est='boundary', met=[
            'opcionGenerarBolsin()', 'habilitarVentana()', 'mostrarComisionesDestino()', 'solicitarSeleccionComisiones()', 'tomarSeleccionComisiones()',
            'mostrarRemitos()', 'solicitarSeleccionRemitos()', 'tomarSeleccionRemitos()', 'solicitarNroPrecinto()', 'tomarNroPrecinto()',
            'mostrarDatosBolsin()', 'solicitarConfirmacion()', 'tomarConfirmacion()']),
        'GestorGenerarBolsin': dict(x=250, y=8, w=212, est='control', at=[
            'comisionOrigen', 'empleadoLogueado', 'comisionesDestino', 'comisionesSeleccionadas', 'remitosGenerados', 'remitosSeleccionados', 'nroPrecinto',
            'fechaHoraActual', 'nroBolsin'], met=[
            'opcionGenerarBolsin()', 'buscarComisionUsuarioLogueado()', 'buscarComisionesDestino()', 'tomarSeleccionComisiones()', 'buscarRemitosGenerados()',
            'tomarSeleccionRemitos()', 'tomarNroPrecinto()', 'getFechaHoraActual()', 'tomarConfirmacion()', 'generarNroBolsin()', 'buscarEstados()',
            'registrarBolsin()', 'finCU()']),
        'Sesion': dict(x=520, y=8, w=150, at=['fechaHoraInicio', 'fechaHoraFin'], met=['getEmpleado()']),
        'Empleado': dict(x=800, y=8, w=170, at=['legajo', 'nombre', 'apellido'], met=['getComisionMedica()']),
        'ComisionMedica': dict(x=1060, y=8, w=150, at=['nombre', 'localidad'], met=['getNombre()']),
        'Bolsin': dict(x=520, y=140, w=190, at=['numero', 'fechaHoraGeneracion', 'peso', 'nroPrecinto'], met=['getNumero()', 'new()', 'crearCambioEstado()']),
        'CambioEstado': dict(x=800, y=150, w=170, at=['fechaHoraInicio', 'fechaHoraFin'], met=['new()']),
        'Remito': dict(x=520, y=340, w=190, at=['numero', 'fechaGeneracion'], met=['esGenerado()', 'esDeOrigen()', 'esParaDestino()', 'getDatos()', 'enBolsin()', 'setEstado()']),
        'Estado': dict(x=800, y=270, w=170, at=['ambito', 'nombre'], met=['esAmbitoBolsin()', 'esAmbitoRemito()', 'esAmbitoDocumentacion()', 'esCreado()', 'esGenerado()', 'esEnBolsin()', 'esBolsinSaliente()']),
        'Documentacion': dict(x=520, y=540, w=190, at=['numero', 'fechaPase', 'asunto', 'archivo'], met=['getDatos()', 'setEstado()']),
        'TipoDocumento': dict(x=250, y=580, w=170, at=['nombre'], met=['getNombre()']),
    }
    A_ = [('PantallaGenerarBolsin', 'GestorGenerarBolsin', 'gestor 1', 'nav'),
          ('GestorGenerarBolsin', 'Sesion', '', 'dep'), ('GestorGenerarBolsin', 'Bolsin', '', 'dep'), ('GestorGenerarBolsin', 'Remito', '', 'dep'),
          ('GestorGenerarBolsin', 'Estado', '', 'dep', None, [(492, 302)]),
          ('GestorGenerarBolsin', 'ComisionMedica', '', 'dep', None, [(492, 116), (1030, 116)]),
          ('Sesion', 'Empleado', 'empleado 1', 'nav'), ('Empleado', 'ComisionMedica', 'trabajaEn 1', 'nav'),
          ('Bolsin', 'CambioEstado', 'cambioEstado 1..*', 'comp', (0, -12)), ('CambioEstado', 'Empleado', 'responsable 1', 'nav'), ('CambioEstado', 'Estado', 'estado 1', 'nav'),
          ('Bolsin', 'Remito', 'remito 1..*', 'agr'), ('Remito', 'Estado', 'estado 1', 'nav'),
          ('Remito', 'ComisionMedica', 'origen 1', 'nav', (-30, 0), [(740, 452), (1115, 452), (1115, 110)]),
          ('Remito', 'ComisionMedica', 'destino 1', 'nav', (32, 0), [(740, 472), (1160, 472), (1160, 110)]),
          ('Remito', 'Documentacion', 'documentacion 1..*', 'nav'), ('Documentacion', 'Estado', 'estado 1', 'nav'),
          ('Documentacion', 'TipoDocumento', 'tipo 1', 'nav')]
    return clases(C, A_, 1220, 660)


def clases_concursos():
    C = {
        'PantallaAsignarTribunal': dict(x=8, y=8, w=195, est='boundary', met=[
            'opcionAsignarTribunal()', 'habilitarVentana()', 'mostrarConcursos()', 'solicitarSeleccionConcurso()', 'tomarSeleccionConcurso()',
            'mostrarDetallesConcurso()', 'mostrarDocentesCandidatos()', 'solicitarSeleccionJurados()', 'tomarSeleccionJurados()',
            'solicitarConfirmacion()', 'tomarConfirmacion()']),
        'GestorAsignarTribunal': dict(x=255, y=8, w=212, est='control', at=[
            'concursosSinTribunal', 'concursoSeleccionado', 'categoriaConcursada', 'docentesCandidatos', 'titularesSeleccionados',
            'suplentesSeleccionados', 'fechaActual'], met=[
            'opcionAsignarTribunal()', 'buscarConcursosSinTribunal()', 'tomarSeleccionConcurso()', 'buscarDetallesConcurso()',
            'buscarDocentesCandidatos()', 'tomarSeleccionJurados()', 'validarReglaProcedencia()', 'tomarConfirmacion()', 'getFechaActual()',
            'registrarTribunal()', 'finCU()']),
        'Concurso': dict(x=525, y=8, w=200, at=['fechaConcurso', 'fechaAperturaInscripcion', 'fechaCierreInscripcion'], met=[
            'tieneTribunal()', 'getDatosCatedra()', 'getFechaConcurso()', 'getCargosAConcursar()', 'getCategoriaMasAlta()', 'getFacultad()', 'crearTribunal()']),
        'Catedra': dict(x=785, y=8, w=150, at=['nombre'], met=['getNombre()', 'getDatosCarrera()', 'getFacultad()']),
        'Carrera': dict(x=1000, y=8, w=160, at=['nombre'], met=['getNombre()', 'getNombreFacultad()', 'getFacultad()']),
        'CargoAConcursar': dict(x=785, y=160, w=150, at=['cantidad'], met=['getCantidad()', 'getCategoria()']),
        'Categoria': dict(x=785, y=290, w=150, at=['nombre', 'jerarquia'], met=['getNombre()', 'getJerarquia()', 'esSuperiorA()']),
        'Tribunal': dict(x=525, y=215, w=200, at=['fechaCreacion'], met=['new()']),
        'MiembroTribunal': dict(x=525, y=315, w=200, at=['esTitular', 'orden'], met=['new()']),
        'Docente': dict(x=525, y=440, w=200, at=['apellido', 'nombre', 'esEvaluador'], met=[
            'esEvaluador()', 'puedeSerJurado()', 'getApellido()', 'getNombre()', 'getCargoMasAlto()', 'esDeFacultad()', 'esDeUniversidad()']),
        'Cargo': dict(x=785, y=520, w=150, at=['fechaDesde', 'esPorConcurso'], met=['esRegular()', 'esSuperiorA()', 'getNombreCategoria()']),
        'Facultad': dict(x=1000, y=380, w=160, at=['nombre'], met=['getNombre()', 'getUniversidad()']),
        'Universidad': dict(x=1000, y=520, w=160, at=['nombre'], met=[]),
    }
    A_ = [('PantallaAsignarTribunal', 'GestorAsignarTribunal', 'gestor 1', 'nav'),
          ('GestorAsignarTribunal', 'Concurso', '', 'dep'), ('GestorAsignarTribunal', 'Docente', '', 'dep', None, [(492, 420)]),
          ('Concurso', 'Catedra', 'catedra 1', 'nav'), ('Catedra', 'Carrera', 'carrera 1', 'nav'), ('Carrera', 'Facultad', 'facultad 1', 'nav'),
          ('Facultad', 'Universidad', 'universidad 1', 'nav'),
          ('Concurso', 'CargoAConcursar', 'cargo 1..*', 'comp'), ('CargoAConcursar', 'Categoria', 'categoria 1', 'nav'),
          ('Concurso', 'Tribunal', 'tribunal 0..1', 'comp'), ('Tribunal', 'MiembroTribunal', 'miembro 6', 'comp'), ('MiembroTribunal', 'Docente', 'jurado 1', 'nav'),
          ('Docente', 'Cargo', 'cargo 1..*', 'nav'), ('Cargo', 'Categoria', 'categoria 1', 'nav'), ('Docente', 'Facultad', 'facultadOrigen 1', 'nav')]
    return clases(C, A_, 1175, 625)


def secuencia_bolsines():
    P = [('eb', 'EB', 'actor'), ('pan', ':PantallaGenerarBolsin', 'boundary'), ('ges', ':GestorGenerarBolsin', 'control'), ('ses', ':Sesion', 'entity'),
         ('emp', ':Empleado', 'entity'), ('cm', ':ComisionMedica', 'entity'), ('rem', ':Remito', 'entity'), ('est', ':Estado', 'entity'),
         ('doc', ':Documentacion', 'entity'), ('td', ':TipoDocumento', 'entity'), ('bol', ':Bolsin', 'entity'), ('nb', 'nuevo:Bolsin', 'entity'),
         ('nce', 'nuevo:CambioEstado', 'entity')]
    M = [('m', 'eb', 'pan', 'opcionGenerarBolsin()'), ('m', 'pan', 'pan', 'habilitarVentana()'), ('m', 'pan', 'ges', 'opcionGenerarBolsin()'),
         ('m', 'ges', 'ges', 'buscarComisionUsuarioLogueado()'), ('m', 'ges', 'ses', 'getEmpleado()'), ('m', 'ges', 'emp', 'getComisionMedica()'),
         ('m', 'ges', 'ges', 'buscarComisionesDestino()'),
         ('loop', 'por cada comisión médica, salvo la del usuario logueado (obs. 2)', 'ges', 'cm'), ('m', 'ges', 'cm', 'getNombre()'), ('fin',),
         ('m', 'ges', 'pan', 'mostrarComisionesDestino()'), ('m', 'ges', 'pan', 'solicitarSeleccionComisiones()'),
         ('m', 'eb', 'pan', 'tomarSeleccionComisiones()'), ('m', 'pan', 'ges', 'tomarSeleccionComisiones()'),
         ('m', 'ges', 'ges', 'buscarRemitosGenerados()'),
         ('loop', 'por cada remito', 'ges', 'td'), ('m', 'ges', 'rem', 'esGenerado()'), ('m', 'rem', 'est', 'esGenerado()'),
         ('opt', 'está generado', 'ges', 'td'), ('m', 'ges', 'rem', 'esDeOrigen(comisionOrigen)'), ('m', 'ges', 'rem', 'esParaDestino(comisionesSeleccionadas)'),
         ('opt', 'es de la CM de origen y va a una CM seleccionada', 'ges', 'td'), ('m', 'ges', 'rem', 'getDatos()'), ('m', 'rem', 'cm', 'getNombre()'),
         ('loop', 'por cada documentación del remito', 'rem', 'td'), ('m', 'rem', 'doc', 'getDatos()'), ('m', 'doc', 'td', 'getNombre()'), ('fin',),
         ('fin',), ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarRemitos()'), ('m', 'ges', 'pan', 'solicitarSeleccionRemitos()'),
         ('m', 'eb', 'pan', 'tomarSeleccionRemitos()'), ('m', 'pan', 'ges', 'tomarSeleccionRemitos()'),
         ('m', 'ges', 'pan', 'solicitarNroPrecinto()'), ('m', 'eb', 'pan', 'tomarNroPrecinto()'), ('m', 'pan', 'ges', 'tomarNroPrecinto()'),
         ('m', 'ges', 'ges', 'getFechaHoraActual()'), ('m', 'ges', 'pan', 'mostrarDatosBolsin()'), ('m', 'ges', 'pan', 'solicitarConfirmacion()'),
         ('m', 'eb', 'pan', 'tomarConfirmacion()'), ('m', 'pan', 'ges', 'tomarConfirmacion()'),
         ('m', 'ges', 'ges', 'generarNroBolsin()'), ('loop', 'por cada bolsín (el número es el último + 1)', 'ges', 'bol'), ('m', 'ges', 'bol', 'getNumero()'), ('fin',),
         ('m', 'ges', 'ges', 'buscarEstados()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoBolsin()'), ('m', 'ges', 'est', 'esCreado()'),
         ('m', 'ges', 'est', 'esAmbitoRemito()'), ('m', 'ges', 'est', 'esEnBolsin()'), ('m', 'ges', 'est', 'esAmbitoDocumentacion()'),
         ('m', 'ges', 'est', 'esBolsinSaliente()'), ('fin',),
         ('m', 'ges', 'ges', 'registrarBolsin()'),
         ('m', 'ges', 'nb', 'new(nroBolsin, fechaHoraActual, nroPrecinto, remitosSeleccionados, creado, empleadoLogueado)'),
         ('m', 'nb', 'nb', 'crearCambioEstado()'), ('m', 'nb', 'nce', 'new(fechaHora, creado, responsable)'),
         ('loop', 'por cada remito seleccionado', 'ges', 'td'), ('m', 'ges', 'rem', 'enBolsin(enBolsin, bolsinSaliente)'), ('m', 'rem', 'rem', 'setEstado(enBolsin)'),
         ('loop', 'por cada documentación del remito', 'rem', 'td'), ('m', 'rem', 'doc', 'setEstado(bolsinSaliente)'), ('fin',), ('fin',),
         ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=104, por_hoja=None)


def secuencia_concursos():
    P = [('rc', 'RC', 'actor'), ('pan', ':PantallaAsignarTribunal', 'boundary'), ('ges', ':GestorAsignarTribunal', 'control'), ('con', ':Concurso', 'entity'),
         ('cat', ':Catedra', 'entity'), ('car', ':Carrera', 'entity'), ('fac', ':Facultad', 'entity'), ('cac', ':CargoAConcursar', 'entity'),
         ('ctg', ':Categoria', 'entity'), ('doc', ':Docente', 'entity'), ('cgo', ':Cargo', 'entity'), ('tri', 'nuevo:Tribunal', 'entity'),
         ('mie', 'nuevo:MiembroTribunal', 'entity')]
    M = [('m', 'rc', 'pan', 'opcionAsignarTribunal()'), ('m', 'pan', 'pan', 'habilitarVentana()'), ('m', 'pan', 'ges', 'opcionAsignarTribunal()'),
         ('m', 'ges', 'ges', 'buscarConcursosSinTribunal()'),
         ('loop', 'por cada concurso', 'ges', 'fac'), ('m', 'ges', 'con', 'tieneTribunal()'),
         ('opt', 'no tiene tribunal', 'ges', 'fac'), ('m', 'ges', 'con', 'getDatosCatedra()'), ('m', 'con', 'cat', 'getNombre()'), ('m', 'con', 'cat', 'getDatosCarrera()'),
         ('m', 'cat', 'car', 'getNombre()'), ('m', 'cat', 'car', 'getNombreFacultad()'), ('m', 'car', 'fac', 'getNombre()'), ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarConcursos()'), ('m', 'ges', 'pan', 'solicitarSeleccionConcurso()'),
         ('m', 'rc', 'pan', 'tomarSeleccionConcurso()'), ('m', 'pan', 'ges', 'tomarSeleccionConcurso()'),
         ('m', 'ges', 'ges', 'buscarDetallesConcurso()'), ('m', 'ges', 'con', 'getFechaConcurso()'), ('m', 'ges', 'con', 'getCargosAConcursar()'),
         ('loop', 'por cada cargo a concursar', 'con', 'ctg'), ('m', 'con', 'cac', 'getCantidad()'), ('m', 'con', 'cac', 'getCategoria()'),
         ('m', 'cac', 'ctg', 'getNombre()'), ('fin',),
         ('m', 'ges', 'pan', 'mostrarDetallesConcurso()'),
         ('m', 'ges', 'ges', 'buscarDocentesCandidatos()'), ('m', 'ges', 'con', 'getCategoriaMasAlta()'),
         ('loop', 'por cada cargo a concursar: la de mayor jerarquía', 'con', 'ctg'), ('m', 'con', 'cac', 'getCategoria()'), ('m', 'cac', 'ctg', 'getJerarquia()'), ('fin',),
         ('loop', 'por cada docente', 'ges', 'cgo'), ('m', 'ges', 'doc', 'esEvaluador()'),
         ('opt', 'está en el banco de evaluadores', 'ges', 'cgo'), ('m', 'ges', 'doc', 'puedeSerJurado(categoriaConcursada)'),
         ('loop', 'por cada cargo del docente (obs. 1)', 'ctg', 'cgo'), ('m', 'doc', 'cgo', 'esRegular()'), ('m', 'doc', 'cgo', 'esSuperiorA(categoriaConcursada)'),
         ('m', 'cgo', 'ctg', 'esSuperiorA(categoriaConcursada)'), ('fin',),
         ('opt', 'puede ser jurado', 'ges', 'cgo'), ('m', 'ges', 'doc', 'getApellido()'), ('m', 'ges', 'doc', 'getNombre()'), ('m', 'ges', 'doc', 'getCargoMasAlto()'),
         ('m', 'doc', 'cgo', 'getNombreCategoria()'), ('m', 'cgo', 'ctg', 'getNombre()'), ('fin',), ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarDocentesCandidatos()'), ('m', 'ges', 'pan', 'solicitarSeleccionJurados()'),
         ('m', 'rc', 'pan', 'tomarSeleccionJurados()'), ('m', 'pan', 'ges', 'tomarSeleccionJurados()'),
         ('m', 'ges', 'ges', 'validarReglaProcedencia()'), ('m', 'ges', 'con', 'getFacultad()'), ('m', 'con', 'cat', 'getFacultad()'), ('m', 'cat', 'car', 'getFacultad()'),
         ('m', 'ges', 'fac', 'getUniversidad()'),
         ('loop', 'por cada jurado seleccionado (titulares y suplentes)', 'ges', 'cgo'), ('m', 'ges', 'doc', 'esDeFacultad(facultadConcurso)'),
         ('m', 'ges', 'doc', 'esDeUniversidad(universidadConcurso)'), ('m', 'doc', 'fac', 'getUniversidad()'), ('fin',),
         ('nota', 'ges', 'cuenta, en titulares y en suplentes: de la facultad ≤ 1 y de la universidad ≤ 2 (para auxiliares, al menos 1 externo)'),
         ('m', 'ges', 'pan', 'solicitarConfirmacion()'), ('m', 'rc', 'pan', 'tomarConfirmacion()'), ('m', 'pan', 'ges', 'tomarConfirmacion()'),
         ('m', 'ges', 'ges', 'getFechaActual()'), ('m', 'ges', 'ges', 'registrarTribunal()'),
         ('m', 'ges', 'con', 'crearTribunal(fechaActual, titulares, suplentes)'), ('m', 'con', 'tri', 'new(fechaActual, titulares, suplentes)'),
         ('loop', 'por cada jurado (3 titulares y 3 suplentes, en orden)', 'tri', 'mie'), ('m', 'tri', 'mie', 'new(esTitular, orden, docente)'), ('fin',),
         ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=104, por_hoja=None)


# ═════════════════════════ 03/12/2024 · Concursos y control de gestión docente ═════════════════════════
K_PASOS = [
    '<b>RC:</b> selecciona opción <b>“Asignar Tribunal Docente a Concurso”</b>',
    '<b>Sistema:</b> busca y muestra las convocatorias a concurso que <u>no</u> tienen tribunal asignado. Muestra: Asignatura (Cátedra), Carrera y Facultad.',
    '<b>RC:</b> selecciona el Concurso al que desea asignarle tribunal.',
    '<b>Sistema</b> muestra todos los detalles del concurso seleccionado (fecha del concurso, tipo de cargo y cantidad de cargos por cada categoría que se concursan)',
    '<b>Sistema:</b> busca en función de la categoría docente del concurso seleccionado, los docentes que pueden formar parte del jurado y los muestra (Apellido, '
    'Nombre, cargo concursado más alto obtenido), solicitando se seleccionen 3 docentes para actuar como jurados titulares y 3 para actuar como jurados suplentes. '
    '<b>(Ver observación 1)</b>',
    '<b>RC:</b> Selecciona los 6 docentes que propone como jurados para el concurso.',
    '<b>Sistema:</b> Valida la selección de docentes candidatos controlando que se cumpla la regla de procedencia facultad/universidad de origen <b>(ver observación 2)</b> '
    'y la regla se cumple.',
    '<b>Sistema:</b> solicita confirmación para registrar asignación de tribunal.',
    '<b>RC:</b> confirma la asignación',
    '<b>Sistema:</b> registra la asignación del tribunal (apellido y nombre de los 3 jurados titulares y los 3 jurados suplentes y orden) para el concurso '
    'seleccionado, registrando para ese concurso la fecha de creación del Tribunal. Fin del caso de uso.']
K_ALT = ['No hay concurso sin tribunal asignado.', 'No hay Jurados que cumplan el criterio de asignación para el concurso seleccionado.',
         'No se cumple la regla de procedencia de facultad/universidad de origen.', 'El RC cancela el caso de uso.', 'El RC no confirma la registración de asignación.']
K_OBS = ['<b>La búsqueda de docentes</b> que pueden integrar el tribunal, depende de la categoría docente que se va a concursar, puesto que los docentes deben ser '
         'regulares (es decir tener su cargo por concurso) y ese cargo ser superior al de la categoría docente que se concursa. Por lo tanto, para concurso de '
         'auxiliares docentes (Jefe de Trabajos Prácticos y/o Ayudantes de 1era.) los miembros del jurado pueden ser Adjuntos, Asociados y/o Titulares. Para un cargo '
         'de Adjunto, los jurados pueden ser Asociados y/o Titulares y para Asociados y/o Titulares, los jurados puede ser Titulares únicamente.',
         '<b>Regla de procedencia:</b> tanto para los 3 docentes titulares como para los 3 suplentes, de concursos docentes, se debe cumplir que no haya más 1 docente '
         'de la facultad en donde se concursa, y que no haya más de 2 docentes de la universidad a la que pertenece la facultad para la que se concursa. Para los 3 '
         'docentes titulares como para los 3 suplentes, de concursos de auxiliares docentes, se debe cumplir que haya al menos 1 docente externo a la facultad para la '
         'que se concursa el cargo.',
         '<b>Cancelación:</b> el RC puede cancelar el caso de uso en cualquier momento, antes de confirmada la selección de docentes.']


def doc_concursos():
    h = recuadro24() + consigna24()
    h += ('<div class="dom24b">DOMINIO: Concursos y Control de Gestión Docente de Universidad Nacional</div>'
          '<p>Una universidad pública de nuestro país se organiza en facultades en las que se imparten numerosas carreras universitarias de grado (por ejemplo: '
          'Licenciatura en Enfermería).<br>Las carreras organizan el desarrollo de sus contenidos en diferentes cátedras, conformadas por docentes de diferentes '
          'categorías, de acuerdo a la siguiente jerarquía: profesor titular, profesores asociados, profesores adjuntos, jefes de trabajos prácticos y auxiliares de '
          'primera. Para cada cátedra pueden existir diferentes comisiones, como la comisión A, la comisión B, etc. Cada comisión corresponde a un curso a donde un '
          'grupo de docentes de la cátedra dictarán los contenidos correspondientes. Cada docente para trabajar en una comisión se le asigna un cargo que corresponde a '
          'la categoría que el docente desempeña en esa cátedra y comisión. Por ejemplo: el docente Ramiro Juarez tiene un cargo de categoría <i>Profesor Adjunto</i> '
          'para la cátedra de Biología en la comisión A, y tiene cargo correspondiente a la categoría <i>Profesor Titular</i> para la cátedra de Anatomía en la comisión B.</p>'
          '<p>Los docentes acceden a sus cargos en las cátedras de dos maneras:</p><ul><li>Por concurso docente, en cuyo caso a los docentes se los denomina '
          '“profesores regulares”.</li><li>Por designación transitoria, hasta tanto pueda realizarse el concurso, en cuyo caso se los denomina “profesores interinos”.</li></ul>'
          '<p>Un concurso docente es el mecanismo por el cual los docentes aspirantes se someten a un proceso de evaluación a fin de determinar un orden de mérito que '
          'establecerá quienes acceden a un cargo con determinada categoría.<br>La designación de docentes interinos se realiza por resolución de cada Facultad y por '
          'un plazo determinado.<br>La universidad realiza el control de gestión a los docentes regulares e interinos según los procedimientos establecidos en el '
          'Proceso de Control de Gestión Docente, definido en el año 2012 por esa Universidad.<br>El control de gestión a los docentes se efectúa de la siguiente manera:</p>'
          '<ul class="guion"><li>Los docentes que accedieron a sus cargos por concurso, son convocados para su primer control de gestión una vez vencido el plazo de '
          'validez de su cargo por concurso (plazo que se define según la categoría docente). A partir de ese momento el proceso de control se repite cada tres años. '
          'Por ejemplo:<ul><li>para la categoría <i>Profesor Adjunto</i> el control de gestión se realiza cada 5 años, mientras qué,</li><li>para la categoría '
          '<i>Jefe de Trabajos Prácticos</i> el control de gestión es cada 3 años.</li></ul></li><li>Los docentes interinos son convocados para control de gestión cada '
          'tres años a partir de su designación.</li></ul>'
          '<p>Para dar soporte a los procesos de Concursos y Control de Gestión Docente, la universidad requiere el desarrollo de una herramienta informática que será '
          'denominada SiCCGeD (Sistema de Concursos y Control de Gestión Docente).<br>El sistema deberá facilitar la gestión de concursos y control de gestión docente, '
          'permitiendo además administrar los usuarios en función de los perfiles asignados y sus permisos asociados.<br>El SICCGeD deberá dar soporte a:</p>'
          '<div class="subb24">DOCENTES</div><p>Los datos básicos de los docentes en su relación laboral con la universidad están gestionados con un sistema externo '
          'llamado SIU MAPUCHE, que se encarga de la gestión de Recursos Humanos de la universidad. De este sistema se deben obtener los datos personales del docente y '
          'los datos relativos a los cargos que tiene, mediante una interfaz con el sistema SICCGeD, que permita el intercambio de los datos personales, a los cuales '
          'SICCGeD deberá incorporar la información relativa a la cátedra y comisión en la que el docente desempeña cada cargo.</p>'
          '<div class="subb24">CONCURSOS</div><p>En relación a los concursos docentes, SiCCGeD deberá permitir:</p>'
          '<p><b>Realizar convocatorias a concursos:</b> Las diferentes facultades organizan las convocatorias a los concursos docentes para cubrir cargos para '
          'determinadas categorías.<br>Estas convocatorias responden a la necesidad de cubrir los cargos disponibles en cada cátedra, a medida que se producen vacantes '
          'por jubilaciones o renuncias de docentes regulares.<br>Los concursos pueden realizarse para dos tipos de cargos, que son: <b>auxiliares docentes</b> (Jefe de '
          'Trabajos Prácticos, Ayudante de 1era.) o <b>docentes</b> (Titular, Asociado, Adjunto) y en un mismo concurso se puede concursar uno o más cargos siempre que '
          'sean del mismo tipo. Si en un concurso se concursa más de un cargo, el tribunal se definirá de acuerdo a la categoría más alta que se esté concursando.<br>'
          'Un tribunal de concurso constituido por tres docentes titulares y tres docentes suplentes. Estos docentes se seleccionan de un banco de evaluadores que el '
          'sistema tendrá, el cual debe mantenerse actualizado con los docentes que pueden formar parte de un concurso como jurado o ser parte de un comité evaluador.<br>'
          'La búsqueda de docentes que pueden ser elegibles para el tribunal, depende del tipo de cargo que se va a concursar, puesto que los docentes para poder estar '
          'en el banco de evaluadores, deben ser regulares (es decir tener su cargo por concurso) y ese cargo ser superior al de la categoría docente que se concursa, '
          'por lo tanto, para concurso de auxiliares docentes (Jefe de Trabajos Prácticos y/o Ayudantes de 1era.) los miembros del jurado pueden ser Adjuntos, '
          'Asociados y/o Titulares. Para un cargo de Adjunto, los jurados pueden ser Asociados y/o Titulares y para Asociados y/o Titulares, los jurados deben ser '
          'Titulares únicamente.<br>También debe validarse que en la confirmación del tribunal se cumpla una regla de procedencia de los miembros del jurado, tanto para '
          'los 3 docentes titulares como para los 3 suplentes de concursos docentes, se debe cumplir: que no haya más 1 docente de la facultad donde se concursa y que '
          'no haya más de 2 docentes de la universidad a la que pertenece la facultad para la que se concursa.<br>Para los 3 docentes titulares como para los 3 '
          'suplentes de concursos de auxiliares docentes, se debe cumplir que haya al menos 1 docente externo a la facultad para la que se concursa el cargo.<br>'
          'Deben definirse, además, las fechas de apertura y cierre de inscripción de los docentes aspirantes al concurso, y la fecha de ejecución de dicho concurso.</p>'
          '<p><b>Registrar inscripciones a concursos:</b> Los docentes aspirantes deberán inscribirse mediante la opción correspondiente en el sistema. El docente '
          'seleccionará el concurso específico al que desea inscribirse, verificará los datos que el sistema le muestra (datos obtenidos del sistema SIU Mapuche), y '
          'selecciona un turno para la entrega de las certificaciones de los antecedentes que cita en su CV (Currículum Vitae<sup>1</sup>).<br>El docente aspirante '
          'deberá completar su CV en otro sistema externo denominado CVAR, sistema que utilizan todos los organismos oficiales para que el personal cargue su CV, que '
          'contiene los CV de los docentes y científicos del país.<br>Una vez que el docente asiste a su turno para presentar la documentación respaldatoria de todos '
          'los antecedentes declarados en CVAR, el Responsable de Análisis de CV actualiza el CV del docente en SICCGeD. Para esto el sistema SICCGeD podrá obtener los '
          'datos que el Sistema CVAR proveerá. En caso que la documentación esté completa, se da por finalizada la inscripción del aspirante; caso contrario se '
          'determina un nuevo turno.</p>'
          '<p><b>Realizar notificaciones a tribunales y aspirantes:</b> previo a la realización del concurso, en un plazo determinado, el sistema emitirá mensajes de '
          'correo electrónico notificando a los miembros de tribunal y aspirantes la fecha, hora y lugar de realización del concurso. Deberá además emitir una '
          'notificación en papel, en un formato definido para notificaciones legales, que luego se envía por correo postal.</p>'
          '<p><b>Registro de resultados de concursos:</b> Una vez realizado el concurso, deben registrarse los resultados del mismo, definiendo el orden de mérito '
          'resultante de la evaluación de cada docente en cada ítem propuesto. A modo de ejemplo, los ítems pueden ser:<br><i>Vinculado al CV del aspirante:</i></p>'
          '<ul><li>Antecedentes académicos: cargos que ha tenido el docente aspirante.</li><li>Antecedentes científicos: Participación en trabajos de investigación.</li>'
          '<li>Antecedentes profesionales: Experiencia laboral en el ámbito público y empresarial, excluyendo antecedentes académicos y científicos.</li></ul>'
          '<p>Otro ítem factible de evaluar es la realización de una clase pública que el docente aspirante deberá exponer a miembros del tribunal.</p>'
          '<div class="subb24">CONTROL DE GESTIÓN DOCENTE</div><p>En relación a la evaluación docente, SiCCGeD deberá permitir:<br><b>Planificación del control de '
          'Gestión a docentes:</b> El sistema deberá permitir a cada Responsable de Control de Gestión planificar anualmente una serie de controles de gestión a docentes. '
          'En cada una de ellas se incluye:</p><ul class="guion"><li>a los docentes interinos que cumplen 3 años de su ingreso o de su último control de gestión, o</li>'
          '<li>los docentes concursados a los que se les vence su concurso o cumplen 3 años de su último control de gestión.</li></ul>'
          '<p>Esta planificación incluye para cada control de gestión la conformación de los comités evaluadores, compuestos por 5 docentes titulares, y 5 docentes suplentes.</p>'
          '<p><b>Convocatoria a Control de Gestión:</b> Una vez planificados los controles de gestión, se debe notificar a través de un e-mail a los docentes las fechas '
          'previstas para su control de gestión, y a los titulares de cátedra de los docentes a evaluar.<br>El docente deberá registrar o actualizar todos sus '
          'antecedentes en el sistema CVAR mencionado anteriormente, a los fines de mantener actualizado su CV.</p>'
          '<p><b>Realización del Control de Gestión:</b> Los miembros del comité evaluador se reúnen en las fechas previstas a evaluar la documentación de cada docente. '
          'Esta documentación incluye:</p><ul class="guion"><li>Antecedentes académicos y científicos: obtenidos a través del web service provisto por CVAR.</li>'
          '<li>Encuestas realizadas a los alumnos: realizadas en el sistema SIU KOLLA, sistema externo del cual se extraen a través de una interfaz, los resultados de '
          'las evaluaciones realizadas por los alumnos correspondientes a los tres años incluidos en el control de gestión.</li><li>Evaluación realizada por el titular '
          'de la catedra, en el sistema, a través de la opción destinada a tal fin.</li></ul>'
          '<p>Además, el docente debe presentarse a una entrevista en relación a contenidos de la asignatura y aspectos didácticos y pedagógicos.</p>'
          '<p><b>Registro de resultados de control de gestión:</b> Una vez realizado el control de gestión, deberán registrarse los resultados correspondientes. Este '
          'registro incluye las apreciaciones sobre cada uno de los aspectos mencionados anteriormente (antecedentes, encuesta, evaluación del titular y entrevista).<br>'
          'Una vez registrados los controles de gestión de docentes, se deberá emitir una notificación de los resultados, por e-mail, a cada docente.</p>'
          '<div class="subb24">REPORTES</div><p>El sistema deberá permitir la emisión de los siguientes reportes (entre los más importantes):</p><ul class="guion">'
          + ''.join(f'<li>{r}</li>' for r in ('Listado de inscriptos en un concurso', 'Listado de docentes incluidos en convocatoria de control de gestión',
                                              'Listado de docentes con control de gestión realizado en una catedra',
                                              'Reporte general de docentes con control de gestión realizado', 'Listado de docentes concursados')) + '</ul>'
          '<p style="font-size:8.6pt;margin-top:10pt;border-top:.5pt solid #000;width:40%;padding-top:2pt"><sup>1</sup> <b>Curriculum Vitae:</b> Documento que resume '
          'datos personales y laborales de una persona. Utilizado en el ámbito educativo, público y empresarial para describir las experiencias y habilidades de una persona.</p>')
    h += '<div class="salto"></div>' + cu24('Asignar Tribunal Docente a un Concurso', 7, 'Responsable de Concurso (RC)',
                                           'Registrar la asignación de los miembros de tribunal (titulares y suplentes) a un concurso, según determinadas pautas.',
                                           K_PASOS, K_ALT, K_OBS, obs_tit=True)
    h += ('<p class="nota24">NOTA: la lógica del caso de uso para la asignación de docentes como miembros de tribunal de concurso se ha simplificado a los fines '
          'académicos del ejercicio.</p>')
    return html_papel(h)


def plan_concursos(d):
    return repartir(d, [
        {'t': 'APELLIDO Y NOMBRE:', 'n': f'así te lo dan · la resolución sigue después de la hoja {len(d)}', 'c': VERDE, 'lado': 'arriba'},
        {'t': 'y a la máquina de estados construida en el', 'm': 'hl', 'n': 'no hay máquina: texto de la plantilla (igual que el 26/11)', 'c': ROJO},
        {'t': 'diagrama de secuencia', 'm': R, 'n': 'la que más pesa: 55', 'c': ROJO},
        {'t': 'de acuerdo a la siguiente jerarquía', 'm': 'hl', 'n': 'Categoria con jerarquía → «superior a»', 'c': ROJO},
        {'t': 'se le asigna un cargo', 'm': V, 'n': 'Docente → Cargo (*) → Categoria', 'c': VERDE},
        {'t': '“profesores regulares”', 'm': 'hl', 'n': 'regular = cargo por concurso'},
        {'t': 'llamado SIU MAPUCHE', 'm': 'subraya', 'n': 'externo: no se modela'},
        {'t': 'categoría más alta que se esté concursando', 'm': R, 'n': 'Concurso.getCategoriaMasAlta()', 'c': ROJO},
        {'t': 'tres docentes titulares y tres docentes suplentes', 'm': V, 'n': 'Tribunal ◆— 6 MiembroTribunal (titular, orden)', 'c': VERDE},
        {'t': 'banco de evaluadores que el', 'm': 'hl', 'n': 'Docente.esEvaluador'},
        {'t': 'deben ser regulares', 'm': 'hl', 'n': 'puedeSerJurado(): lo sabe el docente (Experto)', 'c': ROJO},
        {'t': 'regla de procedencia de los miembros', 'm': R, 'n': 'facultad del concurso y facultad de origen de cada jurado'},
        {'t': 'no tienen tribunal asignado', 'en': 'Flujo Básico', 'm': 'hl', 'n': 'Concurso.tieneTribunal()'},
        {'t': 'Asignatura (Cátedra), Carrera y Facultad', 'm': V, 'n': 'Concurso → Cátedra → Carrera → Facultad', 'c': VERDE},
        {'t': 'cargo concursado más alto obtenido', 'm': 'hl'},
        {'t': 'regla de procedencia facultad/universidad', 'en': 'Flujo Básico', 'm': R, 'n': 'el gestor cuenta'},
        {'t': 'la fecha de creación del Tribunal', 'm': V, 'n': 'Creador: el Concurso', 'c': VERDE},
        {'t': 'se ha simplificado a los fines', 'm': 'subraya', 'n': 'no compliquen más de lo que piden'},
    ])


# ───────────────────────── resoluciones ─────────────────────────
def _res(titulo, como, antes, grasp, clases_svg, sec_svg, nota_clases, nota_sec):
    h = (f'<div class="cab"><small>Diseño de Sistemas de Información · Final</small><h1>{titulo}</h1>'
         '<p>Hasta acá, el examen como te lo dan. Desde acá, una resolución propia: la vista de análisis y la secuencia</p></div>')
    h += (f'<div class="enun"><b class="t">Cómo fue</b>{como}<table><tr><th>Consigna</th><th>Puntaje</th></tr>'
          '<tr><td style="text-align:left">1. Construya la <b>vista de análisis</b> que incluye las clases necesarias para dar soporte al escenario descripto.</td><td>45</td></tr>'
          '<tr><td style="text-align:left">2. Complete el modelado del escenario descripto en el caso de uso con un <b>diagrama de secuencia</b>, aplicando los patrones GRASP de análisis.</td><td>55</td></tr></table></div>')
    h += '<h2>Resolución</h2><h3>Antes de dibujar</h3><ul>' + ''.join(f'<li>{a}</li>' for a in antes) + '</ul>'
    h += f'<div class="porque"><b>GRASP aplicados.</b> {grasp}</div>'
    h += P1.hoja_larga('1 · Vista de análisis (estructura)', clases_svg, nota_clases, ancho=330)
    h += P1.hoja_larga('2 · Diagrama de secuencia del escenario', sec_svg, nota_sec, ancho=400)
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{A.CSS + P1.CSS_EXTRA}</style></head><body>{h}</body></html>'


def res_bolsines():
    return _res('Final 26/11/2024 · Bolsines (CU 19 Generar bolsín): resolución',
                '<p>Un ejercicio práctico de <b>100 puntos</b>: el práctico del 1º parcial, sin máquina de estados. La descripción del caso (el dominio) se había '
                'publicado unos días antes; en el examen se agregaron las reglas de negocio y el caso de uso 19 «Generar bolsín».</p>',
                ['La consigna 1 dice «y a la máquina de estados construida en el punto 1», pero no hay punto 1 de máquina: es el texto de la plantilla. Igual, la vista '
                 'incluye <b>Estado</b>: el caso de uso registra el bolsín «con el estado creado» y cambia el estado de los remitos y de la documentación.',
                 'La regla <b>Trazabilidad del bolsín</b> pide saber en qué estado está cada bolsín <i>en todo momento</i> y <b>qué empleado</b> hizo cada cambio: el bolsín '
                 'guarda su historial con <b>CambioEstado</b> (fechas, estado y empleado responsable). Para remitos y documentación no se pide historial: alcanza con su estado actual.',
                 'Los nombres de los estados son los del caso de uso: remitos <i>generado</i> → <i>en bolsín</i>; documentación → <i>bolsín saliente</i>; bolsín <i>creado</i>. '
                 'Las reglas usan otros nombres para otros momentos (creado, en remito, enviado): no entran en este escenario.',
                 'El remito tiene <b>origen y destino</b> (el paso 5 filtra por los dos): dos asociaciones con ComisionMedica.',
                 'La CM del usuario logueado sale de la <b>Sesión</b> (Sesion → Empleado → ComisionMedica) y se excluye al mostrar los destinos (observación 2).',
                 'El número del bolsín es «secuencial correlativo»: el gestor busca el último y le suma 1 (<i>generarNroBolsin()</i>).'],
                '<b>Controlador:</b> GestorGenerarBolsin. <b>Experto:</b> el remito sabe si está generado, su origen, su destino y su documentación; la documentación '
                'conoce su tipo; el Estado sabe qué estado es. <b>Creador:</b> el gestor crea el Bolsín (tiene los datos para inicializarlo) y el Bolsín crea su primer '
                'CambioEstado (lo contiene). <b>Bajo acoplamiento:</b> el gestor no cambia el estado de la documentación: se lo pide al remito, que conoce su documentación.',
                clases_bolsines(), secuencia_bolsines()[0],
                '<p>Los métodos de cada entidad son los mensajes que recibe en la secuencia. Las dependencias punteadas salen del gestor; las líneas con quiebre son solo para no pasar por encima de otra clase.</p>',
                '<p>Los loop y opt siguen el caso de uso: el paso 5 tiene tres filtros (estado generado, CM de origen y CM destino seleccionada). Los flujos alternativos no se modelan.</p>')


def res_concursos():
    return _res('Final 03/12/2024 · Concursos docentes (CU 7 Asignar tribunal docente a un concurso): resolución',
                '<p>Un ejercicio práctico de <b>100 puntos</b>: el práctico del 1º parcial, sin máquina de estados, con la misma consigna que el del 26/11. La '
                'descripción del caso se había publicado antes; el examen la trae ampliada (SIU Mapuche, CVAR, el tribunal y la regla de procedencia) y suma el caso de uso 7.</p>',
                ['Como el 26/11, la consigna nombra una máquina de estados que no se pide (texto de la plantilla). Acá el caso de uso no cambia estados: no hace falta Estado.',
                 'Quiénes pueden ser jurado (observación 1): están en el <b>banco de evaluadores</b>, son <b>regulares</b> (cargo por concurso) y tienen un cargo de categoría '
                 '<b>superior</b> a la que se concursa. Por eso <b>Categoria</b> tiene una jerarquía y <i>esSuperiorA()</i>, y cada <b>Cargo</b> sabe si es regular.',
                 'Si el concurso tiene más de un cargo, manda la <b>categoría más alta</b> (lo dice la descripción): <i>Concurso.getCategoriaMasAlta()</i>.',
                 'La <b>regla de procedencia</b> (observación 2) necesita la facultad y la universidad del concurso (Concurso → Cátedra → Carrera → Facultad → '
                 'Universidad) y la <b>facultad de origen</b> de cada jurado.',
                 'El <b>Tribunal</b> es del concurso (0..1: antes de asignarlo no tiene, y A1 lo usa) y tiene 6 <b>MiembroTribunal</b>: el docente, si es titular o suplente y el orden.',
                 'SIU Mapuche, CVAR y SIU Kolla son sistemas externos que este caso de uso no usa.'],
                '<b>Controlador:</b> GestorAsignarTribunal. <b>Experto:</b> el concurso sabe si tiene tribunal, sus cargos y su categoría más alta; el docente sabe si '
                'puede ser jurado (recorre sus cargos) y de qué facultad y universidad es. <b>Creador:</b> el Concurso crea su Tribunal y el Tribunal, sus miembros (los '
                'contienen). <b>Bajo acoplamiento:</b> el gestor no recorre los cargos de cada docente ni la cadena cátedra → carrera → facultad: se lo pide al docente y al concurso.',
                clases_concursos(), secuencia_concursos()[0],
                '<p>Los métodos de cada entidad son los mensajes que recibe en la secuencia. Las líneas con quiebre son solo para no pasar por encima de otra clase.</p>',
                '<p>La validación de la regla de procedencia es un cálculo del gestor con lo que le devuelven los jurados (la nota amarilla). Los flujos alternativos no se modelan.</p>')


FINALES = {
    'bolsines': dict(doc=doc_bolsines, plan=plan_bolsines, res=res_bolsines, fecha='26/11/2024', turno='Turnos: Todos', form=False,
                     destino='final-2024-11-26-bolsines-resuelto.pdf', titulo='DSI · Final 26/11/2024 (Bolsines), resuelto',
                     pie_res='Diseño de Sistemas de Información · Final 26/11/2024 (Bolsines) · Resolución'),
    'concursos': dict(doc=doc_concursos, plan=plan_concursos, res=res_concursos, fecha='03/12/2024', turno='Turno: Todos', form=True,
                      destino='final-2024-12-03-concursos-resuelto.pdf', titulo='DSI · Final 03/12/2024 (Concursos docentes), resuelto',
                      pie_res='Diseño de Sistemas de Información · Final 03/12/2024 (Concursos docentes) · Resolución'),
}


def armar(cual):
    f = FINALES[cual]
    with tempfile.TemporaryDirectory() as tmp:
        d = encabezar24(FP.html_a_pdf_papel(f['doc'](), os.path.join(tmp, 'crudo.pdf')), f['fecha'], f['turno'], f['form'])
        limpio = os.path.join(tmp, 'limpio.pdf'); d.save(limpio)
        d = pymupdf.open(limpio)
        escalas = {i: .84 for i, pg in enumerate(d) if pg.rect.width < 900}
        anotado, resolucion = os.path.join(tmp, 'enunciado.pdf'), os.path.join(tmp, 'resolucion.pdf')
        anotar_pdf(d, f['plan'](d), anotado, f['titulo'], tam=10.5, escalas=escalas)
        html_a_pdf(f['res'](), resolucion, f['pie_res'], f['titulo'])
        out = pymupdf.open(anotado)
        n = len(out)
        out.insert_pdf(pymupdf.open(resolucion))
        out.set_toc([[1, 'El examen, como lo da la cátedra (anotado)', 1], [1, 'Resolución', n + 1]])
        out.set_metadata({'title': f['titulo'], 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        out.del_xml_metadata()
        out.save(os.path.join(DIR, f['destino']), garbage=4, deflate=True)
        return n, len(out) - n


def main(cuales=None):
    for c in cuales or list(FINALES):
        e, r = armar(c)
        print(os.path.relpath(os.path.join(DIR, FINALES[c]['destino']), RAIZ), f'{e} hojas de examen + {r} de resolución')


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if a in FINALES])
