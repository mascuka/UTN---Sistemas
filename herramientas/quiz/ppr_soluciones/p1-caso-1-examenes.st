"Paradigmas de Programación · 1º parcial · Caso de estudio 1: Exámenes (Primer Parcial 22/09/2018, Tema 2)"
"Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file»."

Object subclass: #Pregunta
	instanceVariableNames: 'numero texto puntaje'
	classVariableNames: ''
	package: 'PPR-Caso1-Examenes'!

Pregunta subclass: #Redactada
	instanceVariableNames: 'respuestaAlumno evaluacionDocente'
	classVariableNames: ''
	package: 'PPR-Caso1-Examenes'!

Pregunta subclass: #MultipleChoice
	instanceVariableNames: 'opciones opcionElegidaAlumno opcionCorrecta'
	classVariableNames: ''
	package: 'PPR-Caso1-Examenes'!

Object subclass: #Opcion
	instanceVariableNames: 'numero descripcion'
	classVariableNames: ''
	package: 'PPR-Caso1-Examenes'!

Object subclass: #Alumno
	instanceVariableNames: 'legajo nombre'
	classVariableNames: ''
	package: 'PPR-Caso1-Examenes'!

Object subclass: #Examen
	instanceVariableNames: 'alumno preguntas'
	classVariableNames: ''
	package: 'PPR-Caso1-Examenes'!

!Pregunta methodsFor: 'initialization'!
initialize
	numero := 0.
	texto := ''.
	puntaje := 0! !

!Pregunta methodsFor: 'printing'!
asString
	^ 'Pregunta ', numero asString, ': ', texto, ' (', puntaje asString, ' puntos)'! !

!Pregunta methodsFor: 'calculos'!
puntajeAlumno
	"lo resuelve cada tipo de pregunta"
	^ self subclassResponsibility! !

!Pregunta methodsFor: 'accessing'!
numero
	^ numero!

numero: anObject
	numero := anObject!

texto
	^ texto!

texto: anObject
	texto := anObject!

puntaje
	^ puntaje!

puntaje: anObject
	puntaje := anObject! !

!Redactada methodsFor: 'initialization'!
initialize
	super initialize.
	respuestaAlumno := ''.
	evaluacionDocente := ''! !

!Redactada methodsFor: 'printing'!
asString
	^ super asString, ' · Respuesta: ', respuestaAlumno, ' · Evaluación: ', evaluacionDocente,
		' · Puntaje del alumno: ', self puntajeAlumno asString! !

!Redactada methodsFor: 'calculos'!
puntajeAlumno
	"Mal: 0 · Regular: 45 % · Bueno (o Bien): 55 % · Muy bueno (o Muy bien): 80 % · Excelente: 100 %"
	| e |
	e := evaluacionDocente asLowercase.
	e = 'regular' ifTrue: [ ^ puntaje * 0.45 ].
	(e = 'bueno' or: [ e = 'bien' ]) ifTrue: [ ^ puntaje * 0.55 ].
	(e = 'muy bueno' or: [ e = 'muy bien' ]) ifTrue: [ ^ puntaje * 0.8 ].
	e = 'excelente' ifTrue: [ ^ puntaje ].
	^ 0! !

!Redactada methodsFor: 'accessing'!
respuestaAlumno
	^ respuestaAlumno!

respuestaAlumno: anObject
	respuestaAlumno := anObject!

evaluacionDocente
	^ evaluacionDocente!

evaluacionDocente: anObject
	evaluacionDocente := anObject! !

!MultipleChoice methodsFor: 'initialization'!
initialize
	super initialize.
	opciones := OrderedCollection new.
	opcionElegidaAlumno := 0.
	opcionCorrecta := 0! !

!MultipleChoice methodsFor: 'adding'!
addOpcion: unaOpcion
	opciones add: unaOpcion! !

!MultipleChoice methodsFor: 'printing'!
asString
	| s |
	s := super asString.
	opciones do: [ :o | s := s, String cr, '   ', o asString ].
	^ s, String cr, '   Correcta: ', opcionCorrecta asString, ' · Elegida: ', opcionElegidaAlumno asString,
		' · Puntaje del alumno: ', self puntajeAlumno asString! !

!MultipleChoice methodsFor: 'calculos'!
puntajeAlumno
	"sin responder: 0 · bien: el puntaje · mal: el puntaje en negativo"
	opcionElegidaAlumno = 0 ifTrue: [ ^ 0 ].
	opcionElegidaAlumno = opcionCorrecta ifTrue: [ ^ puntaje ].
	^ puntaje negated!

aprobada
	^ opcionElegidaAlumno = opcionCorrecta! !

!MultipleChoice methodsFor: 'accessing'!
opciones
	^ opciones!

opciones: anObject
	opciones := anObject!

opcionElegidaAlumno
	^ opcionElegidaAlumno!

opcionElegidaAlumno: anObject
	opcionElegidaAlumno := anObject!

opcionCorrecta
	^ opcionCorrecta!

opcionCorrecta: anObject
	opcionCorrecta := anObject! !

!Opcion methodsFor: 'initialization'!
initialize
	numero := 0.
	descripcion := ''! !

!Opcion methodsFor: 'printing'!
asString
	^ numero asString, ') ', descripcion! !

!Opcion methodsFor: 'accessing'!
numero
	^ numero!

numero: anObject
	numero := anObject!

descripcion
	^ descripcion!

descripcion: anObject
	descripcion := anObject! !

!Alumno methodsFor: 'initialization'!
initialize
	legajo := 0.
	nombre := ''! !

!Alumno methodsFor: 'printing'!
asString
	^ 'Legajo ', legajo asString, ' - ', nombre! !

!Alumno methodsFor: 'accessing'!
legajo
	^ legajo!

legajo: anObject
	legajo := anObject!

nombre
	^ nombre!

nombre: anObject
	nombre := anObject! !

!Examen methodsFor: 'initialization'!
initialize
	alumno := Alumno new.
	preguntas := OrderedCollection new! !

!Examen methodsFor: 'adding'!
addPregunta: unaPregunta
	(unaPregunta isKindOf: Pregunta) ifTrue: [ preguntas add: unaPregunta ]! !

!Examen methodsFor: 'consultas'!
porcentajeFinal
	"el puntaje del alumno sobre el total de puntos del examen, en porcentaje"
	| total obtenido |
	total := 0.
	obtenido := 0.
	preguntas do: [ :p |
		total := total + p puntaje.
		obtenido := obtenido + p puntajeAlumno ].
	total = 0 ifTrue: [ ^ 0 ].
	^ obtenido * 100 / total asFloat!

preguntasPorPuntaje: desde y: hasta
	^ preguntas select: [ :p | p puntajeAlumno between: desde and: hasta ]!

mostrarPreguntasChoice
	"los datos de las multiple choice no aprobadas"
	| noAprobadas texto |
	noAprobadas := preguntas select: [ :p | (p isKindOf: MultipleChoice) and: [ p aprobada not ] ].
	noAprobadas isEmpty ifTrue: [ ^ 'Todas las multiple choice están aprobadas' ].
	texto := ''.
	noAprobadas do: [ :p | texto := texto, String cr, p asString ].
	^ texto! !

!Examen methodsFor: 'accessing'!
alumno
	^ alumno!

alumno: anObject
	alumno := anObject!

preguntas
	^ preguntas!

preguntas: anObject
	preguntas := anObject! !
