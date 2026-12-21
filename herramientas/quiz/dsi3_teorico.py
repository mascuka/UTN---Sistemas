"""DSI · 3º parcial: las preguntas del teórico (2025 y 2026) con una respuesta guía, y el recuperatorio práctico del
16/12/2025 (Fórmula 1), transcriptos de las fotos del grupo. Los usan dsi3_enunciados.py (teóricos) y dsi3_parciales.py (prácticos).

Las respuestas de las fotos eran de otros alumnos y no se publican: las respuestas guía son propias.
"""

R = lambda t: f'<div class="resp"><b>Respuesta guía.</b> {t}</div>'

# ───────────── Teórico de 2025 (tres temas, Hoja 1; y el del turno mañana) ─────────────
TEO_2025 = [
    ('Tema 1', [
        ('El patrón <b>Iterator</b> permite recorrer una colección sin exponer su estructura interna. a) ¿Qué principio de diseño se respeta al delegar la responsabilidad del recorrido a un objeto específico? b) ¿Qué ventaja ofrece esto en términos de reutilización y encapsulamiento?',
         R('a) <b>Responsabilidad única</b> (SRP): la colección se ocupa de guardar sus elementos y el iterador, de recorrerlos. También <b>ocultamiento de información</b> y <b>bajo acoplamiento</b>: el cliente depende de la interfaz del iterador (<i>primero(), siguiente(), haTerminado(), actual()</i>), no de cómo está armada la colección. '
           'b) <b>Reutilización:</b> el mismo código cliente recorre cualquier colección (lista, árbol, grafo) con la misma interfaz, y la misma colección admite varios recorridos distintos, incluso a la vez, porque cada iterador guarda su propia posición. '
           '<b>Encapsulamiento:</b> la estructura interna se puede cambiar sin tocar a los clientes.')),
        ('¿Qué impacto tiene aplicar la opción de <b>Super Objeto Persistente</b> sobre la adherencia a los principios de diseño orientado a objetos?',
         R('En esa opción todas las clases persistentes heredan de una superclase (<i>ObjetoPersistente</i>) que sabe guardarse y materializarse. Es simple y centraliza el código común, pero: '
           'viola <b>SRP</b> y la <b>separación de intereses</b> (la clase del dominio además persiste), <b>acopla</b> el dominio a la tecnología de base de datos (viola <b>DIP</b>: el dominio depende de un detalle), gasta la herencia (en lenguajes de herencia simple ya no se puede heredar de otra cosa), '
           'obliga a tocar la superclase ante casos especiales (viola <b>OCP</b>) y no deja probar el dominio sin base. La alternativa es el <b>esquema de persistencia</b>: clases intermedias que materializan y desmaterializan, con el dominio limpio.')),
    ], 'En una app para controlar dispositivos del hogar (luces, ventiladores, cerraduras), todos deben responder a comandos como <i>encender()</i>, <i>apagar()</i> y <i>estadoActual()</i>. ¿Qué tipo de relación establecerías entre los dispositivos y el sistema de control? Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.',
     R('Una interfaz <b>«interface» IDispositivo</b> con <i>encender(), apagar(), estadoActual(): String</i>, <b>realizada</b> por <i>Luz</i> (intensidad), <i>Ventilador</i> (velocidad) y <i>Cerradura</i> (codigo). '
       '<i>SistemaDeControl</i> (nombre; <i>agregarDispositivo(d: IDispositivo), encenderTodos(), apagar(id)</i>) tiene una <b>asociación navegable</b> hacia IDispositivo con multiplicidad <b>0..*</b>. '
       'Por qué: el sistema trata a todos igual por <b>polimorfismo</b> y depende de la abstracción (<b>DIP</b>); un dispositivo nuevo es una clase nueva sin tocar el sistema (<b>OCP</b>). Si comparten estado (marca, encendido), una clase abstracta Dispositivo con herencia también vale.')),
    ('Tema 2', [
        ('Un sistema tiene estas interfaces definidas: <i>IPersistible</i>, <i>IReadable</i>, <i>IWritable</i> e <i>ITransactional</i>, que implementan las clases concretas según lo requieran. Evalúe cómo este diseño se relaciona con el <b>principio de segregación de interfaces</b> (ISP). ¿Qué ventajas ofrece frente al uso de una interfaz única?',
         R('Lo respeta: interfaces <b>chicas y cohesivas</b>, una por rol, y cada clase implementa solo las que necesita (un reporte de solo lectura, IReadable; una entidad que se guarda en una transacción, IPersistible e ITransactional). '
           'Frente a una interfaz única «gorda»: ninguna clase queda obligada a implementar métodos que no usa (vacíos o que lanzan excepción, que además rompen Liskov); los clientes dependen solo de lo que usan (<b>menos acoplamiento</b>); un cambio en una interfaz no afecta a las clases que no la usan; y es más fácil probar y combinar comportamientos.')),
        ('¿De qué manera un <b>esquema de persistencia</b> favorece la extensibilidad sin modificar clases existentes? ¿Qué principio/s de diseño se aplican?',
         R('El dominio no sabe persistirse: por cada clase hay un <b>intermediario</b> que la materializa y desmaterializa, y todos implementan una interfaz común (por ejemplo <i>IIntermediario: materializar(id), desmaterializar(obj)</i>). '
           'Para una clase nueva se agrega su intermediario (y se registra en la fábrica), sin tocar las clases existentes. Principios: <b>abierto/cerrado</b>, <b>responsabilidad única</b>, <b>separación de intereses</b>, <b>inversión de dependencias</b> y, de GRASP, Polimorfismo, Indirección y Fabricación Pura.')),
    ], 'En una aplicación para gestionar distintos dispositivos (Smart Phone, Tablet, Netbook), puede requerirse agregar otros. Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.',
     R('<b>Generalización:</b> clase abstracta <i>Dispositivo</i> (marca, modelo, numeroSerie; <i>encender(), getDescripcion()</i> y el abstracto <i>calcularGarantia()</i>) con las subclases <i>SmartPhone</i> (lineaTelefonica), <i>Tablet</i> (tieneLapiz) y <i>Netbook</i> (memoriaRam). '
       '<i>GestorDeDispositivos</i> con asociación navegable hacia Dispositivo, <b>0..*</b>. Por qué: son tipos de dispositivo (<i>es-un</i>) que comparten atributos y comportamiento; el gestor usa polimorfismo y uno nuevo es otra subclase (OCP).')),
    ('Tema 3', [
        ('Proponga un ejemplo creado por usted donde una jerarquía de herencia rompa el <b>principio de sustitución de Liskov</b>.',
         R('<i>CuentaBancaria</i> tiene <i>retirar(monto)</i>, que funciona si hay saldo. <i>PlazoFijo</i> hereda de CuentaBancaria y redefine <i>retirar()</i> para lanzar una excepción porque no se puede retirar antes del vencimiento. '
           'Un método que recibe una CuentaBancaria y llama a <i>retirar()</i> falla si le pasan un PlazoFijo: la subclase <b>no es sustituible</b> por su padre (cambia el contrato). Solución: separar las abstracciones (<i>Cuenta</i> con saldo y depositar; <i>CuentaConRetiro</i> con retirar) y que PlazoFijo no herede lo que no puede cumplir.')),
        ('El sistema debe incorporar nuevas clases: Factura y Remito, cada una con reglas de persistencia específicas. El equipo quiere evitar modificar el código existente del módulo de persistencia. Proponga una solución de diseño que permita extender el comportamiento sin modificar clases existentes, aplicando el <b>principio abierto/cerrado</b> (OCP).',
         R('Esquema de persistencia: el módulo trabaja solo con la interfaz <i>IIntermediario</i> (<i>guardar(obj), materializar(id), desmaterializar(obj)</i>). Se agregan <i>IntermediarioFactura</i> e <i>IntermediarioRemito</i>, cada uno con sus reglas, y una <i>FabricaDeIntermediarios</i> que devuelve el que corresponde a cada clase. '
           'El módulo existente no cambia: se extiende con clases nuevas. Variante: un intermediario abstracto con un <b>Template Method</b> <i>guardar()</i> cuyos pasos redefine cada subclase.')),
    ], 'En una aplicación se deben enviar notificaciones por distintos canales: correo electrónico, SMS y notificaciones push. Todos deben implementar el método <i>enviar(mensaje)</i>. ¿Cómo diseñarías la relación entre los canales de notificación y el sistema que los gestiona? Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.',
     R('<b>Realización de interfaz:</b> <i>«interface» ICanalNotificacion</i> con <i>enviar(mensaje: String): boolean</i>, implementada por <i>CanalMail</i> (direccion), <i>CanalSMS</i> (numeroTelefono) y <i>CanalPush</i> (tokenDispositivo). '
       '<i>GestorDeNotificaciones</i> (<i>agregarCanal(c), notificar(mensaje)</i>, que recorre los canales y llama a <i>enviar()</i>) con asociación navegable hacia ICanalNotificacion, <b>1..*</b>. '
       'Por qué: los canales no comparten estado, solo el contrato; polimorfismo; un canal nuevo es una clase nueva (OCP) y el gestor depende de la abstracción (DIP).')),
]

TEO_2025_TM = [
    ('El patrón <b>Observer</b> permite que múltiples objetos reaccionen ante cambios de estado en otro objeto. a) ¿Qué principio de diseño se respeta al evitar el acoplamiento directo entre el sujeto y sus observadores? b) ¿Cómo se facilita la extensibilidad del sistema? c) ¿Qué riesgos existen si no se aplica este patrón de diseño?',
     R('a) <b>Bajo acoplamiento</b> por <b>inversión de dependencias</b>: el sujeto solo conoce la interfaz <i>IObservador</i>, no las clases concretas («acoplamiento abstracto»); y <b>abierto/cerrado</b>. '
       'b) Un interesado nuevo es una clase que implementa IObservador y se <b>suscribe</b> (también se puede <b>quitar</b>) en tiempo de ejecución; el sujeto no cambia y avisa a todos los suscriptos (difusión). '
       'c) Sin el patrón, el sujeto llama a cada interesado: alto acoplamiento, cada interesado nuevo obliga a modificar y volver a probar el sujeto (viola OCP), el sujeto acumula responsabilidades (SRP) y no se pueden agregar o quitar interesados mientras el sistema corre.')),
    ('¿Cómo impacta el uso de un <b>super objeto persistente</b> en la evolución del modelo de dominio cuando se agregan nuevas clases o relaciones?',
     R('Cada clase nueva tiene que heredar de la superclase persistente: el modelo entero queda atado a la tecnología de persistencia y gasta la herencia. Las relaciones nuevas obligan a tocar la lógica centralizada en la superclase (casos especiales, <i>instanceof</i>: viola OCP) y cualquier cambio ahí impacta en todas las clases. '
       'El dominio mezcla negocio con persistencia (SRP, separación de intereses), es frágil y difícil de probar. Con un esquema de persistencia, en cambio, el modelo evoluciona agregando intermediarios.')),
]
TEO_2025_TM_OPC = ('En una aplicación para gestionar distintos medios de transporte que son: Automóvil, Bicicleta y Moto, pero que puede requerirse agregar otros medios de transporte. Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión.',
                   R('<b>Generalización:</b> clase abstracta <i>MedioDeTransporte</i> (identificador, marca, cantidadRuedas, velocidadMaxima; el abstracto <i>calcularCostoPorKm()</i> y <i>mover()</i>) con <i>Automovil</i> (cantidadPuertas, combustible), <i>Bicicleta</i> (rodado) y <i>Moto</i> (cilindrada). '
                     '<i>GestorDeTransporte</i> (o Flota) con asociación navegable hacia MedioDeTransporte, <b>0..*</b>. Por qué: <i>es-un</i> con atributos comunes, polimorfismo y un medio nuevo es otra subclase (OCP).'))

# ───────────── Teórico del 07/11/2026 (parte 1, 40 puntos: 10 + 15 + 15) ─────────────
TEO_2026 = [
    ('Tema A', [
        ('10', 'Una empresa quiere para su producto de software hacer persistente el mismo modelo de dominio en una base relacional (un servidor en la nube) y en una app móvil que trabaja sin conexión con SQLite. Además, quiere ejecutar pruebas unitarias de las reglas de negocio sin levantar ninguna base de datos. ¿Qué enfoque de persistencia conviene? Justifique la respuesta considerando los principios de diseño y explique el impacto de la decisión en la arquitectura del software.',
         R('Un <b>esquema de persistencia</b> (correspondencia indirecta): el dominio no sabe guardarse; una interfaz de persistencia (intermediarios o repositorios) tiene dos implementaciones, la relacional de la nube y la de SQLite en el móvil, y una tercera <b>en memoria</b> para las pruebas. '
           'Principios: <b>inversión de dependencias</b> (el dominio depende de abstracciones), <b>SRP</b> y separación de intereses, <b>OCP</b> (otra base es otro intermediario) y protección de variaciones. '
           '<b>Impacto:</b> una capa de persistencia separada (o adaptadores de un núcleo hexagonal) intercambiable; el mismo núcleo de dominio se comparte entre el servidor y la app, y las reglas de negocio se prueban aisladas. El super objeto persistente no sirve: ata el dominio a una base y obliga a levantarla para probar.')),
        ('15', 'Un sensor de temperatura de una planta debe informar cada nueva lectura a la pantalla de la sala de control, al sistema de alarmas, al registro histórico y a una app móvil. El año próximo se agregará un módulo de mantenimiento predictivo, y nadie quiere volver a tocar la clase Sensor cada vez que aparece un interesado nuevo. ¿Qué patrón de diseño elegiría para mejorar el diseño, qué principios de diseño justifican esa elección?',
         R('<b>Observer.</b> <i>Sensor</i> es el sujeto (<i>suscribir(o), quitar(o), notificar()</i>) y avisa cada lectura a los observadores, que implementan <i>«interface» IObservadorTemperatura</i> con <i>actualizar(lectura)</i>: PantallaSalaControl, SistemaDeAlarmas, RegistroHistorico, AppMovil y, después, MantenimientoPredictivo, que solo se suscribe. '
           'Principios: <b>abierto/cerrado</b> (un interesado nuevo no toca Sensor), <b>inversión de dependencias</b> y bajo acoplamiento (Sensor conoce solo la interfaz), <b>responsabilidad única</b> (Sensor mide y avisa) y programar hacia la interfaz.')),
        ('15', '¿Qué relación es la más adecuada para modelar esta situación? Modele con un diagrama de clases con notación UML 2.0 (atributos y métodos para las clases, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión. Una empresa desarrolla la clase AsistenteVirtual, que debe escuchar una consulta hablada, buscar la respuesta y responder en voz alta. Ya existen las clases ReconocedorDeVoz, MotorDeRespuestas y SintetizadorDeVoz, probadas y en producción. El equipo quiere reutilizarlas sin modificarlas y poder reemplazar el motor de respuestas por otro más adelante.',
         R('<b>Asociación (composición) con delegación</b>, no herencia: <i>AsistenteVirtual</i> tiene un <i>ReconocedorDeVoz</i>, un <i>IMotorDeRespuestas</i> y un <i>SintetizadorDeVoz</i> (asociaciones navegables desde el asistente, multiplicidad <b>1</b>) y les delega: '
           '<i>atenderConsulta(audio)</i> { texto = reconocedor.reconocer(audio); respuesta = motor.responder(texto); sintetizador.hablar(respuesta) }. '
           'Para poder cambiar el motor, el asistente depende de una <i>«interface» IMotorDeRespuestas</i> que realiza MotorDeRespuestas (o un adaptador, si no se la puede tocar) y el motor futuro; se inyecta por el constructor. '
           'Por qué: «composición antes que herencia» (el asistente no <i>es</i> un reconocedor y no puede heredar de tres clases), reutiliza sin modificar (OCP) y cambia el motor sin tocar el asistente (DIP).')),
    ]),
    ('Tema B', [
        ('10', 'Un banco desarrolla un sistema que deberá funcionar al menos 10 años. Hoy usa una base de datos Oracle, ya está aprobada la migración a PostgreSQL. ¿Qué enfoque de persistencia conviene? Justifique la respuesta considerando los principios de diseño y explique el impacto de la decisión en la arquitectura del software.',
         R('Un <b>esquema de persistencia</b>: intermediarios por clase detrás de una interfaz; la migración solo cambia esos intermediarios (o la implementación de la interfaz de acceso a datos) y el dominio no se toca. Como el sistema va a vivir 10 años, la base va a volver a cambiar: es justo lo que hay que proteger. '
           'Principios: inversión de dependencias, abierto/cerrado, responsabilidad única, separación de intereses y protección de variaciones. <b>Impacto:</b> una capa de persistencia aislada del negocio; con super objeto persistente todo el dominio quedaría atado a Oracle y habría que tocar cada clase.')),
        ('15', 'El sistema de facturación trabaja con la interfaz ProcesadorPago y su método pagar(monto: decimal). La empresa contrata una pasarela externa cuya librería (código cerrado) expone el método realizarTransaccion(centavos: int, moneda: String). No se puede modificar la librería ni se quiere reescribir el sistema de facturación. ¿Qué patrón de diseño elegiría para mejorar el diseño, qué principios de diseño justifican esa elección?',
         R('<b>Adapter.</b> <i>AdaptadorPasarela</i> implementa <i>ProcesadorPago</i> y tiene una referencia a la librería; su <i>pagar(monto)</i> convierte el monto a centavos (entero) y agrega la moneda, y llama a <i>realizarTransaccion(centavos, moneda)</i>. Facturación sigue usando ProcesadorPago. '
           'Principios: <b>abierto/cerrado</b> (no se modifica ni la librería ni la facturación), programar hacia la interfaz e <b>inversión de dependencias</b>, <b>responsabilidad única</b> (la conversión queda en el adaptador) y protección de variaciones (otra pasarela es otro adaptador).')),
        ('15', '¿Qué relación es la más adecuada para modelar esta situación? Modele con un diagrama de clases con notación UML 2.0 (atributos y métodos para las clases, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión. Un sistema de gestión genera reportes que el usuario puede exportar a PDF, Excel o CSV. Cada formato se genera con una librería distinta y no comparte código con los demás. La clase GeneradorDeReportes debe poder exportar sin saber qué formato eligió el usuario, y en un futuro inmediato se puede requerir exportar a otros formatos como por ejemplo a JSON.',
         R('<b>Realización de interfaz más una asociación</b> (es un <b>Strategy</b>): <i>«interface» IExportador</i> con <i>exportar(reporte: Reporte): Archivo</i>, realizada por <i>ExportadorPDF</i>, <i>ExportadorExcel</i> y <i>ExportadorCSV</i> (cada una usa su librería), y mañana <i>ExportadorJSON</i>. '
           '<i>GeneradorDeReportes</i> (<i>setExportador(e), generar()</i>) tiene una asociación navegable hacia IExportador, multiplicidad <b>1</b> (el elegido). Por qué: no comparten código, así que interfaz y no herencia; polimorfismo; un formato nuevo es una clase nueva (OCP) y el generador depende de la abstracción (DIP).')),
    ]),
    ('Tema C', [
        ('10', 'Un sistema hospitalario debe registrar quién lee o modifica cada dato clínico y cifrar en la base los diagnósticos y la medicación, pero no los datos administrativos como turnos o camas. La normativa sobre qué se cifra y qué se audita cambia seguido, y las claves de cifrado las administra el área de seguridad. Un integrante propone poner la auditoría y el cifrado en la superclase ObjetoAAlmacenar, «porque así queda centralizado». ¿Qué enfoque de persistencia conviene para resolverlo? Justifica vinculando con los principios de diseño que cumple o no cumple y explica el impacto de la decisión en la arquitectura.',
         R('No conviene la superclase (super objeto persistente): todas las clases heredarían cifrado y auditoría aunque no los necesiten (turnos, camas), se mezclan responsabilidades (SRP), cada cambio de normativa obliga a tocar la superclase y afecta a todo el modelo (OCP) y el dominio queda acoplado a la seguridad y a la base. '
           'Conviene un <b>esquema de persistencia</b>: un intermediario por clase; los de las clases clínicas (Diagnostico, Medicacion) aplican cifrado y auditoría como componentes configurables (una política de cifrado y otra de auditoría inyectadas, o un decorador sobre el intermediario), y las claves se piden al servicio del área de seguridad detrás de una interfaz. '
           '<b>Impacto:</b> una capa de persistencia con componentes de seguridad independientes del dominio; cuando cambia la normativa se cambia configuración o un intermediario, no las clases del dominio.')),
        ('15', 'Los contactos de una red social se guardan como un grafo. Distintas funciones necesitan recorrerlo de formas diferentes: amigos directos, amigos de amigos y contactos con intereses en común. El código cliente no debería conocer la estructura del grafo, y a veces se ejecutan dos recorridos a la vez sobre la misma red. ¿Qué patrón aplicarías y qué principios lo justifican?',
         R('<b>Iterator.</b> Cada recorrido es un iterador concreto (<i>IteradorAmigosDirectos</i>, <i>IteradorAmigosDeAmigos</i>, <i>IteradorInteresesComunes</i>) que implementa <i>IIterador</i> (<i>primero(), siguiente(), haTerminado(), actual()</i>); la <i>RedSocial</i> (el agregado) los crea con <i>crearIterador(...)</i>. '
           'Como cada iterador guarda su propio estado, se pueden hacer dos recorridos a la vez. Principios: <b>responsabilidad única</b> (recorrer es del iterador), <b>ocultamiento de información</b> (el cliente no ve el grafo), <b>abierto/cerrado</b> (un recorrido nuevo es otro iterador) y bajo acoplamiento.')),
        ('15', '¿Qué relación es la más adecuada para modelar esta situación? Modele con un diagrama de clases con notación UML 2.0 (atributos y métodos para las clases, relaciones con navegabilidad y multiplicidad) el diseño propuesto y justifique su decisión. <i>(El caso está copiado a mano en la foto:)</i> un sistema de facturación debe calcular el impuesto de cada venta según la jurisdicción: IVA nacional, Ingresos Brutos provincial o tasa municipal. Cada cálculo tiene reglas propias y cambia con cada ley nueva; la clase Venta debe poder aplicar uno o varios impuestos sin conocer sus detalles.',
         R('<b>Realización de interfaz más una asociación</b> (Strategy): <i>«interface» IImpuesto</i> con <i>calcular(venta: Venta): decimal</i>, realizada por <i>IVANacional</i>, <i>IngresosBrutosProvincial</i> y <i>TasaMunicipal</i>. '
           '<i>Venta</i> (numero, fecha, montoNeto; <i>calcularImpuestos()</i>, que suma <i>impuesto.calcular(this)</i> de cada uno) tiene una asociación navegable hacia IImpuesto con multiplicidad <b>1..*</b>. Por qué: cada ley cambia una sola clase (SRP) y un impuesto nuevo es otra clase (OCP); Venta no conoce los detalles (polimorfismo, DIP).')),
    ]),
]

# ───────────── Recuperatorio del 3º parcial, práctico, 16/12/2025 · Fórmula 1 ─────────────
REC_CU = (['<b>Caso de uso:</b> Definir estrategia de uso de compuestos de neumáticos para carrera · <b>ID:</b> 43',
           'Prioridad: Esencial · Categoría: Esencial · Complejidad: Mediano · Tipo: Concreto · <b>Actor principal:</b> Jefe de Equipo (JE) · <b>Actores secundarios:</b> Servicio Pirelli / Servicio Michelin / Servicio Bridgestone; Servidor de Correo / Servidor de SMS',
           '<b>Objetivo:</b> definir una estrategia de compuestos de neumáticos a utilizar en un determinado Gran Premio de acuerdo con los compuestos disponibles para ese Gran Premio. <b>Flujo:</b> definición de estrategia para carrera con compuestos de neumáticos Pirelli disponibles.'],
          ['<b>JE:</b> selecciona la opción para generar una definición de estrategia para Gran Premio.',
           '<b>Sistema:</b> busca la escudería del Jefe de Equipo logueado, y busca los pilotos de la escudería.',
           '<b>Sistema:</b> solicita que se seleccione el o los pilotos para los que se generará la estrategia.', '<b>JE:</b> selecciona los dos pilotos.',
           '<b>Sistema:</b> busca el Gran Premio correspondiente a la semana actual.',
           '<b>Sistema:</b> para el Gran Premio correspondiente a la semana actual, busca el proveedor de neumáticos que tiene contrato con ese Gran Premio, y es <b>Pirelli</b>.',
           '<b>Sistema:</b> consulta al Servicio Pirelli para obtener los compuestos disponibles para ese Gran Premio (ver observación 1).',
           '<b>Sistema:</b> muestra los compuestos disponibles, con la cantidad de vueltas recomendadas para cada compuesto, para el Gran Premio, y pide que se seleccionen los que se desean utilizar.',
           '<b>JE:</b> selecciona los compuestos e ingresa la vuelta en que se cambiarán los neumáticos.',
           '<b>Sistema:</b> valida que se hayan seleccionado por lo menos dos tipos de compuestos diferentes y es así.',
           '<b>Sistema:</b> calcula y muestra la cantidad de neumáticos necesarios para el Gran Premio (ver observación 2).',
           '<b>Sistema:</b> solicita la confirmación para la generación de la estrategia.', '<b>JE:</b> confirma la generación de la estrategia.',
           '<b>Sistema:</b> para cada piloto seleccionado, genera la estrategia de compuestos para el Gran Premio, guardando el compuesto a utilizar y la vuelta en la que se cambiará a ese compuesto en particular.',
           '<b>Sistema:</b> valida la forma de notificación activa y busca los datos de contacto del Jefe de Equipo, del Jefe de Mecánica, de los estrategas y de los pilotos, y envía por correo y por SMS el detalle de la estrategia generada. Fin del caso de uso (ver observación 3).'],
          ['Selecciona un piloto particular.', 'El proveedor es Michelin.', 'El proveedor es Bridgestone.', 'Tiene activa únicamente la forma de notificación por correo.',
           'Tiene activa únicamente la forma de notificación por SMS.', 'El JE cancela el caso de uso.'],
          ['Los proveedores disponibles son Pirelli, Michelin y Bridgestone:<ul>'
           '<li>El <b>Servicio Pirelli</b> tiene un endpoint <i>obtenerCompuestos()</i> que recibe una API Key identificatoria, un código de escudería en formato cadena de caracteres, la fecha en formato aaaa/mm/dd y el código de circuito en formato String. Devuelve un <b>JSON</b> en formato cadena de caracteres que contiene para cada ítem el código del compuesto, un booleano que indica si está disponible o no, y la cantidad de vueltas recomendadas para ese circuito con ese compuesto.</li>'
           '<li>El <b>Servicio Michelin</b> tiene un endpoint <i>consultarNeumaticos()</i> que recibe una API Key identificatoria, un código de escudería en formato cadena de caracteres, un código de Gran Premio en formato String y el año en el cual se corre el Gran Premio. Devuelve <b>un solo String con sus ítems separados por comas</b> con los códigos de compuesto disponibles y la cantidad de vueltas recomendadas para ese Gran Premio con ese compuesto.</li>'
           '<li>El <b>Servicio Bridgestone</b> tiene un endpoint <i>consultarCompuestosCircuito()</i> que recibe una API Key identificatoria, un código de escudería en formato cadena de caracteres y un código de circuito en formato String. Devuelve una <b>matriz</b> con los códigos de compuesto disponibles y la cantidad de vueltas recomendadas para ese circuito con ese compuesto.</li></ul>'
           'En todos los casos se debe procesar la información y recuperar el listado con los códigos de compuesto disponibles y la cantidad de vueltas recomendadas para ese circuito con ese compuesto.',
           'De acuerdo con la cantidad de compuestos a utilizar en la carrera, se calculan la cantidad de sets de neumáticos por compuesto que se necesitarán para la carrera, teniendo en cuenta que para cada Gran Premio las escuderías reciben 13 sets de neumáticos de compuesto liso por piloto.',
           'Se notifican los compuestos a utilizar, la cantidad de sets de neumáticos a guardar por compuesto liso y el número de vuelta en el que se hará el cambio de neumáticos.'])

REC_CLASES = [
    ('PantallaDefinicionEstrategia «boundary»', 'btnConfirmacion, grillaCompuestos, grillaPilotos, txtBxCantidadVueltas',
     'habilitarVentana(), opcionDefinirEstrategiaCompuestos(), mostrarPilotosEscuderia(), solicitarSeleccionPilotos(), tomarSeleccionPilotos(), mostrarDatosCompuestosDisponibles(), solicitarSeleccionCompuestos(), tomarSeleccionCompuestos(), tomarVueltaParaCambioNeumatico(), mostrarCantidadNeumaticos(), solicitarConfirmacion(), tomarConfirmacion()'),
    ('GestorDefinicionEstrategia «control»', 'cantidadNeumaticos, compuestosDisponibles, compuestosSeleccionados, contactosMiembrosEscuderia, escuderiaJefe, fechaHoraActual, gpActual, miembrosEquipos, pilotosEscuderia, proveedorNeumaticos, sesionActual, usuarioLogueado, vueltasDeCambio',
     'opcDefinirEstrategiaCompuestos(), buscarEscuderiaJefeLogueado(), buscarPilotosEscuderia(), tomarSeleccionPilotos(), getFechaHoraActual(), buscarGPActual(), buscarProveedorGPActual(), <b>consultarServicioProveedor()</b>, buscarCompuestosDisponiblesDeProveedor(), tomarSeleccionCompuestos(), tomarIngresoVueltaCambioNeumatico(), validarCompuestosSeleccionados(), calcularCantidadNeumaticos(), tomarConfirmacion(), generarEstrategiaCompuestos(), <b>notificarMiembrosEscuderia()</b>, buscarContactos(), <b>enviarMail()</b>, <b>enviarSMS()</b>, finCU()'),
    ('InterfazProveedorNeumaticos «boundary»', '', 'obtenerCompuestosDisponibles()'),
    ('InterfazMail «boundary» · InterfazSMS «boundary»', '', 'enviarNotificacion()'),
    ('Calendario', 'anio', 'buscarCircuitosActivos(), buscarGPActual(), esDeEsteAnio()'),
    ('GranPremio', 'fechaInicio, fechaFin', 'esActual(), getNombreCircuito(), obtenerProveedorNeumaticos()'),
    ('ContratoProveedor', 'fechaInicioContrato, fechaFinContrato', 'obtenerProveedor(), sosActual()'),
    ('ProveedorNeumatico', 'codigo, nombre', 'esTuCompuesto(), getNombre()'),
    ('Compuesto', 'codigo, descripcion', 'esTuCodigo()'),
    ('EstrategiaCompuesto', 'fechaCreacion', 'new(), crearDetalle()'),
    ('DetalleEstrategia', 'cantidadSets, nroVueltaParaCambio', 'new()'),
    ('Escuderia', 'nombre', 'buscarContactoPilotos(), buscarContactosMiembrosEquipo(), buscarJefeDeEquipo(), esTuJefeEquipo(), obtenerDatosContactoMiembros(), obtenerPilotos() (y otros de otros casos de uso)'),
    ('Piloto', 'apellido, nombre, fechaNacimiento, numero, mail, telefono, notificacionMail, notificacionSMS', 'getNombre(), getMail(), getTelefono(), validarFormasNotificacion()'),
    ('MiembroEquipo', 'apellido, nombre, mail, telefono, notificacionMail, notificacionSMS', 'esJefeDeEquipo(), esJefeMecanica(), esEstratega(), esTuUsuario(), getMail(), getTelefono(), validarFormasNotificacion()'),
    ('Rol', 'nombre', 'esJefeEquipo(), esJefeMecanica(), esEstratega()'),
    ('Usuario · Sesion', 'nombre, password · fechaHoraInicio, fechaHoraFin', 'getUsuarioLogueado() (Sesion)'),
]
REC_REL = ('Calendario → GranPremio (grandPrix 1..*); GranPremio → ContratoProveedor (1) → ProveedorNeumatico (proveedor 1) → Compuesto (1..*); '
           'EstrategiaCompuesto → GranPremio (1), → Piloto (1) y → DetalleEstrategia (1..*) → Compuesto (1); Escuderia → Piloto (2), → MiembroEquipo (jefeEquipo 1 y miembrosEquipo 1..*); '
           'MiembroEquipo → Rol (1) y → Usuario (1); Sesion → Usuario (1). El gestor conoce a la pantalla, a las entidades que usa y a las tres interfaces.')
REC_DIN = ('<b>La vista dinámica de análisis</b> (también la dio la cátedra) sigue el caso de uso: el gestor busca la escudería del jefe logueado y sus pilotos; busca el GP actual en el Calendario; <i>buscarProveedorGPActual()</i> → GranPremio.<i>obtenerProveedorNeumaticos()</i> → ContratoProveedor.<i>obtenerProveedor()</i> → ProveedorNeumatico.<i>getNombre()</i>; '
           '<i>consultarServicioProveedor()</i> → InterfazProveedorNeumaticos.<i>obtenerCompuestosDisponibles()</i>; <i>buscarCompuestosDisponiblesDeProveedor()</i> con un loop sobre los compuestos (<i>esTuCompuesto()</i>, <i>esTuCodigo()</i>). '
           'Al final, <i>generarEstrategiaCompuestos()</i> (loop de pilotos: <i>new()</i> de EstrategiaCompuesto y, en otro loop, <i>crearDetalle()</i> → <i>new()</i> de DetalleEstrategia); <i>notificarMiembrosEscuderia()</i>, <i>buscarContactos()</i> → Escuderia.<i>obtenerDatosContactoMiembros()</i> (loops de pilotos y de miembros: <i>validarFormasNotificacion()</i>, <i>getMail()</i>, <i>getTelefono()</i>), '
           'y <i>enviarMail()</i> / <i>enviarSMS()</i> → <i>enviarNotificacion()</i> de cada interfaz.')
REC_PISTAS = ('<ul><li><b>Punto 1, Observer:</b> lo que se rediseña es <i>notificarMiembrosEscuderia()</i>, <i>enviarMail()</i> y <i>enviarSMS()</i>. El sujeto es el gestor (o la estrategia generada): implementa <i>«interface» ISujetoEstrategia</i> (<i>suscribir(o), quitar(o), notificar()</i>); '
              'los observadores son <i>InterfazMail</i> e <i>InterfazSMS</i>, que implementan <i>«interface» IObservadorEstrategia</i> con <i>actualizar(contactos, detalleEstrategia)</i>. Después de generar la estrategia, el gestor suscribe a los que correspondan según las formas de notificación activas y llama a <i>notificar()</i>, que recorre los observadores.</li>'
              '<li><b>Punto 2, «interpretar la información independientemente de su formato»:</b> es <b>Adapter</b>. Una <i>«interface» IAdaptadorProveedorNeumaticos</i> con <i>obtenerCompuestosDisponibles(codigoEscuderia, granPremio)</i> que devuelve siempre lo mismo (código de compuesto y vueltas recomendadas); '
              '<i>AdaptadorPirelli</i> arma la fecha aaaa/mm/dd, llama a <i>obtenerCompuestos()</i> y lee el JSON quedándose con los disponibles; <i>AdaptadorMichelin</i> llama a <i>consultarNeumaticos()</i> con el código de GP y el año y separa el String por comas; <i>AdaptadorBridgestone</i> llama a <i>consultarCompuestosCircuito()</i> y recorre la matriz. '
              'El gestor obtiene el adaptador del proveedor del contrato (por ejemplo con una fábrica por nombre) y reemplaza <i>consultarServicioProveedor()</i> y la InterfazProveedorNeumaticos de análisis.</li></ul>'
              '<p>Es el mismo esquema que el práctico de 2026 (Adapter para SENASA y AGIP, Observer para avisar al cliente): mirá los ejemplos de patrones de la parte de Práctico.</p>')


def recuperatorio_html(tabla_cu):
    clases = ('<table class="clases" style="width:100%"><thead><tr><th>Clase</th><th>Atributos</th><th>Métodos</th></tr></thead><tbody>'
              + ''.join(f'<tr><td>{c}</td><td>{a}</td><td>{m}</td></tr>' for c, a, m in REC_CLASES) + '</tbody></table>')
    return f"""<h2>Recuperatorio del 3º parcial · 16/12/2025 · Fórmula 1</h2>
    <p><b>Se pide al estudiante que lea y analice atentamente la situación planteada y en base a ello rediseñe la realización de caso de uso de análisis presentada aplicando los patrones de diseño adecuados a cada situación</b>, para resolver las siguientes problemáticas de diseño:</p>
    <ol><li>Utilizando el <b>patrón Observer</b>, diseñar una manera modificable de <b>informar a los miembros de la escudería cuando se genera una nueva estrategia de compuestos</b>. Modelar la dinámica relacionada al escenario del caso de uso descripto.</li>
    <li>Resolver la problemática de <b>consulta de disponibilidad de compuestos a los distintos proveedores de neumáticos</b>, asegurando que será posible interpretar la información independientemente de su formato. Modelar la dinámica relacionada al caso de uso descripto. <i>(Acá no dice qué patrón: hay que elegirlo.)</i></li></ol>
    <table><tr><th>Consigna (para los puntos 1 y 2)</th><th>Punto 1</th><th>Punto 2</th></tr>
    <tr><td style="text-align:left">A. La <b>vista de diseño de la estructura</b>: diagrama de clases con la signatura completa de los métodos y la especificación completa de los atributos, con el rediseño resultante de aplicar el patrón</td><td>10</td><td>15</td></tr>
    <tr><td style="text-align:left">B. La <b>vista dinámica</b>: diagrama de secuencia con el comportamiento resultante del rediseño</td><td>10</td><td>15</td></tr>
    <tr><td style="text-align:left">C. La <b>especificación del comportamiento</b> de los métodos usados en la dinámica, en texto o pseudocódigo</td><td>5</td><td>5</td></tr>
    <tr><th style="text-align:right">Total por patrón (parte 2, práctico: 60)</th><th>25</th><th>35</th></tr></table>
    <h3>El dominio</h3>
    <p>Es el sistema de gestión de la Fórmula 1 que se usa en la materia (calendario, campeonatos, escuderías y pilotos, neumáticos, traslados y contenedores). La hoja con la descripción del dominio no está en las fotos; lo que se ve: las escuderías consultan la disponibilidad de compuestos de neumáticos para un Gran Premio en particular y, con esa disponibilidad, generan su estrategia para la carrera seleccionando los neumáticos y las vueltas previstas para los cambios, lo que gestiona y registra el sistema.</p>
    <p><b>Objetivo del producto:</b> gestionar el calendario de carreras, el campeonato de constructores y el campeonato de pilotos, así como incorporar la definición de estrategias de carrera, lo que implica seleccionar los compuestos de neumáticos a utilizar en cada Gran Premio considerando factores como las condiciones climáticas, el tipo de circuito y las características del monoplaza. '
    '<b>Alcances:</b> gestión del calendario de carreras; administración de escuderías y pilotos; administración de neumáticos y proveedores de neumáticos; administración de usuarios; gestión de órdenes de traslado; administración de contenedores; reportes de campeonatos y logística de contenedores; gestión de estrategias de uso de neumáticos para carrera. <b>No contempla:</b> contratos de los circuitos ni paquetes de mejoras.</p>
    <h3>El caso de uso</h3>{tabla_cu}
    <h3>La realización de análisis que dio la cátedra (vista de estructura)</h3>
    <p>Las clases, con lo que se lee en la foto (en negrita, los métodos que se rediseñan):</p>{clases}
    <p><b>Relaciones:</b> {REC_RELACIONES}</p><p>{REC_DIN}</p>
    <h3>Cómo encararlo</h3>{REC_PISTAS}"""


REC_RELACIONES = REC_REL


# ───────────── 3º parcial 07/11/2026 · Tema 1: la realización de análisis que da la cátedra (hojas 7 a 10) ─────────────
# Pasada de las fotos de un parcial corregido que circuló en el grupo (no se publican: tienen la resolución y la nota
# de otro alumno). Lo que se rediseña va en negrita.
T1_CLASES = [
    ('PantallaRegistrarPagoCuota «boundary»', 'btnConfirmar, gridCuotas, gridPrestamosActivos, lblCuotas, lblPrestamosActivos, textAreaMensajeConfirmacion',
     'habilitarVentana(), mostrarCuotas(), mostrarPrestamosActivos(), mostrarTotalAPagar(), opcRegistrarPagoCuotaPrestamo(), pedirConfirmacion(), pedirSeleccionCuota(), pedirSeleccionPrestamosActivos(), tomarConfirmacion(), tomarSeleccionCuota(), tomarSeleccionPrestamo()'),
    ('GestorRegistrarPagoCuota «control»', 'clienteLogueado, codigoPagoEnteExterno, cuotaSeleccionada, diasRetraso, dniClienteLogueado, emailCliente, estadoFinalizado, estadoPagada, fechaActual, formaNotificacionCliente, montoAAbonar, montoCuota, montoFijoRecargo, porcentajeRecargo, prestamoSeleccionado',
     'buscarClienteLogueado(), buscarCuotasDelPrestamo(), buscarEstadoPagada(), buscarPrestamosActivos(), calcularDiasAtraso(), <b>calcularMontoAAbonar()</b>, <b>calcularRecargoAplicable()</b>, determinarEstadoPrestamo(), finCU(), getFechaActual(), <b>obtenerCodigoPagoEnteExterno()</b>, ordenarCuotasPorFechaVencimiento(), pagarCuota(), registrarPagoCuota(), registrarPagoCuotaPrestamo(), tomarConfirmacion(), tomarSeleccionCuota(), tomarSeleccionPrestamo(), validarEstadoCuota(), validarPrestamoEnteExterno()'),
    ('InterfazCentralDeudores «boundary»', '—', '<b>obtenerCodigoPago()</b>'),
    ('Sesion', 'fechaHoraFin, fechaHoraInicio', 'getUsuario()'),
    ('Usuario', 'contraseña, nombreUsuario', '—'),
    ('Cliente', 'apellido, dni, email, formaNotificacion, nombre, telefono', 'buscarPrestamosActivos(), esTuUsuario(), getCorreo(), getDNI(), getFormaNotificacion(), getTelefono()'),
    ('Prestamo', 'enteExterno, fechaHoraAcreditacion, fechaHoraSolicitud, montoOtorgado, nro, saldoPendiente, tasaInteres',
     'calcularSaldoPendiente(), contarCantidadCuotas(), estasActivo(), getCuota(), getFechaHoraAcreditacion(), getMontoOtorgado(), getNumero(), getSaldoPendiente(), obtenerEnteCobroExterno(), <b>obtenerParametrosMora()</b>, pagarCuota(), setSaldoPendiente(), validarCuotasRestantes(), validarEstadoCuotaAPagar()'),
    ('TipoPrestamo', 'cantidadCuotasHabilitadas, descripcion, nombre, tasaInteres', '<b>obtenerParametrosMora()</b>'),
    ('DefinicionMora', 'descripcion, montoFijoRecargo, porcentajeRecargo', 'getMontoFijoRecargo(), getPorcentajeRecargo()'),
    ('Cuota', 'diasAtraso, fechaVencimiento, montoBase, nro', 'anular(), estasVencida(), getEstado(), getFechaVencimiento(), getMonto(), getNumero(), marcarIncobrable(), new(), pagar(), programar(), setEstado(), vencer()'),
    ('CambioEstado', 'fechaHoraFin, fechaHoraInicio', 'estasActivo(), sosActual()'),
    ('Estado', 'activo, ambito, descripcion, nombre', 'getNombre(), sosActivo(), sosAlDia(), sosAmbitoCuota(), sosEnMora(), sosPagada(), sosVencida()')]
T1_REL = ('Sesion → Usuario (usuario, 1); Cliente → Usuario (usuario, 1); Cliente → Prestamo (prestamo, 0..*); Prestamo → TipoPrestamo (tipoPrestamo, 1); '
          'TipoPrestamo → DefinicionMora (definicionMora, 1); Prestamo ◇→ Cuota (cuota, 1..*, agregación); Prestamo → CambioEstado (cambioEstado, 1..*); '
          'CambioEstado → Estado (estado, 1); Cuota → Estado (estado, 1). El gestor depende (línea punteada) de Sesion, Cliente, Prestamo, DefinicionMora, Estado e '
          'InterfazCentralDeudores, y la pantalla y el gestor se conocen entre sí.')
T1_DIN = [
    ('1 y 2', 'Cliente → Pantalla: <i>opcRegistrarPagoCuotaPrestamo()</i>; Pantalla: <i>habilitarVentana()</i>; Pantalla → Gestor: <i>registrarPagoCuotaPrestamo()</i>. '
              'Gestor: <i>buscarClienteLogueado()</i> → actual:Sesion <i>getUsuario()</i> → :Cliente <i>*esTuUsuario()</i>. Gestor: <i>buscarPrestamosActivos()</i> → logueado:Cliente <i>buscarPrestamosActivos()</i>; '
              '<b>loop</b> [mientras existan préstamos]: :Prestamo <i>estasActivo()</i> → :CambioEstado <i>*sosActual()</i>, cEstadoActual:CambioEstado <i>estasActivo()</i> → :Estado <i>sosActivo()</i>; '
              ':Prestamo <i>getNumero()</i>, <i>getSaldoPendiente()</i>, <i>contarCantidadCuotas()</i>. Gestor → Pantalla: <i>mostrarPrestamosActivos()</i>, <i>pedirSeleccionPrestamosActivos()</i>.'),
    ('3 a 5', 'Cliente → Pantalla → Gestor: <i>tomarSeleccionPrestamo()</i>. Gestor: <i>buscarCuotasDelPrestamo()</i> → seleccionado:Prestamo <i>getCuota()</i>; <b>loop</b> [mientras existan cuotas]: '
              ':Cuota <i>getNumero()</i>, <i>getFechaVencimiento()</i>, <i>getMonto()</i>. Gestor: <i>ordenarCuotasPorFechaVencimiento()</i>; Gestor → Pantalla: <i>mostrarCuotas()</i>, <i>pedirSeleccionCuota()</i>.'),
    ('6 y 7', 'Cliente → Pantalla → Gestor: <i>tomarSeleccionCuota()</i>. Gestor: <i>validarEstadoCuota()</i> → seleccionado:Prestamo <i>validarEstadoCuotaAPagar()</i> → seleccionada:Cuota <i>getEstado()</i> → '
              'estadoDeCuota:Estado <i>getNombre()</i>. Gestor: <i>validarPrestamoEnteExterno()</i> → seleccionado:Prestamo <i>obtenerEnteCobroExterno()</i>.'),
    ('8 · <b>Adapter</b>', 'Gestor: <b><i>obtenerCodigoPagoEnteExterno()</i></b> (el método de enganche) → logueado:Cliente <i>getDNI()</i>; seleccionado:Prestamo <i>getFechaHoraAcreditacion()</i>, <i>getMontoOtorgado()</i>; '
              ':InterfazCentralDeudores <b><i>obtenerCodigoPago()</i></b> → SENASA (actor) <i>consultarDeuda()</i>.'),
    ('9 · <b>Strategy</b>', 'Gestor: <b><i>calcularMontoAAbonar()</i></b>; <i>getFechaActual()</i>; → seleccionado:Prestamo <i>obtenerParametrosMora()</i> → delPrestamo:TipoPrestamo <i>obtenerParametrosMora()</i> → '
              'df:DefinicionMora <i>getPorcentajeRecargo()</i>, <i>getMontoFijoRecargo()</i>. Gestor: <i>calcularDiasAtraso()</i>, <b><i>calcularRecargoAplicable()</i></b>; Gestor → Pantalla: <i>mostrarTotalAPagar()</i>.'),
    ('10 y 11', 'Gestor → Pantalla: <i>pedirConfirmacion()</i>; Cliente → Pantalla → Gestor: <i>tomarConfirmacion()</i>.'),
    ('12', 'Gestor: <i>registrarPagoCuota()</i> → caso de uso «Registrar pago» con una flecha «include».'),
    ('13', 'Gestor: <i>pagarCuota()</i>, <i>buscarEstadoPagada()</i>; <b>loop</b> [mientras existan estados]: :Estado <i>sosAmbitoCuota()</i>, <i>sosPagada()</i>. Gestor → seleccionado:Prestamo <i>pagarCuota()</i> → '
           'seleccionada:Cuota <i>pagar()</i> → <i>setEstado()</i>; el préstamo: <i>calcularSaldoPendiente()</i>, <i>setSaldoPendiente()</i>.'),
    ('14', 'Gestor: <i>determinarEstadoPrestamo()</i> → seleccionado:Prestamo <i>validarCuotasRestantes()</i>; <b>loop</b> [mientras existan cuotas]: :Cuota <i>estasVencida()</i> → :Estado <i>sosVencida()</i>. Gestor: <i>finCU()</i>.')]
T1_ESQUELETO = ('<ul><li><b>Estructura del Adapter:</b> GestorRegistrarPagoCuota «control» usa la interfaz <b>IAdaptadorCentralDeudores</b> «interface»; '
                '<b>AdaptadorSENASA</b> y <b>AdaptadorAGIP</b> la implementan y cada uno conoce a su servicio, <b>ServicioSENASA</b> y <b>ServicioAGIP</b> (los adaptables). '
                'También están Prestamo y Cliente (prestamo, 0..*), que el gestor ya conoce.</li>'
                '<li><b>Estructura del Strategy:</b> GestorRegistrarPagoCuota «control» usa la interfaz <b>IEstrategiaCalculoMora</b> «interface»; '
                '<b>EstrategiaCalculoPorcentual</b> y <b>EstrategiaCalculoFijo</b> «estrategia» la implementan; la porcentual conoce a <b>DefinicionMora</b>. '
                'Siguen Prestamo → TipoPrestamo (tipoPrestamo, 1) → DefinicionMora (definicionMora, 1).</li></ul>'
                '<p>Las cajas vienen vacías: hay que completarlas con los atributos y la <b>signatura completa</b> de los métodos (parámetros con su tipo y el tipo de retorno), como pide la consigna A.</p>')
T1_CORRIGE = ('<ul><li><b>«No respeta interfaz»</b> (en los dos patrones): cada clase que implementa la interfaz tiene que tener <b>exactamente la misma firma</b>: el mismo nombre, los mismos parámetros y el mismo retorno. '
              'Si una estrategia o un adaptador necesita otra cosa, se le da al crearlo o lo busca él, pero la operación de la interfaz no cambia.</li>'
              '<li><b>Adapter · «Los parámetros no corresponden»</b>: el gestor llama a la operación de la interfaz con los datos que pide la interfaz; cada adaptador los traduce a lo que pide su servicio '
              '(SENASA: DNI y fecha y hora, devuelve JSON, se filtra por empresa y monto; AGIP: DNI y código de empresa, devuelve XML, se filtra por fecha y monto). Los dos devuelven el código de pago.</li>'
              '<li><b>Adapter · «Debería ser un Adaptable»</b>: los servicios externos son los <b>adaptables</b>; el gestor no les habla, les habla el adaptador. La boundary InterfazCentralDeudores del análisis la reemplaza la interfaz del adaptador.</li>'
              '<li><b>Strategy · «¿De dónde saca el recargo?»</b>: la estrategia tiene que tener de dónde sacar el porcentaje o el monto fijo: se lo pasan o conoce a la DefinicionMora.</li>'
              '<li><b>Strategy · «¿Cómo sabe qué estrategia usar?» y «No es responsabilidad del Gestor»</b>: tiene que quedar a la vista quién elige y crea la estrategia concreta y en función de qué (la definición de mora del tipo de préstamo), sin que el gestor haga el cálculo.</li>'
              '<li><b>Strategy · «¿Es parte de la estrategia?»</b>: en la estrategia va solo lo que cambia entre un cálculo y otro (el recargo); lo que es igual para los dos, como los días de atraso, queda afuera.</li>'
              '<li><b>Teórico · «Incompleto»</b>: no alcanza con nombrar el patrón o el enfoque; la consigna pide justificar con los principios de diseño y explicar el impacto en la arquitectura.</li></ul>'
              '<p>La dinámica (el diagrama de secuencia) es lo que más vale: 16 de 35 puntos en el Adapter y 12 de 25 en el Strategy.</p>')


def tema1_analisis_html():
    clases = ('<table class="clases" style="width:100%"><thead><tr><th>Clase</th><th>Atributos</th><th>Métodos</th></tr></thead><tbody>'
              + ''.join(f'<tr><td>{c}</td><td>{a}</td><td>{m}</td></tr>' for c, a, m in T1_CLASES) + '</tbody></table>')
    din = ('<table class="clases" style="width:100%"><thead><tr><th>Paso del CU</th><th>Mensajes</th></tr></thead><tbody>'
           + ''.join(f'<tr><td>{p}</td><td>{m}</td></tr>' for p, m in T1_DIN) + '</tbody></table>')
    return f"""<h3>La realización de análisis que da la cátedra (hojas 7 a 9)</h3>
    <p>Es la del escenario de este tema: «Registrar pago de cuota de un préstamo en mora» (cuota vencida, recargo porcentual, cobro por ente externo SENASA). Lo que se rediseña con cada patrón va en negrita.</p>
    <h4>Vista estática</h4>{clases}<p><b>Relaciones:</b> {T1_REL}</p>
    <h4>Vista dinámica, por paso del caso de uso</h4>
    <p>Líneas de vida: Cliente, PantallaRegistrarPagoCuota, GestorRegistrarPagoCuota, actual:Sesion, :Cliente, logueado:Cliente, :Prestamo, :CambioEstado, cEstadoActual:CambioEstado, :Estado, seleccionado:Prestamo, :Cuota, seleccionada:Cuota, estadoDeCuota:Estado, delPrestamo:TipoPrestamo, df:DefinicionMora, el caso de uso «Registrar pago», :Estado, :InterfazCentralDeudores y SENASA (actor).</p>{din}
    <h3>La hoja 10: la estructura de cada patrón, para completar</h3>{T1_ESQUELETO}
    <h3>Lo que marcó la cátedra al corregir este tema</h3>
    <div class="resp"><p>De un parcial corregido que circuló en el grupo (sin la resolución ni los datos del alumno): las marcas en rojo dicen qué se descuenta.</p>{T1_CORRIGE}</div>"""
