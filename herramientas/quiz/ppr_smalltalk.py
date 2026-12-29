#!/usr/bin/env python3
"""Paradigmas de Programación: los programas de Smalltalk resueltos (1º parcial y TP 1).

Cada programa está descripto acá (clases, atributos y métodos) y se escribe en ppr_soluciones/ como .st en el formato
«fileOut» de Pharo (para cargarlo: arrastrar el archivo a la ventana de Pharo y elegir «File in entire file»). Pharo llama
a initialize al hacer new. El playground de cada uno está en ppr_soluciones/<programa>-playground.txt y TRANSCRIPT tiene lo
que muestra la ventana Transcript al ejecutarlo.
desarrollo_html() arma la hoja de desarrollo de ppr_parciales.py: las clases y sus métodos como se ven en el System
Browser (sin los de acceso y modificación, que se generan solos).
Desde la raíz:  python3 herramientas/quiz/ppr_smalltalk.py   (vuelve a escribir los .st)
"""
import html, os

AQUI = os.path.dirname(os.path.abspath(__file__))
SOL = os.path.join(AQUI, 'ppr_soluciones')
E = lambda s: html.escape(s, quote=False)


def acc(ivars):
    m = []
    for v in ivars:
        m.append(f'{v}\n\t^ {v}')
        m.append(f'{v}: anObject\n\t{v} := anObject')
    return m


def st(paquete, clases, cab):
    out = [f'"{l}"' for l in cab] + ['']
    for nombre, sup, ivars, cats in clases:
        out.append(f"{sup} subclass: #{nombre}\n\tinstanceVariableNames: '{' '.join(ivars)}'\n\tclassVariableNames: ''\n\tpackage: '{paquete}'!\n")
    for nombre, sup, ivars, cats in clases:
        cats = dict(cats)
        cats.setdefault('accessing', [])
        cats['accessing'] = acc(ivars) + cats['accessing']
        for cat, metodos in cats.items():
            if not metodos: continue
            assert not any('!' in x for x in metodos), nombre
            out.append(f"!{nombre} methodsFor: '{cat}'!\n" + '!\n\n'.join(metodos) + '! !\n')
    return '\n'.join(out)


# ───── 1º parcial 2024 · Turno 2 · Tema 2: Juguetería ─────
juguetes = [
    ('Juego', 'Object', ['codigo', 'nombre', 'costoBaseFabricacion'], {
        'initialization': ["initialize\n\tcodigo := 0.\n\tnombre := ''.\n\tcostoBaseFabricacion := 0"],
        'calculos': ['precioVenta\n\t"cada tipo de juego lo calcula a su manera"\n\t^ self subclassResponsibility'],
    }),
    ('DeTablero', 'Juego', ['altura', 'ancho'], {
        'initialization': ['initialize\n\tsuper initialize.\n\taltura := 0.\n\tancho := 0'],
        'calculos': ['superficie\n\t^ altura * ancho',
                     'precioVenta\n\t"costo base por la superficie de la caja"\n\t^ costoBaseFabricacion * self superficie'],
    }),
    ('VideoGame', 'Juego', ['genero', 'niveles'], {
        'initialization': ["initialize\n\tsuper initialize.\n\tgenero := ''.\n\tniveles := 0"],
        'calculos': ["precioVenta\n\t\"Acción: costo base por la cantidad de niveles; los demás géneros: el doble del costo base\"\n"
                     "\tgenero = 'Acción' ifTrue: [ ^ costoBaseFabricacion * niveles ].\n\t^ costoBaseFabricacion * 2"],
    }),
    ('Jugueteria', 'Object', ['nombre', 'colJuegos'], {
        'initialization': ["initialize\n\tnombre := ''.\n\tcolJuegos := OrderedCollection new"],
        'adding': ['add: unJuego\n\t"solo juegos, y mientras la colección no pase de 1000"\n'
                   '\t((unJuego isKindOf: Juego) and: [ colJuegos size < 1000 ])\n\t\tifTrue: [ colJuegos add: unJuego ]'],
        'consultas': ["existeVideoGame: unValor\n\t\"nombre del primer video game con menos niveles que unValor\"\n\t| juego |\n"
                      "\tjuego := colJuegos\n\t\tdetect: [ :j | (j isKindOf: VideoGame) and: [ j niveles < unValor ] ]\n\t\tifNone: [ nil ].\n"
                      "\tjuego isNil ifTrue: [ ^ 'Juego inexistente' ].\n\t^ juego nombre",
                      'juegosSugeridos: unValor\n\t"cuántos juegos tienen precio de venta mayor a unValor y código impar"\n'
                      '\t^ (colJuegos select: [ :j | j precioVenta > unValor and: [ j codigo odd ] ]) size'],
    }),
]


# ───── Caso de estudio 1 (1º parcial 2018, Tema 2): Exámenes ─────
examenes = [
    ('Pregunta', 'Object', ['numero', 'texto', 'puntaje'], {
        'initialization': ["initialize\n\tnumero := 0.\n\ttexto := ''.\n\tpuntaje := 0"],
        'printing': ["asString\n\t^ 'Pregunta ', numero asString, ': ', texto, ' (', puntaje asString, ' puntos)'"],
        'calculos': ['puntajeAlumno\n\t"lo resuelve cada tipo de pregunta"\n\t^ self subclassResponsibility'],
    }),
    ('Redactada', 'Pregunta', ['respuestaAlumno', 'evaluacionDocente'], {
        'initialization': ["initialize\n\tsuper initialize.\n\trespuestaAlumno := ''.\n\tevaluacionDocente := ''"],
        'printing': ["asString\n\t^ super asString, ' · Respuesta: ', respuestaAlumno, ' · Evaluación: ', evaluacionDocente,\n"
                     "\t\t' · Puntaje del alumno: ', self puntajeAlumno asString"],
        'calculos': ["puntajeAlumno\n\t\"Mal: 0 · Regular: 45 % · Bueno (o Bien): 55 % · Muy bueno (o Muy bien): 80 % · Excelente: 100 %\"\n\t| e |\n"
                     "\te := evaluacionDocente asLowercase.\n\te = 'regular' ifTrue: [ ^ puntaje * 0.45 ].\n"
                     "\t(e = 'bueno' or: [ e = 'bien' ]) ifTrue: [ ^ puntaje * 0.55 ].\n"
                     "\t(e = 'muy bueno' or: [ e = 'muy bien' ]) ifTrue: [ ^ puntaje * 0.8 ].\n"
                     "\te = 'excelente' ifTrue: [ ^ puntaje ].\n\t^ 0"],
    }),
    ('MultipleChoice', 'Pregunta', ['opciones', 'opcionElegidaAlumno', 'opcionCorrecta'], {
        'initialization': ['initialize\n\tsuper initialize.\n\topciones := OrderedCollection new.\n\topcionElegidaAlumno := 0.\n\topcionCorrecta := 0'],
        'adding': ['addOpcion: unaOpcion\n\topciones add: unaOpcion'],
        'printing': ["asString\n\t| s |\n\ts := super asString.\n\topciones do: [ :o | s := s, String cr, '   ', o asString ].\n"
                     "\t^ s, String cr, '   Correcta: ', opcionCorrecta asString, ' · Elegida: ', opcionElegidaAlumno asString,\n"
                     "\t\t' · Puntaje del alumno: ', self puntajeAlumno asString"],
        'calculos': ['puntajeAlumno\n\t"sin responder: 0 · bien: el puntaje · mal: el puntaje en negativo"\n'
                     '\topcionElegidaAlumno = 0 ifTrue: [ ^ 0 ].\n\topcionElegidaAlumno = opcionCorrecta ifTrue: [ ^ puntaje ].\n\t^ puntaje negated',
                     'aprobada\n\t^ opcionElegidaAlumno = opcionCorrecta'],
    }),
    ('Opcion', 'Object', ['numero', 'descripcion'], {
        'initialization': ["initialize\n\tnumero := 0.\n\tdescripcion := ''"],
        'printing': ["asString\n\t^ numero asString, ') ', descripcion"],
    }),
    ('Alumno', 'Object', ['legajo', 'nombre'], {
        'initialization': ["initialize\n\tlegajo := 0.\n\tnombre := ''"],
        'printing': ["asString\n\t^ 'Legajo ', legajo asString, ' - ', nombre"],
    }),
    ('Examen', 'Object', ['alumno', 'preguntas'], {
        'initialization': ['initialize\n\talumno := Alumno new.\n\tpreguntas := OrderedCollection new'],
        'adding': ['addPregunta: unaPregunta\n\t(unaPregunta isKindOf: Pregunta) ifTrue: [ preguntas add: unaPregunta ]'],
        'consultas': ['porcentajeFinal\n\t"el puntaje del alumno sobre el total de puntos del examen, en porcentaje"\n\t| total obtenido |\n'
                      '\ttotal := 0.\n\tobtenido := 0.\n\tpreguntas do: [ :p |\n\t\ttotal := total + p puntaje.\n\t\tobtenido := obtenido + p puntajeAlumno ].\n'
                      '\ttotal = 0 ifTrue: [ ^ 0 ].\n\t^ obtenido * 100 / total asFloat',
                      'preguntasPorPuntaje: desde y: hasta\n\t^ preguntas select: [ :p | p puntajeAlumno between: desde and: hasta ]',
                      "mostrarPreguntasChoice\n\t\"los datos de las multiple choice no aprobadas\"\n\t| noAprobadas texto |\n"
                      "\tnoAprobadas := preguntas select: [ :p | (p isKindOf: MultipleChoice) and: [ p aprobada not ] ].\n"
                      "\tnoAprobadas isEmpty ifTrue: [ ^ 'Todas las multiple choice están aprobadas' ].\n"
                      "\ttexto := ''.\n\tnoAprobadas do: [ :p | texto := texto, String cr, p asString ].\n\t^ texto"],
    }),
]


# ───── Caso de estudio 3: flota de aviones ─────
aviones = [
    ('Avion', 'Object', ['codigo', 'horasVuelo', 'pesoVacio'], {
        'initialization': ['initialize\n\tcodigo := 0.\n\thorasVuelo := 0.\n\tpesoVacio := 0'],
        'calculos': ['pesoTotal\n\t^ self subclassResponsibility'],
    }),
    ('Comercial', 'Avion', ['cantidadPasajerosPrimera', 'cantidadPasajerosTurista', 'pesoTotalEquipaje'], {
        'initialization': ['initialize\n\tsuper initialize.\n\tcantidadPasajerosPrimera := 0.\n\tcantidadPasajerosTurista := 0.\n\tpesoTotalEquipaje := 0'],
        'calculos': ['pesoTotal\n\t"vacío + equipaje + 55 kg por pasajero (primera y turista)"\n'
                     '\t^ pesoVacio + pesoTotalEquipaje + ((cantidadPasajerosPrimera + cantidadPasajerosTurista) * 55)'],
    }),
    ('Carga', 'Avion', ['pesoCarga', 'pesoTripulacion'], {
        'initialization': ['initialize\n\tsuper initialize.\n\tpesoCarga := 0.\n\tpesoTripulacion := 0'],
        'calculos': ['pesoTotal\n\t"vacío + carga + tripulación"\n\t^ pesoVacio + pesoCarga + pesoTripulacion'],
    }),
    ('Aeropuerto', 'Object', ['aviones'], {
        'initialization': ['initialize\n\taviones := OrderedCollection new'],
        'adding': ['add: unAvion\n\t"solo aviones con horas de vuelo"\n\t((unAvion isKindOf: Avion) and: [ unAvion horasVuelo > 0 ])\n\t\tifTrue: [ aviones add: unAvion ]'],
        'consultas': ['totalPeso\n\t"peso total de los comerciales con menos pasajeros turista que de primera"\n\t| total |\n\ttotal := 0.\n'
                      '\t(aviones select: [ :a | (a isKindOf: Comercial) and: [ a cantidadPasajerosTurista < a cantidadPasajerosPrimera ] ])\n'
                      '\t\tdo: [ :a | total := total + a pesoTotal ].\n\t^ total',
                      'primerAvion: unValor\n\t"código del primer comercial con equipaje menor a unValor; si no hay, 0"\n\t| avion |\n'
                      '\tavion := aviones\n\t\tdetect: [ :a | (a isKindOf: Comercial) and: [ a pesoTotalEquipaje < unValor ] ]\n\t\tifNone: [ nil ].\n'
                      '\tavion isNil ifTrue: [ ^ 0 ].\n\t^ avion codigo',
                      'listadoAviones: peso1 y: peso2\n\t"códigos de los aviones con peso vacío entre peso1 y peso2, de menor a mayor"\n'
                      '\t^ ((aviones select: [ :a | a pesoVacio between: peso1 and: peso2 ])\n\t\tcollect: [ :a | a codigo ]) asSortedCollection asArray'],
    }),
]


# ───── TP 1: logística ─────
tp1 = [
    ('Transporte', 'Object', ['matricula', 'precioBase', 'nombre'], {
        'initialization': ["initialize\n\tmatricula := ''.\n\tprecioBase := 0.\n\tnombre := ''"],
        'printing': ["asString\n\t^ nombre, ' (', matricula, ') · costo total de carga: ', self costoTotalCarga asString"],
        'calculos': ['costoTotalCarga\n\t^ self subclassResponsibility'],
    }),
    ('Aereo', 'Transporte', ['cantidadBultos'], {
        'initialization': ['initialize\n\tsuper initialize.\n\tcantidadBultos := 0'],
        'printing': ["asString\n\t^ 'Aéreo ', super asString, ' · bultos: ', cantidadBultos asString"],
        'calculos': ['costoTotalCarga\n\t"precio base + 250 dólares por bulto"\n\t^ precioBase + (cantidadBultos * 250)'],
    }),
    ('Maritimo', 'Transporte', ['tipoBuque', 'totalToneladas'], {
        'initialization': ['initialize\n\tsuper initialize.\n\ttipoBuque := 0.\n\ttotalToneladas := 0'],
        'printing': ["asString\n\t^ 'Marítimo ', super asString, ' · buque tipo ', tipoBuque asString, ' · toneladas: ', totalToneladas asString"],
        'calculos': ['seguro\n\t"cerealero (1) o contenedor (3): 40 % del precio base · tanque (2): 1000 dólares por tonelada"\n'
                     '\t(tipoBuque = 1 or: [ tipoBuque = 3 ]) ifTrue: [ ^ precioBase * 0.4 ].\n\ttipoBuque = 2 ifTrue: [ ^ totalToneladas * 1000 ].\n\t^ 0',
                     'costoTotalCarga\n\t"precio base + 450 dólares por tonelada + el seguro del tipo de buque"\n\t^ precioBase + (totalToneladas * 450) + self seguro'],
    }),
    ('HojaRuta', 'Object', ['codigo', 'origen', 'destino', 'nombreCliente', 'transporte'], {
        'initialization': ["initialize\n\tcodigo := 0.\n\torigen := ''.\n\tdestino := ''.\n\tnombreCliente := ''.\n\ttransporte := nil"],
        'printing': ["asString\n\t^ 'Hoja de ruta ', codigo asString, ': ', origen, ' → ', destino, ' · cliente: ', nombreCliente, ' · ', transporte asString"],
    }),
    ('Envio', 'Object', ['hojasRuta', 'mes', 'anio'], {
        'initialization': ['initialize\n\thojasRuta := OrderedCollection new.\n\tmes := 0.\n\tanio := 0'],
        'adding': ['addHojaRuta: unaHoja\n\t"solo hojas de ruta, y con origen distinto del destino"\n'
                   '\t((unaHoja isKindOf: HojaRuta) and: [ unaHoja origen ~= unaHoja destino ])\n\t\tifTrue: [ hojasRuta add: unaHoja ]'],
        'consultas': ['costoTotalTransportarADestino: unDestino\n\t| total |\n\ttotal := 0.\n'
                      '\t(hojasRuta select: [ :h | h destino = unDestino ]) do: [ :h | total := total + h transporte costoTotalCarga ].\n\t^ total',
                      'cantidadHojasRutaConCantidadBultosEntre: minimo y: maximo\n'
                      '\t^ (hojasRuta select: [ :h | (h transporte isKindOf: Aereo) and: [ h transporte cantidadBultos between: minimo and: maximo ] ]) size',
                      "listadoResumidoOrdenado\n\t\"código y costo total de carga de cada hoja, de mayor a menor costo\"\n\t| listado |\n\tlistado := ''.\n"
                      "\t(hojasRuta asSortedCollection: [ :a :b | a transporte costoTotalCarga >= b transporte costoTotalCarga ])\n"
                      "\t\tdo: [ :h | listado := listado, 'Código ', h codigo asString, ': ', h transporte costoTotalCarga asString, String cr ].\n\t^ listado",
                      'codigoHojaRutaConMayorCostoTotalCarga\n\t"con empate queda la que se cargó antes; sin hojas, 0"\n\t| mayor |\n'
                      '\thojasRuta isEmpty ifTrue: [ ^ 0 ].\n\tmayor := hojasRuta first.\n'
                      '\thojasRuta do: [ :h | (h transporte costoTotalCarga > mayor transporte costoTotalCarga) ifTrue: [ mayor := h ] ].\n\t^ mayor codigo'],
    }),
    ('Empresa', 'Object', ['razonSocial', 'envios'], {
        'initialization': ["initialize\n\trazonSocial := ''.\n\tenvios := OrderedCollection new"],
        'adding': ['addEnvio: unEnvio\n\t"solo envíos, y uno por mes y año"\n'
                   '\t((unEnvio isKindOf: Envio) and: [ (self existeEnvioParaMes: unEnvio mes anio: unEnvio anio) not ])\n\t\tifTrue: [ envios add: unEnvio ]'],
        'consultas': ['existeEnvioParaMes: unMes anio: unAnio\n\t^ envios anySatisfy: [ :e | e mes = unMes and: [ e anio = unAnio ] ]',
                      'cantidadEnviosAnio: unAnio\n\t^ (envios select: [ :e | e anio = unAnio ]) size'],
    }),
]


PROGRAMAS = {
    'p1-2024-jugueteria': ('PPR-Parcial1-Jugueteria', juguetes, ['Paradigmas de Programación · 1º parcial 2024 · Turno 2 · Tema 2: Juguetería', 'Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file».']),
    'p1-caso-1-examenes': ('PPR-Caso1-Examenes', examenes, ['Paradigmas de Programación · 1º parcial · Caso de estudio 1: Exámenes (Primer Parcial 22/09/2018, Tema 2)', 'Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file».']),
    'p1-caso-3-aviones': ('PPR-Caso3-Aviones', aviones, ['Paradigmas de Programación · 1º parcial · Caso de estudio 3: flota de aviones (ejercicio tipo parcial)', 'Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file».']),
    'tp1-objetos': ('PPR-TP1-Logistica', tp1, ['Paradigmas de Programación · Trabajo práctico 1 (2024): programación orientada a objetos', 'Incluye los métodos que se pedían para el recuperatorio (codigoHojaRutaConMayorCostoTotalCarga y cantidadEnviosAnio).',
          'Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file».']),
}

# Lo que muestra el Transcript al ejecutar el playground de cada programa
TRANSCRIPT = {
    'p1-2024-jugueteria': """Juegos cargados: 5
Precios de venta: #(1200 750 800 3000 800)
existeVideoGame: 10 -> Laberinto
existeVideoGame: 3 -> Juego inexistente
juegosSugeridos: 700 -> 4
juegosSugeridos: 1000 -> 2
""",
    'p1-caso-1-examenes': """Alumno: Legajo 1001 - Alumno de prueba
Pregunta 1: ¿Qué es un objeto? (25 puntos) · Respuesta: Una abstracción de una entidad de la realidad · Evaluación: Excelente · Puntaje del alumno: 25
Punto 1 - porcentajeFinal: 25.0
Punto 2 - preguntasPorPuntaje: 10 y: 25 -> #(1 3)
Punto 3 - mostrarPreguntasChoice:
Pregunta 4: ¿Qué es una constante individual? (25 puntos)
   1) Un nombre que refiere a un objeto individual fijo
   2) Las partes que conforman el objeto
   3) Lo que define el comportamiento de un objeto
   Correcta: 1 · Elegida: 2 · Puntaje del alumno: -25
""",
    'p1-caso-3-aviones': """Aviones cargados: 4
Punto 1 - totalPeso: 11850
Punto 2 - primerAvion: 50000 -> 2
Punto 2 - primerAvion: 40 -> 0
Punto 3 - listadoAviones: 40 y: 12000 -> #(2 10 33)
""",
    'tp1-objetos': """Hoja de ruta 2: Rosario → Santos · cliente: Cliente B · Marítimo Granos del Sur (BQ-01) · costo total de carga: 7300.0 · buque tipo 1 · toneladas: 10
Hojas de ruta en el envío: 4
costoTotalTransportarADestino: Madrid -> 6000
costoTotalTransportarADestino: Santos -> 17550.0
cantidadHojasRutaConCantidadBultosEntre: 5 y: 10 -> 1
listadoResumidoOrdenado:
Código 5: 10250
Código 2: 7300.0
Código 1: 3500
Código 3: 2500
codigoHojaRutaConMayorCostoTotalCarga -> 5
Envíos de la empresa: 2
existeEnvioParaMes: 6 anio: 2024 -> true
existeEnvioParaMes: 7 anio: 2024 -> false
cantidadEnviosAnio: 2024 -> 2
""",
}


def escribir_todos():
    for nombre, (paquete, clases, cab) in PROGRAMAS.items():
        with open(os.path.join(SOL, nombre + '.st'), 'w', encoding='utf-8') as f:
            f.write(st(paquete, clases, cab).rstrip() + '\n')


def desarrollo_html(nombre):
    """las clases con sus métodos (sin los de acceso), el playground y lo que muestra el Transcript"""
    paquete, clases, cab = PROGRAMAS[nombre]
    h = []
    for clase, sup, ivars, cats in clases:
        h.append(f'<div class="stc"><div class="stdef">{E(sup)} subclass: <b>#{E(clase)}</b>'
                 f'<span> instanceVariableNames: \'{E(" ".join(ivars))}\'</span></div>')
        for cat, metodos in cats.items():
            for m in metodos:
                sel, _, cuerpo = m.partition('\n')
                h.append(f'<pre class="cod stm"><b>{E(clase)} » {E(sel)}</b>\n{E(cuerpo.replace(chr(9), "    "))}</pre>')
        h.append('</div>')
    h.append('<p class="stnota">Además, cada clase tiene los métodos de acceso y modificación de sus atributos '
             '(System Browser › clic derecho en la clase › Refactorings › Generate accessors).</p>')
    pg = open(os.path.join(SOL, nombre + '-playground.txt'), encoding='utf-8').read()
    return ''.join(h), pg, TRANSCRIPT[nombre]


if __name__ == '__main__':
    escribir_todos()
