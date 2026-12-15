#!/usr/bin/env python3
"""Diseño de Sistemas de Información (DSI) · 2º parcial: quiz, preguntero, guía del práctico y parciales resueltos.

El 2º parcial es la unidad 3, diseño de arquitecturas de software: teoría (arquitectura, proceso de Gorton, RNF, vistas,
estilos y patrones, monolito y microservicios) y un práctico con las vistas arquitectónicas de un caso (funcionalidad,
diseño y despliegue), que puede pedirse con monolito (capas) o con microservicios (con subdominios): toma cualquiera de los dos.

Arma:
- quiz/dsi-2do-parcial.json   opción múltiple (una o varias correctas), por tema.
- material/diseno-de-sistemas-de-informacion/p2/teorico/preguntas-del-teorico-resueltas.pdf
      todas las preguntas de desarrollo de los parciales y del preguntero de la cátedra, sin repetir, con respuesta.
- material/.../p2/practico/guia-del-practico.pdf   cómo se arman las vistas, paso a paso, con monolito y con microservicios.
- material/.../p2/parciales/2p-2023-app-figuritas-resuelto.pdf, 2p-2024-control-de-acceso-resuelto.pdf y
  2p-2025-tipo-parcial-consultorio-resuelto.pdf (dsi2_parciales.py).

Desde la raíz:
  python3 herramientas/quiz/dsi2.py          (el quiz)
  python3 herramientas/quiz/dsi2.py --pdf    (además, los PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import una, varias, vf, PRAC, html_a_pdf, RAIZ   # noqa: E402
import aco_parciales_2023 as A                              # noqa: E402
import dsi1_parciales as P1                                 # noqa: E402
import dsi2_parciales as P                                  # noqa: E402
from dsi_diagramas import componentes                       # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p2')
P23 = '2º parcial 16/09/2023'

# ───────────────────────── Quiz ─────────────────────────
ARQ = [
    varias('¿Qué afirmaciones describen bien la arquitectura de software?',
           ['*Captura la estructura del sistema en términos de componentes y de cómo interactúan.', '*Es un conjunto de decisiones de diseño que afectan a todo el sistema y que cuesta mucho cambiar después.',
            'Es el diagrama de clases de diseño completo.', '*Tiene que diseñarse para cumplir los requerimientos (sobre todo los no funcionales) y las restricciones de la aplicación.', 'Se define recién en la fase de construcción.'],
           'La arquitectura es la estructura de alto nivel (componentes y relaciones) y las decisiones que la sostienen. El diagrama de clases es diseño detallado y la arquitectura se define temprano (inicio y elaboración).', PRAC),
    una('Según el proceso unificado, ¿cuándo se diseña la arquitectura?',
        ['*Se esboza en inicio y se estabiliza en elaboración; en construcción se completa sobre esa base.', 'Solo en la fase de transición.', 'Después de implementar el sistema, para documentarlo.', 'En construcción, cuando ya se programaron los casos de uso.'],
        'El PUD está centrado en la arquitectura: el diseño ayuda a delinearla en inicio y el gran objetivo de elaboración es una línea base de arquitectura estable.', P23),
    varias('¿Qué responsabilidades tiene el arquitecto?',
           ['*Revisar y negociar los requerimientos con los involucrados.', '*Diseñar y documentar la arquitectura.', '*Comunicar la arquitectura a los distintos involucrados.', 'Escribir todo el código de los componentes críticos.', '*Asegurarse de que la implementación respete la arquitectura.'],
           'El arquitecto revisa y negocia requerimientos, diseña, documenta y comunica la arquitectura, y vela por que se respete. No programa todo.', PRAC),
    una('¿Qué significa que un requerimiento sea significativo para la arquitectura?',
        ['*Que influye en las decisiones estructurales: estilos, componentes, tecnologías o distribución.', 'Que es el que más le importa al cliente.', 'Que es un requerimiento funcional de alta prioridad.', 'Que aparece en el glosario.'],
        'Un requerimiento significativo cambia la estructura. Pueden ser funcionales o no funcionales, pero suelen ser RNF y restricciones (por ejemplo, 10.000 transacciones simultáneas o una base espejada).', PRAC),
    varias('Si la disponibilidad es un RNF crítico, ¿qué decisiones son coherentes?',
           ['*Incluir componentes redundantes para no tener un punto único de falla.', '*Espejar o replicar la base de datos.', 'Concentrar todo en un único servidor para simplificar.', '*Poder actualizar o reemplazar partes sin cortar el servicio.'],
           'Disponibilidad pide redundancia y reemplazo en caliente. Un único servidor es justamente un punto único de falla.', P23),
    una('Si el desempeño (performance) es crítico, la arquitectura debería…',
        ['*agrupar las operaciones críticas en pocos componentes de granularidad gruesa y minimizar la comunicación entre ellos.', 'usar muchos componentes chicos distribuidos en distintos servidores.', 'poner los recursos críticos en las capas internas.', 'evitar las estructuras de datos compartidas.'],
        'Cada comunicación entre componentes (sobre todo por red) cuesta tiempo. Las otras opciones son para mantenibilidad (componentes chicos, sin estructuras compartidas) y seguridad (capas).', PRAC),
    vf('Mantenibilidad y desempeño pueden entrar en conflicto: una pide componentes chicos y autocontenidos, la otra pocos componentes grandes.', True,
       'Es el ejemplo típico de conflicto arquitectónico: hay que priorizar y buscar un compromiso (por ejemplo, componentes chicos pero desplegados juntos).', PRAC),
    varias('¿Cuáles son los pasos del proceso de diseño de la arquitectura de Ian Gorton?',
           ['*Determinar los requerimientos arquitectónicos (identificar y priorizar).', '*Diseño arquitectónico (elegir el framework y distribuir los componentes).', '*Validación (escenarios y prototipos).', 'Implementación de los componentes.', 'Pruebas de aceptación con el usuario.'],
           'Son tres pasos iterativos: requerimientos arquitectónicos, diseño arquitectónico y validación. Si la validación falla, se vuelve atrás.', P23),
    una('En el paso de diseño arquitectónico de Gorton, ¿qué es «elegir el framework de la arquitectura»?',
        ['*Elegir los estilos o patrones arquitectónicos que satisfacen los requerimientos priorizados.', 'Elegir un framework de programación como Spring o Django.', 'Elegir el gestor de base de datos.', 'Elegir la metodología de desarrollo.'],
        'Framework de arquitectura = la combinación de patrones o estilos (capas, cliente-servidor, microservicios, publish-subscribe…). Después se distribuyen los componentes sobre ese framework.', PRAC),
    varias('Al distribuir los componentes, ¿qué hay que identificar?',
           ['*Los componentes principales de la aplicación.', '*Las interfaces o servicios que soporta cada componente.', '*Las responsabilidades y dependencias entre componentes.', '*Las particiones candidatas a distribuirse en distintos servidores.', 'Los atributos de cada clase de diseño.'],
           'Son los cinco puntos de Gorton para la distribución de componentes (los atributos son del diseño detallado de clases).', PRAC),
    varias('¿Con qué técnicas se valida una arquitectura?',
           ['*Escenarios: para un atributo de calidad, un estímulo y la respuesta esperada.', '*Prototipos: prueba de concepto y prueba de tecnología.', 'Pruebas unitarias del código final.', 'Encuestas de satisfacción a los usuarios.'],
           'La arquitectura no se puede ejecutar: se evalúa con escenarios y se construyen prototipos para lo riesgoso o poco conocido.', PRAC),
    vf('«La introducción de datos redundantes mejora la disponibilidad, pero hace la seguridad más difícil» es un ejemplo de conflicto arquitectónico.', True,
       'Cada copia es un lugar más para proteger. Compromiso: cifrar, aplicar las mismas políticas en todas las réplicas y replicar solo lo necesario.', '2º parcial 18/09/2023'),
    varias('¿Qué deja como salida la etapa «Determinar los requerimientos arquitectónicos» de Gorton?',
           ['*Una lista de requerimientos arquitectónicos priorizada (alta, media, baja).', '*Los conflictos entre requerimientos y los compromisos acordados.', 'El diagrama de despliegue.', 'El código de los prototipos.'],
           'El diagrama de despliegue es una de las vistas del diseño arquitectónico (paso 2) y los prototipos son de la validación (paso 3).', '2º parcial 2024'),
    varias('¿Por qué es un desafío validar la arquitectura?',
           ['*Todavía no existe como código: no se puede ejecutar ni probar.', '*Los atributos de calidad son difíciles de medir y a veces están escritos en forma vaga.', '*Los productos o tecnologías elegidos pueden no cumplir lo que prometen.', 'Porque la validación la hace el cliente.'],
           'Por eso se valida con escenarios (estímulo y respuesta esperada) y prototipos (prueba de concepto y de tecnología).', '2º parcial 2025'),
    varias('¿Por qué es importante documentar la arquitectura?',
           ['*Para que otros puedan entender y evaluar el diseño.', '*Para entenderla al retomarla después de un tiempo.', '*Para que el equipo aprenda del razonamiento detrás de las decisiones.', '*Para analizarla (performance probable, acoplamiento y cohesión).', 'Porque reemplaza a la especificación de requerimientos.'],
           'Son los cuatro motivos de la teoría. No reemplaza a los requerimientos: los toma como entrada.', PRAC),
    varias('¿Qué características de calidad del producto define el modelo ISO/IEC 25010 (familia 25000)?',
           ['*Adecuación funcional, eficiencia de desempeño y compatibilidad.', '*Usabilidad, fiabilidad y seguridad.', '*Mantenibilidad y portabilidad.', 'Rentabilidad y costo de desarrollo.'],
           'Son ocho: adecuación funcional, eficiencia de desempeño, compatibilidad, usabilidad, fiabilidad, seguridad, mantenibilidad y portabilidad. El costo no es una característica de calidad del producto.', PRAC),
]

VISTAS = [
    una('¿Por qué se usan vistas para modelar la arquitectura?',
        ['*Porque cada involucrado necesita ver el sistema desde su interés: cada vista muestra una perspectiva y oculta lo demás.', 'Porque UML obliga a hacer cinco diagramas.', 'Porque una sola vista no se puede dibujar.', 'Para reemplazar al modelo de diseño.'],
        'Una vista es la proyección de los modelos para un involucrado y sus intereses. Juntas describen la arquitectura completa.', PRAC),
    varias('En el modelo 4+1 de Kruchten (con los nombres del PUD), ¿qué es correcto?',
           ['*La vista de casos de uso (el +1) une a las otras cuatro mediante los casos de uso arquitectónicamente significativos.', '*La vista de despliegue muestra los nodos y cómo se distribuye el software en el hardware.',
            '*La vista de procesos muestra la concurrencia y la sincronización (hilos y procesos).', 'La vista de implementación muestra a los usuarios finales y sus casos de uso.'],
           'Las cuatro vistas son diseño (lógica), procesos, implementación y despliegue; la de casos de uso las une. La de implementación muestra componentes y archivos.', PRAC),
    una('¿Qué diagrama UML se usa en la vista de despliegue?',
        ['*Diagrama de despliegue (nodos y componentes).', 'Diagrama de secuencia.', 'Diagrama de máquina de estados.', 'Diagrama de casos de uso.'],
        'Despliegue: nodos (dispositivos y servidores) y qué componentes corren en cada uno, con sus conexiones.', PRAC),
    una('En el práctico, ¿qué diagrama se usa para la vista arquitectónica de la funcionalidad?',
        ['*Diagrama de casos de uso con los CU arquitectónicamente significativos, con su justificación.', 'Diagrama de casos de uso con todos los CU del sistema.', 'Diagrama de componentes.', 'Diagrama de actividades del proceso de negocio.'],
        'No van todos: van los que resuelven aspectos arquitectónicos (un ABMC representativo, transacciones complejas, reportes, los que resuelven RNF) y cada uno con su justificación.', P23),
    varias('¿Qué se modela en la vista de diseño del práctico?',
           ['*Subsistemas y componentes.', '*Interfaces que proveen y requieren.', '*Dependencias entre componentes.', 'Los nodos de hardware.', 'Los mensajes entre objetos de un caso de uso.'],
           'La vista de diseño usa el diagrama de componentes. Los nodos van en despliegue y los mensajes en secuencia.', P23),
    vf('El estilo arquitectónico elegido impacta en la vista de diseño: por ejemplo, con capas, los componentes se agrupan por capa y cada capa solo usa las interfaces de la de abajo.', True,
       'El estilo define cómo se organizan y comunican los componentes; se ve directamente en el diagrama de componentes.', 'Otra comisión, 2023'),
    una('¿Qué representa el círculo (lollipop) pegado a un componente?',
        ['*Una interfaz que el componente provee.', 'Un nodo de hardware.', 'Un estado inicial.', 'Una base de datos.'],
        'El círculo es una interfaz provista; los que la usan tienen una dependencia hacia ella (o el semicírculo de interfaz requerida).', PRAC),
    una('¿Qué es un nodo en un diagrama de despliegue?',
        ['*Un recurso de cómputo (dispositivo o servidor) donde se ejecutan componentes.', 'Un componente de software.', 'Un caso de uso.', 'Un paquete de clases.'],
        'Los nodos se dibujan como cajas 3D con «device» o «server» (o «executionEnvironment») y adentro los componentes o artefactos desplegados.', PRAC),
]

ESTILOS = [
    una('¿Cuál es la diferencia entre estilo y patrón arquitectónico según la teoría?',
        ['*El estilo es un conjunto de decisiones de diseño de alto nivel con nombre; el patrón es una solución a un problema recurrente en un contexto. La distinción no es tajante.', 'Son exactamente lo mismo y no se distinguen.', 'Los patrones son de diseño de clases y los estilos de base de datos.', 'El patrón es solo para sistemas distribuidos.'],
        'El estilo es más general (cómo se organiza el sistema); el patrón expresa una organización estructural para un problema concreto. En la práctica se usan casi como sinónimos.', PRAC),
    una('¿Qué es una «big ball of mud» (arquitectura espagueti)?',
        ['*Un sistema sin estructura reconocible, con dependencias por todos lados, difícil de entender y de cambiar.', 'Un estilo recomendado para prototipos.', 'Una variante de microservicios.', 'Un patrón de base de datos.'],
        'Es lo que pasa cuando no se diseña la arquitectura o se la deja degradar: todo depende de todo.', PRAC),
    varias('¿Qué es cierto del estilo en capas (Layered)?',
           ['*Cada capa tiene una responsabilidad y usa solo los servicios de la capa de abajo.', '*Separa intereses (SoC): presentación, lógica de negocio, persistencia y datos.', '*Se usa al construir funcionalidad sobre sistemas existentes o cuando hay seguridad multinivel.', 'Cada capa puede llamar a cualquier otra sin restricciones.', 'Es siempre el estilo con mejor performance.'],
           'Ventajas: fácil de desarrollar, probar y mantener. Desventajas: performance (pasar por todas las capas), escalabilidad y despliegue monolítico.', PRAC),
    una('¿En qué se diferencia la partición por dominio de la partición técnica?',
        ['*La partición técnica agrupa por capa (presentación, servicios, persistencia); la de dominio agrupa por áreas del negocio (pedidos, envíos, pagos).', 'Son dos nombres de lo mismo.', 'La de dominio solo sirve para bases de datos.', 'La técnica separa por equipos de trabajo.'],
        'La partición por dominio se alinea con el negocio y facilita migrar a microservicios.', PRAC),
    varias('¿Qué es cierto de la arquitectura hexagonal (puertos y adaptadores)?',
           ['*Aísla el núcleo de la lógica de negocio de las tecnologías externas.', '*Las dependencias apuntan siempre hacia adentro, al núcleo.', '*Los adaptadores conectan el núcleo con la interfaz de usuario, la base de datos u otros sistemas a través de puertos.', 'El núcleo depende de la base de datos.'],
           'El núcleo define puertos (interfaces) y el mundo exterior se adapta: lado conductor (quien usa la aplicación) y lado conducido (lo que la aplicación usa).', PRAC),
    varias('¿Qué características tiene el estilo cliente-servidor?',
           ['*Los servidores proveen servicios y los clientes los usan.', '*El cliente es el que inicia la comunicación.', '*Los servidores se pueden replicar para atender a muchos clientes.', 'El servidor conoce de antemano a todos los clientes y los llama.', 'No necesita una conexión de red.'],
           'Siempre hay un cliente que pide y un servidor que responde; se comunica por red y el servidor no inicia la comunicación.', P23),
    una('En cliente-servidor de tres capas (three-tier), ¿dónde queda la lógica de negocio?',
        ['*En un servidor de aplicaciones, separada de la presentación (cliente) y de los datos (servidor de base de datos).', 'En el cliente, junto con la presentación.', 'En el servidor de base de datos, como stored procedures.', 'Repartida en cada cliente pesado.'],
        'Dos capas: cliente y base de datos. Tres: presentación, lógica en el servidor de aplicaciones y datos. N: más niveles, cada uno escalable por separado.', P23),
    vf('Cuando se habla de software se dice «capas» y cuando se habla de hardware se dice «niveles».', True,
       'Es la distinción del resumen: las capas lógicas se distribuyen en niveles físicos.', PRAC),
    una('¿Qué patrón conviene para un sistema de control con un proceso que reparte el trabajo y otros que lo ejecutan y le devuelven resultados?',
        ['*Maestro-esclavo.', 'Peer-to-peer.', 'Publish and subscribe.', 'Modelo-Vista-Controlador.'],
        'Maestro-esclavo: el maestro distribuye el trabajo y junta los resultados (sistemas de tiempo real, multiprocesador).', PRAC),
    una('¿Qué caracteriza al estilo peer-to-peer (P2P)?',
        ['*Los nodos se comunican directamente y cada uno puede ser cliente y servidor a la vez.', 'Hay un único servidor central que atiende todo.', 'Los componentes solo reaccionan a eventos de una cola.', 'Separa la vista del modelo.'],
        'P2P: alta escalabilidad y tolerancia a fallas, pero mucha complejidad, seguridad difícil y sin control central (salvo los híbridos con superpares).', PRAC),
    una('¿Qué hace el patrón Modelo-Vista-Controlador (MVC)?',
        ['*Separa la presentación y la interacción de los datos: el modelo maneja los datos, la vista los muestra y el controlador atiende las acciones del usuario.', 'Distribuye el sistema en microservicios.', 'Coordina procesos de negocio con eventos.', 'Replica la base de datos.'],
        'Se usa en aplicaciones web y con muchas formas de ver los mismos datos. Variantes: MVP y MVVM.', PRAC),
    varias('¿Qué diferencias hay entre la arquitectura en capas y la hexagonal?',
           ['*En capas las dependencias van de arriba hacia abajo; en hexagonal apuntan hacia el núcleo.', '*En hexagonal la base de datos es un adaptador más; en capas es la base de la pila.', '*En hexagonal el núcleo se prueba aislado, con adaptadores falsos.', 'La hexagonal no separa la lógica de negocio de la presentación.'],
           'Las dos separan responsabilidades y buscan bajo acoplamiento; se pueden combinar (capas adentro del hexágono).', '2º parcial 2025'),
    una('Un componente requiere obtenerCotizacion() y el que se quiere usar ofrece getExchangeRate(), con los mismos parámetros. ¿Qué incompatibilidad hay?',
        ['*De operación: los nombres de las operaciones son distintos.', 'De parámetros.', 'Operación incompleta.', 'Ninguna: se conectan directo.'],
        'Se resuelve con un adaptador. De parámetros: mismo nombre y distintos tipos o cantidad. Incompleta: la interfaz provista es un subconjunto de la requerida.', 'Parciales del programa anterior'),
    varias('¿Qué es cierto de SOA (arquitectura orientada a servicios)?',
           ['*La funcionalidad se organiza en servicios que se exponen para que otras aplicaciones los usen.', '*Los servicios interactúan por interfaces definidas formalmente, con estándares abiertos (web services).', '*Un service bus (ESB) puede orquestar y componer servicios.', 'Es ideal para procesar grandes volúmenes de datos con la mejor performance.'],
           'Ventajas: bajo acoplamiento, reutilización, interoperabilidad. Desventajas: performance y volumetría, gobierno de los servicios y más puntos de falla.', PRAC),
    varias('¿Qué es cierto de la arquitectura dirigida por eventos (EDA)?',
           ['*Es asíncrona y distribuida, pensada para aplicaciones muy escalables.', '*Productores y consumidores están desacoplados: el productor no sabe quién consume.', '*Usa colas o tópicos y un intermediario (middleware de mensajería o bus).', 'Exige que cada componente conozca a todos los demás.'],
           'Desventajas: es difícil de probar (asíncrona y distribuida) y de manejar las transacciones.', PRAC),
    varias('¿Cuáles son variantes de EDA con comunicación asíncrona?',
           ['*Publish and subscribe.', '*Broker.', '*Messaging.', '*Process coordinator.', 'Cliente-servidor de dos capas.'],
           'Las cuatro variantes de la teoría. Cliente-servidor es sincrónico.', PRAC),
    una('Componentes que publican mensajes en un tópico sin saber quién los va a recibir, y suscriptores que reciben los de su interés: ¿qué patrón es?',
        ['*Publish and subscribe.', 'Process coordinator.', 'Maestro-esclavo.', 'Layered.'],
        'Mensajería muchos a muchos con desacoplamiento total. En App Reclamos la cátedra lo usa para las notificaciones push.', PRAC),
    una('Aplicaciones cuyos componentes intercambian mensajes que requieren una transformación importante entre el formato de origen y el de destino: ¿qué patrón es?',
        ['*Broker (agente).', 'Peer-to-peer.', 'Layered.', 'Repositorio.'],
        'El broker centraliza (hub and spoke): recibe, transforma y rutea los mensajes. Puede ser un punto único de falla o cuello de botella.', 'Preguntero de la cátedra'),
    una('Un componente central conoce los pasos de un proceso de negocio, los ejecuta en orden llamando a otros servicios y maneja los errores: ¿qué patrón es?',
        ['*Process coordinator.', 'Publish and subscribe.', 'Messaging.', 'Cliente-servidor.'],
        'El coordinador encapsula el proceso; los servicios que llama no se conocen entre sí.', PRAC),
    una('¿Qué patrón describe componentes independientes que interactúan a través de un modelo central de datos?',
        ['*Repositorio.', 'Broker.', 'Peer-to-peer.', 'MVC.'],
        'Repositorio: todos comparten un almacén central. Viene en el cuadro «característica → patrón» del parcial.', 'Preguntero de la cátedra'),
    varias('¿Qué ventajas tienen los sistemas distribuidos?',
           ['*Compartir recursos de hardware y software.', '*Apertura: estándares que permiten combinar proveedores.', '*Concurrencia y tolerancia a fallas.', '*Escalabilidad en tamaño, distribución y manejabilidad.', 'Son más fáciles de probar que los centralizados.'],
           'La contra: son más complejos de entender y probar, más difíciles de administrar y asegurar, y menos predecibles.', PRAC),
    varias('¿Cuáles son falacias de los sistemas distribuidos?',
           ['*La red es confiable (siempre está disponible).', '*La latencia es cero y el ancho de banda es infinito.', '*La red es segura y la topología nunca cambia.', 'Los mensajes pueden perderse.'],
           'Son ocho suposiciones falsas (también: un único administrador, costo de transporte cero, red homogénea). Que los mensajes se pierdan es real, no una falacia.', PRAC),
]

MICRO = [
    varias('¿Qué características comunes tienen las arquitecturas de microservicios?',
           ['*Composición vía servicios desplegados en forma independiente.', '*Organización en torno a capacidades de negocio (productos, no proyectos).', '*Gestión de datos descentralizada: cada servicio con su base.', '*Extremos inteligentes y tuberías tontas.', 'Un bus central inteligente que concentra la lógica.'],
           'También: gobierno descentralizado, automatización de la infraestructura y diseño para la falla. El bus inteligente es más de SOA.', PRAC),
    varias('Comparando monolito y microservicios, ¿qué es correcto?',
           ['*El monolito es más fácil de implementar al comienzo.', '*Los microservicios se despliegan y escalan por separado.', '*En un monolito, un cambio obliga a desplegar toda la aplicación.', 'Los microservicios comparten una única base de datos.', 'El monolito escala mejor por partes.'],
           'Cada microservicio tiene su base y se escala solo lo que hace falta. En el monolito se replica todo.', P23),
    varias('¿Qué desventajas tienen los microservicios?',
           ['*Performance: la comunicación por red agrega latencia.', '*Más puntos de falla y trazabilidad difícil de un proceso completo.', '*Transacciones distribuidas y complejidad del despliegue.', '*Necesitan un equipo maduro y mucha automatización.', 'No permiten usar distintas tecnologías.'],
           'Permiten tecnologías distintas por servicio (es una ventaja). El resto son los costos de un sistema distribuido.', PRAC),
    varias('¿Cuándo NO conviene usar microservicios?',
           ['*Con equipos chicos o poco maduros.', '*En un producto nuevo con dominio poco conocido y cambios frecuentes.', '*Si se cae en una base de datos compartida (anti-patrón).', 'Cuando partes del sistema necesitan escalar distinto.'],
           'Escalar partes distinto es justamente un motivo a favor. Con un dominio nuevo conviene empezar por un monolito modular.', PRAC),
    una('¿Qué agrupa el patrón de descomposición por subdominio?',
        ['*Un servicio por subdominio del negocio, identificado con DDD (núcleo, soporte y genérico).', 'Un servicio por tabla de la base de datos.', 'Un servicio por pantalla.', 'Un servicio por desarrollador.'],
        'Se identifican los subdominios (contextos acotados) y cada uno se mapea a un servicio. La alternativa es por capacidad de negocio.', PRAC),
    varias('Sobre los tipos de subdominio de DDD, ¿qué es correcto?',
           ['*El núcleo (core) es lo que le da valor al negocio y lo diferencia.', '*Los de soporte son propios del negocio pero no lo distinguen.', '*Los genéricos los tiene cualquier sistema (autenticación, notificaciones) y se pueden comprar o tercerizar.', 'El genérico es el más importante y se desarrolla primero.'],
           'Al núcleo se le dedica el mejor esfuerzo; los genéricos conviene resolverlos con productos existentes.', PRAC),
    varias('¿Qué hace el patrón API Gateway?',
           ['*Es el único punto de entrada para los clientes.', '*Rutea cada pedido al microservicio que corresponde y oculta su ubicación.', '*Puede componer respuestas de varios servicios, autenticar y transformar protocolos.', 'Guarda los datos de todos los servicios.'],
           'Desventajas: es un componente más para desarrollar y administrar, y puede ser un cuello de botella o un punto único de falla.', PRAC),
    varias('¿Qué desventajas tiene el API Gateway?',
           ['*Es otro componente para desarrollar, desplegar y operar.', '*Si no se replica puede ser un punto único de falla o un cuello de botella.', '*Agrega un salto de red (latencia).', 'Obliga a los clientes a conocer la ubicación de cada servicio.'],
           'Lo último es justamente el problema que resuelve: el gateway oculta la ubicación de los servicios.', '2º parcial 2025'),
    una('¿Qué es Backends for Frontends (BFF)?',
        ['*Una variante del API Gateway: un gateway separado para cada tipo de cliente (web, mobile, externos).', 'Un patrón de base de datos.', 'Un microservicio por pantalla.', 'Un servidor de archivos estáticos.'],
        'Cada frontend tiene un backend a su medida. En App Reclamos la cátedra usa WebAPIGateway, MobileAPIGateway y PublicAPIGateway.', PRAC),
    varias('¿Qué es cierto del patrón Base de datos por servicio?',
           ['*Los datos de cada servicio son privados y solo se acceden por su API.', '*Permite elegir la base más conveniente para cada servicio (persistencia políglota).', '*Complica las consultas y transacciones que cruzan varios servicios.', 'Obliga a todos los servicios a usar el mismo motor de base de datos.'],
           'Da bajo acoplamiento a cambio de transacciones distribuidas y consistencia eventual.', PRAC),
    una('Desplegar cada instancia de servicio en su propia máquina virtual o contenedor corresponde al patrón…',
        ['*Single Service per Host.', 'Multiple Services per Host.', 'API Gateway.', 'Base de datos por servicio.'],
        'Single Service per Host aísla cada servicio (variantes: por máquina virtual o por contenedor). Multiple Services per Host comparte el host y usa mejor los recursos.', PRAC),
    una('Los patrones para microservicios se agrupan en tres capas. ¿Cuál es la correcta?',
        ['*Infraestructura (despliegue), infraestructura de aplicación (API Gateway, BFF) y aplicación (descomposición, base de datos por servicio).', 'Presentación, negocio y datos.', 'Creacionales, estructurales y de comportamiento.', 'Modelo, vista y controlador.'],
        'Es la clasificación de Chris Richardson que usa la cátedra. Las creacionales/estructurales/comportamiento son de los patrones de diseño (3º parcial).', PRAC),
    varias('¿Qué principios sigue REST?',
           ['*Sin estado: cada pedido lleva todo lo necesario.', '*Interfaz uniforme sobre recursos identificados por URI.', '*Cliente-servidor y respuestas que se pueden cachear.', 'Conexión permanente entre cliente y servidor.'],
           'REST usa HTTP (GET, POST, PUT, DELETE) y suele intercambiar JSON. Es interoperable y escalable; su costo es la performance.', PRAC),
]

PRACT = [
    varias('Al armar la vista de funcionalidad, ¿qué casos de uso conviene elegir?',
           ['*Un ABMC representativo (el más complejo), que define cómo se hacen los demás.', '*Las transacciones más complejas o centrales del negocio.', '*Un reporte o estadística representativa.', '*Los que resuelven RNF significativos, en especial los que tienen actores secundarios (sistemas externos).', 'Todos los casos de uso del listado.'],
           'Se eligen los arquitectónicamente significativos y cada uno lleva una justificación que nombra el RNF que resuelve.', P23),
    vf('Cada RNF marcado como significativo para la arquitectura (SPA = Sí) tiene que quedar resuelto por algún caso de uso de la vista, algún componente y algún nodo.', True,
       'Es el control de consistencia entre las tres vistas. Los RNF con SPA = No (logo, colores) no cambian la arquitectura.', PRAC),
    una('En la vista de diseño de un monolito, ¿qué estilos usa la cátedra en sus casos resueltos?',
        ['*Layered más N-Tier cliente-servidor (y Publish and Subscribe si hay notificaciones push).', 'Microservicios con API Gateway.', 'Peer-to-peer.', 'Maestro-esclavo.'],
        'App Reclamos monolítico: Layered para organizar, N-Tier para la vista de ejecución y Publish and Subscribe para las notificaciones.', PRAC),
    varias('En el diseño global con microservicios, ¿qué elementos aparecen?',
           ['*Subsistemas de interfaz de usuario (web, mobile).', '*API Gateways (uno por tipo de cliente y uno público).', '*Microservicios con su base de datos.', '*Servicios de integración con cada sistema externo.', 'Una única base de datos compartida.'],
           'Así está armado el diseño global de App Reclamos y del tipo parcial del Consultorio.', PRAC),
    una('Si el enunciado dice «la base de datos de pacientes se espejará en la nube para asegurar alta disponibilidad», ¿en qué vista se resuelve sobre todo?',
        ['*En la de despliegue: dos nodos de base de datos, uno espejo del otro.', 'Solo en la de funcionalidad.', 'En el diagrama de secuencia.', 'No se modela.'],
        'Los RNF de infraestructura (nube, espejado, servidores) se ven en el despliegue.', PRAC),
    una('En el enunciado de control de acceso (2024), tres RNF piden componentes para hablar con los lectores RFID, los de huella y los controladores de puertas. ¿Qué patrón indican?',
        ['*Broker: un intermediario con un proxy por tipo de dispositivo.', 'Peer-to-peer.', 'Maestro-esclavo.', 'Repositorio.'],
        'El broker traduce el protocolo de cada dispositivo y la lógica no conoce el hardware: se suma otro lector sin tocarla.', '2º parcial 14/09/2024'),
    vf('Un sistema externo que aparece como actor secundario en la vista de funcionalidad (por ejemplo, Mercado Pago) suele tener un componente de interfaz o un servicio de integración en la vista de diseño y su propio nodo en la de despliegue.', True,
       'Es el hilo que une las tres vistas: actor secundario → componente de interfaz → nodo externo.', PRAC),
]


def armar_quiz():
    S = lambda t, d, ps: dict(titulo=t, descripcion=d, preguntas=ps)
    secs = [S('Arquitectura y proceso de diseño', 'Qué es la arquitectura, el arquitecto, RNF y requerimientos significativos, Gorton, validación, documentación, ISO 25000', ARQ),
            S('Vistas arquitectónicas', '4+1, vistas del PUD, qué diagrama va en cada vista, notación de componentes y despliegue', VISTAS),
            S('Estilos y patrones arquitectónicos', 'Capas, partición, hexagonal, cliente-servidor, maestro-esclavo, P2P, MVC, SOA, EDA, sistemas distribuidos e incompatibilidades entre componentes', ESTILOS),
            S('Monolito y microservicios', 'Características, ventajas, cuándo usarlos, subdominios, API Gateway, BFF, base por servicio, despliegue y REST', MICRO),
            S('El práctico: vistas de un caso', 'Qué casos de uso elegir, cómo se cruzan las vistas y qué va en cada una', PRACT)]
    return dict(titulo='DSI · 2º parcial', descripcion='Teoría del 2º parcial (diseño de arquitecturas) en el formato de opción múltiple de 2026: una o varias correctas; si marcás una incorrecta, la pregunta vale 0.', secciones=secs)


# ───────────────────────── Preguntero del teórico ─────────────────────────
R_CONTEXTO = ('<p>Muestra el lugar del <b>diseño de la arquitectura de software</b> en el desarrollo: es el puente entre los requerimientos y la construcción, y se hace en ida y vuelta con las demás actividades (no es una cascada).</p><ul>'
              '<li><b>Desde el análisis</b> (de dominio, de requerimientos y de riesgos) llegan los requerimientos funcionales y de calidad. Si al diseñar algo no es factible o hay conflictos, la arquitectura devuelve <b>pedidos de modificación de requerimientos</b>.</li>'
              '<li><b>Con el diseño de la arquitectura de hardware</b> se negocia: el hardware disponible (servidores, red, dispositivos) condiciona al software, y el software puede pedir <b>modificaciones</b> (más servidores, redundancia, otra red).</li>'
              '<li><b>Hacia el diseño detallado, la codificación, la integración y el testing</b> baja la arquitectura de software, que funciona como <b>restricción</b>: los desarrolladores la tienen que respetar. Lo que se descubre al construir vuelve y puede obligar a ajustarla.</li></ul>'
              '<p>Resume dos ideas de la unidad: la arquitectura es el enlace entre la ingeniería de requerimientos y el diseño, y el proceso es iterativo.</p>')

R_DISENO_ARQ = ('<p><b>Diseño:</b> transformar los requerimientos (el <i>qué</i>, que dejó el análisis) en una solución concreta (el <i>cómo</i>), teniendo en cuenta los RNF y las restricciones del entorno de implementación. Produce el modelo de diseño: subsistemas, interfaces, clases de diseño, datos e interfaz de usuario.</p>'
                '<p><b>Diseño arquitectónico:</b> la primera etapa del diseño y la de más alto nivel. Decide la estructura global: estilos y patrones, subsistemas y componentes con sus interfaces, y cómo se reparten en el hardware, a partir de los requerimientos significativos. Es la asignación de los requerimientos esenciales a una tecnología y el enlace entre la ingeniería de requerimientos y el diseño.</p>'
                '<p><b>Relación:</b> el diseño arquitectónico enmarca y restringe al diseño detallado, que se hace adentro de cada componente respetando sus interfaces (clases, algoritmos, datos, pantallas). Es iterativo: si el detallado encuentra un problema (performance, una interfaz que no alcanza), se vuelve a la arquitectura.</p>')

R_WORKFLOW = ('<p><b>Propósito del workflow de diseño</b> (PUD): adquirir una comprensión profunda de los RNF y las restricciones (lenguajes, reutilización de componentes, sistema operativo, distribución, concurrencia, base de datos, interfaz, transacciones); '
              'crear una entrada adecuada para la implementación (subsistemas, interfaces y clases); descomponer el trabajo en partes manejables por distintos equipos; capturar temprano las interfaces entre subsistemas; '
              'razonar sobre el diseño con una notación común; y crear una abstracción sin costuras de la implementación (que la implementación sea un refinamiento directo del diseño).</p>'
              '<p><b>Rol en el ciclo iterativo e incremental:</b> es el foco al final de la elaboración y al comienzo de la construcción. En elaboración se diseña la arquitectura (la línea base) con los casos de uso significativos; en construcción se diseña el resto, iteración por iteración: cada iteración diseña los casos de uso que le tocan y suma un incremento.</p>'
              '<table><tr><th>Análisis</th><th>Diseño</th></tr>'
              '<tr><td>Modelo conceptual: abstracción que evita la implementación</td><td>Modelo físico: plano de la implementación</td></tr>'
              '<tr><td>Genérico (independiente del diseño)</td><td>Específico para una implementación</td></tr>'
              '<tr><td>Tres estereotipos de clases: entidad, control e interfaz</td><td>Tantos estereotipos como permita el lenguaje</td></tr>'
              '<tr><td>Menos formal y más barato (1 a 5 respecto del diseño)</td><td>Más formal y más caro</td></tr>'
              '<tr><td>Pocas capas; poco foco en la secuencia</td><td>Muchas capas; mucho foco en la secuencia</td></tr>'
              '<tr><td>Esboza el diseño; puede no mantenerse todo el ciclo de vida</td><td>Manifiesta el diseño; se mantiene todo el ciclo de vida</td></tr>'
              '<tr><td>Define una estructura que es la entrada esencial del diseño</td><td>Da forma al sistema preservando esa estructura</td></tr></table>')

R_MODELOS = ('<p>El workflow de diseño deja dos modelos y la descripción de la arquitectura:</p>'
             '<table><tr><th>Modelo</th><th>Cómo está conformado</th><th>Diagramas UML</th></tr>'
             '<tr><td>Modelo de diseño</td><td>Un sistema de diseño (el subsistema de más arriba) que contiene <b>subsistemas de diseño</b> con sus <b>interfaces</b>; adentro, <b>clases de diseño</b> (con atributos, operaciones y relaciones en la sintaxis del lenguaje) '
             'y las <b>realizaciones de casos de uso-diseño</b>, que muestran cómo colaboran las clases para cada caso de uso.</td>'
             '<td>Paquetes y componentes (subsistemas e interfaces); clases; secuencia y comunicación (realizaciones); máquina de estados (clases con estados); actividad.</td></tr>'
             '<tr><td>Modelo de despliegue</td><td><b>Nodos</b> (procesadores o dispositivos), sus <b>conexiones</b> (protocolos) y qué componentes corren en cada uno.</td><td>Despliegue.</td></tr>'
             '<tr><td>Descripción de la arquitectura</td><td>Las <b>vistas</b> de los dos modelos con solo los elementos arquitectónicamente significativos.</td><td>Los mismos, filtrados.</td></tr></table>')

R_LAYERED = ('<p><b>Layered: ventajas</b> — cambios acotados a una capa, capas reemplazables y reutilizables, fácil de entender y de repartir entre equipos, seguridad por niveles. '
             '<b>Desventajas</b> — performance (cada pedido atraviesa todas las capas), cuesta separar limpio las responsabilidades, tentación de saltear capas y un cambio en la base puede subir hasta la presentación. '
             'La hexagonal, con sus ventajas y desventajas, está en la pregunta anterior.</p>')

R_INTEGRACION = ('<ul><li><b>Una fuente de verdad por dato:</b> cada dato tiene un sistema dueño y los demás lo consultan por su API en vez de copiarlo (datos maestros, identificadores únicos compartidos).</li>'
                 '<li><b>Exponer la funcionalidad como servicios</b> con interfaces y contratos bien definidos y estándares abiertos (REST/JSON, SOA), documentados y versionados.</li>'
                 '<li><b>Un intermediario de integración</b> (broker o bus de servicios) que transforme formatos y rutee entre sistemas heterogéneos, en vez de conexiones punto a punto entre todos.</li>'
                 '<li><b>Eventos y mensajería</b> (publish and subscribe, colas) para que un cambio en un sistema llegue a los demás sin acoplarlos ni hacerlos esperar.</li>'
                 '<li><b>Adaptadores</b> (estilo hexagonal) para cada sistema externo y un <b>API Gateway</b> como entrada única, así un cambio en otro sistema no toca el núcleo.</li>'
                 '<li><b>Seguridad centralizada</b> (inicio de sesión único, OAuth) y monitoreo de las integraciones.</li></ul>'
                 '<p><b>Ejemplo:</b> en un hospital, turnos, historia clínica y facturación usan el mismo padrón de pacientes: el servicio de pacientes es el dueño y publica un evento cuando un paciente cambia; los demás se actualizan solos.</p>')

R_MICRO_RNF = ('<ul><li><b>Escalabilidad:</b> cada servicio escala solo, según su carga.</li><li><b>Disponibilidad y resiliencia:</b> las fallas quedan aisladas en un servicio; el resto sigue funcionando.</li>'
               '<li><b>Mantenibilidad y modificabilidad:</b> servicios chicos, con una sola responsabilidad, que se cambian y despliegan por separado.</li><li><b>Testeabilidad:</b> cada servicio se prueba solo.</li>'
               '<li><b>Despliegue continuo y agilidad:</b> equipos independientes y releases frecuentes.</li><li><b>Heterogeneidad tecnológica:</b> cada servicio elige su lenguaje y su base.</li></ul>'
               '<p><b>Complica:</b> el desempeño (llamadas por red), la consistencia de los datos (consistencia eventual), la seguridad (más puntos expuestos) y la operación (monitorear y desplegar muchos servicios).</p>')

R_INCOMPAT = ('<p>Al armar un sistema con componentes existentes, la interfaz que un componente <b>requiere</b> casi nunca coincide exacto con la que otro <b>provee</b>. Hay tres casos:</p>'
              '<table><tr><th>Tipo</th><th>Qué pasa</th><th>Ejemplo</th></tr>'
              '<tr><td>De parámetros</td><td>Las operaciones tienen el mismo nombre, pero distinto tipo o cantidad de parámetros.</td><td>Se requiere <i>enviarMail(destino, asunto, cuerpo)</i> y el componente ofrece <i>enviarMail(mensaje)</i>, con un objeto Mensaje.</td></tr>'
              '<tr><td>De operación</td><td>Los nombres de las operaciones de la interfaz requerida y de la provista son distintos.</td><td>Se requiere <i>obtenerCotizacion(moneda)</i> y el componente ofrece <i>getExchangeRate(currency)</i>.</td></tr>'
              '<tr><td>Operación incompleta</td><td>La interfaz provista es un subconjunto de la requerida (o al revés).</td><td>Se requieren <i>pagar()</i>, <i>reembolsar()</i> y <i>consultarEstado()</i>, y el componente de pagos solo ofrece <i>pagar()</i> y <i>consultarEstado()</i>.</td></tr></table>'
              '<p>Se resuelven con un <b>adaptador</b>: código extra («glue code») que traduce una interfaz en la otra (arma el objeto Mensaje, renombra la llamada o implementa lo que falta).</p>')

R_COMPOSICION = ('<p>Componer es integrar componentes entre sí y con código nuevo para armar un componente o un sistema. Las tres formas (son las tres figuras del parcial):</p>'
                 '<ul><li><b>Secuencial</b> (A, código extra, B): el componente nuevo llama a A y después a B, usando sus interfaces provistas en secuencia; el código extra toma la salida de A, la adapta y se la pasa a B. '
                 '<i>Cuándo:</i> para encadenar servicios que no se conocen entre sí; por ejemplo, validar un pedido con un componente y calcular el envío con otro para «confirmar compra».</li>'
                 '<li><b>Jerárquica</b> (A sobre B): un componente llama directamente a los servicios del otro: la interfaz requerida de A se conecta con la provista de B. Si coinciden, no hace falta código extra; si no, un adaptador. '
                 '<i>Cuándo:</i> cuando un componente necesita lo que otro ofrece; por ejemplo, facturación que usa un componente de cálculo de impuestos.</li>'
                 '<li><b>Aditiva</b> (A y B adentro de un componente nuevo, con código extra): se juntan las interfaces de dos o más componentes para crear uno nuevo, cuya interfaz combina las de A y B; A y B no dependen entre sí. '
                 '<i>Cuándo:</i> para ofrecer en un solo componente funciones que vienen de varios; por ejemplo, «gestión de clientes» que suma un componente de datos personales y otro de cuentas corrientes.</li></ul>'
                 '<p>Al componer pueden aparecer incompatibilidades de interfaz (pregunta anterior) y hay que elegir entre funcionalidad, rendimiento y facilidad de cambio.</p>')


F23, F23B, PA, PB, PC, PREG = ('2º parcial 16/09/2023', 'Otra comisión, 2023', 'Otro parcial (A)', 'Otro parcial (B)', 'Otro parcial (C)', 'Preguntero de la cátedra')
PRACTICAR = 'No salió en los teóricos que tenemos: es la base del práctico cuando piden microservicios'
K1_23, K6, K3 = '2º parcial 18/09/2023 (3K1)', '3K6, 2023', '3K3'
K5A, K5B = '3K5 (tema A)', '3K5 (tema B)'
K7A, K7B = '2º parcial 09/09/2024 (3K7, tema A)', '2º parcial 2024 (3K7, tema B)'
P25A, P25B, P25C = '2º parcial 2025 (tema A)', '2º parcial 2025 (tema B)', '2º parcial 2025 (otra comisión)'
VIEJO = 'Parciales del programa anterior (20 puntos cada pregunta)'


def fig_capas():
    E = [dict(id='p', tipo='capa', x=4, y=4, w=452, h=70, titulo='Capa de Presentación'),
         dict(id='ui', tipo='sub', x=110, y=22, w=240, titulo='PresentacionWeb', items=['PresWebPrestamos']),
         dict(id='n', tipo='capa', x=4, y=104, w=452, h=92, titulo='Capa de Lógica de Negocio'),
         dict(id='g', tipo='sub', x=110, y=122, w=240, titulo='GestionDePrestamos', cols=2, items=['Prestamo', 'Socio']),
         dict(id='d', tipo='capa', x=4, y=226, w=452, h=70, titulo='Capa de Persistencia'),
         dict(id='per', tipo='sub', x=110, y=244, w=240, titulo='Persistencia', items=['Persistencia']),
         dict(id='bd', tipo='bd', x=380, y=246, w=70, h=44, titulo='BD')]
    I = [('g', 'arriba', .5, 'IPrestamo'), ('per', 'arriba', .5, 'IMaterializar')]
    C = [('ui', 'i:IPrestamo', 'dep'), ('g', 'i:IMaterializar', 'dep'), ('per', 'bd', 'dep')]
    return componentes(E, 460, 300, C, I)


def fig_contexto():
    """El gráfico del 2º parcial 2025 (otra comisión): dónde está el diseño de la arquitectura de software."""
    caja = lambda x, y, w, h, t: (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='7' fill='#e2e8f0' stroke='#475569'/>"
                                  + ''.join(f"<text x='{x + w / 2}' y='{y + h / 2 - 6 * (len(t) - 1) + 12 * i + 4}' font-size='10' text-anchor='middle' font-weight='700' fill='#0f172a'>{l}</text>" for i, l in enumerate(t)))
    fl = lambda x1, y1, x2, y2: f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#334155' stroke-width='1.3' marker-end='url(#pf)'/>"
    et = lambda x, y, t, a='middle': f"<text x='{x}' y='{y}' font-size='9' text-anchor='{a}' fill='#1e3a8a'>{t}</text>"
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 645 250' font-family='DejaVu Sans, Arial, sans-serif'>"
            "<defs><marker id='pf' markerWidth='8' markerHeight='8' refX='7' refY='4' orient='auto'><path d='M0,0 L8,4 L0,8 z' fill='#334155'/></marker></defs>"
            + caja(5, 20, 165, 62, ['Análisis de dominio,', 'de requerimientos', 'y de riesgos']) + caja(240, 25, 165, 52, ['Diseño de la', 'arquitectura de software'])
            + caja(475, 25, 165, 52, ['Diseño de la', 'arquitectura de hardware']) + caja(240, 180, 165, 62, ['Diseño detallado,', 'codificación,', 'integración y testing'])
            + fl(170, 38, 238, 38) + et(204, 32, 'Req., calidad') + fl(240, 66, 172, 66) + et(204, 80, 'Modif. req.')
            + fl(475, 38, 407, 38) + et(441, 32, 'Arq. hard') + fl(405, 66, 473, 66) + et(441, 80, 'Modif.')
            + fl(300, 77, 300, 178) + et(294, 132, 'Arq. software', 'end') + fl(345, 180, 345, 79) + et(351, 132, 'Restricción', 'start')
            + '</svg>')


def preguntero():
    fig = lambda svg, w='100%': f"<div class='svg' style='width:{w};margin:5pt auto'>{svg}</div>"
    T1, T2, T3, T4 = 'Arquitectura y proceso de diseño', 'Vistas arquitectónicas', 'Estilos y patrones arquitectónicos', 'Monolito y microservicios'
    T5 = 'Diseño con componentes'
    Q = [
        (T1, 'Defina qué es la arquitectura de software. ¿Para qué se necesita, por qué es importante diseñarla y qué hay que tener en cuenta al hacerlo?', f'{PC} · {K1_23} · {PREG}',
         '<p>La arquitectura de software <b>captura la estructura del sistema en términos de componentes y de cómo interactúan</b>, define reglas de diseño que afectan a todo el sistema y considera cómo puede cambiar. '
         'Es un <b>conjunto de decisiones</b> que se toman para cumplir los requerimientos funcionales y no funcionales, y se muestra con <b>vistas</b> según el interés de cada involucrado.</p>'
         '<p><b>Para qué:</b> es la base sobre la que se monta el producto, así que tiene que ser robusta. Permite comunicar el sistema a los involucrados, analizar antes de construir si va a cumplir las cualidades pedidas, planificar y repartir el trabajo por componentes y reutilizar a gran escala.</p>'
         '<p><b>Por qué diseñarla:</b> son las decisiones más tempranas y las más caras de cambiar. El <b>diseño arquitectónico</b> es la asignación de los requerimientos esenciales a una tecnología específica: el plan del diseño y el enlace entre la ingeniería de requerimientos y el diseño.</p>'
         '<p><b>Qué tener en cuenta:</b> los RNF y las restricciones (tecnologías impuestas, nube, seguridad, disponibilidad), los requerimientos funcionales significativos, sus prioridades y conflictos, los sistemas externos con los que se integra, cómo se van a distribuir clientes y servidores, los patrones disponibles, cómo va a evolucionar y lo que sabe hacer el equipo.</p>'),
        (T1, 'Los requerimientos no funcionales (RNF) impactan en la elección de la arquitectura. Mencione dos RNF genéricos y explique cómo impacta en el diseño de la arquitectura el hecho de considerarlos críticos.', f'{F23} · {F23B} · {PREG}', P.R_RNF),
        (T1, 'Mencione al menos tres RNF que afectan la elección del modelo arquitectónico y explique cómo. Plantee un conflicto arquitectónico entre dos RNF y cómo podría abordarse.', PB,
         '<p>Los tres (o más) de la tabla de la pregunta anterior: desempeño, disponibilidad, seguridad, mantenibilidad, protección.</p>'
         '<p><b>Conflicto: desempeño contra seguridad.</b> En un sistema de ventas, la seguridad pide cifrar las comunicaciones, validar en cada capa y autenticar cada pedido; todo eso agrega tiempo a cada transacción. '
         '<b>Cómo abordarlo:</b> priorizar con el cliente cuál pesa más en cada parte, cifrar y validar fuerte solo lo sensible (pagos, datos personales), cachear lo ya validado y escalar horizontalmente lo que quede lento.</p>'
         '<p><b>Otro clásico: desempeño contra mantenibilidad.</b> Uno pide pocos componentes grandes y el otro muchos chicos. Compromiso: componentes chicos y bien separados, pero desplegados juntos para no pagar comunicación por red.</p>'),
        (T1, '¿Qué significa que un requerimiento sea significativo para la arquitectura? Dé un ejemplo propio con requerimientos funcionales y no funcionales.', PA,
         '<p>Que <b>impacta en las decisiones estructurales</b>: en el estilo o los patrones, en qué componentes hay y cómo se comunican, en las tecnologías o en la distribución en el hardware. El arquitecto los analiza primero porque guían todo el diseño. En los enunciados se marcan con la columna <b>SPA</b> (significativo para la arquitectura).</p>'
         '<p><b>Ejemplo: turnos de una clínica.</b></p><ul>'
         '<li><b>RF significativo:</b> «los pacientes reservan turnos desde la web y desde una app mobile». Obliga a tener dos clientes y una lógica común en un servidor (cliente-servidor de N capas o una API compartida).</li>'
         '<li><b>RNF significativo:</b> «el sistema tiene que seguir funcionando aunque se caiga un servidor». Pide componentes redundantes y la base espejada.</li>'
         '<li><b>No significativo:</b> «los botones son celestes»: se resuelve en la presentación sin tocar la estructura.</li></ul>'),
        (T1, '¿Cuáles son las actividades del proceso de diseño de la arquitectura de software que propone Ian Gorton? Explique (o grafique) en qué consiste cada una.', f'{F23} (obligatoria) · {F23B} · {K1_23} · {K3} · {K6} · {PB} · {PC} · {PREG} · {VIEJO}',
         P.R_GORTON + '<p><b>Gráfico:</b> Determinar requerimientos arquitectónicos → Diseño arquitectónico → Validación, con flechas de vuelta de la validación a los dos pasos anteriores.</p>'),
        (T1, 'Describa (o grafique) el proceso de diseño arquitectónico, detallando las salidas de cada etapa, y aplíquelo a un ejemplo concreto. Variante: explique solo la actividad «Determinar los requerimientos arquitectónicos», sus salidas y un ejemplo.',
         f'{PA} · {K5A} · {K5B} · {K6} · {K7B} · {PREG}',
         P.R_GORTON_SALIDAS +
         '<p><b>Lo que deja decidido el diseño arquitectónico (paso 2)</b>, en concreto: la distribución geográfica de los requerimientos de cómputo; el hardware de clientes y servidores; la configuración y cantidad de niveles de hardware; los mecanismos y lenguajes de comunicación de la red; el sistema operativo; el paradigma de desarrollo; los lenguajes de front end y de back end; el sistema de gestión de base de datos; dónde corren los procesos; dónde están los datos físicos y cómo se sincronizan si están distribuidos.</p>'),
        (T1, '¿Por qué es importante diseñar y documentar la arquitectura? ¿Cómo se documenta? Detalle al menos cinco aspectos que hay que documentar.', f'{F23B} · {P25B} · {PB} · {PC} · {PREG} · {VIEJO}',
         '<p><b>Diseñarla</b> importa porque son las decisiones más tempranas y más caras de cambiar, y de ellas dependen las cualidades del sistema (ver la primera pregunta). El documento de arquitectura reúne las <b>decisiones</b> tomadas, siempre con el contexto en que se tomaron, y las muestra con vistas. Es importante porque:</p>'
         '<ol><li>otros pueden entender y evaluar el diseño (sobre todo el resto del equipo);</li><li>se puede entender cuando se lo retoma después de un tiempo;</li>'
         '<li>el equipo y la organización aprenden del razonamiento detrás del diseño;</li><li>permite analizarlo: performance probable, métricas como acoplamiento y cohesión.</li></ol>'
         '<p>También sirve para comunicar entre involucrados, comparar arquitecturas, planificar el desarrollo, expresar lo que no debe cambiar y verificar que la implementación la respete.</p>'
         '<p><b>Plantilla:</b> 1. nombre del producto; 2. contexto del proyecto; 3. requisitos de arquitectura (objetivos clave, casos de uso de la arquitectura, requisitos de los interesados, restricciones, RNF, riesgos); '
         '4. solución (patrones relevantes, resumen de la arquitectura, vistas estructurales y de comportamiento, problemas de implementación); 5. análisis de la arquitectura (escenarios y riesgos: la validación).</p>'),
        (T1, 'En el contexto del ciclo de vida del PUD, ¿cuándo se diseña la arquitectura?', f'{F23B} · {K1_23} · {PREG} · {VIEJO}',
         '<p>El PUD está <b>centrado en la arquitectura</b>. En <b>inicio</b> se esboza una arquitectura candidata (con los casos de uso más críticos) para ver que el proyecto es factible. '
         'En <b>elaboración</b> se diseña, implementa y valida la <b>línea base de la arquitectura</b> con los casos de uso arquitectónicamente significativos: es el objetivo principal de la fase. '
         'En <b>construcción</b> se completa el sistema sobre esa arquitectura, que ya casi no cambia, y en <b>transición</b> solo se ajusta. El workflow de diseño tiene su pico al final de elaboración y al comienzo de construcción.</p>'
         '<p>La hace el <b>arquitecto</b> en la actividad «diseño de la arquitectura» (nodos y configuraciones de red, subsistemas e interfaces, clases significativas y mecanismos genéricos), y queda en la descripción de la arquitectura (vistas de los modelos).</p>'),
        (T1, 'Explique qué aspectos del sistema de información (del software) se diseñan. Dé una definición aplicable al proceso de diseño y ejemplifique.', f'{K7A} · {VIEJO}', P.R_ASPECTOS),
        (T1, 'Explique qué es un conflicto arquitectónico y qué significan estos dos, con un ejemplo y una solución: «utilizar componentes de granularidad gruesa (alta) mejora la performance pero reduce la mantenibilidad»; «la introducción de datos redundantes mejora la disponibilidad pero hace la seguridad más difícil».', f'{K1_23} · {K6} · {VIEJO}', P.R_CONFLICTOS),
        (T1, 'Describa la actividad de validación dentro del proceso de diseño arquitectónico. Explique por qué es un desafío validar la arquitectura en esta etapa y detalle las dos técnicas principales, con un ejemplo de escenarios.', P25A, P.R_VALIDACION),
        (T1, 'Explique detalladamente lo que representa el siguiente gráfico (análisis, diseño de la arquitectura de software y de hardware, diseño detallado).', P25C,
         fig(fig_contexto(), '74%') + R_CONTEXTO),
        (T1, 'Explique qué es el diseño y qué es el diseño arquitectónico, y la relación entre estas actividades.', VIEJO, R_DISENO_ARQ),
        (T1, '¿Cuál es el propósito del workflow de diseño? Explique qué rol tiene el diseño en el ciclo de vida iterativo e incremental del PUD y las diferencias con el workflow de análisis.', VIEJO, R_WORKFLOW),
        (T2, 'Explique por qué se utilizan vistas para modelar la arquitectura, qué vistas se utilizan y qué diagramas de UML se emplean en cada una.', f'{PA} · {PB} · {PC} · {K6} · {PREG}',
         '<p>Una arquitectura es demasiado compleja para mostrarla en un solo diagrama y a cada involucrado le interesa una parte. Una <b>vista</b> es la proyección de los modelos para un involucrado y sus intereses: muestra lo que necesita y oculta lo demás. Juntas, relacionadas por los casos de uso, describen la arquitectura completa.</p>'
         '<table><tr><th>Vista</th><th>Qué muestra</th><th>Diagramas UML</th></tr>'
         '<tr><td>Casos de uso (funcionalidad)</td><td>El comportamiento visto por usuarios, analistas y testers; une a las otras con los CU arquitectónicamente significativos.</td><td>Casos de uso (y actividad o secuencia para describirlos)</td></tr>'
         '<tr><td>Diseño (lógica)</td><td>Clases, interfaces y colaboraciones: el vocabulario del problema y la solución; estructura estática.</td><td>Clases, objetos, comunicación, paquetes; en el práctico, componentes</td></tr>'
         '<tr><td>Procesos (interacción)</td><td>Hilos y procesos: concurrencia y sincronización, comportamiento dinámico.</td><td>Actividad, secuencia, máquina de estados</td></tr>'
         '<tr><td>Implementación</td><td>Componentes y archivos con los que se arma el sistema físico; organización en módulos.</td><td>Componentes (y artefactos)</td></tr>'
         '<tr><td>Despliegue</td><td>Los nodos de la topología de hardware y qué corre en cada uno.</td><td>Despliegue</td></tr></table>'
         '<p>En el práctico se piden tres: <b>funcionalidad</b> (casos de uso), <b>diseño</b> (componentes) y <b>despliegue</b>.</p>'),
        (T2, '¿Qué es el modelo de vistas arquitectónicas «4+1»? Explique cada vista y qué diagramas UML se usan.', f'{PREG} · {VIEJO}',
         '<p>Es la propuesta de Kruchten: cuatro vistas para distintos involucrados más una que las une.</p><ul>'
         '<li><b>Lógica:</b> la funcionalidad que el sistema da a los usuarios finales (clases, objetos, relaciones).</li>'
         '<li><b>De procesos:</b> concurrencia, distribución, desempeño y escalabilidad (para integradores).</li>'
         '<li><b>De desarrollo o implementación:</b> cómo se organiza el software en módulos y componentes (para programadores).</li>'
         '<li><b>Física o de despliegue:</b> la topología de hardware y dónde se ejecuta cada componente (para ingenieros de sistemas).</li>'
         '<li><b>+1, escenarios (casos de uso):</b> los casos de uso significativos que recorren y validan las otras cuatro.</li></ul>'
         '<p>El PUD las llama vista de casos de uso, de diseño, de procesos, de implementación y de despliegue (tabla de la pregunta anterior).</p>'),
        (T2, 'Explique cómo impacta en la vista arquitectónica de diseño la decisión de aplicar estilos arquitectónicos. Desarrolle un caso propio con un diagrama de componentes con al menos un estilo de su elección.', f'{F23B} · {K3} · {K5A}',
         '<p>El estilo decide <b>cómo se agrupan los componentes y por dónde se pueden comunicar</b>, así que se ve directamente en el diagrama de componentes: con <b>capas</b>, los componentes se agrupan por capa y cada capa usa solo las interfaces de la de abajo; '
         'con <b>cliente-servidor</b>, aparecen subsistemas cliente que dependen de interfaces de un servidor; con <b>publish and subscribe</b>, un componente publicador, un tópico y suscriptores; con <b>microservicios</b>, gateways y servicios independientes con su base. '
         'Además condiciona el despliegue (qué capa va en qué nivel).</p>'
         '<p><b>Caso propio: préstamos de una biblioteca, en capas.</b> La pantalla de préstamos solo conoce la interfaz <i>IPrestamo</i>; la lógica solo conoce <i>IMaterializar</i> de la persistencia; la base queda escondida detrás. Cambiar la base o la pantalla no afecta a las otras capas.</p>' + fig(fig_capas(), '62%')),
        (T2, 'Describa cómo están conformados los modelos resultantes del workflow de diseño y asócielos con los diagramas de UML que se pueden usar para construirlos.', VIEJO, R_MODELOS),
        (T3, 'Dado el estilo arquitectónico cliente-servidor (C/S): a) describa sus características; b) mencione sus variantes, destacando las diferencias entre cada una. Variante: indique ventajas y desventajas y dé un ejemplo.', f'{F23} · {K7A} · {K6}', P.R_CS + P.R_CS_MAS),
        (T3, 'Dado el estilo arquitectura orientada a eventos (EDA): a) describa sus características (al menos tres ventajas y tres desventajas); b) mencione sus variantes, destacando las diferencias, y ejemplifique.', f'{PA} · {K1_23} · {K6} · {P25A}',
         '<p><b>a)</b> Es una arquitectura <b>asíncrona y distribuida</b>, pensada para aplicaciones muy escalables. Un evento es un cambio de estado significativo. Los componentes están distribuidos y <b>solo reaccionan a eventos</b>; el productor y los consumidores están totalmente desacoplados (el productor ni sabe si hay consumidores). '
         'Usa mensajería asíncrona (colas y tópicos) con un intermediario (middleware orientado a mensajes o bus de servicios). Completar una operación de negocio suele involucrar a varios componentes que hacen una parte. Se usa mucho con SOA y microservicios. '
         '<b>Ventajas:</b> escalabilidad (se suman consumidores sin tocar al productor), desacoplamiento, agilidad para agregar funciones, reacción en tiempo real y tolerancia a fallas (si un consumidor se cae, los eventos esperan en la cola). '
         '<b>Desventajas:</b> difícil de probar y de seguir el flujo, consistencia eventual y transacciones complejas, depende de una mensajería robusta (el intermediario puede ser cuello de botella) y hay que manejar eventos duplicados o fuera de orden.</p>'
         '<table><tr><th>Variante</th><th>Cómo funciona y diferencia</th></tr>'
         '<tr><td>Publish and subscribe</td><td>Los publicadores mandan eventos a un canal o tópico sin saber quién los recibe; los suscriptores se anotan a los que les interesan. Muchos a muchos, máximo desacoplamiento; necesita una mensajería robusta. <i>Ej.: se resuelve un reclamo y les llega el aviso a todos los vecinos suscriptos.</i></td></tr>'
         '<tr><td>Broker</td><td>Un intermediario central (hub and spoke) recibe los mensajes, los transforma entre formatos y los rutea a los destinatarios. Facilita integrar sistemas heterogéneos, pero es un punto único de falla o cuello de botella si no se escala. <i>Ej.: un hospital integra laboratorio, turnos y facturación, que usan formatos distintos.</i></td></tr>'
         '<tr><td>Messaging</td><td>Los mensajes van por colas punto a punto: el emisor deja el mensaje y el receptor lo toma cuando puede. Desacopla en el tiempo y garantiza la entrega. <i>Ej.: los pedidos de una tienda se encolan y el depósito los procesa aunque haya estado caído un rato.</i></td></tr>'
         '<tr><td>Process coordinator</td><td>Un coordinador conoce los pasos de un proceso de negocio y llama a cada servicio en orden, manejando errores. Útil para procesos de varios pasos; agrega dependencia del coordinador. <i>Ej.: una compra: reservar stock → cobrar → despachar, deshaciendo si un paso falla.</i></td></tr></table>'),
        (T3, 'Describa las características del estilo arquitecturas orientadas a servicios (SOA). Indique ventajas y desventajas.', PC,
         '<p>Divide la funcionalidad en <b>servicios independientes</b> que se exponen para que otras aplicaciones los usen. Los servicios se comunican por <b>interfaces definidas formalmente</b> (contratos, WSDL en web services), con <b>estándares abiertos</b> que no dependen del lenguaje ni del sistema operativo. '
         'Se desarrollan y administran por separado, están débilmente acoplados y se pueden <b>componer</b> para armar servicios nuevos; un <b>service bus (ESB)</b> permite orquestarlos, transformar mensajes y balancear la carga.</p>'
         '<p><b>Ventajas:</b> reduce el acoplamiento (los servicios pueden estar en cualquier lugar), se prueban por separado, se reutilizan, da agilidad para armar servicios nuevos, escala agregando instancias detrás del ESB e interopera entre aplicaciones distintas. '
         '<b>Desventajas:</b> performance y volumetría (no sirve para procesar mucha información), necesita gobierno (control de qué servicios se crean y cómo se usan) y tiene más puntos de falla.</p>'),
        (T3, 'Complete el cuadro indicando a qué patrón arquitectónico corresponde cada característica y explique las principales características de dos de ellos.', f'{PB} · {PC}',
         '<table><tr><th>Característica</th><th>Patrón</th></tr>'
         '<tr><td>Se utiliza al construir nuevas funcionalidades sobre sistemas existentes y/o cuando hay un requerimiento de seguridad multinivel.</td><td>Layered (en capas)</td></tr>'
         '<tr><td>La aplicación se modela como un conjunto de servicios provistos por servidores y un conjunto de clientes que los usan.</td><td>Cliente/Servidor</td></tr>'
         '<tr><td>Componentes que intercambian mensajes que requieren una extensa transformación entre los formatos de origen y destino.</td><td>Broker</td></tr>'
         '<tr><td>La funcionalidad se organiza en servicios que se exponen para que otras aplicaciones puedan interactuar.</td><td>SOA</td></tr>'
         '<tr><td>Componentes independientes que interactúan con un modelo central de datos.</td><td>Repositorio</td></tr></table>'
         '<p><b>Layered:</b> cada capa tiene una sola responsabilidad y solo usa a la de abajo; se comunican de arriba hacia abajo; cambios acotados a una capa; costo: performance por atravesar todas las capas. '
         '<b>Broker:</b> un intermediario central recibe, transforma y rutea los mensajes; los sistemas no se conocen entre sí, así que se agregan o cambian sin tocar a los demás; costo: el broker puede ser cuello de botella o punto único de falla.</p>'),
        (T3, 'Mencione los patrones arquitectónicos que plantean comunicaciones asíncronas y descríbalos, haciendo énfasis en cuándo se recomienda cada uno.', PREG,
         '<ul><li><b>Publish and subscribe:</b> cuando varios componentes están interesados en los mismos eventos y no se quiere que el emisor los conozca (notificaciones, actualizaciones a muchos clientes).</li>'
         '<li><b>Messaging:</b> cuando emisor y receptor no están disponibles al mismo tiempo, hay que garantizar la entrega o nivelar picos de carga (colas de pedidos).</li>'
         '<li><b>Broker:</b> cuando hay que integrar muchos sistemas heterogéneos con formatos distintos.</li>'
         '<li><b>Process coordinator:</b> cuando un proceso de negocio tiene varios pasos sobre distintos servicios y hay que orquestarlos y manejar los errores.</li></ul>'
         '<p>Los cuatro son variantes de EDA (ver la pregunta de EDA).</p>'),
        (T3, 'Elija tres patrones arquitectónicos asociados a la vista de ejecución (runtime); para cada uno explique su propósito y dé un caso donde se justifique.', PREG,
         '<ul><li><b>Cliente-servidor N-tier:</b> separar presentación, lógica y datos en niveles que se comunican sincrónicamente. Caso: una app de turnos con clientes web y mobile que usan el mismo servidor de aplicaciones.</li>'
         '<li><b>Publish and subscribe:</b> avisar eventos a muchos interesados sin acoplarlos. Caso: notificaciones push a todos los vecinos de una zona cuando se resuelve un reclamo (App Reclamos).</li>'
         '<li><b>Messaging:</b> comunicar en diferido con entrega garantizada. Caso: pedidos de una tienda que se encolan y los procesa el depósito aunque esté caído un rato.</li></ul>'
         '<p>Layered es de la vista de módulos (cómo se organiza el código); N-tier es su contraparte de ejecución.</p>'),
        (T3, 'Elija tres patrones arquitectónicos que promuevan la modificabilidad; para cada uno mencione su propósito y cuándo se utiliza.', PREG,
         '<ul><li><b>Layered:</b> los cambios quedan acotados a una capa porque las demás solo ven su interfaz. Cuando se espera cambiar tecnología de presentación o de datos.</li>'
         '<li><b>Broker:</b> los sistemas no se conocen entre sí; agregar o reemplazar uno no afecta a los demás. Cuando se integran muchos sistemas que cambian.</li>'
         '<li><b>Messaging (o publish and subscribe):</b> emisores y receptores desacoplados; se agregan consumidores sin tocar al productor. Cuando se suman funciones nuevas que reaccionan a los mismos eventos.</li></ul>'
         '<p>También: MVC (cambiar vistas sin tocar el modelo) y hexagonal (cambiar adaptadores sin tocar el núcleo).</p>'),
        (T3, '¿Qué es una arquitectura distribuida? Explique sus características (ventajas y desventajas) y sus diferencias con las arquitecturas monolíticas.', f'{PA} · {PB} · {K6}',
         '<p>Un conjunto de programas que usan recursos de cómputo repartidos en <b>varios nodos conectados por una red</b> para un objetivo común; el usuario lo ve como un solo sistema. Casi todos los sistemas grandes de hoy lo son.</p>'
         '<p><b>Ventajas:</b> compartir recursos de hardware y software; apertura (estándares y protocolos que permiten combinar proveedores); concurrencia; tolerancia a fallas por redundancia; escalabilidad en tamaño (vertical u horizontal), distribución y manejabilidad. '
         '<b>Desventajas:</b> más complejos de entender y probar; más difíciles de administrar (las fallas se propagan); más difíciles de asegurar; impredecibles (dependen de la carga y la red). Y las <b>falacias</b>: suponer que la red es confiable y segura, la latencia cero, el ancho de banda infinito, la topología fija, un único administrador, transporte gratis y red homogénea.</p>'
         '<table><tr><th></th><th>Distribuida</th><th>Monolítica</th></tr><tr><td>Estructura</td><td>Componentes independientes en distintos nodos, comunicados por red</td><td>Una sola aplicación o proceso</td></tr>'
         '<tr><td>Escalabilidad</td><td>Horizontal: más nodos o instancias</td><td>Sobre todo vertical: un nodo más potente</td></tr><tr><td>Acoplamiento</td><td>Componentes desacoplados que evolucionan solos</td><td>Componentes acoplados en un bloque</td></tr>'
         '<tr><td>Fallas</td><td>Redundancia y recuperación</td><td>Una falla puede afectar a todo</td></tr><tr><td>Despliegue</td><td>Independiente por componente</td><td>Todo junto</td></tr></table>'),
        (T3, 'Dados los requerimientos no funcionales de seguridad y mantenibilidad (o de seguridad y disponibilidad), explique qué modelo/s arquitectónico/s recomendaría. Defina cada RNF, describa un ejemplo de aplicación y la solución que propondría. (Variante 2025: mencione además otros tres RNF que afecten la elección del modelo.)', f'{K7A} · {P25A}', P.R_SEGURIDAD),
        (T3, 'Explique el patrón arquitectónico Peer to Peer (P2P): características, ventajas y desventajas. Utilice un ejemplo.', f'{K7B} · {K6}', P.R_P2P),
        (T3, 'Explique qué es la arquitectura hexagonal (puertos y adaptadores). Indique sus beneficios y en qué casos es una solución apropiada.', K7B, P.R_HEX),
        (T3, 'Realice un cuadro comparativo con las similitudes y diferencias entre la arquitectura en capas (layered) y la hexagonal, con al menos cinco aspectos. Variante: características, ventajas y desventajas de cada una y en qué casos se recomienda.', f'{K5A} · {P25B} · {P25C}',
         P.R_LAY_HEX + R_LAYERED),
        (T3, 'Mencione al menos tres estilos arquitectónicos que hacen especial énfasis en el bajo acoplamiento, descríbalos brevemente e indique situaciones en las que se recomienda cada uno.', K5B, P.R_BAJO_ACOP),
        (T3, 'La falta de integración entre los sistemas de una organización provoca datos duplicados y desactualizados, inconsistencias y procesos redundantes. En su rol de arquitecto, ¿qué decisiones tomaría al diseñar la arquitectura para facilitar la integración entre sistemas?', P25C, R_INTEGRACION),
        (T4, 'Explique las características de las arquitecturas monolíticas y distíngalas de las arquitecturas de microservicios (o haga un cuadro comparativo con al menos cinco aspectos).', f'{F23} · {F23B} · {K1_23} · {K6} · {K5B}', P.R_MONO),
        (T4, 'Explique el patrón arquitectónico API Gateway. Describa el problema que resuelve en una arquitectura de microservicios, la solución que propone, sus beneficios y desventajas, y mencione una variante.', P25B, P.R_API_GW),
        (T4, 'Microservicios: ¿qué requerimientos no funcionales cubre (favorece) esta arquitectura?', K3, R_MICRO_RNF),
        (T4, '¿Qué son los microservicios y qué los caracteriza? ¿Cuándo conviene usarlos y cuándo no?', PRACTICAR,
         '<p>Una aplicación hecha con <b>servicios chicos y autónomos</b>, cada uno enfocado en una capacidad de negocio, que se comunican por la red (APIs REST o mensajes) y se despliegan solos. «Micro» habla de que cada uno hace una sola cosa, no de una cantidad de líneas.</p>'
         '<p><b>Características:</b> composición vía servicios desplegados en forma independiente; organización alrededor de capacidades de negocio (productos, no proyectos); extremos inteligentes y tuberías tontas; gobierno descentralizado; gestión de datos descentralizada (una base por servicio, persistencia políglota); automatización de la infraestructura (pruebas y despliegue continuo); diseño para la falla.</p>'
         '<p><b>Conviene</b> cuando el sistema es grande y evoluciona con cambios chicos y frecuentes, partes que escalan distinto, equipos que trabajan en paralelo y un dominio conocido. '
         '<b>No conviene</b> con equipos chicos o poco maduros, en un producto nuevo con un dominio que todavía cambia mucho (rediseñar los límites cuesta caro) o si se termina compartiendo la base de datos (anti-patrón). En esos casos, mejor un monolito modular.</p>'),
        (T4, 'Explique los patrones para microservicios que usa la cátedra y para qué sirve cada uno.', PRACTICAR,
         '<p>Están en tres capas (Chris Richardson):</p><table><tr><th>Capa</th><th>Patrón</th><th>Para qué</th></tr>'
         '<tr><td rowspan="2">Aplicación</td><td>Descomposición por subdominio (o por capacidad de negocio)</td><td>Identificar los servicios: un servicio por subdominio de DDD.</td></tr>'
         '<tr><td>Base de datos por servicio</td><td>Cada servicio con sus datos privados, accesibles solo por su API. Bajo acoplamiento y la base más conveniente para cada uno; a cambio, transacciones distribuidas.</td></tr>'
         '<tr><td rowspan="2">Infraestructura de aplicación</td><td>API Gateway</td><td>Un único punto de entrada: rutea a los servicios, oculta su ubicación, puede componer respuestas, autenticar y transformar protocolos.</td></tr>'
         '<tr><td>Backends for Frontends</td><td>Un gateway por tipo de cliente (web, mobile, público), cada uno a su medida.</td></tr>'
         '<tr><td rowspan="2">Infraestructura</td><td>Single Service per Host</td><td>Cada servicio en su propia máquina virtual o contenedor: aislado y escalable solo.</td></tr>'
         '<tr><td>Multiple Services per Host</td><td>Varios servicios en el mismo host: mejor uso de recursos y despliegue más simple, menos aislamiento.</td></tr></table>'),
        (T4, 'Explique cómo se descompone un dominio complejo en subdominios (DDD) para definir los microservicios.', PRACTICAR,
         '<p>Con <b>Domain-Driven Design</b>: se identifica el dominio principal y se lo divide en <b>subdominios</b>, cada uno con su <b>contexto acotado</b> (bounded context): un límite dentro del cual un modelo y un lenguaje ubicuo tienen un significado preciso.</p>'
         '<ul><li><b>Núcleo (core):</b> lo que le da valor y diferencia al negocio; se desarrolla con el mejor equipo.</li>'
         '<li><b>Soporte:</b> necesario y propio del negocio, pero no lo distingue.</li>'
         '<li><b>Genérico:</b> lo tiene cualquier sistema (autenticación, notificaciones, pagos); conviene comprarlo o tercerizarlo.</li></ul>'
         '<p>Cada subdominio se mapea a un servicio. Después se validan: una sola responsabilidad por servicio; si dos servicios se hablan demasiado, quizás son uno; tamaño manejable para un equipo; ninguna funcionalidad obliga a desplegar varios servicios juntos; débil acoplamiento; empezar con servicios más generales.</p>'),
        (T5, 'Explique los tipos de incompatibilidad entre componentes (de operación, de parámetros y operación incompleta) y presente un ejemplo propio de cada uno.', VIEJO, R_INCOMPAT),
        (T5, 'Explique cómo funcionan los tipos de composición de componentes (secuencial, jerárquica y aditiva) y dé ejemplos de cuándo se usa cada uno.', VIEJO, R_COMPOSICION),
    ]
    temas = [T1, T2, T3, T4, T5]
    css = A.CSS + P1.CSS_EXTRA + P.CSS_EXTRA + """
    .pr { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 8pt 12pt; margin: 9pt 0; break-inside: auto; }
    .pr .en { font-weight: 700; color: #1e3a5f; break-after: avoid; }
    .pr .fte { font-size: 7.6pt; color: #64748b; margin: 1pt 0 4pt; }
    .pr table { width: 100%; } .pr td, .pr th { text-align: left; font-size: 8.6pt; vertical-align: top; }
    .pr p, .pr li { font-size: 9.2pt; }
    """
    indice = ''.join(f'<div>{i} · {t} <span style="color:#64748b">({sum(1 for q in Q if q[0] == t)})</span></div>' for i, t in enumerate(temas, 1))
    h = f"""<div class="cab"><small>Diseño de Sistemas de Información · 2º parcial</small><h1>Preguntas del teórico, resueltas</h1>
    <p>Las preguntas de desarrollo de los parciales y del preguntero de la cátedra sobre diseño de arquitecturas, sin repetir y con una respuesta corta y completa</p></div>
    <div class="enun"><b class="t">Cómo usarlo</b>
    <p>Hasta 2023 el teórico eran cuatro preguntas de desarrollo y había que contestar tres, incluida la obligatoria (casi siempre, el proceso de Gorton); en 2024 y 2025 fueron tres preguntas por tema (15, 15 y 10 puntos). En 2026 el teórico del 1º parcial pasó a ser de opción múltiple: si pasa lo mismo en el 2º, el quiz de la materia tiene ese formato. Para las dos formas sirve entender esto.</p>
    <p>Debajo de cada pregunta dice en qué parcial salió (3K1, 3K3… son las comisiones). Las que dicen «no salió» son la teoría del práctico de microservicios. Las del programa anterior valían 20 puntos; los temas siguen en el programa, así que también sirven.</p></div>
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
def fig_micro_generico():
    E = [dict(id='web', tipo='sub', x=6, y=20, w=130, h=44, titulo='WebUI'), dict(id='mob', tipo='sub', x=6, y=100, w=130, h=44, titulo='MobileUI'),
         dict(id='gw1', tipo='gw', x=168, y=27, w=150, titulo='WebAPIGateway'), dict(id='gw2', tipo='gw', x=168, y=107, w=150, titulo='MobileAPIGateway'),
         dict(id='a', tipo='ms', x=360, y=6, w=230, h=44, titulo='ServicioA', bd='BD A'), dict(id='b', tipo='ms', x=360, y=62, w=230, h=44, titulo='ServicioB', bd='BD B'),
         dict(id='c', tipo='ms', x=360, y=118, w=230, h=44, titulo='ServicioC', bd='BD C'),
         dict(id='ext', tipo='grupo', x=6, y=190, w=130, titulo='Externos', items=[('ServidorCorreo', 'ext')]),
         dict(id='gw3', tipo='gw', x=168, y=205, w=150, titulo='PublicAPIGateway'),
         dict(id='i', tipo='ms', x=360, y=196, w=172, h=44, titulo='ServicioNotificacion')]
    C = [('web', 'gw1', 'nav'), ('mob', 'gw2', 'nav'), ('gw1', 'a', 'nav'), ('gw1', 'b', 'nav'), ('gw2', 'b', 'nav'), ('gw2', 'c', 'nav'), ('ext', 'gw3', 'nav'), ('gw3', 'i', 'nav')]
    return componentes(E, 600, 250, C)


def guia():
    css = A.CSS + P1.CSS_EXTRA + P.CSS_EXTRA + '.paso b.t { color: #0f766e; } li { margin: 2pt 0; }'
    h = """<div class="cab"><small>Diseño de Sistemas de Información · 2º parcial</small><h1>Guía del práctico</h1>
    <p>Qué toman y cómo se arman las vistas arquitectónicas de un caso, con monolito y con microservicios, como en los casos resueltos de la cátedra</p></div>
    <div class="enun"><b class="t">Qué toman (60 puntos)</b>
    <p>Un caso con glosario, descripción del dominio, objetivo y alcances, reglas de negocio, <b>lista de casos de uso</b> (con actores principales y secundarios) y <b>tabla de requerimientos no funcionales</b> con la columna SPA (significativo para la arquitectura), y las tres vistas arquitectónicas: funcionalidad (≈17 puntos), diseño (≈28) y despliegue (≈15).</p>
    <p class="tip"><b>Monolito o microservicios: puede tomar cualquiera de los dos.</b> En 2023 y 2024 se resolvió con monolito (capas; en 2024, con un broker para los dispositivos); el tipo parcial de 2025 y el final de 2026 pidieron microservicios. Practicá los dos: el caso App Reclamos está resuelto de las dos formas.</p>
    <p><b>Si piden microservicios</b> (la consigna del tipo parcial 2025):</p>
    <ol><li><b>Identificar los subdominios</b> en los que se descompone el dominio del problema.</li>
    <li>Construir las vistas arquitectónicas: <b>a) de funcionalidad</b>, justificando por qué se incluye cada CU; <b>b) de diseño</b> global y detallado con microservicios; <b>c) de despliegue</b> (nodos y componentes).</li>
    <li>Mencionar los <b>patrones arquitectónicos para microservicios</b> aplicados.</li></ol>
    <p><b>Si piden monolito</b> (o no dicen el estilo y lo eligen los RNF): las mismas tres vistas, pero en vez de subdominios van los <b>patrones arquitectónicos</b> que forman el framework (capas, N-Tier, publish and subscribe, broker) y por qué los piden los RNF.</p>
    <p class="tip">«La interpretación de la consigna es parte de lo que se evalúa.» Leé qué estilo piden: si dice microservicios, no entregues capas; si dice monolito, no lo partas en microservicios.</p></div>
    <h2>Paso 0 · Leer el enunciado con un objetivo</h2>
    <ul><li><b>Tabla de RNF:</b> quedate con los que tienen <b>SPA = Sí</b>. Cada uno tiene que terminar resuelto en las tres vistas. Los de SPA = No (logo, colores) no cambian la arquitectura.</li>
    <li><b>Glosario y RNF</b> → los <b>sistemas externos</b> (Google, Mercado Pago, servidor de correo o SMS, reCAPTCHA, Google Maps…). Cada uno será un actor secundario, un componente de interfaz (o servicio de integración) y un nodo.</li>
    <li><b>Infraestructura</b> («todo web», «en la nube de AWS», «app mobile Android e iOS», «base espejada») → los nodos del despliegue.</li>
    <li><b>Lista de casos de uso</b> → de dónde elegís los de la vista de funcionalidad.</li></ul>
    <h2>Paso 1 · Subdominios (con microservicios)</h2>
    <p>Partí el dominio con la mirada de DDD y armá una tabla <i>tipo · subdominio · qué incluye · microservicio</i>:</p>
    <ul><li><b>Núcleo (core):</b> lo que le da valor al negocio (turnos y agendas en un consultorio, intercambios en la app de figuritas, eventos en App Reclamos).</li>
    <li><b>Soporte:</b> propio del negocio pero no lo distingue (profesionales, pacientes, organizaciones, informes).</li>
    <li><b>Genérico:</b> lo tiene cualquier sistema (usuarios y autenticación, notificaciones por correo o SMS, pagos).</li></ul>
    <p>Cada subdominio es un microservicio (patrón <b>descomposición por subdominio</b>). Los sistemas externos no son subdominios: van como servicios de integración.</p>
    <h2>Paso 2 · Vista de funcionalidad</h2>
    <p>Un diagrama de casos de uso con <b>solo los arquitectónicamente significativos</b> y una tabla <i>caso de uso · justificación</i>. Checklist para elegir:</p>
    <ol><li><b>Un ABMC representativo</b>, el más complejo: «resuelve el acceso a la base de datos, el diseño de interfaz y los algoritmos; define la arquitectura del resto de los ABMC». Se ponen sus cuatro casos de uso (registrar, modificar, consultar, eliminar).</li>
    <li><b>La transacción más compleja o central</b> del negocio (solicitar turno, generar intercambio, registrar evento): «transacción compleja representativa…».</li>
    <li><b>Un reporte o estadística</b> representativo: «performance de acceso a datos, tiempos de respuesta, formas de visualización».</li>
    <li><b>Los que tienen actores secundarios</b> (sistemas externos): cada uno resuelve un RNF de interfaz.</li>
    <li><b>Iniciar sesión</b>: «manejo de sesión, permisos y seguridad» (reCAPTCHA, OAuth, SSL, sesión centralizada).</li>
    <li><b>Procesos automáticos o masivos</b> (generar agendas, recordatorios diarios, notificaciones masivas).</li></ol>
    <p>Cada justificación dice <b>qué aspecto arquitectónico resuelve</b> y <b>qué RNF nombra por número</b>. Al final, control: <b>cada RNF SPA está cubierto por algún caso de uso</b>. Con la cátedra alcanzan unos 8 a 10 casos de uso (contando el ABMC como cuatro).</p>
    <p>En el diagrama: actores principales a la izquierda, sistemas externos como actores secundarios, generalización de los actores a <i>Usuario</i> para iniciar y cerrar sesión, y «extend» o «include» solo si el enunciado los muestra.</p>
    <h2>Paso 3a · Vista de diseño con monolito</h2>
    <ul><li><b>Estilos:</b> <b>Layered</b> (organiza en capas; cada una usa solo a la de abajo por interfaces) + <b>N-Tier cliente-servidor</b> (la vista de ejecución: clientes livianos y servidores). Si hay notificaciones push a muchos, <b>publish and subscribe</b>. Para cada estilo: aplicación (dónde se usa) y motivación (por qué).</li>
    <li><b>Capas:</b> presentación (un subsistema por aplicación: web de administración, app mobile, sitio…), lógica de negocio (subsistemas por área del dominio), persistencia y datos.</li>
    <li><b>Componentes:</b> <i>PresWebX</i> / <i>PresMobileX</i> en presentación; las entidades en la lógica; un componente de <b>interfaz por sistema externo</b> (InterfazGoogleMaps, InterfazMercadoPago, LibreríaX); <i>Persistencia</i> con <i>IMaterializar</i> e <i>IDesmaterializar</i>.</li>
    <li><b>Interfaces:</b> cada subsistema ofrece una (círculo) y los de arriba dependen de ella (flecha punteada).</li></ul>
    <h2>Paso 3b · Vista de diseño con microservicios</h2>
    <p><b>Diseño global</b>, de izquierda a derecha como en App Reclamos:</p>
    <ol><li><b>Interfaces de usuario</b>: un subsistema por tipo de cliente (WebUI, MobileUI…).</li>
    <li><b>API Gateways</b>: uno por tipo de cliente (<b>Backends for Frontends</b>) y un <b>PublicAPIGateway</b> para los sistemas externos.</li>
    <li><b>Microservicios</b>: uno por subdominio, <b>cada uno con su base de datos</b> (cilindro al lado).</li>
    <li><b>Servicios de integración</b>: uno por sistema externo (ServicioNotificacionMail, ServicioIntegracionFacebook…), sin base de datos.</li>
    <li><b>Externos</b>: un recuadro con los sistemas externos, que entran por el gateway público.</li></ol>"""
    h += f"<div class='svg' style='width:80%;margin:5pt auto'>{fig_micro_generico()}</div>"
    h += """<p><b>Diseño detallado:</b> adentro de cada microservicio sus componentes (entidades y su persistencia) y la interfaz REST que expone; adentro de cada UI sus componentes de presentación; los gateways con sus interfaces.</p>
    <h2>Paso 4 · Vista de despliegue</h2>
    <ul><li><b>Nodos cliente</b> («device»): navegador en PC; smartphones separados por sistema operativo si un RNF lo pide (Android, iOS), con las apps y sus componentes de presentación; dispositivos como un lector QR o GPS.</li>
    <li><b>Servidores</b> («server»): servidor web y de aplicaciones (en la nube si lo dice el enunciado), servidor de base de datos. Con microservicios: <b>Multiple Services per Host</b> (todos en un host en la nube) o <b>Single Service per Host</b> (cada uno en su máquina virtual o contenedor).</li>
    <li><b>RNF de infraestructura:</b> base espejada → dos nodos de base de datos con «réplica»; certificado SSL → artefacto en el servidor web; escalado → servidor virtual que crece.</li>
    <li><b>Externos:</b> un nodo por sistema externo con su servicio (Servidor de correo, Servidor de Google…), conectado al nodo donde está su componente de interfaz.</li>
    <li>Conexiones con el protocolo: HTTPS, REST, TCP/IP, SMTP, USB.</li></ul>
    <h2>Paso 5 · Controles antes de entregar</h2>
    <ol><li>Cada RNF SPA aparece en la justificación de un caso de uso, en un componente y en un nodo.</li>
    <li>Cada actor secundario tiene su componente de interfaz (o servicio de integración) y su nodo externo.</li>
    <li>Cada componente del diseño está desplegado en algún nodo (y con el mismo nombre).</li>
    <li>Con microservicios: cada subdominio es un servicio con su base; nadie comparte base; los clientes entran por un gateway.</li>
    <li>Los casos de uso elegidos se pueden ejecutar con los componentes que dibujaste.</li></ol>
    <h2>Monolito o microservicios: qué cambia en el práctico</h2>"""
    h += P.tabla(['', 'Monolito', 'Microservicios'], [
        ('Antes de las vistas', 'Patrones que forman el framework (Layered, N-Tier, Publish and Subscribe)', 'Subdominios (núcleo, soporte, genérico)'),
        ('Funcionalidad', 'La misma', 'La misma'),
        ('Diseño', 'Capas con subsistemas, componentes e interfaces', 'Global (UI → gateways → servicios con su base) y detallado (adentro de cada servicio)'),
        ('Sistemas externos', 'Componentes de interfaz en un subsistema', 'Servicios de integración detrás del PublicAPIGateway'),
        ('Despliegue', 'Servidor web, de aplicaciones y de base de datos', 'Host(s) con los servicios: Multiple o Single Service per Host'),
        ('Al final', '—', 'Patrones de microservicios aplicados (descomposición, base por servicio, API Gateway / BFF, despliegue)')], 'just')
    h += """<p class="tip">Para practicar: el caso App Reclamos de la cátedra (el mismo enunciado resuelto con microservicios y con monolito) en Práctico, y en Parciales el de 2023 (App de figuritas, monolito) y el tipo parcial de 2025 (Consultorio de Salud Mental, microservicios), los dos resueltos.</p>"""
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true')
    a = ap.parse_args()
    q = armar_quiz()
    with open(os.path.join(RAIZ, 'quiz', 'dsi-2do-parcial.json'), 'w', encoding='utf-8') as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
    print('quiz/dsi-2do-parcial.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if not a.pdf:
        return
    pie = 'Diseño de Sistemas de Información · 2º parcial'
    doc, n = preguntero()
    print('preguntero', html_a_pdf(doc, os.path.join(MAT, 'teorico', 'preguntas-del-teorico-resueltas.pdf'), pie + ' · Preguntas del teórico', 'DSI · 2º parcial · Preguntas del teórico, resueltas'), 'págs.,', n, 'preguntas')
    print('guía', html_a_pdf(guia(), os.path.join(MAT, 'practico', 'guia-del-practico.pdf'), pie + ' · Guía del práctico', 'DSI · 2º parcial · Guía del práctico'), 'págs.')
    css = A.CSS + P1.CSS_EXTRA + P.CSS_EXTRA
    for nombre, f, tit in (('2p-2023-app-figuritas-resuelto', P.doc_2023, 'DSI · 2º parcial 16/09/2023 (App de figuritas), resuelto'),
                           ('2p-2024-control-de-acceso-resuelto', P.doc_2024, 'DSI · 2º parcial 2024 (Sistema de control de acceso), resuelto'),
                           ('2p-2025-tipo-parcial-consultorio-resuelto', P.doc_2025, 'DSI · Tipo parcial 2025 (Consultorio de Salud Mental), resuelto')):
        doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{f()}</body></html>'
        print(nombre, html_a_pdf(doc, os.path.join(MAT, 'parciales', nombre + '.pdf'), pie + ' · ' + tit.split('· ', 1)[1], tit), 'págs.')


if __name__ == '__main__':
    main()
