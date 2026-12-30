#!/usr/bin/env python3
"""Seminario Integrador (SIN): el quiz de la Teoría y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/sin-teoria.json   Las unidades 1 a 4 (proyectos y Scrum, prueba del software, peritaje informático y desarrollo del
                         proyecto) y la guía de documentación del proyecto.
- material/seminario-integrador/teoria/banco-de-preguntas.pdf (con --pdf): el banco con el formato de los otros.

De dónde sale: el cuestionario de Peritaje informático del aula virtual (2025, las 10 preguntas transcriptas, sin la nota
ni los puntajes; la impresión del campus no se publica) y preguntas armadas con las filminas de la cátedra, la guía de
documentación y lo que la cátedra corrigió en los documentos del proyecto (las marcadas «Práctica»). Las de emparejar y
ordenar del campus pasan a una pregunta por renglón o a elegir el orden; las de completar, a elegir. Se corrigieron las
erratas del cuestionario («caracterícticas», «consición», «Recopliar», «Perito de Oficial»).

Desde la raíz:
  python3 herramientas/quiz/sin_quiz.py           (el quiz)
  python3 herramientas/quiz/sin_quiz.py --pdf     (además, el banco en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'seminario-integrador')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, varias, vf, PRAC  # noqa: E402

CUE = 'Cuestionario Peritaje informático · aula virtual 2025'

# ───────────────────────── Unidad 1: los proyectos ─────────────────────────
PROYECTOS = [
    una('Según el PMI, ¿qué es un proyecto?', [
        '*Un esfuerzo temporal llevado a cabo para crear un producto, servicio o resultado único.',
        'Un trabajo continuo y repetitivo que mantiene funcionando la organización.',
        'La aplicación de conocimientos, herramientas y técnicas para cumplir requisitos.',
        'Un conjunto de procesos que se repiten igual en cada período.'],
        'Es temporal (tiene inicio y fin definidos) y su resultado es único. La tercera opción es la definición de <b>dirección</b> de proyectos.', PRAC),
    varias('¿Cuáles son características de un proyecto?', [
        '*Es temporario.', '*Tiene recursos limitados.', '*Surge a partir de una necesidad o problema.', '*Tiene desarrollo progresivo.',
        'Su resultado se repite igual cada vez que se ejecuta.', 'No necesita objetivos definidos.'],
        'Además: está relacionado con un cambio, tiene uno o más objetivos, está conformado por personas y da un producto, servicio o resultado único.', PRAC),
    una('¿Cuáles son las tres restricciones que hay que mantener en equilibrio en un proyecto (la triple restricción)?', [
        '*Alcance, tiempo y costo.', 'Calidad, riesgo y costo.', 'Alcance, calidad y personas.', 'Tiempo, riesgo y comunicación.'],
        'El objetivo es cumplir el requerimiento en el tiempo indicado y dentro del presupuesto: alcance, tiempo y costo, o por lo menos mantenerlos en equilibrio.', PRAC),
    una('¿Qué es el PMBoK?', [
        '*La guía del PMI con el estándar (normas, procesos y prácticas) para la dirección de proyectos, reconocida como buenas prácticas.',
        'Una metodología ágil basada en sprints.', 'Una norma ISO de calidad del software.', 'Una herramienta de software para gestionar tareas.'],
        'El PMI (fundado en 1969 en EE. UU.) establece los estándares de la gestión de proyectos y administra las certificaciones; el PMBoK es su guía.', PRAC),
    una('¿Cuáles son los cinco grupos de procesos de la dirección de proyectos?', [
        '*Inicio, planificación, ejecución, monitoreo y control, y cierre.',
        'Análisis, diseño, implementación, prueba y despliegue.',
        'Relevamiento, propuesta, desarrollo, entrega y mantenimiento.',
        'Integración, alcance, cronograma, costos y calidad.'],
        'Son 47 procesos en esos 5 grupos, que interactúan de forma iterativa (elaboración progresiva). La última opción son algunas de las áreas de conocimiento.', PRAC),
    una('¿Qué es un interesado (stakeholder)?', [
        '*Un individuo, grupo u organización que puede afectar, verse afectado o percibirse afectado por una decisión, actividad o resultado del proyecto.',
        'Solamente el cliente que paga el proyecto.', 'Solamente los miembros del equipo de desarrollo.', 'El director del proyecto.'],
        'Pueden ser internos o externos, directos o indirectos, públicos o privados, individuales o colectivos.', PRAC),
    una('¿Qué ciclo de vida es totalmente orientado al plan: el producto y los entregables se definen al comienzo, y el alcance, el tiempo y el costo se determinan antes?', [
        '*Predictivo.', 'Iterativo e incremental.', 'Adaptativo (ágil).', 'Evolutivo.'],
        'En el predictivo los cambios de alcance se gestionan con cuidado. El iterativo e incremental tiene iteraciones con tiempo y costo variables; el adaptativo, iteraciones rápidas con tiempo y costo fijos.', PRAC),
    una('¿Qué ciclo de vida trabaja con iteraciones rápidas de tiempo y costo fijos, y define el alcance detallado de cada iteración al comienzo de ella?', [
        '*Adaptativo (métodos ágiles).', 'Predictivo.', 'Iterativo e incremental con iteraciones de tiempo variable.', 'Secuencial en cascada.'],
        'Los adaptativos también son iterativos e incrementales: el producto se desarrolla en muchas iteraciones cortas.', PRAC),
    una('¿En qué orden pasa un equipo por sus etapas de desarrollo?', [
        '*Formación, tormenta, establecimiento de normas y ejecución.', 'Tormenta, formación, ejecución y establecimiento de normas.',
        'Formación, establecimiento de normas, tormenta y ejecución.', 'Ejecución, formación, tormenta y cierre.'],
        'En la formación el PM comunica objetivo y alcance; en la tormenta hay hostilidad y frustración; en las normas se resuelven conflictos y se comparte más; en la ejecución el PM delega y apoya.', PRAC),
    una('¿Qué pasa en la etapa de «tormenta» de un equipo?', [
        '*Aparecen hostilidad y frustración; el PM brinda dirección y define con más precisión las responsabilidades de cada uno.',
        'El desempeño llega a su nivel más alto y el PM delega responsabilidad y autoridad.',
        'El PM comunica por primera vez el objetivo y el alcance del proyecto.',
        'Se resuelven los conflictos y se establecen las normas de trabajo.'],
        'La segunda es la ejecución; la tercera, la formación; la cuarta, el establecimiento de normas.', PRAC),
    varias('¿Cuáles son barreras para que un equipo sea efectivo?', [
        '*Visión y objetivos poco claros.', '*Comunicación deficiente.', '*Rotación de los miembros del equipo.', '*Falta de compromiso.',
        'Alto nivel de confianza.', 'Orientación a los resultados.'],
        'También: roles poco claros, falta de estructura del proyecto, liderazgo pobre y conducta disfuncional. Las dos últimas son características de los equipos efectivos.', PRAC),
    varias('¿Cuáles son causas frecuentes de fracaso de los proyectos?', [
        '*Gestión deficiente del proyecto.', '*Escaso apoyo de la dirección de la organización.', '*Falta de experiencia del equipo.', '*Desconocimiento de la tecnología.',
        'Trabajar con historias de usuario.', 'Tener a los interesados identificados.'],
        'También: poca participación de los recursos humanos, la cultura organizacional, poca experiencia de los usuarios finales y la pérdida de poder en algunos puestos.', PRAC),
    una('Según el Manifiesto ágil, ¿cuál es la medida principal de progreso?', [
        '*El software funcionando.', 'La documentación completa.', 'El cumplimiento del plan inicial.', 'Las horas trabajadas por el equipo.'],
        'Es uno de los 12 principios. Otros: satisfacer al cliente, dar la bienvenida a los cambios, entregas frecuentes, simplicidad y equipos autogestionados.', PRAC),
    una('¿Cuáles son los roles de Scrum?', [
        '*Product Owner, Scrum Master y el equipo (Team).', 'Director de proyecto, analista y tester.',
        'Cliente, líder técnico y programador.', 'Sponsor, Product Owner y usuario final.'],
        'El Product Owner representa al cliente y prioriza el backlog; el Scrum Master facilita y saca impedimentos; el equipo construye el incremento.', PRAC),
    varias('¿Cuáles son artefactos de Scrum?', [
        '*Product Backlog.', '*Sprint Backlog.', '*Burndown chart.', 'Daily meeting.', 'Sprint Review.', 'Tablero con límite de trabajo en proceso (WIP).'],
        'Daily, Sprint Planning, Review y Retrospective son ceremonias (reuniones); el límite WIP es de Kanban.', PRAC),
    una('En el proceso de Scrum de la filmina, ¿cuánto dura un sprint y cada cuánto es la reunión diaria?', [
        '*El sprint, de 2 a 4 semanas; la daily, cada 24 horas (15 minutos).', 'El sprint, 24 horas; la daily, una vez por semana.',
        'El sprint, 6 meses; la daily, al final de cada sprint.', 'El sprint, un día; la daily, cada hora.'],
        'Al final de cada sprint hay un incremento del producto, la Sprint Review y la Retrospective. En el proyecto usamos sprints de 2 semanas.', PRAC),
    una('¿Qué caracteriza a Kanban (Lean-Kanban en IT)?', [
        '*No tiene iteraciones de duración fija: se trabaja sobre un flujo, que se ve en un tablero con tarjetas, y se limita el trabajo en proceso (WIP).',
        'Trabaja con sprints fijos de 30 días y daily meetings.', 'Propone programar de a pares y escribir las pruebas antes de codificar.',
        'Propone 5 fases: viabilidad, negocio, modelado funcional, diseño y construcción, e implementación.'],
        'También mide el lead time (lo que tarda una parte en recorrer todo el proceso) para optimizarlo. La tercera es XP y la cuarta, DSDM.', PRAC),
    una('¿Qué metodología ágil propone programación de a pares, pruebas antes de codificar, refactorización e integración continua?', [
        '*XP (Extreme Programming).', 'Scrum.', 'Crystal.', 'ASD (Adaptive Software Development).'],
        'XP especifica con historias de usuario que se implementan como tareas (task cards), y sus fases son exploración, planificación, iteración y puesta en producción.', PRAC),
]

# ───────────────────────── Unidad 2: prueba del software ─────────────────────────
PRUEBA = [
    una('Según Glen Myers, ¿cuándo tiene éxito una prueba?', [
        '*Cuando descubre un error no detectado hasta entonces.', 'Cuando no encuentra ningún error.',
        'Cuando ejecuta todas las líneas del programa.', 'Cuando el cliente la aprueba.'],
        'La prueba es una revisión final de especificaciones, diseño y código: su objetivo es encontrar errores.', PRAC),
    vf('Con suficientes pruebas exhaustivas se puede demostrar que el software está completamente libre de defectos.', False,
       'Es uno de los principios de las pruebas (Davis): las pruebas exhaustivas no son posibles y nunca se puede demostrar que el software no tiene defectos.', PRAC),
    una('¿Qué es la verificación?', [
        '*El conjunto de actividades que aseguran que el software implementa correctamente una función específica.',
        'El conjunto de actividades que aseguran que el software construido se ajusta a los requerimientos del cliente.',
        'El proceso que elimina el error encontrado en una prueba.', 'La prueba que hace el cliente en el lugar de desarrollo.'],
        'Verificación: ¿construimos bien el producto? Validación (la segunda): ¿construimos el producto correcto? La prueba es un elemento de V&V.', PRAC),
    una('¿En qué orden se aplica la estrategia de prueba?', [
        '*Unidad, integración, validación y sistema.', 'Sistema, validación, integración y unidad.',
        'Integración, unidad, sistema y validación.', 'Validación, unidad, sistema e integración.'],
        'Se empieza por el módulo y se va hacia la integración de todo el sistema; la depuración acompaña todos los pasos.', PRAC),
    una('Según la estrategia de la cátedra, ¿qué técnica se usa en la prueba de unidad?', [
        '*Caja blanca, con la estructura de control.', 'Caja negra.', 'Pruebas alfa y beta.', 'Pruebas de estrés.'],
        'La prueba de unidad usa caja blanca; las de integración, validación y sistema, caja negra.', PRAC),
    una('¿Quién hace la prueba alfa y en qué entorno?', [
        '*El cliente, en el lugar de desarrollo, en un entorno controlado, con el desarrollador observando y registrando los errores.',
        'Los usuarios finales, en sus lugares de trabajo, sin el desarrollador.',
        'El desarrollador solo, antes de integrar los módulos.', 'Un equipo externo, sobre el código fuente.'],
        'La beta (la segunda) es en un entorno no controlado: el cliente registra los problemas y el desarrollador no está.', PRAC),
    una('¿Qué garantiza la prueba de regresión?', [
        '*Que la aplicación siga funcionando como se espera después de un cambio, una actualización o una mejora.',
        'Que el sistema se recupere de una falla.', 'Que el software sea fácil de usar.', 'Que la aplicación soporte una carga extrema.'],
        'Se repiten casos ya ejecutados para ver que el cambio no rompió nada. Las otras son de recuperación, usabilidad y estrés.', PRAC),
    una('¿Qué es la prueba de humo?', [
        '*La prueba inicial que verifica la funcionalidad principal, para saber si el programa está listo para más pruebas.',
        'La prueba que se hace cargando grandes volúmenes de datos.', 'La prueba del sistema contra ataques internos y externos.',
        'La prueba que verifica que el software cumpla estándares antes de producción.'],
        'Es parte de la integración. Las otras son de volumen, seguridad y conformidad.', PRAC),
    varias('¿Cuáles son pruebas no funcionales?', [
        '*Rendimiento.', '*Estrés.', '*Usabilidad.', '*Seguridad.', 'Regresión.', 'Integración.'],
        'También carga, volumen, compatibilidad, instalación, recuperación, conformidad y localización. Regresión e integración son funcionales.', PRAC),
    una('¿En qué se centra la prueba de caja blanca?', [
        '*En la estructura de control o lógica interna del programa: que se ejecuten al menos una vez las sentencias, condiciones y bucles.',
        'En la interfaz (entradas y salidas), para ver que se cumplan los requisitos funcionales.',
        'En la facilidad de uso para el usuario.', 'En el comportamiento con muchos usuarios a la vez.'],
        'La segunda es caja negra. En caja blanca está la prueba del camino básico, con la complejidad ciclomática.', PRAC),
    una('En la prueba del camino básico, ¿para qué se calcula la complejidad ciclomática?', [
        '*Para saber el número de caminos independientes del programa y armar casos que los fuercen.',
        'Para estimar cuántas personas hacen falta para probar.', 'Para medir el tiempo de respuesta del sistema.', 'Para contar las líneas de código.'],
        'Se parte del grafo de flujo (nodos y aristas) o de la matriz de grafos.', PRAC),
    varias('¿Cuáles son técnicas de caja negra?', [
        '*Partición equivalente.', '*Análisis de valores límite.', '*Prueba basada en grafos.', '*Prueba de la tabla ortogonal.',
        'Prueba del camino básico.', 'Prueba de bucles.'],
        'También la prueba de comparación. El camino básico y los bucles son de caja blanca.', PRAC),
    una('¿Qué es la depuración?', [
        '*El proceso por el que se elimina el error detectado en una prueba efectiva.', 'Una prueba de caja negra.',
        'La revisión técnica formal antes de probar.', 'La prueba que hace el usuario final.'],
        'Parte de los resultados, busca las causas sospechadas, identifica la causa y corrige; después vienen las pruebas de regresión.', PRAC),
    una('¿Qué especifica un plan de pruebas?', [
        '*Las funciones a probar, cómo se van a ejecutar las pruebas, quiénes son los responsables y el cronograma.',
        'Solo la lista de errores encontrados.', 'El código fuente de cada módulo.', 'El contrato con el cliente.'],
        'Incluye el alcance, la estrategia (técnicas y tipos de prueba), la tolerancia de fallos, los recursos, los roles y el esfuerzo. Las etapas: plan, diseño de casos, ejecución y resultados.', PRAC),
    una('¿Para qué sirve un equipo independiente de prueba?', [
        '*Elimina el conflicto de intereses del desarrollador al probar su propio código; trabaja junto al desarrollador.',
        'Reemplaza al desarrollador en las pruebas de unidad.', 'Solo hace la prueba beta con los usuarios.', 'Solo arma el plan de pruebas.'],
        'El desarrollador hace las pruebas de unidad y de integración; el equipo independiente es parte del equipo del proyecto.', PRAC),
    varias('¿Qué características tiene una buena prueba?', [
        '*Tiene alta probabilidad de mostrar un error.', '*No es redundante.', '*Es la mejor de su clase.', '*No es ni muy simple ni muy compleja.',
        'Prueba todos los caminos posibles.', 'Siempre pasa.'],
        'Las pruebas exhaustivas no son posibles, y una prueba que nunca falla no encuentra errores.', PRAC),
]

# ───────────────────────── Unidad 3: peritaje informático ─────────────────────────
PERITAJE = [
    una('¿Cuáles son las características a considerar en un informe pericial?', [
        'Claridad, concisión, fundamentación, justificación y subjetividad.', 'Claridad, fundamentación, justificación y subjetividad.',
        '*Claridad, concisión, fundamentación, justificación y objetividad.', 'Claridad, concisión, justificación y objetividad.'],
        'Claridad (conclusiones entendibles), concisión, fundamentación (la opinión como profesional), justificación (en qué se basa: análisis, anexos) y objetividad (sin opiniones fuera de su competencia).', CUE),
    una('Tipos de perito: ¿qué identifica al <b>perito de oficio</b>?', [
        '*Tiene título de perito y lo nombra el juez.', 'No tiene título de perito, pero sí conocimiento o experiencia en prácticas especiales.',
        'Lo nombran instituciones oficiales.', 'Lo nombran empresas o personas físicas.'],
        'Lo nombra el juzgado (por sorteo, de la lista de colegiados); tiene que estar inscripto en Tribunales y aceptar el cargo.', CUE),
    una('Tipos de perito: ¿qué identifica al <b>consultor técnico</b>?', [
        'Tiene título de perito y lo nombra el juez.', '*No tiene título de perito, pero sí conocimiento o experiencia en prácticas especiales.',
        'Lo nombran instituciones oficiales.', 'Lo nombran empresas o personas físicas.'],
        'Perito de oficio: con título, lo nombra el juez. Oficial: instituciones oficiales. De parte: empresas o personas.', CUE),
    una('Tipos de perito: ¿qué identifica al <b>perito oficial</b>?', [
        'Tiene título de perito y lo nombra el juez.', 'No tiene título de perito, pero sí conocimiento o experiencia en prácticas especiales.',
        '*Lo nombran instituciones oficiales.', 'Lo nombran empresas o personas físicas.'],
        'Lo nombran organismos nacionales e internacionales y cuerpos de seguridad.', CUE),
    una('Tipos de perito: ¿qué identifica al <b>perito de parte</b>?', [
        'Tiene título de perito y lo nombra el juez.', 'No tiene título de perito, pero sí conocimiento o experiencia en prácticas especiales.',
        'Lo nombran instituciones oficiales.', '*Lo nombran empresas o personas físicas.'],
        'Lo contratan particulares, por ejemplo para dirimir un litigio extrajudicial o saber si conviene presentar una demanda.', CUE),
    una('El objetivo de un dictamen pericial es exponer ______ que emite el profesional o experto sobre la cuestión sometida a dictamen.', [
        '*la opinión y juicio de valor', 'los hechos sin interpretación', 'la sentencia', 'las pruebas documentales'],
        'El dictamen es un informe escrito, motivado y razonado, que emite un profesional versado en la materia.', CUE),
    varias('La seguridad informática es el conjunto de procedimientos, estrategias y herramientas que permiten garantizar ¿qué de la información de una entidad?', [
        '*La integridad.', '*La disponibilidad.', '*La confidencialidad.', 'La rentabilidad.', 'La velocidad.'],
        'Integridad: que los datos no sufran cambios no autorizados o accidentales; disponibilidad: continuidad operativa; confidencialidad: evitar la divulgación no autorizada.', CUE),
    vf('Algunos de los métodos y técnicas que puede utilizar un perito en un peritaje informático son: análisis de documentación, pruebas simples, snapshot y pruebas integradas.', True,
       'También muestreos estadísticos, revisión de programas (funciones, controles, bombas lógicas), análisis de variaciones de librerías y bases de datos, simulación en paralelo y logs.', CUE),
    una('En un peritaje informático, ¿de qué depende la selección de los métodos y técnicas que se van a usar?', [
        'Del objetivo del peritaje.', '*Del objetivo y el contexto del peritaje.', 'De las conclusiones del peritaje.',
        'Del contexto y las conclusiones.', 'Del contexto del peritaje.'],
        'Dependen del objetivo y del entorno: las conclusiones son el resultado, no lo que define el método.', CUE),
    una('La explotación del software, es decir su aprovechamiento económico, comprende los siguientes derechos:', [
        '*Comunicación pública, reproducción, distribución y transformación.', 'Seguridad y distribución.',
        'Comunicación pública y transformación.', 'Reproducción y distribución.'],
        'Son los derechos patrimoniales del autor. Los morales son otros: decidir si se divulga, exigir el reconocimiento como autor, la integridad de la obra, retirarla del comercio.', CUE),
    una('¿En qué orden se hacen generalmente las actividades de una pericia informática?', [
        '*Investigar el contexto y los involucrados, recopilar información, analizar la evidencia, elaborar el informe pericial, presentarlo y defender lo expresado en él.',
        'Recopilar información, investigar el contexto, elaborar el informe, analizar la evidencia, defenderlo y presentarlo.',
        'Analizar la evidencia, investigar el contexto, recopilar información, presentar el informe, elaborarlo y defenderlo.',
        'Investigar el contexto, analizar la evidencia, recopilar información, presentar el informe, defenderlo y elaborarlo.'],
        'Son las tres etapas de la pericia: investigación y recopilación; análisis de la evidencia y elaboración del informe; presentación y ratificación (defensa).', CUE),
    varias('¿Qué funciones puede desempeñar un perito informático?', [
        '*Defender ante un tribunal la validez de una prueba digital.', '*Realizar auditorías informáticas.', '*Extraer información de dispositivos electrónicos.',
        '*Investigar pruebas y extraer conclusiones en base a ellas.', '*Realizar análisis forense.', 'Alterar las evidencias digitales.'],
        'También asesorar a las víctimas. Nunca alterar la evidencia: la ética y la responsabilidad son bases de la actuación pericial.', CUE),
    una('El peritaje es ______, en cambio la auditoría es ______.', [
        '*una opinión subjetiva / una opinión objetiva', 'una opinión objetiva / una opinión subjetiva',
        'un consejo / una opinión subjetiva', 'una opinión objetiva / un consejo'],
        'Consultoría: consejo o asesoría (a priori). Auditoría: opinión objetiva, contrastada profesionalmente (a posteriori). Peritaje: opinión subjetiva, a su leal saber y entender (a posteriori), con un juicio de valor.', CUE),
    una('¿Qué es el peritaje informático?', [
        '*Un proceso de investigación que tiene como fin obtener una prueba informática para un asunto judicial o extrajudicial.',
        'La auditoría anual de los sistemas de una empresa.', 'El asesoramiento antes de comprar un sistema.', 'La certificación de un software.'],
        'Pericia es la experiencia práctica en algo; el peritaje informático busca una prueba informática.', PRAC),
    una('¿Cuáles son las bases de la actuación del perito?', [
        '*Conocimiento, experiencia, ética, objetividad y responsabilidad.', 'Rapidez, costo y alcance.',
        'Subjetividad, intuición y experiencia.', 'Claridad, concisión y fundamentación.'],
        'La última opción son características del dictamen, no bases de la actuación.', PRAC),
    una('De la consultoría, la auditoría y el peritaje, ¿cuál se hace a priori?', [
        '*La consultoría.', 'La auditoría.', 'El peritaje.', 'Las tres.'],
        'La consultoría aconseja antes, basada en la experiencia; la auditoría y el peritaje examinan después (a posteriori).', PRAC),
    una('«Exigir el reconocimiento de su condición de autor» es un derecho del autor del software de tipo…', [
        '*Moral.', 'Patrimonial (de explotación).', 'Contractual.', 'Penal.'],
        'Los morales: decidir si se divulga y cómo, con qué nombre, exigir el reconocimiento, la integridad de la obra, modificarla y retirarla del comercio. Los patrimoniales: reproducción, distribución, comunicación pública y transformación.', PRAC),
    una('Si un programador hace un software en relación laboral, ¿de quién son los derechos de explotación?', [
        '*Del empresario, salvo pacto en contrario.', 'Del programador, siempre.', 'De todos los que participaron, en partes iguales.', 'Del Estado.'],
        'En una relación mercantil, según el contrato; sin relación, del autor; con varios autores, en común según la proporción que determinen.', PRAC),
    una('¿Qué incorporó al Código Penal la Ley 26.388 (2008)?', [
        '*Los delitos informáticos.', 'El grooming.', 'Los documentos y la firma digital.', 'La protección del software como obra.'],
        'El grooming es la 26.904 (2013); la firma digital, la 25.506 (2001); el software como obra protegida, la 25.036 (1998), que modificó la 11.723.', PRAC),
    una('¿Sobre qué es el Convenio de Budapest (2001), al que la Argentina adhirió en 2017?', [
        '*Sobre ciberdelincuencia.', 'Sobre protección de datos personales en la Unión Europea.', 'Sobre derechos de autor del software.', 'Sobre firma digital.'],
        'Busca respuestas comunes ante las TIC e insta a cada país a dictar su propia legislación.', PRAC),
]

# ───────────────────────── Unidad 4 y el proyecto ─────────────────────────
DESARROLLO = [
    una('Según la cátedra, ¿cuáles son los procesos en el desarrollo del proyecto del Seminario?', [
        '*Inicio, planificación, desarrollo, monitoreo y control, y cierre.', 'Análisis, diseño, codificación y prueba.',
        'Sprint 0, sprints y retrospectiva, nada más.', 'Relevamiento, propuesta y defensa.'],
        'Monitoreo y control acompaña al desarrollo y vuelve a la planificación (es iterativo).', PRAC),
    una('¿Qué documento sale del proceso de inicio (conformar el equipo, definir la propuesta y relevar)?', [
        '*El estudio inicial.', 'El manual de usuario.', 'La definición del producto.', 'El seguimiento del proyecto, sprints 1 a n.'],
        'En planificación: plan de proyecto y seguimiento (sprint 0). En desarrollo: el documento del software y el manual de usuario. En monitoreo y control: el plan actualizado y el seguimiento de los sprints 1 a n.', PRAC),
    una('¿Qué se entrega en el cierre?', [
        '*Todos los documentos en su versión final y un video, con la revisión final del sistema funcionando y la defensa final.',
        'Solo el código fuente.', 'Solo el manual de usuario.', 'El informe para aprobación de propuestas.'],
        'El cierre es la revisión final del sistema funcionando y la defensa final.', PRAC),
    una('¿Qué documento se presenta para que aprueben el tema del proyecto?', [
        '*El informe para aprobación de propuestas (uno por cada tema propuesto).', 'El estudio inicial.', 'El plan de proyecto.', 'La definición del producto.'],
        'Lleva el ámbito o contexto de aplicación, los problemas y la propuesta de sistema (objetivo y alcances o requerimientos funcionales).', PRAC),
    varias('Según la guía de documentación, ¿qué tienen que tener todos los documentos?', [
        '*Carátula.', '*Tabla de contenido o índice.', '*Historial de cambios (tabla de revisión).', 'Glosario, siempre.', 'La firma de los docentes.'],
        'Todos con el mismo formato. El glosario o el diccionario de datos se agregan solo si hace falta.', PRAC),
    una('¿En qué documento van el Sprint 0, la capacidad del equipo, los roles, el Product Backlog inicial, el Story Map y cada sprint con su Sprint Backlog?', [
        '*En el seguimiento del proyecto.', 'En el estudio inicial.', 'En el manual de usuario.', 'En el informe para aprobación de propuestas.'],
        'Al final lleva el resultado de la retrospectiva del proyecto. La definición del producto tiene las US con sus UAT, interfaces y casos de prueba, y los diagramas.', PRAC),
    una('¿Qué es el descubrimiento del producto (Product Discovery)?', [
        '*El proceso de investigar, probar y validar ideas para nuevos productos o características (con Lean Startup): decide qué construir.',
        'La etapa de prueba final del sistema funcionando.', 'El despliegue del sistema en producción.', 'La planificación de cada sprint.'],
        'Busca acercarse a los usuarios para identificar riesgos y oportunidades. Técnicas: modelado de persona, mapa de empatía, visión de producto y mapa de impacto.', PRAC),
    una('¿Qué es el mapa de empatía?', [
        '*Una representación esquemática de los pensamientos y sentimientos de un cliente.', 'La representación ficticia del cliente ideal.',
        'El objetivo a largo plazo del producto.', 'El orden de las historias de usuario por sprint.'],
        'La segunda es el buyer persona (modelado de persona); la tercera, la visión de producto (clara, concisa, motivadora y alcanzable).', PRAC),
    una('¿Qué diferencia a un MVP de una release?', [
        '*El MVP tiene el mínimo de funcionalidades para validar hipótesis y recibir retroalimentación temprana; la release es una versión entregada, estable y planificada.',
        'Son lo mismo con otro nombre.', 'La release siempre es más chica que el MVP.', 'El MVP no se entrega a ningún usuario.'],
        'El MVP es temprano y básico, para early adopters; un MVP suele salir como una primera release. Los dos entregan software funcional.', PRAC),
    una('Lo que corrigió la cátedra en los documentos: ¿cómo tiene que estar el objetivo del sistema?', [
        '*Es uno solo, y tiene que estar igual en el estudio inicial, el plan de proyecto y la definición del producto.',
        'Uno distinto en cada documento, según su propósito.', 'Solo en el plan de proyecto.', 'Como una lista de requerimientos.'],
        'Lo marcó en los tres documentos: hay que controlar la consistencia de toda la documentación después de cada cambio.', PRAC),
    una('Lo que corrigió la cátedra: ¿cómo se identifican las historias de usuario?', [
        '*Cada US con su propio ID; si se quieren asociar a los requerimientos, se agrega una columna aparte (trazabilidad).',
        'Con las mismas iniciales RF de los requerimientos funcionales.', 'Sin identificador: alcanza con el título.', 'Con el número de sprint.'],
        'Usar «RF» como ID de una US fue una de las observaciones del seguimiento del proyecto.', PRAC),
    una('Según la guía, ¿qué hay que indicar en el diagrama de despliegue?', [
        '*Cada nodo y las US que se ejecutan en cada uno.', 'Solo el nombre del hosting.', 'Las clases y sus atributos.', 'Los estados de cada objeto.'],
        'Va en la definición de la arquitectura, con el ambiente de implementación y el lay-out del equipamiento. En el DER: claves primaria y foránea, y tipo, longitud y valores posibles de cada atributo.', PRAC),
]

TEMAS = [
    ('Unidad 1 · Los proyectos y las metodologías ágiles', 'Proyecto, dirección de proyectos y PMBoK, ciclos de vida, equipos, causas de fracaso y metodologías ágiles (Scrum, XP, Kanban)', PROYECTOS),
    ('Unidad 2 · Proceso de prueba del software', 'Conceptos, estrategia, verificación y validación, tipos de prueba, caja blanca y negra, depuración y plan de pruebas', PRUEBA),
    ('Unidad 3 · Peritaje informático', 'El cuestionario del aula virtual y más: peritos, pericia, dictamen, consultoría, auditoría y peritaje, seguridad y protección jurídica del software', PERITAJE),
    ('Unidad 4 · Desarrollo del proyecto', 'Procesos y documentos del proyecto, la guía de documentación, Product Discovery, MVP y release, y lo que corrigió la cátedra', DESARROLLO),
]


def armar():
    return {'sin-teoria': dict(titulo='Seminario Integrador · Teoría',
                               descripcion='Las unidades 1 a 4: el cuestionario de Peritaje informático del aula virtual y preguntas de las filminas y de la guía del proyecto, con el porqué de cada respuesta.',
                               secciones=[dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in TEMAS])}


def documento(q):
    doc, n = aco.documento(q, 'Teoría')
    doc = doc.replace('Arquitectura de Computadoras · ', 'Seminario Integrador · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'El cuestionario del aula virtual y preguntas de las filminas, con la respuesta revisada y por qué')
    doc = doc.replace('del campus y de parciales', 'del cuestionario del aula virtual')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están las 10 preguntas del cuestionario de Peritaje informático del aula virtual (2025) y preguntas armadas con las filminas de las cuatro unidades, la guía de documentación y lo que la cátedra corrigió en los documentos del proyecto, agrupadas por unidad.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con las filminas de la cátedra. Las de emparejar del aula virtual van de a un renglón por pregunta y la de ordenar, como opciones.')
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con las filminas.')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, el banco en PDF')
    a = ap.parse_args()
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                assert len({o for o, _ in p['op']}) == len(p['op']), p['en'][:60]
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
                if p['tipo'] == 'varias': assert sum(v for _, v in p['op']) >= 2, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        doc, n = documento(qs['sin-teoria'])
        destino = os.path.join(MAT, 'teoria', 'banco-de-preguntas.pdf')
        pags = aco.html_a_pdf(doc, destino, 'Seminario Integrador · Banco de preguntas', 'Seminario Integrador · Banco de preguntas')
        print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
