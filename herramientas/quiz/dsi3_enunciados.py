#!/usr/bin/env python3
"""DSI · 3º parcial: los enunciados que pasaron al grupo, transcriptos (sin las fotos, que tienen nombres, legajos y notas).

- 3º parcial práctico del 07/11/2026 (CreditIn), dos temas: Adapter + Strategy y Observer + State; del tema 1, la realización
  de análisis que da la cátedra (hojas 7 a 10) y lo que marcó al corregir (de un parcial corregido del grupo).
- 3º parcial teórico del 07/11/2026, tres temas, y el de 2025 (tres temas y el del turno mañana), con una respuesta guía
  propia (las respuestas de las fotos eran de otros alumnos). Los textos están en dsi3_teorico.py.
- Recuperatorio práctico del 16/12/2025 (Fórmula 1): Observer y Adapter, con la realización de análisis que dio la cátedra.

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
import dsi3_teorico as T                     # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p3', 'parciales', '3p-enunciados-2025-2026.pdf')

PASOS_BASE = ['<b>Cliente:</b> selecciona la opción de pago de una cuota.',
              '<b>Sistema:</b> obtiene los préstamos activos del cliente logueado, y muestra de cada uno su número, saldo pendiente, y cantidad de cuotas del préstamo. Ver observación 1.',
              '<b>Cliente:</b> selecciona un préstamo.',
              '<b>Sistema:</b> busca y muestra las cuotas del préstamo, con su número, fecha de vencimiento y monto, ordenándolas por fecha de vencimiento de forma ascendente.',
              '<b>Sistema:</b> solicita que se seleccione la o las cuotas que se desean pagar.',
              '<b>Cliente:</b> selecciona una cuota.']


maquina_cuota_catedra = P.maquina_cuota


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
    def preg(n, en, resp, pts=''):
        cab = f'<span class="pts">{pts} puntos</span>' if pts else ''
        return f'<div class="preg">{cab}<div class="en">{n}. {en}</div>{resp}</div>'
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>3º parcial: enunciados de 2025 y 2026</h1>
    <p>Los prácticos del 07/11/2026 (CreditIn, dos temas) y del recuperatorio del 16/12/2025 (Fórmula 1), y los teóricos de 2025 y 2026 con una respuesta guía, transcriptos</p></div>
    <div class="enun"><b class="t">Cómo es el 3º parcial</b>
    <p><b>Teórico (parte 1, 40 puntos):</b> en 2026, tres preguntas conceptuales (la 1 de 10 puntos, sobre persistencia; la 2 y la 3 de 15, sobre patrones, principios y relaciones entre clases con un diagrama). En 2025 eran dos preguntas de 20 puntos más una opcional de hasta 5. La interpretación de la consigna es parte de lo que se evalúa.</p>
    <p><b>Práctico (parte 2, 60 puntos):</b> se da la realización de análisis de un caso de uso (vista dinámica con secuencia y vista estática con clases) y se pide <b>rediseñarla aplicando dos patrones de diseño</b>. Por cada patrón: el diagrama de clases de la estructura, el diagrama de secuencia y el pseudocódigo de los métodos.</p>
    <p class="tip">En 2026 la base del práctico es la misma que la del 1º parcial: está resuelta en «1º parcial 30/05/2026 · CreditIn, resuelto». Del tema 1 está, además, la realización de análisis que dio la cátedra (vista estática y dinámica), la estructura de cada patrón para completar y lo que marcó la cátedra al corregir. Las respuestas guía del teórico son propias (las de las fotos eran de otros alumnos).</p></div>
    <h2>Práctico del 07/11/2026 · Tema 1: Adapter y Strategy</h2>
    <p>Se pide al estudiante que lea y analice la situación y, en base a ello, <b>rediseñe la realización de caso de uso de análisis presentada aplicando los patrones de diseño indicados</b> para resolver:</p>
    <ol><li>Utilizando el <b>patrón Adapter</b>, resolver la consulta de <b>central de deudores</b> de los clientes de CreditIn, asegurando que será posible interpretar la información sin importar su formato:
      <ol type="a"><li><b>Servicio SENASA:</b> tiene un endpoint <i>consultarDeuda</i> que recibe el DNI del cliente y una fecha y hora, y devuelve un JSON en formato cadena de caracteres con el historial de préstamos del cliente acreditados para esa fecha (con su monto original, fecha de acreditación, código de pago y nombre de la empresa prestadora). Para determinar el elemento correspondiente al préstamo vigente, se debe filtrar por nombre de la empresa y monto del préstamo.</li>
      <li><b>Servicio AGIP:</b> tiene un endpoint <i>consultarAdeudamiento</i> que recibe el DNI del cliente y un código de empresa prestadora, y devuelve un XML en formato cadena de caracteres con el historial de préstamos acreditados por esa empresa a ese cliente (con su fecha de acreditación, monto final y código de pago). Para determinar el elemento correspondiente al préstamo vigente, se debe filtrar por fecha y monto del préstamo.</li></ol>
      En ambos casos se debe devolver el <b>código de pago</b> correspondiente al préstamo.</li>
    <li>Utilizando el <b>patrón Strategy</b>, realizar el rediseño necesario para modelar una solución que resuelva en forma flexible el <b>cálculo del recargo por mora del préstamo</b>, teniendo en cuenta su definición de mora asociada.</li></ol>
    {puntaje('Adapter', 'Strategy', (9, 6, 16, 12, 10, 7))}
    <h3>El caso de uso de este tema</h3>{cu_a}
    {T.tema1_analisis_html()}
    <h2>Práctico del 07/11/2026 · Tema 2: Observer y State</h2>
    <ol><li>Utilizando el <b>patrón Observer</b>, diseñar una manera flexible de <b>informar el pago exitoso de una cuota y la finalización del préstamo</b> a un cliente. Modelar la dinámica relacionada al escenario del caso de uso descripto.</li>
    <li>Utilizando el <b>patrón State</b>, diseñar un mecanismo que permita modificar el <b>comportamiento variable de la clase Préstamo</b>, de acuerdo con la situación en la que se encuentra.</li></ol>
    {puntaje('Observer', 'State', (6, 9, 12, 16, 7, 10))}
    <h3>El caso de uso de este tema</h3>{cu_b}
    <h2>El dominio de 2026 (común a los dos temas)</h2>
    <p>Es el mismo CreditIn del 1º parcial del 30/05/2026 (la descripción, los préstamos, la mora y el pago de cuotas, y casi todas las reglas de negocio están en ese PDF). Lo que cambia o se agrega:</p>
    <h3>Glosario</h3><ul class="glos">{''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in glos)}</ul>
    <p><b>Objetivo del producto:</b> gestionar los préstamos de CreditIn: registro de clientes, administración de préstamos y sus cuotas, seguimiento de la situación del préstamo a lo largo del tiempo, registro de pagos y cálculo de recargos por mora. <b>Alcances:</b> clientes, tipos de préstamo, préstamos y cuotas, recargos por mora, pagos y medios de pago, evaluación crediticia. <b>No contempla:</b> integración con entidades financieras externas, gestión contable o impositiva ni administración de cartera de cobranza externa.</p>
    <h3>Reglas de negocio que cambian o se agregan</h3>{P.tabla_rn(rn_nuevas)}
    <p>La máquina de estados de la clase Cuota que dio la cátedra está en la última hoja.</p>
    <h2>Teórico del 07/11/2026 · Parte 1 (40 puntos)</h2>
    <div class="enun"><p>Tres temas, según las fotos. La hoja 2 de cada tema (preguntas 2 y 3) trae impreso el encabezado «Segundo parcial 26/09/2026», que quedó de la plantilla: es parte de este teórico (10 + 15 + 15 = 40 puntos).</p></div>
    """
    for t, qs in T.TEO_2026:
        h += f'<h3>{t}</h3>' + ''.join(preg(i, en, r, pts) for i, (pts, en, r) in enumerate(qs, 1))
    h += T.recuperatorio_html(P.tabla_cu(*T.REC_CU))
    h += """<h2>Teórico de 2025</h2>
    <div class="enun"><p>Valor de cada respuesta correcta: 20 puntos. <b>Pregunta opcional</b>, máximo 5 puntos: pueden elegir si la responden; si no contestan no suma, si contestan mal no suma y si contestan bien se asignan hasta 5 puntos según la respuesta. La interpretación de la consigna es parte de lo que se evalúa.</p></div>
    """
    for t, qs, opc, ropc in T.TEO_2025:
        h += f'<h3>{t}</h3>' + ''.join(preg(i, en, r) for i, (en, r) in enumerate(qs, 1)) + preg(3, '<b>Opcional (5 pts).</b> ' + opc, ropc)
    h += '<h3>Turno mañana</h3>' + ''.join(preg(i, en, r) for i, (en, r) in enumerate(T.TEO_2025_TM, 1)) + preg(3, '<b>Opcional (5 pts).</b> ' + T.TEO_2025_TM_OPC[0], T.TEO_2025_TM_OPC[1])
    h += f"""<section class="horiz"><h2>Máquina de estados de la clase Cuota (la dio la cátedra en 2026)</h2>
    <p>Fijate cómo escribe las transiciones: el número y el nombre del caso de uso que dispara el cambio, la condición entre corchetes y el método.</p><div class="svg">{maquina_cuota_catedra()}</div></section>"""
    css = A.CSS + P.CSS_EXTRA + '''
    .preg { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 7pt 11pt; margin: 8pt 0; break-inside: auto; }
    .preg .en { font-weight: 700; color: #1e3a5f; break-after: avoid; } .preg .pts { float: right; font-size: 8pt; color: #64748b; }
    .resp { border-left: 3px solid #0f766e; background: #f0fdfa; padding: 5pt 9pt; margin-top: 5pt; font-size: 9.2pt; }
    .clases td, .clases th { font-size: 8pt; text-align: left; vertical-align: top; padding: 2pt 5pt; } .clases td:first-child { font-weight: 700; width: 22%; }
    .clases, .cu { break-inside: auto; } .clases tr, .cu tr { break-inside: avoid; } thead { display: table-header-group; }
    '''
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


if __name__ == '__main__':
    n = html_a_pdf(doc(), DEST, 'Diseño de Sistemas de Información · 3º parcial · Enunciados 2025 y 2026', 'DSI · 3º parcial: enunciados de 2025 y 2026')
    print(os.path.relpath(DEST, RAIZ), n, 'págs.')
