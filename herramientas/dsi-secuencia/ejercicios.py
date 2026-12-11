"""Los datos de la Práctica de diagramas de secuencia (DSI, 1º parcial).

- CASOS: los casos de uso de los parciales reales (CreditIn 2026 y Cajas de seguridad 2025), paso por paso, con sus
  líneas de vida.
- BASICO: «lo básico», las partes que se repiten en todos los diagramas, cada una con su mini diagrama y sus variantes.
- EJERCICIOS: cada caso cortado en partes (los pasos que se resaltan a la izquierda) más el caso completo.

Los mensajes de las soluciones llevan los nombres que se aceptan (`ok`, expresiones regulares sobre el nombre sin
mayúsculas, acentos ni parámetros) y por qué van (`por`). Lo arma `armar.py`; `validar.js` controla que cada solución
pase su propio corrector y que el diagrama vacío no.
"""


def M(d, h, n, ok=None, opc=False, por=''):
    m = dict(t='m', d=d, h=h, n=n)
    if ok: m['ok'] = ok if isinstance(ok, list) else [ok]
    if opc: m['opc'] = True
    if por: m['por'] = por
    return m


def NOTA(c): return dict(t='nota', c=c)   # nota de UML (por ejemplo «include»); el corrector no la cuenta
def LOOP(c, *items): return [dict(t='loop', c=c)] + aplanar(items) + [dict(t='fin')]
def OPT(c, *items): return [dict(t='opt', c=c)] + aplanar(items) + [dict(t='fin')]


def aplanar(items):
    out = []
    for x in items:
        if isinstance(x, list): out += aplanar(x)
        else: out.append(x)
    return out


# Nombres que se aceptan, por tipo de mensaje (sobre el nombre en minúscula y sin paréntesis)
OPCION = r'(opcion|seleccionar|elegir|iniciar|nuevo|nueva)\w*'
HABILITAR = r'(habilitar|abrir|mostrar)(ventana|pantalla)\w*'
TOMAR = r'(tomar|ingresar|seleccionar)\w*'
MOSTRAR = r'(mostrar|presentar|visualizar|informar)\w*'
SOLICITAR = r'(solicitar|pedir)\w*'
FECHA = r'(get|obtener|tomar|buscar)fecha\w*'
FIN = r'fin(cu|casodeuso|caso)?'
NEW = r'(new|crear|nuevo|nueva)\w*'

# ───────────────────────── Casos ─────────────────────────
CASOS = {
    'creditin': dict(
        titulo='CreditIn · Registrar pago de cuota de un préstamo',
        origen='1º parcial 30/05/2026',
        cu=dict(nombre='Registrar pago de cuota de un préstamo', numero='3', prioridad='Útil', categoria='Esencial', complejidad='Mediano',
                principal='Cliente', secundario='No aplica', tipo='Concreto', objetivo='Registrar el pago de una o más cuotas de un préstamo.',
                flujo='Pago de la cuota de un préstamo al día.'),
        escenario='Pago de cuota programada de un préstamo al día',
        actor='Cliente',
        contexto=['El <b>Préstamo</b> guarda su historial de estados (la situación actual y las anteriores): va con <b>CambioEstado</b>.',
                  'La <b>Cuota</b> solo tiene su situación actual: va asociada directo a <b>Estado</b>.',
                  'Un préstamo está <b>activo</b> si está al día o en mora (observación 1).'],
        pasos=['<b>Cliente:</b> selecciona la opción de pago de una cuota.',
               '<b>Sistema:</b> obtiene los préstamos activos del cliente logueado y muestra de cada uno su número, saldo pendiente y cantidad de cuotas. Ver observación 1.',
               '<b>Cliente:</b> selecciona un préstamo.',
               '<b>Sistema:</b> busca y muestra las cuotas del préstamo, con su número, fecha de vencimiento y monto base, ordenadas por fecha de vencimiento ascendente.',
               '<b>Sistema:</b> solicita que se seleccione la o las cuotas que se desean pagar.',
               '<b>Cliente:</b> selecciona una cuota.',
               '<b>Sistema:</b> obtiene el estado de la cuota seleccionada y la cuota está en estado <b>programada</b>.',
               '<b>Sistema:</b> muestra el monto a abonar, que corresponde al monto base de la cuota.',
               '<b>Sistema:</b> solicita confirmación al cliente.',
               '<b>Cliente:</b> confirma el pago de la cuota.',
               '<b>Sistema:</b> llama al caso de uso <i>Registrar pago de cuota</i> para realizar el pago de la cuota, enviando el monto a pagar. Informa la ejecución exitosa del caso de uso.',
               '<b>Sistema:</b> actualiza el estado de la cuota a <b>pagada</b> y actualiza el saldo pendiente del préstamo.',
               '<b>Sistema:</b> para validar si el préstamo cambia de estado busca si posee cuotas pendientes de pago y no posee más cuotas por pagar. Actualiza el estado del préstamo a <b>finalizado</b>. Fin del caso de uso.'],
        alt=['El cliente no tiene préstamos activos.', 'El estado de la cuota es vencida.', 'El cliente no confirma el pago.', 'El caso de uso Registrar pago de cuota falla.',
             'La cuota no es la última en mora. El préstamo no cambia de estado.', 'La cuota es la única en mora. El préstamo pasa a estado al día.',
             'La cuota no es la última impaga. El préstamo no cambia de estado.', 'La cuota no está en un estado válido para pagar.'],
        obs=['Se considera que un préstamo está activo en tanto esté al día o en mora.'],
        corto='CreditIn', resumen='Préstamos y cuotas: pagar una cuota programada de un préstamo al día. Préstamo con historial (CambioEstado) y Cuota con su estado directo.',
        vidas={'act': ('Cliente', 'actor'), 'pan': (':PantallaPagoCuota', 'boundary'), 'ges': (':GestorPagoCuota', 'control'),
               'ses': ('actual:Sesion', 'entity'), 'cli': ('logueado:Cliente', 'entity'), 'pre': (':Prestamo', 'entity'),
               'sel': ('seleccionado:Prestamo', 'entity'), 'ce': (':CambioEstado', 'entity'), 'cea': ('actual:CambioEstado', 'entity'),
               'nce': ('nuevo:CambioEstado', 'entity'), 'cuo': (':Cuota', 'entity'), 'est': (':Estado', 'entity')}),
    'cajas': dict(
        titulo='Cajas de seguridad · Registrar solicitud de acceso forzado',
        origen='1º parcial 17/05/2025',
        cu=dict(nombre='Registrar solicitud de acceso forzado a cajas de seguridad', numero='30', prioridad='Esencial', categoria='Esencial', complejidad='Mediano',
                principal='Responsable Administrativo (RA)', secundario='N/A', tipo='Concreto', objetivo='Crear una solicitud de acceso forzado a una caja de seguridad de un Cliente.',
                flujo='Registrar solicitud de acceso forzado a cajas de seguridad por Orden Judicial.'),
        escenario='Por orden judicial',
        actor='RA (Responsable Administrativo)',
        contexto=['El <b>Contrato</b> guarda fecha, hora y responsable de cada cambio de estado (RN 14): va con <b>CambioEstado</b>, que conoce al Usuario responsable.',
                  'La <b>CajaDeSeguridad</b> solo tiene su estado actual.',
                  'Los motivos (fallecimiento, orden judicial, catástrofe natural) son objetos de <b>TipoAccesoForzado</b>.'],
        pasos=['<b>RA:</b> selecciona la opción Registrar solicitud de acceso forzado a cajas de seguridad.',
               '<b>Sistema:</b> pide que se seleccione el motivo que requiere el acceso forzado a la caja de seguridad.',
               '<b>RA:</b> selecciona el motivo «Orden judicial».',
               '<b>Sistema:</b> pide que se ingrese el DNI de la persona referida en la orden judicial.',
               '<b>RA:</b> ingresa el DNI del cliente.',
               '<b>Sistema:</b> busca los datos del cliente, valida que es titular en algún contrato (encuentra al menos uno), muestra sus datos y pide que se confirme si corresponden con los de la orden judicial.',
               '<b>RA:</b> confirma los datos.',
               '<b>Sistema:</b> busca y muestra todos los contratos vigentes del cliente en los que es titular (número de contrato, fecha de vigencia y número de caja asociada) y encuentra al menos uno.',
               '<b>Sistema:</b> pide que se seleccione el o los contratos de las cajas especificadas en la orden judicial.',
               '<b>RA:</b> selecciona los contratos que corresponden.',
               '<b>Sistema:</b> pide confirmación de la creación de la solicitud de acceso forzado.',
               '<b>RA:</b> confirma la creación.',
               '<b>Sistema:</b> registra la solicitud de acceso forzado y actualiza el estado del o los contratos a «ConAccesoForzado», registrando fecha y hora de la actualización y el responsable (usuario logueado). Actualiza al estado «ConAccesoForzado» cada caja asociada a cada contrato. Fin del caso de uso.'],
        alt=['No se encuentran datos de cliente asociados al DNI.', 'No se confirman los datos del cliente.', 'No se encuentran contratos vigentes asociados al DNI.',
             'No se confirma la registración de la solicitud.', 'El motivo de acceso forzado es Fallecimiento.', 'El motivo de acceso forzado es Catástrofe natural.'],
        obs=['El RA puede cancelar en cualquier momento antes de confirmar.', 'Leer la regla de negocio 8, Acceso forzado a una caja de seguridad.'],
        corto='Cajas de seguridad', resumen='Acceso forzado por orden judicial: buscar al cliente por DNI, sus contratos vigentes y cambiar contratos (con historial y responsable) y cajas.',
        vidas={'ra': ('RA', 'actor'), 'pan': (':PantallaAccesoForzado', 'boundary'), 'ges': (':GestorAccesoForzado', 'control'),
               'ses': ('actual:Sesion', 'entity'), 'tip': (':TipoAccesoForzado', 'entity'), 'cli': (':Cliente', 'entity'),
               'con': (':Contrato', 'entity'), 'ce': (':CambioEstado', 'entity'), 'cea': ('actual:CambioEstado', 'entity'),
               'nce': ('nuevo:CambioEstado', 'entity'), 'est': (':Estado', 'entity'), 'caja': (':CajaDeSeguridad', 'entity'),
               'sol': ('nueva:SolicitudAF', 'entity')}),
}

# ───────────────────────── Soluciones por parte (se reusan en el caso completo) ─────────────────────────
POR_OPC_PAN = 'El actor siempre le habla a la pantalla, nunca al gestor.'
POR_TOMAR = 'Lo que elige o ingresa el actor entra por la pantalla (tomarX) y la pantalla se lo pasa al gestor con el mismo nombre.'

C = {}
C['inicio'] = [M('act', 'pan', 'opcionPagarCuota()', OPCION, por=POR_OPC_PAN),
               M('pan', 'pan', 'habilitarVentana()', HABILITAR, por='La pantalla se abre a sí misma.'),
               M('pan', 'ges', 'opcionPagarCuota()', OPCION, por='La pantalla le avisa al gestor (Controlador) con el mismo nombre.')]
C['logueado'] = [M('ges', 'ges', 'buscarClienteLogueado()', r'buscar(cliente|usuario)\w*', opc=True, por='Autollamada que ordena el trabajo: no es obligatoria.'),
                 M('ges', 'ses', 'getCliente()', r'(get|obtener|conocer|buscar)(cliente|usuario)\w*', por='La sesión actual conoce quién está logueado.')]
C['activos'] = [M('ges', 'ges', 'buscarPrestamosActivos()', r'buscarprestamo\w*', opc=True),
                M('ges', 'cli', 'buscarPrestamosActivos()', r'(buscar|get|obtener|conocer)prestamo\w*', por='Experto: el cliente conoce sus préstamos; el gestor no los recorre él.'),
                LOOP('por cada préstamo del cliente',
                     M('cli', 'pre', 'esActivo()', r'(es|esta)(activo|vigente)\w*', por='Le pregunta a cada préstamo si está activo.'),
                     M('pre', 'ce', '*esEstadoActual()', r'(es)?(estado)?actual|esultimo|esvigente\w*', por='El préstamo busca su CambioEstado actual (el que no tiene fecha de fin).'),
                     M('pre', 'cea', 'esActivo()', r'(es|esta)(activo|vigente)\w*', por='Al CambioEstado actual le pregunta si es activo…'),
                     M('cea', 'est', 'esActivo()', r'(es|esta)(activo|vigente)\w*', por='…y este le pregunta a su Estado (Experto en cada paso).'))]
C['mostrarPrestamos'] = [LOOP('por cada préstamo activo',
                              M('cli', 'pre', 'getNumero()', r'getnumero|getnro\w*'),
                              M('cli', 'pre', 'getSaldoPendiente()', r'getsaldo\w*'),
                              M('cli', 'pre', 'getCantidadCuotas()', r'get(cantidad|cant)cuotas?\w*|contarcuotas')),
                         M('ges', 'pan', 'mostrarPrestamos()', MOSTRAR, por='El gestor le pasa los datos a la pantalla.'),
                         M('ges', 'pan', 'solicitarSeleccionPrestamo()', SOLICITAR, por='Y le pide que el actor elija (paso 3).')]
C['cuotas'] = [M('act', 'pan', 'tomarSeleccionPrestamo()', TOMAR, por=POR_TOMAR),
               M('pan', 'ges', 'tomarSeleccionPrestamo()', TOMAR),
               M('ges', 'ges', 'buscarCuotas()', r'buscarcuotas?\w*', opc=True),
               M('ges', 'sel', 'buscarCuotas()', r'(buscar|get|obtener|conocer)cuotas?\w*', por='Experto: el préstamo seleccionado conoce sus cuotas.'),
               LOOP('por cada cuota del préstamo',
                    M('sel', 'cuo', 'getNumero()', r'getnumero|getnro\w*'),
                    M('sel', 'cuo', 'getFechaVencimiento()', r'getfecha\w*'),
                    M('sel', 'cuo', 'getMontoBase()', r'getmonto\w*')),
               M('ges', 'ges', 'ordenarPorVencimiento()', r'ordenar\w*', por='Ordenar es trabajo del gestor: autollamada.'),
               M('ges', 'pan', 'mostrarCuotas()', MOSTRAR),
               M('ges', 'pan', 'solicitarSeleccionCuota()', SOLICITAR)]
C['validarCuota'] = [M('act', 'pan', 'tomarSeleccionCuota()', TOMAR, por=POR_TOMAR),
                     M('pan', 'ges', 'tomarSeleccionCuota()', TOMAR),
                     M('ges', 'ges', 'validarCuotaProgramada()', r'(validar|verificar|controlar)\w*', opc=True),
                     M('ges', 'cuo', 'esProgramada()', r'(es|esta)programad\w*|validarprogramad\w*', por='Experto: la cuota sabe su estado.'),
                     M('cuo', 'est', 'esProgramada()', r'(es|esta)programad\w*', por='Como la cuota no tiene historial, le pregunta directo a su Estado.'),
                     M('ges', 'ges', 'buscarMontoAPagar()', r'(buscar|calcular|obtener)monto\w*', opc=True),
                     M('ges', 'cuo', 'getMontoBase()', r'getmonto\w*', por='El monto a pagar es el monto base de la cuota (paso 8).'),
                     M('ges', 'pan', 'mostrarMontoAPagar()', MOSTRAR)]
C['confirmar'] = [M('ges', 'pan', 'solicitarConfirmacion()', SOLICITAR, por='Paso 9.'),
                  M('act', 'pan', 'tomarConfirmacion()', TOMAR + r'|confirmar\w*', por=POR_TOMAR),
                  M('pan', 'ges', 'tomarConfirmacion()', TOMAR + r'|confirmar\w*'),
                  M('ges', 'ges', 'registrarPagoCuota()', r'(registrar|llamar|ejecutar|incluir|pagar)\w*', por='El caso de uso incluido se muestra como una autollamada del gestor con una nota «include».'),
                  NOTA('«include» CU Registrar pago de cuota'),
                  M('ges', 'pan', 'informarPagoExitoso()', MOSTRAR, por='«Informa la ejecución exitosa».')]
C['pagada'] = [M('ges', 'ges', 'buscarEstadoPagada()', r'buscarestado\w*', opc=True),
               LOOP('por cada estado',
                    M('ges', 'est', 'esAmbitoCuota()', r'(es|sos)(de)?ambito\w*', por='Primero, que sea un estado de cuota…'),
                    M('ges', 'est', 'esPagada()', r'(es|sos)pagad\w*', por='…y después, que sea Pagada.')),
               M('ges', 'cuo', 'pagar(pagada)', r'(pagar|setestado|cambiarestado|actualizarestado|registrarpago)\w*', por='El gestor le pide a la cuota que cambie (le pasa el estado que buscó).'),
               M('cuo', 'cuo', 'setEstado(pagada)', r'setestado\w*', opc=True, por='La cuota se cambia el estado a sí misma.'),
               M('ges', 'ges', 'actualizarSaldo()', r'actualizarsaldo\w*', opc=True),
               M('ges', 'sel', 'actualizarSaldo(monto)', r'(actualizar|descontar|set|restar)\w*saldo\w*', por='Experto: el préstamo sabe su saldo.')]
C['finalizar'] = [M('ges', 'ges', 'validarCambioEstadoPrestamo()', r'(validar|verificar|controlar)\w*', opc=True),
                  M('ges', 'sel', 'tieneCuotasPendientes()', r'(tiene|tenes|hay|quedan|buscar|estan)\w*(cuota|pendiente|pagad)\w*', por='Experto: el préstamo conoce sus cuotas.'),
                  LOOP('por cada cuota del préstamo',
                       M('sel', 'cuo', 'esPagada()', r'(es|esta)(pagad|pendiente)\w*'),
                       M('cuo', 'est', 'esPagada()', r'(es|esta)(pagad|pendiente)\w*')),
                  M('ges', 'ges', 'buscarEstadoFinalizado()', r'buscarestado\w*', opc=True),
                  LOOP('por cada estado',
                       M('ges', 'est', 'esAmbitoPrestamo()', r'(es|sos)(de)?ambito\w*'),
                       M('ges', 'est', 'esFinalizado()', r'(es|sos)finalizad\w*')),
                  M('ges', 'ges', 'getFechaHoraActual()', FECHA, por='Para el historial hace falta la fecha y hora del cambio.'),
                  M('ges', 'sel', 'finalizar(fechaHoraActual, finalizado)', r'(finalizar|cambiarestado|actualizarestado|setestado)\w*', por='El gestor le pide al préstamo que cambie de estado; el resto lo hace el préstamo.'),
                  M('sel', 'sel', 'buscarCambioEstadoActual()', r'buscar\w*', opc=True),
                  M('sel', 'ce', '*esEstadoActual()', r'(es)?(estado)?actual|esultimo\w*', por='Busca el CambioEstado actual…'),
                  M('sel', 'cea', 'setFechaHoraFin(fechaHoraActual)', r'set(fecha)?(hora)?fin\w*|cerrar|finalizar', por='…y lo cierra poniéndole la fecha de fin.'),
                  M('sel', 'sel', 'crearCambioEstado()', r'crear\w*', opc=True),
                  M('sel', 'nce', 'new(fechaHoraActual, finalizado)', NEW, por='Creador: el préstamo crea su nuevo CambioEstado porque los contiene.'),
                  M('ges', 'ges', 'finCU()', FIN, por='Último paso: fin del caso de uso.')]

K = {}
K['motivos'] = [M('ra', 'pan', 'opcionRegistrarAccesoForzado()', OPCION, por=POR_OPC_PAN),
                M('pan', 'pan', 'habilitarVentana()', HABILITAR),
                M('pan', 'ges', 'opcionRegistrarAccesoForzado()', OPCION),
                M('ges', 'ges', 'buscarMotivos()', r'buscar(motivo|tipo)\w*', opc=True),
                LOOP('por cada tipo de acceso forzado', M('ges', 'tip', 'getNombre()', r'get(nombre|descripcion)\w*', por='Si es un solo mensaje que se repite, alcanza con *getNombre().')),
                M('ges', 'pan', 'mostrarMotivos()', MOSTRAR),
                M('ges', 'pan', 'solicitarSeleccionMotivo()', SOLICITAR),
                M('ra', 'pan', 'tomarSeleccionMotivo()', TOMAR, por=POR_TOMAR),
                M('pan', 'ges', 'tomarSeleccionMotivo()', TOMAR)]
K['dni'] = [M('ges', 'pan', 'solicitarDNI()', SOLICITAR + r'|pedir\w*', por='Paso 4: el gestor le pide a la pantalla que pida el dato.'),
            M('ra', 'pan', 'tomarDNI()', TOMAR, por=POR_TOMAR),
            M('pan', 'ges', 'tomarDNI()', TOMAR)]
K['cliente'] = [M('ges', 'ges', 'buscarCliente()', r'buscarcliente\w*', opc=True),
                LOOP('mientras no encuentre al cliente', M('ges', 'cli', 'esTuDNI(dni)', r'(es|sos|tiene|tenes)(tu)?dni\w*|esdni\w*', por='Se busca un objeto preguntándole a cada uno si tiene ese dato.')),
                M('ges', 'ges', 'validarTitular()', r'(validar|verificar)\w*', opc=True),
                LOOP('hasta encontrar un contrato donde sea titular', M('ges', 'con', 'esTitular(cliente)', r'(es|sos|tiene|tenes)\w*titular\w*', por='Experto: el contrato conoce a sus titulares.')),
                M('ges', 'cli', 'getNombre()', r'getnombre\w*'),
                M('ges', 'cli', 'getApellido()', r'getapellido\w*'),
                M('ges', 'cli', 'getDNI()', r'getdni\w*', opc=True),
                M('ges', 'pan', 'mostrarDatosCliente()', MOSTRAR),
                M('ges', 'pan', 'solicitarConfirmacionDatos()', SOLICITAR)]
K['contratos'] = [M('ra', 'pan', 'tomarConfirmacionDatos()', TOMAR + r'|confirmar\w*', por=POR_TOMAR),
                  M('pan', 'ges', 'tomarConfirmacionDatos()', TOMAR + r'|confirmar\w*'),
                  M('ges', 'ges', 'buscarContratosVigentes()', r'buscarcontrato\w*', opc=True),
                  LOOP('por cada contrato',
                       M('ges', 'con', 'esTitular(cliente)', r'(es|sos|tiene|tenes)\w*titular\w*'),
                       M('ges', 'con', 'esVigente()', r'(es|esta)vigente\w*', por='El contrato sabe si está vigente…'),
                       M('con', 'ce', '*esEstadoActual()', r'(es)?(estado)?actual|esultimo\w*', por='…buscando su CambioEstado actual…'),
                       M('con', 'cea', 'esVigente()', r'(es|esta)vigente\w*'),
                       M('cea', 'est', 'esVigente()', r'(es|esta)vigente\w*', por='…que le pregunta a su Estado.'),
                       OPT('es titular y está vigente',
                           M('ges', 'con', 'getNumero()', r'getnumero|getnro\w*'),
                           M('ges', 'con', 'getFechasVigencia()', r'get\w*(fecha|vigencia)\w*'),
                           M('ges', 'con', 'getNumeroCaja()', r'get\w*caja\w*|getcaja\w*', por='El gestor no va hasta la caja: se lo pide al contrato (Bajo acoplamiento)…'),
                           M('con', 'caja', 'getNumero()', r'getnumero|getnro\w*', por='…y el contrato se lo pide a su caja.'))),
                  M('ges', 'pan', 'mostrarContratos()', MOSTRAR),
                  M('ges', 'pan', 'solicitarSeleccionContratos()', SOLICITAR)]
K['preparar'] = [M('ra', 'pan', 'tomarSeleccionContratos()', TOMAR, por=POR_TOMAR),
                 M('pan', 'ges', 'tomarSeleccionContratos()', TOMAR),
                 M('ges', 'pan', 'solicitarConfirmacionSolicitud()', SOLICITAR),
                 M('ra', 'pan', 'tomarConfirmacionSolicitud()', TOMAR + r'|confirmar\w*'),
                 M('pan', 'ges', 'tomarConfirmacionSolicitud()', TOMAR + r'|confirmar\w*'),
                 M('ges', 'ges', 'getFechaHoraActual()', FECHA, por='Se registra fecha y hora del cambio.'),
                 M('ges', 'ges', 'buscarResponsable()', r'buscar(responsable|usuario)\w*', opc=True),
                 M('ges', 'ses', 'getUsuario()', r'(get|obtener|conocer)(usuario|responsable)\w*', por='El responsable es el usuario logueado: lo sabe la sesión.'),
                 M('ges', 'ges', 'buscarEstadosConAccesoForzado()', r'buscarestado\w*', opc=True),
                 LOOP('por cada estado',
                      M('ges', 'est', 'esAmbitoContrato()', r'(es|sos)(de)?ambito\w*'),
                      M('ges', 'est', 'esAmbitoCaja()', r'(es|sos)(de)?ambito\w*', opc=True, por='Hay dos estados ConAccesoForzado: el del contrato y el de la caja.'),
                      M('ges', 'est', 'esConAccesoForzado()', r'(es|sos)\w*acceso\w*'))]
K['registrar'] = [M('ges', 'ges', 'registrarSolicitud()', r'(registrar|crear)\w*', opc=True),
                  M('ges', 'sol', 'new(fechaHora, motivo, cliente, contratos, responsable)', NEW, por='Creador: el gestor tiene todos los datos para inicializar la solicitud.'),
                  M('ges', 'ges', 'actualizarEstadoContratos()', r'(actualizar|cambiar)\w*', opc=True),
                  LOOP('por cada contrato seleccionado',
                       M('ges', 'con', 'registrarAccesoForzado(fechaHora, estadoContrato, estadoCaja, responsable)', r'(registrar|cambiar|actualizar|set)\w*(acceso|estado)\w*|forzar\w*', por='El gestor le pide al contrato que cambie; el resto lo hace el contrato.'),
                       M('con', 'con', 'buscarCambioEstadoActual()', r'buscar\w*', opc=True),
                       M('con', 'ce', '*esEstadoActual()', r'(es)?(estado)?actual|esultimo\w*'),
                       M('con', 'cea', 'setFechaHoraFin(fechaHora)', r'set(fecha)?(hora)?fin\w*|cerrar|finalizar', por='Cierra el CambioEstado actual…'),
                       M('con', 'con', 'crearCambioEstado()', r'crear\w*', opc=True),
                       M('con', 'nce', 'new(fechaHora, estadoContrato, responsable)', NEW, por='…y crea el nuevo, con el responsable (RN 14).'),
                       M('con', 'caja', 'registrarAccesoForzado(estadoCaja)', r'(registrar|cambiar|actualizar|set)\w*(acceso|estado)\w*|forzar\w*', por='La caja la cambia el contrato, que la conoce (Bajo acoplamiento).'),
                       M('caja', 'caja', 'setEstado(conAccesoForzado)', r'setestado\w*', opc=True)),
                  M('ges', 'ges', 'finCU()', FIN)]


def V(caso, *ids):
    return [[i, *CASOS[caso]['vidas'][i]] for i in ids]


CRED = ['act', 'pan', 'ges', 'ses', 'cli', 'pre', 'sel', 'ce', 'cea', 'nce', 'cuo', 'est']
CAJ = ['ra', 'pan', 'ges', 'ses', 'tip', 'cli', 'con', 'ce', 'cea', 'nce', 'est', 'caja', 'sol']

EJERCICIOS = [
    dict(id='c1', caso='creditin', titulo='Cómo empieza', parte='inicio', pasos=[1], vidas=V('creditin', 'act', 'pan', 'ges'),
         consigna='Modelá el paso 1: el cliente elige la opción. Son siempre los mismos tres mensajes.',
         sol=C['inicio'], pistas=['El actor le habla a la pantalla, nunca al gestor.', 'La pantalla se abre a sí misma (autollamada) y después le avisa al gestor.', 'Los nombres: opcionPagarCuota(), habilitarVentana() y otra vez opcionPagarCuota().']),
    dict(id='c2', caso='creditin', titulo='El cliente logueado', parte='logueado', pasos=[2], vidas=V('creditin', 'ges', 'ses', 'cli', 'pre'),
         consigna='Paso 2, primera parte: «del cliente logueado». ¿A quién le pregunta el gestor quién está logueado?',
         sol=C['logueado'], antes='c1', pistas=['Hay un objeto que sabe quién inició sesión.', 'Es <i>actual:Sesion</i>. El gestor le pide el cliente.']),
    dict(id='c3', caso='creditin', titulo='Préstamos activos (estado con historial)', parte='estadoActual', pasos=[2], vidas=V('creditin', 'ges', 'cli', 'pre', 'ce', 'cea', 'est'),
         consigna='Paso 2: «obtiene los préstamos activos». Un préstamo está activo si está al día o en mora, y su estado se guarda con CambioEstado.',
         sol=C['activos'], antes='c2', pistas=['¿Quién conoce los préstamos del cliente? El cliente: el gestor se los pide a él.', 'El cliente recorre sus préstamos (loop) y a cada uno le pregunta esActivo().',
                                               'El préstamo busca su CambioEstado actual (*esEstadoActual()), le pregunta esActivo() y ese CambioEstado se lo pregunta a su Estado.']),
    dict(id='c4', caso='creditin', titulo='Mostrar los préstamos y pedir que elija', parte='mostrar', pasos=[2], vidas=V('creditin', 'act', 'pan', 'ges', 'cli', 'pre'),
         consigna='Paso 2, final: de cada préstamo activo se muestran número, saldo pendiente y cantidad de cuotas. Después hay que pedir que elija uno.',
         sol=C['mostrarPrestamos'], antes='c3', pistas=['Los datos se le piden a cada préstamo con get…() dentro de un loop.', 'Al final el gestor llama a la pantalla dos veces: mostrar y solicitar la selección.']),
    dict(id='c5', caso='creditin', titulo='Tomar la selección y buscar las cuotas', parte='tomar', pasos=[3, 4, 5], vidas=V('creditin', 'act', 'pan', 'ges', 'sel', 'cuo'),
         consigna='Pasos 3 a 5: el cliente elige un préstamo; el sistema busca sus cuotas, las ordena por vencimiento, las muestra y pide que elija.',
         sol=C['cuotas'], pistas=['Lo que elige el actor: actor → pantalla tomarSeleccion…() y pantalla → gestor igual.', 'Las cuotas se las pide el gestor a <i>seleccionado:Prestamo</i>, que las recorre con un loop.', 'Ordenar es una autollamada del gestor.']),
    dict(id='c6', caso='creditin', titulo='Validar el estado de la cuota (sin historial)', parte='estadoDirecto', pasos=[6, 7, 8], vidas=V('creditin', 'act', 'pan', 'ges', 'cuo', 'est'),
         consigna='Pasos 6 a 8: el cliente elige una cuota; el sistema verifica que esté programada y muestra el monto a pagar. La cuota no guarda historial: tiene su Estado directo.',
         sol=C['validarCuota'], pistas=['Sin historial no hay CambioEstado: la cuota le pregunta directo a su Estado.', 'El monto a abonar es el monto base de la cuota.']),
    dict(id='c7', caso='creditin', titulo='Confirmar y llamar al caso de uso incluido', parte='confirmar', pasos=[9, 10, 11], vidas=V('creditin', 'act', 'pan', 'ges'),
         consigna='Pasos 9 a 11: pedir confirmación, tomarla, llamar al caso de uso <i>Registrar pago de cuota</i> e informar que salió bien.',
         sol=C['confirmar'], pistas=['La confirmación es como cualquier dato del actor: solicitar → tomar → tomar.', 'El CU incluido es una autollamada del gestor. En el parcial se le agrega al lado una nota «include» CU Registrar pago de cuota (acá no hace falta: la ves en la solución).']),
    dict(id='c8', caso='creditin', titulo='Pasar la cuota a Pagada (sin historial)', parte='cambiarDirecto', pasos=[12], vidas=V('creditin', 'ges', 'sel', 'cuo', 'est'),
         consigna='Paso 12: la cuota pasa a <b>pagada</b> y se actualiza el saldo del préstamo.',
         sol=C['pagada'], pistas=['Primero hay que encontrar el objeto Estado «Pagada»: loop sobre :Estado preguntando el ámbito y el nombre.', 'Después el gestor le pide a la cuota que cambie, pasándole ese estado.', 'El saldo lo sabe el préstamo: actualizarSaldo(monto).']),
    dict(id='c9', caso='creditin', titulo='Finalizar el préstamo (con historial)', parte='cambiarHistorial', pasos=[13], vidas=V('creditin', 'ges', 'sel', 'ce', 'cea', 'nce', 'cuo', 'est'),
         consigna='Paso 13: si el préstamo ya no tiene cuotas por pagar, pasa a <b>finalizado</b>. El préstamo guarda historial: se cierra el CambioEstado actual y se crea uno nuevo. Después, fin del caso de uso.',
         sol=C['finalizar'], antes='c8', pistas=['¿Quedan cuotas? Se lo preguntás al préstamo, que recorre sus cuotas.', 'Buscá el Estado Finalizado (ámbito préstamo) y la fecha y hora actual.',
                                               'El préstamo busca su CambioEstado actual, le pone setFechaHoraFin() y crea uno nuevo con new().']),
    dict(id='c0', caso='creditin', titulo='El caso completo', parte='completo', pasos=list(range(1, 14)), vidas=V('creditin', *CRED),
         consigna='Todo el escenario «pago de cuota programada de un préstamo al día», del paso 1 al 13. Es lo que se toma en el parcial.',
         sol=aplanar([C[k] for k in ('inicio', 'logueado', 'activos')] + [C['mostrarPrestamos'], C['cuotas'], C['validarCuota'], C['confirmar'], C['pagada'], C['finalizar']]),
         pistas=['Hacelo por partes, siguiendo los pasos del caso de uso: cada paso del sistema es uno o más mensajes.', 'Si te trabás, cada parte está como ejercicio aparte.']),
    dict(id='k1', caso='cajas', titulo='Empezar y elegir el motivo', parte='mostrar', pasos=[1, 2, 3], vidas=V('cajas', 'ra', 'pan', 'ges', 'tip'),
         consigna='Pasos 1 a 3: el inicio, mostrar los motivos (objetos de TipoAccesoForzado) y tomar el que elige el RA.',
         sol=K['motivos'], pistas=['El inicio son los tres mensajes de siempre.', 'Los motivos se buscan recorriendo :TipoAccesoForzado con getNombre() (loop o *getNombre()).', 'Mostrar, solicitar la selección y tomar la selección (dos veces).']),
    dict(id='k2', caso='cajas', titulo='Pedir un dato que ingresa el actor', parte='tomar', pasos=[4, 5], vidas=V('cajas', 'ra', 'pan', 'ges'),
         consigna='Pasos 4 y 5: el sistema pide el DNI y el RA lo ingresa.', sol=K['dni'], antes='k1',
         pistas=['El gestor le pide a la pantalla que pida el dato.', 'Lo que ingresa el actor: tomarDNI() del actor a la pantalla y de la pantalla al gestor.']),
    dict(id='k3', caso='cajas', titulo='Buscar un objeto por un dato y validar', parte='buscarUno', pasos=[6], vidas=V('cajas', 'ges', 'pan', 'cli', 'con'),
         consigna='Paso 6: buscar al cliente con ese DNI, validar que sea titular de algún contrato, mostrar sus datos y pedir confirmación.',
         sol=K['cliente'], antes='k2', pistas=['Para encontrar un objeto por un dato se recorre preguntando: esTuDNI(dni).', '¿Quién sabe si alguien es titular? El contrato.', 'Datos del cliente con get…(), después mostrar y solicitar confirmación.']),
    dict(id='k4', caso='cajas', titulo='Contratos vigentes y llegar a la caja', parte='estadoActual', pasos=[7, 8, 9], vidas=V('cajas', 'ra', 'pan', 'ges', 'con', 'ce', 'cea', 'est', 'caja'),
         consigna='Pasos 7 a 9: tomar la confirmación, buscar los contratos vigentes donde es titular (el contrato guarda historial) y mostrar número, vigencia y número de caja.',
         sol=K['contratos'], pistas=['Por cada contrato: ¿es titular? ¿está vigente? (vigente con CambioEstado: *esEstadoActual, esVigente, esVigente).',
                                     'Los datos solo de los que cumplen: un opt adentro del loop.', 'El número de caja se lo pedís al contrato, y el contrato a su caja.']),
    dict(id='k5', caso='cajas', titulo='Fecha, responsable y estados a asignar', parte='buscarEstado', pasos=[10, 11, 12, 13], vidas=V('cajas', 'ra', 'pan', 'ges', 'ses', 'est'),
         consigna='Pasos 10 a 13 (primera parte): tomar los contratos elegidos y la confirmación; después juntar lo que hace falta para registrar: fecha y hora, el responsable (usuario logueado) y el Estado ConAccesoForzado.',
         sol=K['preparar'], pistas=['Selección y confirmación: tomar, solicitar, tomar, tomar.', 'Fecha y hora: autollamada del gestor. Responsable: la sesión.', 'El estado: loop sobre :Estado con esAmbito…() y esConAccesoForzado().']),
    dict(id='k6', caso='cajas', titulo='Crear la solicitud y cambiar los estados', parte='crear', pasos=[13], vidas=V('cajas', 'ges', 'con', 'ce', 'cea', 'nce', 'caja', 'sol'),
         consigna='Paso 13: registrar la solicitud de acceso forzado y pasar cada contrato elegido (con historial y responsable) y su caja (sin historial) a ConAccesoForzado. Después, fin.',
         sol=K['registrar'], antes='k5', pistas=['La solicitud nueva la crea el gestor: new(…) con los datos que juntó.', 'Por cada contrato: el gestor le pide que registre el acceso forzado; el contrato cierra su CambioEstado actual y crea uno nuevo.', 'La caja la cambia el contrato, no el gestor.']),
    dict(id='k0', caso='cajas', titulo='El caso completo', parte='completo', pasos=list(range(1, 14)), vidas=V('cajas', *CAJ),
         consigna='Todo el flujo «por orden judicial», del paso 1 al 13, como en el parcial de 2025 (27 puntos).',
         sol=aplanar([K[k] for k in ('motivos', 'dni', 'cliente', 'contratos', 'preparar', 'registrar')]),
         pistas=['Hacelo por partes, siguiendo los pasos del caso de uso.', 'Si te trabás, cada parte está como ejercicio aparte.']),
]
for e in EJERCICIOS:
    e['sol'] = aplanar(e['sol'])

PARTES = [('inicio', 'Cómo empieza'), ('logueado', 'Usuario logueado'), ('mostrar', 'Buscar y mostrar una lista'), ('tomar', 'Tomar lo que elige o ingresa'),
          ('buscarUno', 'Buscar uno por un dato'), ('estadoActual', 'Estado actual con historial'), ('estadoDirecto', 'Estado actual sin historial'),
          ('confirmar', 'Confirmar e incluir otro CU'), ('buscarEstado', 'Buscar un Estado'), ('cambiarDirecto', 'Cambiar de estado sin historial'),
          ('cambiarHistorial', 'Cambiar de estado con historial'), ('crear', 'Crear un objeto'), ('completo', 'Caso completo')]

# ───────────────────────── Lo básico ─────────────────────────
A, P_, G = ['a', 'Actor', 'actor'], ['p', ':PantallaX', 'boundary'], ['g', ':GestorX', 'control']
BASICO = [
    dict(id='vidas', titulo='Las líneas de vida', cuando='Siempre.',
         vidas=[A, P_, G, ['s', 'actual:Sesion', 'entity'], ['x', ':Entidad', 'entity']], filas=[],
         fijo=['el orden (actor, pantalla, gestor y después las entidades), que el actor solo le habla a la pantalla y la pantalla solo al gestor.',
               'los nombres (<i>:PantallaPagoCuota</i>, <i>:GestorPagoCuota</i>) y qué entidades aparecen.'],
         notas=['De izquierda a derecha: el <b>actor</b>, la <b>pantalla</b> («boundary»), el <b>gestor</b> («control») y las <b>entidades</b>.',
                'Se nombran <i>instancia:Clase</i>. Sin nombre (<i>:Cuota</i>) cuando son varias o cualquiera; con nombre cuando importa cuál: <i>actual:Sesion</i>, <i>seleccionado:Prestamo</i>, <i>actual:CambioEstado</i>, <i>nuevo:CambioEstado</i>.',
                'El actor solo le habla a la pantalla. La pantalla solo al gestor. El gestor coordina a las entidades (Controlador).',
                'La cátedra no dibuja los mensajes de retorno.']),
    dict(id='inicio', titulo='Cómo empieza', cuando='Paso 1 de todos los casos de uso: «el actor selecciona la opción…».',
         vidas=[A, P_, G], filas=[M('a', 'p', 'opcionX()'), M('p', 'p', 'habilitarVentana()'), M('p', 'g', 'opcionX()')],
         fijo=['los tres mensajes y quién los manda: actor → pantalla, autollamada de la pantalla, pantalla → gestor.',
               'solo el nombre después de <i>opcion</i>.'],
         notas=['Siempre los mismos tres mensajes. El nombre: <i>opcion</i> + el caso de uso (<i>opcionPagarCuota()</i>).'],
         variantes=['<i>habilitarPantalla()</i> en lugar de <i>habilitarVentana()</i>.']),
    dict(id='logueado', titulo='Usuario logueado', cuando='El caso de uso dice «del cliente logueado», «el responsable (usuario logueado)».',
         vidas=[G, ['s', 'actual:Sesion', 'entity']], filas=[M('g', 'g', 'buscarUsuarioLogueado()'), M('g', 's', 'getUsuario()')],
         fijo=['lo busca el gestor y se lo pide a <i>actual:Sesion</i>.',
               'qué le pide a la sesión (usuario, cliente o empleado), según el modelo de dominio.'],
         notas=['La sesión actual sabe quién entró. Si en el dominio la sesión conoce al Cliente o al Empleado, se le pide ese (<i>getCliente()</i>).'],
         variantes=['Si el usuario conoce al empleado: <i>actual:Sesion → getUsuario()</i> y <i>:Usuario → getEmpleado()</i>.']),
    dict(id='mostrar', titulo='Buscar y mostrar una lista', cuando='«Busca y muestra…», «muestra los X con su número y nombre».',
         vidas=[A, P_, G, ['x', ':X', 'entity']],
         filas=[M('g', 'g', 'buscarX()')] + LOOP('por cada X', M('g', 'x', 'getNumero()'), M('g', 'x', 'getNombre()')) + [M('g', 'p', 'mostrarX()'), M('g', 'p', 'solicitarSeleccionX()')],
         fijo=['los datos se piden con <i>get…()</i> y al final el gestor le manda a la pantalla <i>mostrar…()</i> y <i>solicitar…()</i>.',
               'quién recorre: el gestor, o el objeto que conoce a esos objetos (el préstamo recorre sus cuotas). También qué datos se piden y si hay un filtro (opt).'],
         notas=['El gestor recorre los objetos con un <b>loop</b> y les pide los datos con <i>get…()</i>.', 'Si hay que filtrar (los activos, los vigentes), primero se pregunta <i>esX()</i> y los datos van en un <b>opt</b>.',
                'Si la colección la conoce otro objeto (los préstamos del cliente, las cuotas del préstamo), el gestor se la pide a ese objeto y el loop lo hace él (Experto).'],
         variantes=['Si es un solo mensaje que se repite, sin loop: <i>*getNombre()</i>.']),
    dict(id='tomar', titulo='Tomar lo que elige o ingresa el actor', cuando='«El actor selecciona…», «ingresa…», «confirma…».',
         vidas=[A, P_, G], filas=[M('g', 'p', 'solicitarX()'), M('a', 'p', 'tomarX()'), M('p', 'g', 'tomarX()')],
         fijo=['<i>solicitar</i> (gestor → pantalla), <i>tomar</i> (actor → pantalla) y <i>tomar</i> (pantalla → gestor), con el mismo nombre en los dos <i>tomar</i>.',
               'solo qué se toma (la selección, el DNI, la confirmación).'],
         notas=['Antes, el gestor le pidió a la pantalla que lo pida (<i>solicitar…()</i>). Lo que entra va del actor a la pantalla y de la pantalla al gestor con el mismo nombre.'],
         variantes=['<i>tomarSeleccionPrestamo()</i>, <i>tomarDNI()</i>, <i>tomarConfirmacion()</i>.']),
    dict(id='buscarUno', titulo='Buscar uno por un dato', cuando='«Busca el cliente con ese DNI», «el producto con ese código».',
         vidas=[G, ['x', ':Cliente', 'entity']], filas=LOOP('mientras no lo encuentre', M('g', 'x', 'esTuDNI(dni)')) + [M('g', 'x', 'getNombre()')],
         fijo=['a cada objeto se le pregunta si es el buscado y después se le piden los datos.',
               'quién pregunta: el gestor, o el objeto que conoce a esos objetos.'],
         notas=['Se le pregunta a cada objeto si es el buscado. Después se le piden los datos.'], variantes=['<i>*sosDeDNI(dni)</i>, <i>esTuCodigo(codigo)</i>.']),
    dict(id='estadoActual', titulo='Estado actual con historial (CambioEstado)', cuando='La clase guarda «el registro de las distintas situaciones» o «fecha, hora y responsable de cada cambio».',
         vidas=[['o', ':Objeto', 'entity'], ['c', ':CambioEstado', 'entity'], ['ca', 'actual:CambioEstado', 'entity'], ['e', ':Estado', 'entity']],
         filas=[M('o', 'c', '*esEstadoActual()'), M('o', 'ca', 'esActivo()'), M('ca', 'e', 'esActivo()')],
         fijo=['la cadena objeto → <i>:CambioEstado</i> (<i>*esEstadoActual()</i>) → <i>actual:CambioEstado</i> → <i>:Estado</i>. El gestor no le habla al CambioEstado.',
               'el objeto y qué estado se pregunta (<i>esActivo()</i>, <i>esVigente()</i>).'],
         notas=['El objeto busca su CambioEstado actual (el que no tiene fecha de fin), le pregunta, y ese le pregunta a su Estado. Cada uno responde lo suyo (Experto).', 'Antes de esto, alguien le preguntó al objeto: <i>esActivo()</i>, <i>esVigente()</i>.']),
    dict(id='estadoDirecto', titulo='Estado actual sin historial', cuando='Solo importa la situación actual («en cada momento está en una situación»).',
         vidas=[G, ['o', ':Cuota', 'entity'], ['e', ':Estado', 'entity']], filas=[M('g', 'o', 'esProgramada()'), M('o', 'e', 'esProgramada()')],
         fijo=['el objeto le pregunta a su Estado (no el gestor).',
               'quién le pregunta al objeto (el gestor u otro objeto) y qué estado.'],
         notas=['El objeto tiene una asociación directa a su Estado y se lo pregunta.']),
    dict(id='buscarEstado', titulo='Buscar un Estado para asignar', cuando='Antes de cambiar de estado: «pasa a pagada», «actualiza a finalizado».',
         vidas=[G, ['e', ':Estado', 'entity']], filas=LOOP('por cada estado', M('g', 'e', 'esAmbitoCuota()'), M('g', 'e', 'esPagada()')),
         fijo=['lo hace el gestor, con un loop sobre <i>:Estado</i>: primero el ámbito y después el nombre.',
               'el ámbito (<i>esAmbitoCuota()</i>, <i>esAmbitoContrato()</i>) y el estado buscado.'],
         notas=['Los estados son objetos: hay que encontrar el que corresponde, preguntando el ámbito (de qué clase es) y el nombre.']),
    dict(id='cambiarDirecto', titulo='Cambiar de estado sin historial', cuando='La clase tiene solo su estado actual.',
         vidas=[G, ['o', ':Cuota', 'entity']], filas=[M('g', 'o', 'pagar(pagada)'), M('o', 'o', 'setEstado(pagada)')],
         fijo=['el gestor le pasa al objeto el Estado que buscó.',
               'el nombre del mensaje (<i>pagar()</i>, <i>cancelar()</i>, <i>setEstado()</i>).'],
         notas=['El gestor le pasa el Estado que buscó; el objeto se lo pone.'], variantes=['Directo: <i>setEstado(pagada)</i> desde el gestor.']),
    dict(id='cambiarHistorial', titulo='Cambiar de estado con historial', cuando='La clase guarda CambioEstado.',
         vidas=[G, ['o', 'sel:Objeto', 'entity'], ['c', ':CambioEstado', 'entity'], ['ca', 'actual:CambioEstado', 'entity'], ['n', 'nuevo:CambioEstado', 'entity']],
         filas=[M('g', 'g', 'getFechaHoraActual()'), M('g', 'o', 'finalizar(fecha, estado)'), M('o', 'c', '*esEstadoActual()'), M('o', 'ca', 'setFechaHoraFin(fecha)'), M('o', 'n', 'new(fecha, estado)')],
         fijo=['el gestor solo le pide el cambio al objeto; cerrar el CambioEstado actual y crear el nuevo lo hace el objeto, nunca el gestor.',
               'el nombre del mensaje y si se pasa el responsable.'],
         notas=['1) buscar el Estado nuevo y la fecha y hora actual; 2) el gestor le pide al objeto que cambie; 3) el objeto cierra su CambioEstado actual con <i>setFechaHoraFin()</i>; 4) crea el nuevo con <i>new()</i> (Creador: él contiene sus CambioEstado).',
                'Si piden el responsable, se busca en la sesión y se pasa también al <i>new()</i>.']),
    dict(id='crear', titulo='Crear un objeto', cuando='«Registra la solicitud», «crea el pedido», «genera el detalle».',
         vidas=[G, ['o', 'nueva:Solicitud', 'entity']], filas=[M('g', 'o', 'new(datos…)')],
         fijo=['el <i>new()</i> lo manda el que contiene o registra al objeto (Creador).',
               'quién es: el gestor, si el objeto no es parte de otro, o el contenedor (el pedido crea su detalle). No es siempre el gestor.'],
         notas=['Crea el que contiene o registra al objeto, o el que tiene los datos para inicializarlo (Creador). Si es parte de otro (un detalle de un pedido), lo crea el contenedor: <i>pedido.agregarDetalle()</i> → <i>new()</i>.']),
    dict(id='confirmar', titulo='Confirmar y llamar a otro caso de uso («include»)', cuando='«Solicita confirmación», «llama al caso de uso…».',
         vidas=[A, P_, G], filas=[M('g', 'p', 'solicitarConfirmacion()'), M('a', 'p', 'tomarConfirmacion()'), M('p', 'g', 'tomarConfirmacion()'), M('g', 'g', 'llamarCUX()'), NOTA('«include» CU X')],
         fijo=['la confirmación es <i>solicitar → tomar → tomar</i>, y el caso de uso incluido es una autollamada del gestor con una nota «include» y el nombre del caso de uso.',
               'el nombre de la autollamada: <i>llamarCUX()</i> o el nombre del paso (<i>registrarPagoCuota()</i>).'],
         notas=['El otro caso de uso se llama como un paso más del gestor: no se dibuja su pantalla, ni su gestor, ni lo que pasa adentro.'],
         variantes=['<i>registrarPagoCuota()</i> con «include» CU Registrar pago de cuota (CreditIn 2026)', '<i>llamarCUPagarTicket()</i> con «include» CU Pagar ticket (Subtes 2020)']),
    dict(id='fin', titulo='Cómo termina', cuando='Último paso: «Fin del caso de uso».', vidas=[G], filas=[M('g', 'g', 'finCU()')],
         fijo=['es una autollamada del gestor, porque el gestor (la clase de control) es el que maneja el caso de uso, y es el último mensaje.',
               'nada. Solo el nombre del gestor.'],
         notas=[]),
]
REGLAS = ['Los nombres: verbo + lo que se busca o se hace, en camelCase y con paréntesis: <i>buscarCuotas()</i>, <i>esVigente()</i>, <i>getMontoBase()</i>.',
          '<b>*mensaje()</b> = se repite sobre varios objetos (si es uno solo). Si son varios mensajes, un fragmento <b>loop</b> con la condición entre corchetes.',
          '<b>opt</b>: lo de adentro pasa solo si se cumple la condición. <b>alt</b>: dos caminos.',
          'Cada paso del sistema en el caso de uso es uno o más mensajes; cada paso del actor es un <i>tomar…()</i>.',
          'Solo se dibuja el escenario que piden (el flujo principal); los alternativos no.',
          'Las autollamadas del gestor (<i>buscarX()</i>, <i>validarX()</i>) ordenan el trabajo: no son obligatorias, pero ayudan a seguir el caso de uso.',
          'Lo que aparece en la secuencia tiene que estar en la vista de clases: cada mensaje es un método de la clase que lo recibe.']
