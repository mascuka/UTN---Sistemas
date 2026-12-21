"""DSI · 1º parcial: los dos parciales reales transcriptos y resueltos (2026 CreditIn y 2025 Cajas de seguridad).

Las fotos de los parciales no se publican (tienen nombres, legajos y notas): acá va el enunciado transcripto y una
resolución propia con la máquina de estados, la vista de análisis (solo las clases que usa el escenario) y el
diagrama de secuencia, dibujados con dsi_diagramas.py.
"""
from dsi_diagramas import secuencia, maquina, clases

CSS_EXTRA = """
@page horiz { size: A4 landscape; margin: 10mm 10mm 14mm; }
.horiz { page: horiz; break-before: page; }
.horiz img, .horiz .svg svg { width: 100%; height: auto; max-height: 142mm; }
.svg svg { max-width: 100%; height: auto; }
.larga { break-before: page; } .larga .svg svg { width: 100%; height: auto; }
.mc { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 7pt 11pt; margin: 8pt 0; break-inside: avoid; }
.mc .n { font-weight: 800; color: #1e3a5f; }
.mc ol { list-style: upper-alpha; margin: 3pt 0 3pt; padding-left: 18pt; }
.mc li.ok { color: #065f46; font-weight: 700; }
.mc li.ok::after { content: '  ✓'; }
.mc .pq { font-size: 8.8pt; color: #334155; margin-top: 3pt; }
.rn td, .rn th { text-align: left; vertical-align: top; font-size: 8.4pt; padding: 3pt 6pt; }
.rn td:first-child { font-weight: 700; width: 24%; background: #f1f5f9; }
.cu td { text-align: left; font-size: 8.6pt; padding: 2pt 6pt; }
.glos li { margin: 1.5pt 0; font-size: 9pt; }
.chip { display: inline-block; background: #e0f2fe; color: #075985; border-radius: 9pt; padding: 0 7pt; font-size: 8pt; font-weight: 700; margin-right: 4pt; }
.porque { font-size: 8.8pt; background: #f0fdf4; border-left: 3pt solid #16a34a; padding: 4pt 9pt; margin: 6pt 0; break-inside: avoid; }
"""


def tabla_rn(filas):
    return '<table class="rn"><tr><th>Regla de negocio</th><th>Descripción</th></tr>' + ''.join(
        f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in filas) + '</table>'


def tabla_cu(cab, pasos, alt, obs):
    h = '<table class="cu" style="width:100%">' + ''.join(f'<tr><td colspan="2">{c}</td></tr>' for c in cab)
    h += '<tr><th colspan="2" style="text-align:left">Flujo</th></tr>' + ''.join(f'<tr><td style="width:5%">{i}</td><td>{p}</td></tr>' for i, p in enumerate(pasos, 1))
    h += '<tr><th colspan="2" style="text-align:left">Flujos alternativos</th></tr>' + ''.join(f'<tr><td>A{i}</td><td>{a}</td></tr>' for i, a in enumerate(alt, 1))
    h += '<tr><th colspan="2" style="text-align:left">Observaciones</th></tr>' + ''.join(f'<tr><td>{i}</td><td>{o}</td></tr>' for i, o in enumerate(obs, 1))
    return h + '</table>'


def mc(n, en, ops, ok, pq, fig=''):
    lis = ''.join(f'<li class="{"ok" if chr(65 + i) in ok else ""}">{o}</li>' for i, o in enumerate(ops))
    return f'<div class="mc"><span class="n">{n}.</span> {en}{fig}<ol>{lis}</ol><div class="res">Respuesta: {", ".join(ok)}</div><div class="pq"><b>Por qué:</b> {pq}</div></div>'


def hoja_diagrama(titulo, svg, nota=''):
    return f'<section class="horiz"><h2>{titulo}</h2>{nota}<div class="svg">{svg}</div></section>'


_largas = [0]


def hoja_larga(titulo, svg, nota='', ancho=297):
    """el diagrama entero en una sola hoja: ancho de A4 apaisada (o el que se pida, en mm) y tan alta como haga falta (no se corta)"""
    import re
    W = float(re.search(r"width='([\d.]+)'", svg).group(1)); H = float(re.search(r"height='([\d.]+)'", svg).group(1))
    alto = 10 + 14 + (14 if nota else 0) + H * (ancho - 20) / W + 22
    _largas[0] += 1
    n = _largas[0]
    return (f'<style>@page larga{n} {{ size: {ancho}mm {max(210, alto):.0f}mm; margin: 10mm 10mm 14mm; }}</style>'
            f'<section class="larga" style="page: larga{n}"><h2>{titulo}</h2>{nota}<div class="svg">{svg}</div></section>')


# ───────────────────────── 1º parcial 30/05/2026 · CreditIn ─────────────────────────
# Las transiciones se escriben como la cátedra: «N. Caso de uso que la dispara [condición] /método()».
# Los números de CU de CreditIn salen de la máquina de Cuota que dio la cátedra en el 3º parcial de 2026 (mismo dominio).
def maquina_prestamo():
    E = {'Creado': (150, 110), 'AlDía': (470, 110), 'EnMora': (470, 300), 'Finalizado': (800, 205),
         'Rechazado': (150, 300), 'ConAcciónJudicial': (470, 450)}
    T = [('Creado', 'AlDía', '2. Evaluar solicitud de préstamo\n[evaluación positiva] /acreditar()', (310, 74), None),
         ('Creado', 'Rechazado', '2. Evaluar solicitud\nde préstamo [evaluación\nnegativa] /rechazar()', (74, 196), None),
         ('AlDía', 'AlDía', '3. Registrar pago de cuota de un préstamo\n[no es la última cuota impaga] /actualizarSaldo()', (470, 28), None),
         ('AlDía', 'EnMora', '4. Validar vencimiento de préstamo\n[venció una cuota impaga]\n/marcarEnMora()', (330, 196), ('dx', -22)),
         ('EnMora', 'AlDía', '3. Registrar pago de cuota\n[era la única vencida]\n/regularizar()', (585, 196), ('dx', 22)),
         ('EnMora', 'EnMora', '3. Registrar pago de cuota\n[quedan otras vencidas]\n/actualizarSaldo()', (296, 338), 'izq'),
         ('AlDía', 'Finalizado', '3. Registrar pago de cuota de un préstamo\n[pagó la última cuota] /finalizar()', (710, 96), None),
         ('EnMora', 'Finalizado', '3. Registrar pago de cuota de un préstamo\n[pagó la última cuota] /finalizar()', (715, 300), None),
         ('EnMora', 'ConAcciónJudicial', '10. Iniciar acción judicial [pasaron 180 días\ndel vencimiento de la primera cuota impaga]\n/iniciarAccionJudicial()', (660, 384), None),
         ('Rechazado', 'F0', '', (0, 0), None), ('Finalizado', 'F1', '', (0, 0), None), ('ConAcciónJudicial', 'F2', '', (0, 0), None)]
    return maquina(E, T, 980, 490, iniciales=[(30, 110, 'Creado', '1. Solicitar préstamo\n/new()', (76, 64))], finales=[(150, 390), (925, 205), (690, 450)])


def maquina_cuota():
    """La que dio la cátedra para Cuota en el 3º parcial de 2026 (mismo dominio CreditIn)."""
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


def clases_creditin():
    C = {
        'PantallaPagoCuota': dict(x=8, y=8, w=185, est='boundary', met=['opcionPagarCuota()', 'habilitarVentana()', 'mostrarPrestamos()', 'solicitarSeleccionPrestamo()', 'tomarSeleccionPrestamo()', 'mostrarCuotas()', 'solicitarSeleccionCuota()', 'tomarSeleccionCuota()', 'mostrarMontoAPagar()', 'solicitarConfirmacion()', 'tomarConfirmacion()', 'informarPagoExitoso()']),
        'GestorPagoCuota': dict(x=250, y=8, w=210, est='control', at=['clienteLogueado', 'prestamosActivos', 'prestamoSeleccionado', 'cuotas', 'cuotaSeleccionada', 'montoAPagar', 'fechaHoraActual'],
                                met=['opcionPagarCuota()', 'buscarClienteLogueado()', 'buscarPrestamosActivos()', 'tomarSeleccionPrestamo()', 'buscarCuotas()', 'ordenarPorVencimiento()', 'tomarSeleccionCuota()', 'validarCuotaProgramada()', 'buscarMontoAPagar()', 'tomarConfirmacion()', 'registrarPagoCuota()', 'buscarEstadoPagada()', 'actualizarSaldo()', 'validarCambioEstadoPrestamo()', 'buscarEstadoFinalizado()', 'getFechaHoraActual()', 'finCU()']),
        'Sesion': dict(x=520, y=8, w=150, at=['fechaHoraInicio', 'fechaHoraFin'], met=['getCliente()']),
        'Cliente': dict(x=760, y=8, w=190, at=['nombre', 'apellido', 'dni', 'mail', 'telefono'], met=['buscarPrestamosActivos()']),
        'Prestamo': dict(x=520, y=190, w=185, at=['numero', 'fechaHoraSolicitud', 'fechaHoraAcreditacion', 'montoOtorgado', 'tasaInteres', 'saldoPendiente'],
                         met=['new()', 'esActivo()', 'getNumero()', 'getSaldoPendiente()', 'getCantidadCuotas()', 'buscarCuotas()', 'actualizarSaldo()', 'tieneCuotasPendientes()', 'finalizar()', 'buscarCambioEstadoActual()', 'crearCambioEstado()', 'acreditar()', 'rechazar()', 'marcarEnMora()', 'regularizar()', 'iniciarAccionJudicial()']),
        'CambioEstado': dict(x=825, y=215, w=155, at=['fechaHoraInicio', 'fechaHoraFin'], met=['esEstadoActual()', 'esActivo()', 'setFechaHoraFin()', 'new()']),
        'Estado': dict(x=825, y=520, w=155, at=['ambito', 'nombre'], met=['esActivo()', 'esProgramada()', 'esPagada()', 'esFinalizado()', 'esAmbitoCuota()', 'esAmbitoPrestamo()']),
        'Cuota': dict(x=250, y=360, w=190, at=['numero', 'fechaVencimiento', 'montoBase', 'diasAtraso'], met=['new()', 'getNumero()', 'getFechaVencimiento()', 'getMontoBase()', 'esProgramada()', 'esPagada()', 'programar()', 'anular()', 'vencer()', 'pagar()', 'marcarIncobrable()', 'setEstado()']),
    }
    A = [('PantallaPagoCuota', 'GestorPagoCuota', 'gestor 1', 'nav'),
         ('GestorPagoCuota', 'Sesion', '', 'dep'), ('GestorPagoCuota', 'Prestamo', '', 'dep'), ('GestorPagoCuota', 'Cuota', '', 'dep'),
         ('GestorPagoCuota', 'Estado', '', 'dep'),
         ('Sesion', 'Cliente', 'cliente 1', 'nav'),
         ('Cliente', 'Prestamo', 'prestamo 0..*', 'nav'),
         ('Prestamo', 'Cuota', 'cuota 1..*', 'comp'),
         ('Prestamo', 'CambioEstado', 'cambioEstado 1..*', 'nav'),
         ('CambioEstado', 'Estado', 'estado 1', 'nav'),
         ('Cuota', 'Estado', 'estado 1', 'nav', (0, 10))]
    return clases(C, A, 990, 690)


def secuencia_creditin():
    P = [('act', 'Cliente', 'actor'), ('pan', ':PantallaPagoCuota', 'boundary'), ('ges', ':GestorPagoCuota', 'control'),
         ('ses', 'actual:Sesion', 'entity'), ('cli', 'logueado:Cliente', 'entity'), ('pre', ':Prestamo', 'entity'),
         ('sel', 'seleccionado:Prestamo', 'entity'), ('ce', ':CambioEstado', 'entity'), ('cea', 'actual:CambioEstado', 'entity'),
         ('nce', 'nuevo:CambioEstado', 'entity'), ('cuo', ':Cuota', 'entity'), ('est', ':Estado', 'entity')]
    M = [('m', 'act', 'pan', 'opcionPagarCuota()'), ('m', 'pan', 'pan', 'habilitarVentana()'), ('m', 'pan', 'ges', 'opcionPagarCuota()'),
         ('m', 'ges', 'ges', 'buscarClienteLogueado()'), ('m', 'ges', 'ses', 'getCliente()'),
         ('m', 'ges', 'ges', 'buscarPrestamosActivos()'), ('m', 'ges', 'cli', 'buscarPrestamosActivos()'),
         ('loop', 'por cada préstamo del cliente', 'cli', 'est'),
         ('m', 'cli', 'pre', 'esActivo()'), ('m', 'pre', 'ce', '*esEstadoActual()'), ('m', 'pre', 'cea', 'esActivo()'), ('m', 'cea', 'est', 'esActivo()'),
         ('opt', 'está al día o en mora', 'cli', 'pre'),
         ('m', 'cli', 'pre', 'getNumero()'), ('m', 'cli', 'pre', 'getSaldoPendiente()'), ('m', 'cli', 'pre', 'getCantidadCuotas()'),
         ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarPrestamos()'), ('m', 'ges', 'pan', 'solicitarSeleccionPrestamo()'),
         ('m', 'act', 'pan', 'tomarSeleccionPrestamo()'), ('m', 'pan', 'ges', 'tomarSeleccionPrestamo()'),
         ('m', 'ges', 'ges', 'buscarCuotas()'), ('m', 'ges', 'sel', 'buscarCuotas()'),
         ('loop', 'por cada cuota del préstamo', 'sel', 'cuo'),
         ('m', 'sel', 'cuo', 'getNumero()'), ('m', 'sel', 'cuo', 'getFechaVencimiento()'), ('m', 'sel', 'cuo', 'getMontoBase()'),
         ('fin',),
         ('m', 'ges', 'ges', 'ordenarPorVencimiento()'), ('m', 'ges', 'pan', 'mostrarCuotas()'), ('m', 'ges', 'pan', 'solicitarSeleccionCuota()'),
         ('m', 'act', 'pan', 'tomarSeleccionCuota()'), ('m', 'pan', 'ges', 'tomarSeleccionCuota()'),
         ('m', 'ges', 'ges', 'validarCuotaProgramada()'), ('m', 'ges', 'cuo', 'esProgramada()'), ('m', 'cuo', 'est', 'esProgramada()'),
         ('m', 'ges', 'ges', 'buscarMontoAPagar()'), ('m', 'ges', 'cuo', 'getMontoBase()'),
         ('m', 'ges', 'pan', 'mostrarMontoAPagar()'), ('m', 'ges', 'pan', 'solicitarConfirmacion()'),
         ('m', 'act', 'pan', 'tomarConfirmacion()'), ('m', 'pan', 'ges', 'tomarConfirmacion()'),
         ('m', 'ges', 'ges', 'registrarPagoCuota()'), ('nota', 'ges', '«include» CU Registrar pago de cuota (paso 11)'),
         ('m', 'ges', 'pan', 'informarPagoExitoso()'),
         ('m', 'ges', 'ges', 'buscarEstadoPagada()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoCuota()'), ('m', 'ges', 'est', 'esPagada()'), ('fin',),
         ('m', 'ges', 'cuo', 'pagar(pagada)'), ('m', 'cuo', 'cuo', 'setEstado(pagada)'),
         ('m', 'ges', 'ges', 'actualizarSaldo()'), ('m', 'ges', 'sel', 'actualizarSaldo(monto)'),
         ('m', 'ges', 'ges', 'validarCambioEstadoPrestamo()'), ('m', 'ges', 'sel', 'tieneCuotasPendientes()'),
         ('loop', 'por cada cuota del préstamo', 'sel', 'est'), ('m', 'sel', 'cuo', 'esPagada()'), ('m', 'cuo', 'est', 'esPagada()'), ('fin',),
         ('m', 'ges', 'ges', 'buscarEstadoFinalizado()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoPrestamo()'), ('m', 'ges', 'est', 'esFinalizado()'), ('fin',),
         ('m', 'ges', 'ges', 'getFechaHoraActual()'),
         ('m', 'ges', 'sel', 'finalizar(fechaHoraActual, finalizado)'),
         ('m', 'sel', 'sel', 'buscarCambioEstadoActual()'), ('m', 'sel', 'ce', '*esEstadoActual()'),
         ('m', 'sel', 'cea', 'setFechaHoraFin(fechaHoraActual)'),
         ('m', 'sel', 'sel', 'crearCambioEstado()'), ('m', 'sel', 'nce', 'new(fechaHoraActual, finalizado)'),
         ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=98, por_hoja=None)


def doc_2026():
    glos = [('Acreditación', 'momento en el cual el cliente puede disponer de los fondos otorgados por el préstamo.'),
            ('Cliente', 'persona que solicita y/o posee uno o más préstamos otorgados por la empresa.'),
            ('Cuota', 'obligación de pago en la que se divide un préstamo, con una fecha de vencimiento y un monto asociado.'),
            ('Mora', 'situación en la que se encuentra un préstamo cuando alguna de sus cuotas no ha sido abonada en término.'),
            ('Préstamo', 'otorgamiento de una suma de dinero a un cliente, quien se compromete a devolverla en cuotas en un período determinado bajo ciertas condiciones financieras.'),
            ('Recargo', 'importe adicional que se genera sobre una cuota vencida.'),
            ('Tasa de interés', 'porcentaje que se aplica sobre el dinero prestado y que el cliente paga como costo por utilizarlo durante un período de tiempo.'),
            ('Tipo de préstamo', 'modalidad de préstamo ofrecida por la empresa que define sus condiciones generales, como tasa de interés, cantidad de cuotas y reglas de mora.')]
    rn = [('Tipos de préstamos', 'Los tipos de préstamo representan las modalidades ofrecidas por la empresa y difieren en sus condiciones financieras y en cómo se gestionan los incumplimientos. CreditIn ofrece préstamos personales, hipotecarios y prendarios, de corto o largo plazo, con diferente cantidad de cuotas habilitadas, tasa de interés y condiciones de mora.'),
          ('Definición de mora', 'Cada tipo de préstamo tiene una única definición de mora, que indica cómo se calculan los recargos según los días de atraso. Varios tipos pueden compartir la misma definición. Puede ser un recargo diario porcentual (por ejemplo, 2 % diario sobre el monto de la cuota: a más atraso, más recargo) o un monto fijo por día (por ejemplo, $500 por cada día que la cuota siga impaga).'),
          ('Solicitud de préstamos', 'Solo los clientes registrados y habilitados pueden solicitar préstamos. Los clientes se registran en la web en cualquier momento, pero no pueden pedir préstamos hasta que se les hace una evaluación de antecedentes financieros; si es exitosa, se los habilita. La habilitación puede verse afectada por incumplimientos en los préstamos que tenga.'),
          ('Acreditación de los préstamos', 'Un cliente puede solicitar un préstamo, momento en el cual el préstamo se considera <b>creado</b>. Se registra la fecha y hora de solicitud y de acreditación, el monto otorgado, la tasa aplicada, el tipo de préstamo y un número único. Al solicitarse, las cuotas quedan <b>pendientes de acreditación</b>. Se registra el monto otorgado y el saldo pendiente (que incluye los intereses por prestar el dinero y los que se generen por incumplimiento); el saldo pendiente se debe conocer en todo momento. Cada cuota tiene número, fecha de vencimiento, monto base y días de atraso; en cada momento está en una situación, que importa al registrar un pago porque puede llevar recargo.'),
          ('Evaluación de un préstamo', 'Un equipo financiero evalúa el historial crediticio del cliente. Si es positivo, el préstamo se acredita en la cuenta bancaria del cliente y queda <b>al día</b>; si no, queda <b>rechazado</b>. Si se aprueba, todas sus cuotas pasan a <b>programadas</b> y se deben pagar hasta el día del vencimiento; si se rechaza, las cuotas quedan <b>anuladas</b>.'),
          ('Información sobre cada préstamo', 'Se debe mantener la situación actual de cada préstamo y <b>un registro de las distintas situaciones</b> por las que pasa a lo largo del tiempo.'),
          ('Préstamos al día y en mora', 'La situación del préstamo depende de sus cuotas: si hay cuotas vencidas está <b>en mora</b>; pagarlas lo regulariza. Está al día cuando ninguna cuota está vencida.'),
          ('Determinación de mora y días de atraso', 'Una cuota está vencida cuando pasa su fecha de vencimiento sin pago. Los días de atraso son la diferencia entre el vencimiento y la fecha actual (vence el 1/6 y se paga el 5/6: 4 días). Todos los días a la medianoche un proceso revisa las cuotas de los préstamos activos y, si el vencimiento es menor a la fecha actual, la pasa a <b>vencida</b>; eso también pasa el préstamo a <b>en mora</b>. Registrado el pago de una cuota (programada o vencida), queda <b>pagada</b>.'),
          ('Cálculo de recargos', 'El recargo de una cuota vencida sale de la definición de mora del tipo de préstamo y de los días de atraso: porcentaje sobre el monto de la cuota o monto fijo. Si es por día, se usa un porcentaje base por día de atraso (2 % diario con 3 días de atraso = 6 % del monto base).'),
          ('Registro de pagos y medios de pago', 'Cada pago corresponde a una única cuota y registra monto, fecha y hora e identificador de operación. Se hace con un único medio de pago habilitado (transferencia, tarjeta…). El monto puede incluir los recargos. Por cada cuota que se paga se genera un pago. <b>Cuando se paga la última cuota, el préstamo se considera finalizado.</b> Solo se paga en días hábiles, de 9 a 20 h.'),
          ('Determinación del saldo del préstamo', 'El saldo pendiente depende de los pagos y de los intereses por deuda. Se actualiza (1) en un proceso automático diario que revisa los préstamos activos y su mora, y (2) cada vez que se registra un pago. Cuando todas las cuotas están pagas, el préstamo queda finalizado. Ejemplo: se otorgan $100 000, el total a devolver es $110 000 y se pagaron $40 000 → saldo $70 000.'),
          ('Deudores incobrables', 'Si pasados 180 días del vencimiento de la primera cuota de un préstamo esta no se pagó, la empresa inicia acciones judiciales: el préstamo en mora pasa a <b>con acción judicial</b> y cada una de sus cuotas (programadas o vencidas) pasa a <b>incobrable</b>.')]
    cu = tabla_cu(['<b>Caso de uso:</b> Registrar pago de cuota de un préstamo · <b>Número:</b> 3 · <b>Escenario:</b> pago de cuota programada de un préstamo al día',
                   'Prioridad: Útil · Categoría: Esencial · Complejidad: Mediano · Actor principal: Cliente · Actor secundario: no aplica · Tipo: Concreto',
                   '<b>Objetivo:</b> registrar el pago de una o más cuotas de un préstamo.'],
                  ['<b>Cliente:</b> selecciona la opción de pago de una cuota.',
                   '<b>Sistema:</b> obtiene los préstamos activos del cliente logueado y muestra de cada uno su número, saldo pendiente y cantidad de cuotas. Ver observación 1.',
                   '<b>Cliente:</b> selecciona un préstamo.',
                   '<b>Sistema:</b> busca y muestra las cuotas del préstamo (número, fecha de vencimiento y monto base), ordenadas por fecha de vencimiento ascendente.',
                   '<b>Sistema:</b> solicita que se seleccione la o las cuotas que se desean pagar.',
                   '<b>Cliente:</b> selecciona una cuota.',
                   '<b>Sistema:</b> obtiene el estado de la cuota seleccionada y la cuota está en estado <b>programada</b>.',
                   '<b>Sistema:</b> muestra el monto a abonar, que corresponde al monto base de la cuota.',
                   '<b>Sistema:</b> solicita confirmación al cliente.',
                   '<b>Cliente:</b> confirma el pago de la cuota.',
                   '<b>Sistema:</b> llama al caso de uso <i>Registrar pago de cuota</i> para realizar el pago, enviando el monto a pagar. Informa la ejecución exitosa del caso de uso.',
                   '<b>Sistema:</b> actualiza el estado de la cuota a <b>pagada</b> y actualiza el saldo pendiente del préstamo.',
                   '<b>Sistema:</b> para validar si el préstamo cambia de estado busca si posee cuotas pendientes de pago y no posee más cuotas por pagar. Actualiza el estado del préstamo a <b>finalizado</b>. Fin del caso de uso.'],
                  ['El cliente no tiene préstamos activos.', 'El estado de la cuota es vencida.', 'El cliente no confirma el pago.', 'El caso de uso <i>Registrar pago de cuota</i> falla.',
                   'La cuota no es la última en mora. El préstamo no cambia de estado.', 'La cuota es la única en mora. El préstamo pasa a estado al día.',
                   'La cuota no es la última impaga. El préstamo no cambia de estado.', 'La cuota no está en un estado válido para pagar.'],
                  ['Se considera que un préstamo está activo en tanto esté al día o en mora.'])
    figura_q6 = ("<div class='svg' style='margin:4pt 0'>" + clases({
        'GestorPlanDePago': dict(x=4, y=4, w=130, est='control'), 'Prestamo': dict(x=190, y=4, w=110),
        'PlanDePago': dict(x=380, y=4, w=110), 'DetallePlanPago': dict(x=570, y=4, w=130)},
        [('GestorPlanDePago', 'Prestamo', '', 'dep'), ('Prestamo', 'PlanDePago', 'planDePago 0..1', 'nav'), ('PlanDePago', 'DetallePlanPago', 'detallePlan 1..*', 'agr')], 710, 60) + '</div>')
    figura_q4 = ("<div class='svg' style='margin:4pt 0'>" + maquina(
        {'PteAprobacion': (150, 50), 'Aprobado': (560, 50), 'Rechazado': (150, 170), 'Vigente': (560, 170), 'Abandonado': (330, 250), 'Finalizado': (560, 300)},
        [('PteAprobacion', 'Aprobado', '/autorizar()', (350, 40), None), ('PteAprobacion', 'Rechazado', '/rechazar()', (110, 115), None),
         ('Aprobado', 'Abandonado', '[60 días o más desde FechaAprobación\n// pagó primera cuota = NO] /controlarVigencia()', (330, 120), None),
         ('Aprobado', 'Vigente', '[es la primera cuota del\nplan de pago = SÍ] /pagarCuotaPP()', (700, 105), None),
         ('Vigente', 'Vigente', '[es la última cuota = NO]\n/pagarCuotaPP()', (760, 195), 'derecha'),
         ('Vigente', 'Abandonado', '[60 días o más desde fecha último\npago de cuota] /abandonar()', (480, 235), None),
         ('Vigente', 'Finalizado', '[es la última cuota del\nplan de pago = SÍ] /pagarCuotaPP()', (700, 245), None),
         ('Rechazado', 'F0', '', (0, 0), None), ('Abandonado', 'F0', '', (0, 0), None), ('Finalizado', 'F0', '', (0, 0), None)],
        850, 330, iniciales=[(30, 50, 'PteAprobacion', '/new()', (52, 40))], finales=[(150, 300)]) + '</div>')
    preguntas = [
        mc(1, '¿Cuál/es diagrama/s de UML 2.0 es/son más adecuado/s para modelar la situación descripta a continuación? <i>Es necesario mantener abstracciones como Cliente, Préstamo, Cuota, TipoPrestamo y DefinicionMora, con sus atributos, responsabilidades y relaciones.</i>',
           ['Diagrama de casos de uso', 'Diagrama de secuencia', 'Diagrama de actividad', 'Diagrama de clases', 'Diagrama de componentes'], ['D'],
           'Abstracciones con atributos, responsabilidades (métodos) y relaciones es exactamente lo que muestra un diagrama de clases (estructura estática). Secuencia muestra mensajes en el tiempo; actividad, flujos; componentes, la organización física del software.'),
        mc(2, 'Durante el análisis se construyen distintas vistas y modelos utilizando diagramas de UML. ¿Qué afirmaciones reflejan correctamente la relación entre los conceptos vista, modelo y diagrama para UML y el PUD?',
           ['Con los diagramas de UML se construyen vistas que integran un modelo.', 'Distintas vistas pueden describir el mismo elemento desde perspectivas diferentes.', 'Un diagrama incompleto invalida todo el modelo de análisis.', 'Con un mismo diagrama se pueden construir vistas diferentes según la necesidad.', 'Cada workflow se asocia con un único diagrama UML.'], ['A', 'B', 'D'],
           'Un modelo es la simplificación completa del sistema desde un punto de vista; se arma con vistas, y cada vista se dibuja con uno o más diagramas. Una misma clase aparece en la vista estática y en la dinámica (B), y el mismo tipo de diagrama sirve para vistas distintas (el de clases sirve para el dominio y para la vista estática de una realización, D). Un diagrama puede estar incompleto: los modelos se completan iteración a iteración (C es falsa). Cada workflow usa varios diagramas (E es falsa).'),
        mc(3, '¿Cuáles de los siguientes son artefactos contenidos en el Modelo de Análisis?',
           ['Realizaciones de casos de uso de análisis.', 'Código fuente del sistema.', 'Clases de análisis.', 'Paquetes de análisis.', 'Scripts de base de datos.'], ['A', 'C', 'D'],
           'Los artefactos del modelo de análisis son: clases de análisis, realizaciones de casos de uso–análisis, paquetes del análisis y la descripción de la arquitectura (vista del modelo de análisis). Código fuente y scripts son de implementación.'),
        mc(4, 'Dada la máquina de estados de la clase PlanDePago, indique la o las reglas de negocio que justifican las transiciones modeladas:',
           ['Si no se paga la primera cuota de un Plan de Pago aprobado dentro de los 60 días de la fecha de aprobación, ese Plan de Pago se considera abandonado.',
            'Si pasan 60 días o más y no se registra el pago de una cuota de un plan de pago vigente, este se considera abandonado.',
            'Al registrarse el cobro de la primera cuota el plan de pago pasa a estar vigente.',
            'Al registrarse el cobro de la última cuota el PlanDePago pasa a estar finalizado.',
            'Al registrarse el cobro de la última cuota del PlanDePago, esto provoca que el Préstamo pase a estar finalizado.'], ['A', 'B', 'C', 'D'],
           'Cada una de A a D es una transición del dibujo: Aprobado → Abandonado (A), Vigente → Abandonado (B), Aprobado → Vigente con la primera cuota (C) y Vigente → Finalizado con la última (D). E habla del Préstamo: la máquina de estados es de una sola clase y no muestra qué le pasa a otra.', figura_q4),
        mc(5, '¿Cuál de las siguientes afirmaciones se corresponde con el propósito del flujo de trabajo de análisis?',
           ['Permite una especificación más precisa de los requerimientos.', 'Se describe usando el lenguaje del desarrollador.', 'Obtiene una comprensión profunda de aspectos relacionados con requerimientos no funcionales y restricciones del entorno de implementación.', 'Captura interfaces entre subsistemas.', 'Crea una abstracción de la implementación del sistema.'], ['A', 'B'],
           'Según el PUD, el modelo de análisis da una especificación más precisa de los requerimientos que el modelo de casos de uso y se describe con el lenguaje del desarrollador (puede ser más formal). C, D y E son propósitos del <b>diseño</b>: entender requerimientos no funcionales y restricciones de la implementación, capturar interfaces entre subsistemas y crear una abstracción sin costuras de la implementación.'),
        mc(6, 'Al modelar la realización de análisis del caso de uso Generar Plan de Pago, y teniendo en cuenta la vista parcial de la estructura que se presenta, indique cómo distribuiría las responsabilidades en las clases para respetar los patrones GRASP de análisis:',
           ['PlanDePago debe crear sus DetallePlanPago.', 'El GestorPlanPago debe crear el PlanDePago y los DetallePlanPago.', 'El Préstamo debe crear el PlanDePago.', 'El Préstamo debe crear el PlanDePago y los DetallePlanPago.', 'El GestorPlanPago tiene la responsabilidad de obtener el Préstamo para el que se generará el PlanDePago.'], ['A', 'C', 'E'],
           '<b>Creador</b>: crea quien contiene o agrega al objeto, o quien lo registra. PlanDePago agrega sus DetallePlanPago (A) y Préstamo tiene la asociación con PlanDePago (C). Que el gestor cree todo (B) o que Préstamo cree los detalles (D) acopla clases que no se conocen directamente (<b>bajo acoplamiento</b>). El gestor es el <b>controlador</b>: coordina, por eso busca el Préstamo y le delega la creación (E).', figura_q6)]
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 1º parcial</small><h1>Parcial del 30/05/2026 · CreditIn, resuelto</h1>
    <p>Gestión de préstamos: las 6 preguntas de opción múltiple con la respuesta y el porqué, el enunciado completo y la resolución del práctico</p></div>
    <div class="enun"><b class="t">Cómo es el parcial</b>
    <p><span class="chip">Parte 1 · 30 pts</span> seis preguntas de opción múltiple, 5 puntos cada una. Pueden tener una o más respuestas correctas: con todas las correctas son 5 puntos; si elegís solo algunas correctas suma 1 punto por cada una; <b>si marcás alguna incorrecta, la pregunta vale 0</b>, aunque hayas marcado también las correctas.</p>
    <p><span class="chip">Parte 2 · 70 pts</span> aplicación práctica sobre el dominio CreditIn. La interpretación de la consigna y de las preguntas es parte de lo que se evalúa.</p>
    <p class="tip">La consigna exacta del práctico no quedó en las fotos. En 2025 fue: 1) máquina de estados de una clase (18 pts), 2) vista de análisis con las clases necesarias para el escenario y la máquina (25 pts) y 3) diagrama de secuencia del escenario (27 pts). Acá se resuelve eso mismo: la máquina de estados de <b>Préstamo</b> (y la de <b>Cuota</b>, por si era esa), la vista de análisis y la secuencia del escenario «Pago de cuota programada de un préstamo al día».</p></div>
    <h2>Parte 1 · Preguntas de opción múltiple</h2>{''.join(preguntas)}
    <h2>Parte 2 · Enunciado: CreditIn – Sistema de Gestión de Préstamos</h2>
    <h3>Glosario</h3><ul class="glos">{''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in glos)}</ul>
    <h3>Descripción del caso de estudio</h3>
    <p>Una empresa financiera llamada CreditIn, dedicada al otorgamiento de préstamos, requiere un sistema que permita gestionar las operaciones crediticias con sus clientes: el registro de préstamos, la administración de sus condiciones de pago, el seguimiento de cuotas y el control de pagos, contemplando el cálculo de recargos por mora.</p>
    <p>La operatoria se basa en clientes previamente registrados. De cada cliente se guardan nombre, apellido, documento, correo electrónico y teléfono. Un mismo cliente puede tener varios préstamos a lo largo del tiempo y al mismo tiempo.</p>
    <p><b>Préstamos.</b> Un préstamo es el otorgamiento de una suma de dinero a un cliente, que se compromete a devolverla en cuotas bajo ciertas condiciones. Cada préstamo está formado por un conjunto de cuotas, según su tipo de préstamo; las cuotas son las obligaciones de pago en las que se divide.</p>
    <p><b>Mora.</b> Ante el incumplimiento, el sistema calcula recargos por mora. Según el tipo de préstamo hay una definición de mora que establece cómo se calculan los recargos según los días de atraso de una cuota, y si el recargo es porcentual o fijo. Con esa definición el sistema determina el recargo de una cuota vencida.</p>
    <p><b>Pago de cuotas.</b> El sistema registra los pagos de los clientes sobre las cuotas. Cada pago corresponde a una única cuota y se hace con un único medio de pago previamente definido (transferencia, tarjeta…). Cada medio de pago tiene un indicador de si está habilitado.</p>
    <h3>Reglas de negocio</h3>{tabla_rn(rn)}
    <h3>Descripción del caso de uso</h3>{cu}
    <h2>Resolución del práctico</h2>
    <h3>Antes de dibujar: qué sale de cada regla</h3>
    <ul>
      <li><b>Préstamo</b> necesita historial («mantener la situación actual y un registro de las distintas situaciones»): va con <b>CambioEstado</b> (fechaHoraInicio, fechaHoraFin y su Estado). El estado actual es el CambioEstado sin fechaHoraFin.</li>
      <li><b>Cuota</b> solo necesita la situación actual («en cada momento está en una situación»): alcanza con una asociación directa a <b>Estado</b>.</li>
      <li>Estados del préstamo: Creado, AlDía, EnMora, Finalizado, Rechazado y ConAcciónJudicial. Estados de la cuota: PendienteDeAcreditación, Programada, Vencida, Pagada, Anulada e Incobrable.</li>
      <li>El escenario es el flujo principal: cuota <b>programada</b> de un préstamo <b>al día</b> que además es la última, así que el préstamo termina <b>finalizado</b>. No hay recargos, así que TipoPrestamo, DefinicionMora, Pago y MedioPago no hacen falta en la vista: el pago lo registra el caso de uso incluido.</li>
    </ul>
    <div class="porque"><b>GRASP aplicados.</b> <b>Controlador:</b> GestorPagoCuota recibe los eventos de la pantalla y coordina. <b>Experto:</b> cada objeto responde sobre lo suyo (el préstamo sabe si está activo preguntándole a su CambioEstado actual; la cuota sabe su estado). <b>Creador:</b> el préstamo crea su nuevo CambioEstado porque los contiene. <b>Bajo acoplamiento:</b> el gestor no navega hasta el CambioEstado ni las cuotas de cada préstamo: se lo pide al préstamo.</div>
    {hoja_diagrama('1 · Máquina de estados de la clase Préstamo', maquina_prestamo(), '<p>Cada transición dice qué caso de uso la dispara (con el número que usa la cátedra), la condición y el método: <i>«3. Registrar pago de cuota de un préstamo [pagó la última cuota] /finalizar()»</i>. <i>finalizar()</i> y <i>actualizarSaldo()</i> son los mismos mensajes que recibe el préstamo en la secuencia. Las autotransiciones son los pagos que no cambian el estado (flujos alternativos A5 y A7).</p>')}
    {hoja_diagrama('1 bis · Máquina de estados de la clase Cuota', maquina_cuota(), '<p>Por si la consigna pedía la de Cuota. Es la que dio la cátedra para este mismo dominio en el 3º parcial de 2026: la evaluación del préstamo programa o anula las cuotas, la validación diaria las vence, el pago las deja pagadas y la acción judicial las vuelve incobrables.</p>')}
    {hoja_diagrama('2 · Vista de análisis (estructura) para el escenario', clases_creditin(), '<p>Solo las clases que usa el escenario. Los métodos de cada clase son los mensajes que recibe en la secuencia; las flechas punteadas son dependencias del gestor, que usa esos objetos sin guardarlos como asociación.</p>')}
    """
    h += hoja_larga('3 · Diagrama de secuencia: pago de cuota programada de un préstamo al día', secuencia_creditin()[0])
    return h


# ───────────────────────── 1º parcial 17/05/2025 · Cajas de seguridad ─────────────────────────
def maquina_caja():
    # El enunciado solo numera el CU 30; los otros casos de uso van con su nombre.
    E = {'Disponible': (170, 280), 'AsignadaAContrato': (430, 110), 'AsignadaAlCliente': (720, 280), 'ConAccesoForzado': (445, 280),
         'Inactiva': (960, 280), 'Vacía': (960, 110), 'Bloqueada': (720, 460), 'Embargada': (445, 460), 'NoDisponible': (150, 460), 'DeBaja': (150, 570)}
    T = [('Disponible', 'AsignadaAContrato', 'Registrar contrato\n/asignarAContrato()', (236, 176), None),
         ('AsignadaAContrato', 'AsignadaAlCliente', 'Controlar inicio de vigencia\n[se cumple el inicio del\ncontrato firmado] /asignarAlCliente()', (690, 156), None),
         ('AsignadaAlCliente', 'ConAccesoForzado', '30. Registrar solicitud de\nacceso forzado\n/registrarAccesoForzado()', (583, 238), None),
         ('ConAccesoForzado', 'Disponible', 'Registrar fin del\nprocedimiento legal\n/finalizarAccesoForzado()', (300, 238), None),
         ('AsignadaAlCliente', 'Inactiva', 'Controlar vencimiento\nde contratos o Registrar\ncancelación /inactivar()', (845, 238), None),
         ('Inactiva', 'Vacía', 'Registrar\ndeclaración de\nvaciamiento\n/vaciar()', (1060, 180), None),
         ('Vacía', 'Disponible', 'Habilitar caja para alquiler /disponibilizar()', (565, 28), [(960, 40), (170, 40)]),
         ('AsignadaAlCliente', 'Bloqueada', 'Controlar pagos de contratos\n[pasó un mes del vencimiento\nsin pagar] /bloquear()', (590, 372), ('dx', -22)),
         ('Bloqueada', 'AsignadaAlCliente', 'Registrar pago de deuda\n[el cliente regulariza]\n/desbloquear()', (840, 372), ('dx', 22)),
         ('Bloqueada', 'Embargada', 'Controlar pagos de contratos\n[3 meses sin regularizar] /embargar()', (583, 500), None),
         ('Embargada', 'Disponible', 'Registrar pago de deuda\n[se saldó la deuda]\n/disponibilizar()', (395, 352), None),
         ('Disponible', 'NoDisponible', 'Registrar\ndaño de caja\n/registrarDaño()', (58, 362), ('dx', -22)),
         ('NoDisponible', 'Disponible', 'Registrar\nreparación [se\nreparó] /reparar()', (240, 362), ('dx', 22)),
         ('NoDisponible', 'DeBaja', 'Registrar reparación\n[no se pudo reparar]\n/darDeBaja()', (64, 510), None),
         ('DeBaja', 'F0', '', (0, 0), None)]
    return maquina(E, T, 1120, 610, iniciales=[(40, 280, 'Disponible', 'Registrar caja\n/new()', (66, 254))], finales=[(300, 570)])


def clases_caja():
    C = {
        'PantallaAccesoForzado': dict(x=6, y=6, w=185, est='boundary', met=['opcionRegistrarAccesoForzado()', 'habilitarVentana()', 'mostrarMotivos()', 'solicitarSeleccionMotivo()', 'tomarSeleccionMotivo()', 'solicitarDNI()', 'tomarDNI()', 'mostrarDatosCliente()', 'solicitarConfirmacionDatos()', 'tomarConfirmacionDatos()', 'mostrarContratos()', 'solicitarSeleccionContratos()', 'tomarSeleccionContratos()', 'solicitarConfirmacionSolicitud()', 'tomarConfirmacionSolicitud()']),
        'GestorAccesoForzado': dict(x=240, y=6, w=215, est='control', at=['motivos', 'motivoSeleccionado', 'dni', 'cliente', 'contratosVigentes', 'contratosSeleccionados', 'estadoContrato', 'estadoCaja', 'fechaHoraActual', 'responsable'],
                                    met=['opcionRegistrarAccesoForzado()', 'buscarMotivos()', 'tomarSeleccionMotivo()', 'tomarDNI()', 'buscarCliente()', 'validarTitular()', 'tomarConfirmacionDatos()', 'buscarContratosVigentes()', 'tomarSeleccionContratos()', 'tomarConfirmacionSolicitud()', 'getFechaHoraActual()', 'buscarResponsable()', 'buscarEstadosConAccesoForzado()', 'registrarSolicitud()', 'actualizarEstadoContratos()', 'finCU()']),
        'Sesion': dict(x=480, y=6, w=130, at=['fechaHoraInicio', 'fechaHoraFin'], met=['getUsuario()']),
        'Usuario': dict(x=680, y=6, w=120, at=['nombre', 'contraseña']),
        'TipoAccesoForzado': dict(x=14, y=470, w=150, at=['nombre', 'descripcion'], met=['getNombre()']),
        'Cliente': dict(x=840, y=6, w=150, at=['nombre', 'apellido', 'dni', 'mail', 'telefono'], met=['esTuDNI()', 'getNombre()', 'getApellido()', 'getDNI()']),
        'SolicitudAccesoForzado': dict(x=14, y=370, w=175, at=['fechaHoraRegistro'], met=['new()']),
        'Contrato': dict(x=520, y=250, w=185, at=['numero', 'fechaInicioVigencia', 'fechaFinVigencia', 'monto'], met=['esTitular()', 'esVigente()', 'getNumero()', 'getFechasVigencia()', 'getNumeroCaja()', 'registrarAccesoForzado()', 'buscarCambioEstadoActual()', 'crearCambioEstado()']),
        'CambioEstado': dict(x=825, y=262, w=165, at=['fechaHoraInicio', 'fechaHoraFin'], met=['esEstadoActual()', 'esVigente()', 'setFechaHoraFin()', 'new()']),
        'Estado': dict(x=825, y=462, w=165, at=['ambito', 'nombre'], met=['esVigente()', 'esAmbitoContrato()', 'esAmbitoCaja()', 'esConAccesoForzado()']),
        'CajaDeSeguridad': dict(x=270, y=420, w=190, at=['numero', 'fila', 'columna'], met=['new()', 'getNumero()', 'asignarAContrato()', 'asignarAlCliente()', 'registrarAccesoForzado()', 'finalizarAccesoForzado()', 'inactivar()', 'vaciar()', 'disponibilizar()', 'bloquear()', 'desbloquear()', 'embargar()', 'registrarDaño()', 'reparar()', 'darDeBaja()', 'setEstado()']),
    }
    A = [('PantallaAccesoForzado', 'GestorAccesoForzado', 'gestor 1', 'nav'),
         ('GestorAccesoForzado', 'Sesion', '', 'dep'), ('GestorAccesoForzado', 'Cliente', '', 'dep'), ('GestorAccesoForzado', 'Contrato', '', 'dep'),
         ('GestorAccesoForzado', 'SolicitudAccesoForzado', '', 'dep'),
         ('Sesion', 'Usuario', 'usuario 1', 'nav'),
         ('Contrato', 'Cliente', 'titular 1..*', 'nav'),
         ('Contrato', 'CajaDeSeguridad', 'caja 1', 'nav'),
         ('Contrato', 'CambioEstado', 'cambioEstado 1..*', 'nav'),
         ('CambioEstado', 'Estado', 'estado 1', 'nav'),
         ('CambioEstado', 'Usuario', 'responsable 1', 'nav', (-10, 60)),
         ('CajaDeSeguridad', 'Estado', 'estado 1', 'nav', (0, 14)),
         ('SolicitudAccesoForzado', 'TipoAccesoForzado', 'motivo 1', 'nav'),
         ('SolicitudAccesoForzado', 'Contrato', 'contrato 1..*', 'nav')]
    return clases(C, A, 1000, 700)


def secuencia_caja():
    P = [('ra', 'RA', 'actor'), ('pan', ':PantallaAccesoForzado', 'boundary'), ('ges', ':GestorAccesoForzado', 'control'),
         ('ses', 'actual:Sesion', 'entity'), ('tip', ':TipoAccesoForzado', 'entity'), ('cli', ':Cliente', 'entity'),
         ('con', ':Contrato', 'entity'), ('ce', ':CambioEstado', 'entity'), ('cea', 'actual:CambioEstado', 'entity'),
         ('nce', 'nuevo:CambioEstado', 'entity'), ('est', ':Estado', 'entity'), ('caja', ':CajaDeSeguridad', 'entity'),
         ('sol', 'nueva:SolicitudAF', 'entity')]
    M = [('m', 'ra', 'pan', 'opcionRegistrarAccesoForzado()'), ('m', 'pan', 'pan', 'habilitarVentana()'),
         ('m', 'pan', 'ges', 'opcionRegistrarAccesoForzado()'),
         ('m', 'ges', 'ges', 'buscarMotivos()'),
         ('loop', 'por cada tipo de acceso forzado', 'ges', 'tip'), ('m', 'ges', 'tip', 'getNombre()'), ('fin',),
         ('m', 'ges', 'pan', 'mostrarMotivos()'), ('m', 'ges', 'pan', 'solicitarSeleccionMotivo()'),
         ('m', 'ra', 'pan', 'tomarSeleccionMotivo()'), ('m', 'pan', 'ges', 'tomarSeleccionMotivo()'),
         ('m', 'ges', 'pan', 'solicitarDNI()'), ('m', 'ra', 'pan', 'tomarDNI()'), ('m', 'pan', 'ges', 'tomarDNI()'),
         ('m', 'ges', 'ges', 'buscarCliente()'),
         ('loop', 'mientras no encuentre al cliente', 'ges', 'cli'), ('m', 'ges', 'cli', 'esTuDNI(dni)'), ('fin',),
         ('m', 'ges', 'ges', 'validarTitular()'),
         ('loop', 'hasta encontrar un contrato donde sea titular', 'ges', 'con'), ('m', 'ges', 'con', 'esTitular(cliente)'), ('fin',),
         ('m', 'ges', 'cli', 'getNombre()'), ('m', 'ges', 'cli', 'getApellido()'), ('m', 'ges', 'cli', 'getDNI()'),
         ('m', 'ges', 'pan', 'mostrarDatosCliente()'), ('m', 'ges', 'pan', 'solicitarConfirmacionDatos()'),
         ('m', 'ra', 'pan', 'tomarConfirmacionDatos()'), ('m', 'pan', 'ges', 'tomarConfirmacionDatos()'),
         ('m', 'ges', 'ges', 'buscarContratosVigentes()'),
         ('loop', 'por cada contrato', 'ges', 'caja'),
         ('m', 'ges', 'con', 'esTitular(cliente)'), ('m', 'ges', 'con', 'esVigente()'), ('m', 'con', 'ce', '*esEstadoActual()'),
         ('m', 'con', 'cea', 'esVigente()'), ('m', 'cea', 'est', 'esVigente()'),
         ('opt', 'es titular y el contrato está vigente', 'ges', 'caja'),
         ('m', 'ges', 'con', 'getNumero()'), ('m', 'ges', 'con', 'getFechasVigencia()'), ('m', 'ges', 'con', 'getNumeroCaja()'), ('m', 'con', 'caja', 'getNumero()'),
         ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarContratos()'), ('m', 'ges', 'pan', 'solicitarSeleccionContratos()'),
         ('m', 'ra', 'pan', 'tomarSeleccionContratos()'), ('m', 'pan', 'ges', 'tomarSeleccionContratos()'),
         ('m', 'ges', 'pan', 'solicitarConfirmacionSolicitud()'), ('m', 'ra', 'pan', 'tomarConfirmacionSolicitud()'), ('m', 'pan', 'ges', 'tomarConfirmacionSolicitud()'),
         ('m', 'ges', 'ges', 'getFechaHoraActual()'),
         ('m', 'ges', 'ges', 'buscarResponsable()'), ('m', 'ges', 'ses', 'getUsuario()'),
         ('m', 'ges', 'ges', 'buscarEstadosConAccesoForzado()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoContrato()'), ('m', 'ges', 'est', 'esAmbitoCaja()'), ('m', 'ges', 'est', 'esConAccesoForzado()'), ('fin',),
         ('m', 'ges', 'ges', 'registrarSolicitud()'), ('m', 'ges', 'sol', 'new(fechaHora, motivo, cliente, contratos, responsable)'),
         ('m', 'ges', 'ges', 'actualizarEstadoContratos()'),
         ('loop', 'por cada contrato seleccionado', 'ges', 'caja'),
         ('m', 'ges', 'con', 'registrarAccesoForzado(fechaHora, estadoContrato, estadoCaja, responsable)'),
         ('m', 'con', 'con', 'buscarCambioEstadoActual()'), ('m', 'con', 'ce', '*esEstadoActual()'), ('m', 'con', 'cea', 'setFechaHoraFin(fechaHora)'),
         ('m', 'con', 'con', 'crearCambioEstado()'), ('m', 'con', 'nce', 'new(fechaHora, estadoContrato, responsable)'),
         ('m', 'con', 'caja', 'registrarAccesoForzado(estadoCaja)'), ('m', 'caja', 'caja', 'setEstado(conAccesoForzado)'),
         ('fin',),
         ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=96, por_hoja=None)


def doc_2025():
    glos = [('Caja de seguridad', 'contenedor seguro que se alquila para guardar artículos importantes (documentos, joyas y otros objetos de valor), diseñado para proteger contra robos y desastres.'),
            ('Brazo robótico', 'mecanismo mecánico programable que simula las funciones de un brazo humano.'),
            ('Bóveda', 'construcción segura que guarda las cajas de seguridad y protege su contenido contra robo, uso no autorizado, incendios y desastres.'),
            ('Datos biométricos', 'características físicas o de comportamiento únicas de una persona usadas para identificarla: huellas, rostro, iris.'),
            ('Reconocimiento facial / huellas / lectura de iris', 'métodos para identificar o verificar a una persona por su rostro, sus huellas dactilares o los patrones de su iris.'),
            ('Puertas esclusas', 'dos puertas combinadas que aíslan un área; un sistema automatizado evita que se abran las dos a la vez.'),
            ('Acceso forzado', 'abrir una caja de seguridad sin el consentimiento o la presencia del titular, por falta de pago, incumplimiento o fallecimiento, siguiendo un procedimiento legal que puede incluir avisar al cliente y la intervención de un escribano.')]
    rn = [('1. Tipos de cajas de seguridad', 'Los tipos tienen un precio diferenciado según su tamaño. La empresa trabaja con 4 tipos.'),
          ('2. Personas autorizadas', 'Una caja puede tener hasta 6 personas autorizadas, con rol de titular o de autorizada: son las únicas que pueden acceder. Una persona puede ser titular en una caja y autorizada en otra. Los titulares firman el contrato y aceptan sus derechos y obligaciones; los autorizados figuran en el contrato pero no lo firman.'),
          ('3. Creación del contrato', 'Se confecciona un contrato por cada caja que un cliente quiere contratar. Al crearse, la caja pasa a <b>Asignada a Contrato</b>.'),
          ('4. Validación del contrato', 'Los titulares revisan el contrato y validan sus datos antes de firmarlo.'),
          ('5. Firma del contrato', 'La empresa organiza una reunión con los titulares para firmar el contrato ya validado.'),
          ('6. Vigencia del contrato', 'Un contrato solo puede estar vigente si fue firmado. Entra en vigencia cuando se cumple su fecha de inicio, y en ese momento la caja pasa a <b>Asignada al Cliente</b>.'),
          ('7. Acceso a una caja', 'Para llegar al despacho donde se entrega la caja el cliente cruza anillos de seguridad (puerta esclusa con reconocimiento facial, puerta con iris). Ante cualquier falla se le restringe el acceso y se lo hace salir. En el despacho una consola pide DNI y PIN. Para el acceso concurrente se piden DNI y PIN de cada persona; siempre se usa una sola llave.'),
          ('8. Acceso forzado a una caja', 'A una caja con contrato vigente se puede acceder por la fuerza por <b>fallecimiento</b> del titular, <b>orden judicial</b> o <b>catástrofe natural</b>. Siempre se sigue un procedimiento legal que depende del tipo de acceso forzado y se documenta. Cuando termina el procedimiento, la caja queda <b>disponible</b> para alquilarse y el contrato se da de baja.'),
          ('9. Renovación / vencimiento', 'Diez días antes del vencimiento se avisa por e-mail a los titulares para renovar. Si se renueva, se actualizan las fechas y el contrato sigue vigente; si no, a las 0 h del día siguiente al vencimiento queda finalizado automáticamente.'),
          ('10. Vaciamiento', 'Al menos un titular firma una declaración de vaciamiento (retiró todo). Al finalizar un contrato la caja pasa a <b>Inactiva</b>; cuando el cliente presenta la declaración, estando inactiva, pasa a <b>Vacía</b>.'),
          ('11. Cobros y deudas', 'Al cumplirse un mes del vencimiento de la cuota sin pago se avisa al cliente: el contrato pasa a <b>con deuda</b> y la caja queda <b>bloqueada</b>. Si regulariza, el contrato vuelve a vigente y la caja se puede usar. Si pasan 3 meses sin regularizar, la empresa puede <b>embargar</b> la caja y cobrar con lo que contiene. Cuando la deuda queda saldada, el contrato se da de baja y la caja vuelve a estar disponible.'),
          ('12. Cancelación del contrato', 'Para cancelar: el contrato no tiene deuda (está vigente), pasó al menos la mitad del período (6 meses), está la declaración de vaciamiento y las solicitudes de cancelación de todos los titulares. Con eso se cancela el contrato y la caja queda disponible.'),
          ('13. Daño en una caja', 'Si una caja se daña pasa a <b>No Disponible</b> y va a reparación. Si se repara vuelve a <b>Disponible</b>; si no, queda <b>de baja</b> y se reemplaza.'),
          ('14. Trazabilidad del contrato', 'Se debe guardar <b>fecha, hora y responsable</b> de cada cambio de estado del contrato.')]
    cu = tabla_cu(['<b>Caso de uso:</b> Registrar solicitud de acceso forzado a cajas de seguridad · <b>ID:</b> 30 · <b>Flujo:</b> por orden judicial',
                   'Prioridad: Esencial · Categoría: Esencial · Complejidad: Mediano · Actor principal: Responsable Administrativo (RA) · Actor secundario: N/A · Tipo: Concreto',
                   '<b>Objetivo:</b> crear una solicitud de acceso forzado a una caja de seguridad de un cliente.'],
                  ['<b>RA:</b> selecciona la opción Registrar solicitud de acceso forzado a cajas de seguridad.',
                   '<b>Sistema:</b> pide que se seleccione el motivo del acceso forzado (ver observación 2).', '<b>RA:</b> selecciona el motivo «Orden judicial».',
                   '<b>Sistema:</b> pide el DNI de la persona referida en la orden judicial.', '<b>RA:</b> ingresa el DNI del cliente.',
                   '<b>Sistema:</b> busca los datos del cliente, valida que sea titular en algún contrato (al menos uno), muestra sus datos y pide confirmar que corresponden con la orden judicial.',
                   '<b>RA:</b> confirma los datos.',
                   '<b>Sistema:</b> busca y muestra los contratos vigentes del cliente en los que es titular (número, fecha de vigencia y número de caja asociada) y encuentra al menos uno.',
                   '<b>Sistema:</b> pide que se seleccione el o los contratos de las cajas indicadas en la orden judicial.', '<b>RA:</b> selecciona los contratos.',
                   '<b>Sistema:</b> pide confirmación de la creación de la solicitud.', '<b>RA:</b> confirma.',
                   '<b>Sistema:</b> registra la solicitud de acceso forzado y pasa el o los contratos a «ConAccesoForzado», registrando fecha y hora y el responsable (usuario logueado). Pasa a «ConAccesoForzado» cada caja asociada. Fin del caso de uso.'],
                  ['No se encuentran datos de cliente para el DNI.', 'No se confirman los datos del cliente.', 'No hay contratos vigentes para ese DNI.', 'No se confirma la solicitud.', 'El motivo es Fallecimiento.', 'El motivo es Catástrofe natural.'],
                  ['El RA puede cancelar en cualquier momento antes de confirmar.', 'Leer la regla de negocio 8, Acceso forzado a una caja de seguridad.'])
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 1º parcial</small><h1>Parcial del 17/05/2025 · Cajas de seguridad robotizadas, resuelto</h1>
    <p>La consigna, el enunciado completo (glosario, reglas de negocio y caso de uso) y una resolución propia de los tres puntos</p></div>
    <div class="enun"><b class="t">Consigna (70 puntos)</b><ol>
      <li>Construya la <b>máquina de estados</b> de la clase <i>CajaDeSeguridad</i>, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control. <span class="chip">18 pts</span></li>
      <li>Modele la <b>realización de caso de uso de análisis</b> del escenario descripto aplicando los patrones GRASP: construya la <b>vista de análisis</b> con las clases necesarias para el escenario y para la máquina del punto 1. <span class="chip">25 pts</span></li>
      <li>Modele el escenario con un <b>diagrama de secuencia</b>. <span class="chip">27 pts</span></li></ol>
    <p class="tip">Junto con esto se tomó la parte teórica (30 pts). Para aprobar se necesitaban 55 en total.</p></div>
    <h2>Enunciado</h2>
    <h3>Glosario</h3><ul class="glos">{''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in glos)}</ul>
    <h3>Descripción del dominio (resumen)</h3>
    <p>Una empresa alquila cajas de seguridad robotizadas: un cliente contrata una caja, la caja está en una bóveda y un brazo robótico la trae al despacho cuando el cliente se identifica. Hay cajas de 4 tipos (tamaños y precios). Los clientes se identifican con datos biométricos, DNI y PIN; el contrato tiene titulares y autorizados, se paga mensualmente, vence y se renueva; hay salas de reunión y turnos. La descripción completa del caso, con fotos de la bóveda, la da la cátedra aparte; para el parcial alcanza con las reglas y el caso de uso.</p>
    <p><b>Objetivo del producto:</b> gestionar clientes que contratan el alquiler de cajas de seguridad y gestionar y controlar el acceso a las cajas de quien esté autorizado. <b>Alcance:</b> tipos de cajas, cajas, contratos de alquiler, clientes y accesos. <b>No contempla:</b> cobros ni turnos.</p>
    <h3>Reglas de negocio</h3>{tabla_rn(rn)}
    <h3>Descripción del caso de uso</h3>{cu}
    <h2>Resolución</h2>
    <h3>Antes de dibujar</h3>
    <ul>
      <li>La máquina es de <b>CajaDeSeguridad</b>: sus estados salen de las RN 3, 6, 8, 10, 11 y 13 (Disponible, AsignadaAContrato, AsignadaAlCliente, ConAccesoForzado, Bloqueada, Embargada, Inactiva, Vacía, NoDisponible y DeBaja). Lo que le pasa al <b>contrato</b> (vigente, con deuda, finalizado, cancelado) no va en esta máquina.</li>
      <li>El <b>contrato</b> pide trazabilidad con fecha, hora y responsable (RN 14): va con <b>CambioEstado</b>, que además conoce al Usuario responsable. A la caja le alcanza con su estado actual.</li>
      <li>Las RN 9 y 12 terminan el contrato; según la RN 10, al finalizar un contrato la caja queda Inactiva y con la declaración de vaciamiento pasa a Vacía. Por eso el vencimiento y la cancelación entran por la misma transición.</li>
      <li>El escenario es «por orden judicial»: los motivos son objetos de <b>TipoAccesoForzado</b> (fallecimiento, orden judicial, catástrofe natural) porque el procedimiento depende del tipo (RN 8).</li>
    </ul>
    <div class="porque"><b>GRASP aplicados.</b> <b>Controlador:</b> GestorAccesoForzado. <b>Experto:</b> el contrato sabe si está vigente (pregunta a su CambioEstado actual) y si un cliente es su titular. <b>Creador:</b> el gestor crea la SolicitudAccesoForzado porque tiene todos los datos para inicializarla, y el contrato crea su nuevo CambioEstado porque los contiene. <b>Bajo acoplamiento:</b> el gestor no le cambia el estado a la caja: se lo pide al contrato, que es quien la conoce.</div>
    {hoja_diagrama('1 · Máquina de estados de la clase CajaDeSeguridad', maquina_caja(), '<p>Cada transición lleva el caso de uso que la dispara, la condición y el método, como la cátedra. El enunciado solo numera el CU 30; los demás van con su nombre. <i>registrarAccesoForzado()</i> es el mismo mensaje que recibe la caja en la secuencia.</p>')}
    {hoja_diagrama('2 · Vista de análisis (estructura) para el escenario', clases_caja(), '<p>Solo lo que usa el escenario y la máquina. Las flechas punteadas son dependencias del gestor.</p>')}
    """
    h += hoja_larga('3 · Diagrama de secuencia: solicitud de acceso forzado por orden judicial', secuencia_caja()[0])
    return h
