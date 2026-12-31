#!/usr/bin/env python3
"""Gestión Industrial de la Producción (GIP): los quiz de los tres parciales y sus bancos en PDF.

Arma, desde una sola lista de preguntas por parcial:
- quiz/gip-1er-parcial.json   U1 Sistemas de planificación y control gerenciales y U2 Gestión de stocks.
- quiz/gip-2do-parcial.json   U3 Planeamiento y control de la producción, fabricación y JIT, y U4 Mantenimiento.
- quiz/gip-3er-parcial.json   U5 Calidad e ISO 9000, U6 Logística y U7 Industria 4.0 (y 5.0, redes industriales).
- material/gestion-industrial/p1, p2 y p3/teorico/banco-de-preguntas.pdf (con --pdf).

De dónde sale: las nueve de opción múltiple del 2º parcial de 2025 (4K1), las preguntas que se tomaron en otros años
(las pasaron quienes rindieron, de memoria; acá van en opción múltiple) y el caso de análisis que dio la cátedra para el
1º parcial. Las marcadas «Práctica» son preguntas armadas con los resúmenes de la materia.

Desde la raíz:
  python3 herramientas/quiz/gip_quiz.py           (los quiz)
  python3 herramientas/quiz/gip_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'gestion-industrial')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, vf, PRAC  # noqa: E402

P25 = '2º parcial 2025 (4K1)'
MEM = 'Se tomó en parciales de otros años · en opción múltiple'
CASO = 'Caso de análisis de la cátedra para el 1º parcial'


def hoja(en, ops, ex):
    """las del parcial 2025, con las opciones en el orden de la hoja (a a e): «todas» y «ninguna correcta» van al final"""
    return aco._q('una', en, ops, ex, P25)

# ═════════════════════════ 1º PARCIAL ═════════════════════════
GESTION = [
    una('Enunciar características del sistema de control de gestión: ¿cuál de estas NO es una de ellas?', [
        'Definición de objetivos claros', 'Planificación de las acciones', 'Establecimiento de parámetros de control',
        '*Registro de todas las transacciones contables del período'],
        'Las características son: objetivos claros, planificación de acciones, parámetros de control, evaluación de resultados y toma de decisiones con los datos. '
        'Registrar transacciones es lo que hacen los sistemas transaccionales.', MEM),
    una('El control de gestión es', [
        '*Un proceso que mide y evalúa los objetivos que fija la dirección, para tener información para decidir',
        'El registro contable que piden los organismos de recaudación', 'La inspección de los productos terminados',
        'Un sistema transaccional que recolecta datos de cada operación'],
        'Su objetivo es coordinar las áreas y generar información adecuada para la toma de decisiones: permite saber si se tiene éxito o no.', PRAC),
    una('La información que necesita la gerencia para decidir es', [
        '*Resumida, histórica, basada en datos transaccionales, personalizada y mostrada como indicadores',
        'Detallada, operación por operación, tal como la registran los sistemas transaccionales',
        'Solo la de la contabilidad patrimonial', 'La que pide la AFIP para liquidar impuestos'],
        'La información contable que se genera en cada operación no alcanza: hay que agregarla y resumirla (sistemas verticales).', PRAC),
    una('En el modelo de regulación de procesos, los sistemas transaccionales son ___ a la organización y los de toma de decisiones son ___.', [
        '*horizontales · verticales', 'verticales · horizontales', 'externos · internos', 'estratégicos · operativos'],
        'Los procesos (y sus sistemas transaccionales) atraviesan las áreas en forma horizontal; la información para decidir sube en forma vertical.', PRAC),
    una('Un indicador que relaciona la cantidad de producto realizado con la cantidad de producto previsto es de', [
        '*Efectividad', 'Eficiencia', 'Condición', 'Productividad'],
        'Efectividad: grado de cumplimiento de los objetivos (realizado / previsto). Eficiencia: aprovechamiento de los recursos. '
        'Productividad: producto obtenido / recursos (materia prima) usados.', PRAC),
    una('La productividad de un proceso es la relación entre', [
        '*La cantidad de productos obtenida y los recursos utilizados', 'El valor real del atributo y el esperado',
        'El recurso desperdiciado y el utilizado', 'Lo realizado y lo previsto'],
        'Productividad = producto realizado / materia prima (o recursos) usada. Valor real / esperado es eficacia; realizado / previsto, efectividad.', PRAC),
    una('Un indicador de gestión debe tener todas estas características, salvo', [
        'Objetivo específico y medible en un período', 'Unidad de medida definida', 'Ser comparable y tener un rango de aceptación',
        '*Ser distinto en cada área, para que no se pueda comparar'],
        'Se piden: objetivo específico, unidad de medida, comparable, con base en información histórica, presentado en porcentaje y con rango de aceptación.', PRAC),
    una('¿Para qué se utilizan los tableros de control de gestión?', [
        '*Para transformar la misión y la estrategia en indicadores y objetivos operativos y seguirlos en una interfaz visual',
        'Para registrar las ventas diarias', 'Para programar la carga de máquina', 'Para valuar el inventario'],
        'Muestran los indicadores (en porcentajes y gráficos) para monitorear el rendimiento y decidir a tiempo.', MEM),
    una('En los métodos de control de gestión, ¿cómo circulan las decisiones y la información?', [
        '*Las decisiones bajan del nivel directivo a los operativos y la información sube de los operativos a los directivos',
        'Las decisiones suben y la información baja', 'Las dos circulan solo en el nivel táctico', 'Las dos bajan desde la dirección'],
        'Los objetivos se fijan arriba y se comunican hacia abajo; los datos para decidir se generan abajo y suben.', PRAC),
    una('Según el horizonte de planeamiento, un plan de alrededor de 5 años es de', [
        '*Mediano plazo', 'Largo plazo', 'Corto plazo', 'Programación diaria'],
        'Largo plazo: 10 a 20 años; mediano: alrededor de 5; corto: de unos meses a un año (el más detallado).', MEM),
    una('La librería Bookland quiere ampliar sus ventas un 20 % en los próximos 5 años. Su horizonte de planeamiento es', [
        '*De mediano plazo: la meta se parte en planes anuales y el primer año se programa en detalle',
        'De largo plazo: 10 a 20 años', 'De corto plazo: se resuelve con la programación diaria', 'No hace falta planificar'],
        'Cinco años es mediano plazo. Se definen el objetivo (en infinitivo), las estrategias, los recursos y tiempos, y los indicadores para controlar.', CASO),
    una('El plan día a día con recursos y tiempos asignados se llama ___ y su valorización monetaria, ___.', [
        '*programa · presupuesto', 'presupuesto · programa', 'meta · estrategia', 'plan maestro · costo estándar'],
        'El programa baja el plan al día a día, con sus recursos y tiempos; el presupuesto es ese programa expresado en dinero.', PRAC),
    una('El presupuesto integrado se construye', [
        '*De abajo hacia arriba: cada jefe de área arma el de su sector y se integra hasta la gerencia general',
        'De arriba hacia abajo: lo arma la gerencia y lo reparte', 'Solo con los datos del área de finanzas', 'Una vez por década'],
        'Confección descentralizada e integración. Lo que se agrega para imprevistos (según el análisis de riesgo) es la previsión.', PRAC),
    una('En la administración por objetivos', [
        '*Cada jefe fija con sus subordinados (no más de ocho) objetivos claros y medibles y controla el avance en puntos de control',
        'Los objetivos los fija la gerencia sin consultar', 'No se usan indicadores', 'Se aplica igual en cualquier organización'],
        'Depende mucho del jefe y requiere tareas comparables; funciona bien donde se puede medir la productividad individual (servicios, software).', PRAC),
    una('El costeo basado en actividades (ABC) propone', [
        '*Asignar los costos a las actividades que se realizan (guiadas por inductores o «cost drivers») y no directamente a los productos',
        'Asignar todos los costos a los productos en proporción a la mano de obra', 'Eliminar la contabilidad de costos', 'Clasificar los ítems del stock en A, B y C'],
        'Las actividades positivas agregan valor; las negativas (de soporte) conviene reducirlas o eliminarlas. No confundir con la clasificación ABC del stock.', PRAC),
    una('Funciones de Ingeniería de Producto: ¿cuál le corresponde?', [
        '*Especificar el producto (planos, materiales, relación conjunto-componente, costo estándar) y verificarlo contra los estándares de calidad',
        'Seleccionar la maquinaria y su distribución en la planta', 'Proveer los insumos en el tiempo planificado', 'Hacer el mantenimiento de la planta'],
        'Seleccionar máquinas y su lay-out es de Ingeniería Industrial; proveer insumos, de Logística; el mantenimiento, de Ingeniería de Fabricación.', MEM),
    una('En el área de fabricación, ¿quién responde a «cómo hacer» el proceso productivo (estudio de métodos, medición del trabajo, hojas de ruta)?', [
        '*Ingeniería Industrial', 'Ingeniería de Producto', 'Planeamiento y Control de la Producción', 'Control de Calidad'],
        'Ingeniería Industrial también selecciona la maquinaria y su distribución en la planta.', PRAC),
    una('Hasta fines de los 80 muchas empresas se gestionaban con la «mentalidad de silos». Eso significa que', [
        '*Cada gerente decidía con los datos de su área, sin integrarse con las demás',
        'Toda la información estaba en un data warehouse', 'Se gestionaba por procesos', 'Las áreas compartían todos sus datos'],
        'Después vino la visión de procesos y los sistemas totalmente integrados (FIIS), con el data warehouse como base.', PRAC),
    una('Según Inmon, un data warehouse es una colección de datos', [
        '*Temática, integrada, no volátil y variable en el tiempo, para apoyar la toma de decisiones',
        'Transaccional y actualizada en cada operación', 'Departamental y con datos resumidos de una sola unidad de negocio', 'Que reemplaza al ERP'],
        'Los datamarts son subconjuntos para unidades de negocio; pueden depender del warehouse o ser independientes.', PRAC),
    una('Diseñar primero los datamarts de cada unidad de negocio y después el warehouse central es el enfoque', [
        '*Bottom-up', 'Top-down', 'Pull', 'JIT'],
        'Top-down diseña primero el warehouse corporativo y después los datamarts.', PRAC),
]

STOCKS = [
    una('¿Qué es la gestión de stock?', [
        '*Organizar en forma dinámica el flujo de ítems del almacén para tener lo justo, en el momento adecuado y al menor costo',
        'Hacer una fotografía de las existencias actuales del depósito', 'Comprar siempre la mayor cantidad posible para tener descuentos',
        'Vender los productos terminados'],
        'La «fotografía» (cantidad, características y ubicación de cada ítem) es el control de stock. La gestión busca el balance entre tener stock y minimizarlo.', MEM),
    una('Componentes del costo de la gestión de compra (K): ¿cuál NO es uno de ellos?', [
        'Sueldos del personal de compras y activadores', 'Gastos de comunicaciones', 'Inspección y trámites administrativos',
        '*Los intereses del capital inmovilizado en el stock'],
        'Los intereses del capital inmovilizado son un costo de almacenamiento. K es fijo por cada compra: C<sub>adq</sub> = K × D / q.', MEM),
    una('El costo de almacenamiento incluye', [
        '*El capital inmovilizado, el riesgo de obsolescencia y los costos operativos del almacén (mantenimiento, impuestos, alquiler, seguros)',
        'Los sueldos del personal de compras', 'Las comunicaciones con los proveedores', 'La inspección del material recibido'],
        'Suele ser un 20 a 40 % del valor almacenado (P): C<sub>alm</sub> = P × q × b / 2. Lo demás es costo de la gestión de compra.', MEM),
    una('Al aumentar la cantidad q de cada compra, el costo de adquisición ___ y el de almacenamiento ___.', [
        '*baja · sube', 'sube · baja', 'baja · baja', 'sube · sube'],
        'C<sub>adq</sub> = K·D/q es una curva asintótica; C<sub>alm</sub> = P·q·b/2 crece en forma lineal. El mínimo del costo total es el lote económico.', PRAC),
    una('El lote económico de compra es la cantidad que', [
        '*Minimiza el costo total de las existencias: donde se equilibran el costo de adquisición y el de almacenamiento',
        'Maximiza los descuentos del proveedor', 'Iguala el stock de seguridad', 'Se pide en cada revisión periódica'],
        'Se obtiene derivando el CTE respecto de q e igualando a cero.', PRAC),
    una('¿Para qué sirven los métodos de control de inventario?', [
        '*Para decidir cuándo y cuánto pedir sin quedarse sin stock ni acumular de más',
        'Para valuar el stock a fin de año', 'Para clasificar los ítems por su valor', 'Para medir la calidad de los insumos'],
        'Varían en la cantidad a pedir y en el momento: cantidades fijas y fechas variables, o cantidades variables y fechas fijas.', MEM),
    una('En el método de cantidades fijas y fechas variables', [
        '*Se pide siempre el lote económico cuando el stock llega al punto de pedido (el stock de protección)',
        'Se revisa el stock cada cierto período y se pide lo que falta', 'No hay stock de protección', 'Se pide todos los días lo vendido'],
        'sp = H + c × d (H factor de riesgo, c consumo diario, d demora del proveedor).', MEM),
    una('En el método de cantidades variables y fechas fijas, la cantidad a pedir es', [
        '*q = c (Sp + d + p) − (S remanente + S pendiente de provisión)', 'Siempre el lote económico', 'q = H + c × d', 'q = K × D / q'],
        'Se revisa cada p días; si lo que hay más lo que está por llegar supera lo que se consumirá, no se pide. Se prefiere para demanda variable y alto valor.', PRAC),
    una('Bookland vende 5 libros por día, pide cada 15 días y el proveedor tarda 12 días (2 más si se atrasa). ¿Qué método de control de inventario conviene?', [
        '*Cantidades variables y fechas fijas', 'Cantidades fijas y fechas variables', 'Lote económico con punto de pedido variable', 'Ninguno: no hace falta stock'],
        'Pide cada 15 días (fecha fija) con demanda constante: en cada revisión se calcula cuánto pedir.', CASO),
    una('Con los datos de Bookland (5 libros por día, 12 días de entrega y 2 de atraso), el stock de protección sp = H + c × d es', [
        '*70 libros', '60 libros', '10 libros', '145 libros'],
        'H = 2 × 5 = 10; c × d = 5 × 12 = 60; sp = 70. Ese es el punto de pedido. En cada revisión: q = 5 (2 + 12 + 15) − existencias = 145 − existencias.', CASO),
    una('Un indicador de productividad para la librería Bookland podría ser', [
        '*Libros vendidos en el mes / horas de atención de la tienda en el mes', 'Libros vendidos / libros previstos', 'Cantidad de proveedores',
        'Días de atraso del proveedor'],
        'Productividad = lo obtenido / los recursos usados. Vendidos / previstos es un indicador de efectividad.', CASO),
    una('El stock que se mantiene para responder a la demanda mientras se espera la llegada de nuevos insumos es el stock', [
        '*De tránsito', 'De especulación', 'Estacional', 'De pulmón'],
        'Especulación: anticipando cambios de precios. Estacional: variaciones previsibles. Pulmón: entre etapas de producción.', PRAC),
    una('Sobrestimar la demanda en la previsión (previsión por exceso) lleva a', [
        '*Costos de almacenamiento y financiación altos, deterioro, obsolescencia o robo',
        'Pérdida de clientes por no cumplir los pedidos', 'Menor capital inmovilizado', 'Más rotación de stock'],
        'La previsión por defecto (subestimar) es la que hace perder clientes.', PRAC),
    una('La rotación de stock es', [
        '*El número de veces que un artículo se vende, se retira y se cobra en un período',
        'El tiempo que tarda el proveedor en entregar', 'La cantidad promedio en el almacén', 'El orden en que se despachan los ítems'],
        'Alta rotación: menos capital inmovilizado y obsolescencia, pero más riesgo de rotura de stock y más costos de pedido.', PRAC),
    una('El stock medio se calcula como', [
        '*El promedio entre el stock máximo y el mínimo del período', 'El stock máximo menos el de protección', 'El consumo anual dividido 12', 'El lote económico por 2'],
        'Depende de la política de compra y de los períodos de revisión.', PRAC),
    una('Clasificación ABC del stock: concepto', [
        '*Ordenar los ítems por su valor de consumo anual: pocos ítems (A) concentran la mayor parte del valor y merecen más control',
        'Asignar los costos indirectos a las actividades', 'Ordenar los ítems por fecha de ingreso', 'Clasificar a los proveedores por calidad'],
        'Es el principio de Pareto: A ≈ 20 % de los ítems y 80 % del valor; B ≈ 30 % y 15 %; C ≈ 50 % y 5 %.', MEM),
    una('Para construir el diagrama ABC, el valor de cada ítem que se ordena de mayor a menor es', [
        '*Consumo anual × precio unitario', 'Solo el precio unitario', 'Solo la cantidad en stock', 'La cantidad de proveedores del ítem'],
        'Después se calculan los porcentajes acumulados del valor y de los ítems, se fijan los cortes y se grafica la curva.', MEM),
    una('En la clasificación ABC, los ítems de clase A llevan', [
        '*Control estricto: inventario permanente, revisión frecuente y pronóstico cuidado',
        'Control simple: lotes grandes y pocos pedidos', 'Ningún control', 'El mismo control que los C'],
        'En el TP de la cátedra, la política de los A es cantidades variables, períodos fijos, sin stock de seguridad y con stock máximo.', MEM),
    una('Valuación de inventarios: con precios en alza, el método que da el costo de las salidas más bajo es', [
        '*FIFO (primero entrado, primero salido)', 'LIFO (último entrado, primero salido)', 'PPP (precio promedio ponderado)', 'Los tres dan lo mismo'],
        'FIFO saca primero lo más viejo (más barato) y el stock queda a precios nuevos. LIFO, al revés. PPP queda en el medio.', PRAC),
    una('Stock inicial 100 u a $10; se compran 200 u a $12; salen 250 u. Por PPP, el costo de lo que sale es', [
        '*$ 2.833,33', '$ 2.800', '$ 2.900', '$ 3.000'],
        'Precio promedio = (1.000 + 2.400) / 300 = 11,33; 250 × 11,33 = 2.833,33. FIFO daría 2.800 y LIFO 2.900.', PRAC),
]

# ═════════════════════════ 2º PARCIAL ═════════════════════════
PYCP = [
    hoja('La estructura de producto define', [
        'los materiales que componen un producto', 'la secuencia de fabricación', 'los procesos necesarios para lograr la fabricación y despacho de una unidad de producto terminado',
        '*todas correctas', 'ninguna correcta'],
        'De la estructura de producto salen los materiales (la estructura propiamente dicha) y la secuencia de fabricación; es la primera base de datos de la información de fabricación.'),
    hoja('El Plan maestro de Producción', [
        'es la entrada del sistema de planeamiento de los Requerimientos de materiales', 'es la entrada del sistema de planeamiento de fabricación',
        'es el reflejo de la cantidad de ítems a fabricar determinados por la gerencia para una determinada fecha', '*todas correctas', 'ninguna correcta'],
        'El PMP dice qué, cuánto y para cuándo; sus salidas son las entradas del PRM1 (materiales) y del PRM2 (fabricación).'),
    hoja('La división de un lote en proceso de producción para que la operación siguiente sea efectuada por más de una máquina se denomina', [
        'traslapado', '*segmentado', 'asignación de prioridades a las operaciones de manufactura', 'todas correctas', 'ninguna correcta'],
        'Traslapado es mandar partes del lote a la operación siguiente antes de terminar todo el lote.'),
    hoja('El sistema de Planeamiento de los Requerimientos de Fabricación realiza', [
        '*el planeamiento de capacidad de la planta', 'la carga de máquina', 'el balance de línea', 'todas correctas', 'ninguna correcta'],
        'El PRMan (PRM2) calcula la capacidad necesaria según el tiempo de recorrido. La carga de máquina es de la POM y el balance de línea, de fabricación.'),
    hoja('Determinar la posibilidad de poseer la materia prima para satisfacer las órdenes planeadas por el Plan Maestro de Producción es una función de', [
        'stock', 'logística', '*el sistema de planeamiento de los requerimientos de materiales', 'todas correctas', 'ninguna correcta'],
        'El PRMat (MRP I) calcula la materia prima con el despiece, asigna lo que hay y pide a compras lo que falta.'),
    hoja('Las técnicas de planeamiento «hacia adelante» y «hacia atrás», son técnicas de', [
        'cálculo de capacidad finita', '*cálculo de capacidad infinita', 'carga de máquina', 'todas correctas', 'ninguna correcta'],
        'Son los dos métodos de capacidad infinita. Hacia atrás parte de la fecha de entrega (contratos); hacia adelante, de una fecha de inicio.'),
    hoja('La calendarización de las operaciones es una salida del subsistema', [
        'planeamiento de requerimientos de fabricación', 'lanzamiento de ordenes de manufactura', '*programación de las ordenes de manufactura', 'todas correctas', 'ninguna correcta'],
        'La POM hace la carga de máquina; su resultado es el calendario de operaciones (CAL).'),
    hoja('El balance de línea pretende', [
        'distribuir el trabajo según la antigüedad de los operarios', 'utilizar toda la mano de obra de la empresa', '*disminuir los tiempos muertos', 'todas correctas', 'ninguna correcta'],
        'Busca el armado con la menor cantidad de gente posible, el mínimo tiempo muerto y la mejor distribución del trabajo.'),
    hoja('En una empresa donde se produce en serie, los encargados realizan el seguimiento de la producción mediante', [
        'la hoja de operaciones', 'la hoja de ruta', 'el kanban de producción', 'todas correctas', '*ninguna correcta'],
        'En serie, el operario usa la hoja de operaciones y el supervisor, la sumaria de hojas de operaciones (hoja de proceso). La hoja de ruta es de la fabricación por lote.'),
    una('El tiempo de recorrido (TR) de un lote se calcula como', [
        '*TC1 + TPM + Tu × n + TC2 + TT', 'TPM + Tu', 'Tu × n', 'TC1 + TC2'],
        'Cola antes de procesar, preparación de máquina, tiempo unitario por n piezas, cola esperando ser retirado y transporte al puesto siguiente.', MEM),
    una('¿De dónde obtiene la información el subsistema MRP I (PRMat)?', [
        '*Del PMP y de las bases de estructura de producto, secuencia de fabricación, materias primas, materiales y stock',
        'Solo de las ventas del día', 'Del control de trabajos en proceso', 'Del balance de línea'],
        'Con eso arma las órdenes de producción planeadas (OP) y asigna o pide los materiales.', MEM),
    una('¿Qué información produce el MRP I (PRMat)?', [
        '*Las órdenes de producción planeadas (OP) con sus materiales asignados y los pedidos de compra de lo que falta',
        'El calendario de operaciones (CAL)', 'La capacidad necesaria por centro de trabajo', 'Los documentos de trabajo para el operario'],
        'El CAL es de la POM; la capacidad, del PRMan; los documentos, del LOFyDT.', MEM),
    una('La cantidad a fabricar en el PMP es', [
        '*CF = PDF + DF − ED − PC', 'CF = PDF − DF + ED + PC', 'CF = DF − PC', 'CF = PDF × DF'],
        'Pronóstico de demanda futura + demanda en firme − existencia disponible − producción en curso.', PRAC),
    una('El PRMat clasifica como demanda dependiente', [
        '*A la de materias primas y componentes que forman parte del proceso productivo', 'A la de producto terminado', 'A la de repuestos para clientes', 'A toda la demanda'],
        'La de producto terminado es independiente.', PRAC),
    una('Relación entre los subsistemas del PyCP: ¿cuál es correcta?', [
        '*El PMP informa qué, cuánto y cuándo al PRMat y al PRMan, y sus salidas (y las de la POM) vuelven al PMP para su control',
        'El LOFyDT define qué producir y se lo pasa al PMP', 'El CTP arma las órdenes de producción', 'La POM calcula los materiales'],
        'Después el LOFyDT lanza las órdenes a fabricación con sus documentos, y el CTP informa el avance a Calidad y al PMP.', MEM),
    una('El control de trabajos en proceso (CTP) envía la información', [
        '*A Calidad y al PMP', 'Solo a compras', 'A los proveedores', 'Al balance de línea'],
        'Es la interfaz entre lo que pasa en manufactura y la programación; con esos datos el PMP toma acciones correctivas.', PRAC),
    una('Planeamiento hacia atrás: ¿dónde se suele usar?', [
        '*En industrias que venden por contrato, donde la fecha límite es inamovible', 'En la industria automotriz sin fecha límite estricta',
        'En empresas sin órdenes de producción', 'Solo en servicios'],
        'Parte de la fecha de terminación y calcula hacia atrás la de inicio; la holgura es el tiempo entre hoy y ese inicio.', PRAC),
    una('Objetivos y características del PyCP: ¿cuál es un objetivo?', [
        '*Satisfacer al cliente en cantidad y plazo al menor costo, optimizando los recursos', 'Tener mucho stock para no parar nunca',
        'Fabricar sin pronósticos', 'Reemplazar a la estructura de producto'],
        'También: asegurar la materia prima, fijar las cantidades por período y mantener cero stocks (el stock oculta problemas).', MEM),
]

FABRICACION = [
    una('Actividades fundamentales de fabricación: ¿cuál es una?', [
        '*Montaje final', 'Selección de proveedores', 'Estudio de mercado', 'Contabilidad de costos'],
        'Son: fabricación de elementos, submontajes, montaje final y servicio y reparación.', MEM),
    una('En la fabricación por lote, los documentos son', [
        '*La operación unitaria (para el operario) y la hoja de ruta (para el supervisor)',
        'La hoja de operaciones y la sumaria de hojas de operaciones', 'Solo el kanban', 'El calendario de operaciones y el PMP'],
        'La hoja de operaciones y la sumaria son de la fabricación en serie.', PRAC),
    una('La fabricación por lote se caracteriza por una distribución física', [
        '*Funcional: las máquinas no siguen un orden secuencial', 'En línea: los puestos están en secuencia', 'Fija: el producto no se mueve', 'Celular'],
        'En serie, los puestos están en secuencia (líneas de producción).', PRAC),
    una('Una línea en la que solo hay operaciones de ensamblaje es una línea de', [
        '*Montaje', 'Fabricación', 'Proceso', 'Recorrido'],
        'En las de fabricación se modifican las características del elemento en cada operación.', PRAC),
    una('Elementos internos de Justo a Tiempo: ¿cuál NO lo es?', [
        'Eliminación de improductividades', 'Calidad en la fuente', 'Carga de máquina uniforme', '*Compra JIT a un solo proveedor'],
        'Son 7 elementos: 6 internos (también operaciones coincidentes, tiempo mínimo de preparación y control de operaciones eslabonadas) y 1 externo, la compra JIT a un solo proveedor.', MEM),
    una('Los tres pilares del JIT son', [
        '*Equilibrio y flujo adecuado, calidad en la fuente y participación de los empleados', 'Stock de seguridad, lote económico y punto de pedido',
        'CAD, CAM y CIM', 'Kanban de transporte, de producción y de compra'],
        '«Hacerlo bien la primera vez» es la calidad en la fuente.', PRAC),
    una('El sistema de control de producción en Justo a Tiempo es', [
        '*El Kanban: un sistema «pull» con dos tarjetas (de transporte y de producción)', 'El MRP I', 'El calendario de operaciones', 'Un sistema «push» con stock entre fases'],
        'Cada proceso le pide al anterior solo lo que consumió; el Kanban de producción es la orden para reponer.', MEM),
    una('En el Kanban, la tarjeta que se usa para pedir una nueva pieza al proceso anterior es', [
        '*El Kanban de producción', 'El Kanban de transporte', 'La hoja de ruta', 'La orden de compra'],
        'El de transporte sirve para pasar de un proceso al siguiente.', PRAC),
    una('¿Por qué el JIT es difícil de aplicar en Argentina?', [
        '*Porque necesita proveedores confiables y estabilidad, y acá la inflación, las trabas a las importaciones y el transporte hacen incierto el abastecimiento',
        'Porque está prohibido por ley', 'Porque no se puede usar Kanban con computadoras', 'Porque exige mucho stock de seguridad'],
        'Las empresas prefieren tener stock como protección y para cubrirse de subas de precios, lo contrario del JIT.', MEM),
    una('La tecnología que integra el diseño y la fabricación de líneas o fábricas totalmente computarizadas (manufactura flexible) es', [
        '*CIM', 'CAD', 'AGV', 'CAE'],
        'CAD diseña, CAE simula, CAM genera el programa para las máquinas, AGV son vehículos autoguiados.', PRAC),
]

MANTENIMIENTO = [
    una('Diferencia entre mantenimiento cíclico y periódico', [
        '*Los dos son preventivos: el periódico va por tiempo de calendario y el cíclico por uso (horas de marcha o unidades producidas)',
        'El cíclico es correctivo y el periódico, preventivo', 'El periódico se hace cuando la máquina se rompe', 'Son lo mismo'],
        'El preventivo se hace periódicamente, según un programa cíclico o según la necesidad verificada en las inspecciones.', MEM),
    una('Un indicador para evaluar el rendimiento del mantenimiento preventivo es', [
        '*Hs de mantenimiento correctivo / Hs de mantenimiento preventivo', 'Libros vendidos / horas de atención', 'CF = PDF + DF − ED − PC', 'Costo de adquisición / demanda'],
        'Si baja, el preventivo está evitando roturas. Otros: hs paradas por mantenimiento / hs de producción; costo real / costo estimado.', MEM),
    una('El mantenimiento que se debe hacer de inmediato ante una falla de una máquina crítica, sin poder programarlo, es el', [
        '*Correctivo a demanda (de emergencia)', 'Correctivo común', 'Preventivo periódico', 'Predictivo'],
        'El correctivo común soluciona fallas de equipos importantes o secundarios y se puede programar por prioridades.', PRAC),
    una('El mantenimiento predictivo', [
        '*Mide variables (vibraciones, temperatura, lubricante) para predecir cuándo conviene intervenir según el estado del equipo',
        'Cambia las piezas cada cierto tiempo, se usen o no', 'Espera a que la máquina se rompa', 'Es lo mismo que el correctivo común'],
        'Es el mantenimiento basado en la condición: produce grandes ahorros.', PRAC),
    una('La principal técnica para supervisar y diagnosticar maquinaria rotativa en el mantenimiento predictivo es', [
        '*El análisis de vibraciones', 'La termografía', 'El análisis de lubricantes', 'Los ultrasonidos'],
        'Las otras también son técnicas predictivas, pero la de vibraciones es la principal para máquinas rotativas.', PRAC),
    una('Las fuentes de información del mantenimiento preventivo son', [
        '*Los manuales de mantenimiento, las bases de conocimiento de los fabricantes y la experiencia', 'Solo las facturas de repuestos',
        'Los pronósticos de ventas', 'El calendario de operaciones'],
        'Además, el contador de uso de la máquina («odómetro») indica cuándo toca cada tarea.', PRAC),
    una('Objetivos de la gestión de mantenimiento: ¿cuál es uno?', [
        '*Preservar el capital invertido en los equipos y dar la máxima cantidad de horas de funcionamiento con confiabilidad y seguridad',
        'Reemplazar las máquinas todos los años', 'Eliminar el mantenimiento preventivo', 'Aumentar el stock de producto terminado'],
        'Y lograrlo de la forma más económica posible.', PRAC),
]

# ═════════════════════════ 3º PARCIAL ═════════════════════════
CALIDAD = [
    una('Concepto de calidad en la industria', [
        '*Aptitud para el uso: las características que hacen al producto apto para satisfacer las necesidades del cliente',
        'Que el producto sea el más caro del mercado', 'Que no haya ninguna inspección', 'Cumplir con el lote económico'],
        'Se construye con características de calidad (tecnológicas, psicológicas, de tiempo, contractuales, éticas) traducidas en parámetros.', MEM),
    una('Tipos de control de calidad según quién lo realiza', [
        '*Autocontrol (el propio operario capacitado) o inspección (un tercero contra un patrón)', 'Por atributos o por variables', 'Fija o volante', 'Empírica o estadística'],
        'Por atributos/variables es según lo que se mide; fija/volante, según el lugar; empíricos/estadísticos, según el método.', MEM),
    una('Los métodos estadísticos de control de calidad', [
        '*Buscan descubrir cuándo intervienen causas asignables y se aplican a grandes volúmenes, por atributos o por variables',
        'Se usan cuando la producción es artesanal o las pruebas son destructivas', 'Inspeccionan el 100 % de las piezas', 'No usan muestras'],
        'Los empíricos (100 % o parcial) son para volúmenes chicos, trabajo manual o pruebas destructivas.', PRAC),
    una('La inspección que se hace antes de una operación irreversible es la de', [
        '*Preparación', 'Recepción', 'Proceso', 'Final'],
        'Recepción: al entrar mercadería de otra empresa. Proceso: de un departamento a otro. Final: al terminar el producto.', PRAC),
    una('Frente al control tradicional, el monitoreo de procesos (control estadístico)', [
        '*Es interno al proceso, previene defectos y se orienta a la variación', 'Compara el producto con las especificaciones al final', 'Detecta defectos y tolera el derroche', 'Es externo al proceso'],
        'Controla pequeñas muestras en cantidades y frecuencias constantes para dar un juicio preventivo.', PRAC),
    una('Se dan un CAP (Cp) y un CPK: el CAP indica', [
        '*La precisión: compara la tolerancia (LTS − LTI) con la dispersión natural del proceso (6σ)', 'La exactitud: qué tan centrado está el proceso',
        'La cantidad de piezas producidas', 'El costo de la calidad'],
        'CAP > 1: todas las piezas buenas; < 1: hay defectuosas. No depende de dónde está el promedio.', MEM),
    una('Si un proceso tiene CAP = 1,4 y CPK = 0,8, quiere decir que', [
        '*Es capaz (la dispersión entra en la tolerancia) pero está descentrado: salen piezas fuera de tolerancia de un lado',
        'Es incapaz y está centrado', 'Todas las piezas son buenas', 'Hay que ampliar la tolerancia'],
        'CPK es el menor de (LTS − x̄)/3σ y (x̄ − LTI)/3σ: mide la exactitud. Hay que centrar el proceso.', MEM),
    una('En una carta de control, ¿qué indica una causa asignable?', [
        '*Un punto fuera de los límites, o 5 puntos seguidos de un mismo lado de la línea central o en un mismo sentido',
        'Que todos los puntos estén entre los límites sin patrones', 'Que haya menos de 4 puntos', 'Que la línea central esté en el medio'],
        'Si no hay señales, el proceso está bajo control estadístico (solo causas aleatorias). Un punto fuera se investiga, se elimina y se recalcula.', MEM),
    una('Para que una carta de control tenga sentido, ¿cuántos puntos se necesitan como mínimo?', [
        '*4', '1', '2', '20'],
        'Y 8 puntos para determinar una tendencia (5 seguidos en un mismo sentido indican tendencia).', PRAC),
    una('Las cartas de control de rangos usan, para los límites, los factores', [
        '*D3 y D4: LSC = D4 · R̄ y LIC = D3 · R̄', 'A2: LSC = X̄ + A2 · R̄', 'Cp y Cpk', 'K y P'],
        'La de promedios usa A2: X̄ ± A2 · R̄.', PRAC),
    una('Los costos de la calidad son', [
        '*De prevención, de evaluación, de fallas internas y de fallas externas', 'De adquisición y de almacenamiento', 'Fijos y variables', 'Directos e indirectos'],
        'Se los define como «el dinero gastado para obtener la calidad requerida».', MEM),
    una('Un ejemplo de costo de calidad por fallas internas es', [
        '*Reprocesar piezas defectuosas antes de entregarlas', 'Atender un reclamo de garantía', 'Capacitar al personal en calidad', 'Auditar a un proveedor'],
        'Garantías y reclamos son fallas externas; capacitar es prevención; auditar, evaluación.', MEM),
]

ISO = [
    una('La ISO 9000 sirve para', [
        '*Dar lineamientos para elegir con criterio cuál de las normas (9001, 9002, 9003) usar', 'Certificar el diseño, la producción, la instalación y la posventa',
        'Definir los términos de calidad', 'Dar los requisitos del sistema de calidad para la dirección'],
        'Los términos están en la ISO 8402; la certificación completa es la 9001; los requisitos para la dirección, la 9004.', MEM),
    una('La norma para una empresa que quiere asegurar por contrato la calidad del diseño, la producción, la instalación y el servicio posventa es la', [
        '*ISO 9001', 'ISO 9002', 'ISO 9003', 'ISO 9004'],
        'La 9002 abarca producción e instalación; la 9003, solo la inspección y los ensayos finales.', MEM),
    una('La ISO 9004 sirve para', [
        '*Que la dirección tenga la seguridad de que la empresa produce con calidad: da los requisitos del sistema de calidad',
        'Certificar solo la inspección y los ensayos finales', 'Definir términos', 'Elegir cuál norma usar'],
        'El camino lógico es armar el sistema de calidad según la 9004 y después certificar la 9001, 9002 o 9003.', MEM),
    una('Una empresa de testing quiere implementar una ISO 9000. ¿Cuál le recomendaría certificar?', [
        '*La ISO 9003, que abarca la inspección y los ensayos finales', 'La ISO 8402', 'La ISO 9001, porque es la única que existe', 'Ninguna'],
        'Primero el sistema de calidad según la 9004 y después la 9003. (Desde la versión 2000, la 9002 y la 9003 quedaron dentro de la 9001.)', MEM),
    una('Calibración (requisito de las ISO 9000): ¿qué se pide?', [
        '*Que los equipos de medición y ensayo se controlen y calibren periódicamente, con una incertidumbre compatible con el ensayo',
        'Que las máquinas de producción se cambien cada año', 'Que se calibren solo cuando se rompen', 'Nada: no es un requisito'],
        'Si el instrumento mide mal, todo el control de calidad pierde valor.', MEM),
    una('Según las ISO 9000, el sistema de calidad se debe documentar en', [
        '*El manual de la calidad, con la política, los objetivos y el plan para lograrlos', 'El calendario de operaciones', 'El plan maestro de producción', 'El tablero de control'],
        'La dirección define por escrito la política de la calidad y nombra un representante con autoridad para mantener el sistema.', PRAC),
    una('Para la ISO 9000, ¿qué significa «sistema de la calidad»?', [
        '*Un conjunto de elementos (manual, procedimientos de inspección y ensayo, instrucciones, capacitación, registros) que funcionan juntos',
        'Un software de control estadístico', 'Una sola inspección final', 'El área de control de calidad'],
        'La norma fija requisitos mínimos; cada empresa define su propio sistema según sus características.', PRAC),
    vf('Las normas ISO 9000 definen cómo debe ser el sistema de calidad de cada empresa, paso a paso.', False,
       'No: fijan requisitos mínimos; dentro de ellos, cada empresa define su propio sistema según sus características.', PRAC),
]

LOGISTICA = [
    una('Logística: concepto', [
        '*Las actividades de planeamiento, implementación y control del flujo eficiente de materiales, productos e información (aprovisionamiento y distribución)',
        'Solo el transporte de los productos terminados', 'La inspección de los materiales', 'La programación de la carga de máquina'],
        'La logística de aprovisionamiento va de los proveedores a la fábrica; la de distribución, de la fábrica a los centros de distribución y clientes.', MEM),
    una('Los objetivos de la logística son', [
        '*Maximizar el nivel de servicio (satisfacción del cliente) y minimizar el costo de gestión', 'Tener el máximo stock posible',
        'Fabricar en serie', 'Eliminar los proveedores'],
        'La función logística debe dar el nivel de servicio adecuado con el menor costo posible.', MEM),
    una('Un indicador de logística podría ser', [
        '*Pedidos entregados completos y a tiempo / pedidos totales × 100 (nivel de servicio)', 'Hs de mantenimiento correctivo / preventivo',
        'Cp = (LTS − LTI) / 6σ', 'Libros vendidos / horas de atención'],
        'Mide el primer objetivo de la logística; se acompaña con el costo logístico / ventas.', MEM),
    una('Los costos de movimiento, transporte y almacenamiento de materiales y productos representan, según los estudios', [
        '*Entre el 10 % y el 30 % de las ventas netas', 'Menos del 1 % de las ventas', 'Más del 80 % de las ventas', 'Lo mismo que el costo de la materia prima'],
        'Por eso la logística es una fuente de ventaja competitiva.', PRAC),
    una('La secuencia de pasos intermedios para trasladar el producto del productor al consumidor final es', [
        '*El canal de distribución', 'La red de comunicación industrial', 'El calendario de operaciones', 'La estructura de producto'],
        'Los intermediarios (distribuidores, mayoristas) forman la red de distribución.', PRAC),
    una('El soporte de todas las operaciones de logística es', [
        '*El Sistema de Información Logístico (SIL), manual o informático, con GIS y seguimiento satelital (AVL)', 'El MRP I', 'El Kanban', 'La ISO 9003'],
        'Su objetivo es dar información para la toma de decisiones.', PRAC),
]

I40 = [
    una('Industria 4.0: concepto', [
        '*Digitalizar los procesos productivos con sensores y sistemas interconectados (IoT) para que la fábrica tome decisiones con datos en tiempo real',
        'Usar máquinas a vapor', 'La producción en masa con cinta transportadora', 'Automatizar con el primer PLC'],
        'Vapor: 1ª revolución; producción en masa y electricidad: 2ª; electrónica, informática y PLC: 3ª. El concepto 4.0 lo planteó el gobierno alemán en 2010.', MEM),
    una('Beneficios de la Industria 4.0: ¿cuál es uno?', [
        '*Mantenimiento predictivo y gestión remota', 'Más stock en el almacén', 'Menos datos para analizar', 'Eliminar la ciberseguridad'],
        'También: eficiencia operativa, flexibilidad, personalización de productos, nuevos productos, servicios y puestos.', MEM),
    una('Tecnologías de la Industria 4.0: ¿cuál es una?', [
        '*Internet de las cosas industrial (IIoT)', 'La máquina a vapor', 'El telar mecánico', 'El balance de línea'],
        'Otras: big data, cloud, ciberseguridad, robótica colaborativa, simulación y gemelos digitales, manufactura aditiva, realidad aumentada.', MEM),
    una('Herramienta de la Industria 4.0 que permite probar cambios operativos en forma virtual, con una copia digital en tiempo real de un activo', [
        '*El gemelo digital (simulación)', 'La manufactura aditiva', 'El AGV', 'El Kanban'],
        'Se testea el cambio sin parar la línea física.', MEM),
    una('La manufactura aditiva (impresión 3D) se usa para', [
        '*Repuestos a demanda y productos personalizados sin moldes', 'Inspeccionar piezas con cámaras', 'Transportar materiales dentro de la planta', 'Proteger las redes'],
        'Agrega material capa por capa en lugar de sacar material (mecanizado sustractivo).', MEM),
    una('Para qué sirve el SCADA', [
        '*Supervisar y gestionar procesos a gran escala desde una interfaz central (monitoreo remoto, adquisición de datos)',
        'Gestionar las finanzas y los recursos humanos', 'Controlar una sola máquina con lógica programada', 'Medir la temperatura de un motor'],
        'Gestionar toda la empresa es del ERP; controlar una máquina, del PLC; medir, de los sensores (IoT).', MEM),
    una('El sistema que gestiona la ejecución de la producción en tiempo real y hace de puente entre la planta y la gestión es el', [
        '*MES', 'ERP', 'PLC', 'SCADA'],
        'El ERP integra toda la organización (finanzas, compras, ventas, RR. HH.) y planifica a largo plazo.', MEM),
    una('El PLC es', [
        '*Un controlador lógico programable que controla una máquina o proceso en tiempo real', 'Un sistema de gestión integral de la empresa',
        'Una red de sensores', 'Un protocolo de comunicación'],
        'Está en el nivel de control, junto con el SCADA y el DCS.', MEM),
    una('¿Qué es el nivel de campo en la pirámide de comunicación industrial?', [
        '*El nivel de los sensores y actuadores, en contacto con el proceso, en tiempo real y con baja latencia', 'El nivel del ERP', 'El nivel de los PLC y SCADA',
        'El nivel de la gerencia'],
        'Arriba están el nivel de control (PLC, SCADA, DCS) y el de información (MES, ERP).', MEM),
    una('¿Qué es dark analytics?', [
        '*Analizar los «datos oscuros» que la empresa guarda pero no usa (imágenes, video, audio, registros) para sacarles información útil',
        'Apagar las luces de la planta para ahorrar energía', 'Un tipo de robot colaborativo', 'Un protocolo de red industrial'],
        'Es una de las tecnologías que se nombran para la Industria 5.0, junto con la computación de borde, la nanotecnología y los cobots.', MEM),
    una('Eventos detectables por los sensores de un compresor de amoníaco: ¿cuál NO es uno?', [
        'Presión de succión o de descarga fuera de rango', 'Vibraciones anormales en los rodamientos', 'Fuga de amoníaco', '*El nivel de ventas del mes'],
        'También temperatura de descarga alta, nivel o presión de aceite bajos, sobrecorriente del motor y horas de marcha.', MEM),
    una('La diferencia principal de la Industria 5.0 con la 4.0 es que', [
        '*Pone al ser humano en el centro: colaboración entre personas y máquinas, sostenibilidad y calidad de vida',
        'Elimina toda la tecnología digital', 'Reemplaza a todos los trabajadores con robots', 'Vuelve a la producción en masa'],
        'La 4.0 se enfocó en digitalizar y conectar; la 5.0 aprovecha esas tecnologías con foco en las personas. Concepto de la Comisión Europea (2021).', PRAC),
    una('En la «servitización» (Machine as a Service), el fabricante', [
        '*Cobra por hora de trabajo útil y se hace cargo de mantener la máquina operativa', 'Vende la máquina y se desentiende', 'Alquila la planta entera', 'Regala la máquina'],
        'Baja la inversión inicial (CAPEX) del cliente industrial.', PRAC),
    una('En la estructura de conexión en estrella de una red industrial', [
        '*Cada nodo se conecta a un hub o switch: tiene mayor fiabilidad', 'Todos los dispositivos comparten un solo canal', 'Hay una jerarquía de estrellas', 'Los equipos se conectan de a dos'],
        'Bus: un solo canal (Profibus); árbol: jerarquía de estrellas; punto a punto: simple y poco escalable.', PRAC),
]

TEMAS = {
    'gip-1er-parcial': [
        ('Control de gestión, planificación y sistemas integrados', 'Unidad 1: control de gestión, indicadores, planificación, presupuesto, costeo ABC, área de fabricación y data warehouse.', GESTION),
        ('Gestión de stocks', 'Unidad 2: costos de compra y almacenamiento, lote económico, métodos de control de inventario, clasificación ABC y valuación.', STOCKS),
    ],
    'gip-2do-parcial': [
        ('Planeamiento y control de la producción', 'Unidad 3: PMP, MRP I y II, capacidad, programación, lanzamiento y control. Las nueve del parcial de 2025.', PYCP),
        ('Fabricación y Justo a Tiempo', 'Métodos de fabricación, líneas, balance, tecnologías y JIT con Kanban.', FABRICACION),
        ('Mantenimiento', 'Unidad 4: tipos de mantenimiento, fuentes de información e indicadores.', MANTENIMIENTO),
    ],
    'gip-3er-parcial': [
        ('Calidad y control estadístico', 'Unidad 5: calidad, inspección, control estadístico, capacidad de proceso, cartas de control y costos de la calidad.', CALIDAD),
        ('Normas ISO 9000', 'Unidad 5: las normas de la serie y el sistema de calidad.', ISO),
        ('Logística', 'Unidad 6: concepto, objetivos, canales, costos e indicadores.', LOGISTICA),
        ('Industria 4.0 y 5.0', 'Unidad 7: tecnologías, pirámide de automatización y redes industriales, Industria 5.0.', I40),
    ],
}

TITULOS = {
    'gip-1er-parcial': ('Gestión Industrial · 1º parcial', 'Control de gestión, planificación y gestión de stocks, con el porqué.', 'p1', '1º parcial'),
    'gip-2do-parcial': ('Gestión Industrial · 2º parcial', 'Planeamiento y control de la producción, fabricación, JIT y mantenimiento, con el porqué.', 'p2', '2º parcial'),
    'gip-3er-parcial': ('Gestión Industrial · 3º parcial', 'Calidad, ISO 9000, logística e Industria 4.0, con el porqué.', 'p3', '3º parcial'),
}


def armar():
    qs = {}
    for nombre, temas in TEMAS.items():
        t, d, _, _ = TITULOS[nombre]
        qs[nombre] = dict(titulo=t, descripcion=d, secciones=[dict(titulo=a, descripcion=b, preguntas=ps) for a, b, ps in temas])
    return qs


def documento(q, cual):
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Gestión Industrial de la Producción · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'Las preguntas de los parciales y de práctica, con la respuesta y por qué')
    doc = doc.replace('del campus y de parciales', 'de parciales y de práctica')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están las de opción múltiple del 2º parcial de 2025, las que se tomaron en otros años (pasadas a opción múltiple) y las del caso de análisis de la cátedra, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con los resúmenes de la materia; las cuentas (stock de protección, valuación) se rehicieron una por una.')
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con los resúmenes.')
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
            pags = aco.html_a_pdf(doc, destino, f'Gestión Industrial · Banco de preguntas del {cual}', f'Gestión Industrial · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
