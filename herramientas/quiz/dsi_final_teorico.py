#!/usr/bin/env python3
"""DSI · el teórico del final (oral): los tres temas y qué decir en cada uno, en un solo PDF.

Lo que se sabe del teórico (lo pasó un profe en el grupo del curso): son tres temas. El 1º es fijo, patrones de diseño y
principios; el 2º lo elige el alumno (conviene UX/UI o evolución del software; arquitectura no, porque suele ser el 3º, y
con persistencia hay que tener cuidado); el 3º lo eligen ellos (GRASP, workflow, UX/UI, evolución o arquitectura). Si los
dos primeros salen bien, casi no preguntan; el consejo es hablar mucho y seguido.

- Tema 1: las respuestas de las preguntas del 3º parcial (dsi3.py) y un cuadro de qué principios cumple cada patrón.
- Tema 2: UX/UI (pasado en limpio de las filminas de la cátedra, Unidad 4) y evolución del software (del resumen del
  3º parcial, Unidad 5, págs. 73–89).
- Tema 3: un hilo corto para GRASP, los workflows (análisis, diseño, implementación, prueba y despliegue) y arquitectura, con dónde
  leer más.

Arma material/diseno-de-sistemas-de-informacion/final/guia-del-teorico-del-final.pdf.
Desde la raíz:  python3 herramientas/quiz/dsi_final_teorico.py
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import html_a_pdf, RAIZ                         # noqa: E402
import aco_parciales_2023 as A                           # noqa: E402
import dsi1_parciales as P1                              # noqa: E402
import dsi3 as Q                                         # noqa: E402
import dsi3_teorico as T                                 # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'final', 'guia-del-teorico-del-final.pdf')

PATRONES = [
    ('State', 'Que un objeto cambie su comportamiento según su estado, como si cambiara de clase.',
     '<b>Responsabilidad única</b> (cada estado, su comportamiento) · <b>abierto/cerrado</b> (un estado nuevo es una clase nueva) · <b>inversión de dependencias</b> (el contexto conoce el Estado abstracto) · <b>composición y delegación</b> · polimorfismo en lugar de <i>if</i> por estado.'),
    ('Strategy', 'Una familia de algoritmos intercambiables; el contexto usa uno sin saber cuál.',
     '<b>Abierto/cerrado</b> · <b>responsabilidad única</b> · <b>programar hacia la interfaz</b> · <b>composición sobre herencia</b> (se cambia en ejecución) · encapsular lo que varía · DRY.'),
    ('Template Method', 'El esqueleto de un algoritmo en la superclase; las subclases redefinen algunos pasos.',
     '<b>Hollywood</b> («no nos llames, nosotros te llamamos») · <b>DRY</b> (lo común, una vez, en la superclase) · <b>abierto/cerrado</b> (una variante nueva es una subclase) · es el que reutiliza con <b>herencia</b> (caja blanca).'),
    ('Observer', 'Dependencia uno a muchos: cuando el sujeto cambia, avisa a todos sus observadores.',
     '<b>Abierto/cerrado</b> (un observador nuevo solo se suscribe) · <b>inversión de dependencias</b> (el sujeto conoce la interfaz IObservador) · <b>bajo acoplamiento</b> · responsabilidad única.'),
    ('Adapter', 'Convertir la interfaz de una clase (un sistema externo) en la que espera el cliente.',
     '<b>Programar hacia la interfaz</b> · <b>abierto/cerrado</b> (otro proveedor, otro adaptador) · <b>responsabilidad única</b> (la conversión queda en el adaptador) · bajo acoplamiento · variaciones protegidas (GRASP) · composición y delegación.'),
    ('Iterator', 'Recorrer una colección sin mostrar cómo está hecha por dentro.',
     '<b>Responsabilidad única</b> (el recorrido sale de la colección) · <b>encapsulamiento</b> · <b>programar hacia la interfaz</b> (IIterador) · abierto/cerrado (otro recorrido, otro iterador).'),
    ('Singleton', 'Una sola instancia de la clase, con un punto de acceso global.',
     'Controla la creación (una instancia y acceso único). <b>Cuidado:</b> es acceso global, acopla, y le da a la clase dos responsabilidades (lo suyo y controlar su instancia): tensiona responsabilidad única e inversión de dependencias.'),
]

UX = """
<h3>Qué es</h3>
<ul><li><b>UX</b> (<i>user experience</i>) hace una interfaz <b>útil</b>; <b>UI</b> (<i>user interface</i>) la hace <b>bella</b>. El diseño se enfoca en el usuario, no en el producto.</li>
<li><b>IHC</b> (interacción humano-computadora): la disciplina del diseño, la evaluación y la implementación de sistemas interactivos para uso humano, y de los fenómenos que los rodean.</li>
<li><b>Experiencia de usuario:</b> la totalidad de los efectos que siente el usuario como resultado de una interacción. La afectan el <b>usuario</b> (valores, emociones, expectativas, experiencias previas, características físicas, motivación, habilidades, edad), el <b>producto</b> (usabilidad, estética, funcionalidad, adaptabilidad, reputación, movilidad, tamaño, peso), los <b>factores sociales y culturales</b> (hábitos, normas, lenguaje, símbolos, religión) y el <b>contexto de uso</b> (tiempo, lugar, personas que acompañan, temperatura).</li>
<li><b>Componentes de la UX:</b> usabilidad, utilidad, impacto emocional y significancia. Útil no es lo mismo que usable.</li></ul>
<h3>Usabilidad, aceptabilidad y accesibilidad</h3>
<ul><li><b>Usabilidad:</b> atributo de calidad que se refiere a la facilidad de uso; no es universal (depende de quién usa y para qué). Dimensión <b>objetiva</b>: facilidad de aprendizaje, eficiencia, facilidad de recordación y eficacia (manejo de errores); dimensión <b>subjetiva</b>: satisfacción.</li>
<li><b>Atributos</b> para medirla: aprendizaje (cuánto tarda alguien nuevo en ser productivo), velocidad de funcionamiento, robustez (tolerancia a los errores del usuario), recuperación (cómo se recupera de ellos) y adaptación (qué tan atado está a un único modelo de trabajo).</li>
<li><b>Aceptabilidad</b> (Nielsen): la usabilidad se define dentro de la aceptabilidad del sistema, que es <b>social</b> y <b>práctica</b>; la práctica incluye costo, compatibilidad, confiabilidad y lo <b>provechoso</b>, que es utilidad + usabilidad (aprendibilidad, eficiencia, memorabilidad, errores y satisfacción).</li>
<li><b>Accesibilidad:</b> que lo pueda usar sin problemas el mayor número de personas, sean cuales sean sus limitaciones o su contexto. Un producto accesible es <b>perceptible, operable, comprensible y robusto</b>.</li>
<li><b>Empatía</b> (no es acerca de vos: superá tu ego). Cuatro elementos: ver su mundo, entender sus sentimientos, apreciarlos como seres humanos y comunicar ese entendimiento.</li></ul>
<h3>Arquitectura de información y proceso</h3>
<ul><li><b>Arquitectura de información:</b> cómo organizamos las partes para que se entiendan como un todo; el estudio de la organización de la información para que el usuario encuentre su camino hacia lo que busca. Cinco ideas: el lenguaje importa; no hay una sola manera; necesitamos imágenes; es colaborativa; siempre existe (todo tiene una).</li>
<li><b>No hay un único proceso de UX</b>: se integra al ciclo de vida (no es un proceso aparte), con los mismos actores y objetivos alineados. Etapas: <b>investigar</b>, <b>organizar</b>, <b>crear</b> (definir servicios y funcionalidades, las pantallas con prototipos en baja, el etiquetado y los prototipos de alto nivel que simulan la interacción) y <b>evaluar</b> (pruebas de prototipos, revisión de diagramas, comprobación de robustez y que los usuarios entiendan los servicios).</li>
<li><b>Las cinco capas de Garrett</b> (de lo abstracto a lo concreto): <b>estrategia</b> (necesidades del usuario y objetivos del producto), <b>alcance</b> (funcionalidades y contenido, y cómo priorizarlos), <b>estructura</b> (arquitectura de información y diseño de interacción), <b>esqueleto</b> (diseño de interfaz y de información: el wireframe dice qué se ve, dónde están los controles y cómo se navega) y <b>superficie</b> (diseño visual: colores, tipografías; lo último que se define).</li></ul>
<h3>Cómo piensa el usuario y reglas para diseñar</h3>
<ul><li><b>Brechas de Norman:</b> de <b>ejecución</b> (el usuario no logra relacionar lo que quiere hacer con las opciones que le da el sistema) y de <b>evaluación</b> (no logra interpretar la respuesta, o no es la que esperaba).</li>
<li><b>Modelos mentales:</b> representaciones internas de la realidad que armamos con la experiencia, para entender y predecir; suelen basarse en evidencia incompleta. Hay modelo <b>del sistema</b> (cómo funciona) y <b>de interacción</b> (cómo se usa). El diseñador es experto en el producto; el usuario, en su tarea.</li>
<li><b>Las 10 heurísticas de Nielsen:</b> visibilidad del estado del sistema; relación entre el sistema y el mundo real; libertad y control del usuario; consistencia y estándares; prevención de errores; reconocer antes que recordar; flexibilidad y eficiencia de uso; diseño estético y minimalista; ayudar a reconocer, diagnosticar y recuperarse de los errores; ayuda y documentación. Leídas como <b>derechos del usuario</b>: de entendimiento, de operación y de retroalimentación.</li>
<li><b>Las 8 reglas de oro de Shneiderman:</b> buscar la coherencia; permitir atajos; dar realimentación (cada acción tiene una respuesta); diálogos que tengan un fin; manejo simple de los errores; deshacer con facilidad; que el control lo tenga el usuario; reducir la carga de la memoria inmediata.</li>
<li><b>Técnicas y herramientas:</b> moodboard (tablero de humor), personas (usuario persona), mapa de empatía, observación del recorrido y <i>customer journey map</i>; <b>wireframe</b> (la estructura, en papel o en software: de baja, media o alta fidelidad), <b>mock-up</b> (diseño visual estático, fidelidad media-alta), <b>prototipo</b> (representación realista, interactiva) y diagrama de navegabilidad.</li></ul>
"""

EVOLUCION = """
<h3>Por qué evoluciona el software</h3>
<ul><li>El desarrollo no termina con la entrega: para seguir siendo útil, el sistema tiene que cambiar. El mantenimiento se lleva cerca del <b>80 %</b> del esfuerzo (la parte del iceberg que no se ve); si nadie pide cambios es porque el software no se usa.</li>
<li>Es caro porque el software suele ser viejo: <b>arquitecturas mal diseñadas, mala codificación, lógica inadecuada y poca o ninguna documentación</b>; además hay cambios de plataforma, de hardware y de sistema operativo, y mejoras que piden los usuarios.</li>
<li><b>Ciclo de vida</b> (Rajlich y Bennett): desarrollo inicial → <b>evolución</b> (cambios grandes de arquitectura y funcionalidad) → <b>servicio</b> (solo cambios chicos, se corrigen errores) → <b>retiro gradual</b> (se usa pero ya no se cambia).</li></ul>
<h3>El proceso de cambio</h3>
<ul><li>Las solicitudes de cambio (requerimientos que faltaron, nuevos, bugs, ideas del equipo) pasan por el <b>análisis de impacto</b> (qué hay que tocar, esfuerzo, costo y tiempo), la <b>planificación de la versión</b> (reparar fallas, adaptar a una plataforma o integrar, o mejorar), la <b>implementación</b> (empezando por entender el programa y actualizar requerimientos) y la <b>liberación</b>; y el ciclo vuelve a empezar.</li>
<li><b>Reparaciones de emergencia</b> (una falla seria, un cambio del entorno que rompe algo, un cambio en el negocio o una ley nueva): se toca el código primero y se entrega; después habría que realinear requerimientos y documentación, cosa que casi nunca se hace, y así se desalinean.</li></ul>
<h3>Las leyes de Lehman</h3>
<p>Observaciones (más que leyes) sobre sistemas grandes hechos a medida para organizaciones grandes (tipo E):</p>
<ol><li><b>Cambio continuo:</b> un sistema en uso cambia o se vuelve cada vez menos útil.</li>
<li><b>Complejidad creciente:</b> cada cambio degrada la estructura y la vuelve más compleja, salvo que se trabaje para evitarlo.</li>
<li><b>Evolución de grandes programas y estabilidad organizacional:</b> el esfuerzo es más o menos constante y la demanda siempre queda insatisfecha, aunque se agreguen recursos.</li>
<li><b>Conservación de la familiaridad:</b> lo que cambia en cada versión es más o menos constante.</li>
<li><b>Crecimiento continuo:</b> la funcionalidad tiene que crecer para mantener satisfecho al usuario.</li>
<li><b>Disminución de la calidad:</b> la calidad baja si no se adapta a los cambios del entorno.</li>
<li><b>Retroalimentación:</b> la evolución es un sistema de retroalimentación de varios agentes y ciclos.</li></ol>
<h3>Mantenimiento</h3>
<ul><li>Cambiar el sistema después de entregado. Tipos: <b>reparación de fallas</b> (los de código son baratos; los de diseño, caros), <b>adaptación ambiental</b> (cambió el hardware, la plataforma o el sistema operativo) y <b>adición de funcionalidad</b> (cambiaron los requerimientos). La mayor parte del esfuerzo va a funcionalidad nueva, no a bugs.</li>
<li><b>Factores de costo</b> (los preguntan mucho en el final): <b>estabilidad del equipo</b> (el equipo se separa y el nuevo tiene que entender el sistema), <b>prácticas de desarrollo deficientes</b> (el contrato de mantenimiento suele ir a otra empresa), <b>habilidades del personal</b> (se lo asignan a los menos experimentados) y <b>antigüedad y estructura del programa</b> (cuanto más viejo, más degradado).</li>
<li><b>Predicción:</b> qué partes van a dar problemas (mantenibilidad), cuántos cambios van a pedir (los sistemas acoplados con su entorno cambian más) y cuánto va a costar; métricas: pedidos de mantenimiento correctivo, tiempo de análisis de impacto, tiempo por cambio y cambios pendientes.</li></ul>
<h3>Sistemas heredados y estrategias</h3>
<ul><li>Cuatro opciones: <b>desechar</b> el sistema, <b>dejarlo y seguir con el mantenimiento</b>, hacerle <b>reingeniería</b> o <b>sustituirlo</b> todo o en parte. Se decide por <b>valor para el negocio</b> y <b>calidad</b>: baja calidad y bajo valor → sustituir; baja calidad y alto valor → reingeniería; alta calidad → mantenimiento.</li>
<li>Las dos estrategias de evolución son el <b>mantenimiento</b> y la <b>reingeniería</b>.</li>
<li><b>Reingeniería:</b> mejorar la estructura para que sea más fácil de mantener <b>sin cambiar la funcionalidad</b>; tiene menos riesgo y costo que hacer uno nuevo. Ingeniería inversa (del código a modelos) y después ingeniería directa. Actividades: traducción del código fuente, ingeniería inversa, mejora de la estructura, modularización y reingeniería de datos (de la más barata a la más cara). Tiene límites: un sistema funcional no se vuelve orientado a objetos.</li>
<li><b>Refactorización</b> (mantenimiento preventivo): mejorar continuamente la estructura interna sin cambiar el comportamiento observable (las pruebas siguen pasando), para frenar la degradación. Malos olores: código duplicado, métodos largos, <i>switch</i>, aglomeración de datos, generalidad especulativa. A diferencia de la reingeniería, es continua, mientras se desarrolla.</li></ul>
"""

TEMA3 = """
<h3>GRASP</h3>
<p>Patrones de <b>asignación de responsabilidades</b>: en qué clase conviene poner cada método (las responsabilidades son de <i>hacer</i> y de <i>conocer</i>). Se deciden al armar la secuencia.</p>
<ul><li><b>Experto en información:</b> la responsabilidad va a la clase que tiene la información (cada entidad sabe lo suyo: el monto lo calcula quien tiene los datos).</li>
<li><b>Creador:</b> crea un objeto la clase que lo contiene, lo registra o tiene los datos para inicializarlo (la Venta crea sus DetalleVenta).</li>
<li><b>Controlador:</b> un objeto que no es de interfaz recibe los eventos del sistema y coordina el caso de uso (el gestor de la realización).</li>
<li><b>Bajo acoplamiento y alta cohesión:</b> los dos criterios para evaluar cada decisión. Y en diseño: polimorfismo, fabricación pura, indirección y variaciones protegidas (los que aparecen en los patrones de Gamma).</li></ul>
<h3>Workflows del Proceso Unificado</h3>
<ul><li><b>Análisis:</b> refinar y estructurar los requerimientos en un <b>modelo de análisis</b> (conceptual, sin tecnología): clases de análisis (<i>boundary</i>, <i>control</i> y <i>entity</i>), realizaciones de caso de uso de análisis (clases y secuencia), paquetes de análisis y la descripción de la arquitectura. Trabajadores: arquitecto, ingeniero de casos de uso e ingeniero de componentes. Actividades: análisis de la arquitectura, analizar un caso de uso, analizar una clase y analizar un paquete. Se puede hacer y mantener, hacer y no mantener, o no hacer.</li>
<li><b>Diseño:</b> darle forma al sistema, incluida la arquitectura, para que cumpla todos los requerimientos, también los no funcionales y las restricciones de tecnología; es la entrada de la implementación. Artefactos: modelo de diseño (clases y realizaciones de diseño, subsistemas e interfaces), modelo de despliegue y descripción de la arquitectura. Es el workflow que más recursos consume; lo más importante que se diseña es la arquitectura.</li>
<li><b>Implementación, prueba y despliegue</b> (si piden «workflow», también pueden ser estos; en el programa anterior eran la Unidad 4). <b>Implementación:</b> del diseño a <b>componentes</b> (código, ejecutables, librerías, tablas); el artefacto principal es el <b>modelo de implementación</b>, junto con los subsistemas de implementación, las interfaces y el <b>plan de integración de construcciones</b> (cada construcción es una versión ejecutable que se integra y se prueba antes de la siguiente). Trabajadores: arquitecto, ingeniero de componentes (implementa y hace la prueba de unidad) e integrador de sistemas. Es el centro de la fase de construcción.</li>
<li><b>Prueba:</b> verificar cada construcción; se planifica, se diseñan los <b>casos de prueba</b> (qué probar) y los procedimientos (cómo), se automatiza con componentes de prueba y se registran los <b>defectos</b> y la evaluación. Niveles: de unidad (caja negra: el comportamiento visto de afuera; caja blanca: el código por dentro), de integración, de sistema y de aceptación (la hace el cliente). Trabajadores: diseñador de pruebas, ingeniero de componentes e ingenieros de pruebas de integración y de sistema.</li>
<li><b>Despliegue:</b> llevar el producto al usuario final: empaquetar, distribuir, instalar, capacitar y migrar datos. El artefacto clave es la <b>release</b> (el ejecutable, lo de instalación, las notas de la versión y los manuales). Actividades: plan de despliegue, material de soporte, probar en el lugar de desarrollo, crear la release, beta test y probar en el lugar de instalación.</li></ul>
<h3>Arquitectura</h3>
<ul><li>El conjunto de <b>decisiones significativas</b> sobre cómo resolver los requerimientos no funcionales (los atributos de calidad) afectando lo menos posible a los funcionales.</li>
<li>Se describe con <b>vistas</b>: la de funcionalidad (los casos de uso significativos), la de diseño (global y detallada, con componentes) y la de despliegue (software sobre hardware). Estilos: en capas, cliente-servidor, MVC, monolítico y <b>microservicios</b> (un servicio por subdominio, base de datos por servicio, API gateway).</li>
<li>Suele ser el 3º tema: por eso no conviene elegirla como 2º. Si toca, alcanza con lo del 2º parcial.</li></ul>
"""


def doc():
    caja = lambda t, c: f'<div class="pr"><div class="en">{t}</div>{c}</div>'
    h = """<div class="cab"><small>Diseño de Sistemas de Información · Final</small><h1>El teórico del final</h1>
    <p>Los tres temas del oral y un hilo para hablar de cada uno</p></div>
    <div class="enun"><b class="t">Cómo es</b>
    <p>Primero el práctico (el filtro). Después, el teórico oral con <b>tres temas</b>:</p>
    <ol><li><b>Fijo: patrones de diseño y principios, sí o sí.</b> Qué es un patrón y qué es un principio, cómo los patrones se apoyan en los principios, qué principios cumple cada patrón, y reutilización de caja blanca y de caja negra.</li>
    <li><b>Lo elegís vos.</b> Conviene <b>UX/UI</b> o <b>evolución del software</b>. Arquitectura no, porque suele ser el tercero; con persistencia, cuidado: muchos se complican.</li>
    <li><b>Lo eligen ellos:</b> GRASP, workflow, UX/UI, evolución o arquitectura. Si los dos primeros salieron bien, casi no preguntan.</li></ol>
    <p><b>Consejo:</b> hablar mucho y sin parar, con un orden. Ellos cortan y pasan al tema siguiente. Cada tema de esta guía está armado como un hilo: si arrancás por el primer punto, los demás salen solos.</p></div>"""
    h += '<h2>Tema 1 · Patrones de diseño y principios</h2>'
    h += caja('1. Qué es un principio, qué es un patrón y cómo se relacionan', Q.R_PRINCIPIO)
    h += caja('2. A qué ayudan los patrones (Gamma)', Q.R_GAMMA_AYUDAN)
    h += caja('3. Cómo se clasifican', Q.R_CLASIF)
    h += caja('4. Caja blanca y caja negra: favorecer la composición sobre la herencia', Q.R_COMPOSICION)
    h += caja('5. Qué principios cumple cada patrón', '<table><tr><th style="width:15%">Patrón</th><th style="width:30%">Para qué</th><th>Principios que cumple</th></tr>'
              + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in PATRONES) + '</table>'
              + '<p>Los mismos principios, cruzados con los tres patrones que más salen:</p>' + Q.R_CUADRO)
    h += caja('6. Los que más se toman, en detalle', '<p><b>State.</b></p>' + Q.R_STATE + '<p><b>Strategy.</b></p>' + Q.R_STRATEGY
              + '<p><b>Template Method.</b></p>' + Q.R_TM + '<p><b>Observer.</b></p>' + Q._guia(T.TEO_2025_TM[0][1]))
    h += '<h2>Tema 2 · Para elegir: UX/UI o evolución del software</h2>'
    h += caja('UX/UI · Diseño de experiencia de usuario (Unidad 4)', UX)
    h += caja('Evolución del software (Unidad 5)', EVOLUCION)
    h += caja('Si igual elegís persistencia', '<p>Está entera en las <b>preguntas del teórico del 3º parcial</b> (tema 5): impedancia, mapeo de clases a tablas, identidad (OID), Super Objeto Persistente frente al esquema de persistencia, SOLID en la persistencia y frameworks. Es el tema donde más se traban: conviene llevarlo con ejemplos.</p>')
    h += '<h2>Tema 3 · Lo eligen ellos</h2>'
    h += caja('GRASP, workflows y arquitectura, en corto', TEMA3)
    h += """<div class="enun"><b class="t">Dónde leer más (en esta misma página)</b><ul>
    <li><b>Resumen anexo para el final</b> (en el Teórico del final): UX/UI completo (principios, reglas de oro, heurísticas de Nielsen, estilos de interacción, proceso y evaluación), DRY, TDA y SOLID, qué principios aplica cada patrón, herencia y composición, persistencia, arquitectura y evolución.</li>
    <li><b>Implementación, prueba y despliegue:</b> el resumen de la Unidad 4 del programa anterior (en el Teórico del final).</li>
    <li><b>Patrones, principios y persistencia:</b> 3º parcial → Teórico (resumen y preguntas resueltas).</li>
    <li><b>Evolución:</b> el resumen del 3º parcial, págs. 73 a 89 (Unidad 5).</li>
    <li><b>GRASP y workflow de análisis:</b> 1º parcial → Teórico (resumen, preguntas y filminas de GRASP).</li>
    <li><b>Arquitectura y workflow de diseño:</b> 2º parcial → Teórico (resumen y preguntas resueltas).</li></ul></div>"""
    css = A.CSS + P1.CSS_EXTRA + """
    .pr { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 8pt 12pt; margin: 9pt 0; break-inside: auto; }
    .pr .en { font-weight: 700; color: #1e3a5f; break-after: avoid; margin-bottom: 3pt; }
    .pr h3 { font-size: 10pt; margin: 8pt 0 3pt; color: #0f766e; break-after: avoid; }
    .pr table { width: 100%; } .pr td, .pr th { text-align: left; font-size: 8.4pt; vertical-align: top; }
    .pr p, .pr li { font-size: 9.2pt; } .pr ol, .pr ul { margin: 2pt 0 4pt; }
    """
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


if __name__ == '__main__':
    n = html_a_pdf(doc(), DEST, 'Diseño de Sistemas de Información · Final · El teórico', 'DSI · Final · El teórico del final')
    print(os.path.relpath(DEST, RAIZ), n, 'págs.')
