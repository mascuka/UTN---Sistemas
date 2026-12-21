#!/usr/bin/env python3
"""DSI · Final del 04/08/2026 (Gestión de solicitudes de servicio, patrón State): una resolución propia: vista de diseño con
el patrón aplicado, la secuencia del escenario rediseñada y la especificación (con pseudocódigo).

El enunciado llegó en fotos (en blanco, sin datos de nadie). Se pasó en limpio lo que se lee bien; dos números de caso de
uso de la máquina de estados no se leen y van sin número. Las fotos no se publican. Los datos del enunciado (glosario,
reglas, caso de uso, máquina de estados y la realización de análisis) están acá; la hoja «en papel», como la da la cátedra
y anotada a mano, la arma dsi_finales_papel.py.

Arma material/diseno-de-sistemas-de-informacion/final/final-2026-08-04-state-resolucion.pdf.
Desde la raíz:  python3 herramientas/quiz/dsi_final_state.py
"""
import os, sys
from html import escape
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import html_a_pdf, RAIZ                                   # noqa: E402
import aco_parciales_2023 as A                                     # noqa: E402
import dsi1_parciales as P1                                        # noqa: E402
from dsi_diagramas import maquina, clases, secuencia               # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'final', 'final-2026-08-04-state-resolucion.pdf')

GLOS = [('Gestor de servicio', 'empleado de la empresa, que trabaja en la Gerencia de Sistemas, y es responsable de la gestión de las solicitudes asociadas a un servicio en particular.'),
        ('Informador', 'empleado logueado en SST que crea solicitudes de servicio y luego da la conformidad o no a la resolución de la solicitud de servicio.'),
        ('Solicitud de servicio', 'cada pedido de soporte creado para un empleado. Tiene por objetivo requerir un servicio brindado por el área de soporte, por ejemplo, instalación de software, accesos, provisión de recursos informáticos, etc. Las solicitudes de servicio <u>no</u> refieren a una falla o error en los sistemas o aplicaciones.')]

RN = [('1. Gestor de servicio', 'Un gestor de servicio puede tener uno o más servicios a su cargo. Esta definición es realizada por el Coordinador de Soporte Técnico.'),
      ('2. Servicios y subservicios', 'Cada solicitud se registrará para un servicio y un subservicio. Los subservicios son únicos por cada servicio, no se repiten entre distintos servicios. Cada servicio tiene una serie de subservicios. Por ejemplo: <i>Servicio</i>: Software y licencias – <i>Subservicios</i>: instalación, desinstalación, gestión de licencias de software. <i>Servicio</i>: Usuarios – <i>Subservicios</i>: creación, baja, modificación.'),
      ('3. Notificación de solicitudes de servicio', 'El empleado <i>informador</i> debe definir un nivel de urgencia para la solicitud de servicio. Los niveles de urgencia existentes son: Crítica, Alta, Media, Baja. Ante una solicitud de servicio con urgencia Crítica, se notificará automáticamente al Gestor de servicio correspondiente.'),
      ('4. Plazo de respuesta', 'Cada solicitud de servicio tendrá un plazo de respuesta predefinido por parte del Gestor de servicio.'),
      ('5. Reapertura de la solicitud', 'Una solicitud puede ser reabierta por el empleado <i>informador</i> hasta 3 veces. En la siguiente oportunidad, si el empleado <i>informador</i> rechaza la resolución, la solicitud de servicio se considera como <b>no resuelta</b>.'),
      ('6. Asignaciones de técnico de soporte', 'Un técnico de soporte podrá tener hasta 10 solicitudes asignadas de manera simultánea. Si se alcanza ese umbral, SST bloqueará nuevas asignaciones hasta que se liberen casos. Cuando el técnico de soporte indica el fin de la resolución, la solicitud de servicio se coloca como <b>pendiente de conformidad</b>. SST notificará al empleado <i>informador</i> sobre la situación por email.'),
      ('7. Solicitud de servicio', 'Toda solicitud de servicio se registrará en el estado <b>Creada</b>. Para las solicitudes no factibles de resolución, el Gestor de servicio <b>cancelará</b> la solicitud, ingresando los comentarios pertinentes para comunicar al empleado <i>informador</i>, a través de un email generado por SST. Para las solicitudes <b>reabiertas</b> debido al rechazo de la resolución por parte del empleado <i>informador</i>, el Gestor de servicio estará obligado a asignar un técnico.'),
      ('8. Conformidad de una solicitud de servicio', 'El empleado <i>informador</i> dispone de 48 horas para aceptar o rechazar la resolución brindada. Si acepta la resolución, la solicitud de servicio queda <b>finalizada</b>. Si rechaza la resolución, la solicitud de servicio se <b>reabre</b>, ingresando información adicional si fuera necesario. En caso de no responder (aceptar o rechazar), pasadas las 48 horas desde la finalización de la resolución, la solicitud de servicio queda finalizada de manera definitiva.')]

CU_CAB = ['<b>Nro. de orden:</b> 05 · <b>Nombre:</b> Registrar factibilidad de resolución de solicitud de servicio',
          '<b>Prioridad:</b> Alta · <b>Complejidad:</b> Mediano · <b>Tipo:</b> Concreto',
          '<b>Actor principal:</b> Gestor de servicio (GS) · <b>Actor secundario:</b> Servicio de correo electrónico',
          '<b>Objetivo:</b> registrar el resultado del análisis de factibilidad de una solicitud de servicio y la asignación de esta a un técnico de soporte cuando sea factible.',
          '<b>Flujo descripto:</b> existen solicitudes pendientes de análisis, la solicitud seleccionada está en estado Creada, es factible de resolución y existen técnicos de soporte disponibles para realizar la asignación.']
CU_PASOS = ['<b>GS:</b> selecciona la opción para evaluar una solicitud de servicio.',
            '<b>Sistema:</b> determina, a partir del usuario logueado, cada uno de los servicios para los cuales es gestor de servicio (GS).',
            '<b>Sistema:</b> busca las solicitudes de servicio por cada uno de los servicios asociados al GS, que se encuentren pendientes de análisis (leer observación 2) y hay solicitudes de servicio. El sistema calcula la cantidad de solicitudes de servicio por servicio y subservicio.',
            '<b>Sistema:</b> por cada solicitud de servicio encontrada: obtiene los datos a mostrar de la solicitud de servicio (número de solicitud, título y nivel de urgencia) y determina si se excedió el plazo de respuesta a partir del cálculo de la demora de respuesta (leer observación 3).',
            '<b>Sistema:</b> ordena las solicitudes de servicio por servicio y subservicio, y muestra el nombre de cada servicio y la cantidad total de solicitudes de servicio; el nombre de cada subservicio y, por cada subservicio, la cantidad total de solicitudes de servicio, la cantidad de solicitudes que exceden el plazo de respuesta y las solicitudes de servicio con su número de solicitud, título, nivel de urgencia y estado, ordenadas por demora de respuesta (leer observación 4).',
            '<b>GS:</b> selecciona una solicitud de servicio a analizar.',
            '<b>Sistema:</b> determina que la solicitud de servicio se encuentra en estado creada. El sistema busca y muestra información complementaria: descripción de la solicitud, fecha de creación y archivos adjuntos si posee.',
            '<b>Sistema:</b> muestra todos los estados posibles a los que puede pasar la solicitud de servicio (leer observación 5).',
            '<b>GS:</b> selecciona el estado que implica asignación de técnico de soporte a la solicitud de servicio.',
            '<b>Sistema:</b> busca empleados cuyo puesto es Técnico de soporte, que se encuentren disponibles para una nueva asignación, y hay al menos un técnico de soporte (leer observación 6). El sistema muestra nombre y apellido de cada técnico de soporte y cantidad de solicitudes de servicio asignadas actualmente.',
            '<b>GS:</b> selecciona el técnico de soporte al que le asignará la solicitud de servicio.',
            '<b>Sistema:</b> solicita confirmación de la asignación de técnico de soporte para la resolución de la solicitud de servicio.',
            '<b>GS:</b> confirma la asignación de técnico de soporte para resolver la solicitud de servicio.',
            '<b>Sistema:</b> registra la asignación del técnico de soporte a la solicitud y actualiza el estado de la solicitud a «Asignada». Fin del caso de uso.']
CU_ALT = ['No existen solicitudes de servicio pendientes de análisis.', 'La solicitud de servicio seleccionada se encuentra reabierta.',
          'El estado seleccionado implica la cancelación de la solicitud de servicio.', 'No hay técnicos de soporte disponibles para asignar la solicitud de servicio.',
          'El GS ingresa comentarios.', 'Se decide enviar una notificación por mail al Informador.', 'Búsqueda de solicitud de servicio por código.']
CU_OBS = ['El Gestor de servicio puede cancelar la ejecución del caso de uso en cualquier momento previo a la confirmación.',
          '<u>Solicitud pendiente de análisis</u>: se considera cualquier solicitud de servicio en estado creada o reabierta.',
          '<u>Demora de respuesta</u>: tiempo transcurrido desde la fecha/hora de carga o reapertura de la solicitud, y la fecha/hora actual.',
          'Las solicitudes se ordenan según demora de respuesta, de mayor a menor tiempo.',
          'Los estados posibles a los que puede pasar la solicitud de servicio que está en estado creada son: <b>Asignada</b> (la solicitud cuenta con una solución factible y se asignará a un técnico de soporte para su resolución) y <b>Cancelada</b> (la solicitud de servicio se cancelará por no contar con solución factible).',
          'Referirse a la regla de negocio 6, Asignaciones de técnico de soporte.']


def maquina_ss():
    """la que da la cátedra (dos números de caso de uso no se leen en las fotos: van sin número)"""
    E = {'Creada': (240, 70), 'Asignada': (760, 70), 'Cancelada': (110, 215), 'Reabierta': (420, 215), 'PendienteDeConformidad': (760, 215),
         'NoResuelta': (420, 360), 'Finalizada': (760, 400)}
    F = '5. Registrar factibilidad de resolución\nde solicitud de servicio'
    T = [('Creada', 'Asignada', F + ' /asignarATecnico()', (500, 26), None),
         ('Creada', 'Cancelada', '5. Registrar factibilidad\nde resolución de solicitud\nde servicio /cancelar()', (88, 128), None),
         ('Reabierta', 'Asignada', F + '\n/asignarATecnico()', (560, 120), None),
         ('Asignada', 'PendienteDeConformidad', 'Registrar fin de trabajo\nsobre una SS\n/finalizarResolucion()', (850, 132), None),
         ('PendienteDeConformidad', 'Reabierta', '2. Registrar respuesta de atención a una SS\n[cantidad de rechazos de resolución < 4]\n/rechazarResolucion()', (590, 252), None),
         ('PendienteDeConformidad', 'PendienteDeConformidad', '4. Controlar plazo de recepción de respuesta\ndel Informador [pasaron 48 horas desde la\nresolución sin recibir respuesta = NO]\n/controlarPlazoRespuesta()', (1010, 200), 'abajo'),
         ('PendienteDeConformidad', 'NoResuelta', '2. Registrar respuesta de atención de una SS\n[cantidad de rechazos de resolución = 4]\n/rechazarResolucion()', (560, 330), None),
         ('PendienteDeConformidad', 'Finalizada', '2. Registrar respuesta de atención de una SS.\n4. Controlar plazo de recepción de respuesta\ndel Informador [pasaron 48 horas desde la resolución\nsin recibir respuesta o el Informador acepta\nla resolución = SÍ] /finalizarSS()', (995, 318), None),
         ('Cancelada', 'F0', '', (0, 0), None), ('NoResuelta', 'F0', '', (0, 0), None), ('Finalizada', 'F0', '', (0, 0), [(760, 470), (110, 470)])]
    return maquina(E, T, 1150, 500, iniciales=[(30, 70, 'Creada', '1. Registrar solicitud\nde servicio /new()', (100, 40))], finales=[(110, 470)])


def clases_analisis():
    """la vista estática de la realización de análisis que da la cátedra (pasada de la foto: nombres de atributos y métodos sin tipos)"""
    C = {
        'PantallaAnalizarSolicitud': dict(x=8, y=8, w=290, est='boundary',
            at=['- btnConfirmar', '- cmbEstadosPosibles', '- grdSolicitudesDeServicio', '- grdTecnicosDisponibles', '- lblDescripcionSS', '- txtDescripcionSS'],
            met=['+ habilitarPantalla()', '+ opcionAnalizarSolicitud()', '+ pedirConfirmacion()', '+ presentarEstadosPosibles()',
                 '+ presentarInfoComplementariaSolicitud()', '+ presentarSolicitudesPorServicioYSubservicio()', '+ presentarTecnicosDisponibles()',
                 '+ tomarConfirmacionAsignacionDeTecnico()', '+ tomarSeleccionDeTecnico()', '+ tomarSeleccionEstadoSolicitud()', '+ tomarSeleccionSolicitud()']),
        'GestorAnalizarSolicitud': dict(x=360, y=8, w=330, est='control',
            at=['- cantidadDeSolicitudesPorServicioYSubservicio', '- fechaHoraActual', '- gestorDeServicio', '- serviciosYSubserviciosParaElGestor',
                '- sesionActual', '- solicitudesDeServicio', '- solicitudesDeServicioAMostrar', '- solicitudSeleccionada', '- tecnicos',
                '- tecnicoSeleccionado', '- usuarioLogueado'],
            met=['+ analizarSolicitud()', '+ buscarEstadosPosiblesParaSolicitud()', '+ buscarSolicitudesDeServiciosDelGestor()', '+ buscarTecnicosDisponibles()',
                 '+ contarAsignacionesPorTecnico()', '+ contarSolicitudesQueExcedenPlazoDeRta()', '+ contarSolicitudPorServicioYSubservicio()',
                 '+ determinarEstadoDeSolicitud()', '+ finCU()', '+ mostrarSolicitudSeleccionada()', '+ obtenerDatosDeTecnico()', '+ obtenerEmpleadoGestor()',
                 '+ obtenerFechaHoraActual()', '+ obtenerServiciosDelGestor()', '+ ordenarSSPorDemoraRespuesta()', '+ tomarConfirmacionAsignacionDeTecnico()',
                 '+ tomarSeleccionDeTecnico()', '+ tomarSeleccionEstadoSolicitud()', '+ tomarSeleccionSolicitud()']),
        'Estado': dict(x=1010, y=8, w=180, at=['- descripcion', '- nombre'], met=['+ esAsignada()', '+ esCancelada()', '+ esCreada()', '+ esReabierta()']),
        'CambioDeEstado': dict(x=740, y=190, w=200, at=['- fechaHoraDesde', '- fechaHoraHasta'],
            met=['+ esActual()', '+ esPendienteDeAnalisis()', '+ finalizarCambioDeEstado()', '+ getFechaHoraDesde()', '+ new()', '+ tieneEstadoAsignada()']),
        'Archivo': dict(x=1010, y=300, w=170, at=['- archivo', '- nombre'], met=['+ mostrarArchivo()']),
        'Usuario': dict(x=8, y=470, w=130, at=['- nombreUsuario', '- password']),
        'Sesion': dict(x=230, y=470, w=150, at=['- fechaHoraFin', '- fechaHoraInicio'], met=['+ getUsuario()']),
        'Empleado': dict(x=110, y=650, w=250, at=['- apellido', '- email', '- legajo', '- nombre'],
            met=['+ esMiUsuario()', '+ mostrarNombreYApellido()', '+ obtenerMisServiciosYSubservicios()', '+ soyTecnicoDeSoporte()']),
        'AsignacionDeTecnico': dict(x=470, y=480, w=180, at=['- fechaHora'], met=['+ esDeTecnico()', '+ new()']),
        'SolicitudDeServicio': dict(x=760, y=470, w=340, at=['- codigoSolicitud', '- descripcion', '- fechaCreacion', '- titulo'],
            met=['+ asignarATecnico()', '+ calcularDemoraDeRespuesta()', '+ cancelar()', '+ controlarPlazoRespuesta()', '+ crearCE()', '+ esDeSubservicio()',
                 '+ estaAsignadaATecnico()', '+ estaEnEstadoAsignada()', '+ estoyPendienteDeAnalisis()', '+ finalizarCEActual()', '+ finalizarResolucion()',
                 '+ finalizarSS()', '+ getArchivos()', '+ getDescripcion()', '+ getFechaCreacion()', '+ mostrarCodigoTituloNivelUrgenciaSSPteAnalisis()', '+ new()',
                 '+ rechazarResolucion()', '+ superaPlazoDeRespuesta()', '+ tieneArchivosAdjuntos()']),
        'Puesto': dict(x=8, y=960, w=170, at=['- nombre'], met=['+ esTecnicoDeSoporte()']),
        'Servicio': dict(x=240, y=960, w=170, at=['- codigo', '- descripcion', '- nombre'], met=['+ getNombre()', '+ getSubservicios()']),
        'Subservicio': dict(x=500, y=960, w=160, at=['- codigo', '- descripcion', '- nombre'], met=['+ getNombre()']),
        'PlazoDeRespuesta': dict(x=740, y=960, w=200, at=['- plazoDeRespuesta'], met=['+ getPlazoDeRespuesta()']),
        'NivelDeUrgencia': dict(x=1010, y=960, w=170, at=['- descripcion', '- nombre'], met=['+ getNombre()']),
    }
    A = [('PantallaAnalizarSolicitud', 'GestorAnalizarSolicitud', '', 'dep'), ('GestorAnalizarSolicitud', 'Sesion', '', 'dep'),
         ('GestorAnalizarSolicitud', 'Empleado', '', 'dep'), ('GestorAnalizarSolicitud', 'SolicitudDeServicio', '', 'dep'),
         ('Sesion', 'Usuario', 'usuario 1', 'nav'), ('Empleado', 'Usuario', 'usuario 1', 'nav'), ('Empleado', 'Puesto', 'puesto 1', 'nav'),
         ('Servicio', 'Empleado', 'gestorDelServicio 1', 'nav'), ('Servicio', 'Subservicio', 'subservicio 1..*', 'agr'),
         ('CambioDeEstado', 'Estado', 'estado 1', 'nav'), ('SolicitudDeServicio', 'CambioDeEstado', 'cambiosDeEstado 1..*', 'nav'),
         ('SolicitudDeServicio', 'Archivo', 'archivo 0..*', 'nav'), ('SolicitudDeServicio', 'AsignacionDeTecnico', 'tecnicoAsignado 0..*', 'nav'),
         ('AsignacionDeTecnico', 'Empleado', 'tecnico 1', 'nav'), ('SolicitudDeServicio', 'Empleado', 'informador 1', 'nav', (40, 18)),
         ('SolicitudDeServicio', 'Subservicio', 'subservicio 1', 'nav'), ('SolicitudDeServicio', 'PlazoDeRespuesta', 'plazoRespuesta 1', 'nav'),
         ('SolicitudDeServicio', 'NivelDeUrgencia', 'urgencia 1', 'nav'), ('PlazoDeRespuesta', 'Subservicio', 'subservicio 1', 'nav'),
         ('PlazoDeRespuesta', 'NivelDeUrgencia', 'urgencia 1', 'nav')]
    s = clases(C, A, 1200, 1110)
    # la asociación de Empleado consigo mismo (los empleados a cargo): un lazo arriba a la derecha de la caja
    x, y = 330, 650
    lazo = (f"<path d='M{x} {y} L{x} {y - 26} L{x + 22} {y - 26} L{x + 22} {y}' fill='none' stroke='#0f172a' stroke-width='1.1'/>"
            f"<path d='M{x + 17} {y - 8} L{x + 22} {y} L{x + 27} {y - 8}' fill='none' stroke='#0f172a' stroke-width='1.1'/>"
            f"<text x='{x - 4}' y='{y - 30}' font-size='8.6' fill='#1e3a8a' text-anchor='end'>aQuienesTengoACargo 0..*</text>")
    return s.replace('</svg>', lazo + '</svg>')


def secuencia_analisis():
    """la vista dinámica de análisis que da la cátedra (dos hojas apaisadas en el examen). La foto no se lee entera: está rearmada
    con lo que se lee y con los métodos de la vista estática; lo que depende del estado es como lo da la cátedra (ver CAMBIOS)."""
    P = [('gs', 'Gestor de servicio', 'actor'), ('p', ':PantallaAnalizarSolicitud', 'boundary'), ('g', ':GestorAnalizarSolicitud', 'control'),
         ('ses', 'actual:Sesion', 'entity'), ('emp', ':Empleado', 'entity'), ('srv', ':Servicio', 'entity'), ('sub', ':Subservicio', 'entity'),
         ('ss', ':SolicitudDeServicio', 'entity'), ('ce', ':CambioDeEstado', 'entity'), ('est', ':Estado', 'entity'),
         ('niv', ':NivelDeUrgencia', 'entity'), ('pla', ':PlazoDeRespuesta', 'entity'), ('sel', 'seleccionada:SolicitudDeServicio', 'entity'),
         ('arc', ':Archivo', 'entity'), ('est2', ':Estado', 'entity'), ('emp2', ':Empleado', 'entity'), ('pue', ':Puesto', 'entity'),
         ('asg', ':AsignacionDeTecnico', 'entity'), ('ace', 'actual:CambioDeEstado', 'entity'), ('nce', ':CambioDeEstado', 'entity')]
    M = [('m', 'gs', 'p', 'opcionAnalizarSolicitud()'), ('m', 'p', 'p', 'habilitarPantalla()'), ('m', 'p', 'g', 'analizarSolicitud()'),
         ('m', 'g', 'g', 'obtenerEmpleadoGestor()'), ('m', 'g', 'ses', 'getUsuario()'), ('m', 'g', 'emp', '*esMiUsuario()'),
         ('m', 'g', 'g', 'obtenerServiciosDelGestor()'), ('m', 'g', 'emp', 'obtenerMisServiciosYSubservicios()'),
         ('loop', 'mientras haya servicios del gestor', 'emp', 'sub'),
         ('m', 'emp', 'srv', 'getNombre()'), ('m', 'emp', 'srv', 'getSubservicios()'), ('m', 'srv', 'sub', '*getNombre()'), ('fin',),
         ('m', 'g', 'g', 'obtenerFechaHoraActual()'), ('m', 'g', 'g', 'buscarSolicitudesDeServiciosDelGestor()'),
         ('loop', 'mientras haya solicitudes de servicio', 'g', 'pla'),
         ('m', 'g', 'ss', 'esDeSubservicio()'), ('m', 'g', 'ss', 'estoyPendienteDeAnalisis()'),
         ('m', 'ss', 'ce', '*esActual()'), ('m', 'ss', 'ce', 'esPendienteDeAnalisis()'), ('m', 'ce', 'est', 'esCreada()'), ('m', 'ce', 'est', 'esReabierta()'),
         ('m', 'g', 'ss', 'mostrarCodigoTituloNivelUrgenciaSSPteAnalisis()'), ('m', 'ss', 'niv', 'getNombre()'),
         ('m', 'g', 'ss', 'superaPlazoDeRespuesta()'), ('m', 'ss', 'ss', 'calcularDemoraDeRespuesta()'), ('m', 'ss', 'pla', 'getPlazoDeRespuesta()'), ('fin',),
         ('m', 'g', 'g', 'contarSolicitudPorServicioYSubservicio()'), ('m', 'g', 'g', 'contarSolicitudesQueExcedenPlazoDeRta()'),
         ('m', 'g', 'g', 'ordenarSSPorDemoraRespuesta()'), ('m', 'g', 'p', 'presentarSolicitudesPorServicioYSubservicio()'),
         ('m', 'gs', 'p', 'tomarSeleccionSolicitud()'), ('m', 'p', 'g', 'tomarSeleccionSolicitud()'),
         ('m', 'g', 'g', 'determinarEstadoDeSolicitud()'), ('m', 'g', 'g', 'mostrarSolicitudSeleccionada()'),
         ('m', 'g', 'sel', 'getDescripcion()'), ('m', 'g', 'sel', 'getFechaCreacion()'), ('m', 'g', 'sel', 'tieneArchivosAdjuntos()'),
         ('m', 'g', 'sel', 'getArchivos()'), ('m', 'sel', 'arc', '*mostrarArchivo()'), ('m', 'g', 'p', 'presentarInfoComplementariaSolicitud()'),
         ('m', 'g', 'g', 'buscarEstadosPosiblesParaSolicitud()'),
         ('loop', 'mientras haya estados', 'g', 'est2'), ('m', 'g', 'est2', 'esAsignada()'), ('m', 'g', 'est2', 'esCancelada()'), ('fin',),
         ('m', 'g', 'p', 'presentarEstadosPosibles()'), ('m', 'gs', 'p', 'tomarSeleccionEstadoSolicitud()'), ('m', 'p', 'g', 'tomarSeleccionEstadoSolicitud()'),
         ('corte',),
         ('m', 'g', 'g', 'buscarTecnicosDisponibles()'),
         ('loop', 'mientras haya empleados', 'g', 'pue'), ('m', 'g', 'emp2', 'soyTecnicoDeSoporte()'), ('m', 'emp2', 'pue', 'esTecnicoDeSoporte()'), ('fin',),
         ('loop', 'por cada técnico, mientras haya solicitudes de servicio', 'g', 'asg'),
         ('m', 'g', 'ss', 'estaAsignadaATecnico()'), ('m', 'ss', 'asg', '*esDeTecnico()'),
         ('m', 'g', 'ss', 'estaEnEstadoAsignada()'), ('m', 'ss', 'ce', '*esActual()'), ('m', 'ss', 'ce', 'tieneEstadoAsignada()'), ('m', 'ce', 'est', 'esAsignada()'),
         ('fin',),
         ('m', 'g', 'g', 'contarAsignacionesPorTecnico()'), ('m', 'g', 'g', 'obtenerDatosDeTecnico()'), ('m', 'g', 'emp2', '*mostrarNombreYApellido()'),
         ('m', 'g', 'p', 'presentarTecnicosDisponibles()'),
         ('m', 'gs', 'p', 'tomarSeleccionDeTecnico()'), ('m', 'p', 'g', 'tomarSeleccionDeTecnico()'), ('m', 'g', 'p', 'pedirConfirmacion()'),
         ('m', 'gs', 'p', 'tomarConfirmacionAsignacionDeTecnico()'), ('m', 'p', 'g', 'tomarConfirmacionAsignacionDeTecnico()'),
         ('loop', 'mientras haya estados', 'g', 'est2'), ('m', 'g', 'est2', 'esAsignada()'), ('fin',),
         ('m', 'g', 'sel', 'asignarATecnico()'), ('m', 'sel', 'asg', 'new()'),
         ('m', 'sel', 'sel', 'finalizarCEActual()'), ('m', 'sel', 'ace', '*esActual()'), ('m', 'sel', 'ace', 'finalizarCambioDeEstado()'),
         ('m', 'sel', 'sel', 'crearCE()'), ('m', 'sel', 'nce', 'new()'),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=112, por_hoja=None)


def clases_state():
    """vista de diseño (estructura completa) con el patrón State aplicado a SolicitudDeServicio"""
    C = {
        'PantallaAnalizarSolicitud': dict(x=8, y=8, w=372, est='boundary',
            at=['- btnConfirmar: Button', '- cmbEstadosPosibles: ComboBox', '- grdSolicitudesDeServicio: Grid', '- grdTecnicosDisponibles: Grid', '- lblDescripcionSS: Label'],
            met=['+ opcionAnalizarSolicitud(): void', '+ habilitarPantalla(): void', '+ presentarSolicitudesPorServicioYSubservicio(datos: List): void',
                 '+ tomarSeleccionSolicitud(): void', '+ presentarInfoComplementariaSolicitud(desc: String, fecha: Date, archivos: List): void',
                 '+ presentarEstadosPosibles(estados: List<String>): void', '+ tomarSeleccionEstadoSolicitud(): void',
                 '+ presentarTecnicosDisponibles(tecnicos: List): void', '+ tomarSeleccionDeTecnico(): void', '+ pedirConfirmacion(): void',
                 '+ tomarConfirmacionAsignacionDeTecnico(): void']),
        'GestorAnalizarSolicitud': dict(x=410, y=8, w=380, est='control',
            at=['- fechaHoraActual: DateTime', '- gestorDeServicio: Empleado', '- serviciosDelGestor: List<Servicio>', '- solicitudesPendientes: List<SolicitudDeServicio>',
                '- solicitudSeleccionada: SolicitudDeServicio', '- estadosPosibles: List<String>', '- estadoSeleccionado: String',
                '- tecnicosDisponibles: List<Empleado>', '- tecnicoSeleccionado: Empleado'],
            met=['+ analizarSolicitud(): void', '+ obtenerEmpleadoGestor(): Empleado', '+ obtenerServiciosDelGestor(): void', '+ obtenerFechaHoraActual(): DateTime',
                 '+ buscarSolicitudesDeServiciosDelGestor(): void', '+ contarSolicitudPorServicioYSubservicio(): void', '+ contarSolicitudesQueExcedenPlazoDeRta(): void',
                 '+ ordenarSSPorDemoraRespuesta(): void', '+ tomarSeleccionSolicitud(ss: SolicitudDeServicio): void', '+ mostrarSolicitudSeleccionada(): void',
                 '+ buscarEstadosPosiblesParaSolicitud(): void', '+ tomarSeleccionEstadoSolicitud(estado: String): void', '+ buscarTecnicosDisponibles(): void',
                 '+ contarAsignacionesPorTecnico(t: Empleado): int', '+ obtenerDatosDeTecnico(): void', '+ tomarSeleccionDeTecnico(t: Empleado): void',
                 '+ tomarConfirmacionAsignacionDeTecnico(): void', '+ finCU(): void']),
        'Sesion': dict(x=850, y=8, w=220, at=['- fechaHoraInicio: DateTime', '- fechaHoraFin: DateTime'], met=['+ getUsuario(): Usuario']),
        'Usuario': dict(x=1130, y=8, w=210, at=['- nombreUsuario: String', '- password: String']),
        'Empleado': dict(x=850, y=140, w=320, at=['- legajo: int', '- nombre: String', '- apellido: String', '- email: String'],
            met=['+ esMiUsuario(u: Usuario): boolean', '+ obtenerMisServiciosYSubservicios(): List<Servicio>', '+ soyTecnicoDeSoporte(): boolean', '+ mostrarNombreYApellido(): String']),
        'Puesto': dict(x=1210, y=140, w=200, at=['- nombre: String'], met=['+ esTecnicoDeSoporte(): boolean']),
        'Servicio': dict(x=1210, y=270, w=230, at=['- codigo: int', '- nombre: String', '- descripcion: String'], met=['+ getNombre(): String', '+ getSubservicios(): List<Subservicio>']),
        'Subservicio': dict(x=1210, y=420, w=230, at=['- codigo: int', '- nombre: String', '- descripcion: String'], met=['+ getNombre(): String']),
        'SolicitudDeServicio': dict(x=470, y=420, w=430,
            at=['- codigoSolicitud: int', '- titulo: String', '- descripcion: String', '- fechaCreacion: DateTime', '- cantidadRechazos: int', '- estadoActual: Estado'],
            met=['+ new(…)', '+ esDeSubservicio(s: Subservicio): boolean', '+ estoyPendienteDeAnalisis(): boolean', '+ mostrarCodigoTituloNivelUrgencia(): String[]',
                 '+ superaPlazoDeRespuesta(fh: DateTime): boolean', '+ calcularDemoraDeRespuesta(fh: DateTime): int', '+ getNombreEstado(): String',
                 '+ getDescripcion(): String', '+ getFechaCreacion(): DateTime', '+ tieneArchivosAdjuntos(): boolean', '+ getArchivos(): List<Archivo>',
                 '+ getEstadosPosibles(): List<String>', '+ estaAsignadaATecnico(t: Empleado): boolean', '+ estaEnEstadoAsignada(): boolean',
                 '+ asignarATecnico(fh: DateTime, t: Empleado): void', '+ cancelar(fh: DateTime, comentario: String): void',
                 '+ finalizarResolucion(fh: DateTime, comentario: String): void', '+ rechazarResolucion(fh: DateTime, info: String): void',
                 '+ finalizarSS(fh: DateTime): void', '+ controlarPlazoRespuesta(fh: DateTime): void',
                 '+ crearAsignacion(t: Empleado, fh: DateTime): void', '+ getCambiosDeEstado(): List<CambioDeEstado>',
                 '+ agregarCambioDeEstado(ce: CambioDeEstado): void', '+ setEstadoActual(e: Estado): void',
                 '+ incrementarRechazos(): void', '+ getCantidadRechazos(): int']),
        'CambioDeEstado': dict(x=40, y=470, w=330, at=['- fechaHoraDesde: DateTime', '- fechaHoraHasta: DateTime', '- estado: Estado'],
            met=['+ new(fh: DateTime, e: Estado)', '+ esActual(): boolean', '+ getFechaHoraDesde(): DateTime', '+ setFechaHoraHasta(fh: DateTime): void']),
        'AsignacionDeTecnico': dict(x=1000, y=560, w=270, at=['- fechaHora: DateTime'], met=['+ new(t: Empleado, fh: DateTime)', '+ esDeTecnico(t: Empleado): boolean']),
        'Archivo': dict(x=1000, y=680, w=230, at=['- nombre: String', '- archivo: File'], met=['+ mostrarArchivo(): void']),
        'NivelDeUrgencia': dict(x=1000, y=790, w=230, at=['- nombre: String', '- descripcion: String'], met=['+ getNombre(): String']),
        'PlazoDeRespuesta': dict(x=1270, y=790, w=230, at=['- plazoDeRespuesta: int'], met=['+ getPlazoDeRespuesta(): int']),
        'Estado': dict(x=330, y=930, w=560, abst=True, at=['# nombre: String'],
            met=['+ getNombre(): String', '+ esPendienteDeAnalisis(): boolean', '+ esAsignada(): boolean', '+ getEstadosPosibles(): List<String>',
                 '+ asignarATecnico(ss: SolicitudDeServicio, fh: DateTime, t: Empleado): void', '+ cancelar(ss: SolicitudDeServicio, fh: DateTime, comentario: String): void',
                 '+ finalizarResolucion(ss: SolicitudDeServicio, fh: DateTime, comentario: String): void',
                 '+ rechazarResolucion(ss: SolicitudDeServicio, fh: DateTime, info: String): void', '+ finalizarSS(ss: SolicitudDeServicio, fh: DateTime): void',
                 '+ controlarPlazoRespuesta(ss: SolicitudDeServicio, fh: DateTime): void',
                 '# buscarCambioEstadoActual(ss: SolicitudDeServicio): CambioDeEstado', '# cambiarEstado(ss: SolicitudDeServicio, fh: DateTime, nuevo: Estado): void']),
        'Creada': dict(x=8, y=1200, w=250, met=['+ esPendienteDeAnalisis(): boolean', '+ getEstadosPosibles(): List<String>', '+ asignarATecnico(ss, fh, t): void', '+ cancelar(ss, fh, comentario): void']),
        'Reabierta': dict(x=268, y=1200, w=250, met=['+ esPendienteDeAnalisis(): boolean', '+ getEstadosPosibles(): List<String>', '+ asignarATecnico(ss, fh, t): void']),
        'Asignada': dict(x=528, y=1200, w=250, met=['+ esAsignada(): boolean', '+ finalizarResolucion(ss, fh, comentario): void']),
        'PendienteDeConformidad': dict(x=788, y=1200, w=270, met=['+ rechazarResolucion(ss, fh, info): void', '+ finalizarSS(ss, fh): void', '+ controlarPlazoRespuesta(ss, fh): void']),
        'Cancelada': dict(x=1068, y=1200, w=120), 'NoResuelta': dict(x=1198, y=1200, w=120), 'Finalizada': dict(x=1328, y=1200, w=120),
    }
    for k in ('Creada', 'Reabierta', 'Asignada', 'PendienteDeConformidad', 'Cancelada', 'NoResuelta', 'Finalizada'):
        C[k].setdefault('at', [])
    A = [('PantallaAnalizarSolicitud', 'GestorAnalizarSolicitud', '', 'dep'),
         ('GestorAnalizarSolicitud', 'Sesion', '', 'dep'), ('GestorAnalizarSolicitud', 'Empleado', '', 'dep'),
         ('GestorAnalizarSolicitud', 'SolicitudDeServicio', '', 'dep'),
         ('Sesion', 'Usuario', 'usuario 1', 'nav'), ('Empleado', 'Usuario', 'usuario 1', 'nav'), ('Empleado', 'Puesto', 'puesto 1', 'nav'),
         ('Servicio', 'Empleado', 'gestorDelServicio 1', 'nav'), ('Servicio', 'Subservicio', 'subservicios 1..*', 'comp'),
         ('SolicitudDeServicio', 'Subservicio', 'subservicio 1', 'nav'),
         ('SolicitudDeServicio', 'AsignacionDeTecnico', 'asignaciones 0..*', 'comp'), ('AsignacionDeTecnico', 'Empleado', 'tecnico 1', 'nav'),
         ('SolicitudDeServicio', 'Archivo', 'archivos 0..*', 'nav'), ('SolicitudDeServicio', 'NivelDeUrgencia', 'urgencia 1', 'nav'),
         ('SolicitudDeServicio', 'PlazoDeRespuesta', 'plazo 1', 'nav'),
         ('SolicitudDeServicio', 'CambioDeEstado', 'cambiosDeEstado 1..*', 'comp'), ('CambioDeEstado', 'Estado', 'estado 1', 'nav'),
         ('SolicitudDeServicio', 'Estado', 'estadoActual 1', 'nav')]
    A += [(k, 'Estado', '', 'gen') for k in ('Creada', 'Reabierta', 'Asignada', 'PendienteDeConformidad', 'Cancelada', 'NoResuelta', 'Finalizada')]
    return clases(C, A, 1510, 1330)


def secuencia_state():
    """el escenario del CU 05 con el rediseño: lo que dependía del estado ahora lo responde el objeto estado"""
    P = [('gs', 'Gestor de servicio', 'actor'), ('p', ':PantallaAnalizarSolicitud', 'boundary'), ('g', ':GestorAnalizarSolicitud', 'control'),
         ('ses', 'actual:Sesion', 'entity'), ('emp', ':Empleado', 'entity'), ('pue', ':Puesto', 'entity'), ('srv', ':Servicio', 'entity'), ('sub', ':Subservicio', 'entity'),
         ('ss', ':SolicitudDeServicio', 'entity'), ('est', ':Estado', 'entity'), ('niv', ':NivelDeUrgencia', 'entity'), ('pla', ':PlazoDeRespuesta', 'entity'),
         ('asg', ':AsignacionDeTecnico', 'entity'), ('sel', 'seleccionada:SolicitudDeServicio', 'entity'), ('cre', 'actual:Creada', 'entity'),
         ('arc', ':Archivo', 'entity'), ('ce', ':CambioDeEstado', 'entity'), ('nas', 'nueva:AsignacionDeTecnico', 'entity'),
         ('nue', 'nueva:Asignada', 'entity'), ('nce', 'nuevo:CambioDeEstado', 'entity')]
    M = [('m', 'gs', 'p', 'opcionAnalizarSolicitud()'), ('m', 'p', 'p', 'habilitarPantalla()'), ('m', 'p', 'g', 'analizarSolicitud()'),
         ('m', 'g', 'g', 'obtenerEmpleadoGestor()'), ('m', 'g', 'ses', 'getUsuario()'), ('m', 'g', 'emp', '*esMiUsuario(usuario)'),
         ('m', 'g', 'g', 'obtenerServiciosDelGestor()'), ('m', 'g', 'emp', 'obtenerMisServiciosYSubservicios()'),
         ('loop', 'mientras haya servicios del gestor', 'emp', 'sub'),
         ('m', 'emp', 'srv', 'getNombre()'), ('m', 'emp', 'srv', 'getSubservicios()'), ('m', 'srv', 'sub', '*getNombre()'), ('fin',),
         ('m', 'g', 'g', 'obtenerFechaHoraActual()'), ('m', 'g', 'g', 'buscarSolicitudesDeServiciosDelGestor()'),
         ('loop', 'mientras haya solicitudes', 'g', 'pla'),
         ('m', 'g', 'ss', 'esDeSubservicio(subservicio)'), ('m', 'g', 'ss', 'estoyPendienteDeAnalisis()'), ('m', 'ss', 'est', 'esPendienteDeAnalisis()'),
         ('nota', 'est', 'State: contesta el estado actual (Creada y Reabierta → sí)'),
         ('m', 'g', 'ss', 'mostrarCodigoTituloNivelUrgencia()'), ('m', 'ss', 'niv', 'getNombre()'),
         ('m', 'g', 'ss', 'superaPlazoDeRespuesta(fechaHoraActual)'), ('m', 'ss', 'ss', 'calcularDemoraDeRespuesta(fechaHoraActual)'),
         ('m', 'ss', 'pla', 'getPlazoDeRespuesta()'), ('fin',),
         ('m', 'g', 'g', 'contarSolicitudPorServicioYSubservicio()'), ('m', 'g', 'g', 'contarSolicitudesQueExcedenPlazoDeRta()'),
         ('m', 'g', 'g', 'ordenarSSPorDemoraRespuesta()'), ('m', 'g', 'p', 'presentarSolicitudesPorServicioYSubservicio()'),
         ('m', 'gs', 'p', 'tomarSeleccionSolicitud()'), ('m', 'p', 'g', 'tomarSeleccionSolicitud()'),
         ('m', 'g', 'g', 'mostrarSolicitudSeleccionada()'), ('m', 'g', 'sel', 'getNombreEstado()'), ('m', 'sel', 'cre', 'getNombre()'),
         ('m', 'g', 'sel', 'getDescripcion()'), ('m', 'g', 'sel', 'getFechaCreacion()'), ('m', 'g', 'sel', 'tieneArchivosAdjuntos()'),
         ('m', 'g', 'sel', 'getArchivos()'), ('m', 'sel', 'arc', '*mostrarArchivo()'), ('m', 'g', 'p', 'presentarInfoComplementariaSolicitud()'),
         ('m', 'g', 'g', 'buscarEstadosPosiblesParaSolicitud()'), ('m', 'g', 'sel', 'getEstadosPosibles()'), ('m', 'sel', 'cre', 'getEstadosPosibles()'),
         ('nota', 'cre', 'State: Creada sabe a qué estados puede pasar (Asignada, Cancelada)'),
         ('m', 'g', 'p', 'presentarEstadosPosibles()'), ('m', 'gs', 'p', 'tomarSeleccionEstadoSolicitud()'), ('m', 'p', 'g', 'tomarSeleccionEstadoSolicitud()'),
         ('m', 'g', 'g', 'buscarTecnicosDisponibles()'),
         ('loop', 'mientras haya empleados', 'g', 'pue'), ('m', 'g', 'emp', 'soyTecnicoDeSoporte()'), ('m', 'emp', 'pue', 'esTecnicoDeSoporte()'), ('fin',),
         ('loop', 'por cada técnico, mientras haya solicitudes', 'g', 'asg'),
         ('m', 'g', 'ss', 'estaAsignadaATecnico(tecnico)'), ('m', 'ss', 'asg', '*esDeTecnico(tecnico)'),
         ('m', 'g', 'ss', 'estaEnEstadoAsignada()'), ('m', 'ss', 'est', 'esAsignada()'),
         ('nota', 'est', 'State: antes recorría los CambioDeEstado y preguntaba al Estado'), ('fin',),
         ('m', 'g', 'g', 'contarAsignacionesPorTecnico(tecnico)'), ('m', 'g', 'g', 'obtenerDatosDeTecnico()'), ('m', 'g', 'emp', '*mostrarNombreYApellido()'),
         ('m', 'g', 'p', 'presentarTecnicosDisponibles()'),
         ('m', 'gs', 'p', 'tomarSeleccionDeTecnico()'), ('m', 'p', 'g', 'tomarSeleccionDeTecnico()'), ('m', 'g', 'p', 'pedirConfirmacion()'),
         ('m', 'gs', 'p', 'tomarConfirmacionAsignacionDeTecnico()'), ('m', 'p', 'g', 'tomarConfirmacionAsignacionDeTecnico()'),
         ('m', 'g', 'sel', 'asignarATecnico(fechaHoraActual, tecnico)'), ('m', 'sel', 'cre', 'asignarATecnico(this, fechaHora, tecnico)'),
         ('nota', 'cre', 'State: la solicitud delega; la transición la hace su estado actual'),
         ('m', 'cre', 'sel', 'crearAsignacion(tecnico, fechaHora)'), ('m', 'sel', 'nas', 'new(tecnico, fechaHora)'),
         ('m', 'cre', 'cre', 'cambiarEstado(ss, fechaHora, nueva)'), ('m', 'cre', 'nue', 'new()'),
         ('m', 'cre', 'cre', 'buscarCambioEstadoActual(ss)'), ('m', 'cre', 'sel', 'getCambiosDeEstado()'), ('m', 'cre', 'ce', '*esActual()'),
         ('m', 'cre', 'ce', 'setFechaHoraHasta(fechaHora)'), ('m', 'cre', 'nce', 'new(fechaHora, nueva)'),
         ('m', 'cre', 'sel', 'agregarCambioDeEstado(nuevoCE)'), ('m', 'cre', 'sel', 'setEstadoActual(nueva)'),
         ('m', 'g', 'g', 'finCU()')]
    return secuencia(P, M, ancho_col=114, por_hoja=None)


CAMBIOS = [('Saber si una solicitud está pendiente de análisis (paso 3)',
            'ss.estoyPendienteDeAnalisis() → loop sobre :CambioDeEstado con *esActual() → actual.esPendienteDeAnalisis() → :Estado esCreada() / esReabierta()',
            'ss.estoyPendienteDeAnalisis() → estadoActual.esPendienteDeAnalisis(): Creada y Reabierta devuelven verdadero, los demás falso'),
           ('Los estados posibles (paso 8)', 'buscarEstadosPosiblesParaSolicitud(): loop sobre :Estado con esAsignada() y esCancelada()',
            'seleccionada.getEstadosPosibles() → estadoActual.getEstadosPosibles(): el estado sabe a dónde puede ir (Creada: Asignada y Cancelada)'),
           ('Saber si está asignada (paso 10)', 'estaEnEstadoAsignada() → *esActual() → actual.tieneEstadoAsignada() → :Estado esAsignada()',
            'estaEnEstadoAsignada() → estadoActual.esAsignada()'),
           ('Cambiar de estado (paso 14)', 'el gestor busca el Estado Asignada; ss.asignarATecnico() → finalizarCEActual() → finalizarCambioDeEstado() y crearCE() → new() CambioDeEstado',
            'ss.asignarATecnico(fh, t) → estadoActual.asignarATecnico(this, fh, t): Creada crea la asignación, cierra el CambioDeEstado actual, crea nueva:Asignada y el nuevo CambioDeEstado, y le pone a la solicitud su nuevo estado')]

PSEUDO = [
    ('SolicitudDeServicio (el contexto: delega en su estado)', """estoyPendienteDeAnalisis(): boolean
    devolver estadoActual.esPendienteDeAnalisis()
estaEnEstadoAsignada(): boolean
    devolver estadoActual.esAsignada()
getNombreEstado(): String
    devolver estadoActual.getNombre()
getEstadosPosibles(): List<String>
    devolver estadoActual.getEstadosPosibles()
asignarATecnico(fh, t)             estadoActual.asignarATecnico(this, fh, t)
cancelar(fh, comentario)           estadoActual.cancelar(this, fh, comentario)
finalizarResolucion(fh, c)         estadoActual.finalizarResolucion(this, fh, c)
rechazarResolucion(fh, info)       estadoActual.rechazarResolucion(this, fh, info)
finalizarSS(fh)                    estadoActual.finalizarSS(this, fh)
controlarPlazoRespuesta(fh)        estadoActual.controlarPlazoRespuesta(this, fh)
crearAsignacion(t, fh)             asignaciones.agregar(new AsignacionDeTecnico(t, fh))
agregarCambioDeEstado(ce)          cambiosDeEstado.agregar(ce)
setEstadoActual(e)                 estadoActual = e
incrementarRechazos()              cantidadRechazos = cantidadRechazos + 1"""),
    ('Estado (abstracta: el comportamiento por defecto y lo que comparten todos)', """getNombre(): String                 devolver nombre
esPendienteDeAnalisis(): boolean    devolver falso
esAsignada(): boolean               devolver falso
getEstadosPosibles(): List<String>  devolver lista vacía
asignarATecnico(ss, fh, t), cancelar(…), finalizarResolucion(…), rechazarResolucion(…),
finalizarSS(…), controlarPlazoRespuesta(…)
    error «la operación no es válida para una solicitud en estado <nombre>»
buscarCambioEstadoActual(ss): CambioDeEstado
    para cada ce de ss.getCambiosDeEstado(): si ce.esActual() devolver ce
cambiarEstado(ss, fh, nuevo)
    actual = buscarCambioEstadoActual(ss)
    actual.setFechaHoraHasta(fh)
    ss.agregarCambioDeEstado(new CambioDeEstado(fh, nuevo))
    ss.setEstadoActual(nuevo)"""),
    ('Creada', """esPendienteDeAnalisis(): boolean    devolver verdadero
getEstadosPosibles(): List<String>  devolver [«Asignada», «Cancelada»]      (observación 5 del CU)
asignarATecnico(ss, fh, t)
    ss.crearAsignacion(t, fh)
    cambiarEstado(ss, fh, new Asignada())
cancelar(ss, fh, comentario)
    registrar el comentario para el informador (el email lo genera SST)
    cambiarEstado(ss, fh, new Cancelada())"""),
    ('Reabierta', """esPendienteDeAnalisis(): boolean    devolver verdadero
getEstadosPosibles(): List<String>  devolver [«Asignada»]       (RN 7: está obligado a asignar un técnico)
asignarATecnico(ss, fh, t)          igual que en Creada: ss.crearAsignacion(t, fh); cambiarEstado(ss, fh, new Asignada())"""),
    ('Asignada', """esAsignada(): boolean               devolver verdadero
finalizarResolucion(ss, fh, comentario)
    registrar los comentarios del técnico
    cambiarEstado(ss, fh, new PendienteDeConformidad())    (RN 6; SST avisa al informador por email)"""),
    ('PendienteDeConformidad', """rechazarResolucion(ss, fh, info)
    ss.incrementarRechazos()
    si ss.getCantidadRechazos() < 4 entonces cambiarEstado(ss, fh, new Reabierta())
    si no                                    cambiarEstado(ss, fh, new NoResuelta())      (RN 5)
finalizarSS(ss, fh)
    cambiarEstado(ss, fh, new Finalizada())
controlarPlazoRespuesta(ss, fh)
    desde = buscarCambioEstadoActual(ss).getFechaHoraDesde()
    si fh − desde >= 48 horas entonces finalizarSS(ss, fh)     (si no, no pasa nada: la autotransición)"""),
    ('Cancelada, NoResuelta y Finalizada', """No redefinen nada: son estados finales y cualquier operación da el error de Estado."""),
    ('CambioDeEstado', """new(fh, e)                fechaHoraDesde = fh; estado = e; fechaHoraHasta = nulo
esActual(): boolean       devolver fechaHoraHasta es nulo
getFechaHoraDesde()       devolver fechaHoraDesde
setFechaHoraHasta(fh)     fechaHoraHasta = fh"""),
]


def doc():
    h = (f'<div class="cab"><small>Diseño de Sistemas de Información · Final</small><h1>Final 04/08/2026 · Gestión de solicitudes de servicio (patrón State): resolución</h1>'
         f'<p>Una resolución propia con el patrón State: diseño, secuencia y especificación</p></div>')
    h += """<div class="enun"><b class="t">Cómo fue</b>
    <p>Un solo ejercicio práctico de <b>100 puntos</b>, con un mínimo en cada consigna: el práctico del 3º parcial (patrones de diseño). «Se pide al estudiante que lea y analice atentamente la situación planteada y en base a ello: <b>rediseñe la realización de caso de uso de análisis presentada aplicando el patrón de diseño adecuado</b>, para resolver la siguiente problemática de diseño: diseñar un mecanismo que permita <b>modificar el comportamiento variable de la clase <i>SolicitudDeServicio</i>, de acuerdo con la situación en la que se encuentra</b>. Modelar la dinámica del escenario del caso de uso descripto.» El enunciado no nombra el patrón: «comportamiento que cambia según la situación (el estado) en la que está» es <b>State</b>.</p>
    <table><tr><th>Consigna</th><th>Puntaje / mínimo</th></tr>
    <tr><td style="text-align:left">A. Vista de diseño de la <b>estructura completa</b> utilizando un diagrama de clases que incluya la especificación de la signatura de los métodos utilizados y la especificación completa de los atributos, que muestre el rediseño resultante de la aplicación del patrón que resuelve el problema de diseño.</td><td>35 / 17</td></tr>
    <tr><td style="text-align:left">B. Vista dinámica utilizando un diagrama de secuencia, que modele el comportamiento resultante del rediseño del escenario de la realización de caso de uso de análisis, <b>incluyendo todos los cambios necesarios</b>, como consecuencia de la aplicación del patrón elegido.</td><td>45 / 22</td></tr>
    <tr><td style="text-align:left">C. Especificación del comportamiento: describir y explicar la utilidad del patrón, su estructura aplicada al caso en concreto, los principios de diseño involucrados y la implementación de cada uno de los métodos definidos en la estructura, con una descripción textual o pseudocódigo.</td><td>20 / 10</td></tr></table>
    <p>El enunciado completo (glosario, reglas de negocio, el caso de uso 05, la máquina de estados y la realización de análisis que da la cátedra) está en la otra hoja, como se entrega en el examen y anotado a mano.</p></div>"""
    h += """<h3>Lo que da la cátedra · La realización de análisis del escenario</h3>
    <p>El examen trae la vista estática y la dinámica de análisis del escenario (están en el enunciado). Sus clases son las mismas de la vista de diseño de abajo, con estas diferencias: <b>Estado</b> es una entidad con <i>nombre</i>, <i>descripcion</i> y los métodos <i>esAsignada()</i>, <i>esCancelada()</i>, <i>esCreada()</i> y <i>esReabierta()</i>; <b>CambioDeEstado</b> (<i>fechaHoraDesde</i>, <i>fechaHoraHasta</i>) conoce a su Estado y tiene <i>esActual()</i>, <i>esPendienteDeAnalisis()</i>, <i>finalizarCambioDeEstado()</i>, <i>getFechaHoraDesde()</i>, <i>new()</i> y <i>tieneEstadoAsignada()</i>; y <b>SolicitudDeServicio</b> no conoce un estado actual: lo busca entre sus cambios de estado (<i>estoyPendienteDeAnalisis()</i>, <i>estaEnEstadoAsignada()</i>, <i>finalizarCEActual()</i>, <i>crearCE()</i>). La pantalla es <i>PantallaAnalizarSolicitud</i> y el control, <i>GestorAnalizarSolicitud</i>, con los mismos nombres de métodos que se usan abajo. En la secuencia, lo que depende del estado es lo que cambia con el patrón:</p>"""
    h += ('<table class="rn"><tr><th>Dónde</th><th>Análisis (lo que da la cátedra)</th><th>Rediseño con State</th></tr>' +
          ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in CAMBIOS) + '</table>')
    h += """<h2>Resolución</h2>
    <div class="porque"><b>Por qué State.</b> El comportamiento de la solicitud cambia según su estado: estando Creada se puede asignar o cancelar; Reabierta, solo asignar; Asignada, finalizar la resolución; PendienteDeConformidad, rechazar, finalizar o controlar el plazo; las finales ya no hacen nada. Sin el patrón, cada método de SolicitudDeServicio tendría un <i>si el estado es… / si no si…</i> (o, como en el análisis, preguntaría al Estado <i>esCreada()</i>, <i>esReabierta()</i>…). Con State, cada estado es una clase que sabe qué hacer, y la solicitud solo delega en su <b>estadoActual</b>.</div>
    <h3>A · Estructura (vista de diseño, completa)</h3>
    <ul><li><b>Contexto:</b> <i>SolicitudDeServicio</i>, con el atributo <i>estadoActual: Estado</i> (asociación navegable) y los métodos que dependen del estado, que delegan.</li>
    <li><b>Estado abstracto:</b> <i>Estado</i>, con una operación por cada cosa que depende del estado (las transiciones de la máquina y las preguntas <i>esPendienteDeAnalisis()</i>, <i>esAsignada()</i>, <i>getEstadosPosibles()</i>) y dos métodos que comparten todos: <i>buscarCambioEstadoActual()</i> y <i>cambiarEstado()</i>.</li>
    <li><b>Estados concretos:</b> uno por estado de la máquina: Creada, Reabierta, Asignada, PendienteDeConformidad, Cancelada, NoResuelta y Finalizada. Cada uno redefine solo lo que le corresponde.</li>
    <li>El <b>historial</b> se mantiene (lo pide «Seguimiento»): <i>CambioDeEstado</i> ahora conoce al objeto estado; ya no pregunta por el estado (sacamos <i>esPendienteDeAnalisis()</i> y <i>tieneEstadoAsignada()</i>).</li></ul>"""
    h += P1.hoja_larga('A · Vista de diseño de la estructura con el patrón State', clases_state(),
                       '<p>«abstract» y nombre en cursiva = clase abstracta. Los triángulos vacíos son herencia: los siete estados concretos heredan de Estado. La asociación de Empleado consigo mismo (los empleados a cargo) no se usa en el escenario.</p>', ancho=330)
    h += P1.hoja_larga('B · Diagrama de secuencia del escenario, con el rediseño', secuencia_state()[0],
                       '<p>Las notas amarillas marcan lo que cambió respecto del análisis. Lo demás es la secuencia de la cátedra.</p>', ancho=480)
    h += """<h3>C · Especificación del comportamiento</h3>
    <p><b>Utilidad del patrón.</b> State permite que un objeto cambie su comportamiento cuando cambia su estado interno, como si cambiara de clase. Saca los condicionales por estado de la clase contexto y pone el comportamiento de cada estado en su propia clase: agregar un estado nuevo (por ejemplo, <i>EnEspera</i>) es agregar una subclase, sin tocar SolicitudDeServicio.</p>
    <p><b>Estructura aplicada.</b> Contexto: <i>SolicitudDeServicio</i> (conoce su <i>estadoActual</i> y delega). Estado: <i>Estado</i> (clase abstracta con el comportamiento por defecto: las preguntas devuelven falso y las transiciones no permitidas dan error). Estados concretos: <i>Creada</i>, <i>Reabierta</i>, <i>Asignada</i>, <i>PendienteDeConformidad</i>, <i>Cancelada</i>, <i>NoResuelta</i> y <i>Finalizada</i>. Cada estado concreto crea el estado siguiente (Creador) y registra el cambio en el historial.</p>
    <p><b>Principios de diseño involucrados.</b> <b>Abierto/cerrado</b> (se agregan estados sin modificar el contexto); <b>responsabilidad única</b> y <b>alta cohesión</b> (cada clase de estado tiene solo el comportamiento de ese estado); <b>Polimorfismo</b> y <b>Variaciones protegidas</b> de GRASP (el comportamiento que varía queda detrás de la interfaz de Estado); <b>bajo acoplamiento</b> y «programar para una interfaz, no para una implementación» (la solicitud conoce a Estado, no a los estados concretos); <b>Experto</b> (cada estado es el experto en qué puede hacer); se elimina el <i>switch</i> por estado.</p>
    <p><b>Implementación de cada método</b> (pseudocódigo):</p>"""
    h += ''.join(f'<p><b>{t}</b></p><pre class="pseudo">{escape(c)}</pre>' for t, c in PSEUDO)
    css = A.CSS + P1.CSS_EXTRA + """
    pre.pseudo { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6pt; padding: 6pt 9pt; white-space: pre-wrap; break-inside: avoid; }
    .rn td:nth-child(2), .rn td:nth-child(3) { font-size: 8.2pt; }
    """
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


if __name__ == '__main__':
    n = html_a_pdf(doc(), DEST, 'Diseño de Sistemas de Información · Final 04/08/2026 (solicitudes de servicio, State) · Resolución',
                   'DSI · Final 04/08/2026 (State) · Resolución')
    print(os.path.relpath(DEST, RAIZ), n, 'págs.')
