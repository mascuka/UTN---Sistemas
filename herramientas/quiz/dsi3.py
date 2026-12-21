#!/usr/bin/env python3
"""Diseño de Sistemas de Información (DSI) · 3º parcial: quiz y preguntero del teórico.

El 3º parcial es la unidad 2 en su parte de diseño: principios de diseño orientado a objetos, patrones de diseño (Gamma) y
diseño de persistencia. La teoría son preguntas de desarrollo (y una de modelar con un diagrama de clases) y el práctico es
rediseñar la realización de análisis de un caso de uso con dos patrones (desde noviembre de 2025 se toman State, Strategy,
Observer, Adapter e Iterator).

Arma:
- quiz/dsi-3er-parcial.json   opción múltiple (una o varias correctas), por tema.
- material/diseno-de-sistemas-de-informacion/p3/teorico/preguntas-del-teorico-resueltas.pdf
      todas las preguntas de desarrollo de los parciales de 2023, 2025 y 2026, de parciales del programa anterior y del
      preguntero de la cátedra, sin repetir, con respuesta (las de 2025 y 2026 usan las respuestas de dsi3_teorico.py).

Desde la raíz:
  python3 herramientas/quiz/dsi3.py          (el quiz)
  python3 herramientas/quiz/dsi3.py --pdf    (además, el preguntero; necesita Chromium y pymupdf)
"""
import argparse, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import una, varias, PRAC, html_a_pdf, RAIZ   # noqa: E402
import aco_parciales_2023 as A                        # noqa: E402
import dsi1_parciales as P1                           # noqa: E402
import dsi3_teorico as T                              # noqa: E402
from dsi_diagramas import clases                      # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p3')

# De dónde sale cada pregunta
N23A, N23B = '3º parcial 30/10/2023 (3K5, turno noche, tema 1)', '3º parcial 30/10/2023 (3K5, turno noche, tema 2)'
M23A, M23B = '3º parcial 2023 (turno mañana, tema 1)', '3º parcial 2023 (turno mañana, tema 2)'
N25A, N25B = '3º parcial 27/10/2025 (3K5A, tema 1)', '3º parcial 27/10/2025 (3K5A, tema 2)'
P25_1, P25_2, P25_3, P25_TM = '3º parcial 2025 (tema 1)', '3º parcial 2025 (tema 2)', '3º parcial 2025 (tema 3)', '3º parcial 2025 (turno mañana)'
P26A, P26B, P26C = '3º parcial 07/11/2026 (tema A)', '3º parcial 07/11/2026 (tema B)', '3º parcial 07/11/2026 (tema C)'
VIEJO = 'Parcial del programa anterior'
PREG = 'Preguntero de la cátedra'

# ───────────────────────── Quiz ─────────────────────────
DISENO = [
    una('¿Qué es el diseño en el desarrollo de software?',
        ['*El proceso iterativo en el que se aplican técnicas y principios para definir el sistema con el detalle suficiente para construirlo, teniendo en cuenta las restricciones.',
         'Describir el problema en el lenguaje del usuario, sin pensar en la tecnología.', 'Escribir el código y probarlo.', 'Elegir el lenguaje de programación.'],
        'El análisis dice <i>qué</i> hace el sistema; el diseño, <i>cómo</i>: pasa del modelo conceptual a un plano de la implementación, más formal y específico de una tecnología.', M23B),
    varias('¿Qué se diseña en un proyecto de un sistema de información?',
           ['*La arquitectura (componentes, distribución, tecnologías).', '*Los datos (las estructuras persistentes).', '*Los procesos o componentes (clases, métodos, algoritmos).',
            '*La interfaz y la experiencia de usuario (pantallas, entradas y salidas).', 'El plan de negocios de la empresa.'],
        'Se diseñan arquitectura, datos, procesos (componentes), interfaz o experiencia de usuario y los procedimientos manuales. El negocio no se diseña: es el contexto.', PREG),
    una('¿Qué diferencia hay entre diseñar la arquitectura y hacer el diseño detallado?',
        ['*La arquitectura decide la estructura global (componentes, cómo se comunican, distribución, tecnologías) y el detallado define clases, signaturas y algoritmos dentro de cada componente.',
         'Son lo mismo con distinto nombre.', 'El diseño detallado se hace antes que la arquitectura.', 'La arquitectura solo existe en sistemas distribuidos.'],
        'La arquitectura son las decisiones tempranas y caras de cambiar (las toma el arquitecto); el detallado trabaja adentro de cada componente, respetando esas decisiones.', M23B),
    varias('¿Qué enunciados de SOLID son correctos?',
           ['*SRP: una clase debería tener una sola razón para cambiar.', '*OCP: abierta a la extensión, cerrada a la modificación.',
            'LSP: una subclase puede cambiar el contrato del padre si lo documenta.', '*ISP: ningún cliente debería depender de métodos que no usa.',
            'DIP: los módulos de alto nivel dependen de los de bajo nivel.'],
        'Liskov pide que la subclase se pueda usar donde va el padre sin romper nada (no puede cambiar el contrato). DIP dice lo contrario a la última: los dos dependen de abstracciones.', PREG),
    una('¿Qué dice la ley de Demeter (principio del menor conocimiento)?',
        ['*Que un método solo le hable a sus «amigos inmediatos»: el propio objeto, sus parámetros, los objetos que crea y sus atributos; no a los objetos que le devuelven otros.',
         'Que una clase no tenga más de siete métodos.', 'Que toda clase herede de una clase abstracta.', 'Que no se repita código.'],
        'Evita cadenas como <i>a.getB().getC().hacer()</i>: cada objeto conoce poco de la estructura de los demás y baja el acoplamiento.', N23A),
    una('¿Qué propone «Tell, don\'t ask» (pedir, no preguntar)?',
        ['*Pedirle al objeto que haga la tarea con sus datos, en vez de pedirle los datos y decidir afuera.', 'Preguntar siempre antes de modificar un objeto.',
         'Que los objetos no tengan métodos get.', 'Que el gestor haga todo el trabajo.'],
        'La lógica queda junto a los datos que usa (alta cohesión) y el que pide no depende de la estructura interna del otro.', PREG),
    varias('¿Qué principios ayudan a bajar el acoplamiento?',
           ['*Inversión de dependencias (depender de abstracciones).', '*Ley de Demeter.', '*Programar hacia la interfaz, no hacia la implementación.',
            '*Principio de Hollywood («no nos llames, nosotros te llamamos»).', 'Heredar siempre que dos clases se parezcan.'],
        'Todos hacen que un módulo conozca menos de los otros. La herencia, en cambio, es el acoplamiento más fuerte: por eso se favorece la composición.', N23A),
    varias('¿Qué principios están ligados a la cohesión?',
           ['*Responsabilidad única (SRP).', '*Separación de intereses.', '*Tell, don\'t ask.', 'Ley de Demeter.', 'Inversión de dependencias.'],
        'Cohesión es cuánto tienen que ver entre sí las responsabilidades de un módulo: SRP, separación de intereses y Tell, don\'t ask la suben. Demeter e inversión de dependencias apuntan al acoplamiento.', N23B),
    una('<i>PlazoFijo</i> hereda de <i>CuentaBancaria</i> y redefine <i>retirar()</i> para que lance una excepción. ¿Qué principio rompe?',
        ['*Sustitución de Liskov.', 'Segregación de interfaces.', 'No te repitas (DRY).', 'Ley de Demeter.'],
        'Quien usa una CuentaBancaria espera poder retirar: la subclase no es sustituible por el padre porque cambia el contrato.', P25_3),
    una('Un sistema define <i>IPersistible</i>, <i>IReadable</i>, <i>IWritable</i> e <i>ITransactional</i>, y cada clase implementa solo las que necesita. ¿Qué principio aplica?',
        ['*Segregación de interfaces (ISP).', 'Responsabilidad única aplicada a la base de datos.', 'Sustitución de Liskov.', 'Ninguno: conviene una sola interfaz.'],
        'Interfaces chicas y cohesivas: nadie implementa métodos que no usa ni depende de ellos.', P25_2),
    una('¿Qué significa «programar hacia la interfaz, no hacia la implementación»?',
        ['*Que variables, parámetros y atributos se declaren con un tipo abstracto (interfaz o clase abstracta) y el código dependa de esa abstracción, no de una clase concreta.',
         'Que primero se diseñen las pantallas.', 'Que toda clase tenga una interfaz con los mismos métodos.', 'Que no se usen clases abstractas.'],
        'Así se puede cambiar la clase concreta sin tocar al que la usa. Se ve en Strategy, State, Observer, Iterator y Adapter: el cliente conoce solo la interfaz.', N23A),
    varias('Herencia y composición como mecanismos de reutilización:',
           ['*La herencia es reutilización de caja blanca: la subclase ve el interior del padre.', '*La composición es de caja negra y la pieza se puede cambiar en tiempo de ejecución.',
            'La herencia se define en tiempo de ejecución.', '*Un cambio en la superclase puede romper a todas las subclases.'],
        'La herencia se fija al compilar y acopla fuerte; la composición (con delegación) depende solo de la interfaz del otro objeto. De ahí «favorecer la composición sobre la herencia».', PREG),
    una('¿Qué es la delegación?',
        ['*Que un objeto que recibe un pedido se lo pase a otro objeto que lo resuelve, en lugar de hacerlo él o de heredar ese comportamiento.',
         'Que una clase herede los métodos del padre.', 'Que el gestor le pida datos a cada entidad.', 'Que dos objetos se manden mensajes cualquiera.'],
        'Es la forma de lograr con composición lo que se lograría con herencia: el contexto de State le delega al estado actual; el de Strategy, a la estrategia. La colaboración es más general: cualquier pedido entre objetos, sin traspasar la responsabilidad.', N23B),
    una('Las clases solo comparten un contrato (los mismos métodos), pero no estado ni código. ¿Qué relación conviene?',
        ['*Realización de una interfaz.', 'Generalización con una superclase concreta.', 'Agregación.', 'Una dependencia.'],
        'Si no hay nada en común para heredar, la interfaz alcanza y deja libre la herencia.', P25_3),
    una('Las clases son «tipos de» algo y comparten atributos y comportamiento. ¿Qué relación conviene?',
        ['*Generalización (una superclase, en general abstracta).', 'Realización de una interfaz vacía.', 'Composición.', 'Asociación con multiplicidad 0..*.'],
        'Es una relación es-un con código común: va en la superclase y cada subclase redefine lo propio.', P25_2),
    una('¿Qué distingue a la composición de la agregación?',
        ['*En la composición la parte no existe sin el todo (el todo maneja su ciclo de vida); en la agregación la parte puede existir sola o estar en varios todos.',
         'La agregación es más fuerte que la composición.', 'En UML se dibujan igual.', 'La composición es una forma de herencia.'],
        'Composición: rombo lleno (factura y sus renglones). Agregación: rombo vacío (equipo y jugadores).', VIEJO),
]

GAMMA = [
    una('¿Qué es un patrón de diseño?',
        ['*La descripción de un problema que se repite y del núcleo de su solución, para poder usarla muchas veces.', 'Un algoritmo listo para copiar y pegar.',
         'Una librería de clases.', 'Un estilo arquitectónico como capas o microservicios.'],
        'Un patrón se adapta a cada caso: no es código. Los estilos arquitectónicos trabajan a nivel de todo el sistema; los patrones de diseño refinan un subsistema o componente.', PREG),
    varias('¿Cuáles son los elementos esenciales de un patrón?',
           ['*El nombre.', '*El problema (cuándo se aplica).', '*La solución (elementos, relaciones, responsabilidades).', '*Las consecuencias.', 'El lenguaje de programación.'],
        'Nombre, problema, solución y consecuencias. La plantilla completa agrega propósito, motivación, aplicabilidad, estructura, participantes, colaboraciones e implementación.', PREG),
    una('¿Cómo clasifica Gamma a los patrones según su propósito?',
        ['*De creación, de estructura y de comportamiento.', 'De análisis, de diseño y de implementación.', 'De capas, de microservicios y de eventos.', 'Simples, compuestos y abstractos.'],
        'Y según su ámbito: de clase (con herencia, en compilación) o de objeto (con composición, en ejecución).', PREG),
    varias('¿Qué clasificaciones son correctas?',
           ['*State, Strategy, Observer, Iterator y Template Method son de comportamiento.', '*Adapter, Composite y Facade son estructurales.',
            'Singleton es estructural.', '*Builder, Factory Method y Abstract Factory son de creación.'],
        'Singleton es de creación: asegura una única instancia.', PREG),
    una('Según Gamma, los patrones ayudan a «encontrar objetos». ¿Qué quiere decir?',
        ['*Que ayudan a identificar abstracciones que no están en el dominio, como un estado, una estrategia o un iterador, y que hacen flexible el diseño.',
         'Que buscan objetos en la base de datos.', 'Que reemplazan al modelo de dominio.', 'Que encuentran errores en el código.'],
        'Modelar solo el mundo real no alcanza: muchas clases del diseño (el estado de State, la estrategia de Strategy) aparecen al aplicar un patrón.', M23A),
    una('¿Qué significa «diseñar para el cambio»?',
        ['*Anticiparse a nuevos requisitos para que el sistema evolucione sin rediseños grandes, evitando las causas de rediseño (crear objetos con su clase concreta, dependencias de plataforma, acoplamiento fuerte, extender solo con herencia…).',
         'Cambiar el diseño en cada iteración.', 'Hacer el diseño después de programar.', 'Que el usuario pueda cambiar los colores.'],
        'Cada patrón deja variar algo sin tocar lo demás: State el comportamiento por estado, Strategy el algoritmo, Observer quién se entera, Adapter el servicio externo.', M23A),
    varias('¿En qué patrones la delegación es central?',
           ['*State: el contexto le delega al estado actual.', '*Strategy: el contexto le delega el algoritmo a la estrategia.', '*Adapter de objetos: el adaptador le delega al adaptado.',
            'Singleton: delega en la única instancia.'],
        'Singleton no delega: solo controla que haya una instancia. Iterator también usa delegación (el agregado le pasa el recorrido al iterador).', PREG),
    una('¿Qué distingue a un patrón de ámbito de clase de uno de objeto?',
        ['*El de clase resuelve con herencia, fijado al compilar (Template Method, Adapter de clases); el de objeto, con composición, y se puede cambiar en ejecución.',
         'Los de clase solo tienen una clase.', 'Los de objeto no usan interfaces.', 'No hay diferencia.'],
        'La mayoría son de objeto, en línea con «favorecer la composición sobre la herencia».', PREG),
]

PATRONES = [
    una('Desde noviembre de 2025, ¿qué patrones toma la cátedra?',
        ['*State, Strategy, Observer, Adapter e Iterator.', 'Los 23 de Gamma.', 'Solo State y Strategy.', 'Singleton, Builder y Factory Method.'],
        'Lo dice la filmina «Patrones que se pueden evaluar desde noviembre de 2025». Template Method, Singleton y los demás pueden aparecer en el teórico de años anteriores.', PRAC),
    una('¿Cuál es el propósito de State?',
        ['*Que un objeto cambie su comportamiento cuando cambia su estado interno, como si cambiara de clase.', 'Guardar el estado de un objeto para restaurarlo después.',
         'Notificar a otros objetos cuando cambia el estado.', 'Recorrer los estados de una máquina.'],
        'Cada estado es una clase con el comportamiento que corresponde; el contexto le delega a su estado actual. Guardar y restaurar es Memento; notificar, Observer.', N25A),
    varias('En State, ¿qué es correcto?',
           ['*El contexto guarda una referencia a su estado actual y le delega.', '*Hay un Estado abstracto (o interfaz) con un método por cada evento de la máquina de estados.',
            '*Cada estado concreto redefine solo lo que le corresponde y crea el estado siguiente.', 'El contexto conserva un switch con todos los estados.'],
        'El patrón elimina justamente los condicionales por estado del contexto: el comportamiento queda repartido en los estados (encapsulado).', N25A),
    una('¿En qué se diferencian State y Strategy?',
        ['*Los dos delegan en un objeto intercambiable, pero en State los mismos estados deciden el cambio según la situación y en Strategy la estrategia la elige el cliente (o el gestor).',
         'State es de creación y Strategy de comportamiento.', 'Strategy no usa interfaces.', 'Son el mismo patrón.'],
        'La estructura es casi igual; cambia la intención: State modela el ciclo de vida de un objeto, Strategy una familia de algoritmos.', VIEJO),
    varias('¿Qué principios aplica Observer?',
           ['*Abierto/cerrado: un interesado nuevo no modifica al sujeto.', '*Inversión de dependencias: el sujeto conoce solo la interfaz del observador.',
            '*Responsabilidad única: el sujeto hace lo suyo y avisa; cada observador sabe qué hacer.', 'Viola Liskov porque los observadores son distintos.'],
        'El acoplamiento es abstracto: el sujeto no sabe quiénes son sus observadores, solo que entienden <i>actualizar()</i>.', N23B),
    una('Observer: ¿qué diferencia hay entre push y pull?',
        ['*En push el sujeto manda los datos en <i>actualizar(datos)</i>; en pull solo avisa y el observador le pide al sujeto lo que necesita.',
         'Push es sincrónico y pull asincrónico.', 'En pull no hay suscripción.', 'Push usa herencia y pull composición.'],
        'En los prácticos de la cátedra se usa casi siempre push: el gestor pasa en <i>actualizar()</i> los datos del mensaje.', PRAC),
    una('En un práctico de Observer, ¿quién suele ser el sujeto concreto?',
        ['*El gestor del caso de uso, que implementa la interfaz del sujeto (suscribir, quitar, notificar); los observadores son las interfaces de mail, SMS, WhatsApp o pantallas.',
         'La entidad más importante del dominio.', 'El actor principal.', 'La base de datos.'],
        'Así lo resuelve la cátedra (Frigorífico, Publicidad Multipunto). A veces el sujeto puede ser la entidad que cambia (la nota de Publicidad Multipunto lo menciona).', PRAC),
    una('¿Cuál es el propósito de Adapter?',
        ['*Convertir la interfaz de una clase en la que espera el cliente, para que trabajen juntas clases con interfaces incompatibles.', 'Agregarle responsabilidades a un objeto.',
         'Ofrecer una interfaz única a un subsistema.', 'Crear objetos sin decir su clase.'],
        'Agregar responsabilidades es Decorator y la interfaz única es Facade.', P26B),
    varias('Adapter en el práctico (varios servicios externos con distinto formato):',
           ['*Una interfaz de adaptador con la misma firma para todos.', '*Un adaptador concreto por cada servicio externo.',
            '*El adaptador transforma la respuesta (JSON o XML, fechas, orden) a lo que necesita el gestor.', 'El gestor llama directo a cada servicio externo.'],
        'El gestor conoce solo la interfaz; si mañana hay otro servicio, se agrega otro adaptador sin tocarlo.', PRAC),
    una('¿Cuál es el propósito de Iterator?',
        ['*Acceder en orden a los elementos de un agregado sin exponer cómo están guardados.', 'Repetir un algoritmo varias veces.', 'Ordenar una colección.', 'Crear colecciones.'],
        'Cada iterador guarda su posición, así que puede haber varios recorridos a la vez y distintas formas de recorrer.', P25_1),
    varias('¿Qué métodos tiene el iterador en la forma de la cátedra?',
           ['*primero()', '*siguiente()', '*haTerminado()', '*actual()', 'ordenar()'],
        'El agregado tiene <i>crearIterador(elementos)</i>; el loop es <i>primero()</i> y, mientras no <i>haTerminado()</i>, <i>actual()</i> … <i>siguiente()</i>.', PRAC),
    una('¿Cuál es el propósito de Strategy?',
        ['*Definir una familia de algoritmos, encapsular cada uno y hacerlos intercambiables, para que varíen sin cambiar a quien los usa.',
         'Elegir el estado siguiente de un objeto.', 'Dar una interfaz común a servicios externos.', 'Definir el esqueleto de un algoritmo en una superclase.'],
        'El esqueleto en una superclase es Template Method (herencia); Strategy lo resuelve con composición.', VIEJO),
    una('¿Qué hace Template Method?',
        ['*Define el esqueleto de un algoritmo en una superclase y deja que las subclases redefinan algunos pasos sin cambiar la estructura.',
         'Crea objetos a partir de una plantilla.', 'Hace intercambiables los algoritmos en ejecución.', 'Copia un objeto.'],
        'La superclase llama a los pasos de las subclases («no nos llames, nosotros te llamamos»): reutiliza el algoritmo común (DRY) y se extiende con subclases (OCP).', N23A),
    una('Un sensor debe avisar cada lectura a una pantalla, a las alarmas y a una app, y el año que viene se suma otro interesado sin tocar la clase Sensor. ¿Qué patrón conviene?',
        ['*Observer.', 'State.', 'Adapter.', 'Iterator.'], 'Uno a muchos con interesados que cambian: el sensor es el sujeto y cada interesado se suscribe.', P26A),
    una('Facturación usa <i>pagar(monto)</i> y la nueva pasarela, cerrada, expone <i>realizarTransaccion(centavos, moneda)</i>. ¿Qué patrón conviene?',
        ['*Adapter.', 'Strategy.', 'Observer.', 'Template Method.'], 'Hay que conectar dos interfaces incompatibles sin tocar ninguna.', P26B),
    una('Un reporte se exporta a PDF, Excel o CSV según lo que elija el usuario, y mañana habrá JSON. ¿Qué patrón conviene?',
        ['*Strategy.', 'State.', 'Observer.', 'Iterator.'], 'Una familia de algoritmos intercambiables que elige el cliente.', P26B),
    una('Una red social guardada como grafo se recorre de tres formas, a veces dos a la vez, sin que el cliente conozca el grafo. ¿Qué patrón conviene?',
        ['*Iterator.', 'Observer.', 'Adapter.', 'State.'], 'Cada recorrido es un iterador y cada uno guarda su posición.', P26C),
    una('Una caja de seguridad se comporta distinto según esté Disponible, AsignadaAContrato, Bloqueada o ConAccesoForzado. ¿Qué patrón conviene?',
        ['*State.', 'Strategy.', 'Adapter.', 'Iterator.'], 'El comportamiento depende del estado y el estado cambia solo, según la máquina de estados.', PRAC),
]

PERSIST = [
    una('¿En qué consiste el problema de la impedancia?',
        ['*En la diferencia entre el modelo de objetos (identidad, herencia, asociaciones, tipos complejos) y el relacional (tablas, tipos primitivos, claves), que obliga a traducir de uno al otro.',
         'En que la base de datos es lenta.', 'En que los objetos no tienen atributos.', 'En que SQL no tiene transacciones.'],
        'Se resuelve con un mapeo objeto-relacional: tablas por clase, OID como clave y claves foráneas o tablas intermedias para las asociaciones.', N23A),
    varias('Al mapear clases a una base relacional:',
           ['*Cada clase persistente tiene su tabla.', '*Cada atributo primitivo es una columna.', '*La clave primaria es el identificador del objeto (OID).',
            '*Cada instancia es una fila.', 'Las asociaciones se guardan como listas dentro de una columna.'],
        'Las asociaciones se pasan a claves foráneas (1 a 1, 1 a muchos) o a una tabla intermedia (muchos a muchos).', PREG),
    una('¿Cómo se mapea una asociación uno a muchos?',
        ['*Con una clave foránea en la tabla del lado «muchos».', 'Con una clave foránea en la tabla del lado «uno».', 'Con una tabla por cada objeto.', 'Repitiendo las columnas.'],
        'Cada fila del lado muchos apunta a su dueño. Muchos a muchos necesita una tabla intermedia con las dos claves.', PREG),
    varias('¿Qué opciones hay para mapear la herencia?',
           ['*Una tabla para toda la jerarquía, con una columna que dice el tipo.', '*Una tabla por cada subclase concreta (se elimina el padre).',
            '*Una tabla por clase, con la misma clave primaria (supertipo y subtipo).', 'No se puede mapear la herencia.'],
        'La primera es rápida pero deja columnas vacías; la segunda repite columnas del padre; la tercera es la más normalizada pero necesita joins.', PREG),
    una('Por la identidad de los objetos, ¿cómo se evita tener dos objetos para el mismo registro al materializar?',
        ['*Cada objeto tiene un OID y se mantiene una caché (mapa OID → objeto) que se consulta antes de materializar.', 'Comparando todos los atributos.',
         'Materializando siempre de nuevo.', 'Con una clave foránea.'], 'Si el OID ya está en la caché, se devuelve ese objeto; si no, se lo crea y se lo registra.', N23B),
    una('¿Qué es el Super Objeto Persistente?',
        ['*Que todas las clases persistentes hereden de una superclase que sabe guardarse y materializarse: simple, pero ata el dominio a la base y gasta la herencia.',
         'Una base de datos orientada a objetos.', 'Una tabla con todos los objetos.', 'Un intermediario por clase.'],
        'El intermediario por clase es el esquema de persistencia (correspondencia indirecta).', N25B),
    varias('¿Qué ventajas tiene el esquema de persistencia frente al Super Objeto Persistente?',
           ['*El dominio queda independiente de la base.', '*Se cambia de motor tocando solo los intermediarios.', '*Se pueden probar las reglas de negocio sin base de datos.',
            '*Respeta SRP, OCP y la inversión de dependencias.', 'Es más simple y tiene menos clases.'],
        'El costo es más clases (un intermediario por cada clase persistente) y más complejidad: no es más simple.', M23B),
    una('¿Qué es la materialización perezosa?',
        ['*Cargar un objeto relacionado recién cuando se lo usa (con un proxy virtual), y no al materializar al que lo referencia.', 'Guardar los cambios al final del día.',
         'Materializar todos los objetos al iniciar.', 'No usar caché.'], 'Ahorra memoria y tiempo cuando hay grafos grandes de objetos.', PREG),
    varias('¿Qué servicios básicos da un framework de persistencia?',
           ['*Materializar y desmaterializar objetos.', '*Confirmar o deshacer transacciones (commit y rollback).', '*Mantener una caché de objetos.', 'Dibujar las pantallas.'],
        'También: correspondencia entre clases y tablas, identidad de objetos, materialización perezosa y manejo de conexiones.', PREG),
]

PRACT = [
    varias('¿Qué piden las consignas del práctico para cada patrón?',
           ['*La vista de diseño de la estructura: diagrama de clases con la signatura completa de los métodos y los atributos con su tipo.',
            '*La vista dinámica: el diagrama de secuencia con el comportamiento rediseñado.', '*La especificación de los métodos usados en la dinámica, en texto o pseudocódigo.',
            'El diagrama de despliegue.'], 'Estructura, dinámica y especificación: en 2025 valían por ejemplo 14 + 14 + 7 para un patrón y 14 + 6 + 5 para el otro.', PRAC),
    una('¿Por dónde conviene empezar a rediseñar?',
        ['*Leyendo la consigna y ubicando en el caso de uso y en la secuencia de análisis el método del gestor donde cambia el comportamiento (el «enganche»); desde ahí se rediseña.',
         'Redibujando todo el diagrama de clases de análisis.', 'Escribiendo el pseudocódigo de todos los métodos.', 'Eligiendo primero los nombres de las clases nuevas.'],
        'Lo demás de la realización no cambia: el rediseño arranca en el enganche (en Cajas 2025, <i>validarOrdenJudicial()</i> para Adapter y <i>actualizarEstadoCajaSeguridad()</i> para State).', PRAC),
    una('En la realización de análisis, el gestor busca el estado nuevo con un loop de <i>esAmbito…()</i> y <i>esX()</i> y se lo pasa a la entidad. Con State, ¿qué cambia?',
        ['*Desaparece esa búsqueda: el gestor le pide a la entidad la acción, la entidad le delega a su estado actual y ese estado crea el estado siguiente y el cambio de estado.',
         'Se agrega un loop más.', 'El gestor crea todos los estados concretos.', 'Nada: State solo cambia el diagrama de clases.'],
        'Los estados concretos reemplazan a los objetos Estado guardados: por eso ya no hace falta buscarlos.', PRAC),
    una('La cátedra corrige «no respeta interfaz». ¿Qué falló?',
        ['*Una clase que implementa la interfaz tiene un método con otra firma (otro nombre, otros parámetros u otro retorno).', 'Falta una pantalla.',
         'La interfaz tiene atributos.', 'Se usó herencia en vez de realización.'], 'Todas las implementaciones tienen que tener exactamente la misma firma que la interfaz.', PRAC),
    una('Con Observer en el práctico, ¿cuándo se suscriben los observadores?',
        ['*El gestor crea las interfaces (mail, SMS…) y las suscribe antes de notificar; después <i>notificar()</i> recorre los suscriptos y llama a <i>actualizar(…)</i>.',
         'Nunca: el gestor llama directo a enviarMail().', 'Se suscriben solos al iniciar el sistema operativo.', 'La base de datos los suscribe.'],
        'Así lo resuelve la cátedra. En algunos casos la suscripción la hace otro caso de uso; en el parcial se modela dentro del escenario.', PRAC),
    una('En la secuencia rediseñada, ¿qué se modela?',
        ['*El escenario con el patrón aplicado: lo que no cambia se mantiene como en el análisis (se puede indicar con una nota) y se detalla todo lo que agrega el patrón.',
         'Solo los métodos nuevos, sin el gestor.', 'Un diagrama distinto por cada clase.', 'La máquina de estados.'],
        'Lo que pesa es que se vea la delegación (State, Strategy), la suscripción y notificación (Observer) o la adaptación (Adapter) con mensajes y objetos correctos.', PRAC),
]


def armar_quiz():
    S = lambda t, d, ps: dict(titulo=t, descripcion=d, preguntas=ps)
    secs = [S('Diseño y principios', 'Qué es el diseño y qué se diseña, SOLID, acoplamiento y cohesión, Demeter, programar hacia la interfaz, herencia, composición y delegación', DISENO),
            S('Patrones de diseño (Gamma)', 'Qué es un patrón, sus elementos, la clasificación y a qué ayudan', GAMMA),
            S('Los patrones que se toman', 'State, Strategy, Observer, Adapter e Iterator (y Template Method), y cuál elegir en cada situación', PATRONES),
            S('Diseño de persistencia', 'Impedancia, mapeo a tablas, identidad de objetos, Super Objeto Persistente y esquema de persistencia, framework', PERSIST),
            S('El práctico: rediseñar con un patrón', 'Qué se pide, por dónde empezar y los errores que marca la cátedra', PRACT)]
    return dict(titulo='DSI · 3º parcial', descripcion='Teoría del 3º parcial (principios, patrones y persistencia) en opción múltiple: una o varias correctas; si marcás una incorrecta, la pregunta vale 0.', secciones=secs)


# ───────────────────────── Figuras del preguntero ─────────────────────────
def fig_interfaz():
    C = {'Venta': dict(x=8, y=40, w=190, est='clase', at=['- numero: int', '- total: decimal', '- medioDePago: IMedioDePago'], met=['+ setMedioDePago(m: IMedioDePago): void', '+ cobrar(): boolean']),
         'IMedioDePago': dict(x=300, y=8, w=210, est='interface', met=['+ pagar(monto: decimal): boolean']),
         'Tarjeta': dict(x=220, y=130, w=120, est='clase', at=['- numero: String'], met=['+ pagar(monto: decimal): boolean']),
         'Efectivo': dict(x=360, y=130, w=120, est='clase', met=['+ pagar(monto: decimal): boolean']),
         'MercadoPago': dict(x=500, y=130, w=140, est='clase', at=['- alias: String'], met=['+ pagar(monto: decimal): boolean'])}
    A = [('Venta', 'IMedioDePago', 'medioDePago 1', 'nav'), ('Tarjeta', 'IMedioDePago', '', 'real'), ('Efectivo', 'IMedioDePago', '', 'real'), ('MercadoPago', 'IMedioDePago', '', 'real')]
    return clases(C, A, 650, 205)


def fig_delegacion():
    C = {'Pedido': dict(x=8, y=30, w=200, est='entity', at=['- numero: int', '- estado: EstadoPedido'], met=['+ cancelar(): void', '+ setEstado(e: EstadoPedido): void']),
         'EstadoPedido': dict(x=300, y=8, w=210, est='entity', abst=True, met=['+ cancelar(p: Pedido): void', '+ enviar(p: Pedido): void']),
         'Pendiente': dict(x=250, y=130, w=150, est='entity', met=['+ cancelar(p: Pedido): void', '+ enviar(p: Pedido): void']),
         'Enviado': dict(x=430, y=130, w=150, est='entity', met=['+ cancelar(p: Pedido): void'])}
    A = [('Pedido', 'EstadoPedido', 'estado 1', 'nav'), ('Pendiente', 'EstadoPedido', '', 'gen'), ('Enviado', 'EstadoPedido', '', 'gen')]
    return clases(C, A, 600, 200)


def fig_relaciones():
    C = {'Empleado': dict(x=8, y=8, w=150, est='clase', abst=True, at=['- legajo: int', '- nombre: String'], met=['+ calcularSueldo(): decimal']),
         'Vendedor': dict(x=8, y=128, w=70, est='clase', met=['+ calcularSueldo()']), 'Gerente': dict(x=88, y=128, w=70, est='clase', met=['+ calcularSueldo()']),
         'IImprimible': dict(x=190, y=8, w=150, est='interface', met=['+ imprimir(): void']),
         'Factura': dict(x=190, y=128, w=70, est='clase', met=['+ imprimir()']), 'Remito': dict(x=270, y=128, w=70, est='clase', met=['+ imprimir()']),
         'Venta': dict(x=375, y=8, w=110, est='clase', at=['- fecha: Date'], met=['+ calcularTotal()']), 'Renglon': dict(x=375, y=128, w=110, est='clase', at=['- cantidad: int']),
         'Equipo': dict(x=515, y=8, w=110, est='clase', at=['- nombre: String']), 'Jugador': dict(x=515, y=128, w=110, est='clase', at=['- dni: int'])}
    A = [('Vendedor', 'Empleado', '', 'gen'), ('Gerente', 'Empleado', '', 'gen'), ('Factura', 'IImprimible', '', 'real'), ('Remito', 'IImprimible', '', 'real'),
         ('Venta', 'Renglon', 'renglones 1..*', 'comp'), ('Equipo', 'Jugador', 'jugadores 0..*', 'agr')]
    return clases(C, A, 635, 185)


def fig_gestor_usuario():
    C = {'GestorDeUsuario': dict(x=8, y=40, w=250, est='control', at=['- autenticador: IAutenticador', '- logger: ILogger', '- notificador: INotificador'],
                                 met=['+ new(a: IAutenticador, l: ILogger, n: INotificador)', '+ iniciarSesion(u: String, c: String): boolean', '+ registrarCambio(d: String): void']),
         'IAutenticador': dict(x=300, y=8, w=200, est='interface', met=['+ autenticar(u: String, c: String): boolean']),
         'ILogger': dict(x=300, y=78, w=200, est='interface', met=['+ registrar(evento: String): void']),
         'INotificador': dict(x=300, y=148, w=200, est='interface', met=['+ notificar(d: String, msj: String): void']),
         'Autenticador': dict(x=540, y=8, w=110, est='clase', met=['+ autenticar(…)']), 'Logger': dict(x=540, y=78, w=110, est='clase', met=['+ registrar(…)']),
         'Notificador': dict(x=540, y=148, w=110, est='clase', met=['+ notificar(…)'])}
    A = [('GestorDeUsuario', 'IAutenticador', '1', 'nav'), ('GestorDeUsuario', 'ILogger', '1', 'nav'), ('GestorDeUsuario', 'INotificador', '1', 'nav'),
         ('Autenticador', 'IAutenticador', '', 'real'), ('Logger', 'ILogger', '', 'real'), ('Notificador', 'INotificador', '', 'real')]
    return clases(C, A, 660, 215)


def fig_juegos():
    C = {'Plataforma': dict(x=8, y=30, w=190, est='clase', at=['- nombre: String', '- juegos: Juego[]'], met=['+ agregarJuego(j: Juego): void', '+ jugar(j: Juego): void']),
         'Juego': dict(x=260, y=8, w=250, est='clase', abst=True, at=['- tablero: Tablero', '- jugadores: Jugador[]', '- turnoActual: int'],
                       met=['+ iniciarJuego(): void', '+ realizarMovimiento(m: Movimiento): boolean', '+ verificarGanador(): Jugador']),
         'Ajedrez': dict(x=220, y=170, w=110, est='clase', met=['+ realizarMovimiento(…)', '+ verificarGanador()']),
         'Damas': dict(x=345, y=170, w=110, est='clase', met=['+ realizarMovimiento(…)', '+ verificarGanador()']),
         'Go': dict(x=470, y=170, w=110, est='clase', met=['+ realizarMovimiento(…)', '+ verificarGanador()'])}
    A = [('Plataforma', 'Juego', 'juegos 0..*', 'nav'), ('Ajedrez', 'Juego', '', 'gen'), ('Damas', 'Juego', '', 'gen'), ('Go', 'Juego', '', 'gen')]
    return clases(C, A, 600, 230)


def _guia(r):
    """las respuestas guía de dsi3_teorico.py vienen en un recuadro: acá van sueltas"""
    return '<p>' + re.sub(r'^<div class="resp"><b>Respuesta guía\.</b> ', '', r).removesuffix('</div>') + '</p>'


# ───────────────────────── Preguntero del teórico ─────────────────────────
R_DISENO = ('<p><b>Diseño:</b> el proceso iterativo en el que se aplican técnicas y principios para definir un sistema con el detalle suficiente para permitir su construcción física, '
            'teniendo en cuenta las restricciones del negocio y de la tecnología. Toma el <i>qué</i> del análisis y decide el <i>cómo</i>: es un plano de la implementación, más formal, específico de una tecnología y centrado en la dinámica.</p>'
            '<p><b>Qué se diseña:</b></p><ul>'
            '<li><b>Arquitectura:</b> los componentes del sistema, cómo se comunican y dónde corren, para cumplir los requerimientos de calidad (RNF). Son decisiones estratégicas.</li>'
            '<li><b>Datos:</b> las estructuras para hacer persistente la información (el mapeo de clases a la base, el diseño de persistencia).</li>'
            '<li><b>Procesos o componentes:</b> clases de diseño, métodos con su signatura, algoritmos y colaboraciones (secuencias, patrones de diseño).</li>'
            '<li><b>Interfaz y experiencia de usuario:</b> pantallas, formas de entrada y salida, navegación.</li>'
            '<li><b>Procedimientos manuales:</b> cómo se integra el software con el trabajo de la organización.</li></ul>'
            '<p><b>Arquitectura frente a diseño detallado:</b> la arquitectura decide la estructura global (estilos, componentes, distribución, tecnologías); son decisiones tempranas, que afectan a todo el sistema y cuestan caro de cambiar, y las toma el arquitecto. '
            'El diseño detallado trabaja <i>dentro</i> de cada componente (clases con atributos y tipos, signaturas, secuencias, patrones de diseño), lo hace el ingeniero de componentes y tiene que respetar lo que fijó la arquitectura.</p>')

R_BUEN = ('<p>Un buen diseño:</p><ul>'
          '<li>implementa todos los requerimientos explícitos del modelo de análisis y los implícitos que quieren los involucrados;</li>'
          '<li>es legible y comprensible para quienes lo construyen, lo prueban y lo mantienen;</li>'
          '<li>da una imagen completa del software: datos, funciones y comportamiento;</li>'
          '<li>es <b>modular</b>, con componentes de <b>alta cohesión</b> y <b>bajo acoplamiento</b> (independencia funcional);</li>'
          '<li>tiene representaciones distintas para arquitectura, datos, interfaces y componentes;</li>'
          '<li>sale de un proceso repetible, guiado por los requerimientos;</li>'
          '<li>es fácil de cambiar y de extender (mantenible), reutilizable y fácil de probar.</li></ul>')

R_CONCEPTOS = ('<ul><li><b>Abstracción:</b> concentrarse en lo esencial e ignorar los detalles que no importan en ese nivel.</li>'
               '<li><b>Refinamiento:</b> ir de lo general a lo particular, agregando detalle en cada paso.</li>'
               '<li><b>Modularidad:</b> dividir el software en partes con nombre propio que se integran para resolver el problema.</li>'
               '<li><b>Ocultamiento de información (encapsulamiento):</b> cada módulo esconde sus decisiones internas y muestra solo una interfaz.</li>'
               '<li><b>Independencia funcional:</b> módulos con una sola función (alta cohesión) que dependen poco de los demás (bajo acoplamiento).</li>'
               '<li><b>Separación de intereses:</b> cada parte se ocupa de un aspecto (presentación, negocio, persistencia).</li>'
               '<li><b>Refactorización:</b> mejorar la estructura interna sin cambiar el comportamiento.</li></ul>')

R_PRINCIPIO = ('<p>Un <b>principio de diseño</b> es una regla general, independiente del problema, que guía hacia un diseño fácil de entender, mantener y extender (por ejemplo, «una clase debe tener una sola razón para cambiar»). '
               'Un <b>patrón de diseño</b> es la solución probada a un problema que se repite en un contexto. <b>Relación:</b> los patrones son aplicaciones concretas de los principios y los principios explican por qué un patrón es bueno (Observer existe para cumplir abierto/cerrado e inversión de dependencias al avisar cambios).</p>'
               '<p><b>Principios básicos:</b> <b>DRY</b> (no te repitas: cada conocimiento en un solo lugar); <b>Tell, don\'t ask</b> (pedirle al objeto que haga, no pedirle sus datos); '
               'los cinco de <b>SOLID</b>; <b>ley de Demeter</b> (hablar solo con los amigos inmediatos); <b>programar hacia la interfaz</b>; <b>favorecer la composición sobre la herencia</b>; '
               '<b>separación de intereses</b>; <b>Hollywood</b> («no nos llames, nosotros te llamamos»); y la meta de todos: <b>alta cohesión y bajo acoplamiento</b>.</p>')

R_SOLID = ('<table><tr><th>Principio</th><th>Qué dice</th><th>Ejemplo</th></tr>'
           '<tr><td><b>S</b> · Responsabilidad única</td><td>Una clase tiene una sola razón para cambiar.</td><td>Factura no se imprime ni se guarda sola: hay una impresora y un intermediario de persistencia.</td></tr>'
           '<tr><td><b>O</b> · Abierto/cerrado</td><td>Abierto a la extensión, cerrado a la modificación: lo nuevo se agrega con clases nuevas.</td><td>Un medio de pago nuevo es otra clase que implementa IMedioDePago; Venta no cambia.</td></tr>'
           '<tr><td><b>L</b> · Sustitución de Liskov</td><td>Una subclase se tiene que poder usar donde va el padre sin romper el programa (no cambia el contrato).</td><td>Si PlazoFijo hereda retirar() de Cuenta y lanza una excepción, lo viola.</td></tr>'
           '<tr><td><b>I</b> · Segregación de interfaces</td><td>Ningún cliente debe depender de métodos que no usa: muchas interfaces chicas mejor que una gorda.</td><td>IReadable e IWritable separadas: un reporte implementa solo IReadable.</td></tr>'
           '<tr><td><b>D</b> · Inversión de dependencias</td><td>Los módulos de alto y de bajo nivel dependen de abstracciones; las abstracciones no dependen de los detalles.</td><td>El dominio usa IRepositorio; la versión de Oracle o la de SQLite la implementa.</td></tr></table>')

R_ACOPLAMIENTO = ('<p>El <b>acoplamiento</b> es cuánto depende un módulo de otros; se busca bajo, para que un cambio no se propague. Principios que lo bajan:</p><ul>'
                  '<li><b>Inversión de dependencias:</b> depender de abstracciones y no de clases concretas; el detalle se puede cambiar sin tocar al que lo usa.</li>'
                  '<li><b>Programar hacia la interfaz:</b> variables y parámetros declarados con la interfaz; quien usa no conoce la clase concreta.</li>'
                  '<li><b>Ley de Demeter</b> (menor conocimiento): un método le habla solo a sus amigos inmediatos (this, parámetros, lo que crea, sus atributos), no a los objetos que devuelven otros: nada de <i>a.getB().getC().hacer()</i>.</li>'
                  '<li><b>Segregación de interfaces:</b> interfaces chicas; el cliente depende de menos métodos.</li>'
                  '<li><b>Hollywood</b> («no nos llames, nosotros te llamamos»): el componente de alto nivel llama a los de bajo nivel y no al revés (Template Method, Observer).</li>'
                  '<li><b>Favorecer la composición sobre la herencia:</b> la herencia es el acoplamiento más fuerte (la subclase depende de la implementación del padre).</li>'
                  '<li><b>Abierto/cerrado:</b> se extiende sin modificar lo que ya anda, así los que dependen de eso no se enteran.</li></ul>')

R_COHESION = ('<p>La <b>cohesión</b> es cuánto tienen que ver entre sí las responsabilidades de un módulo; se busca alta. Principios que la suben:</p><ul>'
              '<li><b>Responsabilidad única (SRP):</b> una sola razón para cambiar = un solo tema por clase.</li>'
              '<li><b>Separación de intereses:</b> presentación, negocio y persistencia en lugares distintos.</li>'
              '<li><b>Tell, don\'t ask:</b> el comportamiento va junto a los datos que usa; el objeto hace la tarea en vez de entregar sus datos.</li>'
              '<li><b>DRY:</b> cada conocimiento en un solo lugar; si se repite, hay responsabilidades desparramadas.</li>'
              '<li><b>Segregación de interfaces:</b> cada interfaz agrupa operaciones de un mismo rol.</li></ul>'
              '<p>(El preguntero de la cátedra suma <b>Liskov</b>: una jerarquía coherente agrupa en el padre solo lo que todas las subclases cumplen.)</p>')

R_HERENCIA = ('<ul><li><b>Sustitución de Liskov:</b> es la regla de la herencia bien usada: la subclase tiene que poder reemplazar al padre sin cambiar el contrato (precondiciones no más fuertes, poscondiciones no más débiles). Si no, no es un verdadero <i>es-un</i>.</li>'
              '<li><b>Abierto/cerrado:</b> la herencia es una de las formas de extender sin modificar: se agrega una subclase que redefine el comportamiento (polimorfismo).</li>'
              '<li><b>Favorecer la composición sobre la herencia:</b> marca su límite: la herencia acopla fuerte, se fija al compilar y rompe el encapsulamiento (caja blanca); si no hay un <i>es-un</i> real, conviene componer y delegar.</li></ul>')

R_SRP_PERS = ('<p>Lo viola: la entidad tiene <b>dos razones para cambiar</b>, una del negocio (una regla nueva) y otra técnica (otro motor de base, otra estructura de tablas). '
              'Mezcla intereses distintos (baja cohesión), queda <b>acoplada</b> a la tecnología de persistencia (viola inversión de dependencias), no se puede probar la lógica sin una base levantada y un cambio en la persistencia obliga a tocar y volver a probar el negocio.</p>'
              '<p><b>Solución:</b> sacar la persistencia de la entidad con un <b>esquema de persistencia</b>: un intermediario (o repositorio) por clase que la materializa y desmaterializa; la entidad solo tiene la lógica de negocio.</p>')

R_INTERFAZ = ('<p>Significa que el código dependa de <b>tipos abstractos</b> (interfaces o clases abstractas) y no de clases concretas: variables, atributos, parámetros y retornos se declaran con la interfaz. '
              'Así la clase concreta se puede cambiar (o agregar una nueva) sin tocar al que la usa: bajo acoplamiento, abierto/cerrado e inversión de dependencias.</p>'
              '<p><b>Patrón donde se ve: Strategy</b> (también State, Observer, Iterator y Adapter). En una venta, el medio de pago varía: <i>Venta</i> conoce solo la interfaz <i>IMedioDePago</i> y llama a <i>medioDePago.pagar(total)</i>; '
              'Tarjeta, Efectivo y MercadoPago la implementan. Un medio nuevo es otra clase; Venta no se entera.</p>')

R_COMPOSICION = ('<p>«<b>Favorecer la composición sobre la herencia</b>» (Gamma): para reutilizar, preferir que un objeto <i>tenga</i> a otro y le <b>delegue</b>, en lugar de <i>ser</i> un subtipo suyo. Los dos mecanismos de reutilización de la POO son:</p>'
                 '<table><tr><th></th><th>Herencia (caja blanca)</th><th>Composición (caja negra)</th></tr>'
                 '<tr><td>Cómo reutiliza</td><td>La subclase hereda la implementación del padre</td><td>El objeto tiene a otro y le delega el pedido</td></tr>'
                 '<tr><td>Cuándo se define</td><td>Al compilar (estática)</td><td>En ejecución: se puede cambiar el objeto contenido</td></tr>'
                 '<tr><td>Encapsulamiento</td><td>Lo rompe: la subclase ve y depende del interior del padre</td><td>Lo respeta: solo se usa la interfaz del otro</td></tr>'
                 '<tr><td>Acoplamiento</td><td>Alto: un cambio en el padre puede romper a todas las subclases</td><td>Bajo: depende de una interfaz</td></tr>'
                 '<tr><td>Ventaja</td><td>Simple y directa; fácil redefinir un paso</td><td>Flexible, clases chicas y enfocadas, combinable</td></tr>'
                 '<tr><td>Desventaja</td><td>Jerarquías rígidas y explosión de subclases</td><td>Más objetos y más indirección; el diseño es menos evidente</td></tr></table>'
                 '<p><b>Ejemplo propio, resuelto de las dos formas:</b> un reporte que se exporta a PDF o Excel. <i>Con herencia:</i> <i>Reporte</i> abstracto con <i>exportar()</i> y subclases ReportePDF y ReporteExcel (si además hay reportes de ventas y de stock, se multiplican: ReporteVentasPDF, ReporteStockExcel…). '
                 '<i>Con composición:</i> <i>Reporte</i> tiene un <i>IExportador</i> y le delega <i>exportar()</i>; ExportadorPDF y ExportadorExcel lo implementan y se combinan con cualquier reporte, incluso cambiándolo en ejecución (Strategy).</p>')

R_DELEGACION = ('<p><b>Delegación:</b> un objeto que recibe un pedido no lo resuelve él, sino que se lo pasa a otro objeto (su delegado) que sabe hacerlo; a veces se pasa a sí mismo como parámetro para que el delegado pueda usarlo. '
                'Es la forma de reutilizar comportamiento con <b>composición</b> en vez de herencia, y permite cambiar el delegado en ejecución.</p>'
                '<p><b>Diferencia con la colaboración:</b> colaborar es cualquier envío de mensajes entre objetos para cumplir una tarea (el gestor le pide datos a cada entidad). '
                'En la delegación, en cambio, el objeto <i>transfiere</i> una responsabilidad propia: lo que el contexto haría con un <i>if</i> o heredando, se lo encarga a otro objeto que lo representa.</p>'
                '<p><b>Patrón: State.</b> <i>Pedido</i> (el contexto) tiene un atributo <i>estado</i>; cuando le piden <i>cancelar()</i> no pregunta en qué estado está, hace <i>estado.cancelar(this)</i>. '
                'Cada estado concreto decide: Pendiente lo cancela y le hace <i>setEstado(new Cancelado())</i>; Enviado no lo permite. En la secuencia se ve <i>:Pedido → :Pendiente: cancelar(pedido)</i>. '
                'También delegan Strategy (el algoritmo), Adapter (al objeto adaptado) e Iterator (el recorrido).</p>')

R_RELACIONES = ('<table><tr><th></th><th>Generalización</th><th>Realización</th><th>Agregación / composición</th></tr>'
                '<tr><td>Qué es</td><td>Relación <i>es-un</i> entre una superclase y sus subclases, que heredan atributos y comportamiento</td>'
                '<td>Una clase se compromete a cumplir el contrato (los métodos) de una interfaz</td><td>Relación <i>todo-parte</i>; en la composición la parte no existe sin el todo</td></tr>'
                '<tr><td>Notación</td><td>Línea con triángulo vacío hacia el padre</td><td>Punteada con triángulo vacío hacia la interfaz</td><td>Rombo vacío (agregación) o lleno (composición) del lado del todo</td></tr>'
                '<tr><td>Ventajas</td><td>Reutiliza código común; polimorfismo; extiende agregando subclases</td><td>Desacopla: el cliente conoce solo el contrato; una clase puede realizar varias interfaces</td><td>Reutiliza por delegación (caja negra); flexible, se puede cambiar la parte</td></tr>'
                '<tr><td>Desventajas</td><td>Acopla fuerte, se fija al compilar, rompe el encapsulamiento; mal usada viola Liskov</td><td>No reutiliza código: cada clase implementa todo</td><td>Más objetos e indirección</td></tr>'
                '<tr><td>Cuándo</td><td>Hay un <i>es-un</i> real y código común</td><td>Solo se comparte el contrato</td><td>Un objeto está formado por otros o los usa</td></tr></table>'
                '<p><b>Ejemplos:</b> Vendedor y Gerente <i>son</i> Empleados (generalización); Factura y Remito <i>realizan</i> IImprimible; una Venta se <i>compone</i> de renglones (si se borra la venta, se borran); un Equipo <i>agrega</i> jugadores (que existen sin el equipo).</p>')

R_GAMMA_AYUDAN = ('<ul><li><b>Encontrar objetos:</b> además de los del dominio, los patrones muestran abstracciones que no son obvias y hacen flexible el diseño: un estado (State), un algoritmo (Strategy), un recorrido (Iterator).</li>'
                  '<li><b>Determinar la granularidad:</b> ayudan a decidir qué tan grande o chico es cada objeto: Facade agrupa un subsistema en uno, Flyweight comparte muchos objetos chicos, Builder arma objetos complejos por partes.</li>'
                  '<li><b>Especificar interfaces:</b> qué mensajes acepta cada objeto (su signatura y su tipo) y cuáles son las interfaces clave del diseño: los participantes de cada patrón están definidos por su interfaz.</li>'
                  '<li><b>Especificar implementaciones:</b> separar la clase (cómo está hecho) del tipo (qué interfaz cumple): «<b>programar hacia la interfaz, no hacia la implementación</b>»; no declarar variables de clases concretas y usar patrones de creación para no atarse a ellas.</li>'
                  '<li><b>Favorecer la reutilización:</b> «<b>favorecer la composición de objetos sobre la herencia de clases</b>» y usar la <b>delegación</b>; herencia (caja blanca) frente a composición (caja negra).</li>'
                  '<li><b>Diseñar para el cambio:</b> anticipar requisitos nuevos para que el sistema evolucione sin rediseños grandes, evitando las causas de rediseño: crear objetos indicando su clase, depender de operaciones o plataformas concretas, de la representación de los objetos o de algoritmos, el acoplamiento fuerte y extender solo con subclases.</li></ul>')

R_CLASIF = ('<p>Por su <b>propósito</b>, en tres categorías (y por su <b>ámbito</b>, de clase —herencia, en compilación— o de objeto —composición, en ejecución—):</p><ul>'
            '<li><b>De creación:</b> abstraen cómo se crean los objetos, para que el sistema no dependa de las clases concretas que instancia. Ej.: <b>Singleton</b> asegura una sola instancia con un punto de acceso global; Builder, Factory Method, Abstract Factory.</li>'
            '<li><b>Estructurales:</b> cómo se combinan clases y objetos para formar estructuras más grandes. Ej.: <b>Adapter</b> convierte la interfaz de una clase en la que espera el cliente; Composite, Facade.</li>'
            '<li><b>De comportamiento:</b> algoritmos y reparto de responsabilidades, y cómo se comunican los objetos. Ej.: <b>Observer</b> define una dependencia uno a muchos para que, cuando un objeto cambia, se avise a todos sus dependientes; State, Strategy, Iterator, Template Method.</li></ul>'
            '<p><b>Problemas generales que ayudan a resolver:</b> son los de la pregunta anterior (encontrar objetos, granularidad, interfaces, implementación, reuso y diseñar para el cambio).</p>')

R_DELEG_INTERFAZ = ('<p><b>Con delegación</b> (los dos de comportamiento): <b>State</b>: el contexto le delega el comportamiento que depende del estado a su estado actual (<i>estado.cancelar(this)</i>). '
                    '<b>Strategy</b>: el contexto le delega el algoritmo a la estrategia elegida. También el <b>Adapter</b> de objetos (estructural), que le delega al objeto adaptado.</p>'
                    '<p><b>Con el concepto de interfaz:</b> <b>Observer</b> (comportamiento): el sujeto conoce a sus observadores solo por la interfaz <i>IObservador</i> (<i>actualizar()</i>), así se agregan observadores sin tocarlo. '
                    '<b>Adapter</b> (estructural): el cliente trabaja con la interfaz que espera y cada adaptador la implementa para un servicio distinto. <b>Iterator</b>: el cliente recorre con la interfaz <i>IIterador</i> sin conocer la colección.</p>')

R_CUADRO = ('<p>«Sí» quiere decir que el patrón ayuda a cumplir el principio:</p>'
            '<table><tr><th>Principio</th><th>State</th><th>Strategy</th><th>Observer</th></tr>'
            '<tr><td>Responsabilidad única</td><td>Sí: cada estado tiene solo el comportamiento de esa situación</td><td>Sí: cada estrategia, un algoritmo</td><td>Sí: el sujeto avisa; cada observador sabe qué hacer</td></tr>'
            '<tr><td>Abierto/cerrado</td><td>Sí: un estado nuevo es una clase nueva (pero los estados vecinos que lo crean se tocan)</td><td>Sí: una estrategia nueva no toca el contexto</td><td>Sí: un observador nuevo solo se suscribe</td></tr>'
            '<tr><td>Inversión de dependencias</td><td>Sí: el contexto conoce el Estado abstracto</td><td>Sí: el contexto conoce la interfaz de la estrategia</td><td>Sí: el sujeto conoce la interfaz del observador</td></tr>'
            '<tr><td>Liskov</td><td>Sí: cualquier estado concreto sustituye al abstracto</td><td>Sí: cualquier estrategia sirve</td><td>Sí: cualquier observador sirve</td></tr>'
            '<tr><td>Composición sobre herencia</td><td>Sí: el contexto tiene un estado y le delega</td><td>Sí: el contexto tiene una estrategia</td><td>Sí: el sujeto tiene una lista de observadores</td></tr>'
            '<tr><td>Ley de Demeter</td><td>Sí: el contexto le habla a su estado</td><td>Sí</td><td>En pull el observador consulta al sujeto, lo que aumenta lo que sabe de él</td></tr></table>')

R_STATE = ('<p><b>Encapsulamiento:</b> el comportamiento propio de cada situación queda encerrado en su clase de estado; el contexto no expone ni conoce cómo se comporta cada estado, solo le delega. '
           'Agregar o cambiar un estado no obliga a tocar el contexto.</p>'
           '<p><b>Problema que evita:</b> los condicionales grandes (<i>if</i> o <i>switch</i> por estado) repetidos en cada método del contexto, difíciles de leer, de mantener y de extender, y las transiciones desparramadas. '
           'Con State cada transición queda explícita: el estado concreto crea el siguiente.</p>'
           '<p><b>Delegación:</b> el contexto tiene una referencia a su estado actual y ante cada evento hace <i>estadoActual.evento(this)</i>; se pasa a sí mismo para que el estado pueda leer sus datos y cambiarle el estado (<i>setEstado(nuevo)</i>).</p>'
           '<p><b>Principios:</b> abierto/cerrado (un estado nuevo es otra clase), responsabilidad única (cada estado, su comportamiento), inversión de dependencias (el contexto depende del Estado abstracto), composición sobre herencia y polimorfismo.</p>')

R_STRATEGY = ('<ul><li><b>Abierto/cerrado:</b> una estrategia nueva es otra clase; el contexto no se modifica.</li>'
              '<li><b>Responsabilidad única:</b> cada algoritmo en su clase; el contexto solo lo usa.</li>'
              '<li><b>Inversión de dependencias y programar hacia la interfaz:</b> el contexto depende de la interfaz <i>IEstrategia</i>, no de las concretas.</li>'
              '<li><b>Favorecer la composición sobre la herencia:</b> el contexto <i>tiene</i> una estrategia y le delega; se puede cambiar en ejecución (en lugar de una subclase por algoritmo).</li>'
              '<li><b>Encapsular lo que varía:</b> el algoritmo que cambia se separa de lo que queda igual. Y DRY: cada algoritmo está una sola vez.</li></ul>'
              '<p><b>Frente a State:</b> la estructura es casi igual, pero en Strategy la estrategia la elige el cliente y no cambia sola; en State los estados se reemplazan entre sí según la situación.</p>')

R_TM = ('<ul><li><b>Hollywood</b> («no nos llames, nosotros te llamamos»): el método plantilla de la superclase llama a los pasos que redefinen las subclases; las subclases no llaman a la superclase.</li>'
        '<li><b>DRY:</b> la estructura común del algoritmo está una sola vez, en la superclase.</li>'
        '<li><b>Abierto/cerrado:</b> una variante nueva es otra subclase que redefine los pasos; el esqueleto no se toca.</li>'
        '<li><b>Liskov:</b> todas las subclases se usan como la superclase, porque respetan el mismo esqueleto.</li></ul>'
        '<p>Es un patrón de clase: usa <b>herencia</b>, a diferencia de Strategy, que logra algo parecido con composición.</p>')

R_GESTOR = ('<p><b>Composición con delegación, programando hacia interfaces</b> (no herencia: el gestor no <i>es</i> un autenticador ni un logger, y no podría heredar de tres clases). '
            '<i>GestorDeUsuario</i> tiene tres asociaciones navegables, multiplicidad 1, hacia <i>IAutenticador</i>, <i>ILogger</i> e <i>INotificador</i>, y les delega: <i>iniciarSesion()</i> llama a <i>autenticador.autenticar(u, c)</i> y a <i>logger.registrar(…)</i>. '
            'Las clases existentes Autenticador, Logger y Notificador realizan esas interfaces (si no se las puede modificar, un <b>adaptador</b> por cada una). Las dependencias se inyectan por el constructor.</p>'
            '<p><b>Por qué:</b> bajo acoplamiento (el gestor conoce solo los contratos: inversión de dependencias), responsabilidad única (cada servicio hace lo suyo), abierto/cerrado (otro notificador o un logger a archivo se cambian sin tocar el gestor) y se puede probar el gestor con implementaciones falsas.</p>')

R_JUEGOS = ('<p>Los juegos son <i>tipos de</i> juego que comparten estado (tablero, jugadores, turno) y una parte del comportamiento: <b>generalización</b> con una clase abstracta <i>Juego</i>, '
            'con <i>iniciarJuego()</i> común y los abstractos <i>realizarMovimiento(m)</i> y <i>verificarGanador()</i> que redefine cada subclase (Ajedrez, Damas, Go). '
            '<i>Plataforma</i> tiene una asociación navegable hacia <i>Juego</i>, multiplicidad 0..*, y los trata a todos igual.</p>'
            '<p><b>Por qué:</b> polimorfismo (la plataforma llama a <i>realizarMovimiento()</i> sin saber qué juego es), abierto/cerrado (un juego nuevo es otra subclase), Liskov (cualquier juego reemplaza a Juego) y DRY (lo común está una vez). '
            'Si los juegos no compartieran nada más que los métodos, alcanzaría con una <b>interfaz</b> <i>IJuego</i> realizada por cada uno; y si <i>jugar()</i> siempre sigue los mismos pasos, puede ser un Template Method en Juego.</p>')

R_SOLID_ESQUEMA = ('<ul><li><b>S:</b> el dominio tiene solo la lógica de negocio; cada intermediario tiene una única responsabilidad: materializar y desmaterializar su clase.</li>'
                   '<li><b>O:</b> una clase persistente nueva, o un motor nuevo, se agrega con otro intermediario, sin modificar las clases existentes.</li>'
                   '<li><b>L:</b> todos los intermediarios concretos se pueden usar donde se espera el intermediario abstracto (el framework los trata igual).</li>'
                   '<li><b>I:</b> interfaces chicas para cada servicio (materializar, desmaterializar, transacción), sin obligar a implementar lo que no se usa.</li>'
                   '<li><b>D:</b> el dominio y el framework dependen de abstracciones (<i>IIntermediario</i>, una fábrica de intermediarios); la base de datos es un detalle que se inyecta.</li></ul>'
                   '<p>Es la «correspondencia indirecta»: la clase no se persiste a sí misma, lo hace un intermediario (GRASP: Fabricación Pura, Indirección, Polimorfismo).</p>')

R_IMPEDANCIA = ('<p><b>Impedancia:</b> el desajuste entre el modelo de objetos y el relacional. Los objetos tienen identidad propia, estado y comportamiento, tipos complejos (un objeto adentro de otro), herencia y asociaciones navegables; '
                'una base relacional guarda filas en tablas con tipos primitivos, identifica por clave y relaciona por claves foráneas. Por eso no se puede guardar un objeto «tal cual»: hay que traducirlo.</p>'
                '<p><b>Cómo se resuelve:</b> con un <b>mapeo objeto-relacional</b> (ver la pregunta siguiente: tabla por clase, OID como clave, claves foráneas o tablas intermedias, y una opción para la herencia) '
                'y con un <b>modelo de persistencia</b> que haga la traducción: el <b>Super Objeto Persistente</b> (las clases heredan la capacidad de guardarse) o el <b>esquema de persistencia</b> (intermediarios que materializan y desmaterializan), normalmente sobre un <b>framework de persistencia</b> (un ORM).</p>')

R_MAPEO = ('<p><b>Clases a tablas:</b> (1) una tabla por cada clase persistente; (2) cada atributo primitivo, una columna; (3) la clave primaria es el identificador del objeto (OID); (4) cada instancia, una fila; '
           '(5) los atributos que son objetos o colecciones se resuelven como asociaciones.</p>'
           '<p><b>Asociaciones (y agregación o composición):</b></p><ul>'
           '<li><b>1 a 1:</b> clave foránea en cualquiera de las dos tablas (o se unen en una sola si siempre van juntas).</li>'
           '<li><b>1 a muchos:</b> clave foránea en la tabla del lado «muchos» (el renglón guarda la clave de su factura).</li>'
           '<li><b>Muchos a muchos:</b> una tabla intermedia con las dos claves foráneas (y los atributos propios de la relación, si los hay).</li>'
           '<li>En la <b>composición</b>, borrar el todo borra las partes (borrado en cascada).</li></ul>'
           '<p><b>Herencia</b> (tres opciones):</p><ul>'
           '<li><b>Una tabla por jerarquía</b> (se eliminan los hijos): todo en la tabla del padre, con una columna de tipo. Rápida, pero con columnas vacías.</li>'
           '<li><b>Una tabla por clase concreta</b> (se elimina el padre): cada hija repite las columnas del padre. Sin joins, pero con duplicación.</li>'
           '<li><b>Una tabla por clase</b> (supertipo-subtipo): la hija tiene su tabla con la misma clave primaria, que es foránea a la del padre. Normalizada, pero necesita joins.</li></ul>'
           '<p><b>Ejemplo propio:</b> Cliente (1) — (0..*) Pedido (1) ◆— (1..*) RenglonPedido (0..*) — (1) Producto; y Producto ← ProductoSimple, Combo. '
           'Tablas: CLIENTE(oidCliente PK, nombre); PEDIDO(oidPedido PK, fecha, oidCliente FK); RENGLON(oidRenglon PK, cantidad, oidPedido FK, oidProducto FK); '
           'PRODUCTO(oidProducto PK, nombre, precio, tipo) con una tabla por jerarquía; y si un producto tuviera varias categorías y una categoría varios productos, PRODUCTO_CATEGORIA(oidProducto FK, oidCategoria FK).</p>')

R_IDENTIDAD = ('<p>Cada objeto tiene una identidad propia que no depende de sus valores; en la base se representa con un <b>OID</b> (identificador de objeto), que es la clave primaria. '
               'Para no tener dos objetos en memoria que representen el mismo registro, el servicio de persistencia mantiene una <b>caché</b> (un mapa OID → objeto, el patrón <i>Identity Map</i>):</p>'
               '<ol><li>Antes de materializar, busca el OID en la caché.</li><li>Si está, devuelve ese mismo objeto.</li><li>Si no, lo lee de la base, crea el objeto, lo registra en la caché y lo devuelve.</li></ol>'
               '<p><b>Ejemplo:</b> dos pedidos del mismo cliente (oidCliente = 25). Al materializar el primero se crea el objeto Cliente 25 y se guarda en la caché; al materializar el segundo, se encuentra el 25 y los dos pedidos apuntan al mismo objeto. '
               'Si alguien le cambia el teléfono, lo ven los dos.</p>')

R_MODELOS = ('<table><tr><th></th><th>Super Objeto Persistente</th><th>Esquema de persistencia (correspondencia indirecta)</th></tr>'
             '<tr><td>Cómo funciona</td><td>Todas las clases persistentes heredan de una superclase (<i>ObjetoPersistente</i>) que sabe guardarse, materializarse y eliminarse</td>'
             '<td>Las clases del dominio no saben persistirse: por cada una hay un intermediario (mapper) que la materializa y desmaterializa, detrás de una interfaz y una fábrica</td></tr>'
             '<tr><td>Ventajas</td><td>Simple, poco código, rápido de hacer; centraliza la lógica común</td><td>Dominio limpio y reutilizable; se cambia el motor o se agregan clases sin tocar el dominio; se prueba sin base; respeta SRP, OCP y DIP</td></tr>'
             '<tr><td>Desventajas</td><td>Acopla el dominio a la base; gasta la herencia (simple, en muchos lenguajes); mezcla negocio y persistencia (SRP); los casos especiales obligan a tocar la superclase (OCP); difícil de probar</td>'
             '<td>Más clases y más complejo; hay que mantener un intermediario por clase (en la práctica lo resuelve un framework u ORM)</td></tr>'
             '<tr><td>Cuándo</td><td>Sistemas chicos y estables, con una sola base</td><td>Sistemas que van a evolucionar, con varias bases o pruebas automatizadas</td></tr></table>')

R_INCIDENCIA = ('<p><b>Super Objeto Persistente:</b> no hay una capa de persistencia separada: la persistencia queda <i>dentro</i> de la capa de dominio, que depende directamente de la base (el negocio apunta hacia abajo, a la tecnología). '
                'Viola la separación de intereses y SRP, la inversión de dependencias (el alto nivel depende de un detalle) y abierto/cerrado (otro motor obliga a cambiar la superclase y afecta a todas las clases). La arquitectura queda rígida.</p>'
                '<p><b>Esquema de persistencia:</b> da una <b>capa de persistencia</b> (o de acceso a datos) propia, entre el dominio y la base; el dominio depende de interfaces y los intermediarios las implementan. '
                'Respeta SRP, OCP (otro motor u otra clase = otro intermediario), DIP y protección de variaciones; encaja con una arquitectura en capas o hexagonal (los intermediarios son adaptadores) y permite probar el núcleo sin la base. A cambio, más componentes.</p>')

R_FRAMEWORK = ('<p>Un framework de persistencia es un conjunto extensible de clases e interfaces que dan el servicio de guardar y recuperar objetos en una base, sin que el dominio se entere. <b>Ideas que hay que resolver</b> (y patrones asociados):</p><ul>'
               '<li><b>Correspondencia</b> entre clases y tablas, atributos y columnas → <i>Representación de objetos como tablas</i>, Data Mapper (esquema de persistencia).</li>'
               '<li><b>Identidad de objetos</b> → OID e <i>Identity Map</i> (caché).</li>'
               '<li><b>Materializar y desmaterializar</b> con distintos intermediarios por clase → <b>Template Method</b> (el algoritmo común de materializar, con los pasos propios de cada clase), Factory para obtener el intermediario, Polimorfismo.</li>'
               '<li><b>Materialización perezosa</b> → <b>Proxy</b> virtual.</li>'
               '<li><b>Transacciones</b> (commit y rollback) y estados del objeto (nuevo, limpio, modificado, borrado) → <b>State</b> y <b>Command</b>.</li>'
               '<li><b>Una única fachada de acceso</b> → <b>Facade</b> y <b>Singleton</b> (el servicio de persistencia).</li>'
               '<li><b>Caché</b> de objetos y manejo de conexiones.</li></ul>'
               '<p><b>Servicios básicos:</b> <b>materializar</b> (crear el objeto en memoria a partir del registro), <b>desmaterializar</b> (guardar el objeto como registro), <b>commit</b> (confirmar los cambios de una transacción) y <b>rollback</b> (deshacerlos).</p>'
               '<p><b>Materialización perezosa:</b> los objetos relacionados no se cargan junto con el que los referencia, sino recién cuando se los usa: en su lugar hay un <b>proxy virtual</b> que, al primer pedido, los materializa. Ahorra memoria y tiempo con grafos grandes.</p>')

R_BDOO = ('<p>Según el manifiesto de las bases orientadas a objetos, debería soportar: <b>objetos complejos</b> (un objeto formado por otros); <b>identidad de objetos</b> independiente de sus valores; <b>encapsulamiento</b>; '
          '<b>tipos o clases</b>; <b>herencia</b> (jerarquías de clases); <b>polimorfismo y ligadura tardía</b> (redefinición de métodos); <b>extensibilidad</b> (tipos nuevos definidos por el usuario); <b>completitud computacional</b>; '
          'y, como toda base, <b>persistencia</b>, manejo de <b>memoria secundaria</b>, <b>concurrencia</b>, <b>recuperación</b> ante fallas y <b>consultas</b> ad hoc. Con una BDOO no hay impedancia: se guardan los objetos tal cual.</p>')


def preguntero():
    fig = lambda svg, w='100%': f"<div class='svg' style='width:{w};margin:5pt auto'>{svg}</div>"
    T1, T2, T3, T4, T5 = ('El diseño y los principios', 'Patrones de diseño', 'Los patrones que se toman',
                          'Modelar con un diagrama de clases', 'Diseño de persistencia')
    (t25_1, q25_1, o25_1q, o25_1r), (t25_2, q25_2, o25_2q, o25_2r), (t25_3, q25_3, o25_3q, o25_3r) = T.TEO_2025
    tA, tB, tC = (dict((i, x) for i, x in enumerate(t[1])) for t in T.TEO_2026)
    Q = [
        (T1, 'Dé una definición aplicable al proceso de diseño y explique detalladamente qué aspectos del software se diseñan. Variante: liste y explique qué se diseña en un proyecto de desarrollo de un sistema de información y la diferencia entre diseñar la arquitectura y realizar el diseño detallado.',
         f'{M23B} · {PREG} · {VIEJO}', R_DISENO),
        (T1, 'Enumere y explique las características de un buen diseño.', PREG, R_BUEN),
        (T1, 'Mencione al menos cuatro conceptos básicos de diseño y describa brevemente cada uno.', PREG, R_CONCEPTOS),
        (T1, 'Defina qué es un principio de diseño y qué relación tiene con el concepto de patrón de diseño. Mencione y explique los principios de diseño de software básicos.', M23A, R_PRINCIPIO),
        (T1, 'Enuncie los principios SOLID y explique cada uno de ellos.', f'{PREG} · {VIEJO}', R_SOLID),
        (T1, 'Explique (cuatro) principios de diseño vinculados con el concepto de acoplamiento.', f'{N23A} · {M23B} · {PREG} · {VIEJO}', R_ACOPLAMIENTO),
        (T1, 'Explique cuatro principios de diseño vinculados con el concepto de cohesión.', f'{N23B} · {PREG}', R_COHESION),
        (T1, 'Mencione dos principios de diseño vinculados con el concepto de herencia; desarróllelos y explique por qué están vinculados.', PREG, R_HERENCIA),
        (T1, q25_3[0][0], P25_3, _guia(q25_3[0][1])),
        (T1, q25_2[0][0], P25_2, _guia(q25_2[0][1])),
        (T1, '¿De qué manera se ve afectado el principio de responsabilidad única (SRP) si una entidad contiene tanto lógica de negocio como lógica de persistencia?', N25B, R_SRP_PERS),
        (T1, 'Explique la afirmación «programar hacia la interfaz, no hacia la implementación». Indique al menos un patrón de diseño en el que se compruebe la aplicación de este principio y explique por qué, con un ejemplo y los diagramas de UML que considere adecuados.',
         f'{N23A} (obligatoria) · {M23A} · {PREG} · {VIEJO}', R_INTERFAZ + fig(fig_interfaz(), '86%')),
        (T1, 'Explique qué significa «favorecer la composición sobre la herencia». ¿Cuáles son los mecanismos de reutilización de la POO? Compárelos (caja blanca y caja negra, con al menos cinco aspectos) y presente un ejemplo propio de una misma situación resuelta con cada uno.',
         f'{PREG} · {VIEJO}', R_COMPOSICION),
        (T1, 'Defina delegación, explique cómo funciona y su diferencia con la colaboración entre objetos. Mencione un patrón en el que se aplique y explique dónde se utiliza y cómo, con los diagramas de UML que considere adecuados y una situación creada por usted.',
         f'{N23B} (obligatoria) · {M23A} · {M23B} · {PREG}', R_DELEGACION + fig(fig_delegacion(), '80%')),
        (T1, 'Realice un cuadro comparativo de las características, ventajas y desventajas de las relaciones de generalización, realización y agregación/composición, y modele con un diagrama de clases un ejemplo propio de cada una.',
         f'{VIEJO} · {PREG}', R_RELACIONES + fig(fig_relaciones(), '90%')),
        (T2, 'Según el libro de patrones de diseño de Gamma y otros, los patrones ayudan a: encontrar objetos, determinar la granularidad, especificar interfaces, especificar implementaciones, favorecer el reuso y diseñar para el cambio. Explique qué significa cada una de estas afirmaciones.',
         f'{M23A} · {VIEJO}', R_GAMMA_AYUDAN),
        (T2, 'Explique cómo se clasifican los patrones de diseño de Gamma y describa el propósito de un patrón de cada categoría. ¿Qué problemas generales de diseño intentan resolver?', f'{PREG} · {VIEJO}', R_CLASIF),
        (T2, 'Mencione al menos dos patrones que apliquen el concepto de delegación y dos que apliquen el concepto de interfaz. Indique la categoría de cada uno y explique cómo lo aplica.', PREG, R_DELEG_INTERFAZ),
        (T2, 'Realice un cuadro de doble entrada con al menos cinco principios de diseño orientados a objetos y tres patrones de diseño, explicando en cada celda si el principio se cumple o no en ese patrón y justificando la respuesta.', M23B, R_CUADRO),
        (T3, 'El patrón State permite cambiar el comportamiento de un objeto según su estado interno. a) ¿Cómo se relaciona con el encapsulamiento? b) ¿Qué problema de diseño evita al separar los estados en clases distintas? c) ¿Cómo se utiliza la delegación al implementarlo? Variante: ¿qué principios de diseño aplica?',
         f'{N25A} · {PREG}', R_STATE),
        (T3, 'Explique qué principios de diseño orientado a objetos se aplican en el patrón Strategy.', f'{VIEJO} · {PREG}', R_STRATEGY),
        (T3, T.TEO_2025_TM[0][0] + ' Variante: ¿cómo ayuda a reducir el acoplamiento entre componentes y qué beneficio tiene en sistemas que deben escalar o modificarse seguido? O: mencione qué principios se aplican en Observer y justifique.',
         f'{P25_TM} · {N25B} · {N23B} · {PREG}', _guia(T.TEO_2025_TM[0][1])),
        (T3, 'Mencione qué principios de diseño se aplican en el patrón Template Method. Justifique su respuesta.', f'{N23A} · {PREG}', R_TM),
        (T3, q25_1[0][0], P25_1, _guia(q25_1[0][1])),
        (T3, tC[1][1], P26C, _guia(tC[1][2])),
        (T3, tA[1][1], P26A, _guia(tA[1][2])),
        (T3, tB[1][1], P26B, _guia(tB[1][2])),
        (T4, 'La clase GestorDeUsuario necesita funcionalidades de autenticación, registro de actividad y envío de notificaciones, que ya están implementadas en las clases Autenticador, Logger y Notificador. ¿Cómo estructurarías el diseño para que GestorDeUsuario reutilice estas funcionalidades sin acoplarse fuertemente a ellas? Modele con un diagrama de clases (atributos y métodos, relaciones con navegabilidad y multiplicidad) y justifique.',
         f'{N25A} (opcional)', R_GESTOR + fig(fig_gestor_usuario(), '88%')),
        (T4, 'Estás desarrollando una plataforma que permite distintos tipos de juegos (ajedrez, damas, go). Todos deben implementar métodos como iniciarJuego(), realizarMovimiento() y verificarGanador(). ¿Cómo estructurarías la relación entre los juegos y la plataforma? Modele con un diagrama de clases y justifique.',
         f'{N25B} (opcional)', R_JUEGOS + fig(fig_juegos(), '82%')),
        (T4, o25_1q, P25_1, _guia(o25_1r)),
        (T4, o25_2q, P25_2, _guia(o25_2r)),
        (T4, o25_3q, P25_3, _guia(o25_3r)),
        (T4, T.TEO_2025_TM_OPC[0], P25_TM, _guia(T.TEO_2025_TM_OPC[1])),
        (T4, tA[2][1], P26A, _guia(tA[2][2])),
        (T4, tB[2][1], P26B, _guia(tB[2][2])),
        (T4, tC[2][1], P26C, _guia(tC[2][2])),
        (T5, '¿En qué consiste el problema de la impedancia? Explique cómo se resuelve la persistencia de diseños orientados a objetos en bases de datos relacionales.', f'{N23A} · {VIEJO} · {PREG}', R_IMPEDANCIA),
        (T5, 'Explique cómo se realiza el mapeo de clases a bases de datos relacionales (clases a tablas, asociaciones y herencia, con sus variantes) y desarrolle un ejemplo propio que incluya todas las posibilidades de mapeo para las relaciones.', PREG, R_MAPEO),
        (T5, 'Dado el principio de identidad de los objetos, ¿cómo evitamos tener objetos duplicados al materializarlos desde los datos de un registro persistente? Explique y presente un ejemplo concreto.', f'{N23B} · {PREG}', R_IDENTIDAD),
        (T5, 'Explique las dos posibilidades para resolver la persistencia de las clases en una base relacional (Super Objeto Persistente y esquema de persistencia) con sus ventajas y desventajas, o en un cuadro comparativo.', f'{M23B} (obligatoria) · {PREG}', R_MODELOS),
        (T5, 'Explique la incidencia de cada uno de los modelos para manejo de persistencia (Super Objeto Persistente y esquema de persistencia) en la arquitectura del software. Justifique considerando los principios de diseño.', f'{M23A} (obligatoria) · {PREG}', R_INCIDENCIA),
        (T5, q25_1[1][0], P25_1, _guia(q25_1[1][1])),
        (T5, T.TEO_2025_TM[1][0], P25_TM, _guia(T.TEO_2025_TM[1][1])),
        (T5, '¿Cómo se aplican los principios SOLID en el diseño de persistencia con la opción de correspondencia indirecta (esquema de persistencia)?', N25A, R_SOLID_ESQUEMA),
        (T5, q25_2[1][0], P25_2, _guia(q25_2[1][1])),
        (T5, q25_3[1][0], P25_3, _guia(q25_3[1][1])),
        (T5, tA[0][1], P26A, _guia(tA[0][2])),
        (T5, tB[0][1], P26B, _guia(tB[0][2])),
        (T5, tC[0][1], P26C, _guia(tC[0][2])),
        (T5, 'Respecto de un framework de persistencia: explique las ideas que se deben resolver al diseñarlo para una base relacional y asocie al menos tres con patrones de diseño. ¿Cuáles son los servicios básicos que debe dar (materializar y desmaterializar, commit y rollback)? ¿Qué significa «materialización perezosa»?', PREG, R_FRAMEWORK),
        (T5, 'Explique las características o criterios que debería soportar una base de datos orientada a objetos.', PREG, R_BDOO),
    ]
    temas = [T1, T2, T3, T4, T5]
    css = A.CSS + P1.CSS_EXTRA + """
    .pr { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 8pt 12pt; margin: 9pt 0; break-inside: auto; }
    .pr .en { font-weight: 700; color: #1e3a5f; break-after: avoid; }
    .pr .fte { font-size: 7.6pt; color: #64748b; margin: 1pt 0 4pt; }
    .pr table { width: 100%; } .pr td, .pr th { text-align: left; font-size: 8.4pt; vertical-align: top; }
    .pr p, .pr li { font-size: 9.2pt; }
    """
    indice = ''.join(f'<div>{i} · {t} <span style="color:#64748b">({sum(1 for q in Q if q[0] == t)})</span></div>' for i, t in enumerate(temas, 1))
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 3º parcial</small><h1>Preguntas del teórico, resueltas</h1>
    <p>Las preguntas de desarrollo de los parciales y del preguntero de la cátedra sobre principios, patrones y persistencia, sin repetir y con una respuesta corta y completa</p></div>
    <div class="enun"><b class="t">Cómo usarlo</b>
    <p>En 2023 el teórico eran cinco preguntas (a veces cuatro) y había que contestar tres, incluida la obligatoria (de 10 puntos; las otras, de 15). En 2025 fueron dos preguntas de 20 puntos más una de modelar con un diagrama de clases (opcional, hasta 5 puntos, o como tercera pregunta), y en 2026, tres preguntas (10, 15 y 15).
    Las de modelar piden siempre lo mismo: elegir la relación justa (generalización, realización de interfaz, composición con delegación) y dibujar el diagrama de clases con atributos, métodos, navegabilidad y multiplicidad, y justificar con principios: están juntas en el tema 4.</p>
    <p>Debajo de cada pregunta dice en qué parcial salió. Las del programa anterior valían 20 puntos; los temas siguen en el programa. La de evolución del software («estrategias de evolución, la de mantenimiento») ya no entra en el 3º parcial, pero sí en el teórico del final: está en la guía del final.</p></div>
    <div class="indice"><b class="t">Temas</b>{indice}</div>"""
    n = 0
    for t in temas:
        h += f'<h2>{t}</h2>'
        for (tt, en, fte, resp) in Q:
            if tt != t: continue
            n += 1
            h += f'<div class="pr"><div class="en">{n}. {en}</div><div class="fte">{fte}</div>{resp}</div>'
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>', n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true')
    a = ap.parse_args()
    q = armar_quiz()
    with open(os.path.join(RAIZ, 'quiz', 'dsi-3er-parcial.json'), 'w', encoding='utf-8') as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
    print('quiz/dsi-3er-parcial.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if not a.pdf:
        return
    doc, n = preguntero()
    print('preguntero', html_a_pdf(doc, os.path.join(MAT, 'teorico', 'preguntas-del-teorico-resueltas.pdf'), 'Diseño de Sistemas de Información · 3º parcial · Preguntas del teórico',
                                   'DSI · 3º parcial · Preguntas del teórico, resueltas'), 'págs.,', n, 'preguntas')


if __name__ == '__main__':
    main()
