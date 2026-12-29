"Paradigmas de Programación · 1º parcial · Caso de estudio 3: flota de aviones (ejercicio tipo parcial)"
"Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file»."

Object subclass: #Avion
	instanceVariableNames: 'codigo horasVuelo pesoVacio'
	classVariableNames: ''
	package: 'PPR-Caso3-Aviones'!

Avion subclass: #Comercial
	instanceVariableNames: 'cantidadPasajerosPrimera cantidadPasajerosTurista pesoTotalEquipaje'
	classVariableNames: ''
	package: 'PPR-Caso3-Aviones'!

Avion subclass: #Carga
	instanceVariableNames: 'pesoCarga pesoTripulacion'
	classVariableNames: ''
	package: 'PPR-Caso3-Aviones'!

Object subclass: #Aeropuerto
	instanceVariableNames: 'aviones'
	classVariableNames: ''
	package: 'PPR-Caso3-Aviones'!

!Avion methodsFor: 'initialization'!
initialize
	codigo := 0.
	horasVuelo := 0.
	pesoVacio := 0! !

!Avion methodsFor: 'calculos'!
pesoTotal
	^ self subclassResponsibility! !

!Avion methodsFor: 'accessing'!
codigo
	^ codigo!

codigo: anObject
	codigo := anObject!

horasVuelo
	^ horasVuelo!

horasVuelo: anObject
	horasVuelo := anObject!

pesoVacio
	^ pesoVacio!

pesoVacio: anObject
	pesoVacio := anObject! !

!Comercial methodsFor: 'initialization'!
initialize
	super initialize.
	cantidadPasajerosPrimera := 0.
	cantidadPasajerosTurista := 0.
	pesoTotalEquipaje := 0! !

!Comercial methodsFor: 'calculos'!
pesoTotal
	"vacío + equipaje + 55 kg por pasajero (primera y turista)"
	^ pesoVacio + pesoTotalEquipaje + ((cantidadPasajerosPrimera + cantidadPasajerosTurista) * 55)! !

!Comercial methodsFor: 'accessing'!
cantidadPasajerosPrimera
	^ cantidadPasajerosPrimera!

cantidadPasajerosPrimera: anObject
	cantidadPasajerosPrimera := anObject!

cantidadPasajerosTurista
	^ cantidadPasajerosTurista!

cantidadPasajerosTurista: anObject
	cantidadPasajerosTurista := anObject!

pesoTotalEquipaje
	^ pesoTotalEquipaje!

pesoTotalEquipaje: anObject
	pesoTotalEquipaje := anObject! !

!Carga methodsFor: 'initialization'!
initialize
	super initialize.
	pesoCarga := 0.
	pesoTripulacion := 0! !

!Carga methodsFor: 'calculos'!
pesoTotal
	"vacío + carga + tripulación"
	^ pesoVacio + pesoCarga + pesoTripulacion! !

!Carga methodsFor: 'accessing'!
pesoCarga
	^ pesoCarga!

pesoCarga: anObject
	pesoCarga := anObject!

pesoTripulacion
	^ pesoTripulacion!

pesoTripulacion: anObject
	pesoTripulacion := anObject! !

!Aeropuerto methodsFor: 'initialization'!
initialize
	aviones := OrderedCollection new! !

!Aeropuerto methodsFor: 'adding'!
add: unAvion
	"solo aviones con horas de vuelo"
	((unAvion isKindOf: Avion) and: [ unAvion horasVuelo > 0 ])
		ifTrue: [ aviones add: unAvion ]! !

!Aeropuerto methodsFor: 'consultas'!
totalPeso
	"peso total de los comerciales con menos pasajeros turista que de primera"
	| total |
	total := 0.
	(aviones select: [ :a | (a isKindOf: Comercial) and: [ a cantidadPasajerosTurista < a cantidadPasajerosPrimera ] ])
		do: [ :a | total := total + a pesoTotal ].
	^ total!

primerAvion: unValor
	"código del primer comercial con equipaje menor a unValor; si no hay, 0"
	| avion |
	avion := aviones
		detect: [ :a | (a isKindOf: Comercial) and: [ a pesoTotalEquipaje < unValor ] ]
		ifNone: [ nil ].
	avion isNil ifTrue: [ ^ 0 ].
	^ avion codigo!

listadoAviones: peso1 y: peso2
	"códigos de los aviones con peso vacío entre peso1 y peso2, de menor a mayor"
	^ ((aviones select: [ :a | a pesoVacio between: peso1 and: peso2 ])
		collect: [ :a | a codigo ]) asSortedCollection asArray! !

!Aeropuerto methodsFor: 'accessing'!
aviones
	^ aviones!

aviones: anObject
	aviones := anObject! !
