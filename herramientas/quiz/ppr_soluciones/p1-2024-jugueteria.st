"Paradigmas de Programación · 1º parcial 2024 · Turno 2 · Tema 2: Juguetería"
"Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file»."

Object subclass: #Juego
	instanceVariableNames: 'codigo nombre costoBaseFabricacion'
	classVariableNames: ''
	package: 'PPR-Parcial1-Jugueteria'!

Juego subclass: #DeTablero
	instanceVariableNames: 'altura ancho'
	classVariableNames: ''
	package: 'PPR-Parcial1-Jugueteria'!

Juego subclass: #VideoGame
	instanceVariableNames: 'genero niveles'
	classVariableNames: ''
	package: 'PPR-Parcial1-Jugueteria'!

Object subclass: #Jugueteria
	instanceVariableNames: 'nombre colJuegos'
	classVariableNames: ''
	package: 'PPR-Parcial1-Jugueteria'!

!Juego methodsFor: 'initialization'!
initialize
	codigo := 0.
	nombre := ''.
	costoBaseFabricacion := 0! !

!Juego methodsFor: 'calculos'!
precioVenta
	"cada tipo de juego lo calcula a su manera"
	^ self subclassResponsibility! !

!Juego methodsFor: 'accessing'!
codigo
	^ codigo!

codigo: anObject
	codigo := anObject!

nombre
	^ nombre!

nombre: anObject
	nombre := anObject!

costoBaseFabricacion
	^ costoBaseFabricacion!

costoBaseFabricacion: anObject
	costoBaseFabricacion := anObject! !

!DeTablero methodsFor: 'initialization'!
initialize
	super initialize.
	altura := 0.
	ancho := 0! !

!DeTablero methodsFor: 'calculos'!
superficie
	^ altura * ancho!

precioVenta
	"costo base por la superficie de la caja"
	^ costoBaseFabricacion * self superficie! !

!DeTablero methodsFor: 'accessing'!
altura
	^ altura!

altura: anObject
	altura := anObject!

ancho
	^ ancho!

ancho: anObject
	ancho := anObject! !

!VideoGame methodsFor: 'initialization'!
initialize
	super initialize.
	genero := ''.
	niveles := 0! !

!VideoGame methodsFor: 'calculos'!
precioVenta
	"Acción: costo base por la cantidad de niveles; los demás géneros: el doble del costo base"
	genero = 'Acción' ifTrue: [ ^ costoBaseFabricacion * niveles ].
	^ costoBaseFabricacion * 2! !

!VideoGame methodsFor: 'accessing'!
genero
	^ genero!

genero: anObject
	genero := anObject!

niveles
	^ niveles!

niveles: anObject
	niveles := anObject! !

!Jugueteria methodsFor: 'initialization'!
initialize
	nombre := ''.
	colJuegos := OrderedCollection new! !

!Jugueteria methodsFor: 'adding'!
add: unJuego
	"solo juegos, y mientras la colección no pase de 1000"
	((unJuego isKindOf: Juego) and: [ colJuegos size < 1000 ])
		ifTrue: [ colJuegos add: unJuego ]! !

!Jugueteria methodsFor: 'consultas'!
existeVideoGame: unValor
	"nombre del primer video game con menos niveles que unValor"
	| juego |
	juego := colJuegos
		detect: [ :j | (j isKindOf: VideoGame) and: [ j niveles < unValor ] ]
		ifNone: [ nil ].
	juego isNil ifTrue: [ ^ 'Juego inexistente' ].
	^ juego nombre!

juegosSugeridos: unValor
	"cuántos juegos tienen precio de venta mayor a unValor y código impar"
	^ (colJuegos select: [ :j | j precioVenta > unValor and: [ j codigo odd ] ]) size! !

!Jugueteria methodsFor: 'accessing'!
nombre
	^ nombre!

nombre: anObject
	nombre := anObject!

colJuegos
	^ colJuegos!

colJuegos: anObject
	colJuegos := anObject! !
