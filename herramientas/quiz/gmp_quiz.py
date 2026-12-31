#!/usr/bin/env python3
"""Gestión de la Mejora de Procesos (GMP, electiva): los quiz de las tres unidades y sus bancos en PDF.

Arma, desde una sola lista de preguntas por unidad:
- quiz/gmp-unidad-1.json   U1 Introducción: desafíos, estrategia, arquitectura basada en procesos, cadena de valor, ISO 9001:2015 y ciclo de mejora.
- quiz/gmp-unidad-2.json   U2 El ciclo de la mejora: selección y análisis del proceso, control, marco regulatorio, roles, objetivos e indicadores.
- quiz/gmp-unidad-3.json   U3 Mejora de procesos: modelos (PDCA, Lean, Kaizen, Six Sigma, EFQM), innovación, IT (BI, ERP, CRM) y tercerización.
- material/gestion-de-la-mejora-de-procesos/u1, u2 y u3/teorico/banco-de-preguntas.pdf (con --pdf).

La materia no tiene parciales (se aprueba con el TPI), así que todas son de práctica: armadas con las clases y los
apuntes de la cátedra. Al costado de cada una dice de qué clase o apunte sale.

Desde la raíz:
  python3 herramientas/quiz/gmp_quiz.py           (los quiz)
  python3 herramientas/quiz/gmp_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'gestion-de-la-mejora-de-procesos')
sys.path.insert(0, AQUI)
import aco  # noqa: E402


def q(en, ops, ex, f):
    return aco.una(en, ops, ex, f, practica=True)


def vf(en, v, ex, f):
    return aco.vf(en, v, ex, f, practica=True)


# de dónde sale cada una
C1, C2, C3 = 'Clase 1 · Desafíos y estrategia', 'Clase 2 · Arquitectura basada en procesos', 'Clase 3 · ISO 9001 y ciclo de mejora'
AE, AV, AG = 'Apunte · Estrategias y procesos', 'Apunte · Valor y cadena de valor', 'Apunte · Gestión por procesos'
AI, AC = 'Apunte · ISO 9001:2015', 'Apunte · Ciclo de mejora'
D1, D2 = 'U2 Clase 1 · Selección y análisis', 'U2 Clase 2 · Indicadores de proceso'
ACR, ACO, AMR, APR = 'Apunte · Criterios de selección', 'Apunte · Control en el proceso', 'Apunte · Marco regulatorio', 'Apunte · Puesto, perfil y rol'
MM, IN, BI = 'Clase · Modelos de mejora', 'Clase · Innovación y mejora', 'Clase · BI, ERP y CRM'
AM, AT = 'Apunte · La mejora de procesos', 'Apunte · Procesos tercerizados'
TPI = 'Consigna del TPI'
PLAN = 'Planilla de matrices del TPI'

# ═════════════════════════ UNIDAD 1 ═════════════════════════
ESTRATEGIA = [
    q('La misión de una organización', [
        '*Dice lo que hace hoy: su actividad, el producto o servicio que entrega y a qué cliente; tiene foco interno',
        'Dice cómo quiere verse la organización dentro de 3 a 5 años', 'Es el camino o la hoja de ruta para llegar a los objetivos',
        'Es la lista de fortalezas y debilidades de la empresa'],
        'La misión es la razón de ser, «lo que hacemos hoy». La visión es el futuro (a mediano o largo plazo, 3 a 5 años) y la estrategia es el camino (road map) para llegar.', C1),
    q('La visión de una organización', [
        '*Enuncia a dónde se quiere llevar la organización en el mediano o largo plazo y cómo quiere ser percibida',
        'Describe el producto que se vende hoy y a quién', 'Es la secuencia de actividades que transforman insumos en un resultado',
        'Es el conjunto de normas internas que regulan un proceso'],
        '«La visión es futuro»: orientada al mercado, expresa cómo quiere la organización ser percibida (queremos ser…) y sirve de inspiración para que la gente se comprometa.', C1),
    q('La estrategia empresarial es', [
        '*La determinación conjunta de los objetivos de la empresa y de las líneas de acción para alcanzarlos: el camino para llegar al resultado',
        'La frase que describe la actividad actual de la empresa', 'El análisis de las fortalezas, oportunidades, debilidades y amenazas',
        'El conjunto de procesos de apoyo de la organización'],
        'Todo confluye en la estrategia: con objetivos claros, define cómo se llega (el road map). Misión y visión le dan el rumbo.', C1),
    q('Las tres estrategias competitivas clásicas son', [
        '*Liderazgo en costos, diferenciación y enfoque',
        'Globalización, crecimiento y competitividad', 'Planificar, hacer, verificar y actuar', 'Corregir, afrontar, mantener y explotar'],
        'Liderazgo en costos (precios más bajos, como Walmart), diferenciación (algo único que el cliente valora, como Apple) y enfoque (un nicho, como Rolex). '
        'Otras formas: excelencia operativa, liderazgo de producto e intimidad con el cliente.', C1),
    q('Una empresa que diseña productos muy por encima de los de la competencia y basa su estrategia en la innovación sigue una estrategia de', [
        '*Liderazgo de producto', 'Excelencia operativa', 'Intimidad con el cliente', 'Liderazgo en costos'],
        'Excelencia operativa: productos confiables, a precio asequible y fáciles de obtener (optimizar operaciones). Intimidad con el cliente: adaptar el producto a sus necesidades conociendo bien su perfil.', C1),
    q('La ventaja competitiva es', [
        '*Una característica o cualidad que hace que la empresa supere a la competencia de manera sostenida',
        'Lo que tiene valor para el cliente, visto desde el cliente', 'El margen entre el costo de las actividades y el precio',
        'La capacidad de exportar a otros mercados'],
        'La propuesta de valor es el punto de vista del cliente («¿qué tiene valor para mí?»); la ventaja competitiva es el de la empresa («¿qué me da ventaja sobre mis competidores?»). Conviene que vayan juntas.', AV),
    q('En el análisis FODA, las oportunidades y las amenazas', [
        '*Son externas: vienen del contexto, que la empresa no controla',
        'Son internas: dependen de las capacidades de la empresa', 'Las oportunidades son internas y las amenazas externas',
        'Son los resultados que se obtienen con la mejora'],
        'Fortalezas y debilidades son la situación interna (capacidades, limitaciones); oportunidades y amenazas están en el contexto (tendencias, competencia), que queda fuera del control.', C1),
    q('En la matriz CAME, ¿qué se hace con las debilidades?', [
        '*Corregirlas (estrategia de reorientación)', 'Afrontarlas (estrategia de supervivencia)', 'Mantenerlas (estrategia defensiva)', 'Explotarlas (estrategia ofensiva)'],
        'CAME cruza el FODA: Corregir las debilidades, Afrontar las amenazas, Mantener las fortalezas y Explotar las oportunidades. Es la matriz 4 de la etapa 1 del TPI.', PLAN),
    q('Explotar las oportunidades, en la matriz CAME, corresponde a una estrategia', [
        '*Ofensiva: potenciar y desarrollar ventajas competitivas', 'De supervivencia: identificar limitaciones y controlar daños',
        'Defensiva: evaluar el riesgo y defender los recursos', 'De reorientación: inversiones, asociaciones o retiros'],
        'Explotar (E) = ofensiva; Mantener (M) = defensiva; Corregir (C) = reorientación; Afrontar (A) = supervivencia.', PLAN),
    q('Un objetivo SMART es', [
        '*Específico, medible, alcanzable, realista y con un plazo definido',
        'Simple, motivador, ambicioso, rápido y técnico', 'Estratégico, mensurable, amplio, rentable y transversal', 'Sostenible, moderno, ágil, robusto y temporal'],
        'Specific, Measurable, Achievable, Realistic, Time-bound. Los objetivos estratégicos de la matriz 1 del TPI tienen que cumplirlo, igual que los específicos de la mejora (clase 1 de la U2).', PLAN),
    q('Alinear los procesos con la estrategia organizacional implica, entre otras tácticas', [
        '*Definir procesos transversales que agreguen valor y alinear los indicadores con los objetivos',
        'Dividir el trabajo en departamentos cada vez más especializados', 'Dejar que cada área fije sus propios objetivos', 'Evitar medir los procesos para no burocratizarlos'],
        'Las tácticas del apunte: definir procesos transversales, alinear y gestionar indicadores, mantener los procesos actuales estandarizados, analizar la estrategia de negocio, promover la mejora continua y adaptar los procesos al contexto.', AE),
    vf('La globalización obliga a las empresas a considerar en sus escenarios el alcance geográfico, la cultura, la moneda, la legislación y la estructura de costos e impositiva.', True,
       'Son las características de los escenarios globales que se ven en la clase 1, junto con los socios estratégicos.', C1),
]

PROCESOS = [
    q('¿Qué es un proceso de negocio?', [
        '*Un conjunto completo de actividades ordenadas que toman insumos y generan un resultado de valor para un cliente',
        'Un departamento de la organización con sus empleados', 'Un sistema informático que registra las operaciones', 'Una norma que regula una actividad'],
        'Un proceso tiene cliente identificado, entradas y salidas bien definidas, tareas que crean valor, usa recursos, se repite en el tiempo, se relaciona con otros, se controla y tiene un responsable.', C2),
    q('El proceso de ventas, según la clase de arquitectura basada en procesos', [
        '*Alcanza actividades de varios departamentos: atención al cliente, caja, depósito, despacho',
        'Pertenece al departamento de ventas y termina ahí', 'Es un proceso de apoyo', 'No tiene cliente porque es interno'],
        'Los procesos no hacen referencia a departamentos: atraviesan la estructura en forma horizontal.', C2),
    q('¿Cuál de estas es una desventaja de la arquitectura clásica (por departamentos)?', [
        '*Dificulta la visión del resultado para el cliente y exige mucho esfuerzo de coordinación entre áreas',
        'Gestiona los recursos por actividades y resultados', 'Permite adaptarse rápido al entorno', 'Facilita el despliegue de estrategias'],
        'La arquitectura clásica especializa áreas, gestiona recursos por área (no por resultado), demora la adaptación y dificulta desplegar estrategias. Por eso surge la vista dinámica, de procesos.', C2),
    q('En el mapa de procesos, los procesos clave (u operativos)', [
        '*Gestionan las actividades que terminan en la entrega del producto o servicio al cliente y consumen la mayor parte de los recursos',
        'Definen lineamientos, políticas y normas, y los llevan la dirección y la gerencia', 'Dan recursos y apoyo a los demás procesos',
        'Son los que se tercerizan siempre'],
        'Estratégicos: los define la dirección (lineamientos, políticas). Clave: afectan directamente al cliente y se relacionan con la misión. Apoyo o soporte: dan recursos a los clave (RRHH, compras, sistemas…).', C2),
    q('Un proceso de capacitación del personal, en el mapa de procesos de una fábrica, es en general un proceso', [
        '*De apoyo', 'Clave', 'Estratégico', 'Tercerizado'],
        'Sus resultados no los recibe directamente el cliente, pero son necesarios para que los procesos clave funcionen bien.', C2),
    q('La arquitectura empresarial', [
        '*Es un marco conceptual que describe los componentes de la organización, cómo se relacionan e interactúan, y sirve para alinear la estrategia con la actividad',
        'Es el organigrama de la empresa', 'Es solamente la infraestructura de hardware y redes', 'Es el plan de cuentas contable'],
        'Incluye la arquitectura de negocio (mapa de procesos), la de datos, la de aplicaciones y la tecnológica. Es la base para gestionar por procesos.', C2),
    q('¿Qué vista de la arquitectura identifica las entidades de información de la empresa y qué procesos y sistemas las crean, modifican, consultan o borran?', [
        '*La arquitectura de datos', 'La arquitectura de negocio', 'La arquitectura de aplicaciones', 'La arquitectura tecnológica'],
        'La de aplicaciones es el mapa de sistemas y sus interacciones; la tecnológica, el hardware, software y redes que soportan los procesos; la de negocio, el mapa de procesos.', C2),
    q('La cadena de valor de Porter', [
        '*Es una herramienta de análisis interno que separa las actividades primarias y las de soporte para ver cuáles generan valor o ventaja competitiva',
        'Es una herramienta de análisis externo del mercado y la competencia', 'Mide la satisfacción del cliente con encuestas', 'Es otra forma de llamar al ciclo PDCA'],
        'Cada actividad genera un costo y un valor sobre el producto final: la diferencia es el margen.', AV),
    q('¿Cuál de estas es una actividad de soporte de la cadena de valor?', [
        '*Desarrollo de la tecnología', 'Logística interna', 'Marketing y ventas', 'Servicio de posventa'],
        'Primarias: logística interna, operaciones, logística externa, marketing y ventas, y servicio. Soporte: infraestructura, recursos humanos, desarrollo de la tecnología y compras.', AV),
    q('En un restaurante, la recepción de verduras, carnes e ingredientes es, en la cadena de valor', [
        '*Logística interna', 'Operaciones', 'Compras', 'Logística externa'],
        'Es el ejemplo del apunte: la recepción de la materia prima es logística interna; transformar los ingredientes en el plato es operación; comprar servilletas y bebidas es compras (soporte).', AV),
    q('¿Cuál NO es un objetivo de la gestión por procesos?', [
        '*Especializar cada departamento para que trabaje aislado del resto',
        'Aumentar la satisfacción de los clientes', 'Reducir costos internos de actividades sin valor', 'Acortar los plazos de entrega'],
        'Los objetivos: más satisfacción del cliente, más productividad (menos costos sin valor), menos demoras, plazos de entrega más cortos y más calidad y valor percibido.', C2),
    q('Para la gestión por procesos, la organización es', [
        '*Una red de procesos interrelacionados, con una mirada horizontal en lugar de la estructura vertical por funciones',
        'Un conjunto de departamentos independientes', 'Una jerarquía donde cada nivel controla al de abajo', 'Un sistema cerrado que no depende del entorno'],
        'El artículo de la U1 lo plantea así: el centro de interés pasa de las estructuras a los procesos, para mejorar el rendimiento.', AG),
    vf('La digitalización de un proceso puede cambiar la cadena de valor del negocio y el valor que se le entrega al cliente.', True,
       'Es la reflexión de la clase 2: al digitalizar se automatizan tareas, se reducen errores y costos, se decide con datos en tiempo real y puede aparecer un producto o servicio nuevo.', C2),
]

ISO_MEJORA = [
    q('Según la ISO 9000:2015, la calidad es', [
        '*El grado en que un conjunto de características de un objeto cumple con las necesidades y expectativas del cliente y de otras partes interesadas',
        'Que el producto no tenga ningún defecto de fabricación', 'Lo que la empresa decide que es un buen producto', 'El precio que el cliente está dispuesto a pagar'],
        'Por eso la calidad no la define la empresa sino el cliente y las partes interesadas.', C3),
    q('¿Cuál de estos NO es uno de los 7 principios de gestión de la calidad?', [
        '*Reducción de personal', 'Enfoque al cliente', 'Toma de decisiones basada en la evidencia', 'Gestión de las relaciones'],
        'Los 7 principios: enfoque al cliente, liderazgo, compromiso de las personas, enfoque a procesos, mejora, toma de decisiones basada en la evidencia y gestión de las relaciones.', C3),
    q('La ISO 9001:2015 tiene 10 apartados; los requisitos que hay que cumplir (los «debe») están', [
        '*Del 4 (contexto de la organización) al 10 (mejora)', 'Del 1 (alcance) al 3 (términos y definiciones)', 'Solo en el 8 (operación)', 'En los anexos'],
        '1 Alcance, 2 Referencias normativas, 3 Términos y definiciones; después los aplicables: 4 Contexto, 5 Liderazgo, 6 Planificación, 7 Soporte, 8 Operación, 9 Evaluación del desempeño y 10 Mejora.', AI),
    q('El enfoque a procesos de la ISO 9001:2015 incorpora', [
        '*El ciclo PHVA (planificar, hacer, verificar, actuar) y el pensamiento basado en riesgos',
        'Solo la inspección del producto final', 'La certificación obligatoria de todos los proveedores', 'El modelado de procesos con BPMN'],
        'PHVA asegura que los procesos tengan recursos y se gestionen bien; el pensamiento basado en riesgos permite prever lo que podría desviar los resultados y poner controles preventivos.', C3),
    q('En el pensamiento basado en riesgos, un evento incierto que, si ocurre, tiene un efecto positivo en los objetivos del proceso es', [
        '*Un riesgo positivo u oportunidad', 'Un riesgo negativo o amenaza', 'Una no conformidad', 'Un indicador'],
        'Los riesgos se gestionan por su probabilidad de ocurrencia y su impacto: minimizar los negativos y aprovechar los positivos.', C3),
    q('El punto 4.1 de la ISO 9001:2015 (comprender la organización y su contexto) pide', [
        '*Determinar las cuestiones externas e internas pertinentes que pueden afectar los resultados del sistema de gestión de la calidad',
        'Medir la satisfacción del cliente cada mes', 'Nombrar un representante de la dirección', 'Documentar todos los procedimientos por escrito'],
        'Es nuevo en la versión 2015 y busca alinear la planificación estratégica con la del SGC; se puede usar FODA, PESTEL, las 5 fuerzas de Porter o la cadena de valor.', AI),
    q('¿Por qué una organización implementaría un sistema de gestión de la calidad?', [
        '*Para acceder a mercados y ventajas competitivas, porque a veces es requisito para ser proveedor, y para mejorar su desempeño',
        'Porque la ley lo exige a todas las empresas', 'Para no tener que medir sus procesos', 'Para eliminar el área de atención al cliente'],
        'Es una decisión estratégica. Además, se puede hacer mejora continua sin implementar un SGC.', C3),
    vf('Se puede hacer mejora continua sin implementar un sistema de gestión de la calidad.', True,
       'Lo dice la clase 3: la mejora continua no exige certificar; la ISO la ordena y la hace sistemática.', C3),
    q('Para que un plan de mejora continua tenga cabida en una organización alcanzan tres elementos:', [
        '*Una documentación oportuna, un sistema de medición y la participación de todos',
        'Un consultor externo, un software y un presupuesto grande', 'Una certificación, un auditor y un manual', 'Un líder, un plazo y una sanción'],
        'Sin comunicación transversal queda en un intento aislado; sin indicadores no se sabe si mejoró; sin participación de todas las áreas la calidad no es transversal.', AC),
    q('En el ciclo PDCA, ¿en qué etapa se aplican los cambios a escala pequeña para medir su impacto sin cortar la operación?', [
        '*Hacer (Do)', 'Planificar (Plan)', 'Verificar (Check)', 'Actuar (Act)'],
        'Plan: objetivos, indicadores y problemas. Do: se prueba a pequeña escala. Check: se miden los resultados contra los objetivos. Act: se ajusta, se documenta y, si funcionó, se aplica a mayor escala.', AC),
    q('Para planear la mejora de un proceso hace falta', [
        '*Saber cómo estamos (As Is), cómo queremos estar (To Be), qué cambiar, elegir la estrategia, las actividades y los recursos',
        'Comprar primero el sistema informático', 'Reemplazar al responsable del proceso', 'Certificar la ISO 9001'],
        'Es el plan del ciclo de mejora de la clase 3: relevar el proceso actual, fijar el objetivo de mejora y recién ahí definir cambios, actividades y recursos.', C3),
    q('Elegido el proceso a mejorar, para modelar su estructura se identifican', [
        '*El cliente, el producto o servicio que entrega, los proveedores y las entradas que cada uno aporta',
        'Solo las tareas del proceso', 'Los empleados y sus sueldos', 'Los indicadores financieros de la empresa'],
        'Proveedores → entradas → proceso → producto o servicio → cliente, mirando el mapa de procesos. En el TPI se arma como SIPOC.', C3),
]

# ═════════════════════════ UNIDAD 2 ═════════════════════════
SELECCION = [
    q('Para seleccionar el proceso a mejorar se tiene en cuenta', [
        '*Las necesidades estratégicas, el FODA, los problemas que la organización quiere resolver, el cliente y el producto o servicio',
        'Solo el proceso que tenga más empleados', 'El proceso que sea más fácil de automatizar', 'El que proponga el área de sistemas'],
        'Se elige el proceso que permita satisfacer requerimientos del cliente y alcanzar los objetivos organizacionales, mirando el mapa de procesos.', D1),
    q('Según el artículo sobre criterios de selección, los dos criterios que se recomiendan en cualquier condición son', [
        '*El impacto en los objetivos estratégicos y la repercusión en el cliente',
        'El costo del proceso y la cantidad de empleados', 'La antigüedad del proceso y su documentación', 'La facilidad de medir y de tercerizar'],
        'Además, según las necesidades de la organización: el impacto a corto plazo, la variabilidad y la repetitividad. Con eso se arma la matriz de los «procesos Diana».', ACR),
    q('¿Por qué hace falta un orden para mejorar los procesos?', [
        '*Porque los recursos (personas y tiempo) son finitos: no se pueden mejorar todos a la vez',
        'Porque la ISO prohíbe mejorar más de un proceso por año', 'Porque los procesos de apoyo no se pueden mejorar', 'Porque primero hay que tercerizar'],
        'Lo plantea el artículo: el objetivo es mejorar todos, pero con recursos limitados hay que fijar criterios para decidir por cuál empezar.', ACR),
    q('Al analizar el proceso seleccionado, la revisión de efectividad y eficiencia busca', [
        '*Cuellos de botella, redundancias, actividades innecesarias, los recursos usados y el valor creado',
        'Solo el costo de los insumos', 'Qué empleados trabajan menos', 'La opinión de la competencia'],
        'El análisis también evalúa la calidad (si cumple los requisitos del cliente, en las salidas y en las entradas), la productividad y la información que el proceso aporta para decidir.', D1),
    q('¿Qué aspectos se analizan en un proceso?', [
        '*Marco estratégico, marco regulatorio, ambiente de trabajo, RRHH, documentos e información, IT e integración con otros procesos',
        'Solo las tareas y su duración', 'Únicamente el software que usa', 'La cantidad de reuniones del área'],
        'Son los aspectos de la clase 1 de la U2; cada uno tiene su apunte (control, marco regulatorio, puesto y rol).', D1),
    q('Los objetivos GENERALES de la mejora', [
        '*Responden qué beneficios tendrá la empresa: son una declaración estratégica, de alto nivel',
        'Responden qué cambia en cada tarea del proceso', 'Son siempre un número con un plazo', 'Los define el operario del proceso'],
        'Surgen del análisis estratégico (competitividad, cliente, mercado, eficiencia). Los ESPECÍFICOS son operativos, se refieren a los cambios del proceso y deben ser SMART y medibles.', D1),
    q('«Alcanzar el 99 % de exactitud en las liquidaciones a los prestadores» es un objetivo', [
        '*Específico del proceso (SMART)', 'General de la organización', 'Estratégico de la visión', 'De marco regulatorio'],
        'Es del ejemplo de la obra social de la clase: concreto y medible. «Mejorar la relación con los afiliados» sería un objetivo general.', D1),
    q('La seguridad de un proceso se logra', [
        '*Diseñándolo con los riesgos de sus actividades en cuenta y con las acciones para mitigarlos o evitarlos',
        'Contratando un seguro para la empresa', 'Agregando controles al final, cuando ya funciona', 'Restringiendo el acceso al edificio'],
        'Pasos: evaluar los riesgos, implementar actividades de control (validaciones, revisión de documentación, aprobación de transacciones) y sistemas de información y comunicación.', D1),
    vf('El análisis de procesos es la base para la digitalización: permite rediseñar los procesos con tecnología y automatización inteligente.', True,
       'Lo dice la clase 1 de la U2, entre los beneficios del análisis (reducción de costos, menos tiempo de ciclo, más calidad y satisfacción del cliente).', D1),
]

CONTROL = [
    q('El control interno de un proceso, según el apunte (de la SIGEN)', [
        '*Está integrado a las tareas del proceso y da una garantía razonable, no total, de que se cumplan los objetivos',
        'Es un conjunto de mecanismos burocráticos que se agregan al final', 'Da seguridad total contra errores y fraudes', 'Lo hace solo el área de auditoría'],
        'Es un medio y no un fin; lo llevan a cabo personas de todos los niveles; solo aporta seguridad razonable.', ACO),
    q('Los objetivos que busca garantizar el control son', [
        '*Eficacia y eficiencia de las operaciones, confiabilidad de la información financiera y cumplimiento de leyes, reglamentos y políticas',
        'Aumentar las ventas, reducir personal y bajar impuestos', 'Certificar ISO, exportar y crecer', 'Automatizar, digitalizar y tercerizar'],
        'Son las tres categorías de objetivos del marco de control.', ACO),
    q('¿Cuáles son los cinco componentes del marco integrado de control?', [
        '*Ambiente de control, evaluación de riesgos, actividades de control, información y comunicación, y supervisión',
        'Planificar, hacer, verificar, actuar y documentar', 'Proveedores, entradas, proceso, salidas y clientes', 'Misión, visión, estrategia, objetivos y metas'],
        'No es un proceso en serie: cualquier componente influye en cualquier otro.', ACO),
    q('El ambiente de control', [
        '*Refleja la actitud de la dirección y el espíritu ético respecto del control, y es la base de los otros componentes',
        'Es el lugar físico donde trabaja el personal', 'Es el software de auditoría', 'Es la lista de riesgos del proceso'],
        'Sus factores: filosofía y estilo de la dirección, estructura y manuales, integridad y valores, asignación de responsabilidades, documentación de políticas y, si corresponde, comités de auditoría.', ACO),
    q('Un reglamento interno de trabajo, para tener fuerza legal obligatoria', [
        '*Tiene que convenirse con la representación de los trabajadores, formularse por escrito, publicarse y difundirse',
        'Alcanza con que lo firme el dueño', 'Tiene que aprobarlo la ISO', 'Solo tiene que estar en el manual de calidad'],
        'Es un conjunto de normas explícitas para el desempeño (productividad, calidad, ambiente y medidas disciplinarias).', AMR),
    q('En el marco regulatorio de un proceso, la legislación', [
        '*Es toda ley, decreto o reglamentación sancionada por el Estado u organismos de regulación, de carácter y acceso público',
        'Son las costumbres del grupo de trabajo', 'Son las reglas de negocio que define cada área', 'Es el manual de funciones del puesto'],
        'Hay que indicar la autoridad que la genera y la que regula, el artículo y las sanciones, para tener clara la responsabilidad legal.', AMR),
    q('¿Cuál es una característica de las normas formales de una empresa?', [
        '*Ser consistentes: la misma sanción para el mismo incidente, sin importar quién lo cometió',
        'Ser secretas para evitar conflictos', 'Cambiar según la persona', 'No tener relación con los objetivos laborales'],
        'Además: ser justas, conocidas por todos, relacionadas con los objetivos, expresar los valores de la empresa y que se sepan de antemano las consecuencias de violarlas.', AMR),
    q('La diferencia entre puesto y rol es que', [
        '*El puesto es la posición en la organización con sus tareas; el rol es el papel que esa persona cumple dentro de un proceso',
        'El rol es más importante que el puesto', 'El puesto se define por proceso y el rol por departamento', 'Son sinónimos'],
        'Ejemplo del apunte: quien ocupa el puesto de Gerente de compras tiene, en el proceso de compras, el rol de autorizador de las órdenes de compra.', APR),
    q('El perfil de puesto', [
        '*Reúne los requisitos y cualidades exigidos para el puesto: estudios, experiencia, funciones, conocimientos y aptitudes',
        'Es la foto del empleado en el legajo', 'Es el sueldo asignado al puesto', 'Es la lista de roles de un proceso'],
        'Sirve para capacitar, evaluar, definir la retribución y como base de los manuales de procesos.', APR),
]

INDICADORES = [
    q('Eficacia y eficiencia: ¿cuál es la diferencia?', [
        '*Eficacia es lograr los resultados esperados; eficiencia, usar bien los recursos para lograrlos',
        'Eficacia es usar pocos recursos; eficiencia, lograr el resultado', 'Son lo mismo', 'La eficacia se mide en dinero y la eficiencia en tiempo'],
        'Eficacia: resultados obtenidos vs. deseados. Eficiencia: oportuno uso de los recursos. La mejora busca procesos eficaces, eficientes y adaptables.', D2),
    q('«980 piezas buenas cada 1000 producidas (98 % de conformidad)» es un indicador de', [
        '*Calidad', 'Productividad', 'Capacidad', 'Rentabilidad'],
        'Calidad: salidas sin defectos sobre el total. Capacidad: cuánto se puede producir en un tiempo. Productividad: salidas sobre recursos usados.', D2),
    q('Se invirtieron $ 500.000 y se ganaron $ 20.000. El indicador de rentabilidad es', [
        '*4 %', '10 %', '25 %', '40 %'],
        'Rentabilidad = ganancia / inversión = 20.000 / 500.000 = 4 %. (El de beneficio es ganancia / ventas.)', D2),
    q('Se vendieron $ 200.000 con un beneficio de $ 20.000. El indicador de beneficio es', [
        '*10 %', '4 %', '20 %', '1 %'],
        'Beneficio = ganancia / ventas totales = 20.000 / 200.000 = 10 %.', D2),
    q('Un trabajador coloca 20 m² de piso por hora y otro 17 m². Eso compara', [
        '*La productividad', 'La calidad', 'La rentabilidad', 'La competitividad'],
        'Productividad: salidas generadas por un trabajo sobre los recursos usados (acá, horas de trabajo).', D2),
    q('Los indicadores enfocados en el cliente (mediciones del resultado) son, por ejemplo', [
        '*Pedidos devueltos por fallas, reclamos de posventa y reclamos por demoras de entrega',
        'Tiempos de producción y costo de mano de obra', 'Cumplimiento de los proveedores y calidad de los insumos', 'Cantidad de empleados por área'],
        'Hay tres grupos: del resultado (cliente), del proceso (actividades: tiempos, costos, reprocesos) y de los insumos (proveedores).', D2),
    q('¿Cuándo hay que medir un proceso en el ciclo de mejora?', [
        '*En el análisis (antes de planear) y en la prueba de la mejora (para comprobar los cambios)',
        'Solo al final del año', 'Solo cuando hay un reclamo', 'Nunca: lo que importa es el cambio'],
        '«Lo que no se puede medir no se puede mejorar ni controlar». Los indicadores son un medio, no un fin.', D2),
    q('¿Cuál de estas es una característica que debe tener un indicador?', [
        '*Ser relevante, entendible, basado en información confiable y verificable',
        'Medir todo lo que pasa en el proceso', 'Ser secreto para los operarios', 'Cambiar de fórmula cada mes'],
        '«No se puede medir TODO»: tiene que ser relevante, sin ambigüedades, preciso, documentado y asociado a hechos reales de lugar y tiempo.', D2),
    q('Para definir un indicador hay que indicar', [
        '*Nombre, objetivo, fórmula, responsable, frecuencia de medición, valor de referencia y fuente de datos',
        'Solo el nombre y el valor actual', 'El software donde se calcula', 'El sueldo del responsable'],
        'Es la ficha del indicador de la clase 2 de la U2; en el TPI se usa en la matriz «Resultados de la mejora» (indicador y valor ideal).', D2),
    vf('Los indicadores de proceso (KPI) permiten armar un dashboard o cuadro de mando con la información del proceso.', True,
       'Además dan información de cada etapa, más certeza para decidir, eficiencia y transparencia.', D2),
]

# ═════════════════════════ UNIDAD 3 ═════════════════════════
MODELOS = [
    q('El ciclo PDCA fue popularizado por', [
        '*W. Edwards Deming', 'Michael Porter', 'Taiichi Ohno', 'Philip Kotler'],
        'Por eso se lo llama también ciclo de Deming. Es uno de los principios de la ISO 9001 y el motor de Kaizen.', MM),
    q('En el ejemplo de la universidad con PDCA, probar la guía nueva en una sola comisión corresponde a', [
        '*Do (hacer)', 'Plan (planificar)', 'Check (verificar)', 'Act (actuar)'],
        'Plan: detectar la dificultad y planificar una guía más clara. Do: probarla en una comisión. Check: ver que mejora el rendimiento. Act: aplicarla en todas.', MM),
    q('Lean es una filosofía que', [
        '*Mejora los procesos eliminando desperdicios y enfocándose en lo que agrega valor al cliente; nació en Toyota',
        'Reduce la variabilidad con estadística para llegar a casi cero defectos', 'Evalúa a la organización con un modelo europeo de excelencia', 'Propone grandes cambios de una sola vez'],
        'Principios: identificar el valor, mapear la cadena de valor, eliminar desperdicios, flujo continuo, sistema pull y mejora continua (Kaizen).', MM),
    q('En Lean, muda, mura y muri son', [
        '*Desperdicio, desequilibrio (variabilidad) y sobrecarga',
        'Planificar, hacer y verificar', 'Cliente, proceso y proveedor', 'Calidad, costo y tiempo'],
        'Muda: actividades que consumen recursos y no agregan valor. Mura: fluctuaciones en la carga o la demanda. Muri: exigir más de lo que se puede.', MM),
    q('Un docente debe corregir 200 parciales en 48 horas además de dar clases: hay errores y fatiga. En Lean eso es', [
        '*Muri (sobrecarga)', 'Muda (desperdicio)', 'Mura (desequilibrio)', 'Kaizen'],
        'Es el ejemplo de la clase. La solución Lean: distribuir la carga, extender plazos, criterios claros y herramientas de apoyo.', MM),
    q('Kaizen significa', [
        '*«Cambio para mejorar»: mejora continua con pequeños cambios diarios y la participación de todos',
        'Reingeniería radical de todos los procesos', 'Producción justo a tiempo', 'Control estadístico de la calidad'],
        'Principios: siempre se puede mejorar, participan todos, pequeños cambios con gran impacto (sin grandes inversiones), buscar causas raíz, eliminar desperdicios y estandarizar lo que funciona.', MM),
    q('Six Sigma busca', [
        '*Reducir la variabilidad y los defectos, con datos y análisis estadístico, para lograr procesos predecibles',
        'Eliminar los siete desperdicios con tarjetas Kanban', 'Autoevaluarse para ganar un premio europeo', 'Tercerizar los procesos que no son clave'],
        'Para mejorar procesos existentes usa DMAIC.', MM),
    q('Las etapas del método DMAIC de Six Sigma son', [
        '*Definir, medir, analizar, mejorar y controlar', 'Diseñar, modelar, automatizar, implementar y cerrar',
        'Definir, mapear, actuar, integrar y comunicar', 'Planificar, hacer, verificar y actuar'],
        'Define (el problema y lo que quiere el cliente), Measure (datos), Analyze (causas raíz), Improve (soluciones), Control (sostener la mejora).', MM),
    q('El modelo EFQM (versión 2020) se organiza en tres bloques:', [
        '*Dirección, ejecución y resultados', 'Plan, do y check', 'Personas, procesos y tecnología', 'Estrategia, táctica y operación'],
        'Dirección: propósito, visión, estrategia, cultura y liderazgo. Ejecución: cómo crea valor, impulsa la transformación y gestiona el desempeño. Resultados: percepción de los grupos de interés y rendimiento.', MM),
    q('¿Para qué sirve el modelo EFQM?', [
        '*Para autoevaluarse, identificar puntos fuertes y áreas de mejora, compararse con líderes y optar a reconocimientos',
        'Para certificar el sistema de gestión de la calidad como la ISO 9001', 'Para calcular el costo de los procesos', 'Para modelar procesos con BPMN'],
        'Es un modelo de excelencia creado en Europa en 1991 por la Fundación Europea para la Gestión de la Calidad.', MM),
    q('¿Qué modelo usarías para atacar el abandono en los primeros años de una carrera, con datos por cohorte, materia y grupo para encontrar las causas?', [
        '*Six Sigma (DMAIC)', 'Kaizen', 'Lean (muri)', 'EFQM'],
        'Es el ejemplo de la clase: definir el problema, medir con datos, analizar (más riesgo en quienes trabajan y cursan de noche), mejorar (módulos flexibles, tutorías) y controlar la retención.', MM),
]

INNOVACION = [
    q('La innovación es', [
        '*La creación e implantación de cambios significativos en un producto, un proceso, el marketing o el modelo de negocio para mejorar los resultados',
        'Cualquier idea nueva, aunque no se aplique', 'Comprar la última tecnología', 'Copiar lo que hace la competencia'],
        'Requiere beneficio en el mercado, diferencias significativas y sostenibilidad en el tiempo.', IN),
    q('¿Cuál de estas NO es una buena práctica de mejora?', [
        '*Agregar controles y pasos para que todo quede aprobado por varias áreas',
        'Simplificar', 'Estandarizar y documentar', 'Fortalecer el equipo de proceso (empowerment)'],
        'Las buenas prácticas: simplificar, estandarizar y documentar, revisar las reglas de negocio, redefinir la relación con el cliente, fortalecer el equipo, reducir costos y tiempos, aumentar rentabilidad y capacidad, e innovar con IT.', IN),
    q('Los cuatro tipos de innovación según dónde impacta son', [
        '*De producto o servicio, de procesos, de marketing y organizacional', 'Incremental, de costos, de calidad y de precio',
        'Interna, externa, pública y privada', 'Técnica, legal, contable y comercial'],
        'Y según el nivel: incremental, disruptiva, arquitectónica y radical.', IN),
    q('Los proyectos de mejora e innovación suelen fracasar por', [
        '*No definir el objetivo del cambio, no tener un plan que organice los esfuerzos y no hacer seguimiento',
        'Usar demasiados indicadores', 'Involucrar a todo el personal', 'Empezar con cambios chicos'],
        '«No existe un final en el camino hacia la excelencia, pero sí una meta.»', IN),
    q('El conjunto de procesos tecnológicos para recopilar, gestionar y analizar datos de la organización y generar información para la estrategia y las operaciones es', [
        '*Business Intelligence (BI)', 'Un ERP', 'Un CRM', 'Blockchain'],
        'BI es un factor estratégico: permite observar qué ocurre, comprender por qué, decidir qué camino seguir, colaborar en la ejecución y también predecir.', BI),
    q('Un ERP', [
        '*Es un sistema integral de gestión que modela y automatiza la mayoría de los procesos de la empresa e integra la información',
        'Es un sistema solo para la relación con los clientes', 'Es una herramienta de análisis de grandes volúmenes de datos', 'Es una red social interna'],
        'Ventajas: automatización, información en tiempo real, integración, ahorro. Limitaciones: costos del sistema, costos ocultos de adaptación y preparación de la empresa.', BI),
    q('Un CRM', [
        '*Gestiona la relación con los clientes (preventa, venta y posventa) usando la historia de cada cliente con la empresa',
        'Planifica todos los recursos de la empresa', 'Controla el inventario de materias primas', 'Es el tablero de mando de la dirección'],
        'Es un modelo de gestión basado en la satisfacción del cliente y un software que suele integrarse al ERP.', BI),
    q('La información para decisiones de dirección (conducción)', [
        '*Necesita mucha información externa y una elaboración nueva: no alcanza con juntar la información de cada sector',
        'Es la misma que la del nivel operativo, más detallada', 'Es solo información contable', 'Se produce con frecuencia y es repetitiva'],
        'La información de ejecución es de síntesis de los propios resultados, frecuente y repetitiva; la de decisiones ejecutivas (mandos medios) es más agregada y con algo de información externa.', BI),
    vf('Data mining es el conjunto de métodos y herramientas para recoger datos de todas las áreas del negocio y predecir tendencias y resultados.', True,
       'Es parte de la arquitectura de soluciones BI, junto con data analytics y data science (BI analiza el pasado; las técnicas predictivas, opciones a futuro).', BI),
]

MEJORA_TERC = [
    q('Antes de proponer cambios, ¿por qué hay que medir el estado actual del proceso?', [
        '*Para tener una línea de base: ninguna recomendación está completa sin conocer el rendimiento, los volúmenes y los costos actuales',
        'Porque lo pide la ley', 'Para elegir a quién despedir', 'No hace falta: alcanza con el proceso nuevo'],
        'El indicador medido hoy es el punto de partida de la mejora y la base para fijar las metas.', AM),
    q('El principal beneficio de documentar los procesos es', [
        '*Dar visibilidad: un entendimiento común y transparente de los procesos y las políticas de la empresa',
        'Cumplir con la AFIP', 'Que los procesos no cambien nunca más', 'Reemplazar a los responsables'],
        'Con una cultura de documentación y transparencia, cada mejora incremental suma y la ventaja competitiva se vuelve sostenible.', AM),
    q('Business Process Outsourcing (BPO) es', [
        '*Externalizar parte o todo un proceso de negocio en un proveedor de servicios, en general para bajar costos y concentrarse en lo central',
        'Automatizar un proceso con un ERP', 'Comprar una empresa proveedora', 'Mejorar un proceso con Six Sigma'],
        'Suelen tercerizarse procesos no críticos: atención al cliente (contact center), sueldos, contabilidad, tecnología.', AT),
    q('En el outsourcing, a diferencia de la contratación externa común', [
        '*La organización cede al proveedor el control de los procesos necesarios para prestar el servicio',
        'La organización controla cada detalle de la actividad', 'El proveedor trabaja gratis', 'No hay contrato'],
        'En la contratación externa la empresa mantiene injerencia en todos los detalles; en el outsourcing, no.', AT),
    q('El outsourcing en el que el servicio se presta en las instalaciones de la empresa que lo contrata es', [
        '*In-house', 'Off-site', 'Offshoring', 'Co-sourcing'],
        'Off-site: en las instalaciones del proveedor. Offshoring (deslocalización): con terceros en países de menor costo. Co-sourcing: el proveedor agrega valor, como compartir riesgos. Colaborativo: usar capacidad ociosa para terceros.', AT),
    q('¿Cuál es una desventaja del outsourcing?', [
        '*Genera poca lealtad hacia la organización a la que se presta el servicio',
        'Permite concentrarse en las áreas clave', 'Abarata los costos de producción', 'Reduce las tareas rutinarias'],
        'Otras: puede fomentar irregularidades en la contratación y elimina puestos en el país de origen con la deslocalización; además, incumplimientos de plazos y disputas legales.', AT),
    q('Outsourcing total significa', [
        '*Transferir al contratista equipos, personal, redes, operaciones y responsabilidades administrativas',
        'Tercerizar todos los procesos de la empresa', 'Contratar un proveedor en otro país', 'Compartir los riesgos con el proveedor'],
        'En el parcial solo se transfieren algunos de esos elementos.', AT),
    q('En el TPI, el «Esquema de IT · soporte a la mejora» es', [
        '*El gráfico que muestra la tecnología que soporta la mejora: sistemas, dispositivos, usuarios y cómo se conectan',
        'El organigrama del área de sistemas', 'El cronograma de implementación', 'La lista de indicadores de la mejora'],
        'Es el punto 4 de la etapa 3 (matriz y documento): objetivos generales y específicos, impacto de la tecnología, descripción integral de la propuesta y la infraestructura de IT con su diagrama.', TPI),
]

TEMAS = {
    'gmp-unidad-1': [
        ('Desafíos, estrategia y FODA', 'Misión, visión y estrategia, estrategias competitivas, ventaja competitiva, FODA, CAME y objetivos SMART.', ESTRATEGIA),
        ('Arquitectura basada en procesos y cadena de valor', 'Qué es un proceso, arquitectura empresarial, mapa de procesos, cadena de valor y gestión por procesos.', PROCESOS),
        ('Calidad, ISO 9001:2015 y ciclo de mejora', 'Calidad, los 7 principios, la estructura de la norma, PHVA, riesgos y el ciclo de mejora.', ISO_MEJORA),
    ],
    'gmp-unidad-2': [
        ('Selección y análisis del proceso', 'Criterios para elegir el proceso, aspectos a analizar, seguridad y objetivos generales y específicos.', SELECCION),
        ('Control, marco regulatorio y roles', 'Componentes del control, legislación, normas y reglamento interno, puesto, perfil y rol.', CONTROL),
        ('Indicadores de proceso', 'Eficacia y eficiencia, tipos de indicadores con sus cuentas, qué medir, cuándo y cómo definirlos.', INDICADORES),
    ],
    'gmp-unidad-3': [
        ('Modelos de mejora', 'PDCA, Lean (muda, mura y muri), Kaizen, Six Sigma (DMAIC) y EFQM, con los ejemplos de la universidad.', MODELOS),
        ('Innovación e IT en los negocios', 'Innovación y buenas prácticas de mejora, BI, ERP, CRM e información para las decisiones.', INNOVACION),
        ('La mejora y los procesos tercerizados', 'Línea de base y documentación, outsourcing (BPO): tipos, ventajas y desventajas, y el esquema de IT del TPI.', MEJORA_TERC),
    ],
}

TITULOS = {
    'gmp-unidad-1': ('Mejora de Procesos · Unidad 1', 'Estrategia, procesos, cadena de valor, ISO 9001:2015 y ciclo de mejora, con el porqué.', 'u1', 'Unidad 1'),
    'gmp-unidad-2': ('Mejora de Procesos · Unidad 2', 'Selección y análisis del proceso, control, marco regulatorio, roles e indicadores, con el porqué.', 'u2', 'Unidad 2'),
    'gmp-unidad-3': ('Mejora de Procesos · Unidad 3', 'Modelos de mejora, innovación, BI, ERP, CRM y tercerización, con el porqué.', 'u3', 'Unidad 3'),
}


def armar():
    qs = {}
    for nombre, temas in TEMAS.items():
        t, d, _, _ = TITULOS[nombre]
        qs[nombre] = dict(titulo=t, descripcion=d, secciones=[dict(titulo=a, descripcion=b, preguntas=ps) for a, b, ps in temas])
    return qs


def documento(q, cual):
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Gestión de la Mejora de Procesos · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'Preguntas armadas con las clases y los apuntes de la cátedra, con la respuesta y por qué')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span><span class="chip">\d+ de práctica</span>', '', doc)
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir. Al costado de cada una dice de dónde sale; las marcadas «Práctica» son ejercicios armados con el mismo estilo.',
                      'La materia no tiene parciales: se aprueba con el TPI. Estas preguntas sirven para repasar la teoría que se usa en las matrices y en las exposiciones. Al costado de cada una dice de qué clase o apunte sale.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con el material de la unidad; las cuentas de los indicadores se rehicieron una por una.')
    return doc, n


def comprobar(qs):
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                assert len({o for o, _ in p['op']}) == len(p['op']), p['en'][:60]
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    qs = armar()
    comprobar(qs)
    for nombre, q in qs.items():
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, (t, _, carpeta, cual) in TITULOS.items():
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, carpeta, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Mejora de Procesos · Banco de preguntas de la {cual}', f'Mejora de Procesos · Banco de preguntas de la {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
