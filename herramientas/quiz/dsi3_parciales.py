#!/usr/bin/env python3
"""DSI · 3º parcial: cinco prácticos de patrones resueltos (cada patrón con la vista de diseño de la estructura, la secuencia
del escenario rediseñado y la especificación con pseudocódigo).

- 3º parcial del 07/11/2026 · CreditIn, los dos temas: Adapter (centrales de deudores SENASA y AGIP) y Strategy (recargo por
  mora); Observer (avisar al cliente) y State (Prestamo). El enunciado sale de dsi3_enunciados.py y dsi3_teorico.py.
- Recuperatorio del 16/12/2025 · F1 neumáticos: Observer (avisar a la escudería) y Adapter (Pirelli, Michelin, Bridgestone).

- 3º parcial del 01/11/2025 · Cajas de seguridad robotizadas: Adapter (consulta de órdenes judiciales a dos servicios
  judiciales) y State (CajaDeSeguridad). Llegó en fotos de un parcial con la nota y las respuestas de un alumno: se
  transcribió el enunciado impreso (sin nada del alumno) y la resolución es propia.
- Recuperatorio del 29/11/2025 · FIA Fórmula 1: Observer (avisar al jefe de equipo) y State (OrdenTraslado).
- Ejercicio tipo 3º parcial 2025 · Consultorio de Salud Mental: Observer (avisar a pacientes y profesional) y State (Turno).
  Estos dos son documentos de la cátedra en blanco: van tal cual (sin metadatos, en fuentes/dsi3/) y la resolución sigue.

Arma en material/diseno-de-sistemas-de-informacion/p3/parciales/: 3p-2026-11-07-creditin-resuelto.pdf,
3p-2025-12-16-recuperatorio-neumaticos-resuelto.pdf, 3p-2025-11-01-cajas-de-seguridad-resuelto.pdf,
3p-2025-11-29-recuperatorio-fia-resuelto.pdf y 3p-2025-tipo-parcial-consultorio-resuelto.pdf.
Desde la raíz:  python3 herramientas/quiz/dsi3_parciales.py [creditin neumaticos cajas fia consultorio]
"""
import os, sys, tempfile
from html import escape
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import html_a_pdf, RAIZ                                   # noqa: E402
import aco_parciales_2023 as A                                     # noqa: E402
import dsi1_parciales as P1                                        # noqa: E402
import dsi3_teorico as T                                           # noqa: E402
from dsi_diagramas import maquina, clases, secuencia               # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p3', 'parciales')
FUENTES = os.path.join(AQUI, 'fuentes', 'dsi3')
CSS = A.CSS + P1.CSS_EXTRA + """
    pre.pseudo { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6pt; padding: 6pt 9pt; white-space: pre-wrap; break-inside: avoid; }
    .rn td { font-size: 8.4pt; }
    table.an td { font-size: 7.9pt; vertical-align: top; text-align: left; } table.an td:first-child { font-weight: 700; }
    """


def pseudo(bloques):
    return ''.join(f'<p><b>{t}</b></p><pre class="pseudo">{escape(c)}</pre>' for t, c in bloques)


def tabla_analisis(filas):
    """la vista estática de análisis que da la cátedra, pasada a una tabla: clase · atributos · métodos"""
    return ('<table class="an"><tr><th>Clase</th><th>Atributos</th><th>Métodos</th></tr>' +
            ''.join(f'<tr><td>{c}</td><td>{a}</td><td>{m}</td></tr>' for c, a, m in filas) + '</table>')


def documento(h, css_extra=''):
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}{css_extra}</style></head><body>{h}</body></html>'


# ═════════════════════════ 3º parcial 01/11/2025 · Cajas de seguridad robotizadas ═════════════════════════
CJ_GLOS = [('Caja de seguridad', 'contenedor seguro que se alquila para guardar artículos importantes (documentos, joyas y otros objetos de valor), diseñado para proteger contra robos y desastres.'),
           ('Brazo robótico', 'mecanismo mecánico programable que simula las funciones de un brazo humano; se usa en aplicaciones industriales, desde ensamblar hasta manipular materiales.'),
           ('Bóveda', 'construcción segura que guarda las cajas de seguridad y protege su contenido contra robo, uso no autorizado, incendios, desastres naturales y otras amenazas.'),
           ('Datos biométricos', 'características físicas o de comportamiento únicas de una persona, usadas para identificarla: huellas dactilares, reconocimiento facial, lectura de iris.'),
           ('Puertas esclusas', 'dos puertas combinadas que aíslan un área; un sistema automatizado evita que se abran las dos a la vez.'),
           ('Acceso forzado', 'abrir una caja de seguridad sin el consentimiento o la presencia del titular, generalmente por falta de pago, incumplimiento de las condiciones acordadas o fallecimiento, siguiendo un procedimiento legal que puede incluir la notificación al cliente y la intervención de un escribano público. Para cada caja afectada se documenta la solicitud de acceso forzado correspondiente.'),
           ('PBA', 'Provincia de Buenos Aires.')]

CJ_RN8 = [('8. Acceso forzado a una caja de seguridad',
           'El acceso forzado a una caja de seguridad con contrato vigente se puede dar por estas circunstancias: <b>Fallecimiento</b> (del titular de la caja); <b>Orden judicial</b> (disposiciones legales, que implican procesos judiciales que ordenan el acceso a la caja); '
           '<b>Catástrofe natural</b> (desastres naturales que requieran el acceso inmediato para garantizar la seguridad de documentos o bienes de la caja). En todos los casos se debe seguir un procedimiento legal que depende del tipo de acceso forzado y documentar el acceso. '
           'Cuando finaliza el procedimiento legal, la caja queda disponible para ser alquilada y el contrato correspondiente se da de baja. Se documenta registrando para cada caja su solicitud de acceso forzado con la fecha y el cliente solicitante.')]

CJ_CU = (['<b>Nombre:</b> Registrar solicitudes de acceso forzado a caja de seguridad · <b>ID:</b> 30 · <b>Flujo:</b> Registrar solicitud de acceso forzado a cajas de seguridad por orden judicial',
          '<b>Prioridad:</b> Esencial · <b>Categoría:</b> Esencial · <b>Complejidad:</b> Mediano · <b>Tipo:</b> Concreto',
          '<b>Actor principal:</b> Responsable Administrativo (RA) · <b>Actor secundario:</b> Sistema Judicial Córdoba',
          '<b>Objetivo:</b> crear una solicitud de acceso forzado a cada una de las cajas de seguridad de un cliente titular de un contrato que así lo requiera.'],
         ['<b>RA:</b> selecciona la opción Registrar solicitud de acceso forzado a cajas de seguridad.',
          '<b>Sistema:</b> pide que se seleccione el motivo que requiere el acceso forzado a la caja de seguridad (leer observación 2).',
          '<b>RA:</b> selecciona el motivo «Orden judicial».', '<b>Sistema:</b> pide que se ingrese el DNI de la persona que es referida en la orden judicial.',
          '<b>RA:</b> ingresa el DNI del cliente.',
          '<b>Sistema:</b> busca los datos del cliente, valida que es titular en algún contrato (encuentra al menos un contrato a nombre de ese cliente), muestra los datos del cliente y pide que se confirme si corresponden con los datos referidos en la orden judicial.',
          '<b>RA:</b> confirma los datos.', '<b>Sistema:</b> solicita que se seleccione la jurisdicción en la cual se originó la orden judicial.',
          '<b>RA:</b> selecciona Córdoba.', '<b>Sistema:</b> solicita que se ingrese el número de orden judicial.', '<b>RA:</b> ingresa el número de orden judicial.',
          '<b>Sistema:</b> valida que existe una orden judicial válida en el Sistema Judicial de Córdoba a nombre del cliente, y es así (ver observación 3).',
          '<b>Sistema:</b> busca y muestra todos los contratos vigentes (número de contrato, fecha de vigencia, número de caja asociada) asociados al cliente ingresado, en los que es titular, y encuentra al menos uno.',
          '<b>Sistema:</b> pide que se seleccione el o los contratos que tienen asociadas la o las cajas especificadas en la orden judicial.',
          '<b>RA:</b> selecciona el o los contratos que corresponden.', '<b>Sistema:</b> pide confirmación de la creación de las solicitudes de acceso forzado.',
          '<b>RA:</b> confirma la creación de las solicitudes de acceso forzado, creando una por cada caja de seguridad afectada.',
          '<b>Sistema:</b> actualiza el estado del o los contratos a «ConAccesoForzado», registrando fecha y hora de actualización del estado y el responsable de la actualización (usuario logueado). '
          'Actualiza al estado «ConAccesoForzado» cada caja de seguridad asociada a cada contrato actualizado y cada caja crea su solicitud de acceso forzado correspondiente. Fin del caso de uso.'],
         ['No se encuentran datos de cliente asociados al DNI ingresado.', 'No se confirman los datos del cliente que se visualiza.', 'Se selecciona la jurisdicción de PBA.',
          'No se encuentra una orden judicial válida en el sistema judicial.', 'No se encuentran contratos vigentes asociados al DNI ingresado.',
          'No se confirma la registración de las solicitudes de acceso forzado.', 'El motivo de acceso forzado es Fallecimiento.', 'El motivo de acceso forzado es Catástrofe natural.'],
         ['El RA puede cancelar la ejecución del CU en cualquier momento, antes de la confirmación de la registración de la solicitud.',
          'Leer la regla de negocio 8, Acceso forzado a una caja de seguridad.',
          'Se considera que la orden judicial es válida si pertenece al cliente y su último estado es Vigente (para la Justicia de Córdoba) o Activa (para la Justicia de PBA).'])

CJ_AN = [('PantallaSolicitudAcceso «boundary»', 'comboMotivo, contratoVigente, DNIReferidoOrdenJudicial, lblMotivo, motivo, motivoSeleccionado',
          'habilitarVentana(), mostrarContratosVigentes(), mostrarDatosCliente(), opcionRegistrarSolicitudAF(), pedirConfCreacionSolAccesoForzado(), pedirSelecCAjasSeg(), solicitarIngresoDNI(), solicitarIngresoNroOrden(), solicitarSeleccionMotivo(), tomarConfClienteReferidoOrdenJudicial(), tomarConfCreacionSolAF(), tomarDNI(), tomarIngresoNroOrdenJudicial(), tomarMotivoAF(), tomarSeleccionCajasSeguridad()'),
         ('GestorSolicitudAcceso «control»', 'anioEmisionOrden, contratoVigente, DNIReferidoOrdenJudicial, estado, motivoSeleccionado, nroDeOrden',
          'actualizarEstadoCajaSeguridad(), actualizarEstadoContrato(), buscarClientePorDNI(), buscarContratosVigentes(), buscarEstadoConAccesoForzado(), buscarEstadoParaCajaSeguridad(), finCU(), getFechaHoraActual(), getUsuarioLogueado(), obtenerMotivosAF(), regSolicitudAF(), tomarCajasSegSeleccionadas(), tomarConfCreacionSolicitudAF(), tomarConfirmacionClienteRefOJ(), tomarDNI(), tomarIngresoNroOrdenJudicial(), tomarMotivoAF(), <b>validarOrdenJudicial()</b>, <b>verificarValidezOrdenJudicial()</b>'),
         ('InterfazOrdenJudicial «boundary»', '—', '<b>consultarOrden()</b> (le pide la orden al actor Sistema Judicial Córdoba: <i>consultarOrdenJudicial()</i>)'),
         ('Sesion / Usuario / Empleado', 'fechaInicio, fechaFin / nombre, contraseña / legajo, dni, nombre, apellido', 'getEmpleadoSesion(), getCliente() / getEmpleado(), getCliente()'),
         ('MotivoAccesoForzado', 'nombre, descripcion', 'esAmbitoCajaSeguridad(), getNombre()'),
         ('SolicitudAccesoForzado', 'fechaCreacion', 'new() · motivoAF → MotivoAccesoForzado (1) · → Cliente'),
         ('Cliente', 'apellido, dni, email, nombre', 'actualizarContratoConAccesoForzado(), buscarContratosVigentesTitular(), esTitularEnContrato(), esTuDNI(), getContratos(), getDatosCliente(), getDatosIdentificatoriosCliente(), getEmail(), getNombreCompleto(), getNroTelefono() · rolEnContrato → RolEnContrato (1..*)'),
         ('RolEnContrato', 'esTitular', 'buscarContrato(), esTitular(), forzarAccesoCaja(), getApeNombreCliente(), getDatosIdentificatoriosCliente(), getInfoContrato(), participaDeContrato() · contrato → Contrato (1)'),
         ('Contrato', 'fechaContratacion, fechaFinContratacion, numero', 'cancelar(), crearCambioEstado(), darDeBaja(), enviarParaValidar(), estasVigente(), firmar(), forzarAcceso(), getDatosContrato(), getEstadoActual(), getFechaVigencia(), getNro(), getTitulares(), new(), obtenerDatosContactoParticipantes(), regularizarDeuda(), setEstado(), verificarInicio(), verificarPago(), verificarVencimiento() · cajaSeguridad → CajaDeSeguridad (1) · cambioEstadoContrato → CambioEstadoContrato (1..*)'),
         ('CambioEstadoContrato', 'fechaHoraInicio, fechaHoraFin', 'esActual(), esVigente(), new(), setFechaHoraFin() · estado → Estado (1) · responsable → Empleado (1)'),
         ('CajaDeSeguridad', 'numero', 'agregarSolicitudAF(), asignarAContrato(), darDeBaja(), desbloquear(), disponibilizar(), embargar(), estaVacia(), <b>forzarAcceso()</b>, getFechaVigencia(), getNroCaja(), getNumero(), iniciarMantenimiento(), new(), <b>setEstado()</b>, vaciar(), verificarDeuda(), verificarInicioContrato(), verificarVencimiento() · estado → Estado (1) · solicitudAccesoForzado (0..*)'),
         ('Estado', 'ambito, nombre', '<b>esAmbitoCajaSeguridad()</b>, esAmbitoContrato(), <b>esConAccesoForzado()</b>, esVigente(), getNombre()')]

CJ_DIN = [('1 a 3', 'opcionRegistrarSolicitudAF() → habilitarVentana() → regSolicitudAF() → obtenerMotivosAF(): *getNombre() a MotivoAccesoForzado → solicitarSeleccionMotivo() · tomarMotivoAF() → solicitarIngresoDNI()'),
          ('5 a 7', 'tomarDNI() → buscarClientePorDNI(): *esTuDNI() → esTitularEnContrato() → *esTitular() (RolEnContrato) → getDatosCliente() → mostrarDatosCliente() · tomarConfClienteReferidoOrdenJudicial() → tomarConfirmacionClienteRefOJ() → solicitarIngresoNroOrden()'),
          ('11 y 12', 'tomarIngresoNroOrdenJudicial() → <b>validarOrdenJudicial()</b> → <b>consultarOrden()</b> a InterfazOrdenJudicial, que llama a <b>consultarOrdenJudicial()</b> del Sistema Judicial Córdoba → <b>verificarValidezOrdenJudicial()</b>. Lo que se rediseña con Adapter.'),
          ('13 a 16', 'buscarContratosVigentes() → buscarContratosVigentesTitular() → loop: buscarContrato() → estasVigente() → *esActual() y esVigente() → esVigente() de Estado; getDatosContrato() → getNumero() de la caja, getNro(), getFechaVigencia() · mostrarContratosVigentes() → pedirSelecCAjasSeg() → tomarCajasSegSeleccionadas() → pedirConfCreacionSolAccesoForzado()'),
          ('17 y 18 (contrato)', 'tomarConfCreacionSolicitudAF() → getFechaHoraActual() → getUsuarioLogueado(): getEmpleadoSesion() → getEmpleado() → actualizarEstadoContrato() → buscarEstadoConAccesoForzado(): loop esAmbitoContrato(), esConAccesoForzado() → actualizarContratoConAccesoForzado(): loop titulares forzarAccesoCaja() → loop contratos forzarAcceso() → getEstadoActual(), setFechaHoraFin(), crearCambioEstado() → new conAccesoForzado:CambioEstadoContrato'),
          ('18 (cajas)', '<b>actualizarEstadoCajaSeguridad()</b> → <b>buscarEstadoParaCajaSeguridad()</b>: loop <b>esAmbitoCajaSeguridad(), esConAccesoForzado()</b> → actualizarContratoConAccesoForzado(): loop forzarAccesoCaja() → forzarAcceso() → <b>forzarAcceso()</b> de la caja → new nueva:SolicitudAccesoForzado → <b>setEstado()</b> → finCU(). Lo que se rediseña con State.')]


def cj_maquina():
    """la máquina de estados de CajaDeSeguridad que da la cátedra (solo con los métodos)"""
    E = {'ConAccesoForzado': (150, 70), 'AsignadaAlCliente': (960, 70), 'Disponible': (150, 290), 'AsignadaAContrato': (600, 290),
         'Vacia': (520, 410), 'Inactiva': (820, 410), 'Embargada': (430, 520), 'Bloqueada': (1010, 520), 'NoDisponible': (150, 470), 'DeBaja': (150, 580)}
    T = [('AsignadaAlCliente', 'ConAccesoForzado', '/forzarAcceso()', (560, 56), None),
         ('AsignadaAlCliente', 'AsignadaAlCliente', '[Contrato vencido = NO]\n/verificarVencimiento()', (960, 14), None),
         ('ConAccesoForzado', 'Disponible', '/disponibilizar()', (205, 185), None),
         ('AsignadaAlCliente', 'Disponible', '/disponibilizar()', (470, 165), None),
         ('Disponible', 'AsignadaAContrato', '/asignarAContrato()', (370, 278), None),
         ('AsignadaAContrato', 'AsignadaAContrato', '[FechaInicioContrato > FechaActual]\n/verificarInicioContrato()', (600, 234), None),
         ('AsignadaAContrato', 'AsignadaAlCliente', '[FechaInicioContrato <= FechaActual]\n/verificarInicioContrato()', (770, 222), None),
         ('AsignadaAlCliente', 'Inactiva', '[Contrato vencido = SI]\n/verificarVencimiento()', (800, 250), None),
         ('AsignadaAlCliente', 'Bloqueada', '[Tiene deuda vencida = SI]\n/verificarDeuda()', (1075, 210), ('dx', 22)),
         ('Bloqueada', 'AsignadaAlCliente', '/desbloquear()', (930, 330), ('dx', -22)),
         ('Inactiva', 'Vacia', '/vaciar()', (670, 398), None),
         ('Vacia', 'Disponible', '/disponibilizar()', (340, 336), None),
         ('Bloqueada', 'Embargada', '[Fecha de aviso de deuda con 3 meses o más = SI] /embargar()', (720, 508), None),
         ('Bloqueada', 'Bloqueada', '[Fecha de aviso de deuda con\n3 meses o más = NO] /embargar()', (1010, 586), 'abajo'),
         ('Embargada', 'Disponible', '/disponibilizar()', (262, 430), None),
         ('Disponible', 'NoDisponible', '/iniciarMantenimiento()', (78, 380), ('dx', -22)),
         ('NoDisponible', 'Disponible', '/disponibilizar()', (222, 380), ('dx', 22)),
         ('NoDisponible', 'DeBaja', '/darDeBaja()', (205, 525), None),
         ('DeBaja', 'F0', '', (0, 0), None)]
    return maquina(E, T, 1150, 660, iniciales=[(30, 290, 'Disponible', '/new()', (60, 278))], finales=[(150, 645)])


def cj_clases_adapter():
    C = {'PantallaSolicitudAcceso': dict(x=8, y=8, w=300, est='boundary', at=['- cmbJurisdiccion: ComboBox', '- txtNroOrden: TextBox'],
                                         met=['+ solicitarSeleccionJurisdiccion(j: String[]): void', '+ tomarSeleccionJurisdiccion(): void', '+ solicitarIngresoNroOrden(): void',
                                              '+ tomarIngresoNroOrdenJudicial(): void', '+ mostrarContratosVigentes(c: String[][]): void']),
         'GestorSolicitudAcceso': dict(x=336, y=8, w=390, est='control',
                                       at=['- DNIReferidoOrdenJudicial: int', '- nroDeOrden: String', '- anioEmisionOrden: int', '- jurisdiccionSeleccionada: String',
                                           '- adaptadorJudicial: IAdaptadorSistemaJudicial', '- datosOrden: String[]'],
                                       met=['+ tomarConfirmacionClienteRefOJ(): void', '+ tomarSeleccionJurisdiccion(j: String): void', '+ crearAdaptadorJudicial(): void',
                                            '+ tomarIngresoNroOrdenJudicial(nro: String, anio: int): void', '+ validarOrdenJudicial(): void',
                                            '+ verificarValidezOrdenJudicial(): boolean', '+ buscarContratosVigentes(): void']),
         'IAdaptadorSistemaJudicial': dict(x=850, y=40, w=410, est='interface',
                                           met=['+ consultarOrden(nroOrden: String, anioEmision: int, dniAfectado: int): String[]', '+ esOrdenVigente(datos: String[], dniAfectado: int): boolean']),
         'AdaptadorJusticiaCordoba': dict(x=470, y=290, w=370, est='clase',
                                          at=['- servicio: ServicioJusticiaCordoba', '- historial: String[][]', '- dniTitular: String'],
                                          met=['+ new()', '+ consultarOrden(nroOrden: String, anioEmision: int, dniAfectado: int): String[]',
                                               '+ esOrdenVigente(datos: String[], dniAfectado: int): boolean', '- interpretarJSON(json: String): void',
                                               '- convertirFechasADateTime(): void', '- ordenarHistorialDescendente(): void', '- armarDatos(): String[]']),
         'AdaptadorJusticiaPBA': dict(x=880, y=290, w=380, est='clase',
                                      at=['- servicio: ServicioJusticiaPBA', '- historial: String[][]', '- dniAfectado: String'],
                                      met=['+ new()', '+ consultarOrden(nroOrden: String, anioEmision: int, dniAfectado: int): String[]',
                                           '+ esOrdenVigente(datos: String[], dniAfectado: int): boolean', '- interpretarXML(xml: String): void', '- armarDatos(): String[]']),
         'ServicioJusticiaCordoba': dict(x=470, y=520, w=370, est='clase', met=['+ consultarOrdenJudicial(nroOrden: String, dniAfectado: int): String']),
         'ServicioJusticiaPBA': dict(x=880, y=520, w=380, est='clase', met=['+ consultarExpedienteJudicial(nroExp: String, anio: int, dni: int): String'])}
    A = [('PantallaSolicitudAcceso', 'GestorSolicitudAcceso', '', 'dep'), ('GestorSolicitudAcceso', 'IAdaptadorSistemaJudicial', 'adaptadorJudicial 1', 'nav'),
         ('AdaptadorJusticiaCordoba', 'IAdaptadorSistemaJudicial', '', 'real'), ('AdaptadorJusticiaPBA', 'IAdaptadorSistemaJudicial', '', 'real'),
         ('AdaptadorJusticiaCordoba', 'ServicioJusticiaCordoba', 'servicio 1', 'nav'), ('AdaptadorJusticiaPBA', 'ServicioJusticiaPBA', 'servicio 1', 'nav')]
    return clases(C, A, 1270, 585)


def cj_secuencia_adapter():
    P = [('ra', 'Responsable\nAdministrativo', 'actor'), ('p', ':PantallaSolicitudAcceso', 'boundary'), ('g', ':GestorSolicitudAcceso', 'control'),
         ('ad', ':AdaptadorJusticiaCordoba', 'objeto'), ('sv', ':ServicioJusticiaCordoba', 'objeto')]
    M = [('nota', 'g', 'Pasos 1 a 6: igual que el análisis'),
         ('m', 'ra', 'p', 'tomarConfClienteReferidoOrdenJudicial()'), ('m', 'p', 'g', 'tomarConfirmacionClienteRefOJ()'),
         ('m', 'g', 'p', 'solicitarSeleccionJurisdiccion(jurisdicciones)'), ('nota', 'g', 'Pasos 8 y 9: nuevos (el análisis no elegía jurisdicción)'),
         ('m', 'ra', 'p', 'tomarSeleccionJurisdiccion()'), ('m', 'p', 'g', 'tomarSeleccionJurisdiccion("Córdoba")'),
         ('m', 'g', 'g', 'crearAdaptadorJudicial()'), ('m', 'g', 'ad', 'new()'),
         ('m', 'g', 'p', 'solicitarIngresoNroOrden()'), ('m', 'ra', 'p', 'tomarIngresoNroOrdenJudicial()'), ('m', 'p', 'g', 'tomarIngresoNroOrdenJudicial(nro, anio)'),
         ('m', 'g', 'g', 'validarOrdenJudicial()'), ('nota', 'g', 'Adapter: el enganche; el gestor solo conoce la interfaz'),
         ('m', 'g', 'ad', 'consultarOrden(nroDeOrden, anioEmisionOrden, DNIReferidoOrdenJudicial)'),
         ('m', 'ad', 'sv', 'consultarOrdenJudicial(nroOrden, dniAfectado)'), ('r', 'sv', 'ad', 'json'),
         ('m', 'ad', 'ad', 'interpretarJSON(json)'), ('m', 'ad', 'ad', 'convertirFechasADateTime()'), ('m', 'ad', 'ad', 'ordenarHistorialDescendente()'),
         ('m', 'ad', 'ad', 'armarDatos()'), ('r', 'ad', 'g', '[dniTitular, nombreUltimoEstado]'),
         ('m', 'g', 'g', 'verificarValidezOrdenJudicial()'), ('m', 'g', 'ad', 'esOrdenVigente(datosOrden, DNIReferidoOrdenJudicial)'),
         ('m', 'g', 'g', 'buscarContratosVigentes()'), ('nota', 'g', 'Pasos 13 a 18: igual que el análisis (o con State, el punto 2)')]
    return secuencia(P, M, ancho_col=190, por_hoja=None)


def cj_clases_state():
    C = {'RolEnContrato': dict(x=8, y=8, w=390, est='entity', at=['- esTitular: boolean'],
                               met=['+ forzarAccesoCaja(fh: DateTime, motivo: MotivoAccesoForzado, cli: Cliente): void']),
         'Contrato': dict(x=8, y=120, w=390, est='entity', at=['- numero: int'],
                          met=['+ forzarAccesoCaja(fh: DateTime, motivo: MotivoAccesoForzado, cli: Cliente): void']),
         'CajaDeSeguridad': dict(x=480, y=8, w=470, est='entity', at=['- numero: String', '- estadoActual: EstadoCaja'],
                                 met=['+ new(numero: String)', '+ asignarAContrato(): void', '+ verificarInicioContrato(fechaInicio: Date, fechaActual: Date): void',
                                      '+ verificarVencimiento(vencido: boolean): void', '+ verificarDeuda(tieneDeudaVencida: boolean): void',
                                      '+ forzarAcceso(fh: DateTime, motivo: MotivoAccesoForzado, cli: Cliente): void', '+ desbloquear(): void',
                                      '+ embargar(fechaAvisoDeuda: Date, fechaActual: Date): void', '+ vaciar(): void', '+ disponibilizar(): void',
                                      '+ iniciarMantenimiento(): void', '+ darDeBaja(): void',
                                      '+ crearSolicitudAF(fh: DateTime, motivo: MotivoAccesoForzado, cli: Cliente): void',
                                      '+ setEstado(e: EstadoCaja): void', '+ getNombreEstado(): String', '+ getNumero(): String']),
         'SolicitudAccesoForzado': dict(x=1040, y=8, w=330, est='entity', at=['- fechaCreacion: DateTime', '- motivoAF: MotivoAccesoForzado', '- solicitante: Cliente'],
                                        met=['+ new(fh: DateTime, motivo: MotivoAccesoForzado, cli: Cliente)']),
         'EstadoCaja': dict(x=480, y=345, w=470, est='entity', abst=True, at=['- nombre: String'],
                            met=['+ getNombre(): String', '+ asignarAContrato(c: CajaDeSeguridad): void', '+ verificarInicioContrato(c: CajaDeSeguridad, fi: Date, fa: Date): void',
                                 '+ verificarVencimiento(c: CajaDeSeguridad, vencido: boolean): void', '+ verificarDeuda(c: CajaDeSeguridad, deuda: boolean): void',
                                 '+ forzarAcceso(c: CajaDeSeguridad, fh: DateTime, m: MotivoAccesoForzado, cli: Cliente): void',
                                 '+ desbloquear(c: CajaDeSeguridad): void', '+ embargar(c: CajaDeSeguridad, fAviso: Date, fActual: Date): void',
                                 '+ vaciar(c: CajaDeSeguridad): void', '+ disponibilizar(c: CajaDeSeguridad): void', '+ iniciarMantenimiento(c: CajaDeSeguridad): void',
                                 '+ darDeBaja(c: CajaDeSeguridad): void'])}
    izq = [('Disponible', ['asignarAContrato(c)', 'iniciarMantenimiento(c)']), ('AsignadaAContrato', ['verificarInicioContrato(c, fi, fa)']),
           ('AsignadaAlCliente', ['verificarVencimiento(c, vencido)', 'verificarDeuda(c, deuda)', 'forzarAcceso(c, fh, m, cli)', 'disponibilizar(c)'])]
    der = [('Bloqueada', ['desbloquear(c)', 'embargar(c, fAviso, fActual)']), ('NoDisponible', ['disponibilizar(c)', 'darDeBaja(c)']), ('Embargada', ['disponibilizar(c)'])]
    abajo = [('ConAccesoForzado', ['disponibilizar(c)']), ('Inactiva', ['vaciar(c)']), ('Vacia', ['disponibilizar(c)']), ('DeBaja', [])]
    for col, x, w in ((izq, 150, 270), (der, 1040, 260)):
        y = 330
        for n, ms in col:
            C[n] = dict(x=x, y=y, w=w, est='entity', met=['+ ' + m + ': void' for m in ms])
            y += 44 + 11.5 * len(ms) + 10
    for i, (n, ms) in enumerate(abajo):
        C[n] = dict(x=250 + 250 * i, y=610, w=220, est='entity', met=['+ ' + m + ': void' for m in ms])
    A = [('RolEnContrato', 'Contrato', 'contrato 1', 'nav'), ('Contrato', 'CajaDeSeguridad', 'cajaSeguridad 1', 'nav'),
         ('CajaDeSeguridad', 'SolicitudAccesoForzado', 'solicitudesAF 0..*', 'comp', (-34, -6)), ('CajaDeSeguridad', 'EstadoCaja', 'estadoActual 1', 'nav')]
    A += [(n, 'EstadoCaja', '', 'gen') for n, _ in izq + der + abajo]
    return clases(C, A, 1380, 680)


def cj_secuencia_state():
    P = [('g', ':GestorSolicitudAcceso', 'control'), ('cli', ':Cliente', 'entity'), ('rol', ':RolEnContrato', 'entity'), ('con', ':Contrato', 'entity'),
         ('caja', ':CajaDeSeguridad', 'entity'), ('act', 'actual:AsignadaAlCliente', 'entity'), ('sol', 'nueva:SolicitudAccesoForzado', 'entity'),
         ('nue', 'nuevo:ConAccesoForzado', 'entity')]
    M = [('nota', 'g', 'Hasta el paso 17 y el cambio de estado de los contratos: igual que el análisis'),
         ('m', 'g', 'g', 'actualizarEstadoCajaSeguridad()'),
         ('nota', 'g', 'State: ya no busca el Estado ConAccesoForzado (sale el loop esAmbitoCajaSeguridad / esConAccesoForzado)'),
         ('m', 'g', 'cli', 'actualizarCajasConAccesoForzado(fechaHoraActual, motivoSeleccionado, contratosSeleccionados)'),
         ('loop', 'para cada contrato seleccionado en el que es titular', 'cli', 'nue'),
         ('m', 'cli', 'rol', 'forzarAccesoCaja(fh, motivo, this)'), ('m', 'rol', 'con', 'forzarAccesoCaja(fh, motivo, cliente)'),
         ('m', 'con', 'caja', 'forzarAcceso(fh, motivo, cliente)'),
         ('m', 'caja', 'act', 'forzarAcceso(this, fh, motivo, cliente)'), ('nota', 'act', 'State: la caja delega en su estado actual'),
         ('m', 'act', 'caja', 'crearSolicitudAF(fh, motivo, cliente)'), ('m', 'caja', 'sol', 'new(fh, motivo, cliente)'),
         ('m', 'act', 'nue', 'new()'), ('m', 'act', 'caja', 'setEstado(nuevo)'), ('fin',),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=150, por_hoja=None)


CJ_PSEUDO_ADAPTER = [
    ('GestorSolicitudAcceso (el cliente del patrón: solo conoce la interfaz)', """tomarSeleccionJurisdiccion(j: String)
    jurisdiccionSeleccionada = j
    crearAdaptadorJudicial()
    pantalla.solicitarIngresoNroOrden()
crearAdaptadorJudicial()
    si jurisdiccionSeleccionada = "Córdoba" entonces adaptadorJudicial = new AdaptadorJusticiaCordoba()
    si no                                         adaptadorJudicial = new AdaptadorJusticiaPBA()        (A3)
tomarIngresoNroOrdenJudicial(nro: String, anio: int)
    nroDeOrden = nro;  anioEmisionOrden = anio
    validarOrdenJudicial()
validarOrdenJudicial()
    datosOrden = adaptadorJudicial.consultarOrden(nroDeOrden, anioEmisionOrden, DNIReferidoOrdenJudicial)
    si no verificarValidezOrdenJudicial() entonces A4: «no se encuentra una orden judicial válida»; fin
    buscarContratosVigentes()
verificarValidezOrdenJudicial(): boolean
    devolver adaptadorJudicial.esOrdenVigente(datosOrden, DNIReferidoOrdenJudicial)"""),
    ('AdaptadorJusticiaCordoba (adapta el JSON de Córdoba)', """consultarOrden(nroOrden, anioEmision, dniAfectado): String[]
    json = servicio.consultarOrdenJudicial(nroOrden, dniAfectado)       (Córdoba no usa el año)
    interpretarJSON(json)              lee historial [fechaInicio, fechaFin, nombre], titular, dniTitular, juzgado, fechaEmision
    convertirFechasADateTime()         cada fechaInicio y fechaFin del historial: de String a DateTime
    ordenarHistorialDescendente()      de la más reciente a la más antigua (por fechaInicio)
    devolver armarDatos()
armarDatos(): String[]
    devolver [dniTitular, historial[0].nombre]          después de ordenar, el primero es el último estado
esOrdenVigente(datos, dniAfectado): boolean
    devolver datos[1] = "Vigente" y datos[0] = dniAfectado"""),
    ('AdaptadorJusticiaPBA (adapta el XML de PBA)', """consultarOrden(nroOrden, anioEmision, dniAfectado): String[]
    xml = servicio.consultarExpedienteJudicial(nroOrden, anioEmision, dniAfectado)
    interpretarXML(xml)                lee historial [fechaInicio, fechaFin, nombre] (ya en DateTime y ordenado), juzgado y dniAfectado
    devolver armarDatos()
armarDatos(): String[]
    devolver [dniAfectado, nombre del último estado del historial]
esOrdenVigente(datos, dniAfectado): boolean
    devolver datos[1] = "Activa" y datos[0] = dniAfectado"""),
]

CJ_PSEUDO_STATE = [
    ('CajaDeSeguridad (el contexto: delega en su estado actual)', """asignarAContrato()                    estadoActual.asignarAContrato(this)
verificarInicioContrato(fi, fa)       estadoActual.verificarInicioContrato(this, fi, fa)
verificarVencimiento(vencido)         estadoActual.verificarVencimiento(this, vencido)
verificarDeuda(deuda)                 estadoActual.verificarDeuda(this, deuda)
forzarAcceso(fh, motivo, cli)         estadoActual.forzarAcceso(this, fh, motivo, cli)
desbloquear(), embargar(…), vaciar(), disponibilizar(), iniciarMantenimiento(), darDeBaja(): igual, delegan
crearSolicitudAF(fh, motivo, cli)     solicitudesAF.agregar(new SolicitudAccesoForzado(fh, motivo, cli))
setEstado(e)                          estadoActual = e
getNombreEstado(): String             devolver estadoActual.getNombre()
new(numero)                           this.numero = numero;  estadoActual = new Disponible()"""),
    ('EstadoCaja (abstracta)', """getNombre(): String       devolver nombre
todas las transiciones    por defecto: error «operación no válida para una caja en estado <nombre>»"""),
    ('Estados concretos (cada uno redefine solo las transiciones que salen de él en la máquina)', """Disponible         asignarAContrato(c):         c.setEstado(new AsignadaAContrato())
                   iniciarMantenimiento(c):     c.setEstado(new NoDisponible())
AsignadaAContrato  verificarInicioContrato(c, fi, fa):  si fi <= fa entonces c.setEstado(new AsignadaAlCliente())   (si no, sigue igual)
AsignadaAlCliente  verificarVencimiento(c, v):  si v entonces c.setEstado(new Inactiva())
                   verificarDeuda(c, d):        si d entonces c.setEstado(new Bloqueada())
                   forzarAcceso(c, fh, m, cli): c.crearSolicitudAF(fh, m, cli);  c.setEstado(new ConAccesoForzado())
                   disponibilizar(c):           c.setEstado(new Disponible())
ConAccesoForzado, Vacia, Embargada   disponibilizar(c):   c.setEstado(new Disponible())
Inactiva           vaciar(c):                   c.setEstado(new Vacia())
Bloqueada          desbloquear(c):              c.setEstado(new AsignadaAlCliente())
                   embargar(c, fAviso, fActual): si fActual − fAviso >= 3 meses entonces c.setEstado(new Embargada())
NoDisponible       disponibilizar(c):           c.setEstado(new Disponible())
                   darDeBaja(c):                c.setEstado(new DeBaja())
DeBaja             no redefine nada (es el estado final)"""),
    ('Contrato y RolEnContrato (los que llegan a la caja)', """RolEnContrato.forzarAccesoCaja(fh, m, cli)   contrato.forzarAccesoCaja(fh, m, cli)
Contrato.forzarAccesoCaja(fh, m, cli)        cajaSeguridad.forzarAcceso(fh, m, cli)
Cliente.actualizarCajasConAccesoForzado(fh, m, contratos)
    para cada rol de rolEnContrato: si rol.esTitular() y su contrato está en contratos: rol.forzarAccesoCaja(fh, m, this)"""),
]


def doc_cajas():
    h = ('<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>3º parcial 01/11/2025 · Cajas de seguridad robotizadas (Adapter y State), resuelto</h1>'
         '<p>El enunciado pasado en limpio y una resolución propia de los dos patrones: estructura, dinámica y especificación</p></div>')
    h += """<div class="enun"><b class="t">Consigna (parte 2, práctico: 60 puntos)</b>
    <p>Se pide al estudiante que lea y analice atentamente la situación planteada y en base a ello: <b>rediseñe la realización de caso de uso de análisis presentada aplicando los patrones de diseño adecuados a cada situación</b>, para resolver las siguientes problemáticas de diseño:</p>
    <ol><li>Utilizando el patrón <b>Adapter</b>, resolver la problemática de consulta de órdenes judiciales a los distintos servicios judiciales, asegurando que será posible interpretar la información, sin importar su formato:
      <ol type="a"><li><b>Servicio Justicia Córdoba:</b> tiene un endpoint <i>consultarOrdenJudicial</i>, recibe un número de orden y el DNI del afectado, y devuelve un <b>JSON</b> en formato cadena de caracteres con el historial de estados de la orden (con fecha de inicio, fecha de fin y nombre), el nombre y apellido del titular, el DNI del titular, el número de juzgado y la fecha de emisión. Será necesario <b>transformar las fechas</b> de inicio y de fin de cada elemento del historial a DateTime, ya que vienen en formato String, y una vez obtenido el formato correcto, <b>ordenar</b> los datos del historial de más recientes a más antiguos. Para determinar la vigencia de la orden judicial, esta se debe encontrar en estado <b>Vigente</b> y coincidir el DNI con el del afectado.</li>
      <li><b>Servicio Justicia PBA:</b> tiene un endpoint <i>consultarExpedienteJudicial</i> que recibe un número de expediente, el año de emisión y el DNI del afectado, y devuelve un <b>XML</b> en formato cadena de caracteres con el historial de estados de la orden (con fecha de inicio, fecha de fin y nombre), los datos del juzgado y el DNI del afectado. En este caso las fechas vienen con el formato DateTime y ordenadas. Para determinar la vigencia de la orden judicial, esta se debe encontrar en estado <b>Activa</b> y coincidir el DNI con el del afectado.</li></ol>
      En ambos casos se debe agrupar la información en un <b>array de String</b> que contenga el DNI del afectado y el nombre del último estado de la orden consultada, para luego ser validada. Modelar la dinámica del escenario del caso de uso descripto.</li>
    <li>Diseñar una forma de implementar un mecanismo que permita modificar el <b>comportamiento variable de la clase CajaDeSeguridad</b>, de acuerdo con la situación en la que se encuentra. Modelar la dinámica del escenario del caso de uso descripto.</li></ol>
    <table><tr><th>Para los puntos 1 y 2, se espera que el estudiante plantee:</th><th>Punto 1</th><th>Punto 2</th></tr>
    <tr><td style="text-align:left">A. La <b>vista de diseño de la estructura</b> utilizando un diagrama de clases que incluya la signatura completa de los métodos utilizados y la especificación completa de los atributos, que muestre el rediseño resultante de la aplicación del patrón.</td><td>14</td><td>14</td></tr>
    <tr><td style="text-align:left">B. La <b>vista dinámica</b> utilizando un diagrama de secuencia, que modele el comportamiento resultante al rediseño aplicando el patrón.</td><td>14</td><td>6</td></tr>
    <tr><td style="text-align:left">C. La <b>especificación del comportamiento</b> de los métodos utilizados en la dinámica con una descripción textual o pseudocódigo.</td><td>7</td><td>5</td></tr>
    <tr><td style="text-align:right"><b>Puntaje total por patrón</b></td><td>35</td><td>25</td></tr></table>
    <p class="tip">La parte 1 (teórico, 40 puntos) se tomó aparte. El enunciado se pasó en limpio de las fotos de un parcial; no se publican (tienen la resolución y la nota de un alumno).</p></div>"""
    h += '<h2>Enunciado</h2><h3>Dominio: Cajas de seguridad robotizadas</h3><p><b>Glosario</b></p><ul class="glos">' + ''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in CJ_GLOS) + '</ul>'
    h += """<p><b>Descripción del dominio.</b> Una empresa líder en el alquiler de cajas de seguridad incorpora cajas robotizadas: no necesitan a una persona de la empresa para operar, sino que hay una bóveda donde se almacenan las cajas y un despacho con una terminal de operación para el cliente. Dentro de la bóveda, un brazo robótico gestiona la caja, recibiendo el número de la caja, que indica su ubicación.</p>
    <p><b>Estructura de las bóvedas.</b> Están en lugares no tradicionales (centros comerciales, edificios de oficinas) y dan servicio 24/7. Cada bóveda se organiza en corredores y cada corredor se divide en celdas de diferentes tamaños. Cada celda se identifica con una letra y dos números de dos dígitos (columna y fila): la caja B0576 está en el corredor B, columna 05, fila 76. Una vez asignados los números, las cajas se registran en estado <b>Disponible</b>, listas para ser contratadas.</p>
    <p><b>Cajas de seguridad.</b> Hay 4 tipos según su tamaño, cada uno con un precio diferenciado. El cliente usa la llave que se le entrega al contratar para abrir la caja una vez que el brazo robótico se la entrega; aunque el contrato pida acceso concurrente de más de una persona, alcanza con una llave.</p>
    <p><b>Contrato, titulares y personas autorizadas.</b> Para contratar una caja el cliente firma un contrato que especifica los titulares y los autorizados. Se confecciona un contrato por cada caja; se indica si el acceso es indistinto o si requiere concurrencia (autenticarse 2 o más personas). Cada persona con acceso recibe una llave. El contrato incluye un seguro de 50.000 dólares, ampliable hasta 300.000, y es anual.</p>
    <p><b>Acceso a las cajas.</b> Para llegar al despacho el cliente pasa controles de seguridad; ante una falla se le restringe el acceso. Validado el acceso, el sistema le da al brazo robótico el número de caja, que la extrae de la bóveda y la lleva al compartimento del cliente; cuando el cliente la deja, el brazo la vuelve a ubicar. <b>Mantenimiento:</b> una vez por año se prueban los brazos con cajas no alquiladas; el código grabado en la caja puede dañarse y tener o no reparación.</p>
    <p><b>Objetivo del producto:</b> gestionar clientes que contratan servicios de alquiler de cajas de seguridad, y gestionar y controlar el acceso a las cajas robotizadas de quienes estén autorizados. <b>Alcances:</b> tipos de cajas, cajas, contratos de alquiler, clientes y accesos. <b>No contempla:</b> cobros ni turnos.</p>"""
    h += P1.tabla_rn(CJ_RN8)
    h += '<h3>Caso de uso 30 · Registrar solicitudes de acceso forzado a caja de seguridad</h3>' + P1.tabla_cu(*CJ_CU)
    h += P1.hoja_diagrama('Lo que da la cátedra · Máquina de estados de la clase CajaDeSeguridad', cj_maquina(),
                          '<p>Así la da la cátedra: solo con el /método() y la [condición] de cada transición.</p>')
    h += ('<h3>Lo que da la cátedra · Realización de análisis del CU 30 (vista estática)</h3><p>El diagrama de clases de análisis, pasado a una tabla. En negrita, lo que se toca al rediseñar.</p>' + tabla_analisis(CJ_AN) +
          '<h3>Lo que da la cátedra · Vista dinámica (resumida por paso del caso de uso)</h3>' +
          '<table class="an"><tr><th>Pasos</th><th>Mensajes</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in CJ_DIN) + '</table>')
    h += """<h2>Resolución</h2>
    <div class="porque"><b>Cómo se lee la consigna.</b> Punto 1: dos servicios externos con interfaces distintas (JSON con fechas en texto y desordenadas; XML ya ordenado) que el gestor tiene que usar igual → <b>Adapter</b>: una interfaz común y un adaptador por servicio. El <b>enganche</b> es <i>validarOrdenJudicial()</i> (paso 12), que en el análisis llamaba a <i>InterfazOrdenJudicial.consultarOrden()</i>. Punto 2: «comportamiento variable según la situación» de CajaDeSeguridad → <b>State</b> sobre la máquina de estados de la caja; el enganche es <i>actualizarEstadoCajaSeguridad()</i> (paso 18), que buscaba el Estado ConAccesoForzado y se lo pasaba a la caja.</div>
    <h3>Punto 1 · Adapter</h3>
    <ul><li><b>Cliente (Target):</b> <i>GestorSolicitudAcceso</i>, que conoce solo la interfaz. <b>Interfaz (Target):</b> <i>«interface» IAdaptadorSistemaJudicial</i>, con <i>consultarOrden()</i> (devuelve el array de String que pide la consigna: DNI y nombre del último estado) y <i>esOrdenVigente()</i> (la regla de vigencia cambia según la justicia: Vigente o Activa).</li>
    <li><b>Adaptadores:</b> <i>AdaptadorJusticiaCordoba</i> (interpreta el JSON, convierte las fechas y ordena el historial) y <i>AdaptadorJusticiaPBA</i> (interpreta el XML). Los dos tienen <b>exactamente la misma firma</b> que la interfaz.</li>
    <li><b>Adaptados:</b> los servicios externos <i>ServicioJusticiaCordoba</i> y <i>ServicioJusticiaPBA</i>. Desaparece <i>InterfazOrdenJudicial</i>: su lugar lo ocupa el adaptador.</li>
    <li>Se agrega la elección de la jurisdicción (pasos 8 y 9), que el análisis no tenía: con ella el gestor crea el adaptador que corresponde.</li></ul>"""
    h += P1.hoja_larga('Punto 1 · A · Vista de diseño de la estructura con Adapter', cj_clases_adapter(),
                       '<p>Punteada con triángulo vacío = realización de la interfaz. Solo están las clases que cambian; las demás quedan como en el análisis.</p>')
    h += P1.hoja_larga('Punto 1 · B · Secuencia del escenario (Córdoba), con el rediseño', cj_secuencia_adapter()[0],
                       '<p>Las notas marcan lo que cambió. Si se elige PBA, el mismo diagrama con :AdaptadorJusticiaPBA, <i>consultarExpedienteJudicial()</i> e <i>interpretarXML()</i>, sin convertir ni ordenar.</p>')
    h += '<h3>Punto 1 · C · Especificación</h3>' + pseudo(CJ_PSEUDO_ADAPTER)
    h += """<p><b>Principios:</b> abierto/cerrado (otra jurisdicción es otro adaptador; el gestor no cambia), inversión de dependencias y programar hacia la interfaz (el gestor depende de IAdaptadorSistemaJudicial), responsabilidad única (la conversión de cada formato queda en su adaptador) y protección de variaciones.</p>
    <h3>Punto 2 · State</h3>
    <ul><li><b>Contexto:</b> <i>CajaDeSeguridad</i>, con <i>estadoActual: EstadoCaja</i> y los métodos de la máquina, que delegan.</li>
    <li><b>Estado abstracto:</b> <i>EstadoCaja</i>, con un método por cada transición (recibe la caja como parámetro) y el comportamiento por defecto: error.</li>
    <li><b>Estados concretos:</b> los diez de la máquina; cada uno redefine solo las transiciones que salen de él y crea el estado siguiente.</li>
    <li>La caja no guarda historial de estados (en el análisis tenía una sola asociación a Estado), así que alcanza con <i>setEstado()</i>. <i>Estado</i> sigue existiendo para el contrato, que sí tiene historial.</li></ul>"""
    h += P1.hoja_larga('Punto 2 · A · Vista de diseño de la estructura con State', cj_clases_state(),
                       '<p>«abstract» y nombre en cursiva = clase abstracta. Los diez estados concretos heredan de EstadoCaja y redefinen solo lo suyo (sus parámetros tienen los mismos tipos que en EstadoCaja).</p>')
    h += P1.hoja_larga('Punto 2 · B · Secuencia del escenario, con el rediseño', cj_secuencia_state()[0],
                       '<p>En el escenario la caja está AsignadaAlCliente (el contrato es vigente) y pasa a ConAccesoForzado creando su solicitud.</p>')
    h += '<h3>Punto 2 · C · Especificación</h3>' + pseudo(CJ_PSEUDO_STATE)
    h += '<p><b>Principios:</b> abierto/cerrado (un estado nuevo es otra clase), responsabilidad única y alta cohesión (cada estado tiene solo su comportamiento), polimorfismo, inversión de dependencias (la caja conoce a EstadoCaja) y composición con delegación en lugar de condicionales.</p>'
    return documento(h)


# ═════════════════════════ Recuperatorio 29/11/2025 · FIA Fórmula 1 ═════════════════════════
def fia_clases_observer():
    C = {'GestorRegistrarOrdenTraslado': dict(x=8, y=8, w=390, est='control',
                                              at=['- observadores: IObservadorOrdenTraslado[]', '- jefeEquipo: MiembroEquipo', '- ordenCreada: OrdenTraslado', '- datosOT: String'],
                                              met=['+ validarNotificaciones(): void', '+ crearObservadores(formas: boolean[]): void',
                                                   '+ suscribir(o: IObservadorOrdenTraslado): void', '+ quitar(o: IObservadorOrdenTraslado): void', '+ notificar(): void',
                                                   '+ armarDatosOT(): String', '+ finCU(): void']),
         'ISujetoOrdenTraslado': dict(x=470, y=8, w=330, est='interface',
                                      met=['+ suscribir(o: IObservadorOrdenTraslado): void', '+ quitar(o: IObservadorOrdenTraslado): void', '+ notificar(): void']),
         'IObservadorOrdenTraslado': dict(x=470, y=170, w=330, est='interface', met=['+ actualizar(datosOT: String): void']),
         'InterfazMail': dict(x=320, y=330, w=250, est='boundary', at=['- mail: String'],
                              met=['+ new(mail: String)', '+ actualizar(datosOT: String): void', '- enviarNotificacion(mail: String, texto: String): void']),
         'InterfazSMS': dict(x=600, y=330, w=270, est='boundary', at=['- telefono: String'],
                             met=['+ new(telefono: String)', '+ actualizar(datosOT: String): void', '- enviarNotificacion(tel: String, texto: String): void']),
         'InterfazWhatsApp': dict(x=900, y=330, w=270, est='boundary', at=['- telefono: String'],
                                  met=['+ new(telefono: String)', '+ actualizar(datosOT: String): void', '- enviarMensaje(tel: String, texto: String): void']),
         'Escuderia': dict(x=8, y=330, w=250, est='entity', at=['- nombre: String'], met=['+ buscarJefeDeEquipo(): MiembroEquipo']),
         'MiembroEquipo': dict(x=8, y=470, w=280, est='entity',
                               at=['- mail: String', '- telefono: String', '- notificacionMail: boolean', '- notificacionSMS: boolean', '- notificacionWhatsApp: boolean'],
                               met=['+ esJefeDeEquipo(): boolean', '+ validarFormasNotificacion(): boolean[]', '+ getMail(): String', '+ getTelefono(): String'])}
    A = [('GestorRegistrarOrdenTraslado', 'ISujetoOrdenTraslado', '', 'real'), ('GestorRegistrarOrdenTraslado', 'IObservadorOrdenTraslado', 'observadores 0..*', 'nav'),
         ('InterfazMail', 'IObservadorOrdenTraslado', '', 'real'), ('InterfazSMS', 'IObservadorOrdenTraslado', '', 'real'), ('InterfazWhatsApp', 'IObservadorOrdenTraslado', '', 'real'),
         ('GestorRegistrarOrdenTraslado', 'Escuderia', 'escuderia 1', 'nav'), ('Escuderia', 'MiembroEquipo', 'jefeEquipo 1', 'nav')]
    return clases(C, A, 1190, 640)


def fia_secuencia_observer():
    P = [('g', ':GestorRegistrarOrdenTraslado', 'control'), ('esc', 'delUMLogueado:Escuderia', 'entity'), ('mie', ':MiembroEquipo', 'entity'),
         ('jef', 'jefeEquipo:MiembroEquipo', 'entity'), ('im', ':InterfazMail', 'boundary'), ('is', ':InterfazSMS', 'boundary')]
    M = [('nota', 'g', 'Pasos 1 a 13 (la orden ya está creada): igual que el análisis o, con State, el punto 2'),
         ('m', 'g', 'g', 'validarNotificaciones()'), ('m', 'g', 'esc', 'buscarJefeDeEquipo()'),
         ('loop', 'mientras haya miembros de equipo', 'esc', 'mie'), ('m', 'esc', 'mie', 'esJefeDeEquipo()'), ('fin',),
         ('m', 'g', 'jef', 'validarFormasNotificacion()'), ('m', 'g', 'jef', 'getMail()'), ('m', 'g', 'jef', 'getTelefono()'),
         ('m', 'g', 'g', 'crearObservadores(formas)'), ('nota', 'g', 'Observer: uno por cada forma activa (en el escenario, mail y SMS)'),
         ('m', 'g', 'im', 'new(mail)'), ('m', 'g', 'is', 'new(telefono)'),
         ('m', 'g', 'g', 'suscribir(interfazMail)'), ('m', 'g', 'g', 'suscribir(interfazSMS)'),
         ('m', 'g', 'g', 'armarDatosOT()'), ('m', 'g', 'g', 'notificar()'),
         ('loop', 'para cada observador suscripto', 'g', 'is'),
         ('m', 'g', 'im', 'actualizar(datosOT)'), ('m', 'im', 'im', 'enviarNotificacion(mail, texto)'),
         ('m', 'g', 'is', 'actualizar(datosOT)'), ('m', 'is', 'is', 'enviarNotificacion(telefono, texto)'), ('fin',),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=170, por_hoja=None)


FIA_ESTADOS = [('Creada', ['aprobar(ot, fh, resp)', 'rechazar(ot, fh, resp)', 'validarAprobacion(ot, fh)', 'cancelar(ot, fh, resp)']),
               ('Aprobada', ['comenzarPreparacion(ot, fh, resp)', 'cancelar(ot, fh, resp)']),
               ('EnPreparacion', ['finalizarPreparacion(ot, fh, resp)', 'cancelar(ot, fh, resp)']),
               ('ListaParaEnvio', ['comenzarTraslado(ot, fh, resp)', 'cancelar(ot, fh, resp)']),
               ('EnTraslado', ['registrarLlegadaADestino(ot, fh, resp)']),
               ('EnDestino', ['revisarContenido(ot, fh, resp, pendiente, ok)']),
               ('Rechazada', []), ('Cancelada', []), ('Incompleta', []), ('Exitosa', [])]


def fia_clases_state():
    C = {'GestorRegistrarOrdenTraslado': dict(x=8, y=8, w=340, est='control', at=['- ordenCreada: OrdenTraslado', '- usuarioLogueado: MiembroEquipo'],
                                              met=['+ generarOrdenTraslado(): void', '+ buscarEstadoContenedor(): void']),
         'OrdenTraslado': dict(x=410, y=8, w=500, est='entity',
                               at=['- fechaCreacion: DateTime', '- fechaLlegadaEsperada: Date', '- fechaUltimaSalidaPosible: Date', '- estadoActual: EstadoOrdenTraslado'],
                               met=['+ new(origen: Locacion, destino: Locacion, fLlegada: Date, fSalida: Date,', '          resp: MiembroEquipo, esJefe: boolean, fh: DateTime)',
                                    '+ crearEstadoInicial(esJefe: boolean): EstadoOrdenTraslado', '+ aprobar(fh: DateTime, resp: MiembroEquipo): void',
                                    '+ rechazar(fh: DateTime, resp: MiembroEquipo): void', '+ validarAprobacion(fh: DateTime): void', '+ cancelar(fh: DateTime, resp: MiembroEquipo): void',
                                    '+ comenzarPreparacion(fh: DateTime, resp: MiembroEquipo): void', '+ finalizarPreparacion(fh: DateTime, resp: MiembroEquipo): void',
                                    '+ comenzarTraslado(fh: DateTime, resp: MiembroEquipo): void', '+ registrarLlegadaADestino(fh: DateTime, resp: MiembroEquipo): void',
                                    '+ revisarContenido(fh: DateTime, resp: MiembroEquipo, pendiente: boolean, ok: boolean): void',
                                    '+ crearCambioEstado(fh: DateTime, e: EstadoOrdenTraslado, resp: MiembroEquipo): void', '+ getCambioEstadoActual(): CambioEstado',
                                    '+ setEstado(e: EstadoOrdenTraslado): void', '+ crearDetallesOT(): void']),
         'CambioEstado': dict(x=1010, y=8, w=350, est='entity', at=['- fechaHoraInicio: DateTime', '- fechaHoraFin: DateTime', '- estado: EstadoOrdenTraslado', '- responsable: MiembroEquipo'],
                              met=['+ new(fh: DateTime, e: EstadoOrdenTraslado, r: MiembroEquipo)', '+ esActual(): boolean', '+ setFechaHoraFin(fh: DateTime): void']),
         'EstadoOrdenTraslado': dict(x=410, y=345, w=500, est='entity', abst=True, at=['- nombre: String'],
                                     met=['+ getNombre(): String', '+ aprobar(ot: OrdenTraslado, fh: DateTime, resp: MiembroEquipo): void', '+ rechazar(ot, fh, resp): void',
                                          '+ validarAprobacion(ot: OrdenTraslado, fh: DateTime): void', '+ cancelar(ot, fh, resp): void', '+ comenzarPreparacion(ot, fh, resp): void',
                                          '+ finalizarPreparacion(ot, fh, resp): void', '+ comenzarTraslado(ot, fh, resp): void', '+ registrarLlegadaADestino(ot, fh, resp): void',
                                          '+ revisarContenido(ot, fh, resp, pendiente: boolean, ok: boolean): void',
                                          '# cambiarEstado(ot: OrdenTraslado, fh: DateTime, nuevo: EstadoOrdenTraslado, resp: MiembroEquipo): void'])}
    izq, der, abajo = FIA_ESTADOS[:3], FIA_ESTADOS[3:6], FIA_ESTADOS[6:]
    for col, x, w in ((izq, 80, 290), (der, 1000, 300)):
        y = 345
        for n, ms in col:
            C[n] = dict(x=x, y=y, w=w, est='entity', met=['+ ' + m + ': void' for m in ms])
            y += 44 + 11.5 * len(ms) + 12
    for i, (n, _) in enumerate(abajo):
        C[n] = dict(x=320 + 175 * i, y=640, w=150, est='entity')
    A = [('GestorRegistrarOrdenTraslado', 'OrdenTraslado', 'ordenCreada', 'nav'), ('OrdenTraslado', 'CambioEstado', 'cambiosEstado 1..*', 'comp'),
         ('OrdenTraslado', 'EstadoOrdenTraslado', 'estadoActual 1', 'nav'), ('CambioEstado', 'EstadoOrdenTraslado', 'estado 1', 'nav')]
    A += [(n, 'EstadoOrdenTraslado', '', 'gen') for n, _ in FIA_ESTADOS]
    return clases(C, A, 1370, 700)


def fia_secuencia_state():
    P = [('g', ':GestorRegistrarOrdenTraslado', 'control'), ('est', ':Estado', 'entity'), ('ot', 'nueva:OrdenTraslado', 'entity'), ('cre', 'creada:Creada', 'entity'),
         ('ce', 'nuevo:CambioEstado', 'entity'), ('det', ':DetalleOT', 'entity'), ('cont', ':Contenedor', 'entity')]
    M = [('nota', 'g', 'Pasos 1 a 12: igual que el análisis'),
         ('m', 'g', 'g', 'generarOrdenTraslado()'), ('m', 'g', 'g', 'buscarEstadoContenedor()'),
         ('nota', 'g', 'State: ya no se busca el Estado Creada de la OT; sí el del contenedor (no tiene State)'),
         ('loop', 'mientras haya estados', 'g', 'est'), ('m', 'g', 'est', 'esAmbitoContenedor()'), ('m', 'g', 'est', 'esAsignadoAOrden()'), ('fin',),
         ('m', 'g', 'ot', 'new(origen, destino, fLlegada, fSalida, logueado, esJefe = falso, fechaHoraActual)'),
         ('m', 'ot', 'ot', 'crearEstadoInicial(esJefe)'), ('nota', 'ot', '[la crea el Jefe de Equipo = NO] → Creada'),
         ('m', 'ot', 'cre', 'new()'),
         ('m', 'ot', 'ot', 'crearCambioEstado(fechaHora, creada, logueado)'), ('m', 'ot', 'ce', 'new(fechaHora, creada, logueado)'),
         ('m', 'ot', 'ot', 'setEstado(creada)'),
         ('m', 'ot', 'ot', 'crearDetallesOT()'),
         ('loop', 'mientras haya contenedores asignados', 'ot', 'cont'), ('m', 'ot', 'det', 'new(contenedor, elementos)'), ('m', 'det', 'cont', 'asignarAOT(estadoAsignadoAOrden)'), ('fin',),
         ('nota', 'g', 'Sigue el paso 14 (el punto 1, Observer)')]
    return secuencia(P, M, ancho_col=165, por_hoja=None)


FIA_PSEUDO_OBS = [
    ('GestorRegistrarOrdenTraslado (sujeto concreto: implementa ISujetoOrdenTraslado)', """validarNotificaciones()
    jefeEquipo = escuderia.buscarJefeDeEquipo()
    formas = jefeEquipo.validarFormasNotificacion()          [mail, SMS, WhatsApp] activas o no
    crearObservadores(formas)
    datosOT = armarDatosOT()                                 número, origen, destino, fechas, elementos y contenedores
    notificar()
crearObservadores(formas)
    si formas[mail]     entonces suscribir(new InterfazMail(jefeEquipo.getMail()))
    si formas[SMS]      entonces suscribir(new InterfazSMS(jefeEquipo.getTelefono()))
    si formas[WhatsApp] entonces suscribir(new InterfazWhatsApp(jefeEquipo.getTelefono()))
suscribir(o)       observadores.agregar(o)
quitar(o)          observadores.quitar(o)
notificar()        para cada o de observadores: o.actualizar(datosOT)"""),
    ('Observadores concretos (implementan IObservadorOrdenTraslado; la solución es push: reciben los datos)', """InterfazMail.actualizar(datosOT)       enviarNotificacion(mail, "Se creó una orden de traslado que necesita su aprobación: " + datosOT)
InterfazSMS.actualizar(datosOT)        enviarNotificacion(telefono, resumen de datosOT)
InterfazWhatsApp.actualizar(datosOT)   enviarMensaje(telefono, resumen de datosOT)"""),
    ('Por qué sirve', """RN 6: si la OT no se aprueba en 12 horas se vuelve a avisar (CU 16): ese caso de uso usa los mismos observadores.
Un canal nuevo (por ejemplo, notificación push) es otra clase que implementa IObservadorOrdenTraslado: el gestor no cambia."""),
]

FIA_PSEUDO_STATE = [
    ('OrdenTraslado (contexto)', """new(origen, destino, fLlegada, fSalida, resp, esJefe, fh)
    guarda los datos;  fechaCreacion = fh
    estadoActual = crearEstadoInicial(esJefe)
    crearCambioEstado(fh, estadoActual, resp)
crearEstadoInicial(esJefe): EstadoOrdenTraslado
    si esJefe entonces devolver new Aprobada()   si no devolver new Creada()      (las dos transiciones iniciales de la máquina)
aprobar(fh, resp)               estadoActual.aprobar(this, fh, resp)
rechazar(fh, resp), validarAprobacion(fh), cancelar(fh, resp), comenzarPreparacion(fh, resp), finalizarPreparacion(fh, resp),
comenzarTraslado(fh, resp), registrarLlegadaADestino(fh, resp), revisarContenido(fh, resp, pendiente, ok): igual, delegan en estadoActual
crearCambioEstado(fh, e, resp)  cambiosEstado.agregar(new CambioEstado(fh, e, resp))
getCambioEstadoActual()         el CambioEstado de cambiosEstado con esActual() = verdadero
setEstado(e)                    estadoActual = e"""),
    ('EstadoOrdenTraslado (abstracta)', """todas las transiciones: por defecto, error «operación no válida para una orden en estado <nombre>»
cambiarEstado(ot, fh, nuevo, resp)            (protegido: lo usan los estados concretos)
    ot.getCambioEstadoActual().setFechaHoraFin(fh)
    ot.crearCambioEstado(fh, nuevo, resp)
    ot.setEstado(nuevo)"""),
    ('Estados concretos (cada transición de la máquina)', """Creada          aprobar:            cambiarEstado(ot, fh, new Aprobada(), resp)                        (CU 15)
                rechazar:           cambiarEstado(ot, fh, new Rechazada(), resp)                       (CU 15)
                validarAprobacion:  si pasaron 24 horas desde la creación: cambiarEstado(ot, fh, new Rechazada(), sistema)   (CU 16, RN 7; si no, sigue Creada)
                cancelar:           cambiarEstado(ot, fh, new Cancelada(), resp)                       (CU 21)
Aprobada        comenzarPreparacion: → EnPreparacion (CU 25);   cancelar: → Cancelada
EnPreparacion   finalizarPreparacion: → ListaParaEnvio (CU 18); cancelar: → Cancelada
ListaParaEnvio  comenzarTraslado: → EnTraslado (CU 26);         cancelar: → Cancelada   (RN 8: después ya no se cancela)
EnTraslado      registrarLlegadaADestino: → EnDestino (CU 20)
EnDestino       revisarContenido(ot, fh, resp, pendiente, ok):                                       (CU 27)
                    si pendiente: nada (sigue EnDestino)
                    si no y ok:   cambiarEstado(ot, fh, new Exitosa(), resp)
                    si no:        cambiarEstado(ot, fh, new Incompleta(), resp)
Rechazada, Cancelada, Incompleta, Exitosa: finales, no redefinen nada"""),
]


def doc_fia():
    h = ('<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>Recuperatorio 29/11/2025 · FIA Fórmula 1 (Observer y State): resolución</h1>'
         '<p>Las hojas anteriores son el enunciado de la cátedra, tal cual. Esta es una resolución propia de los dos puntos</p></div>')
    h += """<div class="porque"><b>Cómo se lee la consigna.</b> Punto 1 (25 pts): «informar al Jefe de Equipo de una forma flexible» cuando se registra una OT, por mail, SMS y/o WhatsApp (observación 5) → <b>Observer</b>: el gestor es el sujeto y cada canal un observador. El <b>enganche</b> es el paso 14: en el análisis, <i>validarNotificaciones()</i>, <i>enviarMail()</i> y <i>enviarSMS()</i> llamaban directo a InterfazMail e InterfazSMS (el gestor ya tenía <i>suscribir()</i>, <i>quitar()</i> y <i>notificar()</i>: era la pista).
    Punto 2 (35 pts): «comportamiento variable de la clase Orden de Traslado según la situación» → <b>State</b> sobre la máquina de estados de OrdenTraslado. El enganche es la creación de la OT (paso 13: <i>generarOrdenTraslado()</i>, que buscaba el Estado Creada con <i>esAmbitoOT()</i> y <i>esCreada()</i>).</div>
    <h3>Punto 1 · Observer</h3>
    <ul><li><b>Sujeto:</b> <i>«interface» ISujetoOrdenTraslado</i> (<i>suscribir, quitar, notificar</i>), que implementa <i>GestorRegistrarOrdenTraslado</i> (sujeto concreto, con la lista de observadores).</li>
    <li><b>Observador:</b> <i>«interface» IObservadorOrdenTraslado</i> con <i>actualizar(datosOT)</i>; la implementan <i>InterfazMail</i>, <i>InterfazSMS</i> e <i>InterfazWhatsApp</i> (observadores concretos), cada una creada con el destinatario (mail o teléfono del jefe de equipo).</li>
    <li>Solución <b>push</b>: el gestor arma los datos de la OT y se los pasa en <i>actualizar()</i>.</li></ul>"""
    h += P1.hoja_larga('Punto 1 · A · Vista de diseño de la estructura con Observer', fia_clases_observer(),
                       '<p>Punteada con triángulo vacío = realización de interfaz. Solo están las clases que participan del patrón.</p>')
    h += P1.hoja_larga('Punto 1 · B · Secuencia del paso 14, con el rediseño', fia_secuencia_observer()[0],
                       '<p>En el escenario, el jefe de equipo tiene activas las notificaciones por mail y por SMS.</p>')
    h += '<h3>Punto 1 · C · Especificación</h3>' + pseudo(FIA_PSEUDO_OBS)
    h += """<p><b>Principios:</b> abierto/cerrado (un canal nuevo no modifica al gestor), inversión de dependencias (el gestor conoce solo IObservadorOrdenTraslado), responsabilidad única (cada interfaz sabe enviar por su canal) y bajo acoplamiento.</p>
    <h3>Punto 2 · State</h3>
    <ul><li><b>Contexto:</b> <i>OrdenTraslado</i>, con <i>estadoActual</i> y un método por cada transición de la máquina, que delega. Al crearse decide su estado inicial (las dos transiciones iniciales: Creada o Aprobada según quién la crea).</li>
    <li><b>Estado abstracto:</b> <i>EstadoOrdenTraslado</i>, con el comportamiento por defecto (error) y <i>cambiarEstado()</i>, que comparten todos: cierra el cambio de estado actual, crea el nuevo y se lo pone a la orden.</li>
    <li><b>Estados concretos:</b> los diez de la máquina; cada uno redefine solo sus transiciones. Se mantiene el historial (<i>CambioEstado</i>, con el responsable, como pedía el análisis), que ahora apunta al objeto estado.</li></ul>"""
    h += P1.hoja_larga('Punto 2 · A · Vista de diseño de la estructura con State', fia_clases_state(),
                       '<p>«abstract» y cursiva = clase abstracta; # = protegido. Los parámetros de los estados concretos tienen los mismos tipos que en la clase abstracta.</p>')
    h += P1.hoja_larga('Punto 2 · B · Secuencia de la creación de la OT (paso 13), con el rediseño', fia_secuencia_state()[0],
                       '<p>Como el escenario es la creación, el patrón se ve en el estado inicial: lo decide la orden y ya no se busca entre los objetos Estado.</p>')
    h += '<h3>Punto 2 · C · Especificación</h3>' + pseudo(FIA_PSEUDO_STATE)
    h += '<p><b>Principios:</b> abierto/cerrado, responsabilidad única y alta cohesión (cada estado con su comportamiento), polimorfismo, inversión de dependencias (la orden conoce a EstadoOrdenTraslado) y composición con delegación en lugar de condicionales.</p>'
    return documento(h)


# ═════════════════════════ Tipo 3º parcial 2025 · Consultorio de Salud Mental ═════════════════════════
def cs_clases_observer():
    C = {'GestorAusenciasProfesional': dict(x=8, y=8, w=400, est='control',
                                            at=['- observadores: IObservadorAusencia[]', '- destinatarios: String[][]', '- mensajes: String[]',
                                                '- profesionalSeleccionado: Profesional', '- turnosACancelar: Turno[]'],
                                            met=['+ obtenerContactosPacientes(): void', '+ armarNotificaciones(): void', '+ crearObservadores(): void',
                                                 '+ suscribir(o: IObservadorAusencia): void', '+ quitar(o: IObservadorAusencia): void', '+ notificar(): void', '+ finCU(): void']),
         'ISujetoAusencia': dict(x=560, y=8, w=320, est='interface',
                                 met=['+ suscribir(o: IObservadorAusencia): void', '+ quitar(o: IObservadorAusencia): void', '+ notificar(): void']),
         'IObservadorAusencia': dict(x=560, y=170, w=400, est='interface', met=['+ actualizar(destinatarios: String[][], mensajes: String[]): void']),
         'InterfazCorreo': dict(x=560, y=330, w=350, est='boundary', met=['+ actualizar(destinatarios: String[][], mensajes: String[]): void', '- enviarCorreo(correo: String, msj: String): void']),
         'InterfazSMS': dict(x=930, y=330, w=350, est='boundary', met=['+ actualizar(destinatarios: String[][], mensajes: String[]): void', '- enviarSMS(telefono: String, msj: String): void']),
         'Turno': dict(x=320, y=370, w=210, est='entity', at=['- fecha: Date', '- horaInicio: Time'], met=['+ obtenerContactoPac(): String[]', '+ getDatos(): String']),
         'Paciente': dict(x=320, y=520, w=210, est='entity', at=['- correo: String', '- telefono: String'], met=['+ getCorreo(): String', '+ getTelefono(): String']),
         'Profesional': dict(x=8, y=240, w=280, est='entity', at=['- correo: String', '- telefono: String'], met=['+ getCorreo(): String', '+ getTelefono(): String', '+ getDatosProfesional(): String'])}
    A = [('GestorAusenciasProfesional', 'ISujetoAusencia', '', 'real'), ('GestorAusenciasProfesional', 'IObservadorAusencia', 'observadores 0..*', 'nav'),
         ('InterfazCorreo', 'IObservadorAusencia', '', 'real'), ('InterfazSMS', 'IObservadorAusencia', '', 'real'),
         ('Turno', 'Paciente', 'paciente 1', 'nav'), ('GestorAusenciasProfesional', 'Turno', 'turnosACancelar', 'nav'),
         ('GestorAusenciasProfesional', 'Profesional', 'profesionalSeleccionado 1', 'nav')]
    return clases(C, A, 1290, 620)


def cs_secuencia_observer():
    P = [('g', ':GestorAusenciasProfesional', 'control'), ('t', ':Turno', 'entity'), ('pac', ':Paciente', 'entity'), ('pro', 'seleccionado:Profesional', 'entity'),
         ('ic', ':InterfazCorreo', 'boundary'), ('is', ':InterfazSMS', 'boundary')]
    M = [('nota', 'g', 'Pasos 1 a 18 (turnos cancelados): igual que el análisis o, con State, el punto 2'),
         ('m', 'g', 'g', 'obtenerContactosPacientes()'),
         ('loop', 'mientras haya turnos cancelados que notificar', 'g', 'pac'), ('m', 'g', 't', 'obtenerContactoPac()'), ('m', 't', 'pac', 'getCorreo()'), ('m', 't', 'pac', 'getTelefono()'),
         ('m', 'g', 't', 'getDatos()'), ('fin',),
         ('m', 'g', 'g', 'armarNotificaciones()'), ('m', 'g', 'pro', 'getDatosProfesional()'), ('m', 'g', 'pro', 'getCorreo()'), ('m', 'g', 'pro', 'getTelefono()'),
         ('nota', 'g', 'Observer: un mensaje por paciente y uno para el profesional (rango y cantidades)'),
         ('m', 'g', 'g', 'crearObservadores()'), ('m', 'g', 'ic', 'new()'), ('m', 'g', 'is', 'new()'),
         ('m', 'g', 'g', 'suscribir(interfazCorreo)'), ('m', 'g', 'g', 'suscribir(interfazSMS)'),
         ('m', 'g', 'g', 'notificar()'),
         ('loop', 'para cada observador suscripto', 'g', 'is'),
         ('m', 'g', 'ic', 'actualizar(destinatarios, mensajes)'), ('m', 'ic', 'ic', '*enviarCorreo(correo, msj)'),
         ('m', 'g', 'is', 'actualizar(destinatarios, mensajes)'), ('m', 'is', 'is', '*enviarSMS(telefono, msj)'), ('fin',),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=165, por_hoja=None)


CS_ESTADOS = [('Libre', ['solicitar(t, fh, pac)', 'noDisponible(t, fh)']),
              ('Solicitado', ['liberar(t, fh)', 'verificarDiaTurno(t, fh)', 'confirmar(t, fh)', 'cancelar(t, fh, motivo)']),
              ('Ocupado', ['liberar(t, fh)', 'cancelar(t, fh, motivo)', 'pacientePresente(t, fh)', 'verificarAsistencia(t, fh)']),
              ('Cancelado', []), ('NoDisponible', []), ('Asistido', []), ('NoAsistido', [])]


def cs_clases_state():
    C = {'Turno': dict(x=380, y=8, w=500, est='entity',
                       at=['- fecha: Date', '- horaInicio: Time', '- horaFinEsperada: Time', '- estadoActual: EstadoTurno', '- paciente: Paciente'],
                       met=['+ new(fecha: Date, horaInicio: Time, horaFin: Time)', '+ solicitar(fh: DateTime, pac: Paciente): void', '+ liberar(fh: DateTime): void',
                            '+ verificarDiaTurno(fh: DateTime): void', '+ confirmar(fh: DateTime): void', '+ cancelar(fh: DateTime, motivo: MotivoCancelacion): void',
                            '+ noDisponible(fh: DateTime): void', '+ pacientePresente(fh: DateTime): void', '+ verificarAsistencia(fh: DateTime): void',
                            '+ getNombreEstado(): String', '+ sePuedeCancelar(): boolean', '+ sumarCancelacionPaciente(): void',
                            '+ getCambioEstadoActual(): CambioEstado', '+ agregarCambioEstado(ce: CambioEstado): void', '+ setEstado(e: EstadoTurno): void']),
         'Paciente': dict(x=8, y=8, w=320, est='entity', at=['- cantCancelaciones: int'], met=['+ actualizarCantidadCancelaciones(): void', '+ seTePuedeCancelarTurno(): boolean']),
         'CambioEstado': dict(x=990, y=8, w=350, est='entity', at=['- fechaHoraInicio: DateTime', '- fechaHoraFin: DateTime', '- estado: EstadoTurno', '- motivoCancelacion: MotivoCancelacion'],
                              met=['+ new(fh: DateTime, e: EstadoTurno, m: MotivoCancelacion)', '+ esActual(): boolean', '+ setFechaHoraFin(fh: DateTime): void']),
         'EstadoTurno': dict(x=380, y=330, w=500, est='entity', abst=True, at=['- nombre: String'],
                             met=['+ getNombre(): String', '+ solicitar(t: Turno, fh: DateTime, pac: Paciente): void', '+ liberar(t: Turno, fh: DateTime): void',
                                  '+ verificarDiaTurno(t: Turno, fh: DateTime): void', '+ confirmar(t: Turno, fh: DateTime): void',
                                  '+ cancelar(t: Turno, fh: DateTime, motivo: MotivoCancelacion): void', '+ noDisponible(t: Turno, fh: DateTime): void',
                                  '+ pacientePresente(t: Turno, fh: DateTime): void', '+ verificarAsistencia(t: Turno, fh: DateTime): void',
                                  '# cambiarEstado(t: Turno, fh: DateTime, nuevo: EstadoTurno, m: MotivoCancelacion): void'])}
    izq, der, abajo = CS_ESTADOS[:2], CS_ESTADOS[2:3], CS_ESTADOS[3:]
    for col, x, w in ((izq, 60, 270), (der, 990, 280)):
        y = 330
        for n, ms in col:
            C[n] = dict(x=x, y=y, w=w, est='entity', met=['+ ' + m + ': void' for m in ms])
            y += 44 + 11.5 * len(ms) + 12
    for i, (n, _) in enumerate(abajo):
        C[n] = dict(x=300 + 180 * i, y=590, w=150, est='entity')
    A = [('Turno', 'Paciente', 'paciente 1', 'nav'), ('Turno', 'CambioEstado', 'cambiosEstado 1..*', 'comp'),
         ('Turno', 'EstadoTurno', 'estadoActual 1', 'nav'), ('CambioEstado', 'EstadoTurno', 'estado 1', 'nav')]
    A += [(n, 'EstadoTurno', '', 'gen') for n, _ in CS_ESTADOS]
    return clases(C, A, 1350, 650)


def cs_secuencia_state():
    P = [('g', ':GestorAusenciasProfesional', 'control'), ('t', ':Turno', 'entity'), ('pac', ':Paciente', 'entity'), ('sol', 'actual:Solicitado', 'entity'),
         ('ce', 'actual:CambioEstado', 'entity'), ('can', 'nuevo:Cancelado', 'entity'), ('nce', 'nuevo:CambioEstado', 'entity')]
    M = [('nota', 'g', 'Pasos 1 a 10: igual que el análisis'),
         ('m', 'g', 'g', 'contarTurnosPorEstado()'),
         ('loop', 'para cada turno del rango', 'g', 'sol'), ('m', 'g', 't', 'getNombreEstado()'), ('m', 't', 'sol', 'getNombre()'), ('fin',),
         ('nota', 'g', 'State: antes recorría los CambioEstado (*sosActual) y le pedía el nombre al Estado'),
         ('nota', 'g', 'Pasos 12 a 17: igual que el análisis (motivos, confirmación, sePuedeCancelar)'),
         ('m', 'g', 'g', 'cancelarTurnos()'), ('m', 'g', 'g', 'getFechaHora()'),
         ('nota', 'g', 'State: ya no busca el Estado Cancelado (sale el loop *sosCancelado)'),
         ('loop', 'mientras haya turnos dentro del rango', 'g', 'nce'),
         ('m', 'g', 't', 'cancelar(fechaHora, motivoSeleccionado)'), ('m', 't', 'sol', 'cancelar(this, fechaHora, motivo)'),
         ('nota', 'sol', 'State: el turno delega en su estado actual'),
         ('m', 'sol', 't', 'sumarCancelacionPaciente()'), ('m', 't', 'pac', 'actualizarCantidadCancelaciones()'),
         ('m', 'sol', 'can', 'new()'), ('m', 'sol', 'sol', 'cambiarEstado(t, fh, cancelado, motivo)'),
         ('m', 'sol', 't', 'getCambioEstadoActual()'), ('m', 'sol', 'ce', 'setFechaHoraFin(fechaHora)'), ('m', 'sol', 'nce', 'new(fechaHora, cancelado, motivo)'),
         ('m', 'sol', 't', 'agregarCambioEstado(nuevoCE)'), ('m', 'sol', 't', 'setEstado(cancelado)'), ('fin',),
         ('nota', 'g', 'Pasos 19 y 20: el punto 1 (Observer)')]
    return secuencia(P, M, ancho_col=165, por_hoja=None)


CS_PSEUDO_OBS = [
    ('GestorAusenciasProfesional (sujeto concreto: implementa ISujetoAusencia)', """obtenerContactosPacientes()
    para cada turno de turnosACancelar: destinatarios.agregar(turno.obtenerContactoPac())     [correo, teléfono]
                                        mensajes.agregar(fecha y hora del turno + nombre, apellido y servicio del profesional)
armarNotificaciones()
    destinatarios.agregar([profesionalSeleccionado.getCorreo(), profesionalSeleccionado.getTelefono()])
    mensajes.agregar(rango + cantidad de turnos libres cancelados + cantidad de solicitados cancelados)     (paso 20)
crearObservadores()
    suscribir(new InterfazCorreo());   suscribir(new InterfazSMS())       (correo y SMS, paso 19)
suscribir(o)       observadores.agregar(o)
quitar(o)          observadores.quitar(o)
notificar()        para cada o de observadores: o.actualizar(destinatarios, mensajes)"""),
    ('Observadores concretos (implementan IObservadorAusencia; solución push)', """InterfazCorreo.actualizar(destinatarios, mensajes)
    para i desde 0 mientras i < tamaño(destinatarios): enviarCorreo(destinatarios[i][0], mensajes[i])
InterfazSMS.actualizar(destinatarios, mensajes)
    para i desde 0 mientras i < tamaño(destinatarios): enviarSMS(destinatarios[i][1], mensajes[i])"""),
]

CS_PSEUDO_STATE = [
    ('Turno (contexto)', """new(fecha, horaInicio, horaFin)   guarda los datos; estadoActual = new Libre(); agregarCambioEstado(new CambioEstado(ahora, estadoActual, nulo))   (CU 4)
cancelar(fh, motivo)              estadoActual.cancelar(this, fh, motivo)
solicitar, liberar, verificarDiaTurno, confirmar, noDisponible, pacientePresente, verificarAsistencia: igual, delegan
getNombreEstado(): String         devolver estadoActual.getNombre()
sumarCancelacionPaciente()        paciente.actualizarCantidadCancelaciones()
getCambioEstadoActual()           el CambioEstado con esActual() = verdadero
agregarCambioEstado(ce)           cambiosEstado.agregar(ce)
setEstado(e)                      estadoActual = e"""),
    ('EstadoTurno (abstracta)', """todas las transiciones: por defecto, error «operación no válida para un turno en estado <nombre>»
cambiarEstado(t, fh, nuevo, motivo)        (protegido)
    t.getCambioEstadoActual().setFechaHoraFin(fh)
    t.agregarCambioEstado(new CambioEstado(fh, nuevo, motivo))
    t.setEstado(nuevo)"""),
    ('Estados concretos (las transiciones de la máquina de Turno)', """Libre        solicitar(t, fh, pac):   t.paciente = pac;  cambiarEstado(t, fh, new Solicitado(), nulo)     (CU 2 y 33)
             noDisponible(t, fh):     cambiarEstado(t, fh, new NoDisponible(), nulo)                     (CU 3)
Solicitado   liberar(t, fh):          cambiarEstado(t, fh, new Libre(), nulo)                            (CU 1)
             verificarDiaTurno(t, fh): si fh es anterior al día del turno: nada (sigue Solicitado)        (CU 12)
             confirmar(t, fh):        cambiarEstado(t, fh, new Ocupado(), nulo)                          (CU 12)
             cancelar(t, fh, m):      t.sumarCancelacionPaciente();  cambiarEstado(t, fh, new Cancelado(), m)   (CU 3, pasos 18)
Ocupado      liberar(t, fh):          cambiarEstado(t, fh, new Libre(), nulo)
             cancelar(t, fh, m):      igual que en Solicitado
             pacientePresente(t, fh): cambiarEstado(t, fh, new Asistido(), nulo)                         (CU 14)
             verificarAsistencia(t, fh): si fh >= fecha y hora del turno + 30 minutos: cambiarEstado(t, fh, new NoAsistido(), nulo)   (CU 15; si no, nada)
Cancelado, NoDisponible, Asistido, NoAsistido: finales, no redefinen nada"""),
]


def doc_consultorio():
    h = ('<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>Ejercicio tipo 3º parcial 2025 · Consultorio de Salud Mental (Observer y State): resolución</h1>'
         '<p>Las hojas anteriores son el enunciado de la cátedra, tal cual. Esta es una resolución propia de los dos puntos</p></div>')
    h += """<div class="porque"><b>Cómo se lee la consigna.</b> Punto 1 (35 pts): «flexibilizar el modelo permitiendo informar a los pacientes y al profesional vía correo y SMS» → <b>Observer</b>: el gestor es el sujeto; correo y SMS, los observadores. El <b>enganche</b> son los pasos 19 y 20: en el análisis, <i>notificarAfectados()</i>, <i>notificarPacientes()</i> y <i>notificarProfesional()</i> llamaban directo a <i>enviarCorreo()</i> y <i>enviarSMS()</i>.
    Punto 2 (25 pts): «comportamiento variable del turno según la situación», con State → la máquina de estados de Turno. El enganche es el paso 18: <i>cancelarTurnos()</i>, que buscaba el Estado Cancelado (<i>*sosCancelado()</i>) y se lo pasaba a cada turno; y el conteo por estado del paso 11.</div>
    <h3>Punto 1 · Observer</h3>
    <ul><li><b>Sujeto:</b> <i>«interface» ISujetoAusencia</i>, implementada por <i>GestorAusenciasProfesional</i>, que guarda los observadores, los destinatarios ([correo, teléfono]) y los mensajes.</li>
    <li><b>Observador:</b> <i>«interface» IObservadorAusencia</i> con <i>actualizar(destinatarios, mensajes)</i>, implementada por <i>InterfazCorreo</i> e <i>InterfazSMS</i>: cada una usa el dato que le sirve (el correo o el teléfono).</li>
    <li>Una sola notificación lleva a los pacientes afectados y al profesional, cada uno con su mensaje (pasos 19 y 20).</li></ul>"""
    h += P1.hoja_larga('Punto 1 · A · Vista de diseño de la estructura con Observer', cs_clases_observer(), '<p>Solo están las clases que participan del patrón.</p>')
    h += P1.hoja_larga('Punto 1 · B · Secuencia de los pasos 19 y 20, con el rediseño', cs_secuencia_observer()[0])
    h += '<h3>Punto 1 · C · Especificación</h3>' + pseudo(CS_PSEUDO_OBS)
    h += """<p><b>Principios:</b> abierto/cerrado (WhatsApp sería otro observador), inversión de dependencias (el gestor conoce solo la interfaz), responsabilidad única y bajo acoplamiento.</p>
    <h3>Punto 2 · State</h3>
    <ul><li><b>Contexto:</b> <i>Turno</i>, con <i>estadoActual</i> y un método por transición, que delega.</li>
    <li><b>Estado abstracto:</b> <i>EstadoTurno</i>, con el error por defecto y <i>cambiarEstado()</i> (cierra el cambio de estado actual, crea el nuevo con el motivo si lo hay y se lo pone al turno).</li>
    <li><b>Estados concretos:</b> los siete de la máquina (Libre, Solicitado, Ocupado, Cancelado, NoDisponible, Asistido, NoAsistido). Se mantiene el historial (CambioEstado, que guarda el motivo de cancelación).</li></ul>"""
    h += P1.hoja_larga('Punto 2 · A · Vista de diseño de la estructura con State', cs_clases_state(),
                       '<p>«abstract» y cursiva = clase abstracta; # = protegido.</p>')
    h += P1.hoja_larga('Punto 2 · B · Secuencia del escenario (pasos 11 y 18), con el rediseño', cs_secuencia_state()[0],
                       '<p>En el escenario todos los turnos afectados están Solicitado.</p>')
    h += '<h3>Punto 2 · C · Especificación</h3>' + pseudo(CS_PSEUDO_STATE)
    h += '<p><b>Principios:</b> abierto/cerrado, responsabilidad única, polimorfismo, inversión de dependencias y composición con delegación en lugar de condicionales.</p>'
    return documento(h)


# ═════════════════════════ 3º parcial 07/11/2026 · CreditIn (tema 1: Adapter y Strategy; tema 2: Observer y State) ═════════════════════════
def cr_clases_adapter():
    C = {'GestorRegistrarPagoCuota': dict(x=8, y=8, w=400, est='control',
                                          at=['- clienteLogueado: Cliente', '- prestamoSeleccionado: Prestamo', '- enteExterno: String',
                                              '- adaptadorCentralDeudores: IAdaptadorCentralDeudores', '- codigoPagoEnteExterno: String'],
                                          met=['+ validarPrestamoEnteExterno(): void', '+ crearAdaptadorCentralDeudores(ente: String): void',
                                               '+ obtenerCodigoPagoEnteExterno(): void', '+ calcularMontoAAbonar(): void']),
         'IAdaptadorCentralDeudores': dict(x=570, y=40, w=470, est='interface',
                                           met=['+ obtenerCodigoPago(dni: String, fhAcreditacion: DateTime, monto: decimal): String']),
         'AdaptadorSENASA': dict(x=320, y=210, w=470, est='clase', at=['- servicio: ServicioSENASA', '- nombreEmpresa: String'],
                                 met=['+ new()', '+ obtenerCodigoPago(dni: String, fhAcreditacion: DateTime, monto: decimal): String',
                                      '- interpretarJSON(json: String): String[][]', '- buscarPorEmpresaYMonto(historial: String[][], monto: decimal): String[]']),
         'AdaptadorAGIP': dict(x=830, y=210, w=470, est='clase', at=['- servicio: ServicioAGIP', '- codigoEmpresa: String'],
                               met=['+ new()', '+ obtenerCodigoPago(dni: String, fhAcreditacion: DateTime, monto: decimal): String',
                                    '- interpretarXML(xml: String): String[][]', '- buscarPorFechaYMonto(historial: String[][], fh: DateTime, monto: decimal): String[]']),
         'ServicioSENASA': dict(x=320, y=420, w=470, est='clase', met=['+ consultarDeuda(dni: String, fechaHora: DateTime): String']),
         'ServicioAGIP': dict(x=830, y=420, w=470, est='clase', met=['+ consultarAdeudamiento(dni: String, codigoEmpresa: String): String']),
         'Cliente': dict(x=8, y=220, w=270, est='entity', at=['- dni: String'], met=['+ getDNI(): String']),
         'Prestamo': dict(x=8, y=340, w=270, est='entity', at=['- enteExterno: String', '- montoOtorgado: decimal'],
                          met=['+ obtenerEnteCobroExterno(): String', '+ getFechaHoraAcreditacion(): DateTime', '+ getMontoOtorgado(): decimal'])}
    A = [('GestorRegistrarPagoCuota', 'IAdaptadorCentralDeudores', 'adaptadorCentralDeudores 1', 'nav', (0, -10)),
         ('AdaptadorSENASA', 'IAdaptadorCentralDeudores', '', 'real'), ('AdaptadorAGIP', 'IAdaptadorCentralDeudores', '', 'real'),
         ('AdaptadorSENASA', 'ServicioSENASA', 'servicio 1', 'nav'), ('AdaptadorAGIP', 'ServicioAGIP', 'servicio 1', 'nav'),
         ('GestorRegistrarPagoCuota', 'Cliente', 'clienteLogueado 1', 'nav'), ('Cliente', 'Prestamo', 'prestamo 0..*', 'nav')]
    return clases(C, A, 1310, 480)


def cr_secuencia_adapter():
    P = [('cl', 'Cliente', 'actor'), ('p', ':PantallaRegistrar\nPagoCuota', 'boundary'), ('g', ':GestorRegistrar\nPagoCuota', 'control'),
         ('cli', 'logueado:Cliente', 'entity'), ('pre', 'seleccionado:Prestamo', 'entity'), ('ad', ':AdaptadorSENASA', 'objeto'), ('sv', ':ServicioSENASA', 'objeto')]
    M = [('nota', 'g', 'Pasos 1 a 5: igual que el análisis'),
         ('m', 'cl', 'p', 'tomarSeleccionCuota()'), ('m', 'p', 'g', 'tomarSeleccionCuota(cuota)'),
         ('m', 'g', 'g', 'validarEstadoCuota()'), ('nota', 'g', 'Igual que el análisis: la cuota está vencida'),
         ('m', 'g', 'g', 'validarPrestamoEnteExterno()'), ('m', 'g', 'pre', 'obtenerEnteCobroExterno()'), ('r', 'pre', 'g', '"SENASA"'),
         ('m', 'g', 'g', 'crearAdaptadorCentralDeudores("SENASA")'), ('m', 'g', 'ad', 'new()'),
         ('m', 'g', 'g', 'obtenerCodigoPagoEnteExterno()'), ('nota', 'g', 'Adapter: el enganche; el gestor solo conoce IAdaptadorCentralDeudores'),
         ('m', 'g', 'cli', 'getDNI()'), ('m', 'g', 'pre', 'getFechaHoraAcreditacion()'), ('m', 'g', 'pre', 'getMontoOtorgado()'),
         ('m', 'g', 'ad', 'obtenerCodigoPago(dni, fhAcreditacion, montoOtorgado)'),
         ('m', 'ad', 'sv', 'consultarDeuda(dni, fhAcreditacion)'), ('r', 'sv', 'ad', 'json'),
         ('m', 'ad', 'ad', 'interpretarJSON(json)'), ('m', 'ad', 'ad', 'buscarPorEmpresaYMonto(historial, monto)'), ('r', 'ad', 'g', 'codigoPago'),
         ('nota', 'g', 'Sigue el paso 9 (Strategy)')]
    return secuencia(P, M, ancho_col=160, por_hoja=None)


def cr_clases_strategy():
    C = {'GestorRegistrarPagoCuota': dict(x=8, y=8, w=380, est='control',
                                          at=['- prestamoSeleccionado: Prestamo', '- cuotaSeleccionada: Cuota', '- diasAtraso: int', '- montoAAbonar: decimal',
                                              '- estrategiaMora: IEstrategiaCalculoMora'],
                                          met=['+ calcularMontoAAbonar(): void', '+ getFechaActual(): Date', '+ calcularDiasAtraso(): int']),
         'IEstrategiaCalculoMora': dict(x=510, y=30, w=400, est='interface', met=['+ calcularRecargo(montoBase: decimal, diasAtraso: int): decimal']),
         'EstrategiaCalculoPorcentual': dict(x=360, y=190, w=380, est='clase', at=['- definicionMora: DefinicionMora'],
                                             met=['+ new(df: DefinicionMora)', '+ calcularRecargo(montoBase: decimal, diasAtraso: int): decimal']),
         'EstrategiaCalculoFijo': dict(x=780, y=190, w=380, est='clase', at=['- definicionMora: DefinicionMora'],
                                       met=['+ new(df: DefinicionMora)', '+ calcularRecargo(montoBase: decimal, diasAtraso: int): decimal']),
         'DefinicionMora': dict(x=560, y=380, w=360, est='entity', at=['- descripcion: String', '- porcentajeRecargo: decimal', '- montoFijoRecargo: decimal'],
                                met=['+ crearEstrategia(): IEstrategiaCalculoMora', '+ esPorcentual(): boolean', '+ getPorcentajeRecargo(): decimal', '+ getMontoFijoRecargo(): decimal']),
         'Prestamo': dict(x=8, y=200, w=290, est='entity', met=['+ obtenerEstrategiaMora(): IEstrategiaCalculoMora']),
         'TipoPrestamo': dict(x=8, y=330, w=290, est='entity', at=['- nombre: String'], met=['+ obtenerEstrategiaMora(): IEstrategiaCalculoMora'])}
    A = [('GestorRegistrarPagoCuota', 'IEstrategiaCalculoMora', 'estrategiaMora 1', 'nav'),
         ('EstrategiaCalculoPorcentual', 'IEstrategiaCalculoMora', '', 'real'), ('EstrategiaCalculoFijo', 'IEstrategiaCalculoMora', '', 'real'),
         ('EstrategiaCalculoPorcentual', 'DefinicionMora', 'definicionMora 1', 'nav'), ('EstrategiaCalculoFijo', 'DefinicionMora', 'definicionMora 1', 'nav'),
         ('GestorRegistrarPagoCuota', 'Prestamo', 'prestamoSeleccionado', 'nav'), ('Prestamo', 'TipoPrestamo', 'tipoPrestamo 1', 'nav'),
         ('TipoPrestamo', 'DefinicionMora', 'definicionMora 1', 'nav')]
    return clases(C, A, 1170, 525)


def cr_secuencia_strategy():
    P = [('p', ':PantallaRegistrar\nPagoCuota', 'boundary'), ('g', ':GestorRegistrar\nPagoCuota', 'control'), ('pre', 'seleccionado:Prestamo', 'entity'),
         ('tp', 'delPrestamo:TipoPrestamo', 'entity'), ('df', 'df:DefinicionMora', 'entity'), ('es', ':EstrategiaCalculo\nPorcentual', 'objeto'),
         ('cu', 'seleccionada:Cuota', 'entity')]
    M = [('m', 'g', 'g', 'calcularMontoAAbonar()'), ('nota', 'g', 'Strategy: el enganche'),
         ('m', 'g', 'pre', 'obtenerEstrategiaMora()'), ('m', 'pre', 'tp', 'obtenerEstrategiaMora()'), ('m', 'tp', 'df', 'crearEstrategia()'),
         ('m', 'df', 'df', 'esPorcentual()'), ('nota', 'df', 'La definición de mora sabe qué cálculo le toca: crea la estrategia'),
         ('m', 'df', 'es', 'new(this)'), ('r', 'df', 'g', 'estrategia'),
         ('m', 'g', 'g', 'getFechaActual()'), ('m', 'g', 'g', 'calcularDiasAtraso()'), ('m', 'g', 'cu', 'getFechaVencimiento()'), ('m', 'g', 'cu', 'getMonto()'),
         ('nota', 'g', 'Los días de atraso son iguales para los dos cálculos: quedan fuera de la estrategia'),
         ('m', 'g', 'es', 'calcularRecargo(montoBase, diasAtraso)'), ('m', 'es', 'df', 'getPorcentajeRecargo()'), ('r', 'es', 'g', 'recargo'),
         ('m', 'g', 'p', 'mostrarTotalAPagar(montoBase + recargo)')]
    return secuencia(P, M, ancho_col=165, por_hoja=None)


def cr_clases_observer():
    C = {'GestorRegistrarPagoCuota': dict(x=8, y=8, w=390, est='control',
                                          at=['- observadores: IObservadorPagoCuota[]', '- clienteLogueado: Cliente', '- mensaje: String'],
                                          met=['+ validarFormaNotificacion(): void', '+ crearObservadores(formas: String[]): void', '+ suscribir(o: IObservadorPagoCuota): void',
                                               '+ quitar(o: IObservadorPagoCuota): void', '+ notificar(): void', '+ armarMensaje(): String', '+ finCU(): void']),
         'ISujetoPagoCuota': dict(x=470, y=8, w=320, est='interface', met=['+ suscribir(o: IObservadorPagoCuota): void', '+ quitar(o: IObservadorPagoCuota): void', '+ notificar(): void']),
         'IObservadorPagoCuota': dict(x=470, y=160, w=320, est='interface', met=['+ actualizar(mensaje: String): void']),
         'InterfazMail': dict(x=330, y=300, w=300, est='boundary', at=['- correo: String'],
                              met=['+ new(correo: String)', '+ actualizar(mensaje: String): void', '- enviarMail(correo: String, msj: String): void']),
         'InterfazSMS': dict(x=660, y=300, w=300, est='boundary', at=['- telefono: String'],
                             met=['+ new(telefono: String)', '+ actualizar(mensaje: String): void', '- enviarSMS(telefono: String, msj: String): void']),
         'Cliente': dict(x=8, y=300, w=290, est='entity', at=['- email: String', '- telefono: String', '- formaNotificacion: String[]'],
                         met=['+ getFormaNotificacion(): String[]', '+ getCorreo(): String', '+ getTelefono(): String'])}
    A = [('GestorRegistrarPagoCuota', 'ISujetoPagoCuota', '', 'real'), ('GestorRegistrarPagoCuota', 'IObservadorPagoCuota', 'observadores 0..*', 'nav'),
         ('InterfazMail', 'IObservadorPagoCuota', '', 'real'), ('InterfazSMS', 'IObservadorPagoCuota', '', 'real'),
         ('GestorRegistrarPagoCuota', 'Cliente', 'clienteLogueado 1', 'nav')]
    return clases(C, A, 980, 430)


def cr_secuencia_observer():
    P = [('g', ':GestorRegistrar\nPagoCuota', 'control'), ('cli', 'logueado:Cliente', 'entity'), ('im', ':InterfazMail', 'boundary'), ('is', ':InterfazSMS', 'boundary')]
    M = [('nota', 'g', 'Pasos 1 a 15 (cuota pagada y préstamo finalizado): igual que el análisis o, con State, el punto 2'),
         ('m', 'g', 'g', 'validarFormaNotificacion()'), ('m', 'g', 'cli', 'getFormaNotificacion()'), ('m', 'g', 'cli', 'getCorreo()'), ('m', 'g', 'cli', 'getTelefono()'),
         ('m', 'g', 'g', 'crearObservadores(formas)'), ('nota', 'g', 'Observer: uno por cada forma activa (en el escenario, mail y SMS)'),
         ('m', 'g', 'im', 'new(correo)'), ('m', 'g', 'is', 'new(telefono)'), ('m', 'g', 'g', 'suscribir(interfazMail)'), ('m', 'g', 'g', 'suscribir(interfazSMS)'),
         ('m', 'g', 'g', 'armarMensaje()'), ('m', 'g', 'g', 'notificar()'),
         ('loop', 'para cada observador suscripto', 'g', 'is'),
         ('m', 'g', 'im', 'actualizar(mensaje)'), ('m', 'im', 'im', 'enviarMail(correo, mensaje)'),
         ('m', 'g', 'is', 'actualizar(mensaje)'), ('m', 'is', 'is', 'enviarSMS(telefono, mensaje)'), ('fin',),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=190, por_hoja=None)


CR_ESTADOS = [('Creado', ['acreditar(p, fh)', 'rechazar(p, fh)']), ('AlDia', ['esActivo(): boolean', 'pagarCuota(p, c, pagada, fh)', 'marcarEnMora(p, fh)']),
              ('EnMora', ['esActivo(): boolean', 'pagarCuota(p, c, pagada, fh)', 'iniciarAccionJudicial(p, fh)']),
              ('Finalizado', []), ('Rechazado', []), ('ConAccionJudicial', [])]


def cr_clases_state():
    C = {'Prestamo': dict(x=400, y=8, w=500, est='entity', at=['- numero: int', '- saldoPendiente: decimal', '- estadoActual: EstadoPrestamo'],
                          met=['+ estasActivo(): boolean', '+ acreditar(fh: DateTime): void', '+ rechazar(fh: DateTime): void',
                               '+ pagarCuota(c: Cuota, pagada: Estado, fh: DateTime): void', '+ marcarEnMora(fh: DateTime): void', '+ iniciarAccionJudicial(fh: DateTime): void',
                               '+ actualizarSaldo(): void', '+ tieneCuotasPendientes(): boolean', '+ tieneCuotasVencidas(): boolean', '+ getNombreEstado(): String',
                               '+ getCambioEstadoActual(): CambioEstado', '+ agregarCambioEstado(ce: CambioEstado): void', '+ setEstado(e: EstadoPrestamo): void']),
         'Cuota': dict(x=8, y=8, w=320, est='entity', at=['- nro: int', '- montoBase: decimal'], met=['+ pagar(pagada: Estado): void', '+ estasVencida(): boolean', '+ estasPendiente(): boolean']),
         'CambioEstado': dict(x=1000, y=8, w=330, est='entity', at=['- fechaHoraInicio: DateTime', '- fechaHoraFin: DateTime', '- estado: EstadoPrestamo'],
                              met=['+ new(fh: DateTime, e: EstadoPrestamo)', '+ esActual(): boolean', '+ setFechaHoraFin(fh: DateTime): void']),
         'EstadoPrestamo': dict(x=400, y=300, w=500, est='entity', abst=True, at=['- nombre: String'],
                                met=['+ getNombre(): String', '+ esActivo(): boolean', '+ acreditar(p: Prestamo, fh: DateTime): void', '+ rechazar(p: Prestamo, fh: DateTime): void',
                                     '+ pagarCuota(p: Prestamo, c: Cuota, pagada: Estado, fh: DateTime): void', '+ marcarEnMora(p: Prestamo, fh: DateTime): void',
                                     '+ iniciarAccionJudicial(p: Prestamo, fh: DateTime): void', '# cambiarEstado(p: Prestamo, fh: DateTime, nuevo: EstadoPrestamo): void'])}
    izq, der, abajo = CR_ESTADOS[:2], CR_ESTADOS[2:3], CR_ESTADOS[3:]
    for col, x, w in ((izq, 70, 280), (der, 960, 290)):
        y = 300
        for n, ms in col:
            C[n] = dict(x=x, y=y, w=w, est='entity', met=['+ ' + (m if ':' in m else m + ': void') for m in ms])
            y += 44 + 11.5 * len(ms) + 12
    for i, (n, _) in enumerate(abajo):
        C[n] = dict(x=380 + 200 * i, y=540, w=170, est='entity')
    A = [('Prestamo', 'Cuota', 'cuota 1..*', 'comp'), ('Prestamo', 'CambioEstado', 'cambiosEstado 1..*', 'comp'),
         ('Prestamo', 'EstadoPrestamo', 'estadoActual 1', 'nav'), ('CambioEstado', 'EstadoPrestamo', 'estado 1', 'nav')]
    A += [(n, 'EstadoPrestamo', '', 'gen') for n, _ in CR_ESTADOS]
    return clases(C, A, 1340, 600)


def cr_secuencia_state():
    P = [('g', ':GestorRegistrar\nPagoCuota', 'control'), ('cli', 'logueado:Cliente', 'entity'), ('pre', ':Prestamo', 'entity'), ('est', 'estadoActual:\nEstadoPrestamo', 'entity'),
         ('sel', 'seleccionado:Prestamo', 'entity'), ('ad', 'actual:AlDia', 'entity'), ('cu', 'seleccionada:Cuota', 'entity'), ('ce', 'actual:CambioEstado', 'entity'),
         ('fin', 'nuevo:Finalizado', 'entity'), ('nce', 'nuevo:CambioEstado', 'entity')]
    M = [('m', 'g', 'g', 'buscarPrestamosActivos()'), ('m', 'g', 'cli', 'buscarPrestamosActivos()'),
         ('loop', 'mientras haya préstamos', 'cli', 'est'), ('m', 'cli', 'pre', 'estasActivo()'), ('m', 'pre', 'est', 'esActivo()'), ('fin',),
         ('nota', 'g', 'State, paso 2: ya no recorre los CambioEstado (*sosActual) ni le pregunta al Estado (sosActivo)'),
         ('nota', 'g', 'Pasos 3 a 12: igual que el análisis'),
         ('m', 'g', 'g', 'pagarCuota()'), ('m', 'g', 'g', 'buscarEstadoPagada()'), ('nota', 'g', 'Igual: el estado Pagada es de la cuota, que no tiene State'),
         ('m', 'g', 'sel', 'pagarCuota(cuota, pagada, fechaHora)'), ('m', 'sel', 'ad', 'pagarCuota(this, cuota, pagada, fh)'),
         ('nota', 'ad', 'State: el préstamo delega en su estado actual'),
         ('m', 'ad', 'cu', 'pagar(pagada)'), ('m', 'ad', 'sel', 'actualizarSaldo()'), ('m', 'ad', 'sel', 'tieneCuotasPendientes()'),
         ('nota', 'ad', '[no quedan cuotas por pagar] → Finalizado (paso 15)'),
         ('m', 'ad', 'fin', 'new()'), ('m', 'ad', 'ad', 'cambiarEstado(p, fh, finalizado)'), ('m', 'ad', 'sel', 'getCambioEstadoActual()'),
         ('m', 'ad', 'ce', 'setFechaHoraFin(fh)'), ('m', 'ad', 'nce', 'new(fh, finalizado)'), ('m', 'ad', 'sel', 'agregarCambioEstado(nuevoCE)'),
         ('m', 'ad', 'sel', 'setEstado(finalizado)'), ('nota', 'g', 'Paso 16: el punto 1 (Observer)')]
    return secuencia(P, M, ancho_col=140, por_hoja=None)


CR_PSEUDO_ADAPTER = [
    ('GestorRegistrarPagoCuota (el cliente del patrón)', """validarPrestamoEnteExterno()
    enteExterno = prestamoSeleccionado.obtenerEnteCobroExterno()          "SENASA", "AGIP" o nulo
    si enteExterno no es nulo entonces crearAdaptadorCentralDeudores(enteExterno);  obtenerCodigoPagoEnteExterno()
crearAdaptadorCentralDeudores(ente)
    si ente = "SENASA" entonces adaptadorCentralDeudores = new AdaptadorSENASA()   si no  new AdaptadorAGIP()   (A9)
obtenerCodigoPagoEnteExterno()
    codigoPagoEnteExterno = adaptadorCentralDeudores.obtenerCodigoPago(clienteLogueado.getDNI(),
                                    prestamoSeleccionado.getFechaHoraAcreditacion(), prestamoSeleccionado.getMontoOtorgado())"""),
    ('AdaptadorSENASA', """obtenerCodigoPago(dni, fhAcreditacion, monto): String
    json = servicio.consultarDeuda(dni, fhAcreditacion)          historial de préstamos acreditados para esa fecha
    historial = interpretarJSON(json)                            [montoOriginal, fechaAcreditacion, codigoPago, empresa] por préstamo
    devolver buscarPorEmpresaYMonto(historial, monto)[codigoPago]
buscarPorEmpresaYMonto(historial, monto)
    devolver el elemento con empresa = nombreEmpresa ("CreditIn") y montoOriginal = monto"""),
    ('AdaptadorAGIP', """obtenerCodigoPago(dni, fhAcreditacion, monto): String
    xml = servicio.consultarAdeudamiento(dni, codigoEmpresa)    historial de préstamos de CreditIn a ese cliente
    historial = interpretarXML(xml)                              [fechaAcreditacion, montoFinal, codigoPago] por préstamo
    devolver buscarPorFechaYMonto(historial, fhAcreditacion, monto)[codigoPago]
buscarPorFechaYMonto(historial, fh, monto)
    devolver el elemento con fechaAcreditacion = fh y montoFinal = monto"""),
]

CR_PSEUDO_STRATEGY = [
    ('GestorRegistrarPagoCuota (el contexto)', """calcularMontoAAbonar()
    estrategiaMora = prestamoSeleccionado.obtenerEstrategiaMora()
    diasAtraso = calcularDiasAtraso()                       getFechaActual() − cuotaSeleccionada.getFechaVencimiento()
    montoBase = cuotaSeleccionada.getMonto()
    montoAAbonar = montoBase + estrategiaMora.calcularRecargo(montoBase, diasAtraso)
    pantalla.mostrarTotalAPagar(montoAAbonar)"""),
    ('Quién elige la estrategia (lo que pedía la cátedra: «¿cómo sabe qué estrategia usar?»)', """Prestamo.obtenerEstrategiaMora()       devolver tipoPrestamo.obtenerEstrategiaMora()
TipoPrestamo.obtenerEstrategiaMora()   devolver definicionMora.crearEstrategia()
DefinicionMora.crearEstrategia(): IEstrategiaCalculoMora
    si esPorcentual() entonces devolver new EstrategiaCalculoPorcentual(this)
    si no                      devolver new EstrategiaCalculoFijo(this)
DefinicionMora.esPorcentual()          devolver porcentajeRecargo no es nulo"""),
    ('Estrategias concretas (misma firma que la interfaz)', """EstrategiaCalculoPorcentual.calcularRecargo(montoBase, diasAtraso): decimal
    devolver montoBase × definicionMora.getPorcentajeRecargo() × diasAtraso          (observación 2.a)
EstrategiaCalculoFijo.calcularRecargo(montoBase, diasAtraso): decimal
    devolver definicionMora.getMontoFijoRecargo() × diasAtraso                       (observación 2.b; el monto base no se usa)"""),
]

CR_PSEUDO_OBS = [
    ('GestorRegistrarPagoCuota (sujeto concreto: implementa ISujetoPagoCuota)', """validarFormaNotificacion()
    formas = clienteLogueado.getFormaNotificacion()            ["mail", "SMS"] en el escenario
    crearObservadores(formas)
    mensaje = armarMensaje()                                   pago exitoso de la cuota, finalización del préstamo y monto pagado
    notificar()
crearObservadores(formas)
    si "mail" está en formas entonces suscribir(new InterfazMail(clienteLogueado.getCorreo()))
    si "SMS" está en formas  entonces suscribir(new InterfazSMS(clienteLogueado.getTelefono()))
suscribir(o)   observadores.agregar(o)          quitar(o)   observadores.quitar(o)
notificar()    para cada o de observadores: o.actualizar(mensaje)"""),
    ('Observadores concretos (push)', """InterfazMail.actualizar(mensaje)   enviarMail(correo, mensaje)
InterfazSMS.actualizar(mensaje)    enviarSMS(telefono, mensaje)"""),
]

CR_PSEUDO_STATE = [
    ('Prestamo (contexto)', """estasActivo(): boolean                 devolver estadoActual.esActivo()
pagarCuota(c, pagada, fh)              estadoActual.pagarCuota(this, c, pagada, fh)
acreditar(fh), rechazar(fh), marcarEnMora(fh), iniciarAccionJudicial(fh): igual, delegan
actualizarSaldo()                      saldoPendiente = total a devolver − pagos registrados
tieneCuotasPendientes()                alguna cuota con estasPendiente() (programada o vencida)
tieneCuotasVencidas()                  alguna cuota con estasVencida()
setEstado(e)                           estadoActual = e"""),
    ('EstadoPrestamo (abstracta)', """esActivo(): boolean      devolver falso
las transiciones           por defecto: error «operación no válida para un préstamo en estado <nombre>»
cambiarEstado(p, fh, nuevo)          (protegido)
    p.getCambioEstadoActual().setFechaHoraFin(fh)
    p.agregarCambioEstado(new CambioEstado(fh, nuevo))
    p.setEstado(nuevo)"""),
    ('Estados concretos (la máquina de Préstamo)', """Creado    acreditar(p, fh):  cambiarEstado(p, fh, new AlDia())                  (CU 2, evaluación positiva)
          rechazar(p, fh):   cambiarEstado(p, fh, new Rechazado())              (CU 2, evaluación negativa)
AlDia     esActivo():        devolver verdadero
          pagarCuota(p, c, pagada, fh):
              c.pagar(pagada);  p.actualizarSaldo()
              si no p.tieneCuotasPendientes() entonces cambiarEstado(p, fh, new Finalizado())     (A5 del escenario: si quedan, sigue AlDia)
          marcarEnMora(p, fh):  cambiarEstado(p, fh, new EnMora())               (CU 4)
EnMora    esActivo():        devolver verdadero
          pagarCuota(p, c, pagada, fh):
              c.pagar(pagada);  p.actualizarSaldo()
              si no p.tieneCuotasPendientes() entonces cambiarEstado(p, fh, new Finalizado())
              si no, si no p.tieneCuotasVencidas() entonces cambiarEstado(p, fh, new AlDia())   (era la única vencida)
          iniciarAccionJudicial(p, fh):  cambiarEstado(p, fh, new ConAccionJudicial())   (CU 10)
Finalizado, Rechazado, ConAccionJudicial: finales, no redefinen nada"""),
]


def doc_creditin_2026():
    import dsi3_enunciados as E
    h = ('<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>3º parcial 07/11/2026 · CreditIn, los dos temas del práctico, resueltos</h1>'
         '<p>Tema 1: Adapter y Strategy. Tema 2: Observer y State. Cada tema con su consigna y su caso de uso, y una resolución propia</p></div>')
    h += """<div class="enun"><b class="t">Cómo fue</b><p>La parte 2 (práctico, 60 puntos) sobre el mismo dominio del 1º parcial (CreditIn, préstamos y cuotas; está resuelto en «1º parcial 30/05/2026 · CreditIn, resuelto»).
    Del tema 1 está la realización de análisis que dio la cátedra y lo que marcó al corregir; del tema 2 no, así que se parte de la del mismo caso de uso. El teórico de esa fecha está en «3º parcial: teóricos de 2025 y 2026».</p></div>"""
    h += E.dominio_2026_html()
    h += E.practico_2026_html(1)
    h += """<h2>Tema 1 · Resolución</h2>
    <div class="porque"><b>Cómo se lee la consigna.</b> Punto 1: dos centrales de deudores con endpoints, parámetros y formatos distintos (JSON y XML), y hay que obtener siempre el código de pago → <b>Adapter</b>. El enganche es <i>obtenerCodigoPagoEnteExterno()</i> (paso 8), que llamaba a InterfazCentralDeudores. Punto 2: el recargo se calcula de dos maneras según la definición de mora del tipo de préstamo → <b>Strategy</b>. El enganche es <i>calcularMontoAAbonar()</i> (paso 9), donde el gestor traía el porcentaje y el monto fijo y calculaba él (<i>calcularRecargoAplicable()</i>).</div>
    <h3>Punto 1 · Adapter</h3>
    <ul><li><b>Interfaz:</b> <i>«interface» IAdaptadorCentralDeudores</i>, con <i>obtenerCodigoPago(dni, fhAcreditacion, monto)</i>: el gestor le da lo que tiene y recibe el código de pago, sea cual sea la central.</li>
    <li><b>Adaptadores:</b> <i>AdaptadorSENASA</i> (llama a <i>consultarDeuda(dni, fechaHora)</i>, interpreta el JSON y filtra por empresa y monto) y <i>AdaptadorAGIP</i> (llama a <i>consultarAdeudamiento(dni, codigoEmpresa)</i>, interpreta el XML y filtra por fecha y monto). <b>Misma firma</b> en los dos; lo que cada servicio pide distinto (la fecha o el código de empresa) lo resuelve su adaptador.</li>
    <li><b>Adaptables:</b> los servicios <i>ServicioSENASA</i> y <i>ServicioAGIP</i>: al gestor ya no le hablan; reemplazan a InterfazCentralDeudores.</li></ul>"""
    h += P1.hoja_larga('Tema 1 · Punto 1 · A · Vista de diseño de la estructura con Adapter', cr_clases_adapter(), '<p>Solo las clases que participan del patrón.</p>')
    h += P1.hoja_larga('Tema 1 · Punto 1 · B · Secuencia de los pasos 6 a 8, con el rediseño', cr_secuencia_adapter()[0],
                       '<p>Con AGIP (A9), lo mismo con :AdaptadorAGIP, <i>consultarAdeudamiento()</i>, <i>interpretarXML()</i> y <i>buscarPorFechaYMonto()</i>.</p>')
    h += '<h3>Tema 1 · Punto 1 · C · Especificación</h3>' + pseudo(CR_PSEUDO_ADAPTER)
    h += """<h3>Punto 2 · Strategy</h3>
    <ul><li><b>Contexto:</b> el gestor, que tiene una <i>estrategiaMora</i> y le pide el recargo; ya no calcula él.</li>
    <li><b>Estrategia:</b> <i>«interface» IEstrategiaCalculoMora</i> con <i>calcularRecargo(montoBase, diasAtraso)</i>; <i>EstrategiaCalculoPorcentual</i> y <i>EstrategiaCalculoFijo</i> la implementan con la misma firma y conocen a su <i>DefinicionMora</i> (de ahí sacan el porcentaje o el monto fijo).</li>
    <li><b>Quién la elige:</b> la <i>DefinicionMora</i> del tipo de préstamo, que sabe si es porcentual o fija (<i>crearEstrategia()</i>); al gestor le llega por el préstamo y su tipo. No es responsabilidad del gestor.</li>
    <li>Los <b>días de atraso</b> quedan afuera: son iguales para los dos cálculos.</li></ul>"""
    h += P1.hoja_larga('Tema 1 · Punto 2 · A · Vista de diseño de la estructura con Strategy', cr_clases_strategy())
    h += P1.hoja_larga('Tema 1 · Punto 2 · B · Secuencia del paso 9, con el rediseño', cr_secuencia_strategy()[0],
                       '<p>En el escenario la mora es porcentual. Si fuera fija, la definición crea :EstrategiaCalculoFijo y esa le pide <i>getMontoFijoRecargo()</i>.</p>')
    h += '<h3>Tema 1 · Punto 2 · C · Especificación</h3>' + pseudo(CR_PSEUDO_STRATEGY)
    h += '<p><b>Principios:</b> abierto/cerrado (otro cálculo de mora u otra central es otra clase), inversión de dependencias (el gestor conoce interfaces), responsabilidad única y Experto (la definición de mora sabe cuál le toca).</p>'
    h += E.practico_2026_html(2)
    h += P1.hoja_diagrama('Tema 2 · Máquina de estados de la clase Préstamo', P1.maquina_prestamo(),
                          '<p>En este tema la cátedra no dio la de Préstamo (dio la de Cuota, en la hoja siguiente): esta es la que sale de las reglas de negocio, la misma que en la resolución del 1º parcial.</p>')
    h += P1.hoja_diagrama('Máquina de estados de la clase Cuota (la dio la cátedra)', P1.maquina_cuota(),
                          '<p>Las transiciones como las escribe la cátedra: número y nombre del caso de uso, la [condición] y el /método().</p>')
    h += """<h2>Tema 2 · Resolución</h2>
    <div class="porque"><b>Cómo se lee la consigna.</b> Punto 1: avisar al cliente el pago y la finalización del préstamo por mail y/o SMS según su forma de notificación → <b>Observer</b>; el enganche es el paso 16 (en el análisis, el gestor llamaba directo a la interfaz de mail y a la de SMS). Punto 2: el comportamiento del préstamo cambia según esté creado, al día, en mora, etc. → <b>State</b> sobre la máquina de Préstamo; los enganches son el paso 2 (saber si está activo) y los pasos 14 y 15 (decidir si cambia de estado después del pago).</div>
    <h3>Punto 1 · Observer</h3>
    <ul><li><b>Sujeto:</b> el gestor, que implementa <i>«interface» ISujetoPagoCuota</i> (<i>suscribir, quitar, notificar</i>).</li>
    <li><b>Observadores:</b> <i>InterfazMail</i> e <i>InterfazSMS</i>, que implementan <i>«interface» IObservadorPagoCuota</i> (<i>actualizar(mensaje)</i>), creadas con el correo o el teléfono del cliente. Push: el gestor arma el mensaje.</li></ul>"""
    h += P1.hoja_larga('Tema 2 · Punto 1 · A · Vista de diseño de la estructura con Observer', cr_clases_observer())
    h += P1.hoja_larga('Tema 2 · Punto 1 · B · Secuencia del paso 16, con el rediseño', cr_secuencia_observer()[0])
    h += '<h3>Tema 2 · Punto 1 · C · Especificación</h3>' + pseudo(CR_PSEUDO_OBS)
    h += """<h3>Punto 2 · State</h3>
    <ul><li><b>Contexto:</b> <i>Prestamo</i>, con <i>estadoActual</i>; <i>estasActivo()</i> y las transiciones delegan.</li>
    <li><b>Estado abstracto:</b> <i>EstadoPrestamo</i> (<i>esActivo()</i> falso por defecto, las transiciones dan error, y <i>cambiarEstado()</i> compartido).</li>
    <li><b>Estados concretos:</b> Creado, AlDia, EnMora, Finalizado, Rechazado y ConAccionJudicial. Después de pagar, el estado decide si el préstamo termina, se regulariza o sigue igual: sale del gestor <i>determinarEstadoPrestamo()</i> con sus búsquedas de Estado.</li></ul>"""
    h += P1.hoja_larga('Tema 2 · Punto 2 · A · Vista de diseño de la estructura con State', cr_clases_state(), '<p>«abstract» y cursiva = clase abstracta; # = protegido.</p>')
    h += P1.hoja_larga('Tema 2 · Punto 2 · B · Secuencia del escenario (pasos 2 y 13 a 15), con el rediseño', cr_secuencia_state()[0], ancho=330)
    h += '<h3>Tema 2 · Punto 2 · C · Especificación</h3>' + pseudo(CR_PSEUDO_STATE)
    h += '<p><b>Principios:</b> abierto/cerrado, responsabilidad única, polimorfismo, inversión de dependencias y composición con delegación en lugar de condicionales.</p>'
    return documento(h, E.CSS)


# ═════════════════════════ Recuperatorio 16/12/2025 · Fórmula 1 (neumáticos): Observer y Adapter ═════════════════════════
def nm_clases_observer():
    C = {'GestorDefinicionEstrategia': dict(x=8, y=8, w=400, est='control',
                                            at=['- observadores: IObservadorEstrategia[]', '- escuderiaJefe: Escuderia', '- contactos: String[][]', '- detalleEstrategia: String'],
                                            met=['+ notificarMiembrosEscuderia(): void', '+ buscarContactos(): void', '+ crearObservadores(): void',
                                                 '+ suscribir(o: IObservadorEstrategia): void', '+ quitar(o: IObservadorEstrategia): void', '+ notificar(): void',
                                                 '+ armarDetalleEstrategia(): String', '+ finCU(): void']),
         'ISujetoEstrategia': dict(x=470, y=8, w=320, est='interface', met=['+ suscribir(o: IObservadorEstrategia): void', '+ quitar(o: IObservadorEstrategia): void', '+ notificar(): void']),
         'IObservadorEstrategia': dict(x=470, y=160, w=400, est='interface', met=['+ actualizar(contactos: String[][], detalle: String): void']),
         'InterfazMail': dict(x=520, y=280, w=360, est='boundary', met=['+ actualizar(contactos: String[][], detalle: String): void', '- enviarNotificacion(mail: String, texto: String): void']),
         'InterfazSMS': dict(x=900, y=280, w=360, est='boundary', met=['+ actualizar(contactos: String[][], detalle: String): void', '- enviarNotificacion(tel: String, texto: String): void']),
         'Escuderia': dict(x=8, y=300, w=300, est='entity', at=['- nombre: String'], met=['+ obtenerDatosContactoMiembros(): String[][]']),
         'Piloto': dict(x=8, y=420, w=300, est='entity', at=['- mail: String', '- telefono: String', '- notificacionMail: boolean', '- notificacionSMS: boolean'],
                        met=['+ validarFormasNotificacion(): boolean[]', '+ getMail(): String', '+ getTelefono(): String']),
         'MiembroEquipo': dict(x=420, y=380, w=300, est='entity', at=['- mail: String', '- telefono: String', '- notificacionMail: boolean', '- notificacionSMS: boolean'],
                               met=['+ esJefeDeEquipo(): boolean', '+ esJefeMecanica(): boolean', '+ esEstratega(): boolean', '+ validarFormasNotificacion(): boolean[]', '+ getMail(): String', '+ getTelefono(): String'])}
    A = [('GestorDefinicionEstrategia', 'ISujetoEstrategia', '', 'real'), ('GestorDefinicionEstrategia', 'IObservadorEstrategia', 'observadores 0..*', 'nav'),
         ('InterfazMail', 'IObservadorEstrategia', '', 'real'), ('InterfazSMS', 'IObservadorEstrategia', '', 'real'),
         ('GestorDefinicionEstrategia', 'Escuderia', 'escuderiaJefe 1', 'nav'), ('Escuderia', 'Piloto', 'pilotos 2', 'nav'), ('Escuderia', 'MiembroEquipo', 'miembrosEquipo 1..*', 'nav')]
    return clases(C, A, 1270, 560)


def nm_secuencia_observer():
    P = [('g', ':GestorDefinicion\nEstrategia', 'control'), ('esc', 'escuderiaJefe:Escuderia', 'entity'), ('pil', ':Piloto', 'entity'), ('mie', ':MiembroEquipo', 'entity'),
         ('im', ':InterfazMail', 'boundary'), ('is', ':InterfazSMS', 'boundary')]
    M = [('nota', 'g', 'Pasos 1 a 14 (estrategia generada): igual que el análisis o, con Adapter, el punto 2'),
         ('m', 'g', 'g', 'notificarMiembrosEscuderia()'), ('m', 'g', 'g', 'buscarContactos()'), ('m', 'g', 'esc', 'obtenerDatosContactoMiembros()'),
         ('loop', 'para cada piloto', 'esc', 'pil'), ('m', 'esc', 'pil', 'validarFormasNotificacion()'), ('m', 'esc', 'pil', 'getMail()'), ('m', 'esc', 'pil', 'getTelefono()'), ('fin',),
         ('loop', 'para cada miembro (jefe de equipo, de mecánica y estrategas)', 'esc', 'mie'), ('m', 'esc', 'mie', 'esJefeDeEquipo() / esJefeMecanica() / esEstratega()'),
         ('m', 'esc', 'mie', 'validarFormasNotificacion()'), ('m', 'esc', 'mie', 'getMail()'), ('m', 'esc', 'mie', 'getTelefono()'), ('fin',),
         ('r', 'esc', 'g', 'contactos [[mail o vacío, teléfono o vacío]…]'),
         ('m', 'g', 'g', 'crearObservadores()'), ('m', 'g', 'im', 'new()'), ('m', 'g', 'is', 'new()'), ('m', 'g', 'g', 'suscribir(interfazMail)'), ('m', 'g', 'g', 'suscribir(interfazSMS)'),
         ('m', 'g', 'g', 'armarDetalleEstrategia()'), ('m', 'g', 'g', 'notificar()'),
         ('loop', 'para cada observador suscripto', 'g', 'is'),
         ('m', 'g', 'im', 'actualizar(contactos, detalle)'), ('m', 'im', 'im', '*enviarNotificacion(mail, detalle)'),
         ('m', 'g', 'is', 'actualizar(contactos, detalle)'), ('m', 'is', 'is', '*enviarNotificacion(telefono, detalle)'), ('fin',),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=175, por_hoja=None)


def nm_clases_adapter():
    sig = '+ obtenerCompuestosDisponibles(codEscuderia: String, gp: GranPremio): String[][]'
    C = {'GestorDefinicionEstrategia': dict(x=8, y=8, w=420, est='control',
                                            at=['- gpActual: GranPremio', '- codigoEscuderia: String', '- proveedorNeumaticos: String',
                                                '- adaptadorProveedor: IAdaptadorProveedorNeumaticos', '- compuestosDisponibles: String[][]'],
                                            met=['+ buscarProveedorGPActual(): void', '+ crearAdaptadorProveedor(nombre: String): void',
                                                 '+ consultarServicioProveedor(): void', '+ buscarCompuestosDisponiblesDeProveedor(): void']),
         'IAdaptadorProveedorNeumaticos': dict(x=570, y=40, w=450, est='interface', met=[sig]),
         'GranPremio': dict(x=1080, y=8, w=290, est='entity', at=['- fechaInicio: Date', '- codigo: String'],
                            met=['+ getFechaInicio(): Date', '+ getCodigo(): String', '+ getAnio(): int', '+ getCodigoCircuito(): String']),
         'AdaptadorPirelli': dict(x=8, y=230, w=460, est='clase', at=['- servicio: ServicioPirelli', '- apiKey: String'],
                                  met=['+ new()', sig, '- formatearFecha(f: Date): String', '- interpretarJSON(json: String): String[][]', '- quitarNoDisponibles(items: String[][]): String[][]']),
         'AdaptadorMichelin': dict(x=488, y=230, w=460, est='clase', at=['- servicio: ServicioMichelin', '- apiKey: String'],
                                   met=['+ new()', sig, '- separarItems(texto: String): String[][]']),
         'AdaptadorBridgestone': dict(x=968, y=230, w=460, est='clase', at=['- servicio: ServicioBridgestone', '- apiKey: String'],
                                      met=['+ new()', sig, '- leerMatriz(m: String[][]): String[][]']),
         'ServicioPirelli': dict(x=8, y=450, w=460, est='clase', met=['+ obtenerCompuestos(apiKey: String, codEsc: String, fecha: String, codCircuito: String): String']),
         'ServicioMichelin': dict(x=488, y=450, w=460, est='clase', met=['+ consultarNeumaticos(apiKey: String, codEsc: String, codGP: String, anio: int): String']),
         'ServicioBridgestone': dict(x=968, y=450, w=460, est='clase', met=['+ consultarCompuestosCircuito(apiKey: String, codEsc: String, codCircuito: String): String[][]'])}
    A = [('GestorDefinicionEstrategia', 'IAdaptadorProveedorNeumaticos', 'adaptadorProveedor 1', 'nav', (0, -10)),
         ('AdaptadorPirelli', 'IAdaptadorProveedorNeumaticos', '', 'real'), ('AdaptadorMichelin', 'IAdaptadorProveedorNeumaticos', '', 'real'),
         ('AdaptadorBridgestone', 'IAdaptadorProveedorNeumaticos', '', 'real'),
         ('AdaptadorPirelli', 'ServicioPirelli', 'servicio 1', 'nav'), ('AdaptadorMichelin', 'ServicioMichelin', 'servicio 1', 'nav'),
         ('AdaptadorBridgestone', 'ServicioBridgestone', 'servicio 1', 'nav'), ('IAdaptadorProveedorNeumaticos', 'GranPremio', '', 'dep')]
    return clases(C, A, 1440, 510)


def nm_secuencia_adapter():
    P = [('p', ':PantallaDefinicion\nEstrategia', 'boundary'), ('g', ':GestorDefinicion\nEstrategia', 'control'), ('gp', 'gpActual:GranPremio', 'entity'),
         ('cp', ':ContratoProveedor', 'entity'), ('pv', ':ProveedorNeumatico', 'entity'), ('ad', ':AdaptadorPirelli', 'objeto'), ('sv', ':ServicioPirelli', 'objeto')]
    M = [('nota', 'g', 'Pasos 1 a 5: igual que el análisis'),
         ('m', 'g', 'g', 'buscarProveedorGPActual()'), ('m', 'g', 'gp', 'obtenerProveedorNeumaticos()'), ('m', 'gp', 'cp', 'obtenerProveedor()'), ('m', 'cp', 'pv', 'getNombre()'),
         ('r', 'pv', 'g', '"Pirelli"'),
         ('m', 'g', 'g', 'crearAdaptadorProveedor("Pirelli")'), ('m', 'g', 'ad', 'new()'),
         ('m', 'g', 'g', 'consultarServicioProveedor()'), ('nota', 'g', 'Adapter: el enganche; reemplaza a InterfazProveedorNeumaticos'),
         ('m', 'g', 'ad', 'obtenerCompuestosDisponibles(codigoEscuderia, gpActual)'),
         ('m', 'ad', 'gp', 'getFechaInicio()'), ('m', 'ad', 'gp', 'getCodigoCircuito()'), ('m', 'ad', 'ad', 'formatearFecha(fecha)'),
         ('m', 'ad', 'sv', 'obtenerCompuestos(apiKey, codEscuderia, "aaaa/mm/dd", codCircuito)'), ('r', 'sv', 'ad', 'json'),
         ('m', 'ad', 'ad', 'interpretarJSON(json)'), ('m', 'ad', 'ad', 'quitarNoDisponibles(items)'), ('r', 'ad', 'g', '[[códigoCompuesto, vueltas]…]'),
         ('m', 'g', 'g', 'buscarCompuestosDisponiblesDeProveedor()'), ('loop', 'para cada compuesto devuelto', 'g', 'pv'), ('m', 'g', 'pv', 'esTuCompuesto(codigo)'), ('fin',),
         ('m', 'g', 'p', 'mostrarDatosCompuestosDisponibles(compuestos)'), ('nota', 'g', 'Pasos 9 a 15: igual que el análisis')]
    return secuencia(P, M, ancho_col=165, por_hoja=None)


NM_PSEUDO_OBS = [
    ('GestorDefinicionEstrategia (sujeto concreto: implementa ISujetoEstrategia)', """notificarMiembrosEscuderia()
    buscarContactos()                     contactos = escuderiaJefe.obtenerDatosContactoMiembros()
    crearObservadores()
    detalleEstrategia = armarDetalleEstrategia()     compuestos, sets por compuesto liso y vuelta de cambio (observación 3)
    notificar()
crearObservadores()                   suscribir(new InterfazMail());  suscribir(new InterfazSMS())
suscribir(o)  observadores.agregar(o)        quitar(o)  observadores.quitar(o)
notificar()   para cada o de observadores: o.actualizar(contactos, detalleEstrategia)"""),
    ('Escuderia', """obtenerDatosContactoMiembros(): String[][]
    para cada piloto y para cada miembro que es jefe de equipo, jefe de mecánica o estratega:
        formas = x.validarFormasNotificacion()
        agregar [ x.getMail() si formas[mail] si no vacío,  x.getTelefono() si formas[SMS] si no vacío ]"""),
    ('Observadores concretos (push)', """InterfazMail.actualizar(contactos, detalle)   para cada c de contactos con c[0] no vacío: enviarNotificacion(c[0], detalle)
InterfazSMS.actualizar(contactos, detalle)    para cada c de contactos con c[1] no vacío: enviarNotificacion(c[1], detalle)"""),
]

NM_PSEUDO_ADAPTER = [
    ('GestorDefinicionEstrategia (el cliente del patrón)', """buscarProveedorGPActual()        proveedorNeumaticos = gpActual.obtenerProveedorNeumaticos()   (igual que el análisis)
crearAdaptadorProveedor(nombre)
    según nombre: "Pirelli" → new AdaptadorPirelli();  "Michelin" → new AdaptadorMichelin();  "Bridgestone" → new AdaptadorBridgestone()   (A2, A3)
consultarServicioProveedor()
    compuestosDisponibles = adaptadorProveedor.obtenerCompuestosDisponibles(codigoEscuderia, gpActual)"""),
    ('AdaptadorPirelli (JSON)', """obtenerCompuestosDisponibles(codEscuderia, gp): String[][]
    fecha = formatearFecha(gp.getFechaInicio())                 "aaaa/mm/dd"
    json = servicio.obtenerCompuestos(apiKey, codEscuderia, fecha, gp.getCodigoCircuito())
    devolver quitarNoDisponibles(interpretarJSON(json))       se queda con [código, vueltas] de los que tienen disponible = verdadero"""),
    ('AdaptadorMichelin (un String separado por comas)', """obtenerCompuestosDisponibles(codEscuderia, gp): String[][]
    texto = servicio.consultarNeumaticos(apiKey, codEscuderia, gp.getCodigo(), gp.getAnio())
    devolver separarItems(texto)                               corta por comas y arma pares [código, vueltas]"""),
    ('AdaptadorBridgestone (matriz)', """obtenerCompuestosDisponibles(codEscuderia, gp): String[][]
    m = servicio.consultarCompuestosCircuito(apiKey, codEscuderia, gp.getCodigoCircuito())
    devolver leerMatriz(m)                                     cada fila → [código, vueltas]"""),
]


def doc_f1_neumaticos():
    import dsi3_enunciados as E
    h = ('<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>Recuperatorio 16/12/2025 · Fórmula 1, estrategia de neumáticos (Observer y Adapter), resuelto</h1>'
         '<p>El enunciado transcripto (consigna, caso de uso 43 y la realización de análisis que dio la cátedra) y una resolución propia</p></div>')
    enun = T.recuperatorio_html(P1.tabla_cu(*T.REC_CU))
    h += enun[:enun.index('<h3>Cómo encararlo</h3>')]
    h += """<h2>Resolución</h2>
    <div class="porque"><b>Cómo se lee la consigna.</b> Punto 1: avisar a los miembros de la escudería (jefes, estrategas y pilotos) por correo y/o SMS cuando se genera la estrategia, «de manera modificable» → <b>Observer</b>; el enganche es <i>notificarMiembrosEscuderia()</i> (paso 15), que llamaba a <i>enviarMail()</i> y <i>enviarSMS()</i>. Punto 2: no dice el patrón, pero «interpretar la información independientemente de su formato» de tres proveedores con endpoints, parámetros y respuestas distintas (JSON, un String con comas, una matriz) es <b>Adapter</b>; el enganche es <i>consultarServicioProveedor()</i> (paso 7).</div>
    <h3>Punto 1 · Observer</h3>
    <ul><li><b>Sujeto:</b> el gestor, que implementa <i>«interface» ISujetoEstrategia</i>.</li>
    <li><b>Observadores:</b> <i>InterfazMail</i> e <i>InterfazSMS</i>, que implementan <i>«interface» IObservadorEstrategia</i> con <i>actualizar(contactos, detalle)</i>. Los contactos son pares [mail, teléfono], con vacío donde esa persona no tiene activa la forma de notificación: cada interfaz usa la columna que le toca.</li></ul>"""
    h += P1.hoja_larga('Punto 1 · A · Vista de diseño de la estructura con Observer', nm_clases_observer())
    h += P1.hoja_larga('Punto 1 · B · Secuencia del paso 15, con el rediseño', nm_secuencia_observer()[0])
    h += '<h3>Punto 1 · C · Especificación</h3>' + pseudo(NM_PSEUDO_OBS)
    h += """<h3>Punto 2 · Adapter</h3>
    <ul><li><b>Interfaz:</b> <i>«interface» IAdaptadorProveedorNeumaticos</i> con <i>obtenerCompuestosDisponibles(codEscuderia, gp)</i>, que devuelve siempre la lista [código de compuesto, vueltas recomendadas]. Recibe el Gran Premio: cada adaptador le pide lo que su servicio necesita (la fecha, el código de circuito, el código del GP o el año).</li>
    <li><b>Adaptadores:</b> <i>AdaptadorPirelli</i>, <i>AdaptadorMichelin</i> y <i>AdaptadorBridgestone</i>, con la misma firma; cada uno con su API Key.</li>
    <li><b>Adaptables:</b> los tres servicios. Reemplazan a InterfazProveedorNeumaticos del análisis.</li></ul>"""
    h += P1.hoja_larga('Punto 2 · A · Vista de diseño de la estructura con Adapter', nm_clases_adapter(), ancho=330)
    h += P1.hoja_larga('Punto 2 · B · Secuencia de los pasos 6 a 8 (Pirelli), con el rediseño', nm_secuencia_adapter()[0],
                       '<p>Con Michelin o Bridgestone (A2, A3) cambia el adaptador y lo que hace adentro; el gestor hace lo mismo.</p>')
    h += '<h3>Punto 2 · C · Especificación</h3>' + pseudo(NM_PSEUDO_ADAPTER)
    h += '<p><b>Principios:</b> abierto/cerrado (otro proveedor u otro canal es otra clase), inversión de dependencias y programar hacia la interfaz, responsabilidad única y bajo acoplamiento.</p>'
    return documento(h)


# ═════════════════════════ Armado ═════════════════════════
def con_original(original, html_resolucion, destino, pie, titulo):
    """el enunciado de la cátedra tal cual (sus hojas) y, a continuación, la resolución"""
    import pymupdf
    with tempfile.TemporaryDirectory() as tmp:
        res = os.path.join(tmp, 'resolucion.pdf')
        html_a_pdf(html_resolucion, res, pie, titulo)
        d = pymupdf.open(os.path.join(FUENTES, original))
        d.insert_pdf(pymupdf.open(res))
        d.set_metadata({'title': titulo})
        d.del_xml_metadata()
        d.save(destino, garbage=4, deflate=True)
        return len(d)


def main(que=('cajas', 'fia', 'consultorio', 'creditin', 'neumaticos')):
    pie = 'Diseño de Sistemas de Información · 3º parcial'
    if 'creditin' in que:
        dst = os.path.join(DEST, '3p-2026-11-07-creditin-resuelto.pdf')
        print(os.path.relpath(dst, RAIZ), html_a_pdf(doc_creditin_2026(), dst, pie + ' 07/11/2026 (CreditIn), resuelto', 'DSI · 3º parcial 07/11/2026 (CreditIn, temas 1 y 2), resuelto'), 'págs.')
    if 'neumaticos' in que:
        dst = os.path.join(DEST, '3p-2025-12-16-recuperatorio-neumaticos-resuelto.pdf')
        print(os.path.relpath(dst, RAIZ), html_a_pdf(doc_f1_neumaticos(), dst, pie + ' · recuperatorio 16/12/2025 (neumáticos), resuelto', 'DSI · Recuperatorio del 3º parcial 16/12/2025 (F1, neumáticos), resuelto'), 'págs.')
    if 'cajas' in que:
        dst = os.path.join(DEST, '3p-2025-11-01-cajas-de-seguridad-resuelto.pdf')
        print(os.path.relpath(dst, RAIZ), html_a_pdf(doc_cajas(), dst, pie + ' 01/11/2025 (cajas de seguridad), resuelto', 'DSI · 3º parcial 01/11/2025 (Cajas de seguridad), resuelto'), 'págs.')
    if 'fia' in que and 'doc_fia' in globals():
        dst = os.path.join(DEST, '3p-2025-11-29-recuperatorio-fia-resuelto.pdf')
        print(os.path.relpath(dst, RAIZ), con_original('recuperatorio-2025-11-29-fia.pdf', doc_fia(), dst, pie + ' · recuperatorio 29/11/2025 (FIA), resolución',
                                                       'DSI · Recuperatorio del 3º parcial 29/11/2025 (FIA Fórmula 1), resuelto'), 'págs.')
    if 'consultorio' in que and 'doc_consultorio' in globals():
        dst = os.path.join(DEST, '3p-2025-tipo-parcial-consultorio-resuelto.pdf')
        print(os.path.relpath(dst, RAIZ), con_original('tipo-parcial-3-2025-consultorio.pdf', doc_consultorio(), dst, pie + ' · tipo parcial 2025 (consultorio), resolución',
                                                       'DSI · Tipo 3º parcial 2025 (Consultorio de Salud Mental), resuelto'), 'págs.')


if __name__ == '__main__':
    main(sys.argv[1:] or ('cajas', 'fia', 'consultorio', 'creditin', 'neumaticos'))
