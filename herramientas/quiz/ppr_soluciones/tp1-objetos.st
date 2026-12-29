"Paradigmas de Programación · Trabajo práctico 1 (2024): programación orientada a objetos"
"Incluye los métodos que se pedían para el recuperatorio (codigoHojaRutaConMayorCostoTotalCarga y cantidadEnviosAnio)."
"Para cargarlo en Pharo: arrastrar el archivo a la ventana y elegir «File in entire file»."

Object subclass: #Transporte
	instanceVariableNames: 'matricula precioBase nombre'
	classVariableNames: ''
	package: 'PPR-TP1-Logistica'!

Transporte subclass: #Aereo
	instanceVariableNames: 'cantidadBultos'
	classVariableNames: ''
	package: 'PPR-TP1-Logistica'!

Transporte subclass: #Maritimo
	instanceVariableNames: 'tipoBuque totalToneladas'
	classVariableNames: ''
	package: 'PPR-TP1-Logistica'!

Object subclass: #HojaRuta
	instanceVariableNames: 'codigo origen destino nombreCliente transporte'
	classVariableNames: ''
	package: 'PPR-TP1-Logistica'!

Object subclass: #Envio
	instanceVariableNames: 'hojasRuta mes anio'
	classVariableNames: ''
	package: 'PPR-TP1-Logistica'!

Object subclass: #Empresa
	instanceVariableNames: 'razonSocial envios'
	classVariableNames: ''
	package: 'PPR-TP1-Logistica'!

!Transporte methodsFor: 'initialization'!
initialize
	matricula := ''.
	precioBase := 0.
	nombre := ''! !

!Transporte methodsFor: 'printing'!
asString
	^ nombre, ' (', matricula, ') · costo total de carga: ', self costoTotalCarga asString! !

!Transporte methodsFor: 'calculos'!
costoTotalCarga
	^ self subclassResponsibility! !

!Transporte methodsFor: 'accessing'!
matricula
	^ matricula!

matricula: anObject
	matricula := anObject!

precioBase
	^ precioBase!

precioBase: anObject
	precioBase := anObject!

nombre
	^ nombre!

nombre: anObject
	nombre := anObject! !

!Aereo methodsFor: 'initialization'!
initialize
	super initialize.
	cantidadBultos := 0! !

!Aereo methodsFor: 'printing'!
asString
	^ 'Aéreo ', super asString, ' · bultos: ', cantidadBultos asString! !

!Aereo methodsFor: 'calculos'!
costoTotalCarga
	"precio base + 250 dólares por bulto"
	^ precioBase + (cantidadBultos * 250)! !

!Aereo methodsFor: 'accessing'!
cantidadBultos
	^ cantidadBultos!

cantidadBultos: anObject
	cantidadBultos := anObject! !

!Maritimo methodsFor: 'initialization'!
initialize
	super initialize.
	tipoBuque := 0.
	totalToneladas := 0! !

!Maritimo methodsFor: 'printing'!
asString
	^ 'Marítimo ', super asString, ' · buque tipo ', tipoBuque asString, ' · toneladas: ', totalToneladas asString! !

!Maritimo methodsFor: 'calculos'!
seguro
	"cerealero (1) o contenedor (3): 40 % del precio base · tanque (2): 1000 dólares por tonelada"
	(tipoBuque = 1 or: [ tipoBuque = 3 ]) ifTrue: [ ^ precioBase * 0.4 ].
	tipoBuque = 2 ifTrue: [ ^ totalToneladas * 1000 ].
	^ 0!

costoTotalCarga
	"precio base + 450 dólares por tonelada + el seguro del tipo de buque"
	^ precioBase + (totalToneladas * 450) + self seguro! !

!Maritimo methodsFor: 'accessing'!
tipoBuque
	^ tipoBuque!

tipoBuque: anObject
	tipoBuque := anObject!

totalToneladas
	^ totalToneladas!

totalToneladas: anObject
	totalToneladas := anObject! !

!HojaRuta methodsFor: 'initialization'!
initialize
	codigo := 0.
	origen := ''.
	destino := ''.
	nombreCliente := ''.
	transporte := nil! !

!HojaRuta methodsFor: 'printing'!
asString
	^ 'Hoja de ruta ', codigo asString, ': ', origen, ' → ', destino, ' · cliente: ', nombreCliente, ' · ', transporte asString! !

!HojaRuta methodsFor: 'accessing'!
codigo
	^ codigo!

codigo: anObject
	codigo := anObject!

origen
	^ origen!

origen: anObject
	origen := anObject!

destino
	^ destino!

destino: anObject
	destino := anObject!

nombreCliente
	^ nombreCliente!

nombreCliente: anObject
	nombreCliente := anObject!

transporte
	^ transporte!

transporte: anObject
	transporte := anObject! !

!Envio methodsFor: 'initialization'!
initialize
	hojasRuta := OrderedCollection new.
	mes := 0.
	anio := 0! !

!Envio methodsFor: 'adding'!
addHojaRuta: unaHoja
	"solo hojas de ruta, y con origen distinto del destino"
	((unaHoja isKindOf: HojaRuta) and: [ unaHoja origen ~= unaHoja destino ])
		ifTrue: [ hojasRuta add: unaHoja ]! !

!Envio methodsFor: 'consultas'!
costoTotalTransportarADestino: unDestino
	| total |
	total := 0.
	(hojasRuta select: [ :h | h destino = unDestino ]) do: [ :h | total := total + h transporte costoTotalCarga ].
	^ total!

cantidadHojasRutaConCantidadBultosEntre: minimo y: maximo
	^ (hojasRuta select: [ :h | (h transporte isKindOf: Aereo) and: [ h transporte cantidadBultos between: minimo and: maximo ] ]) size!

listadoResumidoOrdenado
	"código y costo total de carga de cada hoja, de mayor a menor costo"
	| listado |
	listado := ''.
	(hojasRuta asSortedCollection: [ :a :b | a transporte costoTotalCarga >= b transporte costoTotalCarga ])
		do: [ :h | listado := listado, 'Código ', h codigo asString, ': ', h transporte costoTotalCarga asString, String cr ].
	^ listado!

codigoHojaRutaConMayorCostoTotalCarga
	"con empate queda la que se cargó antes; sin hojas, 0"
	| mayor |
	hojasRuta isEmpty ifTrue: [ ^ 0 ].
	mayor := hojasRuta first.
	hojasRuta do: [ :h | (h transporte costoTotalCarga > mayor transporte costoTotalCarga) ifTrue: [ mayor := h ] ].
	^ mayor codigo! !

!Envio methodsFor: 'accessing'!
hojasRuta
	^ hojasRuta!

hojasRuta: anObject
	hojasRuta := anObject!

mes
	^ mes!

mes: anObject
	mes := anObject!

anio
	^ anio!

anio: anObject
	anio := anObject! !

!Empresa methodsFor: 'initialization'!
initialize
	razonSocial := ''.
	envios := OrderedCollection new! !

!Empresa methodsFor: 'adding'!
addEnvio: unEnvio
	"solo envíos, y uno por mes y año"
	((unEnvio isKindOf: Envio) and: [ (self existeEnvioParaMes: unEnvio mes anio: unEnvio anio) not ])
		ifTrue: [ envios add: unEnvio ]! !

!Empresa methodsFor: 'consultas'!
existeEnvioParaMes: unMes anio: unAnio
	^ envios anySatisfy: [ :e | e mes = unMes and: [ e anio = unAnio ] ]!

cantidadEnviosAnio: unAnio
	^ (envios select: [ :e | e anio = unAnio ]) size! !

!Empresa methodsFor: 'accessing'!
razonSocial
	^ razonSocial!

razonSocial: anObject
	razonSocial := anObject!

envios
	^ envios!

envios: anObject
	envios := anObject! !
