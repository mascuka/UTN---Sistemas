#!/usr/bin/env python3
"""DSI · 1º parcial del 30/05/2026 (CreditIn) tal cual lo entregó la cátedra, para la hoja «en papel» de
dsi_parciales_papel.py: el mismo encabezado que los finales de 2026 («Cátedra Diseño de Sistemas de Información /
PRIMER PARCIAL- 30/05/2026»), las instrucciones, la tabla de puntajes, las seis preguntas de opción múltiple en la tabla
«Nro. | Pregunta | Escriba en esta columna las opciones de respuesta correcta», el glosario con viñetas, la descripción,
las 12 reglas de negocio en su tabla y el caso de uso con casilleros.

Todo está pasado palabra por palabra de las fotos que circularon (en blanco, sin datos de nadie; no se publican). La
consigna de la parte 2 no quedó en las fotos: va la del 1º parcial de 2025, con una nota a mano que lo dice.
"""
import os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from dsi_finales_papel import recuadro_alumno, en_gris, X, O       # noqa: E402
from anotar import AZUL, ROJO, VERDE                               # noqa: E402

CSS = """
<style>
.instr { background: #e7e6e6; margin: 4pt 0 6pt; padding: 3pt 6pt 3pt 20pt; list-style: square; font-weight: 700; font-size: 11pt; }
.instr li { margin: 1pt 0; text-align: justify; }
table.puntos td, table.puntos th { border: .8pt solid #000; padding: 2pt 6pt; font-size: 11pt; }
table.puntos th { font-weight: 700; text-align: center; } table.puntos td.n { text-align: center; width: 22%; } table.puntos td.r { text-align: right; font-weight: 700; }
table.mcq { margin-top: 10pt; } table.mcq th, table.mcq td { border: .8pt solid #000; padding: 4pt 6pt; vertical-align: top; }
table.mcq thead th { font-weight: 700; text-align: center; font-size: 10.5pt; }
table.mcq th.esc { width: 15%; font-size: 9pt; line-height: 1.15; text-align: left; }
table.mcq td.nro { width: 6%; font-weight: 700; } table.mcq tr { break-inside: avoid; }
table.mcq .q { font-weight: 700; margin-bottom: 6pt; text-align: justify; }
table.mcq ol { list-style: upper-alpha; margin: 0 0 4pt; padding-left: 18pt; } table.mcq ol li { margin: 0 0 1pt; }
table.mcq .fig { text-align: center; margin: 4pt 0; } table.mcq .fig svg { max-width: 100%; height: auto; }
ul.cuad { list-style: square; padding-left: 20pt; margin: 2pt 0 8pt; } ul.cuad li { margin: 0 0 1pt; }
.sub { font-weight: 700; margin: 8pt 0 2pt; }
table.rnb td, table.rnb th { border: .8pt solid #000; padding: 2pt 5pt; font-size: 10.2pt; }
table.rnb th { font-weight: 700; text-align: center; } table.rnb td:first-child { font-weight: 700; text-align: center; width: 17%; }
table.rnb ol { margin: 2pt 0; padding-left: 28pt; }
table.cub td { border: .8pt solid #000; padding: 1pt 5pt; font-size: 10.4pt; }
table.cub .banda { background: #e7e6e6; font-weight: 700; }
table.cub .paso { padding-left: 24pt; text-indent: -16pt; }
.titcu { font-weight: 700; font-size: 12.5pt; margin: 0 0 3pt; }
</style>
"""

INSTRUCCIONES = ['Lea atentamente cada una de las preguntas.', 'Las preguntas pueden tener una o más respuestas correctas.',
                 'La respuesta correcta a cada pregunta son 5 puntos. Si elige sólo alguna de las opciones correctas se suma 1 punto por cada opción correcta. '
                 'Si elige como correcta alguna opción incorrecta la respuesta vale 0 puntos, sin importar qué otra opción eligió.',
                 'LA INTERPRETACIÓN DE LA CONSIGNA Y DE LAS PREGUNTAS ES PARTE DE LO QUE SE EVALÚA']

PREGUNTAS = [
    ('¿Cuál/es diagrama/s de UML 2.0 es/son más adecuado/s para modelar la situación descripta a continuación?<br>Es necesario mantener abstracciones como Cliente, Préstamo, Cuota, TipoPrestamo y DefinicionMora, con sus atributos, responsabilidades y relaciones.',
     ['Diagrama de Casos de Uso', 'Diagrama de Secuencia', 'Diagrama de Actividad', 'Diagrama de Clases', 'Diagrama de Componentes'], None),
    ('Durante el análisis, se construyen distintas vistas y modelos utilizando diagramas de UML. ¿Qué afirmaciones reflejan correctamente la relación entre los conceptos vista, modelo y diagrama para UML y el PUD?',
     ['Con los diagramas de UML se construyen vistas que integran un modelo.', 'Distintas vistas pueden describir el mismo elemento desde perspectivas diferentes.',
      'Un diagrama incompleto invalida todo el modelo de análisis.', 'Con un mismo diagrama se pueden construir vistas diferentes según la necesidad.',
      'Cada workflow se asocia con un único diagrama UML.'], None),
    ('¿Cuáles de los siguientes son artefactos contenidos en el Modelo de Análisis?',
     ['Realizaciones de Casos de Uso de análisis.', 'Código fuente del sistema.', 'Clases de análisis.', 'Paquetes de análisis.', 'Scripts de base de datos.'], None),
    ('Dada la máquina de estados de la clase PlanDePago, indique la o las reglas de negocio que justifican las transiciones modeladas:',
     ['Si no se paga la primera cuota de un Plan de Pago aprobado dentro de los 60 días de la fecha de aprobación, ese Plan de Pago se considera abandonado.',
      'Si pasan 60 días o más y no se registra el pago de una cuota de un plan de pago vigente, este se considera abandonado.',
      'Al registrarse el cobro de la primera cuota el plan de pago pasa a estar vigente.',
      'Al registrarse el cobro de la última cuota el PlanDePago pasa a estar finalizado.',
      'Al registrarse el cobro de la última cuota del PlanDePago, esto provoca que el Préstamo, pase a estar finalizado.'], 'despues'),
    ('¿Cuál de las siguientes afirmaciones se corresponde con el propósito del flujo de trabajo de análisis?',
     ['Permite una especificación más precisa de los requerimientos.', 'Se describe usando el lenguaje del desarrollador.',
      'Obtiene una comprensión profunda de aspectos relacionados con requerimientos no funcionales y restricciones del entorno de implementación.',
      'Captura interfaces entre subsistemas.', 'Crea una abstracción de la implementación del sistema'], None),
    ('Al modelar la realización de análisis del caso de uso Generar Plan de Pago y teniendo en cuenta la vista parcial de la estructura que se presenta indique cómo distribuiría las responsabilidades en las clases para respetar los patrones GRASP de análisis:',
     ['PlanDePago debe crear sus DetallePlanPago.', 'El GestorPlanPago debe crear el PlanDePago y los DetallePlanPago.', 'El Préstamo debe crear el PlanDePago.',
      'El Préstamo debe crear el PlanDePago y los DetallePlanPago.', 'El GestorPlanPago tiene la responsabilidad de obtener el Préstamo para el que se generará el PlanDePago.'], 'antes'),
]

GLOSARIO = [('Acreditación', 'momento en el cual el cliente puede disponer de los fondos otorgados por el préstamo.'),
            ('Cliente', 'persona que solicita y/o posee uno o más préstamos otorgados por la empresa.'),
            ('Cuota', 'obligación de pago en la que se divide un préstamo, con una fecha de vencimiento y un monto asociado.'),
            ('Mora', 'situación en la que se encuentra un préstamo cuando alguna de sus cuotas no ha sido abonada en término.'),
            ('Préstamo', 'es el otorgamiento de una suma de dinero a un cliente, quien se compromete a devolverla en cuotas en un período determinado bajo ciertas condiciones financieras.'),
            ('Recargo', 'importe adicional que se genera sobre una cuota vencida.'),
            ('Tasa de interés', 'es el porcentaje que se aplica sobre el dinero prestado y que el cliente debe pagar como costo por utilizar ese dinero durante un período de tiempo.'),
            ('Tipo de Préstamo', 'modalidad de préstamo ofrecida por la empresa que define sus condiciones generales, tales como tasa de interés, cantidad de cuotas y reglas de mora.')]

DESCRIPCION = [
    (None, ['Una empresa financiera denominada CreditIn, dedicada al otorgamiento de préstamos, requiere un sistema que permita gestionar las operaciones crediticias que realiza con sus clientes, incluyendo el registro de préstamos, la administración de sus condiciones de pago, el seguimiento de cuotas y el control de pagos, contemplando el cálculo de recargos por mora.',
            'La operatoria de la empresa se basa en la relación con clientes previamente registrados en el sistema. Para cada cliente se almacenan sus datos personales, tales como nombre, apellido, documento de identidad, correo electrónico y teléfono de contacto. Un mismo cliente puede poseer múltiples préstamos asociados a lo largo del tiempo y de manera simultánea.']),
    ('Préstamos', ['Un préstamo representa el otorgamiento de una suma de dinero a un cliente, quien asume el compromiso de devolverla en cuotas bajo determinadas condiciones',
                   'Cada préstamo está formado por un conjunto de cuotas, según lo define su tipo de préstamo. Las cuotas constituyen las obligaciones de pago en las que se divide un préstamo.']),
    ('Mora', ['En relación con el incumplimiento de las obligaciones, el sistema contempla el cálculo de recargos por mora. Según el tipo de préstamo, existe una definición de mora que establece cómo se deben calcular estos recargos en función de la cantidad de días de atraso de una cuota. Dicha definición delimita el cálculo de intereses por mora, definiendo si se aplica un recargo porcentual o fijo.',
              'A partir de esta definición, el sistema puede determinar el recargo correspondiente a una cuota vencida. El recargo representa el resultado concreto de aplicar las reglas definidas por la definición de mora sobre una cuota determinada.']),
    ('Pago de cuotas', ['El sistema debe permitir registrar los pagos efectuados por los clientes sobre las cuotas. Cada pago corresponde a una única cuota. A su vez, cada pago se realiza mediante un único medio de pago, el cual debe estar previamente definido en el sistema. Los medios de pago representan las distintas formas disponibles para cancelar una cuota, tales como transferencias bancarias o pagos con tarjeta. Cada medio de pago tiene un indicador que determina si está habilitado para su uso.']),
]

REGLAS = [
    ('Tipos de Préstamos', 'Los distintos tipos de préstamo representan las modalidades ofrecidas por la empresa, pudiendo diferir en sus condiciones financieras y en la forma en que se gestionan los incumplimientos.<br>CreditIn ofrece préstamos personales, hipotecarios, prendarios, así como préstamos de corto o largo plazo, los cuales presentan diferencias en la cantidad de cuotas habilitadas, la tasa de interés y las condiciones de mora asociadas.'),
    ('Definición de Mora', 'Cada tipo de préstamo posee una única definición de mora asociada, la cual determina cómo se calculan los recargos en función de los días de atraso de las cuotas. Distintos tipos de préstamos pueden tener la misma definición de mora. La definición de mora indica si se hace un recargo diario a partir de un porcentaje o a partir de un monto fijo.<br>Por ejemplo, un préstamo personal puede definir una mora del 2% diario sobre el monto de la cuota, de modo que cuanto mayor sea el atraso, mayor será el recargo acumulado. En otro caso, un préstamo podría definir una mora fija de $500 por cada día de atraso, aplicándose dicho importe por cada día que la cuota permanezca impaga.'),
    ('Solicitud de Préstamos', 'Solamente clientes registrados en el sistema y habilitados podrán solicitar préstamos. Los clientes pueden registrarse en la página web de la empresa en cualquier momento, pero no pueden solicitar préstamos hasta que se les realiza una evaluación que incluye sus antecedentes financieros. Si es exitosa, se lo habilita a operar. La habilitación del cliente podrá verse afectada por situaciones de incumplimiento vinculadas a los préstamos que posea, según los criterios definidos por la empresa.'),
    ('Acreditación de los préstamos', 'Un cliente puede solicitar un préstamo, momento en el cual el préstamo se considera creado. Para cada préstamo debe registrarse la fecha y hora de solicitud, la fecha y hora de acreditación, el monto otorgado, la tasa de interés aplicada, el tipo de préstamo y un número identificador único. Al solicitarse el préstamo las cuotas se encuentran pendientes de acreditación. Por cada préstamo se debe registrar el monto otorgado al cliente y el saldo pendiente, que incluye intereses tanto por la acción de prestar el dinero en sí como los intereses que se generen por un incumplimiento en los pagos.<br>Se requiere conocer en todo momento el saldo pendiente de pago de cada préstamo.<br>Para cada cuota se registra un número identificador, la fecha de vencimiento, el monto base y la cantidad de días de atraso, en caso de que no haya sido abonada en término. Cada cuota se encuentra en una determinada situación en un momento dado, lo cual resulta relevante al momento de registrar un pago, dado que, en función de la situación de la cuota, pueden aplicarse recargos por mora.'),
    ('Evaluación de un préstamo', 'Un equipo financiero contratado por la empresa, una vez realizada la solicitud, evalúa el historial crediticio del cliente, para determinar si es factible prestarle el dinero o no. En caso positivo, el préstamo será acreditado en la cuenta bancaria del cliente, marcándolo como al día. Caso contrario, el préstamo se considerará rechazado.<br>Si el préstamo es aprobado, todas sus cuotas pasan a considerarse programadas para su pago, y deberán ser pagadas hasta el mismo día de la fecha de vencimiento. Por el contrario, si el préstamo fuese rechazado, las cuotas se considerarán anuladas.'),
    ('Información sobre cada préstamo', 'Se debe mantener información sobre la situación actual de cada préstamo, así como un registro de las distintas situaciones por las que pasará a lo largo del tiempo.'),
    ('Préstamos al día y en mora', 'La situación de un préstamo se encuentra determinada por el comportamiento de sus cuotas asociadas. La existencia de cuotas vencidas impacta en la situación del préstamo, mientras que el pago de estas permite su regularización. Se considera que un préstamo está al día cuando ninguna de sus cuotas se encuentra vencida. Caso contrario, se considera que está en mora.'),
    ('Determinación de Mora y Días de Atraso para las cuotas de un préstamo', 'Una cuota se considera vencida cuando se supera su fecha de vencimiento sin haberse registrado su pago. La cantidad de días de atraso se determina en función de la diferencia entre su fecha de vencimiento y la fecha actual. Por ejemplo, si una cuota vence el 1 de junio y se pretende abonar el 5 de junio, se consideran 4 días de atraso.<br>Todos los días a la medianoche se ejecuta un proceso que revisa las fechas de vencimiento de las cuotas de un préstamo activo, y, si la fecha de vencimiento de la cuota es menor a la fecha actual, actualiza su estado a vencida. Este vencimiento también impacta el estado del préstamo, pasando a estar en mora.<br>Una vez registrado el pago de una cuota, ya sea programada o vencida, se la considera pagada.'),
    ('Cálculo de Recargos', 'El recargo aplicable a una cuota vencida se calcula en función de la definición de mora asociada al tipo de préstamo, considerando los días de atraso. Dicho recargo puede definirse como un porcentaje aplicado sobre el monto de la cuota o como un monto fijo. En caso de aplicarse por día, se utiliza un porcentaje base por cada día de atraso. Por ejemplo, si se define un 2% diario y la cuota presenta 3 días de atraso, el recargo será equivalente al 6% del monto base de la cuota.'),
    ('Registro de Pagos y Medios de Pago', 'Todo pago debe estar asociado a una única cuota y registrar el monto abonado, la fecha y hora de pago y un identificador de operación. Cada pago se realiza mediante un único medio de pago previamente definido y habilitado en el sistema. El monto abonado podrá incluir los recargos asociados a la cuota al momento de su pago. La empresa define un conjunto de medios de pago habilitados para realizar cada pago. Por cada cuota que se pretende pagar, se genera un pago.<br>Cuando se paga la última cuota de un préstamo, se considera que el préstamo está finalizado.<br>Los pagos de una cuota de un préstamo se pueden realizar únicamente en días hábiles, de 9 de la mañana a 8 de la noche.'),
    ('Determinación del Saldo del Préstamo', 'El saldo pendiente de un préstamo se determina en función de los pagos realizados sobre sus cuotas asociadas, y de los intereses generados por su deuda. Existen dos formas de actualizar el saldo pendiente del préstamo:<ol><li>Durante la ejecución de un proceso automático que se ejecuta diariamente durante la madrugada, el sistema revisa todos los préstamos activos y actualiza el saldo pendiente de cada uno en función de la existencia de mora en sus cuotas asociadas.</li><li>A medida que se registran pagos, el saldo del préstamo y su estado se actualizan en consecuencia.</li></ol>Cuando la totalidad de las cuotas de un préstamo se encuentran pagadas, el mismo se considera finalizado. Por ejemplo, si un préstamo fue otorgado por $100.000 y se establece que el monto total a devolver es de $110.000 en función de los intereses definidos, al registrarse pagos por un total de $40.000, el saldo pendiente será de $70.000.'),
    ('Deudores incobrables', 'Si pasados 180 días de la fecha de vencimiento de la primera cuota de un préstamo, esta no se ha pagado, la empresa inicia acciones judiciales contra el cliente que originó el préstamo. Llegado ese punto, el préstamo en mora pasa a ser considerado con acción judicial, y cada una de sus cuotas (programadas o vencidas), pasan a considerarse incobrables.'),
]

PASOS = ['<b>Cliente:</b> selecciona la opción de pago de una cuota.',
         '<b>Sistema:</b> obtiene los préstamos activos del cliente logueado, y muestra de cada uno su número, saldo pendiente, y cantidad de cuotas del préstamo. <b>Ver observación 1.</b>',
         '<b>Cliente:</b> selecciona un préstamo.',
         '<b>Sistema:</b> busca y muestra las cuotas del préstamo, indicando su número, fecha de vencimiento y monto base, ordenándolas por fecha de vencimiento de forma ascendente.',
         '<b>Sistema:</b> solicita que se seleccione la o las cuotas que se desean pagar.',
         '<b>Cliente:</b> selecciona una cuota.',
         '<b>Sistema:</b> obtiene el estado de la cuota seleccionada y la cuota está en estado <b>programada</b>.',
         '<b>Sistema:</b> muestra el monto a abonar correspondiente al monto base de la cuota.',
         '<b>Sistema:</b> solicita confirmación al cliente.',
         '<b>Cliente:</b> confirma el pago de la cuota.',
         '<b>Sistema:</b> llama al caso de uso <i>Registrar pago de cuota</i> para realizar el pago de la cuota, enviando el monto a pagar. Informa la ejecución exitosa del caso de uso.',
         '<b>Sistema:</b> actualiza el estado de la cuota a <b>pagada</b>, actualiza el saldo pendiente del préstamo.',
         '<b>Sistema: Para validar si el préstamo cambia de estado</b> busca si el préstamo posee cuotas pendientes de pago y no posee más cuotas por pagar. Actualiza el estado del préstamo a <b>finalizado</b>. <b>Fin del caso de uso.</b>']
ALTERNATIVOS = ['El cliente no tiene préstamos activos.', 'El estado de la cuota es vencida.', 'El cliente no confirma el pago.', 'El caso de uso <i>Registrar pago de cuota</i> falla.',
                'La cuota no es la última en mora. El préstamo no cambia de estado.', 'La cuota es la única en mora. El préstamo pasa a estado al día.',
                'La cuota no es la última impaga. El préstamo no cambia de estado.', 'La cuota no está en un estado válido para pagar.']


def fig_q6():
    """la vista parcial de la estructura de la pregunta 6, con los íconos de análisis (control y entidades) como en el examen"""
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='620' height='92' viewBox='0 0 620 92' font-family='Carlito, Calibri, sans-serif'>"]
    xs = [(60, 'GestorPlanDePago', 'control'), (210, 'Prestamo', 'entity'), (380, 'PlanDePago', 'entity'), (550, 'DetallePlanPago', 'entity')]
    for x, n, t in xs:
        s.append(f"<circle cx='{x}' cy='36' r='19' fill='white' stroke='#000' stroke-width='1.2'/>")
        if t == 'control':
            s.append(f"<path d='M{x - 4} 14 L{x + 4} 17 L{x - 3} 21' fill='none' stroke='#000' stroke-width='1.2'/>")
        else:
            s.append(f"<line x1='{x - 16}' y1='57' x2='{x + 16}' y2='57' stroke='#000' stroke-width='1.2'/>")
        s.append(f"<text x='{x}' y='78' font-size='12.5' text-anchor='middle'>{n}</text>")
    s.append("<line x1='80' y1='36' x2='190' y2='36' stroke='#000' stroke-dasharray='4 3'/><path d='M182 31 L190 36 L182 41' fill='none' stroke='#000'/>")
    s.append("<line x1='230' y1='36' x2='360' y2='36' stroke='#000'/><path d='M352 31 L360 36 L352 41' fill='none' stroke='#000'/>"
             "<text x='300' y='30' font-size='11' text-anchor='middle'>planDePago</text><text x='343' y='26' font-size='10'>0..1</text>")
    s.append("<polygon points='400,36 407,32 414,36 407,40' fill='white' stroke='#000'/><line x1='414' y1='36' x2='530' y2='36' stroke='#000'/>"
             "<path d='M522 31 L530 36 L522 41' fill='none' stroke='#000'/><text x='470' y='30' font-size='11' text-anchor='middle'>detallePlan</text>"
             "<text x='512' y='26' font-size='10'>1..*</text>")
    return ''.join(s) + '</svg>'


def papel(html_resuelto):
    """la hoja completa; de html_resuelto (el HTML del parcial resuelto) solo se saca el dibujo de la máquina de la pregunta 4"""
    i = html_resuelto.index('<span class="n">4.</span>')
    svg4 = re.search(r'<svg.*?</svg>', html_resuelto[i:], re.S).group(0)
    figs = {3: en_gris(svg4), 5: fig_q6()}   # impreso en gris, como en el examen
    h = CSS + recuadro_alumno()
    h += '<ul class="instr">' + ''.join(f'<li>{t}</li>' for t in INSTRUCCIONES) + '</ul>'
    h += ('<table class="puntos"><tr><th>Consigna</th><th>Puntaje máximo</th><th>Puntaje Obt.</th></tr>'
          '<tr><td><b>Parte 1 - Preguntas de Múltiple Opción</b></td><td class="n">30</td><td></td></tr>'
          '<tr><td><b>Parte 2 – Aplicación práctica</b></td><td class="n">70</td><td></td></tr>'
          '<tr><td colspan="2" class="r">TOTAL <span style="font-size:7pt">(Suma de parte 1 y parte 2)</span></td><td></td></tr>'
          '<tr><td colspan="2" class="r">NOTA</td><td></td></tr></table>')
    cab = ('<table class="mcq"{}><thead><tr><th>Nro.</th><th>Pregunta</th><th class="esc">Escriba en esta columna las opciones de respuesta correcta ⇩</th></tr></thead>')
    h += cab.format('')
    for k, (q, ops, donde) in enumerate(PREGUNTAS):
        if k == 4:   # como en el examen: la 5 y la 6 van juntas en la hoja 3
            h += '</table>' + cab.format(' style="break-before:page"')
        fig = f'<div class="fig">{figs[k]}</div>' if k in figs else ''
        cuerpo = f'<div class="q">{q}</div>' + (fig if donde == 'antes' else '') + '<ol>' + ''.join(f'<li>{o}</li>' for o in ops) + '</ol>' + (fig if donde == 'despues' else '')
        h += f'<tr><td class="nro">{k + 1}.</td><td>{cuerpo}</td><td></td></tr>'
    h += '</table>'
    # parte 2
    h += ('<div style="break-before:page"></div><div class="tit">Parte 2 – Aplicación práctica (70 puntos)</div>'
          '<table class="puntos"><tr><th style="width:78%">Consigna</th><th>Puntaje</th></tr>'
          '<tr><td>1. Construya la máquina de estados de la clase <b>Préstamo</b>, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control.</td><td class="n">18</td></tr>'
          '<tr><td>2. Modele la realización de caso de uso de análisis del escenario descripto aplicando los patrones GRASP: construya la vista de análisis con las clases necesarias para el escenario y para la máquina de estados del punto 1.</td><td class="n">25</td></tr>'
          '<tr><td>3. Modele el escenario con un diagrama de secuencia.</td><td class="n">27</td></tr></table>')
    h += '<div class="dom" style="margin-top:12pt">Dominio: CreditIn – Sistema de Gestión de Préstamos</div><div class="sub" style="margin-top:2pt">Glosario</div>'
    h += '<ul class="cuad">' + ''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in GLOSARIO) + '</ul>'
    h += '<div class="sub">Descripción del Caso de estudio</div>'
    for t, ps in DESCRIPCION:
        h += (f'<div class="sub">{t}</div>' if t else '') + '<div class="ind">' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'
    h += ('<div class="sub" style="break-before:page">Reglas de Negocio para el Producto de Software de CreditIn</div>'
          '<table class="rnb"><tr><th>Nombre de la RN</th><th>Descripción de la RN</th></tr>' +
          ''.join(f'<tr><td>{a}</td><td style="text-align:justify">{b}</td></tr>' for a, b in REGLAS) + '</table>')
    f = lambda c, cl='': f'<tr><td colspan="2" class="{cl}">{c}</td></tr>'
    h += ('<div class="titcu" style="break-before:page">Descripción del caso de uso “Registrar pago de cuota de un préstamo”, para el escenario: Pago de cuota programada de un préstamo al día.</div>'
          '<table class="cub"><tr><td><b>Nombre del Caso de uso:</b> Registrar pago de cuota de un préstamo</td><td style="width:22%"><b>Número:</b> 3</td></tr>'
          f'<tr><td><b>Categoría:</b>&nbsp; {X} Esencial &nbsp;{O} Soporte</td><td><b>Prioridad:</b> {O} Esencial {X} Útil {O} Deseable</td></tr>'
          + f(f'<b>Complejidad:</b> {O} Simple {X} Mediano {O} Complejo {O} Muy Complejo {O} Extremadamente Complejo') +
          '<tr><td><b>Actor Principal:</b> Cliente</td><td><b>Actor Secundario:</b> No aplica</td></tr>'
          f'<tr><td><b>Tipo de Caso de uso:</b> &nbsp;&nbsp;&nbsp; {X} Concreto</td><td>{O} Abstracto</td></tr>'
          + f('<b>Objetivo:</b> Registrar el pago de una o más cuotas de un préstamo.') + f('<b>Flujo Descripto: Pago de la cuota de un préstamo al día.</b>')
          + ''.join(f(f'{i}.&nbsp;&nbsp; {p}', 'paso') for i, p in enumerate(PASOS, 1))
          + f('Flujos Alternativos', 'banda') + f('<br>'.join(f'<b>A{i}.</b> – {a}' for i, a in enumerate(ALTERNATIVOS, 1)))
          + f('Observación:', 'banda') + f('&nbsp;&nbsp;&nbsp;1.&nbsp; Se considera que un préstamo está activo en tanto esté al día o en mora.') + '</table>')
    return h


NOTAS = [
    {'t': 'vale 0 puntos', 'm': 'hl', 'n': 'una incorrecta anula la pregunta: ante la duda, no la marques', 'c': ROJO},
    {'t': 'Parte 2 – Aplicación práctica (70 puntos)', 'm': 'subraya', 'n': 'la consigna de la parte 2 no quedó en las fotos: es la del 1º parcial de 2025', 'c': ROJO},
    {'t': 'el préstamo se considera creado', 'm': 'verde', 'n': 'se solicita → nace <b>Creado</b> (new())', 'c': VERDE},
    {'t': 'marcándolo como al día', 'm': 'verde', 'n': 'evaluación positiva → AlDía', 'c': VERDE},
    {'t': 'se considerará rechazado', 'm': 'verde', 'n': 'negativa → Rechazado: la condición da 2 salidas', 'c': VERDE},
    {'t': 'pendientes de acreditación', 'k': 0, 'm': 'hl', 'n': '<b>ojo</b>: eso es de la Cuota (otra máquina)', 'c': ROJO},
    {'t': 'así como un registro de las', 'm': 'hl', 'n': 'historial → va con <b>CambioEstado</b>'},
    {'t': 'se considera que está en mora', 'm': 'verde', 'n': '→ EnMora; pagar lo regulariza → AlDía', 'c': VERDE},
    {'t': 'se considera que el préstamo está finalizado', 'm': 'verde', 'n': '→ Finalizado', 'c': VERDE},
    {'t': 'considerado con acción judicial', 'm': 'verde', 'n': '→ ConAcciónJudicial', 'c': VERDE},
    {'t': 'Pago de la cuota de un préstamo al día', 'm': 'hl', 'n': 'el escenario: cuota programada y préstamo al día'},
    {'t': 'selecciona la opción de pago de una cuota', 'n': 'paso 1, siempre igual: opción → habilitarVentana() → gestor'},
    {'t': 'obtiene los préstamos activos', 'n': 'logueado + loop: ¿está activo? (le pregunta a su CambioEstado actual)'},
    {'t': 'llama al caso de uso', 'm': 'circulo', 'mc': AZUL, 'n': 'CU incluido: un mensaje con nota «include»'},
    {'t': 'Actualiza el estado del préstamo a', 'm': 'circulo', 'n': '<b>cambio de estado</b> del préstamo: finalizar()', 'c': ROJO},
]
