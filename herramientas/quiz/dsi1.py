#!/usr/bin/env python3
"""Diseño de Sistemas de Información (DSI) · 1º parcial: quiz, preguntero, guía del práctico y parciales resueltos.

Arma:
- quiz/dsi-1er-parcial.json   preguntas de opción múltiple como las del parcial de 2026 (una o varias correctas), por tema,
                              más las 6 reales del 30/05/2026.
- material/diseno-de-sistemas-de-informacion/p1/teorico/preguntas-del-teorico-resueltas.pdf
      todas las preguntas de desarrollo de los parciales (2023 a 2025, recuperatorio y pregunteros), sin repetir, con respuesta.
- material/.../p1/practico/guia-del-practico.pdf   cómo se arma la máquina de estados, la vista de análisis y la secuencia.
- material/.../p1/parciales/1p-2026-creditin-resuelto.pdf y 1p-2025-cajas-de-seguridad-resuelto.pdf (dsi1_parciales.py),
  1p-2024-draft-nba, 1p-2023-kits-de-comida y 1p-2020-subtes-de-berlin (dsi1_mas_parciales.py).

Las fotos de los parciales no se publican (tienen nombres, legajos y notas de otros alumnos): van transcriptos.

Desde la raíz:
  python3 herramientas/quiz/dsi1.py          (el quiz)
  python3 herramientas/quiz/dsi1.py --pdf    (además, los cuatro PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import una, varias, vf, PRAC, html_a_pdf, RAIZ   # noqa: E402
import aco_parciales_2023 as A                              # noqa: E402
import dsi1_parciales as P                                  # noqa: E402
import dsi1_mas_parciales as M                              # noqa: E402
from dsi_diagramas import clases, maquina, secuencia        # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p1')
P26 = 'Parcial 30/05/2026'

# ───────────────────────── Quiz ─────────────────────────
PUD = [
    varias('¿Qué afirmaciones describen el propósito del flujo de trabajo de análisis en el PUD?',
           ['*Refinar y estructurar los requerimientos para comprenderlos con más precisión.', '*Obtener una descripción de los requerimientos fácil de mantener, que ayude a dar forma al sistema y a su arquitectura.',
            'Decidir el lenguaje de programación y la base de datos.', 'Escribir los casos de uso con el cliente.', '*Hacer una primera aproximación al diseño.'],
           'El análisis toma el modelo de casos de uso, lo refina y lo estructura en el lenguaje del desarrollador; es un primer corte del diseño. Lenguaje y base de datos son decisiones del diseño; escribir los CU con el cliente es del workflow de requerimientos.', PRAC),
    una('¿En qué fase del PUD el flujo de trabajo de análisis tiene más peso?',
        ['*Elaboración', 'Inicio', 'Construcción', 'Transición'],
        'En elaboración se analiza la mayoría de los casos de uso para lograr una arquitectura estable. En inicio se analiza poco (para delimitar alcance) y en construcción cada vez menos.', PRAC),
    varias('Comparando el modelo de casos de uso con el modelo de análisis, ¿qué es cierto?',
           ['*El modelo de casos de uso usa el lenguaje del cliente; el de análisis, el del desarrollador.', '*El modelo de casos de uso da una vista externa del sistema; el de análisis, una vista interna.',
            '*El modelo de casos de uso se estructura por casos de uso; el de análisis, por clases estereotipadas y paquetes.', 'El modelo de análisis puede tener redundancias e inconsistencias entre requerimientos.',
            '*El modelo de casos de uso funciona como contrato con el cliente.'],
           'El que puede tener redundancias e inconsistencias es el de casos de uso; el de análisis no debería tenerlas, porque los estructura y los precisa.', PRAC),
    una('¿Por qué no se analizan los requerimientos al mismo tiempo que se diseña e implementa?',
        ['*Para separar los problemas del dominio de las decisiones de la solución (lenguaje, plataforma, requerimientos no funcionales) y entender bien qué hay que hacer antes de decidir cómo.', 'Porque el PUD es en cascada.', 'Porque el análisis lo hace otro equipo.', 'Porque el diseño no usa UML.'],
        'El análisis razona sobre los aspectos internos sin las restricciones del entorno; el diseño le da forma al sistema cuidando requerimientos no funcionales y la implementación. Mezclarlos complica las dos cosas. El PUD es iterativo e incremental, no en cascada.', PRAC),
    varias('¿Qué propósitos corresponden al flujo de trabajo de <b>diseño</b> y no al de análisis?',
           ['*Comprender en profundidad los requerimientos no funcionales y las restricciones del lenguaje, la plataforma y el entorno.', '*Capturar las interfaces entre subsistemas.', '*Crear una abstracción sin costuras de la implementación.',
            'Dar una especificación más precisa de los requerimientos.', 'Describir el sistema en el lenguaje del desarrollador.'],
           'Las dos últimas son propósitos del análisis. Fue una pregunta trampa del parcial de 2026.', PRAC),
    varias('¿Qué trabajadores participan en el flujo de trabajo de análisis?',
           ['*Arquitecto', '*Ingeniero de casos de uso', '*Ingeniero de componentes', 'Especificador de casos de uso', 'Diseñador de interfaz de usuario'],
           'El arquitecto responde por la integridad del modelo de análisis y su arquitectura; el ingeniero de CU, por las realizaciones de CU-análisis; el ingeniero de componentes, por las clases y los paquetes del análisis. Los otros dos son de requerimientos.', PRAC),
    varias('¿Qué actividades forman el flujo de trabajo de análisis?',
           ['*Análisis de la arquitectura', '*Analizar un caso de uso', '*Analizar una clase', '*Analizar un paquete', 'Implementar un subsistema'],
           'Implementar un subsistema es del workflow de implementación.', PRAC),
    una('¿Qué significa «dominio del problema»?',
        ['*El ámbito del negocio que se quiere resolver: sus conceptos, reglas y restricciones, independiente de la tecnología.', 'Las clases de diseño y la arquitectura técnica.', 'El código fuente.', 'La base de datos elegida.'],
        'El dominio de la solución es el de las decisiones técnicas (arquitectura, tecnologías, componentes). Los requerimientos y el modelo de análisis están en el dominio del problema; el análisis lo modela en el lenguaje del desarrollador y prepara el paso al de la solución.', PRAC),
]
MODELO = [
    varias('¿Cuáles son artefactos del modelo de análisis?',
           ['*Clase del análisis', '*Realización de caso de uso–análisis', '*Paquete del análisis', '*Descripción de la arquitectura (vista del modelo de análisis)', 'Componente', 'Nodo'],
           'Componente y nodo son de implementación y despliegue.', PRAC),
    una('¿Qué estereotipo de clase de análisis modela la interacción entre el sistema y sus actores?',
        ['*Interfaz («boundary»)', 'Entidad («entity»)', 'Control («control»)', 'Utilidad («utility»)'],
        'Las de interfaz son las pantallas (y las interfaces con otros sistemas). En las secuencias de la cátedra es la Pantalla.', PRAC),
    una('¿Qué clase de análisis coordina, secuencia y controla a otros objetos y suele encapsular el control de un caso de uso?',
        ['*Control («control»)', 'Entidad («entity»)', 'Interfaz («boundary»)', 'Paquete'],
        'En la cátedra es el Gestor del caso de uso: recibe los mensajes de la pantalla y les pide cosas a las entidades. Es el patrón Controlador.', PRAC),
    una('Las clases de análisis que modelan información persistente y conceptos del dominio son de tipo…',
        ['*Entidad', 'Interfaz', 'Control', 'Actor'], 'Salen del modelo de dominio y del glosario: Cliente, Préstamo, Cuota, Estado.', PRAC),
    varias('¿Qué incluye una realización de caso de uso–análisis?',
           ['*Diagramas de clases (vista estática) con las clases que participan.', '*Diagramas de interacción (comunicación o secuencia) para cada escenario.', '*El flujo de sucesos–análisis y los requerimientos especiales.', 'El código de los métodos.', 'El diagrama de despliegue.'],
           'La realización es una colaboración que cuenta cómo se lleva a cabo un CU con clases de análisis y sus objetos. Tiene una dependencia «trace» hacia el CU que realiza.', PRAC),
    vf('Un paquete del análisis debería tener alta cohesión y poco acoplamiento con los otros paquetes.', True,
       'Los paquetes agrupan clases y realizaciones relacionadas (por ejemplo, por procesos del negocio o por actor) para dividir el sistema en piezas manejables.', PRAC),
    vf('En el análisis se modelan todas las clases del dominio en cada realización de caso de uso, aunque el escenario no las use.', False,
       'La vista estática de una realización lleva solo las clases necesarias para ese escenario. Es lo que piden en el parcial: «las clases necesarias», no todo el dominio.', PRAC),
]
UML = [
    varias('Sobre modelo, vista y diagrama en UML y el PUD, ¿qué es correcto?',
           ['*Un modelo es una simplificación completa del sistema desde un punto de vista (requerimientos, análisis, diseño…).', '*Una vista es una proyección del modelo que muestra un aspecto, y se dibuja con uno o más diagramas.',
            '*La misma clase puede aparecer en varias vistas.', 'Cada workflow usa un solo tipo de diagrama.', 'Si un diagrama está incompleto, el modelo deja de valer.'],
           'Los modelos se completan iteración a iteración, y cada workflow usa varios diagramas.', PRAC),
    varias('¿Cuáles son diagramas de <b>estructura</b> en UML 2.0?',
           ['*Clases', '*Objetos', '*Componentes', '*Despliegue', '*Paquetes', 'Máquina de estados', 'Secuencia'],
           'También son de estructura el de estructura compuesta y el de perfiles. Máquina de estados y secuencia son de comportamiento.', PRAC),
    varias('¿Cuáles son diagramas de <b>comportamiento</b> en UML 2.0?',
           ['*Casos de uso', '*Actividad', '*Máquina de estados', '*Secuencia', '*Comunicación', 'Componentes'],
           'Los de interacción (secuencia, comunicación, tiempos y visión global de la interacción) son un subgrupo de los de comportamiento.', PRAC),
    varias('¿Cuáles son diagramas de <b>interacción</b>?',
           ['*Secuencia', '*Comunicación', '*Tiempos', '*Visión global de la interacción', 'Actividad', 'Objetos'],
           'Actividad es de comportamiento pero no de interacción; objetos es de estructura.', PRAC),
    una('¿Qué diagrama destaca el <b>orden temporal</b> de los mensajes entre objetos?',
        ['*Secuencia', 'Comunicación', 'Objetos', 'Paquetes'],
        'El de comunicación muestra lo mismo pero destaca la organización estructural de los objetos (los enlaces) y numera los mensajes.', PRAC),
    una('¿Qué diagrama muestra los objetos con sus enlaces y los mensajes numerados (1, 1.1, 1.2…)?',
        ['*Comunicación', 'Secuencia', 'Tiempos', 'Clases'], 'Es el que usa el PUD original para la vista dinámica de las realizaciones de análisis.', PRAC),
    varias('¿Qué diagramas muestran <b>objetos</b> (instancias) y no clases?',
           ['*Objetos', '*Secuencia', '*Comunicación', 'Clases', 'Paquetes'],
           'El de objetos los muestra en un instante (estático); secuencia y comunicación, interactuando (dinámico).', PRAC),
    una('Para modelar abstracciones como Cliente, Préstamo y Cuota con sus atributos, responsabilidades y relaciones, el diagrama adecuado es…',
        ['*Diagrama de clases', 'Diagrama de secuencia', 'Diagrama de casos de uso', 'Diagrama de componentes'], 'Pregunta 1 del parcial de 2026.', P26),
    varias('¿Qué relación es una <b>dependencia</b> (y no una asociación)?',
           ['*El gestor recibe una Fecha como parámetro y la usa en un método.', '*Una clase usa a otra solo dentro de un método, sin guardarla como atributo.', 'Un Préstamo conoce siempre sus Cuotas.', 'Una Factura tiene sus DetallesFactura.'],
           'Dependencia es una relación de uso: si cambia el proveedor puede afectar al cliente, pero no hay un enlace estable entre los objetos. Las otras dos son asociaciones (la última, composición).', PRAC),
    una('Factura y DetalleFactura: el detalle no existe sin su factura y pertenece a una sola. ¿Qué relación es?',
        ['*Composición (rombo lleno del lado de Factura)', 'Agregación (rombo vacío)', 'Dependencia', 'Generalización'],
        'En la agregación la parte puede existir sola o compartirse (Equipo ◇— Jugador); en la composición vive y muere con el todo.', PRAC),
]
MAQ = [
    una('¿Para qué se usa el diagrama de máquina de estados en el modelo de análisis?',
        ['*Para modelar el comportamiento de los objetos de una clase de entidad a lo largo de su vida: sus estados y qué eventos, condiciones y métodos los hacen cambiar.', 'Para modelar el orden de los mensajes entre objetos.', 'Para mostrar la arquitectura física.', 'Para describir el flujo de un caso de uso.'],
        'Se usa en las clases cuyo comportamiento depende del estado (lo dicen las reglas de negocio). Ayuda a descubrir métodos y a validar los casos de uso.', PRAC),
    una('¿Cómo escribe la cátedra una transición en la máquina de estados?',
        ['*N. Caso de uso que la dispara [condición] /método()', '/método() [condición] evento', 'método(): condición', 'estado → estado'],
        'Por ejemplo: «3. Registrar pago de cuota de un préstamo [es la última cuota] /pagar()». El evento es el caso de uso (con su número) en el que pasa el cambio; la condición, solo si hace falta; y el método tiene que estar en la clase y ser el mensaje que recibe el objeto en la secuencia.', PRAC),
    vf('En la máquina de estados de la cátedra, un mismo caso de uso puede llevar a dos estados distintos, según la condición entre corchetes.', True,
       'Por ejemplo, «2. Evaluar solicitud de préstamo [y la evaluación es exitosa] /programar()» lleva a Programada y «2. Evaluar solicitud de préstamo [y la evaluación es negativa] /anular()», a Anulada.', PRAC),
    vf('El estado inicial es un pseudoestado: el objeto nunca está en él, y su transición lleva el new() que crea el objeto.', True, 'Por eso desde el círculo negro sale «/new()».', PRAC),
    vf('Todas las clases de entidad necesitan una máquina de estados.', False, 'Solo las que tienen estados significativos según las reglas de negocio (Préstamo, Cuota, Contrato…). Un Cliente o un TipoPrestamo no.', PRAC),
    varias('Si una regla dice «se debe registrar fecha, hora y responsable de cada cambio de estado», ¿cómo se modela?',
           ['*Con una clase CambioEstado (fechaHoraInicio, fechaHoraFin) asociada a Estado y al responsable.', '*El estado actual es el CambioEstado sin fechaHoraFin (esEstadoActual()).', 'Con un atributo estado de tipo texto en la clase.', 'No se modela en análisis.'],
           'Si solo importa la situación actual, alcanza con una asociación directa a Estado. Si hay historial o trazabilidad, va CambioEstado: para cambiar de estado se le pone fechaHoraFin al actual y se crea uno nuevo.', PRAC),
    varias('Dada la máquina de estados de PlanDePago del parcial de 2026, ¿qué reglas justifican sus transiciones?',
           ['*Si no se paga la primera cuota de un plan aprobado dentro de los 60 días de aprobado, queda abandonado.', '*Si pasan 60 días o más sin registrar pago de una cuota de un plan vigente, queda abandonado.',
            '*Al cobrarse la primera cuota, el plan pasa a vigente.', '*Al cobrarse la última cuota, el plan pasa a finalizado.', 'Al cobrarse la última cuota del plan, el Préstamo pasa a finalizado.'],
           'La máquina de estados es de una sola clase: lo que le pasa al Préstamo no aparece ahí. Pregunta 4 del parcial.', P26),
    una('¿Qué tiene que pasar entre la máquina de estados y la vista de clases para que sean consistentes?',
        ['*Los métodos de las transiciones tienen que estar en la clase de la máquina, y los estados tienen que poder representarse (por ejemplo, con Estado o CambioEstado).', 'Nada: son vistas independientes.', 'La máquina debe tener tantos estados como clases haya.', 'Los nombres de los estados tienen que ser métodos.'],
        'Además, esos métodos aparecen en algún diagrama de secuencia, recibidos por un objeto de esa clase.', PRAC),
]
REAL = [
    una('En las secuencias de la cátedra, ¿quién recibe el primer mensaje del actor?',
        ['*La pantalla («boundary»)', 'El gestor («control»)', 'Una entidad', 'La sesión'],
        'Actor → Pantalla: opcionX(); la pantalla se habilita (habilitarVentana()) y le avisa al gestor (opcionX()).', PRAC),
    una('¿Qué significa el asterisco en un mensaje como *esEstadoActual()?',
        ['*Que el mensaje se repite (iteración) sobre varios objetos', 'Que es asíncrono', 'Que es privado', 'Que crea el objeto'],
        'Se usa cuando el loop tiene un solo mensaje. Si hay varios, va un fragmento loop con su condición entre corchetes.', PRAC),
    una('¿Cómo averigua un Préstamo si está activo cuando sus estados se guardan con CambioEstado?',
        ['*Le pregunta *esEstadoActual() a sus CambioEstado y al actual le pide esActivo(), que le pregunta a su Estado.', 'El gestor busca el Estado y se lo compara.', 'Lee un atributo estado de tipo texto.', 'Le pregunta al Cliente.'],
        'Es el patrón Experto: cada objeto responde con la información que tiene, sin que el gestor navegue por todos.', PRAC),
    varias('Para pasar un objeto a un nuevo estado (con CambioEstado), ¿qué mensajes aparecen?',
           ['*El gestor busca el Estado: loop sobre :Estado con esAmbitoX() y esNombreEstado().', '*El gestor obtiene la fecha y hora actual.', '*El objeto le pone fechaHoraFin a su CambioEstado actual.', '*El objeto crea el nuevo CambioEstado con new(fechaHora, estado).', 'El gestor crea el CambioEstado y se lo asigna al objeto.'],
           'Crea el CambioEstado el objeto que los contiene (Creador); si lo creara el gestor, se acopla de más.', PRAC),
    una('¿Qué representa un fragmento <b>opt</b>?',
        ['*Mensajes que se ejecutan solo si se cumple la condición', 'Un ciclo', 'Dos caminos alternativos', 'Mensajes en paralelo'],
        'loop es un ciclo; alt, alternativas con varias condiciones; par, ejecución en paralelo.', PRAC),
    varias('¿Qué controles de consistencia hay que hacer entre la secuencia y la vista de clases?',
           ['*Cada objeto de la secuencia es de una clase que está en la vista.', '*Cada mensaje es un método de la clase que lo recibe.', '*Si un objeto le manda mensajes a otro, debe haber una asociación navegable (o una dependencia) entre sus clases.', 'Cada atributo debe aparecer como mensaje.', 'Las clases de interfaz no van en la vista.'],
           'Es justo lo que se pregunta en «identifique las inconsistencias» (parcial 2023).', PRAC),
    vf('En la vista de análisis de la cátedra van la pantalla y el gestor además de las entidades.', True, 'La vista estática de la realización lleva las clases de interfaz, control y entidad que participan del escenario.', PRAC),
]
GRASP = [
    una('¿Cuál es el principio fundamental para asignar responsabilidades en el diseño orientado a objetos?',
        ['*Experto en información: asignarla a la clase que tiene la información necesaria para cumplirla.', 'Asignar todo al controlador.', 'Crear una clase por responsabilidad.', 'Asignarla a la clase de interfaz.'],
        'Es el GRASP más usado. Mantiene el encapsulamiento y, en general, el bajo acoplamiento.', PRAC),
    una('Según el patrón <b>Creador</b>, B debería crear instancias de A si…',
        ['*B contiene o agrega a A, registra a A, usa estrechamente a A o tiene los datos para inicializarlo', 'B es la clase de interfaz', 'A es una clase de control', 'B no conoce a A'],
        'Lo más preferible es que B contenga o agregue a A. El último criterio (tener los datos de inicialización) es aplicar Experto.', PRAC),
    una('En un sistema de ventas online, ¿quién debería crear los DetallePedido según Creador?',
        ['*El Pedido, porque contiene (compone) a sus detalles', 'El gestor del caso de uso', 'El Producto', 'El Cliente'],
        'Pedido ◆— DetallePedido: el pedido agrega sus detalles y tiene los datos para inicializarlos. Pregunta del recuperatorio.', PRAC),
    varias('Para Generar Plan de Pago (Préstamo → PlanDePago → DetallePlanPago), ¿cómo se distribuyen las responsabilidades?',
           ['*PlanDePago crea sus DetallePlanPago.', 'El Gestor crea el PlanDePago y los DetallePlanPago.', '*El Préstamo crea el PlanDePago.', 'El Préstamo crea el PlanDePago y los DetallePlanPago.', '*El Gestor obtiene el Préstamo para el que se genera el plan.'],
           'Creador (quien contiene crea), Bajo acoplamiento (el gestor no crea objetos que no conoce directamente) y Controlador (el gestor coordina). Pregunta 6 del parcial.', P26),
    una('¿Qué resuelve el patrón <b>Controlador</b>?',
        ['*Quién recibe y coordina un evento del sistema que llega desde la interfaz', 'Quién crea los objetos', 'Quién guarda los datos', 'Cómo se dibuja la pantalla'],
        'Se lo asigna a una clase que representa el sistema (controlador de fachada) o, como en la cátedra, el caso de uso (Gestor). La pantalla no tiene lógica del negocio.', PRAC),
    una('Si la pantalla busca los préstamos del cliente y calcula el saldo ella misma, ¿qué patrón se rompe primero?',
        ['*Controlador (y alta cohesión)', 'Creador', 'Polimorfismo', 'Ninguno'],
        'La interfaz solo muestra y toma datos: delega los eventos del sistema en el controlador, que coordina a las entidades.', PRAC),
    una('¿Qué busca el patrón <b>Bajo acoplamiento</b>?',
        ['*Asignar responsabilidades para que cada clase dependa de pocas otras, y así soporte cambios y se reutilice más', 'Que cada clase tenga muchos atributos', 'Que todo pase por el gestor', 'Que no haya asociaciones'],
        'Responde a «¿cómo dar soporte a una dependencia escasa y a un aumento de la reutilización?». Se evalúa junto con los otros patrones: Experto y Creador suelen llevar a bajo acoplamiento.', PRAC),
    una('¿Qué busca el patrón <b>Alta cohesión</b>?',
        ['*Que las responsabilidades de una clase estén muy relacionadas y enfocadas', 'Que una clase haga todo el caso de uso', 'Que las clases estén muy relacionadas entre sí', 'Que la interfaz tenga la lógica'],
        'Una clase con responsabilidades dispersas es difícil de entender, mantener y reutilizar.', PRAC),
    varias('¿Cuáles son responsabilidades del <b>hacer</b> de un objeto?',
           ['*Hacer algo él mismo (crear un objeto, hacer un cálculo)', '*Iniciar una acción en otros objetos', '*Controlar y coordinar actividades de otros objetos', 'Conocer sus atributos', 'Conocer los objetos relacionados'],
           'Las del conocer son: sus datos privados, los objetos relacionados y lo que puede derivar o calcular.', PRAC),
    vf('«El patrón Creador es una especialización del patrón Experto» es una afirmación razonable.', True,
       'Creador elige, entre los candidatos, al que contiene, registra o tiene los datos de inicialización del objeto: es decir, al experto en la creación. La diferencia es que Experto sirve para cualquier responsabilidad y Creador solo para crear.', PRAC),
    una('¿En qué actividad del flujo de análisis se aplican principalmente los patrones GRASP?',
        ['*Analizar un caso de uso (y analizar una clase), al repartir el comportamiento entre los objetos', 'Análisis de la arquitectura', 'Analizar un paquete', 'En el despliegue'],
        'Al hacer la realización de CU-análisis se decide qué objeto hace qué: eso es asignar responsabilidades.', PRAC),
]


def preguntas_reales():
    out = []
    for n, (en, ops, ok, pq) in enumerate([
        ('Durante el análisis se construyen vistas y modelos con diagramas de UML. ¿Qué afirmaciones reflejan bien la relación entre vista, modelo y diagrama?',
         ['Con los diagramas de UML se construyen vistas que integran un modelo.', 'Distintas vistas pueden describir el mismo elemento desde perspectivas diferentes.', 'Un diagrama incompleto invalida todo el modelo de análisis.', 'Con un mismo diagrama se pueden construir vistas diferentes según la necesidad.', 'Cada workflow se asocia con un único diagrama UML.'], 'ABD',
         'Los modelos se completan iteración a iteración (C es falsa) y cada workflow usa varios diagramas (E es falsa).'),
        ('¿Cuáles de los siguientes son artefactos contenidos en el Modelo de Análisis?',
         ['Realizaciones de casos de uso de análisis.', 'Código fuente del sistema.', 'Clases de análisis.', 'Paquetes de análisis.', 'Scripts de base de datos.'], 'ACD',
         'Código y scripts son de implementación.'),
        ('¿Cuál de las siguientes afirmaciones se corresponde con el propósito del flujo de trabajo de análisis?',
         ['Permite una especificación más precisa de los requerimientos.', 'Se describe usando el lenguaje del desarrollador.', 'Obtiene una comprensión profunda de aspectos relacionados con requerimientos no funcionales y restricciones del entorno de implementación.', 'Captura interfaces entre subsistemas.', 'Crea una abstracción de la implementación del sistema.'], 'AB',
         'C, D y E son propósitos del diseño.')]):
        out.append(varias(en, ['*' + o if 'ABCDE'[i] in ok else o for i, o in enumerate(ops)], pq, P26))
    return out


# De los teóricos de 2017, 2021 y 2022 y los pregunteros de alumnos (RAR «parciales viejos»)
PUD += [
    varias('El PUD da tres opciones respecto del modelo de análisis. ¿Cuáles son?',
           ['*Usarlo y mantenerlo consistente durante toda la vida del sistema.', '*Usarlo como herramienta transitoria y dejar de mantenerlo al empezar el diseño.',
            '*No usar modelo de análisis y analizar dentro de la captura de requisitos o del diseño.', 'Reemplazarlo por el modelo de despliegue.'],
           'Se elige por costo-beneficio: mantenerlo conviene en sistemas complejos y de larga vida; transitorio, en complejidad media; sin modelo, solo en sistemas simples.', '1º parcial 2017'),
    vf('En el flujo de análisis, «dirigido por casos de uso» significa que por cada caso de uso hay una realización de caso de uso–análisis que mantiene la trazabilidad con él.', True,
       'Los casos de uso son la entrada y la unidad de trabajo del análisis; además deciden qué se analiza en cada iteración.', '1º parcial 2022'),
]
UML += [
    varias('¿Qué partes tiene el modelo conceptual de UML 2.0?',
           ['*Bloques de construcción: elementos, relaciones y diagramas.', '*Reglas para combinar los bloques (nombres, alcance, visibilidad, integridad, ejecución).',
            '*Mecanismos comunes: especificaciones, adornos, divisiones comunes y mecanismos de extensibilidad.', 'Fases, iteraciones y workflows.'],
           'Fases, iteraciones y workflows son del PUD, no de UML.', '1º parcial 2017'),
    una('¿Qué es un estereotipo en UML?',
        ['*Un mecanismo de extensibilidad que crea un tipo nuevo de elemento a partir de uno existente, como «boundary», «control» y «entity».', 'Un diagrama de comportamiento.',
         'Una relación entre clases.', 'Un tipo de caso de uso abstracto.'],
        'Los estereotipos se escriben entre «» o con un ícono; con los valores etiquetados y las restricciones son los mecanismos de extensibilidad de UML.', 'Pregunteros de alumnos'),
    varias('¿Cuáles de estos diagramas NO se usan para construir artefactos del modelo de análisis?',
           ['*Componentes.', '*Despliegue.', 'Secuencia.', 'Máquina de estados.', '*Estructura compuesta.'],
           'Componentes, despliegue y estructura compuesta describen la solución física (diseño e implementación). Secuencia y máquina de estados sí se usan en análisis.', 'Pregunteros de alumnos'),
]


def armar_quiz():
    S = lambda t, d, ps: dict(titulo=t, descripcion=d, preguntas=ps)
    secs = [S('Proceso unificado y flujo de análisis', 'Propósito del análisis, fases, trabajadores, actividades y dominio del problema', PUD),
            S('Modelo de análisis', 'Artefactos, clases de análisis (entidad, interfaz y control) y realizaciones de casos de uso', MODELO),
            S('UML 2.0', 'Modelos, vistas y diagramas; estructura, comportamiento e interacción; relaciones', UML),
            S('Máquina de estados', 'Estados, transiciones, CambioEstado y consistencia con las clases', MAQ),
            S('Realizaciones y diagrama de secuencia', 'Convenciones de la cátedra, fragmentos y controles de consistencia', REAL),
            S('Patrones GRASP y responsabilidades', 'Experto, Creador, Controlador, Bajo acoplamiento, Alta cohesión; hacer y conocer', GRASP),
            S('Parcial del 30/05/2026', 'Las preguntas de opción múltiple que no entraron en los otros temas', preguntas_reales())]
    return dict(titulo='DSI · 1º parcial', descripcion='Teoría del 1º parcial en el formato del parcial: opción múltiple con una o varias correctas (si marcás una incorrecta, la pregunta vale 0).', secciones=secs)


# ───────────────────────── Preguntero del teórico ─────────────────────────
F23A, F23B, F23C, F23D, RECU, PREG = ('1º parcial 3K2 · 21/05/2023', '1º parcial 2023 (otro tema)', 'Tema A', '1º parcial 2023 · el de nota 10',
                                       'Recuperatorio', 'Pregunteros de la cátedra')


def fig_relaciones():
    return clases({'Gestor': dict(x=4, y=4, w=90, est='control'), 'Fecha': dict(x=150, y=4, w=80),
                   'Cliente': dict(x=280, y=4, w=90), 'Prestamo': dict(x=420, y=4, w=90),
                   'Equipo': dict(x=4, y=90, w=90), 'Jugador': dict(x=150, y=90, w=90),
                   'Factura': dict(x=280, y=90, w=90), 'Detalle': dict(x=420, y=90, w=90)},
                  [('Gestor', 'Fecha', 'usa', 'dep'), ('Cliente', 'Prestamo', 'prestamo 0..*', 'nav'),
                   ('Equipo', 'Jugador', 'jugador 1..*', 'agr'), ('Factura', 'Detalle', 'detalle 1..*', 'comp')], 520, 150)


def fig_consistencia():
    m = maquina({'Pendiente': (110, 40), 'Pagado': (330, 40), 'Anulado': (110, 120)},
                [('Pendiente', 'Pagado', '/pagar()', (220, 30), None), ('Pendiente', 'Anulado', '/anular()', (60, 85), None), ('Pagado', 'F0', '', (0, 0), None)],
                470, 160, iniciales=[(20, 40, 'Pendiente', '/new()', (40, 30))], finales=[(440, 40)])
    c = clases({'GestorPago': dict(x=4, y=4, w=120, est='control', met=['tomarConfirmacion()']),
                'Pedido': dict(x=180, y=4, w=110, at=['numero', 'total'], met=['new()', 'pagar()', 'anular()']),
                'Estado': dict(x=340, y=4, w=100, at=['nombre'], met=['esPagado()'])},
               [('GestorPago', 'Pedido', '', 'dep'), ('Pedido', 'Estado', 'estado 1', 'nav')], 450, 120)
    s = secuencia([('g', ':GestorPago', 'control'), ('p', 'actual:Pedido', 'entity'), ('e', ':Estado', 'entity')],
                  [('m', 'g', 'g', 'tomarConfirmacion()'), ('loop', 'por cada estado', 'g', 'e'), ('m', 'g', 'e', 'esPagado()'), ('fin',), ('m', 'g', 'p', 'pagar(pagado)')],
                  ancho_col=120)[0]
    return m, c, s


def fig_creador():
    c = clases({'GestorPedido': dict(x=4, y=4, w=120, est='control'), 'Pedido': dict(x=180, y=4, w=110, met=['agregarDetalle()']),
                'DetallePedido': dict(x=375, y=4, w=110, at=['cantidad', 'precio'], met=['new()']), 'Producto': dict(x=375, y=110, w=110, met=['getPrecio()'])},
               [('GestorPedido', 'Pedido', '', 'dep'), ('Pedido', 'DetallePedido', 'detalle 1..*', 'comp'), ('DetallePedido', 'Producto', 'producto 1', 'nav')], 490, 180)
    s = secuencia([('g', ':GestorPedido', 'control'), ('p', 'actual:Pedido', 'entity'), ('d', 'nuevo:DetallePedido', 'entity'), ('pr', 'sel:Producto', 'entity')],
                  [('m', 'g', 'p', 'agregarDetalle(producto, cantidad)'), ('m', 'p', 'pr', 'getPrecio()'), ('m', 'p', 'd', 'new(cantidad, precio, producto)')], ancho_col=130)[0]
    return c, s


def fig_controlador():
    bien = secuencia([('a', 'Cliente', 'actor'), ('p', ':PantallaPago', 'boundary'), ('g', ':GestorPago', 'control'), ('c', ':Cuota', 'entity')],
                     [('m', 'a', 'p', 'tomarConfirmacion()'), ('m', 'p', 'g', 'tomarConfirmacion()'), ('m', 'g', 'c', 'pagar()')], ancho_col=120)[0]
    mal = secuencia([('a', 'Cliente', 'actor'), ('p', ':PantallaPago', 'boundary'), ('c', ':Cuota', 'entity')],
                    [('m', 'a', 'p', 'tomarConfirmacion()'), ('m', 'p', 'c', 'pagar()'), ('m', 'p', 'p', 'calcularSaldo()')], ancho_col=120)[0]
    return bien, mal


def preguntero():
    rel = fig_relaciones()
    mq, cl, sq = fig_consistencia()
    cc, cs = fig_creador()
    cb, cm = fig_controlador()
    fig = lambda svg, w='100%': f"<div class='svg' style='width:{w};margin:5pt auto'>{svg}</div>"
    Q = []  # (tema, pregunta, fuentes, respuesta)
    T1, T2, T3, T4 = 'Proceso unificado y flujo de análisis', 'UML 2.0', 'Máquina de estados y consistencia entre vistas', 'Patrones GRASP y responsabilidades'
    Q += [
        (T1, '¿Cuál es el propósito del workflow de análisis? Explique qué rol tiene el análisis en el ciclo de vida iterativo e incremental del PUD.', PREG,
         '<p>El análisis toma los requerimientos capturados (modelo de casos de uso) y los <b>refina y estructura</b> para entenderlos con más precisión y obtener una descripción <b>fácil de mantener</b> que ayude a dar forma al sistema y a su arquitectura. Se escribe en el <b>lenguaje del desarrollador</b>, puede ser más formal y funciona como una <b>primera aproximación al diseño</b>.</p>'
         '<p><b>En el ciclo de vida:</b> en <b>inicio</b> se analiza poco, lo justo para delimitar el alcance; en <b>elaboración</b> tiene su mayor peso, porque se analizan los casos de uso más importantes para lograr una arquitectura estable; en <b>construcción</b> disminuye (se analizan los CU que faltan) y en transición casi no hay. En cada iteración el modelo de análisis crece con las nuevas realizaciones.</p>'),
        (T1, '¿Por qué no analizamos los requerimientos al mismo tiempo que diseñamos e implementamos el sistema?', PREG,
         '<p>Porque son intereses distintos. El análisis estudia <b>qué</b> tiene que hacer el sistema y cómo se reparte ese comportamiento entre objetos, sin las restricciones de la tecnología. El diseño le da <b>forma</b> considerando requerimientos no funcionales, el lenguaje, la plataforma, la base de datos y la reutilización. Hacerlo todo junto mezcla problemas del dominio con decisiones de la solución y complica las dos cosas.</p>'
         '<p>Separarlo permite: entender bien los requerimientos antes de decidir; tener una visión general del sistema más fácil de explicar; planificar y repartir el trabajo; y usar el mismo análisis como base para diseños distintos (otra plataforma, otra versión).</p>'),
        (T1, 'Compare el modelo de casos de uso con el modelo de análisis.', PREG,
         '<table><tr><th>Modelo de casos de uso</th><th>Modelo de análisis</th></tr>'
         '<tr><td>Lenguaje del cliente</td><td>Lenguaje del desarrollador</td></tr>'
         '<tr><td>Vista externa del sistema</td><td>Vista interna del sistema</td></tr>'
         '<tr><td>Se estructura por casos de uso</td><td>Se estructura por clases estereotipadas y paquetes</td></tr>'
         '<tr><td>Contrato entre el cliente y los desarrolladores</td><td>Lo usan los desarrolladores para entender cómo darle forma al sistema</td></tr>'
         '<tr><td>Puede tener redundancias e inconsistencias</td><td>No debería tenerlas</td></tr>'
         '<tr><td>Captura la funcionalidad del sistema</td><td>Esboza cómo llevarla a cabo; primer corte del diseño</td></tr>'
         '<tr><td>Define los casos de uso</td><td>Define realizaciones de casos de uso (una por CU)</td></tr></table>'),
        (T1, '¿Qué significan los conceptos «dominio del problema» y «dominio de la solución»? Relaciónelos con las diferencias entre los modelos resultantes del análisis y los requerimientos, e identifique los diagramas de UML 2.0 utilizados para generar los modelos.', f'{F23B} · {F23D} · {PREG}',
         '<p><b>Dominio del problema:</b> el ámbito del negocio que el sistema tiene que resolver: sus conceptos, reglas, restricciones y usuarios, sin pensar en la tecnología. <b>Dominio de la solución:</b> el de las decisiones técnicas que lo resuelven: arquitectura, componentes, lenguaje, base de datos.</p>'
         '<p>Los <b>requerimientos</b> describen el problema desde afuera y en el lenguaje del cliente (modelo de casos de uso, modelo de dominio, glosario). El <b>análisis</b> sigue en el dominio del problema, pero lo describe por dentro y en el lenguaje del desarrollador: con clases de análisis y realizaciones que dicen qué objetos colaboran. Es el puente hacia el dominio de la solución, al que se entra en el diseño.</p>'
         '<p><b>Diagramas:</b> en requerimientos, casos de uso, clases (modelo de dominio) y actividad; en análisis, clases (vista estática de cada realización), comunicación o secuencia (vista dinámica), máquina de estados (clases con estados) y paquetes.</p>'),
        (T1, '¿Qué artefactos, trabajadores y actividades tiene el workflow de análisis?', PREG,
         '<p><b>Artefactos:</b> modelo de análisis, clase del análisis, realización de caso de uso–análisis, paquete del análisis y descripción de la arquitectura (vista del modelo de análisis).</p>'
         '<p><b>Trabajadores y actividades:</b> el <b>arquitecto</b> hace el análisis de la arquitectura (identifica paquetes, clases de entidad obvias y requerimientos especiales comunes). El <b>ingeniero de casos de uso</b> analiza un caso de uso (identifica las clases necesarias, reparte el comportamiento entre sus objetos y captura requerimientos especiales). El <b>ingeniero de componentes</b> analiza una clase (responsabilidades, atributos, relaciones) y analiza un paquete (que sea cohesivo y poco acoplado).</p>'),
        (T1, 'Describa las clases de análisis.', PREG,
         '<ul><li><b>Entidad («entity»):</b> información persistente y conceptos del dominio (Préstamo, Cuota, Estado). Salen del glosario y del modelo de dominio.</li>'
         '<li><b>Interfaz («boundary»):</b> la interacción entre el sistema y sus actores (pantallas, interfaces con otros sistemas o dispositivos). Solo muestran y toman datos.</li>'
         '<li><b>Control («control»):</b> coordinación, secuencia, transacciones y control de otros objetos; encapsula el control de un caso de uso. En la cátedra es el <i>Gestor</i>.</li></ul>'
         '<p>Se centran en los requerimientos funcionales; los no funcionales se dejan como requerimientos especiales para el diseño.</p>'),
    ]
    Q += [
        (T2, '¿Qué relación hay entre modelo, vista y diagrama en UML y el PUD?', P26,
         '<p>Un <b>modelo</b> es una simplificación completa del sistema desde un punto de vista (requerimientos, análisis, diseño, implementación…). Una <b>vista</b> es una proyección del modelo que muestra un aspecto (estático, dinámico…), y se dibuja con uno o más <b>diagramas</b>, que son la representación gráfica. La misma clase aparece en varias vistas, el mismo tipo de diagrama sirve para vistas distintas (el de clases, para el dominio y para la vista estática de una realización), y los modelos se completan de a poco: un diagrama incompleto no invalida el modelo.</p>'),
        (T2, 'Mencione y describa los diagramas de UML 2.0 que se clasifican como diagramas de estructura.', PREG,
         '<ul><li><b>Clases:</b> clases, interfaces y sus relaciones. Es el más usado (dominio, análisis, diseño).</li><li><b>Objetos:</b> instancias y sus enlaces en un momento dado.</li>'
         '<li><b>Componentes:</b> la organización del software en componentes y sus interfaces.</li><li><b>Despliegue:</b> los nodos de hardware y qué artefactos corren en cada uno.</li>'
         '<li><b>Paquetes:</b> cómo se agrupan los elementos del modelo y sus dependencias.</li><li><b>Estructura compuesta:</b> la estructura interna de una clase y sus partes.</li><li><b>Perfiles:</b> extensiones de UML con estereotipos.</li></ul>'),
        (T2, '¿Cuáles son los diagramas de UML 2.0 que modelan el comportamiento del software? Explique el propósito de cada uno, los conceptos que modela y en qué workflows del PUD se los puede utilizar.', PREG,
         '<table><tr><th>Diagrama</th><th>Propósito y conceptos</th><th>Workflows</th></tr>'
         '<tr><td>Casos de uso</td><td>Qué hace el sistema para sus actores: actores, CU, include/extend</td><td>Requerimientos</td></tr>'
         '<tr><td>Actividad</td><td>Flujos de trabajo o algoritmos: acciones, decisiones, paralelismo, calles</td><td>Requerimientos (negocio), análisis y diseño</td></tr>'
         '<tr><td>Máquina de estados</td><td>Ciclo de vida de los objetos de una clase: estados, transiciones, eventos, guardas y acciones</td><td>Análisis y diseño</td></tr>'
         '<tr><td>Secuencia</td><td>Mensajes entre objetos en el tiempo: líneas de vida, mensajes, fragmentos</td><td>Análisis, diseño y pruebas</td></tr>'
         '<tr><td>Comunicación</td><td>Lo mismo destacando los enlaces entre objetos; mensajes numerados</td><td>Análisis (es el del PUD) y diseño</td></tr>'
         '<tr><td>Tiempos</td><td>Cambios de estado de una línea de vida en un eje de tiempo con restricciones</td><td>Diseño (tiempo real)</td></tr>'
         '<tr><td>Visión global de la interacción</td><td>Un diagrama de actividad cuyos nodos son interacciones</td><td>Análisis y diseño</td></tr></table>'),
        (T2, '¿Qué modelan los diagramas de interacción? Describa cada uno de ellos.', f'{PREG} · {F23D}',
         '<p>Modelan la parte <b>dinámica</b>: cómo colaboran los objetos intercambiando mensajes para llevar a cabo un comportamiento (un escenario de un caso de uso). Son cuatro:</p>'
         '<ul><li><b>Secuencia:</b> destaca el <b>orden temporal</b> de los mensajes; líneas de vida verticales, mensajes horizontales, fragmentos combinados (loop, opt, alt). Es el tema central del práctico.</li>'
         '<li><b>Comunicación:</b> destaca la <b>organización estructural</b>: los objetos con sus enlaces y los mensajes numerados (1, 1.1, 1.2) sobre los enlaces.</li>'
         '<li><b>Tiempos:</b> cómo cambia el estado de una o más líneas de vida a lo largo de un eje de tiempo, con restricciones temporales.</li>'
         '<li><b>Visión global de la interacción:</b> combina actividad e interacción: cada nodo es una interacción o una referencia a otra.</li></ul>'),
        (T2, '¿Cuáles son los diagramas de UML 2.0 que modelan objetos (instancias de clases)? Descríbalos y diga en qué workflow se usan.', PREG,
         '<p>El de <b>objetos</b> muestra instancias y sus enlaces en un momento dado (una foto); sirve para validar un diagrama de clases con un ejemplo concreto (análisis y diseño). Los de <b>interacción</b> (secuencia, comunicación, tiempos) también muestran objetos, pero colaborando: se usan para las realizaciones de casos de uso en análisis y diseño, y en pruebas para describir escenarios. Los nombres son <i>instancia:Clase</i> (por ejemplo, <i>actual:Sesion</i>, <i>:Cuota</i>).</p>'),
        (T2, '¿Cuáles son los diagramas que UML 2.0 propone para crear modelos durante el workflow de análisis? Explique qué modela cada uno y cuál es la trazabilidad entre ellos (controles de consistencia).', PREG,
         '<ul><li><b>Clases:</b> las clases de análisis (interfaz, control, entidad) con atributos, responsabilidades y relaciones: vista estática de cada realización.</li>'
         '<li><b>Comunicación o secuencia:</b> cómo los objetos realizan cada escenario: vista dinámica de la realización.</li>'
         '<li><b>Máquina de estados:</b> el ciclo de vida de las clases de entidad que tienen estados según las reglas de negocio.</li>'
         '<li><b>Paquetes:</b> cómo se agrupan clases y realizaciones en paquetes del análisis.</li></ul>'
         '<p><b>Trazabilidad:</b> la realización tiene una dependencia «trace» al caso de uso que realiza. Cada objeto de la interacción es de una clase del diagrama de clases; cada mensaje es un método de la clase que lo recibe; si un objeto le manda mensajes a otro, sus clases están asociadas (o hay una dependencia); los métodos de las transiciones de la máquina están en la clase y aparecen en alguna secuencia; los estados se pueden representar en la estructura (Estado o CambioEstado); y cada clase está en algún paquete.</p>'),
        (T2, 'Realice un cuadro comparativo de 3 diagramas de UML 2.0 de comportamiento con al menos 5 aspectos.', 'Resumen de un alumno',
         '<table><tr><th>Aspecto</th><th>Máquina de estados</th><th>Secuencia</th><th>Actividad</th></tr>'
         '<tr><td>Qué modela</td><td>El ciclo de vida de los objetos de una clase</td><td>La colaboración de varios objetos en un escenario</td><td>Un flujo de trabajo o un algoritmo</td></tr>'
         '<tr><td>Elementos</td><td>Estados, transiciones, eventos, guardas, acciones</td><td>Líneas de vida, mensajes, fragmentos</td><td>Acciones, decisiones, fork/join, calles</td></tr>'
         '<tr><td>Alcance</td><td>Una clase, todos sus casos de uso</td><td>Un escenario de un caso de uso</td><td>Un proceso, puede cruzar casos de uso</td></tr>'
         '<tr><td>Muestra el tiempo</td><td>Como secuencia de estados</td><td>Explícito, de arriba hacia abajo</td><td>Como orden de las acciones</td></tr>'
         '<tr><td>Workflows</td><td>Análisis y diseño</td><td>Análisis, diseño y pruebas</td><td>Requerimientos (negocio), análisis y diseño</td></tr>'
         '<tr><td>Qué ayuda a descubrir</td><td>Métodos y reglas de negocio de la clase</td><td>Responsabilidades (métodos) de cada clase</td><td>Pasos, decisiones y responsables del proceso</td></tr></table>'),
        (T2, 'Explique la diferencia entre dependencia, asociación y agregación. Incluya una definición, un ejemplo propio y un mini diagrama UML de cada una.', RECU,
         '<ul><li><b>Dependencia:</b> relación de <b>uso</b>: una clase usa a otra (como parámetro o dentro de un método) sin guardarla; si cambia la usada, puede afectar a la que usa. Línea punteada con flecha. <i>Ej.: el Gestor usa una Fecha.</i></li>'
         '<li><b>Asociación:</b> relación <b>estructural</b>: los objetos de una clase están enlazados a los de la otra de forma estable. Tiene nombre de rol, multiplicidad y navegabilidad. <i>Ej.: un Cliente conoce sus Préstamos (0..*).</i></li>'
         '<li><b>Agregación:</b> una asociación <b>todo–parte</b> débil: la parte puede existir sin el todo o compartirse. Rombo vacío del lado del todo. <i>Ej.: un Equipo tiene Jugadores.</i></li>'
         '<li><b>Composición</b> (por si la piden): todo–parte fuerte: la parte pertenece a un solo todo y vive y muere con él. Rombo lleno. <i>Ej.: Factura y sus Detalles.</i></li></ul>' + fig(rel, '80%')),
    ]
    Q += [
        (T3, '¿Para qué se utiliza el diagrama de máquina de estados en el contexto del modelo de análisis? Elabore un ejemplo propio y modele las vistas que considere necesarias.', F23A,
         '<p>Para modelar el <b>comportamiento de los objetos de una clase de entidad</b> a lo largo de su vida, cuando ese comportamiento depende de su estado: qué estados tiene, qué eventos y condiciones lo hacen cambiar y qué método se ejecuta. Es la herramienta para modelar las <b>reglas de negocio</b> que hablan de estados. Además ayuda a descubrir métodos de la clase (cada transición), a ver qué casos de uso afectan a la clase y a validar que no falte ninguno.</p>'
         '<p>Notación: estado inicial (pseudoestado) con <i>/new()</i>; transiciones <i>evento [guarda] /método()</i>, donde la cátedra pone como evento el caso de uso que dispara el cambio, con su número (<i>«3. Registrar pago de cuota de un préstamo [es la última cuota] /pagar()»</i>); autotransiciones; estado final. Ejemplo: un Pedido se crea Pendiente; si se paga pasa a Pagado (final) y si se anula, a Anulado. Las vistas que se necesitan son la máquina, la clase (con los métodos de las transiciones y su Estado) y la secuencia donde se manda <i>pagar()</i>; están en la pregunta siguiente.</p>'),
        (T3, '¿Cuál es la importancia de mantener la consistencia entre las vistas en la construcción del software? En el contexto del modelo de análisis elabore un ejemplo propio (simplificado) y mencione concretamente dónde se evidencia la consistencia entre la vista de máquina de estados, la de comunicación (o secuencia) y la de estructura de clases.', f'{F23D} (obligatoria) · {PREG}',
         '<p>Cada vista muestra un aspecto del mismo sistema. Si se contradicen (un mensaje que no es método de nadie, un estado que no se puede guardar, una navegación que no existe), el modelo es ambiguo, se construye mal y es difícil de mantener. La consistencia garantiza que todas describen lo mismo.</p>'
         + fig(mq, '62%') + fig(cl, '62%') + fig(sq, '50%') +
         '<p><b>Dónde se ve:</b> <i>pagar()</i> es la transición de la máquina, es un método de Pedido y es el mensaje que el gestor le manda al pedido en la secuencia. <i>new()</i> de la transición inicial también está en la clase. Los estados de la máquina son objetos de Estado (Pedido tiene la asociación <i>estado</i>), y el gestor los recorre con <i>esPagado()</i>, que es un método de Estado. El gestor le puede mandar mensajes al pedido porque tiene una dependencia hacia Pedido.</p>'),
        (T3, 'Identifique las inconsistencias en fragmentos de artefactos de análisis (realización del CU Importar Grilla de Canal: vista dinámica, vista estática y máquina de estados de la clase Emisión). Explique qué problemas conllevan.', F23A,
         '<p>Lo que se mira, en orden:</p><ol><li><b>Mensajes sin método:</b> en la secuencia se le pregunta <i>esEstadoInformadaPorElCanal()</i> a <i>:Estado</i>, pero la clase Estado no tiene ese método; a la grilla se le manda <i>crearEmisionesPrograma()</i>, que no está en GrillaDeCanal.</li>'
         '<li><b>Transiciones sin método:</b> la máquina de Emisión tiene <i>/programar()</i>, que no está entre los métodos de Emisión ni aparece en la secuencia.</li>'
         '<li><b>Creación:</b> si un objeto hace <i>new()</i> a otro, tiene que ser su creador (lo contiene o lo registra) y el creado tiene que tener <i>new()</i>.</li>'
         '<li><b>Navegación y multiplicidad:</b> si la grilla tiene muchas emisiones, la asociación debe ser 1..* y navegable desde la grilla; si un objeto le habla a otro sin asociación ni dependencia, falta la relación.</li></ol>'
         '<p><b>Problemas:</b> el modelo no se puede implementar tal cual (habría que inventar métodos o relaciones), se pierden reglas de negocio (el cambio de estado que pide la máquina no ocurre en el caso de uso) y el que diseña o programa interpreta distinto cada vista.</p>'),
    ]
    Q += [
        (T4, '¿Cuál es la utilidad de los patrones GRASP? Explique su propósito, en qué actividad del flujo de análisis se usan, qué ventajas tiene aplicarlos bien y qué consecuencias tiene una asignación inadecuada de responsabilidades.', f'{F23C} · {PREG}',
         '<p>Un patrón es un par problema–solución con nombre que se aplica en contextos nuevos. Los <b>GRASP</b> (General Responsibility Assignment Software Patterns) son principios para <b>asignar responsabilidades</b> a las clases: decidir qué objeto conoce qué y qué objeto hace qué. Los de la cátedra son Experto, Creador, Controlador, Bajo acoplamiento y Alta cohesión.</p>'
         '<p>Se aplican al <b>analizar un caso de uso</b> (al repartir el comportamiento entre los objetos de la realización) y al <b>analizar una clase</b> (al definir sus responsabilidades). Bien aplicados dan clases cohesivas y poco acopladas: fáciles de entender, de mantener, de cambiar y de reutilizar. Mal aplicados dan clases «dios» que hacen todo, muchas dependencias, cambios que se propagan y código difícil de probar.</p>'),
        (T4, '¿Cuál es el principio fundamental en virtud del cual se asignan las responsabilidades en el diseño orientado a objetos?', PREG,
         '<p>El <b>Experto en información</b>: asignar cada responsabilidad a la clase que tiene la información necesaria para cumplirla. Por ejemplo, el saldo pendiente lo calcula el Préstamo, que conoce sus cuotas, y no el gestor. Mantiene el encapsulamiento y suele dar bajo acoplamiento y alta cohesión.</p>'),
        (T4, 'Las responsabilidades de un objeto son del conocer y del hacer. Desarrolle un caso propio en el que ejemplifique para una clase las responsabilidades del hacer: hacer algo en uno mismo, iniciar una acción en otros objetos y controlar y coordinar actividades en otros objetos. Agregue un ejemplo y un contraejemplo.', f'{F23D} · {F23C}',
         '<p><b>Del conocer:</b> sus datos (atributos), los objetos relacionados y lo que puede derivar o calcular. <b>Del hacer:</b></p>'
         '<ul><li><b>Hacer algo en uno mismo:</b> el Préstamo actualiza su saldo pendiente (<i>actualizarSaldo(monto)</i>) o crea su nuevo CambioEstado.</li>'
         '<li><b>Iniciar una acción en otros objetos:</b> el Préstamo le pide a su CambioEstado actual que se cierre (<i>setFechaHoraFin()</i>).</li>'
         '<li><b>Controlar y coordinar actividades en otros objetos:</b> el GestorPagoCuota recibe la confirmación y coordina a la cuota, al préstamo y a los estados en el orden del caso de uso.</li></ul>'
         '<p><b>Contraejemplo:</b> que la pantalla calcule el saldo o que el gestor le ponga la fecha de fin al CambioEstado del préstamo: hacen cosas que no les corresponden (baja cohesión y más acoplamiento). Los diagramas de la pregunta de Controlador muestran el caso.</p>'),
        (T4, '¿Quién debería encargarse de atender un evento del sistema? Explique el patrón Controlador con un ejemplo propio en el que se use y uno en el que no.', f'{PREG} · 3K5 2023',
         '<p><b>Controlador:</b> los eventos del sistema que llegan desde la interfaz se asignan a una clase que no es de interfaz y que representa el sistema (controlador de fachada) o el escenario del caso de uso (controlador de caso de uso: el <b>Gestor</b> de la cátedra). La pantalla solo muestra y toma datos, y delega.</p>'
         '<div class="dos"><div style="flex:1"><b>Se usa:</b>' + fig(cb) + '</div><div style="flex:1"><b>No se usa:</b>' + fig(cm) + '</div></div>'
         '<p>Sin controlador, la pantalla tiene lógica del negocio: no se puede cambiar la interfaz (web, móvil) sin tocar esa lógica, y la pantalla queda poco cohesiva y acoplada a las entidades.</p>'),
        (T4, '¿Quién debería ser el responsable de crear una nueva instancia de alguna clase? En un sistema de ventas online, ¿qué clase debería crear los DetallePedido según Creador? Justifique y represéntelo con UML.', f'{RECU} · {PREG}',
         '<p><b>Creador:</b> asignar a B la responsabilidad de crear objetos de A si B <b>contiene o agrega</b> a A, <b>registra</b> A, <b>usa estrechamente</b> a A o <b>tiene los datos para inicializarlo</b>. Si varios cumplen, se prefiere el que contiene o agrega.</p>'
         '<p>Los DetallePedido los crea el <b>Pedido</b>: lo compone (cada detalle es parte de un solo pedido) y tiene los datos para inicializarlo. Si los creara el gestor, se acoplaría a una clase con la que no tiene relación directa.</p>' + fig(cc, '62%') + fig(cs, '62%')),
        (T4, '«El patrón Creador es una especialización del patrón Experto». ¿Es correcta esta declaración? Explique cómo se relacionan, ejemplifique ambos con un caso propio y compárelos (similitudes y diferencias).', f'{F23A} · {F23C}',
         '<p>Es razonable: crear un objeto es una responsabilidad más, y Creador elige al que ya tiene la información o la relación necesaria (el que lo contiene, lo registra o tiene sus datos de inicialización), o sea, al <b>experto en esa creación</b>. El último criterio de Creador es directamente aplicar Experto.</p>'
         '<table><tr><th></th><th>Experto</th><th>Creador</th></tr><tr><td>Problema</td><td>¿A quién le doy cualquier responsabilidad?</td><td>¿Quién crea las instancias de una clase?</td></tr>'
         '<tr><td>Criterio</td><td>Al que tiene la información</td><td>Al que contiene, registra, usa de cerca o tiene los datos de inicialización</td></tr>'
         '<tr><td>Ejemplo</td><td>El Pedido calcula su total, porque conoce sus detalles</td><td>El Pedido crea sus DetallePedido</td></tr>'
         '<tr><td>En común</td><td colspan="2">Buscan bajo acoplamiento (se usa una relación que ya existe) y mantienen la cohesión</td></tr></table>'),
        (T4, '¿Cómo dar soporte a una dependencia escasa y a un aumento de la reutilización? Explique cómo se aplica el principio de bajo acoplamiento al usar Experto o Creador, con un ejemplo propio.', f'{F23B} · {F23D} · {PREG}',
         '<p>Con el patrón <b>Bajo acoplamiento</b>: asignar las responsabilidades de modo que cada clase dependa de la menor cantidad posible de otras. Una clase poco acoplada no se ve afectada por cambios en las demás, se entiende sola y se reutiliza más. No es un patrón que se aplique solo: es el criterio para elegir entre alternativas.</p>'
         '<p><b>Con Experto:</b> si el gestor necesita saber si un préstamo está activo, se lo pregunta al préstamo, que le pregunta a su CambioEstado actual. Si el gestor recorriera los CambioEstado y los Estado del préstamo, quedaría acoplado a clases que no necesita conocer. <b>Con Creador:</b> el Pedido crea sus DetallePedido porque ya está asociado a ellos; que los cree el gestor agrega una dependencia nueva.</p>'),
        (T4, 'Explique el patrón Alta cohesión con un ejemplo propio en el que se aplique y uno en el que no.', PREG,
         '<p><b>Alta cohesión:</b> asignar las responsabilidades para que cada clase tenga responsabilidades muy relacionadas y enfocadas, sin hacer demasiado trabajo. <b>Se aplica:</b> el Préstamo sabe su saldo y sus cuotas; el gestor solo coordina el caso de uso; la pantalla solo muestra y toma datos. <b>No se aplica:</b> un GestorPréstamos que valida clientes, calcula recargos, manda mails, genera reportes y actualiza estados: es difícil de entender, de mantener y de reutilizar, y cualquier cambio lo afecta.</p>'),
    ]
    # Preguntas que aparecieron en los teóricos de 2017, 2021, 2022 y 2023 y en los pregunteros de alumnos (RAR «parciales viejos»).
    P17, R21, P22, P23E, PREGA = ('1º parcial 06/06/2017', 'Recuperatorio 02/12/2021', '1º parcial 2022 (turno tarde)', '1º parcial 23/05/2023 (3K4)', 'Pregunteros de alumnos')
    Q += [
        (T1, 'Dadas las características del PUD —dirigido por casos de uso, centrado en la arquitectura, iterativo e incremental—, explique cómo se aplica cada una en el flujo de trabajo de análisis.', f'{P22} · {PREGA}',
         '<ul><li><b>Dirigido por casos de uso:</b> el análisis se organiza por casos de uso: por cada CU del modelo de casos de uso hay una <b>realización de caso de uso–análisis</b>, que mantiene la trazabilidad con él. Los CU también deciden qué se analiza en cada iteración.</li>'
         '<li><b>Centrado en la arquitectura:</b> el <b>arquitecto</b> hace el análisis de la arquitectura (paquetes de análisis, clases de entidad relevantes y requerimientos especiales comunes) y primero se analizan los <b>CU arquitectónicamente significativos</b>; el resultado queda en la vista de la arquitectura del modelo de análisis.</li>'
         '<li><b>Iterativo e incremental:</b> en cada iteración se analizan más casos de uso y el modelo de análisis crece y se refina. El esfuerzo cambia por fase: poco en inicio, el máximo en elaboración, menos en construcción y casi nada en transición.</li></ul>'),
        (T1, 'El PUD da tres opciones para incluir el flujo de trabajo de análisis en un proyecto. ¿Cuáles son, en qué casos recomienda hacer un modelo de análisis y cómo afecta cada opción al ciclo de vida?', f'{P17} · {PREGA}',
         '<ol><li><b>Usar el modelo de análisis y mantenerlo</b> consistente durante toda la vida del sistema. Cuesta más, pero sirve para evolucionar y para entender el sistema siempre. Para proyectos complejos y de larga vida.</li>'
         '<li><b>Usarlo como herramienta transitoria:</b> se lo usa para entender y se deja de mantener cuando empieza el diseño (o en algún momento de construcción). Para proyectos de complejidad media.</li>'
         '<li><b>No usar modelo de análisis:</b> se analizan los requerimientos dentro de la captura de requisitos o del diseño. Solo para sistemas simples: si no, el diseño mezcla el problema con la solución.</li></ol>'
         '<p><b>Se recomienda hacerlo</b> cuando el sistema es complejo, cuando lo diseñan o implementan varios equipos o se terceriza, cuando se lo va a diseñar para varias plataformas o reutilizar, y cuando va a vivir mucho tiempo. Es una decisión de costo-beneficio según la complejidad del proyecto.</p>'),
        (T2, 'Especifique cómo está compuesto el modelo conceptual de UML 2.0 y describa en términos generales los elementos que lo componen.', P17,
         '<p>Tiene tres partes:</p><ol><li><b>Bloques de construcción:</b> <i>elementos</i> (estructurales: clase, interfaz, colaboración, caso de uso, componente, nodo; de comportamiento: interacción, máquina de estados, actividad; de agrupación: paquete; de anotación: nota), <i>relaciones</i> (dependencia, asociación —con agregación y composición—, generalización y realización) y <i>diagramas</i>, que agrupan elementos y relaciones para mostrar una vista.</li>'
         '<li><b>Reglas</b> para combinar los bloques en modelos bien formados: de nombres, alcance, visibilidad, integridad y ejecución.</li>'
         '<li><b>Mecanismos comunes:</b> especificaciones (lo que hay detrás de cada símbolo), adornos (visibilidad, multiplicidad…), divisiones comunes (clase/objeto, interfaz/implementación) y mecanismos de extensibilidad: <b>estereotipos</b>, valores etiquetados y restricciones.</li></ol>'),
        (T2, 'Defina qué es un estereotipo y dé tres ejemplos de cómo se usa en el flujo de trabajo de análisis.', PREGA,
         '<p>Es un <b>mecanismo de extensibilidad</b> de UML: crea un tipo nuevo de elemento a partir de uno existente, con su propia semántica. Se escribe entre comillas angulares («») o con un ícono propio.</p>'
         '<ul><li><b>«boundary», «control» y «entity»</b>: las tres clases de análisis, con los íconos de Jacobson.</li><li><b>«include» y «extend»</b> entre casos de uso, que se reflejan en las realizaciones.</li>'
         '<li><b>«trace»</b> entre la realización de caso de uso–análisis y su caso de uso; <b>«analysis package»</b> para los paquetes de análisis.</li></ul>'),
        (T2, 'Realice un cuadro comparativo (o mapa cognitivo) de tres diagramas de UML 2.0 de estructura.', f'{R21} · {PREGA}',
         '<table><tr><th></th><th>Clases</th><th>Objetos</th><th>Paquetes</th></tr>'
         '<tr><td>Qué modela</td><td>Clases con atributos, métodos y relaciones</td><td>Instancias concretas y sus vínculos en un momento</td><td>Cómo se agrupan los elementos y las dependencias entre grupos</td></tr>'
         '<tr><td>Nivel</td><td>Tipos (abstracción)</td><td>Instancias (ejemplo)</td><td>Organización del modelo</td></tr>'
         '<tr><td>Elementos</td><td>Clases, interfaces, asociaciones, generalizaciones, dependencias</td><td>Objetos con valores y enlaces</td><td>Paquetes, dependencias, importación</td></tr>'
         '<tr><td>Dónde se usa</td><td>Dominio (requerimientos), vista estática de las realizaciones (análisis) y diseño</td><td>Para validar o explicar un diagrama de clases con un caso</td><td>Paquetes de análisis y subsistemas de diseño</td></tr>'
         '<tr><td>Qué se ve</td><td>Estructura estática del sistema</td><td>Una «foto» del sistema funcionando</td><td>La arquitectura en grandes bloques</td></tr></table>'
         '<p>Otros de estructura: componentes, despliegue, estructura compuesta y perfiles.</p>'),
        (T2, '¿Cuáles de los diagramas de UML 2.0 no se utilizan para construir artefactos del modelo de análisis? Justifique.', PREGA,
         '<p>No se usan los que describen la <b>solución física</b>: <b>componentes</b> (piezas de software), <b>despliegue</b> (nodos de hardware) y <b>estructura compuesta</b> (partes internas y puertos): son del diseño y la implementación. Tampoco los <b>perfiles</b>, que extienden el lenguaje, y en general no los de <b>tiempos</b> ni de <b>visión general de la interacción</b>. Los <b>casos de uso</b> no construyen el modelo de análisis: son su entrada.</p>'
         '<p>Sí se usan: clases (vista estática de cada realización), secuencia y comunicación (vista dinámica), máquina de estados, paquetes y, a veces, objetos y actividad.</p>'),
        (T2, 'Elabore un cuadro comparativo de las relaciones entre clases: dependencia, asociación, agregación, composición y generalización.', PREGA,
         '<table><tr><th>Relación</th><th>Qué significa</th><th>Notación</th><th>Ejemplo</th></tr>'
         '<tr><td>Dependencia</td><td>Una clase usa a otra en forma momentánea (parámetro, variable local); si cambia, puede afectarla</td><td>Flecha punteada</td><td>El gestor usa Estado para buscar «Pagada»</td></tr>'
         '<tr><td>Asociación</td><td>Vínculo estructural duradero entre objetos, con rol, multiplicidad y navegabilidad</td><td>Línea (con flecha si es navegable)</td><td>Préstamo → Cliente</td></tr>'
         '<tr><td>Agregación</td><td>Todo–parte débil: la parte puede existir sin el todo y ser compartida</td><td>Rombo vacío del lado del todo</td><td>Equipo ◇— Jugador</td></tr>'
         '<tr><td>Composición</td><td>Todo–parte fuerte: la parte nace y muere con el todo y no se comparte; el todo la crea</td><td>Rombo lleno del lado del todo</td><td>Pedido ◆— DetallePedido</td></tr>'
         '<tr><td>Generalización</td><td>«Es un»: la subclase hereda atributos y comportamiento</td><td>Flecha con triángulo vacío hacia la superclase</td><td>Coleccionista → Usuario</td></tr></table>'),
        (T4, 'Explique cómo se aplica el principio de alta cohesión al aplicar el patrón Creador. Desarrolle un ejemplo propio con los diagramas de UML que considere adecuados.', P23E,
         '<p>Creador asigna la creación de B a la clase que lo <b>contiene o agrega</b>, lo registra, lo usa estrechamente o tiene sus datos de inicialización. Esa clase ya tiene una relación fuerte con B, así que crearlo es una responsabilidad <b>relacionada con las que ya tiene</b>: se mantiene la <b>alta cohesión</b>. Si lo creara otra clase sin esa relación (por ejemplo, el gestor), esa clase sumaría una responsabilidad ajena y además quedaría acoplada a B.</p>'
         '<p><b>Ejemplo:</b> en una venta online, el <b>Pedido</b> crea sus <b>DetallePedido</b> (los compone y tiene la cantidad y el producto): el pedido solo hace cosas de pedidos y el gestor solo coordina el caso de uso.</p>' + fig(cc, '62%') + fig(cs, '62%')),
    ]
    temas = [T1, T2, T3, T4]
    css = A.CSS + P.CSS_EXTRA + """
    .pr { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 8pt 12pt; margin: 9pt 0; break-inside: auto; }
    .pr .en { font-weight: 700; color: #1e3a5f; break-after: avoid; }
    .pr .fte { font-size: 7.6pt; color: #64748b; margin: 1pt 0 4pt; }
    .pr table { width: 100%; } .pr td, .pr th { text-align: left; font-size: 8.6pt; vertical-align: top; }
    .pr p, .pr li { font-size: 9.2pt; }
    """
    indice = ''.join(f'<div>{i} · {t} <span style="color:#64748b">({sum(1 for q in Q if q[0] == t)})</span></div>' for i, t in enumerate(temas, 1))
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 1º parcial</small><h1>Preguntas del teórico, resueltas</h1>
    <p>Todas las preguntas de desarrollo de los parciales (2017 a 2025) y de los pregunteros, sin repetir y con una respuesta corta y completa</p></div>
    <div class="enun"><b class="t">Cómo usarlo</b>
    <p>Hasta 2025 el teórico eran 2 o 3 preguntas de desarrollo (30 puntos, con ejemplo propio y diagramas). En 2026 pasó a ser <b>opción múltiple</b>: seis preguntas con una o varias correctas, y si marcás una incorrecta la pregunta vale 0. Para las dos formas sirve lo mismo: entender esto. Las de opción múltiple de 2026 están resueltas en el PDF del parcial y en el quiz.</p>
    <p>Debajo de cada pregunta dice en qué parcial se tomó. «Ejemplo propio» quiere decir que no copies el de la teoría: usá un dominio tuyo, aunque sea chico.</p></div>
    <div class="indice"><b class="t">Temas</b>{indice}</div>"""
    n = 0
    for t in temas:
        h += f'<h2>{t}</h2>'
        for (tt, en, fte, resp) in Q:
            if tt != t: continue
            n += 1
            h += f'<div class="pr"><div class="en">{n}. {en}</div><div class="fte">{fte}</div>{resp}</div>'
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>', n


# ───────────────────────── Guía del práctico ─────────────────────────
def guia():
    css = A.CSS + P.CSS_EXTRA + '.paso b.t { color: #0f766e; } li { margin: 2pt 0; }'
    h = """<div class="cab"><small>Diseño de Sistemas de Información · 1º parcial</small><h1>Guía del práctico</h1>
    <p>Qué toman y cómo se arman la máquina de estados, la vista de análisis y el diagrama de secuencia, con las convenciones de la cátedra</p></div>
    <div class="enun"><b class="t">Qué toman (70 puntos)</b>
    <p>Siempre un caso con glosario, reglas de negocio y la descripción de un caso de uso, y tres consignas:</p>
    <ol><li><b>Máquina de estados</b> de una clase (≈ 18 pts).</li><li><b>Vista de análisis</b>: el diagrama de clases <b>solo con las clases que necesita el escenario</b> y la máquina, no todo el dominio (≈ 25 pts).</li>
    <li><b>Diagrama de secuencia</b> del escenario (≈ 27 pts). Es el tema central.</li></ol>
    <p class="tip">Los casos de práctica de la cátedra traen muchas más cosas de las que se toman en el 1º parcial (pagos, reportes, otros casos de uso). Para el parcial importan el glosario, las reglas que hablan de estados y el caso de uso del escenario.</p></div>
    <h2>Paso 0 · Leer el enunciado con un objetivo</h2>
    <ul><li><b>Glosario y descripción</b> → las clases de entidad y sus atributos.</li>
    <li><b>Reglas de negocio</b> → los estados y las transiciones; si piden historial o «fecha, hora y responsable de cada cambio», va <b>CambioEstado</b>; si solo importa la situación actual, alcanza con una asociación a <b>Estado</b>.</li>
    <li><b>Caso de uso</b> → cada paso del sistema es uno o más mensajes de la secuencia; cada paso del actor es un <i>tomarX()</i>. Fijate en el escenario: es el flujo principal; los alternativos no se dibujan.</li></ul>
    <h2>1 · Máquina de estados</h2>
    <ol><li>Listá los estados que nombran las reglas (Programada, Vencida, Pagada…). Nombres en sustantivo o participio, sin espacios.</li>
    <li>Estado inicial (círculo negro) con <i>/new()</i> hacia el primer estado.</li>
    <li>Cada transición, como la escribe la cátedra: <b>N. Caso de uso que la dispara [condición] /método()</b>. Por ejemplo: <i>3. Registrar pago de cuota de un préstamo [es la última cuota] /pagar()</i> o <i>4. Validar vencimiento de préstamo [fecha actual &gt; fecha de vencimiento = SÍ] /vencer()</i>.
      <ul><li>El <b>evento</b> es el caso de uso (con su número, si el enunciado lo da) en el que pasa el cambio. Los procesos automáticos («todos los días a la medianoche…») también son un caso de uso.</li>
      <li>La <b>condición</b> va entre corchetes y solo si hace falta para distinguir: el mismo caso de uso puede llevar a dos estados distintos según la condición (evaluación exitosa o negativa).</li>
      <li>El <b>método</b> tiene que estar en la clase y ser el mismo mensaje que recibe el objeto en la secuencia de ese caso de uso.</li></ul></li>
    <li>Autotransiciones cuando el evento no cambia el estado pero importa (pagar una cuota que no es la última).</li>
    <li>Estados finales: los que ya no cambian (Finalizado, Rechazado, DeBaja).</li>
    <li>Es la máquina de <b>una</b> clase: lo que le pasa a otra (el préstamo cuando se paga la cuota) no va.</li></ol>
    <h2>2 · Vista de análisis (estructura)</h2>
    <ul><li><b>Pantalla</b> «boundary»: un método por cada cosa que muestra, pide o toma (<i>mostrarX()</i>, <i>solicitarX()</i>, <i>tomarX()</i>, <i>habilitarVentana()</i>).</li>
    <li><b>Gestor</b> «control»: atributos con lo que va guardando (seleccionados, fecha actual) y un método por cada paso que coordina.</li>
    <li><b>Entidades</b> del escenario, con los atributos que usa y como métodos <b>exactamente los mensajes que reciben</b> en la secuencia. También Sesion y Usuario si hay «usuario logueado», y Estado / CambioEstado si hay estados.</li>
    <li>Asociaciones con rol y multiplicidad, navegables en el sentido en que se mandan mensajes; dependencias punteadas desde el gestor a lo que usa.</li></ul>
    <h2>3 · Diagrama de secuencia, con las convenciones de la cátedra</h2>
    <table class="rn"><tr><th>Paso del caso de uso</th><th>Mensajes</th></tr>
    <tr><td>El actor elige la opción</td><td>Actor → Pantalla: <i>opcionX()</i>; Pantalla → Pantalla: <i>habilitarVentana()</i>; Pantalla → Gestor: <i>opcionX()</i></td></tr>
    <tr><td>Usuario logueado</td><td>Gestor → Gestor: <i>buscarUsuarioLogueado()</i>; Gestor → actual:Sesion: <i>getUsuario()</i> (o <i>getCliente()</i>)</td></tr>
    <tr><td>Buscar y mostrar objetos</td><td>Gestor → Gestor: <i>buscarX()</i>; loop sobre <i>:X</i> con <i>esX()</i> y <i>getAtributo()</i>; Gestor → Pantalla: <i>mostrarX()</i> y <i>solicitarSeleccionX()</i></td></tr>
    <tr><td>El actor elige o ingresa</td><td>Actor → Pantalla: <i>tomarSeleccionX()</i> / <i>tomarX()</i>; Pantalla → Gestor: lo mismo</td></tr>
    <tr><td>Saber el estado actual (con CambioEstado)</td><td>Objeto → <i>:CambioEstado</i>: <i>*esEstadoActual()</i>; Objeto → actual:CambioEstado: <i>esX()</i>; actual → <i>:Estado</i>: <i>esX()</i></td></tr>
    <tr><td>Cambiar de estado</td><td>Gestor: <i>buscarEstadoX()</i> (loop sobre <i>:Estado</i> con <i>esAmbitoX()</i> y <i>esX()</i>) y <i>getFechaHoraActual()</i>; Gestor → objeto: <i>cambiarEstado(fecha, estado)</i>; el objeto le pone <i>setFechaHoraFin()</i> al actual y crea <i>nuevo:CambioEstado</i> con <i>new()</i></td></tr>
    <tr><td>Confirmación</td><td>Gestor → Pantalla: <i>solicitarConfirmacion()</i>; Actor → Pantalla → Gestor: <i>tomarConfirmacion()</i></td></tr>
    <tr><td>Caso de uso incluido</td><td>Gestor → Gestor: <i>llamarCUX()</i> o el nombre del paso, con una nota «include»</td></tr>
    <tr><td>Fin</td><td>Gestor → Gestor: <i>finCU()</i></td></tr></table>
    <ul><li><b>*mensaje</b> = se repite sobre varios objetos (si es uno solo). Si son varios mensajes, fragmento <b>loop</b> con la condición entre corchetes. <b>opt</b> cuando algo pasa solo si se cumple una condición.</li>
    <li>Nombrá las instancias cuando importa cuál es: <i>actual:Sesion</i>, <i>seleccionado:Prestamo</i>, <i>nuevo:CambioEstado</i>.</li>
    <li>El gestor no navega lejos: le pide al objeto que conoce (Experto, Bajo acoplamiento). El que contiene, crea (Creador).</li></ul>
    <h2>4 · Antes de entregar: controles de consistencia</h2>
    <ol><li>Cada objeto de la secuencia es de una clase que está en la vista.</li><li>Cada mensaje es un método de la clase que lo recibe, con el mismo nombre.</li>
    <li>Si A le manda mensajes a B, hay asociación navegable A → B (o dependencia).</li><li>Cada método de una transición de la máquina está en la clase y aparece en la secuencia.</li>
    <li>El estado al que pasa el objeto en la secuencia es el que dice la máquina.</li><li><i>new()</i> lo llama el creador y la clase creada lo tiene.</li>
    <li>No sobran clases: si no aparece en la secuencia ni la necesita la máquina, afuera.</li></ol>
    <p class="tip">Para practicar: los casos resueltos de la cátedra (Gestión de Eventos, Salud Mental, La Estrella de la Muerte) y los dos parciales reales resueltos (2025 y 2026), en la parte de Parciales.</p>"""
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true')
    a = ap.parse_args()
    q = armar_quiz()
    with open(os.path.join(RAIZ, 'quiz', 'dsi-1er-parcial.json'), 'w', encoding='utf-8') as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
    print('quiz/dsi-1er-parcial.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if not a.pdf:
        return
    pie = 'Diseño de Sistemas de Información · 1º parcial'
    doc, n = preguntero()
    print('preguntero', html_a_pdf(doc, os.path.join(MAT, 'teorico', 'preguntas-del-teorico-resueltas.pdf'), pie + ' · Preguntas del teórico', 'DSI · Preguntas del teórico, resueltas'), 'págs.,', n, 'preguntas')
    print('guía', html_a_pdf(guia(), os.path.join(MAT, 'practico', 'guia-del-practico.pdf'), pie + ' · Guía del práctico', 'DSI · Guía del práctico'), 'págs.')
    css = A.CSS + P.CSS_EXTRA
    for nombre, f, tit in (('1p-2026-creditin-resuelto', P.doc_2026, 'DSI · 1º parcial 30/05/2026 (CreditIn), resuelto'),
                           ('1p-2025-cajas-de-seguridad-resuelto', P.doc_2025, 'DSI · 1º parcial 17/05/2025 (Cajas de seguridad), resuelto'),
                           ('1p-2024-draft-nba-resuelto', M.doc_2024, 'DSI · 1º parcial 18/05/2024 (Draft de la NBA), resuelto'),
                           ('1p-2023-kits-de-comida-resuelto', M.doc_2023, 'DSI · 1º parcial 2023 (PlateUp, kits de comida), resuelto'),
                           ('1p-2020-subtes-de-berlin-resuelto', M.doc_2020, 'DSI · 1º parcial 2020 (BVG, subtes de Berlín), resuelto')):
        doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{f()}</body></html>'
        print(nombre, html_a_pdf(doc, os.path.join(MAT, 'parciales', nombre + '.pdf'), pie + ' · ' + tit.split('· ', 1)[1], tit), 'págs.')


if __name__ == '__main__':
    main()
