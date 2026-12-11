"""DSI · 1º parcial: tres parciales reales más, transcriptos y resueltos.

- 18/05/2024 · Draft de la NBA (tema 1): máquina de Jugador y la realización de «Generar rondas de draft».
- 2023 · PlateUp, kits de comida: máquina de KitDeComida y la realización de «Pausar plan alimentario».
- 2020 · BVG, subtes de Berlín: máquina de Ticket y la realización de «Renovar ticket».

Las fotos tienen nombre, legajo y nota del alumno (y su resolución a mano): no se publican; van los enunciados
transcriptos y una resolución propia con las convenciones de la cátedra.
"""
from dsi_diagramas import secuencia, maquina, clases
from dsi1_parciales import tabla_rn, tabla_cu, hoja_diagrama


def cabecera(titulo, sub, consigna, nota=''):
    lis = ''.join(f'<li>{c} <span class="chip">{p} pts</span></li>' for c, p in consigna)
    return (f'<div class="cab"><small>Diseño de Sistemas de Información · 1º parcial</small><h1>{titulo}</h1><p>{sub}</p></div>'
            f'<div class="enun"><b class="t">Consigna</b><ol>{lis}</ol>{nota}</div>')


def secuencias(titulo, svgs):
    return ''.join(hoja_diagrama(titulo + (' (sigue)' if i else ''), s) for i, s in enumerate(svgs))


# ═════════════════════════ 18/05/2024 · Draft de la NBA (tema 1) ═════════════════════════
def maquina_jugador():
    E = {'NoAprobado': (90, 130), 'PendienteDeAprobacion': (330, 130), 'PendienteDeDraft': (640, 130), 'IncluidoEnDraft': (950, 130),
         'Libre': (1210, 130), 'FueraDelDraft': (330, 340), 'Retirado': (640, 340), 'Ofertado': (950, 340), 'Activo': (950, 510)}
    T = [('PendienteDeAprobacion', 'NoAprobado', 'Evaluar postulación\n[no aprobado]\n/desaprobar()', (210, 82), None),
         ('PendienteDeAprobacion', 'PendienteDeDraft', 'Evaluar postulación\nde jugador [aprobado]\n/aprobar()', (485, 82), None),
         ('PendienteDeDraft', 'IncluidoEnDraft', 'Iniciar draft\n/incluirEnDraft()', (795, 98), None),
         ('IncluidoEnDraft', 'Libre', 'Finalizar draft\n[no fue elegido en\nninguna ronda] /liberar()', (1080, 82), None),
         ('PendienteDeAprobacion', 'FueraDelDraft', 'Generar rondas de draft\n[no fue evaluado]\n/quedarFueraDelDraft()', (230, 236), None),
         ('PendienteDeAprobacion', 'Retirado', 'Retirar jugador del draft\n[el draft no empezó]\n/retirar()', (470, 268), None),
         ('PendienteDeDraft', 'Retirado', 'Retirar jugador\ndel draft\n/retirar()', (708, 236), None),
         ('IncluidoEnDraft', 'Ofertado', 'Registrar pick\n/ofertar()', (868, 236), ('dx', -28)),
         ('Ofertado', 'IncluidoEnDraft', 'Controlar tiempo de oferta\n[venció sin acuerdo]\n/disponibilizar()', (1080, 196), ('dx', 0)),
         ('Ofertado', 'IncluidoEnDraft', 'Registrar decisión del jugador\n[no acepta la oferta]\n/rechazarOferta()', (1080, 268), ('dx', 28)),
         ('Ofertado', 'Activo', 'Registrar decisión del jugador\n[acepta la oferta] /activar()', (1090, 428), None),
         ('NoAprobado', 'F0', '', (0, 0), None), ('FueraDelDraft', 'F1', '', (0, 0), None), ('Retirado', 'F2', '', (0, 0), None),
         ('Activo', 'F3', '', (0, 0), None), ('Libre', 'F4', '', (0, 0), None)]
    return maquina(E, T, 1300, 570, iniciales=[(330, 30, 'PendienteDeAprobacion', 'Postular jugador al draft /new()', (470, 40))],
                   finales=[(90, 240), (330, 440), (640, 440), (1110, 510), (1210, 240)])


def clases_nba():
    C = {
        'PantallaGenerarRondas': dict(x=8, y=8, w=175, est='boundary', met=['opcionGenerarRondas()', 'habilitarVentana()', 'solicitarHorasEstimadas()', 'tomarHorasEstimadas()', 'mostrarRondas()', 'solicitarConfirmacion()', 'tomarConfirmacion()']),
        'GestorGenerarRondas': dict(x=240, y=8, w=210, est='control', at=['fechaActual', 'draftActual', 'horaRonda1', 'horaRonda2', 'posiciones', 'ordenPrimeraRonda', 'ordenSegundaRonda', 'estadoFueraDelDraft'],
                                    met=['opcionGenerarRondas()', 'buscarDraftActual()', 'getFechaActual()', 'tomarHorasEstimadas()', 'validarHoras()', 'buscarTablaRendimiento()', 'generarRondas()', 'sortearLoteria()', 'ordenarPrimeraRonda()', 'ordenarSegundaRonda()', 'tomarConfirmacion()', 'crearRondas()', 'buscarEstadoFueraDelDraft()', 'actualizarJugadoresNoEvaluados()', 'finCU()']),
        'Draft': dict(x=480, y=150, w=200, at=['anio', 'fechaInicio', 'cantidadMaximaJugadores'], met=['esDelAnio()', 'crearRonda()', 'excluirNoEvaluados()']),
        'Ronda': dict(x=740, y=150, w=150, at=['numero', 'horaEstimada'], met=['new()']),
        'Pick': dict(x=740, y=300, w=130, at=['numero'], met=['new()']),
        'TablaRendimiento': dict(x=480, y=8, w=170, at=['temporada'], met=['esDeTemporada()', 'buscarPosiciones()']),
        'PosicionEquipo': dict(x=720, y=8, w=170, at=['posicion', 'victorias', 'derrotas'], met=['getPosicion()', 'getEquipo()']),
        'Equipo': dict(x=960, y=170, w=170, at=['nombre', 'ciudad'], met=['getNombre()']),
        'Jugador': dict(x=480, y=300, w=205, at=['nombre', 'apellido', 'mail', 'fechaNacimiento', 'paisOrigen', 'partidosJugados', 'posicionDeJuego', 'altura'],
                        met=['new()', 'esPendienteDeAprobacion()', 'aprobar()', 'desaprobar()', 'retirar()', 'quedarFueraDelDraft()', 'incluirEnDraft()', 'ofertar()', 'rechazarOferta()', 'disponibilizar()', 'activar()', 'liberar()', 'setEstado()']),
        'Estado': dict(x=245, y=340, w=170, at=['ambito', 'nombre'], met=['esAmbitoJugador()', 'esFueraDelDraft()', 'esPendienteDeAprobacion()']),
    }
    A = [('PantallaGenerarRondas', 'GestorGenerarRondas', 'gestor 1', 'nav'),
         ('GestorGenerarRondas', 'Draft', '', 'dep'), ('GestorGenerarRondas', 'TablaRendimiento', '', 'dep'), ('GestorGenerarRondas', 'Estado', '', 'dep'),
         ('Draft', 'Ronda', 'ronda 2', 'comp'), ('Ronda', 'Pick', 'pick 30', 'comp'), ('Pick', 'Equipo', 'equipo 1', 'nav'),
         ('TablaRendimiento', 'PosicionEquipo', 'posicion 30', 'comp'), ('PosicionEquipo', 'Equipo', 'equipo 1', 'nav'),
         ('Draft', 'Jugador', 'postulante 0..*', 'nav'), ('Jugador', 'Estado', 'estado 1', 'nav'), ('Pick', 'Jugador', 'elegido 0..1', 'nav')]
    return clases(C, A, 1140, 600)


def secuencia_nba():
    P = [('ad', 'AD', 'actor'), ('pan', ':PantallaGenerarRondas', 'boundary'), ('ges', ':GestorGenerarRondas', 'control'),
         ('dr', ':Draft', 'entity'), ('act', 'actual:Draft', 'entity'), ('tab', ':TablaRendimiento', 'entity'), ('pos', ':PosicionEquipo', 'entity'),
         ('eq', ':Equipo', 'entity'), ('nr', 'nueva:Ronda', 'entity'), ('np', 'nuevo:Pick', 'entity'), ('est', ':Estado', 'entity'), ('jug', ':Jugador', 'entity')]
    M = [('m', 'ad', 'pan', 'opcionGenerarRondas()'), ('m', 'pan', 'pan', 'habilitarVentana()'), ('m', 'pan', 'ges', 'opcionGenerarRondas()'),
         ('m', 'ges', 'ges', 'buscarDraftActual()'), ('m', 'ges', 'ges', 'getFechaActual()'),
         ('loop', 'hasta encontrar el draft del año actual', 'ges', 'dr'), ('m', 'ges', 'dr', 'esDelAnio(anio)'), ('fin',),
         ('m', 'ges', 'pan', 'solicitarHorasEstimadas()'), ('m', 'ad', 'pan', 'tomarHorasEstimadas()'), ('m', 'pan', 'ges', 'tomarHorasEstimadas()'),
         ('m', 'ges', 'ges', 'validarHoras()'),
         ('m', 'ges', 'ges', 'buscarTablaRendimiento()'),
         ('loop', 'hasta encontrar la de la temporada anterior', 'ges', 'tab'), ('m', 'ges', 'tab', 'esDeTemporada(anio - 1)'), ('fin',),
         ('m', 'ges', 'tab', 'buscarPosiciones()'),
         ('loop', 'por cada posición de la tabla', 'tab', 'eq'), ('m', 'tab', 'pos', 'getPosicion()'), ('m', 'tab', 'pos', 'getEquipo()'), ('m', 'pos', 'eq', 'getNombre()'), ('fin',),
         ('m', 'ges', 'ges', 'generarRondas()'), ('m', 'ges', 'ges', 'sortearLoteria()'), ('m', 'ges', 'ges', 'ordenarPrimeraRonda()'), ('m', 'ges', 'ges', 'ordenarSegundaRonda()'),
         ('m', 'ges', 'pan', 'mostrarRondas()'), ('m', 'ges', 'pan', 'solicitarConfirmacion()'),
         ('m', 'ad', 'pan', 'tomarConfirmacion()'), ('m', 'pan', 'ges', 'tomarConfirmacion()'),
         ('m', 'ges', 'ges', 'crearRondas()'),
         ('loop', 'por cada ronda (1 y 2)', 'ges', 'np'), ('m', 'ges', 'act', 'crearRonda(numero, hora, orden)'), ('m', 'act', 'nr', 'new(numero, hora)'),
         ('loop', 'por cada uno de los 30 picks', 'nr', 'np'), ('m', 'nr', 'np', 'new(numero, equipo)'), ('fin',), ('fin',),
         ('m', 'ges', 'ges', 'buscarEstadoFueraDelDraft()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoJugador()'), ('m', 'ges', 'est', 'esFueraDelDraft()'), ('fin',),
         ('m', 'ges', 'ges', 'actualizarJugadoresNoEvaluados()'), ('m', 'ges', 'act', 'excluirNoEvaluados(fueraDelDraft)'),
         ('loop', 'por cada jugador postulado', 'act', 'jug'), ('m', 'act', 'jug', 'esPendienteDeAprobacion()'), ('m', 'jug', 'est', 'esPendienteDeAprobacion()'),
         ('opt', 'está pendiente de aprobación', 'act', 'jug'), ('m', 'act', 'jug', 'quedarFueraDelDraft(fueraDelDraft)'), ('m', 'jug', 'jug', 'setEstado(fueraDelDraft)'), ('fin',), ('fin',),
         ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=98, por_hoja=560)


def doc_2024():
    glos = [('Pick', 'selección de un jugador por parte de un equipo durante el draft. Cada selección se conoce como un «pick»; por ejemplo, la primera selección se denomina «primer pick».'),
            ('Draft', 'proceso mediante el cual los 30 equipos seleccionan a nuevos jugadores para incorporarlos a sus filas. Es fundamental para la construcción de los equipos, ya que determina el orden en que pueden seleccionar a los jugadores disponibles.'),
            ('Play off', 'serie de juegos de eliminación directa al final de la temporada regular, entre los equipos que tuvieron un rendimiento destacado y clasificaron. Culminan en las Finales de la NBA.')]
    rn = [('Tabla de posiciones', 'La tabla de posiciones de la NBA refleja el rendimiento de los equipos durante la temporada regular. Cada equipo tiene una posición basada en el número de victorias y derrotas acumuladas de la temporada anterior.'),
          ('Definición de rondas', 'El draft consta de dos rondas, cada una con un número específico de selecciones: la primera tiene 30 picks y la segunda otros 30, en total 60 selecciones de jugadores, 2 picks para cada equipo.'),
          ('Generación del orden de la primera ronda', 'De los 30 equipos que participaron, 16 tendrán un orden inverso a su rendimiento en la temporada anterior: el equipo con la posición 1 en la tabla tiene el pick 30, el de la posición 2 el pick 29, y así sucesivamente. Solo los últimos 14 equipos de la tabla son elegibles para una lotería que determina el orden de las primeras 14 posiciones del draft.'),
          ('Generación de la lotería', 'Los 14 equipos que no clasificaron a los playoffs forman parte de la lotería. El peor clasificado de la temporada anterior tiene un 25 % de posibilidades de obtener el pick 1, mientras que el equipo nº 14 solo tiene un 0,5 %.'),
          ('Generación del orden de la segunda ronda', 'Sigue el orden inverso de posiciones en la tabla, sin sorteo ni lotería, eligiendo primero el peor equipo de la temporada anterior: el último tiene el pick 31 y el primero, el pick 60.'),
          ('Tiempo límite de pick', 'En la primera ronda cada equipo tiene cinco minutos para hacer su selección; en la segunda, cuatro.'),
          ('Fecha límite de inscripción', 'Los jugadores pueden postularse en cualquier momento mientras no se cumpla la fecha límite aclarada para el cierre de la lista.'),
          ('Ingreso de un jugador a la lista del draft', 'La lista de elegibles se compone de los jugadores identificados, recomendados o <b>postulados</b> antes de la fecha límite. Una vez postulado, el jugador queda <b>pendiente de aprobación</b> hasta que se lo evalúa. En la evaluación puede ser <b>aprobado</b>, y pasa a estar <b>pendiente de que se dé inicio al draft</b>, o <b>no aprobado</b>, y no se lo incluye en la lista.'),
          ('Jugadores fuera del draft', 'El jugador puede <b>retirarse</b> del draft siempre que este no haya empezado.'),
          ('Generación de las rondas', 'Una vez que se completa la lista de jugadores necesarios (120 como máximo) no se evalúan más jugadores. Los que no fueron evaluados hasta la generación de las rondas pasan a estar <b>fuera del draft</b>.'),
          ('Comienzo del draft', 'Al iniciar el draft, todos los jugadores que no se retiraron pasan a estar <b>incluidos en el draft</b> y ya no pueden retirarse: los que estaban <b>pendientes de draft</b> pasan a estar oficialmente incluidos.'),
          ('Tiempo de evaluación de la oferta al jugador', 'Cuando a un equipo le toca su pick, elige a un jugador y le hace una <b>oferta</b>. 1. En la primera ronda el equipo tiene 5 minutos para llegar a un acuerdo; si no, el jugador vuelve a estar <b>disponible</b> en el draft para el siguiente pick. 2. En la segunda ronda tiene 4 minutos, con la misma consecuencia.'),
          ('Decisión del jugador ante la oferta', 'Si acepta, queda con el equipo y pasa a ser un jugador <b>activo</b> en la NBA. Si no acepta (espera una propuesta mejor o no le interesa el equipo), regresa a estar <b>en draft</b>.'),
          ('Jugador no elegido en el draft', 'Si no fue seleccionado y terminaron las dos rondas, queda <b>libre</b> y no puede volver a participar en drafts de años posteriores.'),
          ('Resguardo de datos de jugadores', 'Se guarda nombre, apellido, mail, fecha de nacimiento, equipo, país de origen, cantidad de partidos jugados en una liga, posición en la que juega (base, escolta, alero, pivot) y altura.'),
          ('Porcentaje de victorias y derrotas', 'Indicador de cuántos partidos ganó un equipo en comparación con los que perdió en la temporada regular. Afecta el orden de los picks: un equipo con alto porcentaje de victorias tendrá un número de pick mayor, es decir, elegirá más tarde.'),
          ('Estadísticas individuales de jugadores', 'Anualmente se analizan las estadísticas de los jugadores clave del equipo (puntos, asistencias, rebotes, pelotas recuperadas) para entender su contribución al rendimiento del equipo.')]
    cu = tabla_cu(['<b>Caso de uso:</b> Generar rondas de draft · <b>Flujo:</b> generación de las dos rondas sin empate, basándose en las posiciones de la tabla de rendimientos de equipos de la temporada anterior',
                   'Prioridad: Alta · Complejidad: Media · Actor principal: Administrador de Draft (AD) · Actor secundario: no aplica · Tipo: Concreto',
                   '<b>Objetivo:</b> generar las rondas del draft de la NBA, estableciendo el orden de selección de los equipos y permitiendo la visualización de la información correspondiente.'],
                  ['<b>AD:</b> selecciona la opción «Generar rondas de draft».',
                   '<b>Sistema:</b> busca el draft del año actual generado, y existe. Solicita ingresar las horas estimadas para la ronda 1 y 2.',
                   '<b>AD:</b> ingresa la hora estimada para la ronda 1 y para la ronda 2.',
                   '<b>Sistema:</b> busca la tabla de rendimiento de la temporada anterior para obtener la posición de cada equipo y su nombre.',
                   '<b>Sistema:</b> genera las rondas (leer observaciones 1 y 2): para la <b>primera ronda</b>, la ubicación de los picks de las primeras posiciones según una <b>lotería</b> que se ejecuta en ese momento, y la de las siguientes ubicaciones según la tabla de rendimiento; para la <b>segunda ronda</b>, la ubicación de los picks según la tabla de rendimiento.',
                   '<b>Sistema:</b> muestra cada una de las rondas generadas y solicita que se confirme su creación.',
                   '<b>AD:</b> confirma la creación de las rondas.',
                   '<b>Sistema:</b> crea las dos rondas con los resultados de los picks para cada equipo participante. Todos los jugadores que no fueron evaluados hasta el momento de la generación de las rondas pasan a estar fuera del draft: a cada jugador pendiente de aprobación le asigna el estado «Fuera del Draft». Fin del caso de uso.'],
                  ['No existe un draft generado para el año actual.', 'El AD cancela la operación.', 'El AD ingresa alguna hora inválida.', 'El AD no confirma la generación de rondas.',
                   'En la generación de las rondas surge al menos un empate y se realiza un sorteo adicional.'],
                  ['En la primera ronda, a los primeros 16 equipos se les asignan los picks en forma inversa a su posición (posición 1 → pick 30, posición 2 → pick 29…). Los últimos 14 equipos de la tabla entran en una lotería para ubicarse del pick 1 al 14.',
                   'La segunda ronda sigue el orden inverso de la tabla de rendimiento del año anterior, sin lotería: define del pick 31 al 60.'])
    h = cabecera('Parcial del 18/05/2024 · Draft de la NBA (tema 1), resuelto', 'El enunciado completo y una resolución propia de los tres puntos',
                 [('Construya la <b>máquina de estados</b> de la clase <i>Jugador</i>, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control.', 20),
                  ('Modele la <b>realización de caso de uso de análisis</b> del escenario: a) la <b>vista de estructura de análisis</b> con las clases necesarias para el escenario y para la máquina del punto 1.', 25),
                  ('b) La <b>vista dinámica</b> del escenario con un <b>diagrama de secuencia</b>, aplicando los patrones GRASP de análisis.', 25)],
                 '<p class="tip">Junto con esto se tomó la parte teórica (30 pts).</p>')
    h += f"""<h2>Enunciado</h2><h3>Glosario</h3><ul class="glos">{''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in glos)}</ul>
    <h3>Dominio: Draft NBA</h3>
    <p>La NBA (National Basketball Association) es la liga de básquet profesional más prestigiosa del mundo. Cada año se realiza el <b>Draft</b>, en el que los 30 equipos eligen nuevos jugadores. Se pidió diseñar un software que dé soporte a este evento, que tiene dos etapas para garantizar equidad y emoción en la elección de talento.</p>
    <p><b>Definición de rondas.</b> Dos rondas de 30 picks cada una: 60 selecciones en total, 2 por equipo.</p>
    <p><b>Orden de selección en la primera ronda.</b> Se rige por un sistema equitativo que incorpora una lotería para asignar oportunidades según el rendimiento general: los equipos que no participaron de los playoffs (los 14 peores de la tabla) tienen más probabilidades de elegir antes, pero no está garantizado. El rendimiento se mide con el <b>porcentaje de victorias y derrotas</b> y las <b>estadísticas individuales de los jugadores</b>, que se calculan a medida que terminan los partidos. Al generar el draft ya se tiene la tabla con la posición de cada equipo.</p>
    <p><b>Ronda 1.</b> Los 16 equipos no seleccionados en la lotería siguen el orden inverso de su rendimiento; solo los últimos 14 de la tabla son elegibles para la lotería. Tener el «pick 1» significa elegir primero en la primera ronda. <b>Ronda 2.</b> Orden inverso de la tabla, sin lotería: el último tiene el pick 31 y el primero, el 60. El enunciado trae dos tablas de ejemplo con los 30 equipos (posición, equipo, victorias, derrotas y el pick que les toca en cada ronda). En la página de la NBA se puede ver el orden de cada ronda y los jugadores elegidos en cada pick.</p>
    <p><b>Selección de jugadores.</b> En su pick, un equipo puede hacerle una oferta a un jugador, que puede aceptarla o rechazarla; por eso hay que guardar los datos relevantes de los jugadores.</p>
    <p><b>Objetivo del producto:</b> gestionar el proceso de Draft de la NBA, incluyendo la gestión de rondas, equipos y jugadores participantes, y generar información resultante de los drafts de cada año. <b>Alcances:</b> administración de jugadores; administración de equipos; administración de usuarios, perfiles y permisos; gestión de rondas y resultado de los picks; estadísticas e informes de rendimiento de jugadores y equipos. <b>No contempla:</b> gestión de ofertas.</p>
    <h3>Reglas de negocio</h3>{tabla_rn(rn)}
    <h3>Descripción del caso de uso</h3>{cu}
    <h2>Resolución</h2><h3>Antes de dibujar</h3><ul>
    <li>Los estados de <b>Jugador</b> están en las reglas «Ingreso a la lista», «Jugadores fuera del draft», «Generación de las rondas», «Comienzo del draft», «Tiempo de evaluación de la oferta», «Decisión del jugador» y «Jugador no elegido» (en el enunciado aparecen resaltados): pendiente de aprobación, no aprobado, pendiente de draft, retirado, fuera del draft, incluido en el draft, ofertado, activo y libre.</li>
    <li>«Disponible» y «en draft» describen la misma situación: el jugador sigue en el draft y otro equipo lo puede elegir. Por eso las dos vueltas desde Ofertado van a <b>IncluidoEnDraft</b>. También es válido modelar un estado Disponible aparte, siempre que se explique.</li>
    <li>El enunciado solo da el caso de uso «Generar rondas de draft»; los demás casos de uso de la máquina se nombran por lo que hacen, sin número.</li>
    <li>No se pide historial de estados del jugador: alcanza con su <b>Estado</b> actual (sin CambioEstado).</li>
    <li>En el escenario, la única transición de Jugador es <b>Generar rondas de draft [no fue evaluado] /quedarFueraDelDraft()</b>: es el mismo mensaje que recibe cada jugador pendiente en la secuencia.</li></ul>
    <div class="porque"><b>GRASP aplicados.</b> <b>Controlador:</b> GestorGenerarRondas. <b>Creador:</b> el Draft crea sus Rondas (las contiene) y cada Ronda crea sus Picks. <b>Experto:</b> la tabla de rendimiento conoce sus posiciones y cada posición su equipo; el Draft conoce a sus postulantes, así que es él quien deja fuera a los que siguen pendientes. <b>Bajo acoplamiento:</b> el gestor no recorre las rondas, los picks ni los jugadores; se lo pide al Draft.</div>
    {hoja_diagrama('1 · Máquina de estados de la clase Jugador', maquina_jugador(), '<p>Cada transición: caso de uso que la dispara, [condición] y /método(). Los estados finales son los que ya no cambian en este draft.</p>')}
    {hoja_diagrama('2a · Vista de estructura de análisis', clases_nba(), '<p>Solo las clases del escenario y de la máquina. Los métodos de Jugador son los de la máquina; los demás, los mensajes que se reciben en la secuencia.</p>')}"""
    h += secuencias('2b · Diagrama de secuencia: Generar rondas de draft', secuencia_nba())
    return h


# ═════════════════════════ 2023 · PlateUp, kits de comida ═════════════════════════
def maquina_kit():
    E = {'PrePreparado': (200, 130), 'Preparado': (480, 130), 'Despachado': (760, 130), 'EnDistribucion': (1040, 130),
         'Cancelado': (340, 340), 'NoEntregado': (1040, 340), 'Entregado': (760, 340), 'Donado': (1040, 510)}
    T = [('PrePreparado', 'Preparado', 'Registrar preparación\nde kit /preparar()', (340, 96), None),
         ('Preparado', 'Despachado', 'Registrar despacho\na logística /despachar()', (620, 96), None),
         ('Despachado', 'EnDistribucion', 'Registrar salida\nde camiones /distribuir()', (900, 96), None),
         ('EnDistribucion', 'Entregado', 'Registrar entrega de kit\n[lo recibe el cliente]\n/entregar()', (850, 220), None),
         ('EnDistribucion', 'NoEntregado', 'Registrar entrega de kit\n[1ª visita: no lo recibe]\n/registrarNoEntrega()', (1160, 236), None),
         ('NoEntregado', 'Entregado', 'Registrar entrega de kit\n[2ª visita: lo recibe] /entregar()', (900, 372), None),
         ('NoEntregado', 'Donado', 'Registrar entrega de kit\n[2ª visita: no lo recibe]\n/donar()', (1160, 428), None),
         ('PrePreparado', 'Cancelado', 'Pausar plan alimentario o\nCancelar plan alimentario\n[no está por entregarse]\n/cancelar()', (170, 250), None),
         ('Preparado', 'Cancelado', 'Pausar plan alimentario o\nCancelar plan alimentario\n[no llegó al despacho]\n/cancelar()', (520, 250), None),
         ('Cancelado', 'F0', '', (0, 0), None), ('Entregado', 'F1', '', (0, 0), None), ('Donado', 'F2', '', (0, 0), None)]
    return maquina(E, T, 1260, 570, iniciales=[(40, 130, 'PrePreparado', 'Registrar cobro de plan\nalimentario o Registrar\nentrega de kit /new()', (90, 70))],
                   finales=[(340, 450), (760, 450), (1180, 510)])


def clases_kit():
    C = {
        'PantallaPausarPlan': dict(x=8, y=8, w=180, est='boundary', met=['opcionPausarPlan()', 'habilitarVentana()', 'mostrarPlanesActivos()', 'solicitarSeleccionPlanes()', 'tomarSeleccionPlanes()', 'solicitarCantidadSemanas()', 'tomarCantidadSemanas()', 'solicitarConfirmacion()', 'tomarConfirmacion()', 'mostrarKitsCancelados()']),
        'GestorPausarPlan': dict(x=240, y=8, w=210, est='control', at=['clienteLogueado', 'planesActivos', 'planesSeleccionados', 'cantidadSemanas', 'fechaHoraActual', 'estadoPausado', 'estadoCancelado', 'kitsCancelados'],
                                 met=['opcionPausarPlan()', 'buscarClienteLogueado()', 'buscarPlanesActivos()', 'tomarSeleccionPlanes()', 'tomarCantidadSemanas()', 'validarCantidadSemanas()', 'getFechaHoraActual()', 'tomarConfirmacion()', 'buscarEstadoPausado()', 'buscarEstadoCancelado()', 'pausarPlanes()', 'finCU()']),
        'Sesion': dict(x=490, y=8, w=130, at=['fechaHoraInicio', 'fechaHoraFin'], met=['getCliente()']),
        'Cliente': dict(x=690, y=8, w=170, at=['nombre', 'apellido', 'dni', 'direccionEnvio', 'mail', 'celular'], met=['buscarPlanesActivos()']),
        'Suscripcion': dict(x=960, y=8, w=160, at=['fechaAlta'], met=['buscarPlanesActivos()']),
        'PlanAlimentario': dict(x=690, y=200, w=200, at=['codigo', 'nombre', 'fechaCreacion', 'fechaCierre', 'cantidadPersonas', 'recetasPorSemana', 'fechaFinPausa'],
                                met=['esActivo()', 'getNombre()', 'getFechaCreacion()', 'getFechaCierre()', 'pausar()', 'setEstado()', 'cancelarKitsCancelables()']),
        'KitDeComida': dict(x=950, y=200, w=190, at=['numero', 'fechaCreacion'], met=['new()', 'esCancelable()', 'getNumero()', 'getFechaCreacion()', 'preparar()', 'despachar()', 'distribuir()', 'entregar()', 'registrarNoEntrega()', 'donar()', 'cancelar()']),
        'CambioEstado': dict(x=950, y=450, w=180, at=['fechaHoraInicio', 'fechaHoraFin'], met=['esEstadoActual()', 'esCancelable()', 'setFechaHoraFin()', 'new()']),
        'Estado': dict(x=600, y=470, w=170, at=['ambito', 'nombre'], met=['esActivo()', 'esAmbitoPlan()', 'esPausado()', 'esAmbitoKit()', 'esCancelado()', 'esPrePreparado()', 'esPreparado()']),
    }
    A = [('PantallaPausarPlan', 'GestorPausarPlan', 'gestor 1', 'nav'),
         ('GestorPausarPlan', 'Sesion', '', 'dep'), ('GestorPausarPlan', 'PlanAlimentario', '', 'dep'), ('GestorPausarPlan', 'Estado', '', 'dep'),
         ('Sesion', 'Cliente', 'cliente 1', 'nav'), ('Cliente', 'Suscripcion', 'suscripcion 1', 'nav'),
         ('Suscripcion', 'PlanAlimentario', 'plan 1..*', 'nav'), ('PlanAlimentario', 'KitDeComida', 'kit 0..*', 'nav'),
         ('PlanAlimentario', 'Estado', 'estado 1', 'nav'), ('KitDeComida', 'CambioEstado', 'cambioEstado 1..*', 'comp'), ('CambioEstado', 'Estado', 'estado 1', 'nav')]
    return clases(C, A, 1150, 620)


def secuencia_kit():
    P = [('cl', 'Cliente', 'actor'), ('pan', ':PantallaPausarPlan', 'boundary'), ('ges', ':GestorPausarPlan', 'control'),
         ('ses', 'actual:Sesion', 'entity'), ('cli', ':Cliente', 'entity'), ('sus', ':Suscripcion', 'entity'), ('pl', ':PlanAlimentario', 'entity'),
         ('sel', 'seleccionado:\nPlanAlimentario', 'entity'), ('kit', ':KitDeComida', 'entity'), ('ce', ':CambioEstado', 'entity'),
         ('cea', 'actual:CambioEstado', 'entity'), ('nce', 'nuevo:CambioEstado', 'entity'), ('est', ':Estado', 'entity')]
    M = [('m', 'cl', 'pan', 'opcionPausarPlan()'), ('m', 'pan', 'pan', 'habilitarVentana()'), ('m', 'pan', 'ges', 'opcionPausarPlan()'),
         ('m', 'ges', 'ges', 'buscarClienteLogueado()'), ('m', 'ges', 'ses', 'getCliente()'),
         ('m', 'ges', 'ges', 'buscarPlanesActivos()'), ('m', 'ges', 'cli', 'buscarPlanesActivos()'), ('m', 'cli', 'sus', 'buscarPlanesActivos()'),
         ('loop', 'por cada plan de la suscripción', 'sus', 'est'), ('m', 'sus', 'pl', 'esActivo()'), ('m', 'pl', 'est', 'esActivo()'),
         ('opt', 'el plan está activo', 'sus', 'pl'), ('m', 'sus', 'pl', 'getNombre()'), ('m', 'sus', 'pl', 'getFechaCreacion()'), ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarPlanesActivos()'), ('m', 'ges', 'pan', 'solicitarSeleccionPlanes()'),
         ('m', 'cl', 'pan', 'tomarSeleccionPlanes()'), ('m', 'pan', 'ges', 'tomarSeleccionPlanes()'),
         ('m', 'ges', 'pan', 'solicitarCantidadSemanas()'), ('m', 'cl', 'pan', 'tomarCantidadSemanas()'), ('m', 'pan', 'ges', 'tomarCantidadSemanas()'),
         ('m', 'ges', 'ges', 'validarCantidadSemanas()'), ('m', 'ges', 'ges', 'getFechaHoraActual()'),
         ('loop', 'por cada plan seleccionado', 'ges', 'sel'), ('m', 'ges', 'sel', 'getFechaCierre()'), ('fin',),
         ('m', 'ges', 'pan', 'solicitarConfirmacion()'), ('m', 'cl', 'pan', 'tomarConfirmacion()'), ('m', 'pan', 'ges', 'tomarConfirmacion()'),
         ('m', 'ges', 'ges', 'buscarEstadoPausado()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoPlan()'), ('m', 'ges', 'est', 'esPausado()'), ('fin',),
         ('m', 'ges', 'ges', 'buscarEstadoCancelado()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoKit()'), ('m', 'ges', 'est', 'esCancelado()'), ('fin',),
         ('m', 'ges', 'ges', 'pausarPlanes()'),
         ('loop', 'por cada plan seleccionado', 'ges', 'est'),
         ('m', 'ges', 'sel', 'pausar(fechaHora, semanas, pausado, cancelado)'), ('m', 'sel', 'sel', 'setEstado(pausado)'), ('m', 'sel', 'sel', 'cancelarKitsCancelables()'),
         ('loop', 'por cada kit del plan', 'sel', 'est'), ('m', 'sel', 'kit', 'esCancelable()'), ('m', 'kit', 'ce', '*esEstadoActual()'),
         ('m', 'kit', 'cea', 'esCancelable()'), ('m', 'cea', 'est', 'esPrePreparado()'), ('m', 'cea', 'est', 'esPreparado()'),
         ('opt', 'el kit es cancelable', 'sel', 'nce'), ('m', 'sel', 'kit', 'cancelar(fechaHora, cancelado)'), ('m', 'kit', 'cea', 'setFechaHoraFin(fechaHora)'),
         ('m', 'kit', 'nce', 'new(fechaHora, cancelado)'), ('m', 'sel', 'kit', 'getNumero()'), ('m', 'sel', 'kit', 'getFechaCreacion()'), ('fin',), ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarKitsCancelados()'), ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=92, por_hoja=560)


def doc_2023():
    rn = [('Suscripción al servicio', 'La única forma de acceder al servicio es suscribiéndose; un cliente tiene una única suscripción. Su costo es una <b>tarifa de servicio</b> (precio base igual para todos los planes, modificable en el tiempo, con vigencia) más un cálculo que varía con la cantidad de personas y de recetas de cada plan. Un cliente puede tener activos varios planes alimentarios y a cada plan se le asocian los kits de comida que quiere recibir. El precio final es la tarifa base más un monto por cada plan activo.'),
          ('Activación de planes alimentarios', 'Un cliente puede crear un plan con todos sus datos, pero permanece <b>inactivo</b> hasta que se registre el pago asociado a su suscripción.'),
          ('Pausa de planes alimentarios', 'Un cliente puede pausar su plan en cualquier momento si no desea recibir su kit una semana en particular. No se pueden pausar por más de cuatro semanas. La pausa es temporal: pasada la franja de tiempo, el plan se vuelve a activar automáticamente.'),
          ('Creación del kit de comida', 'Un kit se registra cuando se registra el cobro del plan alimentario. En ese momento está <b>pre preparado</b> y se envía una notificación al área de empaquetado para que comience a prepararlo.'),
          ('Preparación del kit de comida', 'Entre los lunes y los viernes por la tarde, el área de empaquetado prepara los kits creados durante la semana. Una vez <b>preparados</b>, los despachan al área de logística para que se coloquen en los camiones.'),
          ('Suscripción al servicio', 'Un cliente puede suscribirse y recibir su kit en la misma semana si lo hace antes del viernes a las 12 PM.'),
          ('Entrega del kit de comida', 'Los viernes por la tarde salen los camiones y comienza el <b>circuito de distribución</b>. Un kit está <b>entregado</b> cuando llega a manos del cliente; al entregarse se crea uno nuevo asociado al mismo plan, siempre que este no esté pausado. El domicilio se visita hasta dos veces: si la primera vez el cliente no lo recibe, se registra como <b>no entregado</b> y se lo visita de nuevo; si la segunda vez lo recibe, se lo considera entregado.'),
          ('Cancelación de un plan alimentario y de kit de comida', 'Un cliente puede cancelar uno o varios planes. Se verifica que el kit asociado no haya iniciado su circuito de distribución, es decir, que no haya llegado al área de despacho; si llegó, no se permite la cancelación. Si no, se cancela el kit y se cancela el plan.'),
          ('Donaciones de kits de comida', 'Luego del segundo intento de entrega no exitoso, el kit se <b>dona</b> a caridades para que no se desperdicie.')]
    cu = tabla_cu(['<b>Caso de uso:</b> Pausar plan alimentario · <b>Flujo:</b> pausa de uno o varios planes alimentarios con sus kits de comida por un tiempo determinado',
                   'Categoría: Esencial · Prioridad: Útil · Complejidad: Mediano · Actor principal: Cliente · Actor secundario: — · Tipo: Concreto',
                   '<b>Objetivo:</b> pausar uno o varios planes alimentarios por un tiempo determinado.'],
                  ['<b>Cliente:</b> selecciona la opción para pausar un plan alimentario.',
                   '<b>Sistema:</b> busca y muestra el nombre y la fecha de creación de todos los planes alimentarios activos del usuario logueado.',
                   '<b>Sistema:</b> solicita que se seleccione uno o más planes alimentarios para pausar.', '<b>Cliente:</b> selecciona los planes que quiere pausar.',
                   '<b>Sistema:</b> solicita que se seleccione la cantidad de semanas que se desea pausar los planes.', '<b>Cliente:</b> selecciona la cantidad de semanas.',
                   '<b>Sistema:</b> valida la cantidad de semanas ingresada y es correcta (leer observación 2).', '<b>Sistema:</b> solicita confirmación para pausar los planes.',
                   '<b>Cliente:</b> confirma la pausa.',
                   '<b>Sistema:</b> para todos los planes seleccionados, actualiza su estado a «Pausado» y busca y cancela los kits de comida actuales cancelables. Muestra de los kits cancelados su número de identificación y su fecha de creación. Fin del caso de uso.'],
                  ['No tiene planes alimentarios activos.', 'No hay kits de comida cancelables para los planes seleccionados.', 'El cliente cancela el caso de uso.',
                   'La cantidad de semanas seleccionada excede la fecha de cierre de al menos uno de los planes seleccionados.'],
                  ['El cliente puede cancelar el caso de uso cuando lo decida.',
                   'Validar las semanas implica controlar que no superen la fecha de cierre del plan. Por ejemplo, si la fecha de cierre es el 30 de junio y la fecha actual es el 20 de mayo, se puede pausar 4 semanas.'])
    h = cabecera('Parcial de 2023 · PlateUp, kits de comida, resuelto', 'El enunciado completo y una resolución propia de los tres puntos',
                 [('Construya la <b>máquina de estados</b> de la clase <i>KitDeComida</i>, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control.', 20),
                  ('Modele la <b>realización de caso de uso de análisis</b>: a) la <b>vista de estructura de análisis</b> con las clases necesarias para el escenario y para la máquina del punto 1.', 25),
                  ('b) El escenario con un <b>diagrama de secuencia</b>, aplicando los patrones GRASP de análisis.', 25)],
                 '<p class="tip">Práctico de 70 puntos (mínimo 35) y teórico de 30 (está en el preguntero); para aprobar, 55 en total.</p>')
    h += f"""<h2>Enunciado</h2><h3>Dominio: PlateUp, kits de comida</h3>
    <p>PlateUp entrega recetas junto con sus ingredientes pre porcionados para que cocinar en casa sea más fácil. Los clientes arman su propio plan alimentario según sus preferencias y reciben semanalmente en su casa las recetas con sus ingredientes. Las recetas las desarrolla un equipo de chefs: cada una tiene nombre, descripción, una o más <b>categorías dietarias</b> (por ejemplo, «Milanesas con puré» es «Carne y vegetales» y «Rápida y simple»), tiempo de preparación, tiempo total de cocción, dificultad (fácil, medio, difícil) y pasos; una receta equivale a una porción para una persona. Cada receta lleva <b>ingredientes</b> en distintas proporciones y unidades de medida según el tipo de ingrediente.</p>
    <p>El servicio es por <b>suscripción semanal</b>: el cliente se registra con nombre, apellido, DNI, dirección de envío, mail y celular, y diseña sus propios planes. Cada <b>plan alimentario</b> tiene fecha de creación y de cierre, nombre, código, una o varias categorías dietarias, la cantidad de personas y la cantidad de recetas semanales (por ejemplo, «Semanales de Pollo», para 3 personas y 3 recetas). Al conformarlo se le muestra el catálogo con prioridad para sus categorías, aunque accede a todas. El plan se registra <b>Inactivo</b> y queda así hasta dos semanas, mientras el cliente lo activa pagando la suscripción (tarjeta de crédito, débito o Mercado Pago); con el pago pasa a <b>Activo</b> y se le cobra cada siete días.</p>
    <p>Con el tiempo se ofrecerán descuentos y promociones según el comportamiento de los clientes en la recepción de los kits; para eso <b>se necesita mantener los estados por los que pasó cada kit de comida</b>. Se envía un kit por plan activo; los kits se preparan semanalmente una vez activado el plan, de lunes a viernes, y se despachan el viernes por la tarde; los clientes los reciben el sábado o el domingo. Las recetas de un plan activo pueden cambiar, así que hay que registrar qué recetas se envían cada semana. Si un cliente no quiere recibir el kit una semana, puede <b>pausar</b> uno o varios planes: se verifica que su kit no esté por entregarse; si no lo está, se cancela el kit y se pausa el plan, y pasado el tiempo el plan se activa solo. También se quieren estadísticas de recetas más pedidas y del porcentaje de kits entregados, en PDF o Excel.</p>
    <p><b>Objetivo:</b> gestionar la suscripción, el armado de planes alimentarios y el envío de kits de comida, generando información sobre planes, kits y envíos. <b>Alcances:</b> recetas e ingredientes; suscripciones, tarifas y planes; kits de comida; usuarios; cobro de suscripciones; envío de kits. <b>No contempla:</b> stock.</p>
    <h3>Reglas de negocio</h3>{tabla_rn(rn)}
    <h3>Descripción del caso de uso</h3>{cu}
    <h2>Resolución</h2><h3>Antes de dibujar</h3><ul>
    <li>Los estados del <b>kit</b> salen de las reglas de creación, preparación, entrega, cancelación y donación: pre preparado, preparado, despachado, en distribución, entregado, no entregado, donado y cancelado.</li>
    <li>El enunciado pide <b>mantener los estados por los que pasó cada kit</b>: el kit va con <b>CambioEstado</b>. Del plan alimentario alcanza con el estado actual (activo, inactivo, pausado, cancelado), que no es la máquina pedida.</li>
    <li>«Cancelable» = el kit todavía no llegó al despacho: está pre preparado o preparado. Es la misma condición al pausar y al cancelar un plan, por eso las dos transiciones a Cancelado nombran los dos casos de uso.</li>
    <li>Al crearse un kit nace pre preparado: lo crea el cobro del plan o la entrega del kit anterior (si el plan no está pausado).</li>
    <li>En el escenario el kit solo recibe <b>cancelar()</b>, el mismo método de su transición a Cancelado.</li></ul>
    <div class="porque"><b>GRASP aplicados.</b> <b>Controlador:</b> GestorPausarPlan. <b>Experto:</b> la suscripción conoce los planes del cliente; cada plan sabe si está activo y cuáles de sus kits se pueden cancelar; el kit sabe si es cancelable preguntándole a su CambioEstado actual. <b>Creador:</b> el kit crea su nuevo CambioEstado porque los contiene. <b>Bajo acoplamiento:</b> el gestor le pide al plan que se pause y cancele sus kits; no recorre los kits ni sus cambios de estado.</div>
    {hoja_diagrama('1 · Máquina de estados de la clase KitDeComida', maquina_kit(), '<p>El enunciado no numera los casos de uso: van con su nombre. Los finales son entregado, donado y cancelado.</p>')}
    {hoja_diagrama('2a · Vista de estructura de análisis', clases_kit(), '<p>Solo las clases del escenario y de la máquina. Los métodos de KitDeComida incluyen los de todas sus transiciones.</p>')}"""
    h += secuencias('2b · Diagrama de secuencia: Pausar plan alimentario', secuencia_kit())
    return h


# ═════════════════════════ 2020 · BVG, subtes de Berlín ═════════════════════════
def maquina_ticket():
    E = {'PendienteDeVigencia': (230, 130), 'Vigente': (560, 130), 'ProximoAVencer': (880, 130), 'Vencido': (880, 340),
         'Devuelto': (230, 340), 'Pausado': (560, 340), 'DeBaja': (880, 510)}
    T = [('PendienteDeVigencia', 'Vigente', 'Controlar inicio de vigencia\n[llegó la fecha de inicio]\n/iniciarVigencia()', (395, 82), None),
         ('Vigente', 'ProximoAVencer', 'Controlar vencimientos\n[faltan los días de aviso del tipo]\n/marcarProximoAVencer()', (720, 82), None),
         ('ProximoAVencer', 'Vencido', 'Controlar vencimientos\n[venció] /vencer()', (960, 236), ('dx', 28)),
         ('ProximoAVencer', 'Vigente', '1. Renovar ticket\n/renovar()', (720, 156), ('dy', 18)),
         ('Vencido', 'Vigente', '1. Renovar ticket\n[pasaron menos de 24 h]\n/renovar()', (690, 286), None),
         ('Vencido', 'DeBaja', 'Controlar bajas\n[pasaron 24 h sin renovar]\n/darDeBaja()', (990, 428), None),
         ('PendienteDeVigencia', 'Devuelto', 'Devolver ticket\n[no entró en vigor]\n/devolver()', (130, 236), None),
         ('Vigente', 'Pausado', 'Pausar ticket [tipo 15-Tage o\nMonatskarte, hasta 30 días]\n/pausar()', (440, 236), ('dx', -28)),
         ('Pausado', 'Vigente', 'Controlar fin de pausa\n/reanudar()', (640, 236), ('dx', 28)),
         ('Devuelto', 'F0', '', (0, 0), None), ('DeBaja', 'F1', '', (0, 0), None)]
    return maquina(E, T, 1120, 570, iniciales=[(230, 30, 'PendienteDeVigencia', 'Comprar ticket /new()', (330, 40))], finales=[(230, 450), (1050, 510)])


def clases_ticket():
    C = {
        'PantallaRenovarTicket': dict(x=8, y=8, w=180, est='boundary', met=['opcionRenovarTicket()', 'habilitarVentana()', 'mostrarTicketsRenovables()', 'solicitarSeleccionTicket()', 'tomarSeleccionTicket()', 'mostrarDatosTicket()', 'solicitarConfirmacion()', 'tomarConfirmacion()']),
        'GestorRenovarTicket': dict(x=240, y=8, w=215, est='control', at=['pasajeroLogueado', 'ticketsRenovables', 'ticketSeleccionado', 'precioVigente', 'fechaHoraActual', 'nuevaFechaFinVigencia', 'estadoVigente', 'pdf'],
                                    met=['opcionRenovarTicket()', 'buscarPasajeroLogueado()', 'buscarTicketsRenovables()', 'tomarSeleccionTicket()', 'buscarDatosTicket()', 'buscarPrecioVigente()', 'tomarConfirmacion()', 'llamarCUPagarTicket()', 'getFechaHoraActual()', 'buscarEstadoVigente()', 'calcularNuevaFechaFinVigencia()', 'renovarTicket()', 'generarPDF()', 'enviarTicketPorMail()', 'finCU()']),
        'InterfazServidorCorreo': dict(x=8, y=190, w=180, est='boundary', met=['enviarMail()']),
        'Sesion': dict(x=510, y=8, w=130, at=['fechaHoraInicio', 'fechaHoraFin'], met=['getPasajero()']),
        'Pasajero': dict(x=700, y=8, w=170, at=['nombre', 'apellido', 'mail'], met=['buscarTicketsRenovables()', 'getMail()']),
        'Ticket': dict(x=510, y=170, w=210, at=['numero', 'fechaCompra', 'fechaInicioVigencia', 'fechaFinVigencia'],
                       met=['new()', 'esRenovable()', 'getNumero()', 'getTipo()', 'getZona()', 'getPrecioVigente()', 'getFechaCompra()', 'getFechaFinVigencia()', 'estaVencido()', 'renovar()', 'iniciarVigencia()', 'marcarProximoAVencer()', 'vencer()', 'darDeBaja()', 'devolver()', 'pausar()', 'reanudar()']),
        'TipoTicket': dict(x=780, y=190, w=150, at=['nombre', 'diasVigencia'], met=['getNombre()', 'getDiasVigencia()', 'getPrecioVigente()']),
        'Zona': dict(x=780, y=320, w=140, at=['nombre'], met=['getNombre()']),
        'Precio': dict(x=1000, y=250, w=135, at=['monto', 'fechaDesde', 'fechaHasta'], met=['esVigente()', 'esDeZona()', 'getMonto()']),
        'Renovacion': dict(x=780, y=480, w=160, at=['fechaRenovacion', 'importe'], met=['new()']),
        'CambioEstado': dict(x=510, y=500, w=180, at=['fechaHoraInicio', 'fechaHoraFin'], met=['esEstadoActual()', 'esRenovable()', 'esVencido()', 'setFechaHoraFin()', 'new()']),
        'Estado': dict(x=240, y=370, w=160, at=['ambito', 'nombre'], met=['esProximoAVencer()', 'esVencido()', 'esAmbitoTicket()', 'esVigente()']),
    }
    A = [('PantallaRenovarTicket', 'GestorRenovarTicket', 'gestor 1', 'nav'), ('GestorRenovarTicket', 'InterfazServidorCorreo', '', 'dep'),
         ('GestorRenovarTicket', 'Sesion', '', 'dep'), ('GestorRenovarTicket', 'Ticket', '', 'dep'), ('GestorRenovarTicket', 'Estado', '', 'dep'),
         ('Sesion', 'Pasajero', 'pasajero 1', 'nav'), ('Pasajero', 'Ticket', 'ticket 0..*', 'nav'),
         ('Ticket', 'TipoTicket', 'tipo 1', 'nav'), ('Ticket', 'Zona', 'zona 1', 'nav'), ('TipoTicket', 'Precio', 'precio 1..*', 'nav'), ('Precio', 'Zona', 'zona 1', 'nav'),
         ('Ticket', 'Renovacion', 'renovacion 0..*', 'comp'), ('Ticket', 'CambioEstado', 'cambioEstado 1..*', 'comp'), ('CambioEstado', 'Estado', 'estado 1', 'nav')]
    return clases(C, A, 1140, 640)


def secuencia_ticket():
    P = [('pa', 'Pasajero', 'actor'), ('pan', ':PantallaRenovarTicket', 'boundary'), ('ges', ':GestorRenovarTicket', 'control'),
         ('ses', 'actual:Sesion', 'entity'), ('pas', ':Pasajero', 'entity'), ('tic', ':Ticket', 'entity'), ('sel', 'seleccionado:\nTicket', 'entity'),
         ('tip', ':TipoTicket', 'entity'), ('zon', ':Zona', 'entity'), ('pre', ':Precio', 'entity'), ('ce', ':CambioEstado', 'entity'),
         ('cea', 'actual:CambioEstado', 'entity'), ('nce', 'nuevo:CambioEstado', 'entity'), ('nr', 'nueva:Renovacion', 'entity'),
         ('est', ':Estado', 'entity'), ('cor', ':InterfazServidor\nCorreo', 'boundary')]
    M = [('m', 'pa', 'pan', 'opcionRenovarTicket()'), ('m', 'pan', 'pan', 'habilitarVentana()'), ('m', 'pan', 'ges', 'opcionRenovarTicket()'),
         ('m', 'ges', 'ges', 'buscarPasajeroLogueado()'), ('m', 'ges', 'ses', 'getPasajero()'),
         ('m', 'ges', 'ges', 'buscarTicketsRenovables()'), ('m', 'ges', 'pas', 'buscarTicketsRenovables()'),
         ('loop', 'por cada ticket del pasajero', 'pas', 'est'), ('m', 'pas', 'tic', 'esRenovable()'), ('m', 'tic', 'ce', '*esEstadoActual()'),
         ('m', 'tic', 'cea', 'esRenovable()'), ('m', 'cea', 'est', 'esProximoAVencer()'), ('m', 'cea', 'est', 'esVencido()'),
         ('opt', 'es renovable', 'pas', 'tic'), ('m', 'pas', 'tic', 'getNumero()'), ('fin',), ('fin',),
         ('m', 'ges', 'pan', 'mostrarTicketsRenovables()'), ('m', 'ges', 'pan', 'solicitarSeleccionTicket()'),
         ('m', 'pa', 'pan', 'tomarSeleccionTicket()'), ('m', 'pan', 'ges', 'tomarSeleccionTicket()'),
         ('m', 'ges', 'ges', 'buscarDatosTicket()'), ('m', 'ges', 'sel', 'getTipo()'), ('m', 'sel', 'tip', 'getNombre()'), ('m', 'sel', 'tip', 'getDiasVigencia()'),
         ('m', 'ges', 'sel', 'getFechaCompra()'), ('m', 'ges', 'sel', 'getFechaFinVigencia()'), ('m', 'ges', 'sel', 'getZona()'), ('m', 'sel', 'zon', 'getNombre()'),
         ('m', 'ges', 'ges', 'buscarPrecioVigente()'), ('m', 'ges', 'sel', 'getPrecioVigente(fecha)'), ('m', 'sel', 'tip', 'getPrecioVigente(zona, fecha)'),
         ('loop', 'hasta encontrar el precio vigente de esa zona', 'tip', 'pre'), ('m', 'tip', 'pre', 'esVigente(fecha)'), ('m', 'tip', 'pre', 'esDeZona(zona)'), ('fin',),
         ('m', 'tip', 'pre', 'getMonto()'),
         ('m', 'ges', 'pan', 'mostrarDatosTicket()'), ('m', 'ges', 'pan', 'solicitarConfirmacion()'),
         ('m', 'pa', 'pan', 'tomarConfirmacion()'), ('m', 'pan', 'ges', 'tomarConfirmacion()'),
         ('m', 'ges', 'ges', 'llamarCUPagarTicket()'), ('nota', 'ges', '«include» CU Pagar ticket'),
         ('m', 'ges', 'ges', 'getFechaHoraActual()'),
         ('m', 'ges', 'sel', 'estaVencido()'), ('m', 'sel', 'ce', '*esEstadoActual()'), ('m', 'sel', 'cea', 'esVencido()'), ('m', 'cea', 'est', 'esVencido()'),
         ('m', 'ges', 'ges', 'buscarEstadoVigente()'),
         ('loop', 'por cada estado', 'ges', 'est'), ('m', 'ges', 'est', 'esAmbitoTicket()'), ('m', 'ges', 'est', 'esVigente()'), ('fin',),
         ('m', 'ges', 'ges', 'calcularNuevaFechaFinVigencia()'),
         ('m', 'ges', 'ges', 'renovarTicket()'),
         ('m', 'ges', 'sel', 'renovar(fechaHora, importe, nuevaFechaFin, vigente)'), ('m', 'sel', 'nr', 'new(fechaHora, importe)'),
         ('m', 'sel', 'cea', 'setFechaHoraFin(fechaHora)'), ('m', 'sel', 'nce', 'new(fechaHora, vigente)'),
         ('m', 'ges', 'ges', 'generarPDF()'), ('m', 'ges', 'ges', 'enviarTicketPorMail()'), ('m', 'ges', 'pas', 'getMail()'), ('m', 'ges', 'cor', 'enviarMail(mail, pdf)'),
         ('m', 'ges', 'ges', 'finCU()')]
    return secuencia(P, M, ancho_col=88, por_hoja=560)


def doc_2020():
    rn = [('Compra de tickets', 'Para usar el subte es obligatorio tener un ticket vigente. Para comprarlo, el pasajero indica tipo de ticket, zona de viaje y fecha de inicio de vigencia.'),
          ('Tipos de tickets', 'Tageskarte (diario), 7-Tage-Karte (7 días), 15-Tage-Karte (15 días) o Monatskarte (30 días). El tipo determina la vigencia; durante ella el pasajero viaja todas las veces que quiera.'),
          ('Zonas de viaje', '«A», «B» o «C»: cubren distintos perímetros de la ciudad y sus alrededores.'),
          ('Precio de un ticket', 'Se define según la zona y el tipo de ticket (por ejemplo, Tageskarte en zona A cuesta 5 euros y en zona B, 7).'),
          ('Devolución de un ticket', 'El pasajero puede devolver un ticket siempre que no haya entrado en vigor; se le reintegra el 100 % de lo que pagó.'),
          ('Pausa de tickets', 'Un ticket se puede pausar si no se va a usar por un período (no más de 30 días); al hacerlo se extiende su fecha de vigencia. Solo para 15-Tage-Karte o Monatskarte.'),
          ('Tickets con vencimiento próximo', 'Se notifica al pasajero de los tickets que están por vencer, con una anticipación definida según el tipo; el pasajero los distingue en la aplicación con una etiqueta.'),
          ('Renovaciones de tickets', 'Un ticket se puede renovar si está próximo a vencer o vencido; en este último caso solo durante 24 horas, si no se da de baja. Al renovarse se extiende su vigencia según el tipo; se puede renovar las veces que se quiera. Se cobra el precio vigente en el momento de la renovación.'),
          ('Promociones', 'Se pueden definir promociones para la compra de tickets, por tipo de ticket, con vigencia y porcentaje de descuento.'),
          ('Baja de tickets', 'Los tickets vencidos que pasadas las 24 horas no se renuevan se dan de baja automáticamente y no pueden volver a usarse.'),
          ('Vigencia de un ticket', 'La fecha de vigencia indica desde cuándo se puede usar el ticket y se define al comprarlo (por ejemplo, comprar hoy un Tageskarte que empiece el lunes próximo).'),
          ('Evolución de un ticket en el tiempo', 'Se necesita mantener la evolución de los estados del ticket a lo largo del tiempo para analizar reglas como renovaciones y devoluciones.')]
    cu = tabla_cu(['<b>Caso de uso:</b> Renovar ticket · <b>Nro. de orden:</b> 1 · <b>Flujo:</b> con selección de un ticket que está en el estado «Vencido»',
                   'Actor principal: Pasajero · Actor secundario: Servidor de correo · Tipo: Concreto',
                   '<b>Objetivo:</b> registrar la renovación de un ticket y extender la vigencia para su uso.'],
                  ['<b>Pasajero:</b> selecciona la opción «Renovar ticket».',
                   '<b>Sistema:</b> busca y muestra todos los tickets del pasajero que, dado su estado, pueden ser renovados y solicita que se seleccione uno.',
                   '<b>Pasajero:</b> selecciona un ticket.',
                   '<b>Sistema:</b> para el ticket seleccionado muestra tipo de ticket, fecha de compra, fecha de fin de vigencia, zona de viaje y el precio vigente para ese tipo y zona.',
                   '<b>Sistema:</b> solicita confirmación de la renovación.', '<b>Pasajero:</b> confirma la renovación.',
                   '<b>Sistema:</b> ejecuta el CU «Pagar ticket».', '<b>Sistema:</b> verifica el estado del ticket y se encuentra vencido.',
                   '<b>Sistema:</b> registra la renovación con su fecha y el importe abonado. Cambia el estado del ticket a «Vigente», asignando la nueva fecha de fin de vigencia (observación 2) y la fecha y hora de la transacción.',
                   '<b>Sistema:</b> genera un PDF con el ticket renovado y lo envía por mail al pasajero. Fin del caso de uso.'],
                  ['El pasajero no tiene tickets habilitados para renovar.', 'El pasajero no confirma la renovación.', 'El pago del ticket no pudo realizarse.',
                   'El ticket se encuentra próximo a vencer.', 'El pasajero cancela la operación.'],
                  ['El pasajero puede cancelar la operación en cualquier momento.',
                   'Si el ticket está vencido, la nueva fecha de fin de vigencia se calcula desde la fecha actual (de renovación); si está próximo a vencer, se extiende desde su fecha de fin de vigencia actual.'])
    h = cabecera('Parcial de 2020 · BVG, subtes de Berlín, resuelto', 'El enunciado completo y una resolución propia de los tres puntos (en 2020 el práctico valía 100)',
                 [('Construya la <b>máquina de estados</b> de la clase <i>Ticket</i>, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control.', 25),
                  ('Modele la <b>realización de caso de uso de análisis</b>: a) la <b>vista de análisis</b> con las clases necesarias para el escenario y para la máquina del punto 1.', 35),
                  ('b) El escenario con un <b>diagrama de secuencia</b>, aplicando los patrones GRASP de análisis.', 40)])
    h += f"""<h2>Enunciado</h2><h3>Dominio: BVG, sistema de subtes en Berlín</h3>
    <p>La empresa BVG, concesionaria del subte de Berlín, quiere una aplicación móvil para que sus pasajeros gestionen la compra y el uso de tickets para viajar por las distintas zonas de la ciudad.</p>
    <p><b>Objetivo:</b> gestionar la comercialización de tickets (con su cobro) y su uso en el sistema de transporte, y generar informes estadísticos de compras por tipo de ticket y del porcentaje de uso en cada zona. <b>Alcances:</b> tipos de ticket con sus precios; zonas; renovaciones y devoluciones; pasajeros; promociones por tipo de ticket; reportes de compras por tipo y zona y estadísticas de renovaciones y devoluciones por período; evolución de los tickets vendidos y su permanencia en cada estado.</p>
    <h3>Reglas de negocio</h3>{tabla_rn(rn)}
    <h3>Descripción del caso de uso</h3>{cu}
    <h2>Resolución</h2><h3>Antes de dibujar</h3><ul>
    <li>Estados del <b>ticket</b>: pendiente de vigencia (comprado con fecha de inicio futura), vigente, próximo a vencer, vencido, de baja, devuelto y pausado.</li>
    <li>La regla «Evolución de un ticket en el tiempo» pide historial: el ticket va con <b>CambioEstado</b>.</li>
    <li>El único caso de uso numerado es el <b>1. Renovar ticket</b>; los procesos automáticos (inicio de vigencia, vencimientos, bajas, fin de pausa) también son casos de uso.</li>
    <li>El precio depende del <b>tipo y la zona</b> y cambia en el tiempo: cada TipoTicket conoce sus Precios, con vigencia y zona.</li>
    <li>El correo es un actor secundario: en análisis se modela con una clase de interfaz (<i>InterfazServidorCorreo</i>). «Pagar ticket» es un caso de uso incluido: un mensaje del gestor con una nota «include».</li>
    <li>En el escenario el ticket recibe <b>renovar()</b>, el mismo método de la transición Vencido → Vigente.</li></ul>
    <div class="porque"><b>GRASP aplicados.</b> <b>Controlador:</b> GestorRenovarTicket. <b>Experto:</b> el pasajero conoce sus tickets; el ticket sabe si es renovable o está vencido preguntándole a su CambioEstado actual; el tipo de ticket conoce sus precios, así que el ticket le pide el precio vigente para su zona y cada precio sabe si es vigente y de qué zona. <b>Creador:</b> el ticket crea su Renovacion y su nuevo CambioEstado porque los contiene. <b>Bajo acoplamiento:</b> el gestor no toca los cambios de estado: le pide al ticket que se renueve.</div>
    {hoja_diagrama('1 · Máquina de estados de la clase Ticket', maquina_ticket(), '<p>Renovar ticket es el CU 1 del enunciado; los otros casos de uso van con su nombre.</p>')}
    {hoja_diagrama('2a · Vista de análisis', clases_ticket(), '<p>Solo las clases del escenario y de la máquina; los métodos de Ticket incluyen los de todas sus transiciones.</p>')}"""
    h += secuencias('2b · Diagrama de secuencia: Renovar ticket (ticket vencido)', secuencia_ticket())
    return h
