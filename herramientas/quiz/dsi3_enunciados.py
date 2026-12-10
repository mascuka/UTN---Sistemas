#!/usr/bin/env python3
"""DSI · 3º parcial: los enunciados que pasaron al grupo, transcriptos (sin las fotos, que tienen nombres, legajos y notas).

- 3º parcial práctico del 07/11/2026 (CreditIn), dos temas: Adapter + Strategy y Observer + State.
- 3º parcial teórico de 2025, tres temas (las preguntas; las respuestas de las fotos eran de otros alumnos).

Arma material/diseno-de-sistemas-de-informacion/p3/parciales/3p-enunciados-2025-2026.pdf.
Desde la raíz:  python3 herramientas/quiz/dsi3_enunciados.py
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import html_a_pdf, RAIZ             # noqa: E402
import aco_parciales_2023 as A               # noqa: E402
import dsi1_parciales as P                   # noqa: E402
from dsi_diagramas import maquina            # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p3', 'parciales', '3p-enunciados-2025-2026.pdf')

PASOS_BASE = ['<b>Cliente:</b> selecciona la opción de pago de una cuota.',
              '<b>Sistema:</b> obtiene los préstamos activos del cliente logueado, y muestra de cada uno su número, saldo pendiente, y cantidad de cuotas del préstamo. Ver observación 1.',
              '<b>Cliente:</b> selecciona un préstamo.',
              '<b>Sistema:</b> busca y muestra las cuotas del préstamo, con su número, fecha de vencimiento y monto, ordenándolas por fecha de vencimiento de forma ascendente.',
              '<b>Sistema:</b> solicita que se seleccione la o las cuotas que se desean pagar.',
              '<b>Cliente:</b> selecciona una cuota.']


def maquina_cuota_catedra():
    E = {'PendienteDeAcreditacion': (185, 90), 'Programada': (440, 90), 'Anulada': (185, 330), 'Vencida': (800, 90),
         'Pagada': (610, 330), 'Incobrable': (960, 330)}
    T = [('PendienteDeAcreditacion', 'Programada', '2. Evaluar solicitud de préstamo\n[y la evaluación es exitosa] /programar()', (300, 44), None),
         ('PendienteDeAcreditacion', 'Anulada', '2. Evaluar solicitud\nde préstamo [y la\nevaluación es negativa]\n/anular()', (100, 196), None),
         ('Programada', 'Programada', '4. Validar vencimiento de préstamo\n[fecha actual > fecha de vencimiento = NO]', (440, 14), None),
         ('Programada', 'Vencida', '4. Validar vencimiento de préstamo\n[fecha actual > fecha de\nvencimiento = SÍ] /vencer()', (620, 114), None),
         ('Vencida', 'Vencida', '4. Validar vencimiento de préstamo\n[fecha actual > fecha de\nvencimiento = SÍ] /vencer()', (820, 10), None),
         ('Programada', 'Pagada', '3. Registrar pago de\ncuota de un préstamo\n/pagar()', (604, 226), None),
         ('Vencida', 'Pagada', '3. Registrar pago de\ncuota de un préstamo\n/pagar()', (770, 236), None),
         ('Vencida', 'Incobrable', '10. Iniciar acción\njudicial\n/marcarIncobrable()', (945, 186), None),
         ('Programada', 'Incobrable', '10. Iniciar acción judicial /marcarIncobrable()', (700, 412), [(440, 425), (960, 425)]),
         ('Anulada', 'F0', '', (0, 0), None), ('Pagada', 'F1', '', (0, 0), None), ('Incobrable', 'F2', '', (0, 0), None)]
    return maquina(E, T, 1080, 450, iniciales=[(30, 90, 'PendienteDeAcreditacion', '1. Solicitar préstamo\n/new()', (70, 50))], finales=[(185, 420), (720, 330), (1055, 330)])


def doc():
    glos = [('Acreditación', 'momento en el cual el cliente puede disponer de los fondos otorgados por el préstamo.'),
            ('Cliente', 'persona que solicita y/o posee uno o más préstamos otorgados por la empresa.'),
            ('Cuota', 'obligación de pago en la que se divide un préstamo, con una fecha de vencimiento y un monto asociado.'),
            ('Mora', 'situación en la que se encuentra un préstamo cuando alguna de sus cuotas no ha sido abonada en término.'),
            ('Préstamo', 'otorgamiento de una suma de dinero a un cliente, quien se compromete a devolverla en cuotas en un período determinado bajo ciertas condiciones financieras.'),
            ('Recargo', 'importe adicional que se genera sobre una cuota vencida.'),
            ('Tasa de interés', 'porcentaje que se aplica sobre el dinero prestado y que el cliente debe pagar como costo por utilizarlo durante un período de tiempo.'),
            ('Tipo de préstamo', 'modalidad ofrecida por la empresa que define sus condiciones generales: tasa de interés, cantidad de cuotas y reglas de mora.'),
            ('SENASA', 'Servicio Nacional de Administración de Saldos y Adeudamientos: organismo nacional que centraliza los registros de deudas de personas con entidades financieras y gestiona su cobranza.'),
            ('AGIP', 'Agencia de Gestión Integral de Préstamos: entidad especializada en la administración y recuperación de deudas por cuenta de empresas prestadoras.')]
    rn_nuevas = [('Evaluación de un préstamo', 'Igual que en el 1º parcial, y además: si el equipo financiero determina que el dinero puede prestarse pero el cliente presenta riesgo de incobrabilidad por su historial crediticio, el préstamo puede marcarse de manera opcional como <b>cobro mediante ente externo</b>.'),
                 ('Acreditación de los préstamos', 'Igual que en el 1º parcial, y además: no se puede acreditar a un cliente más de un préstamo por día.'),
                 ('Definición de mora', 'Cada tipo de préstamo tiene una única definición de mora, que calcula los recargos según los días de atraso: un recargo diario a partir de un <b>porcentaje</b> (2 % diario sobre el monto de la cuota) o a partir de un <b>monto fijo</b> ($500 por cada día que la cuota siga impaga).'),
                 ('Registro de pagos y medios de pago', 'Igual que en el 1º parcial, y además: cuando se pretende pagar la cuota de un préstamo marcado como cobro mediante ente externo, se debe recuperar la información del cliente de la <b>central de deudores</b> correspondiente (SENASA o AGIP).')]
    cu_a = P.tabla_cu(['<b>Caso de uso:</b> Registrar pago de cuota de un préstamo · <b>Número:</b> 3 · <b>Escenario:</b> pago de cuota vencida de un préstamo en mora',
                       'Categoría: Esencial · Prioridad: Útil · Complejidad: Mediano · Actor principal: Cliente · <b>Actor secundario: Ente de cobro externo</b> · Tipo: Concreto',
                       '<b>Objetivo:</b> registrar el pago de una o más cuotas de un préstamo. <b>Flujo:</b> pago de la cuota de un préstamo en mora con recargo por mora porcentual con cobro por ente externo SENASA.'],
                      PASOS_BASE + ['<b>Sistema:</b> obtiene el estado de la cuota seleccionada y la cuota está <b>vencida</b>. Valida si el préstamo está marcado como cobro por ente externo y es así. El ente de cobro externo corresponde a <b>SENASA</b>.',
                                    '<b>Sistema:</b> obtiene del servicio SENASA el código de pago correspondiente al préstamo seleccionado.',
                                    '<b>Sistema:</b> calcula y muestra el monto a abonar: calcula la cantidad de días de atraso según la fecha de vencimiento de la cuota y la fecha actual, y calcula el recargo aplicable según la definición de mora del tipo de préstamo. Ver observación 2.',
                                    '<b>Sistema:</b> solicita confirmación al cliente.', '<b>Cliente:</b> confirma el pago de la cuota.',
                                    '<b>Sistema:</b> llama al caso de uso <i>Registrar pago</i> para realizar y registrar el pago de la cuota, enviando el monto a pagar. Informa la ejecución exitosa del caso de uso.',
                                    '<b>Sistema:</b> actualiza el estado de la cuota a <b>pagada</b>, actualiza el saldo pendiente del préstamo.',
                                    '<b>Sistema:</b> para validar si el préstamo cambia de estado, busca si hay alguna otra cuota vencida y hay al menos una cuota vencida. Fin del caso de uso.'],
                      ['El cliente no tiene préstamos activos.', 'El estado de la cuota es programada.', 'El cliente no confirma el pago.', 'El caso de uso Registrar pago falla.',
                       'La cuota es la única en mora. El préstamo pasa a estado al día.', 'La cuota es la última pendiente. El préstamo pasa al estado Finalizado.',
                       'La cuota no es la última pendiente. El préstamo no cambia de estado.', 'La cuota no está en un estado válido para pagar.', 'El ente de cobro externo corresponde a AGIP.'],
                      ['Se considera que un préstamo está activo en tanto esté al día o en mora.',
                       'El recargo se calcula con la definición de mora del tipo de préstamo: <b>a.</b> si es porcentual, <i>recargo = montoBase × porcentajeRecargo × diasAtraso</i>; <b>b.</b> si es fijo, <i>recargo = montoFijoRecargo × diasAtraso</i>.'])
    cu_b = P.tabla_cu(['<b>Caso de uso:</b> Registrar pago de cuota de un préstamo · <b>Número:</b> 3 · <b>Escenario:</b> pago de cuota de un préstamo al día, con notificación',
                       'Categoría: Esencial · Prioridad: Útil · Complejidad: Mediano · Actor principal: Cliente · Actor secundario: No aplica · Tipo: Concreto',
                       '<b>Objetivo:</b> registrar el pago de una o más cuotas de un préstamo. <b>Flujo:</b> pago de la cuota de un préstamo al día con notificación vía mail y SMS.'],
                      PASOS_BASE[:3] + ['<b>Sistema:</b> busca y muestra las cuotas del préstamo, indicando su número, fecha de vencimiento y monto base, ordenándolas por fecha de vencimiento de forma ascendente.'] + PASOS_BASE[4:] +
                      ['<b>Sistema:</b> obtiene el estado de la cuota seleccionada y la cuota está en estado <b>programada</b>.',
                       '<b>Sistema:</b> muestra el monto a abonar correspondiente al monto base de la cuota.', '<b>Sistema:</b> solicita confirmación al cliente.', '<b>Cliente:</b> confirma el pago de la cuota.',
                       '<b>Sistema:</b> llama al caso de uso <i>Registrar pago de cuota</i> para realizar el pago de la cuota, enviando el monto a pagar. Informa la ejecución exitosa del caso de uso.',
                       '<b>Sistema:</b> actualiza el estado de la cuota a <b>pagada</b>, actualiza el saldo pendiente del préstamo.',
                       '<b>Sistema:</b> para validar si el préstamo cambia de estado busca si el préstamo posee cuotas pendientes de pago y no posee más cuotas por pagar. Actualiza el estado del préstamo a <b>finalizado</b>.',
                       '<b>Sistema:</b> valida la forma de notificación activa del cliente logueado y es vía <b>mail y SMS</b> (ver observación 2). Envía la notificación por correo y por SMS informando la finalización del préstamo y el monto pagado en la última cuota. Fin del caso de uso.'],
                      ['El cliente no tiene préstamos activos.', 'El estado de la cuota es vencida.', 'El cliente no confirma el pago.', 'El caso de uso Registrar pago de cuota falla.',
                       'La cuota no es la última vencida. El préstamo no cambia de estado.', 'La cuota es la única vencida. El préstamo pasa a estado al día.',
                       'La cuota no es la última impaga. El préstamo no cambia de estado.', 'La cuota no está en un estado válido para pagar.', 'El cliente logueado tiene notificación activa vía SMS.'],
                      ['Se considera que un préstamo está activo en tanto esté al día o en mora.', 'El cliente puede recibir notificaciones vía mail y/o SMS.'])
    puntaje = lambda p1, p2, a: (f'<table><tr><th>Consigna (para los puntos 1 y 2)</th><th>{p1}</th><th>{p2}</th></tr>'
                                 f'<tr><td style="text-align:left">A. La <b>vista de diseño de la estructura</b>: diagrama de clases con la signatura completa de los métodos y la especificación completa de los atributos, con el rediseño que resuelve el problema</td><td>{a[0]}</td><td>{a[1]}</td></tr>'
                                 f'<tr><td style="text-align:left">B. La <b>vista dinámica</b>: diagrama de secuencia con el comportamiento resultante del rediseño</td><td>{a[2]}</td><td>{a[3]}</td></tr>'
                                 f'<tr><td style="text-align:left">C. La <b>especificación del comportamiento</b> de los métodos usados en la dinámica, en texto o pseudocódigo</td><td>{a[4]}</td><td>{a[5]}</td></tr>'
                                 f'<tr><th style="text-align:right">Total por patrón</th><th>{a[0] + a[2] + a[4]}</th><th>{a[1] + a[3] + a[5]}</th></tr></table>')
    teo = [('Tema 1', ['El patrón <b>Iterator</b> permite recorrer una colección sin exponer su estructura interna. a) ¿Qué principio de diseño se respeta al delegar la responsabilidad del recorrido a un objeto específico? b) ¿Qué ventaja ofrece esto en términos de reutilización y encapsulamiento?',
                       '¿Qué impacto tiene aplicar la opción de <b>Super Objeto Persistente</b> sobre la adherencia a los principios de diseño orientado a objetos?'],
            'En una app para controlar dispositivos del hogar (luces, ventiladores, cerraduras), todos deben responder a comandos como <i>encender()</i>, <i>apagar()</i> y <i>estadoActual()</i>. ¿Qué tipo de relación establecerías entre los dispositivos y el sistema de control? Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.'),
           ('Tema 2', ['Un sistema tiene estas interfaces definidas: <i>IPersistible</i>, <i>IReadable</i>, <i>IWritable</i> e <i>ITransactional</i>, que implementan las clases concretas según lo requieran. Evalúe cómo este diseño se relaciona con el <b>principio de segregación de interfaces</b> (ISP). ¿Qué ventajas ofrece frente al uso de una interfaz única?',
                       '¿De qué manera un <b>esquema de persistencia</b> favorece la extensibilidad sin modificar clases existentes? ¿Qué principio/s de diseño se aplican?'],
            'En una aplicación para gestionar distintos dispositivos (Smart Phone, Tablet, Netbook), puede requerirse agregar otros. Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.'),
           ('Tema 3', ['Proponga un ejemplo creado por usted donde una jerarquía de herencia rompa el <b>principio de sustitución de Liskov</b>.',
                       'El sistema debe incorporar nuevas clases: Factura y Remito, cada una con reglas de persistencia específicas. El equipo quiere evitar modificar el código existente del módulo de persistencia. Proponga una solución de diseño que permita extender el comportamiento sin modificar clases existentes, aplicando el <b>principio abierto/cerrado</b> (OCP).'],
            'En una aplicación se deben enviar notificaciones por distintos canales: correo electrónico, SMS y notificaciones push. Todos deben implementar el método <i>enviar(mensaje)</i>. ¿Cómo diseñarías la relación entre los canales de notificación y el sistema que los gestiona? Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.')]
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>Enunciados del 3º parcial: 2026 y 2025</h1>
    <p>El práctico del 07/11/2026 (CreditIn, dos temas) y el teórico de 2025 (tres temas), transcriptos</p></div>
    <div class="enun"><b class="t">Cómo es el 3º parcial</b>
    <p><b>Teórico:</b> en 2025, dos preguntas de 20 puntos sobre principios de diseño (SOLID) y patrones, más una opcional de hasta 5 puntos (si se contesta mal, no suma). La interpretación de la consigna es parte de lo que se evalúa.</p>
    <p><b>Práctico:</b> se da la realización de análisis de un caso de uso del dominio (el mismo CreditIn del 1º parcial, con agregados) y se pide <b>rediseñarla aplicando dos patrones de diseño</b>. Por cada patrón: el diagrama de clases de la estructura, el diagrama de secuencia y el pseudocódigo de los métodos.</p>
    <p class="tip">Con el enunciado venían, armadas por la cátedra, la realización de análisis del caso de uso (vista dinámica con secuencia y vista estática con clases) y hojas para dibujar la estructura de cada patrón. La base es la misma que la del 1º parcial: está resuelta en «1º parcial 30/05/2026 · CreditIn, resuelto».</p></div>
    <h2>Práctico del 07/11/2026 · Tema 1: Adapter y Strategy</h2>
    <p>Se pide al estudiante que lea y analice la situación y, en base a ello, <b>rediseñe la realización de caso de uso de análisis presentada aplicando los patrones de diseño indicados</b> para resolver:</p>
    <ol><li>Utilizando el <b>patrón Adapter</b>, resolver la consulta de <b>central de deudores</b> de los clientes de CreditIn, asegurando que será posible interpretar la información sin importar su formato:
      <ol type="a"><li><b>Servicio SENASA:</b> tiene un endpoint <i>consultarDeuda</i> que recibe el DNI del cliente y una fecha y hora, y devuelve un JSON en formato cadena de caracteres con el historial de préstamos del cliente acreditados para esa fecha (con su monto original, fecha de acreditación, código de pago y nombre de la empresa prestadora). Para determinar el elemento correspondiente al préstamo vigente, se debe filtrar por nombre de la empresa y monto del préstamo.</li>
      <li><b>Servicio AGIP:</b> tiene un endpoint <i>consultarAdeudamiento</i> que recibe el DNI del cliente y un código de empresa prestadora, y devuelve un XML en formato cadena de caracteres con el historial de préstamos acreditados por esa empresa a ese cliente (con su fecha de acreditación, monto final y código de pago). Para determinar el elemento correspondiente al préstamo vigente, se debe filtrar por fecha y monto del préstamo.</li></ol>
      En ambos casos se debe devolver el <b>código de pago</b> correspondiente al préstamo.</li>
    <li>Utilizando el <b>patrón Strategy</b>, realizar el rediseño necesario para modelar una solución que resuelva en forma flexible el <b>cálculo del recargo por mora del préstamo</b>, teniendo en cuenta su definición de mora asociada.</li></ol>
    {puntaje('Adapter', 'Strategy', (9, 6, 16, 12, 10, 7))}
    <h3>El caso de uso de este tema</h3>{cu_a}
    <h2>Práctico del 07/11/2026 · Tema 2: Observer y State</h2>
    <ol><li>Utilizando el <b>patrón Observer</b>, diseñar una manera flexible de <b>informar el pago exitoso de una cuota y la finalización del préstamo</b> a un cliente. Modelar la dinámica relacionada al escenario del caso de uso descripto.</li>
    <li>Utilizando el <b>patrón State</b>, diseñar un mecanismo que permita modificar el <b>comportamiento variable de la clase Préstamo</b>, de acuerdo con la situación en la que se encuentra.</li></ol>
    {puntaje('Observer', 'State', (6, 9, 12, 16, 7, 10))}
    <h3>El caso de uso de este tema</h3>{cu_b}
    <h2>El dominio (común a los dos temas)</h2>
    <p>Es el mismo CreditIn del 1º parcial del 30/05/2026 (la descripción, los préstamos, la mora y el pago de cuotas, y casi todas las reglas de negocio están en ese PDF). Lo que cambia o se agrega:</p>
    <h3>Glosario</h3><ul class="glos">{''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in glos)}</ul>
    <p><b>Objetivo del producto:</b> gestionar los préstamos de CreditIn: registro de clientes, administración de préstamos y sus cuotas, seguimiento de la situación del préstamo a lo largo del tiempo, registro de pagos y cálculo de recargos por mora. <b>Alcances:</b> clientes, tipos de préstamo, préstamos y cuotas, recargos por mora, pagos y medios de pago, evaluación crediticia. <b>No contempla:</b> integración con entidades financieras externas, gestión contable o impositiva ni administración de cartera de cobranza externa.</p>
    <h3>Reglas de negocio que cambian o se agregan</h3>{P.tabla_rn(rn_nuevas)}
    <section class="horiz"><h2>Máquina de estados de la clase Cuota (la dio la cátedra)</h2>
    <p>Fijate cómo escribe las transiciones: el número y el nombre del caso de uso que dispara el cambio, la condición entre corchetes y el método.</p><div class="svg">{maquina_cuota_catedra()}</div></section>
    <h2>Teórico de 2025</h2>
    <div class="enun"><p>Valor de cada respuesta correcta: 20 puntos. <b>Pregunta opcional</b>, máximo 5 puntos: pueden elegir si la responden; si no contestan no suma, si contestan mal no suma y si contestan bien se asignan hasta 5 puntos según la respuesta. La interpretación de la consigna es parte de lo que se evalúa.</p></div>
    """
    for t, qs, opc in teo:
        h += f'<h3>{t}</h3><ol>' + ''.join(f'<li>{q}</li>' for q in qs) + f'<li><b>Opcional (5 pts).</b> {opc}</li></ol>'
    css = A.CSS + P.CSS_EXTRA
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


if __name__ == '__main__':
    n = html_a_pdf(doc(), DEST, 'Diseño de Sistemas de Información · 3º parcial · Enunciados 2025 y 2026', 'DSI · Enunciados del 3º parcial (2025 y 2026)')
    print(os.path.relpath(DEST, RAIZ), n, 'págs.')
