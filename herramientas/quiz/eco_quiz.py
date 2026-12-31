#!/usr/bin/env python3
"""Economía (ECO): los quiz de los tres parciales y sus bancos en PDF.

Arma, desde una sola lista de preguntas por parcial:
- quiz/eco-1er-parcial.json   Microeconomía: conceptos básicos, demanda y oferta, producción y costos, mercados.
- quiz/eco-2do-parcial.json   Economía de la empresa: costos y costeo, capital de la empresa, proyecto de inversión y
                              los temas de las exposiciones (sustentabilidad).
- quiz/eco-3er-parcial.json   Macroeconomía: renta nacional, sector público, sector externo, sector financiero e inflación.
- quiz/eco-final.json         Los tres juntos (el final es oral, un tema de cada parcial).
- material/economia/p1, p2 y p3/teorico/banco-de-preguntas.pdf (con --pdf).

De dónde sale: las revisiones del 1º parcial de microeconomía del aula virtual (2023) y del parcial de macroeconomía
(2021), el teórico de macroeconomía en formulario (2023), los cuestionarios de las exposiciones (2023), el 1º parcial del
aula virtual de 2021 y las preguntas de opción múltiple de los parciales escritos de macroeconomía (2016 y 2023) y de
economía de la empresa (2010), el parcial de práctica del Classroom, las preguntas de repaso que dio la cátedra y lo que
se tomó en los temas A a D del 1º parcial escrito. Sin la nota ni los puntajes; las repetidas, una sola vez. Las marcadas
«Práctica» son preguntas armadas con el resumen y las clases de la cátedra. Donde la clave estaba mal (el monopsonio es
una limitación «de hecho»; la sustentabilidad sí involucra el triple impacto) va la correcta.

Desde la raíz:
  python3 herramientas/quiz/eco_quiz.py           (los quiz)
  python3 herramientas/quiz/eco_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'economia')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, varias, vf, PRAC  # noqa: E402

AV23 = '1º parcial de microeconomía · aula virtual 2023'
AV21 = '1º parcial · aula virtual 2021'
EXPO = 'Cuestionarios de las exposiciones · aula virtual 2023'
MAC21 = 'Parcial de macroeconomía · aula virtual 2021'
FORM = 'Teórico de macroeconomía · formulario 2023'
CLS = 'Parcial de práctica · Classroom'
CLS2 = 'Parcial de práctica de la Unidad 2 · Classroom'
REP = 'Preguntas de repaso de la cátedra'
TEM = '1º parcial escrito · temas A a D'
E16 = '2º parcial escrito (macroeconomía) · 2016'
E2306 = '2º parcial escrito (macroeconomía) · 02/06/2023'
E2311 = '2º parcial escrito (macroeconomía) · 06/11/2023'
E2010 = 'Parcial de economía de la empresa · 2010'

# ═════════════════════════ 1º PARCIAL · MICROECONOMÍA ═════════════════════════
CONCEPTOS = [
    una('Sobre la Economía como ciencia se puede afirmar que...', [
        '*Se ocupa de la asignación eficiente de la riqueza y se funda en el principio de escasez',
        'Se centra en el análisis de los costos marginales, los que se utilizan para elegir las necesidades del consumidor a satisfacer',
        'Se ocupa de determinar las necesidades a satisfacer con los recursos ilimitados a los que tienen acceso',
        'Se ocupa de establecer y aplicar sanciones para lograr conductas consideradas positivas para la sociedad'],
        'Los recursos son escasos y las necesidades, ilimitadas: la economía estudia cómo asignarlos de la mejor manera. Las sanciones son cosa del derecho.', AV23),
    una('La economía es una ciencia social que estudia', [
        '*Conductas humanas que realizan actores racionales para administrar recursos escasos',
        'Como administrar recursos ilimitados para satisfacer las demandas básicas de la sociedad',
        'El proceso de toma de decisión de sus actores mediante modelos complejos',
        'Políticas macroeconómicas sobre necesidades limitadas de los consumidores'],
        'Es social porque estudia conductas humanas, y el punto de partida es la escasez: si los recursos fueran ilimitados no habría problema económico.', AV23),
    una('La definición de Economía, se refiere a:', [
        'Recursos ilimitados, para satisfacer necesidades ilimitadas', 'Recursos limitados para satisfacer necesidades limitadas',
        '*Recursos limitados para satisfacer necesidades ilimitadas', 'Ninguna de las anteriores'],
        'Es el principio de escasez: recursos limitados (escasos) frente a necesidades que no se terminan nunca.', AV21),
    una('Todo sistema económico debe tratar de dar respuesta, entre otras, a una de las siguientes cuestiones:', [
        'Quiénes deben producir los bienes y servicios', '*Cómo deben producirse estos', 'Cuándo deben producirse', 'En qué lugar deben producirse', 'Ninguna de las anteriores'],
        'Las tres preguntas básicas de todo sistema económico: qué y cuánto producir, cómo producir y para quién producir.', AV21),
    una('Un ejemplo de problema macroeconómico es el análisis de:', [
        'Las preferencias de los consumidores', 'La fijación de los precios de los servicios públicos', '*Los determinantes del consumo global',
        'Los determinantes del desempleo en la industria automotriz'],
        'La macroeconomía estudia los agregados de todo el país (consumo global, PBI, inflación, desempleo total). Un consumidor, un precio o una industria son temas de la microeconomía.', AV21),
    una('Las necesidades pueden definirse como...', [
        'Carencias colectivas y públicas solamente', 'Carencias objetivas que se resuelven por el transcurso del tiempo', 'Carencias de tipo biológico e individual',
        '*Sensación de carencia subjetiva que puede ser individual o social'],
        'Es una sensación de carencia (o de apetencia) unida al deseo de satisfacerla. Es subjetiva y puede ser individual (comer) o social (seguridad, educación).', AV23),
    una('¿Cuál de las siguientes NO es una característica de las necesidades?', [
        'Son ilimitadas', 'Se sienten de manera diferente según la persona', '*Se satisfacen con un número determinado de bienes', 'Cambian con el lugar y la época'],
        'La misma necesidad se puede satisfacer de muchas maneras (con distintos bienes). Las otras sí son características: ilimitadas, distintas para cada uno y no fijas.', AV21),
    una('Desde el punto de vista de la economía, se pueden definir los Bienes como ...', [
        '*Objetos materiales que satisfacen una necesidad y pueden ser bienes intermedios o finales, entre otros',
        'Aquellos que se encuentran libremente en la naturaleza, como los animales y los vegetales', 'Objetos materiales, ilimitados y gratuitos',
        'Una actividad personal e intangible, generalmente perecedera'],
        'El bien es material y satisface una necesidad; se clasifica en intermedio o final, de consumo o de capital, etc. La actividad intangible es un <b>servicio</b>; lo libre y gratuito es un bien libre, que no es económico.', AV23),
    una('Cuando hablamos de RECURSOS, nos referimos a', [
        '*Conjunto de elementos heterogéneos que se utilizan para producir bienes y servicios y se dividen en tres: Primarios, Humanos e instrumentales',
        'Tierra, trabajo, capital y capacidad empresarial', 'Solamente el dinero con el que cuenta una empresa', 'Los bienes que se compran para consumir'],
        'Los recursos son todo lo que se puede usar para producir: primarios (naturales), humanos e instrumentales. Tierra, trabajo, capital y empresario son los <b>factores</b>, es decir, los recursos ya puestos a producir.', AV21),
    una('Los factores productivos en economía representan', [
        '*Los recursos utilizados en los procesos productivos de manera combinada', 'Los recursos que nos ofrece la naturaleza tal como se extraen de la misma',
        'El capital que se destina al consumo', 'Sólo la información o conocimiento que tenemos de cada proceso de producción'],
        'Tierra, trabajo, capital y organización empresaria, combinados para producir. Cada uno recibe una remuneración: renta, salario, interés y beneficio.', AV23),
    una('¿Cuál de las siguientes remuneraciones NO pertenece a un factor de la producción?', ['Salario', '*Impuestos', 'Intereses', 'Renta'],
        'Salario → trabajo; interés → capital; renta → tierra; beneficio → empresario. El impuesto lo cobra el Estado y no paga ningún servicio de un factor.', AV21),
    una('Las familias cumplen su función económica:', [
        'Exclusivamente como demandantes de bienes y servicios', 'Exclusivamente como oferentes de factores de la producción',
        '*Por una parte como oferentes de factores productivos y por otra como demandantes de bienes y servicios',
        'Por una parte como demandantes de factores productivos y por otra como oferentes de bienes y servicios'],
        'En el flujo circular, las familias venden sus factores (trabajo, por ejemplo) a las empresas y con lo que cobran compran bienes y servicios. La última opción describe a las empresas.', AV21),
    una('En el modelo de circuito económico simple se puede afirmar que', [
        'Se consideran las interacciones del sector externo', 'Es importante evaluar la inversión y la participación del sector público',
        'Participa el sector financiero otorgando capital al productor', '*Son actores los consumidores racionales y los productores en función de su beneficio.'],
        'El circuito simple tiene solo dos actores (familias y empresas) y dos mercados (bienes y factores). El Estado, el sector externo y el financiero se agregan en el circuito ampliado.', AV23),
    una('El costo de oportunidad en economía representa', [
        '*La cantidad de otro bien al que se renuncia cuando se elige entre alternativas posibles', 'La cantidad de bienes y servicios recibidos como contraprestación',
        'El costo monetario de los bienes adquiridos', 'El costo monetario de los servicios prestados'],
        'Elegir es renunciar: el costo de oportunidad es lo que se deja de tener (la mejor alternativa resignada), no un costo en pesos.', AV23),
    una('La economía de un país produce únicamente dos bienes, vestidos y alimentos, y tiene todos sus recursos en plena eficiencia de producción. En una situación inicial, produce 250 de vestidos y 150 de alimentos. Con la creciente demanda de alimentos, se decide duplicar su producción, pero para ello debe reducir un 50 % la producción de vestidos. ¿Cuál es el costo de oportunidad de pasar de la situación inicial a esta última?', [
        'El país puede producir todo lo que desea de alimentos, sin necesidad de renunciar a ninguna unidad de vestidos.',
        '*Por cada unidad adicional de alimentos, el país debe renunciar a 0,83 unidades de vestidos.',
        'Por cada 10 unidades adicionales de alimentos, el país debe renunciar a 50 unidades de vestidos.',
        'Por cada unidad adicional de alimentos, el país debe renunciar a 1,5 unidades de vestidos.'],
        'Alimentos: de 150 a 300 (+150). Vestidos: de 250 a 125 (−125). Costo de oportunidad = 125 / 150 = <b>0,83</b> vestidos por cada alimento.', AV23),
    una('La Frontera de Posibilidades de la Producción es un modelo que nos indica ...', [
        '*Como una economía distribuye eficientemente los recursos escasos de que dispone', 'Como la economía mantiene nuestros recursos naturales',
        'Diferentes alternativas para utilizar los recursos ilimitados', 'Como toma decisiones el consumidor'],
        'La FPP muestra las combinaciones máximas de dos bienes que se pueden producir usando todos los recursos (escasos) con la tecnología disponible.', AV23),
    una('En la curva de posibilidad de producción:', [
        '*Los únicos puntos posibles de la producción son los que están sobre la curva, ya que son eficientes, mientras que los que están por debajo no convienen por ser ineficientes y los de encima son inalcanzables',
        'Los puntos por debajo de la curva son inalcanzables', 'Los puntos por encima de la curva son ineficientes pero posibles', 'Todos los puntos del gráfico son eficientes'],
        'Sobre la curva: eficiente (se usan todos los recursos). Debajo: posible pero con recursos ociosos. Arriba: inalcanzable con los recursos y la tecnología actuales.', AV21),
    una('¿La sociedad puede elegir entre una combinación de bienes situadas a la derecha de la frontera de posibilidades de la producción?', [
        'Si, porque es una combinación accesible aunque ineficiente', 'Si, porque es una combinación de bienes accesible y eficiente',
        '*No, porque es una combinación de bienes inaccesible', 'No, porque no le interesa esa combinación de bienes'],
        'Por fuera de la frontera no alcanzan los recursos. Solo se llega ahí si la frontera se corre (más recursos o mejor tecnología).', AV23),
    una('La economía del país A puede dedicar sus recursos a producir medicamentos o celulares. Las opciones eficientes son: A (10.000 celulares; 0 medicamentos), B (9.150; 1.000), C (8.230; 1.950), D (7.100; 2.810), E (5.800; 3.600) y F (4.350; 4.300). Entonces:', [
        'El país podría producir 9150 unidades de celulares y 2500 unidades de medicamentos.',
        'Para producir 9150 de celulares, el país no debería producir ninguna unidad de medicamentos.',
        '*Podría producir 3600 unidades de medicamentos y 5800 unidades de celulares.',
        'Ninguna de las opciones es correcta ya que no utiliza sus recursos de manera eficiente.'],
        'Es el punto E de la tabla, sobre la frontera. Con 9.150 celulares solo se pueden hacer 1.000 medicamentos (B): 2.500 queda afuera de la frontera.', AV23),
    una('Indique la opción incorrecta:', [
        'La globalización, a través de la tecnología, el acceso a la información y la ausencia de fronteras, permite innovar y generar nuevas herramientas y oportunidades',
        '*Los servicios, como la intermediación financiera, el transporte y el turismo corresponden al sector productivo secundario, ya que el factor trabajo le otorga un mayor valor agregado',
        'La economía analiza como utilizar eficientemente los recursos y conducir a la eficiencia de los mercados',
        'Las fallas de los mercados pueden subsanarse a través de la intervención del estado, por ejemplo fijando precios máximos para beneficiar al consumidor'],
        'Los servicios son el sector <b>terciario</b>. El primario saca recursos de la naturaleza (agro, minería) y el secundario los transforma (industria, construcción).', AV23),
    vf('El concepto de nueva economía se basa en un sistema económico global, abierto donde la tecnología y el conocimiento permiten un mayor desarrollo e innovación.', True,
       'La nueva economía (o economía del conocimiento) es global y abierta; el motor son la información, la tecnología y la innovación.', AV23),
    una('El concepto de EMPRESA se refiere a:', [
        'Conjunto de empresas que producen el mismo bien', 'Lugar físico donde se produce', '*Organización sujeta a la misma administración', 'Ninguna de las anteriores'],
        'Empresa: unidad económica con una sola dirección (puede tener varias plantas). Planta: el lugar físico donde se produce. Industria: todas las empresas que hacen el mismo bien.', AV21),
    una('La curva de LORENZ, me determina:', [
        'Cuánto produce un país en un año', '*Como se distribuye el ingreso en un país', 'La relación entre inflación y desempleo', 'El nivel de precios'],
        'Compara el porcentaje acumulado de población con el porcentaje del ingreso que recibe. Cuanto más se aleja de la diagonal, más desigual es la distribución (de ahí sale el índice de Gini). Responde a la pregunta «¿para quién producir?».', AV21),
]

DEMANDA = [
    vf('Se considera que el mercado es un espacio físico, por ejemplo un centro comercial o una feria instalada en una plaza o espacio público o privado, donde se realizan transacciones entre la oferta y la demanda.', False,
       'El mercado no tiene por qué ser un lugar físico: es cualquier ámbito (también virtual) donde se encuentran oferentes y demandantes y se forma un precio.', AV23),
    vf('Permaneciendo constantes todos los demás factores que tienen que ver con la conducta del consumidor, las cantidades demandadas varían en el mismo sentido que las variaciones de precios.', False,
       'Ley de la demanda: varían en sentido <b>contrario</b>. Si sube el precio, baja la cantidad demandada (pendiente negativa).', AV23),
    una('Entre los determinantes de la demanda se puede enunciar que', [
        'La demanda de un bien depende únicamente del gusto del consumidor y de sus potenciales ingresos', 'El ingreso disponible del consumidor es un factor extraeconómico que afecta la demanda',
        '*El precio de bienes complementarios y sustitutos afecta la demanda', 'El precio del bien analizado no muestra un importante efecto sobre la demanda'],
        'Determinantes: el precio del bien, el ingreso, los precios de los bienes relacionados (sustitutos y complementarios), los gustos y las expectativas. El ingreso es un factor económico.', AV23),
    una('La demanda de dispositivos de almacenamiento de información presenta variaciones cuando ...', [
        'las empresas prefieren producir más cantidad', 'varía el tipo de cambio al ser un producto importado', 'se mantiene constante el trabajo remoto ofrecido',
        '*varía el ingreso disponible del consumidor'],
        'El ingreso es un determinante de la demanda: si cambia, la curva se desplaza. Lo que deciden producir las empresas mueve la oferta, no la demanda.', AV23),
    una('Una razón por la cual la curva de la demanda del mercado de pasajes aéreos tiene pendiente negativa es:', [
        '*por los efectos renta y sustitución', 'por el denominado efecto sustitución', 'por la proporción del gasto de los consumidores', 'por el denominado efecto renta'],
        'Si baja el precio, el consumidor se siente más rico (efecto renta) y además el bien queda más barato que sus sustitutos (efecto sustitución). Son los dos juntos.', AV23),
    vf('El efecto Renta es una de las razones de la pendiente de la curva de la demanda y nos indica que al aumentar el ingreso disponible del consumidor aumentará la cantidad demandada de un bien normal.', True,
       'Una baja de precio equivale a más ingreso real; en un bien normal, más ingreso → más cantidad demandada.', AV23),
    vf('Al aumentar el precio de un bien sustituto aumenta la demanda del bien principal y viceversa.', True,
       'Si se encarece el sustituto (la carne vacuna), la gente se pasa al bien principal (el pollo): su demanda se corre a la derecha.', AV23),
    una('¿Qué sucede en el mercado de pollo si aumentara el precio de la carne vacuna?', [
        'Como son bienes complementarios, se contrae la oferta en el mercado del pollo.',
        '*Al ser bienes sustitutos, se desplaza la curva de demanda en el mercado del pollo, haciendo que aumente el precio y la cantidad de equilibrio.',
        'No repercute en el mercado del pollo.', 'Ninguna de las opciones es correcta.'],
        'Son sustitutos: la demanda de pollo se desplaza a la derecha y suben el precio y la cantidad de equilibrio. Fue también la pregunta 23 del 1º parcial de 2021.', AV23),
    una('Si el mercado de los teléfonos celulares se encuentra en equilibrio y se produce un aumento de las preferencias de los consumidores por ellos, el desplazamiento de la curva de la demanda muestra que...', [
        'Aumenta la cantidad demandada y disminuye su precio', 'Disminuye la cantidad demandada y aumenta su precio', 'Disminuye la cantidad demandada y disminuye su precio',
        '*Aumenta la cantidad demandada y aumenta su precio'],
        'Los gustos son un determinante: la demanda se corre a la derecha y el nuevo equilibrio tiene más precio y más cantidad.', AV23),
    una('Si consideramos que el turismo a casa de familiares y amigos es un bien inferior, podemos afirmar que, al aumentar el ingreso disponible ...', [
        'su curva de la oferta se desplazará a la izquierda', 'la cantidad demandada aumentará en la misma proporción', 'la cantidad ofertada aumentará en la misma proporción',
        '*su curva de la demanda se desplazará a la izquierda'],
        'Bien inferior: con más ingreso se compra menos (se cambia por un hotel, por ejemplo). La demanda se corre a la izquierda.', AV23),
    vf('Al incrementarse el ingreso disponible del consumidor ocurre un desplazamiento de la curva de la demanda de la canasta de alimentos y se incrementa el precio de equilibrio de los mismos.', True,
       'Los alimentos son bienes normales: más ingreso → la demanda se corre a la derecha → sube el precio de equilibrio.', AV23),
    una('Imaginemos que la economía de un país se expande de una manera que incrementa los ingresos de mucha gente. ¿Qué sucedería en el mercado de algún automóvil de gama media?', [
        '*Al ser un bien normal, la demanda se desplaza haciendo que el precio y la cantidad de equilibrio aumenten.', 'No hay ninguna variación en ese mercado',
        'Hay una expansión de la oferta, haciendo que el precio de equilibrio disminuya y la cantidad de equilibrio aumente.',
        'Al ser un bien inferior, la curva de la demanda se desplaza haciendo que el precio y la cantidad de equilibrio disminuyan.'],
        'El auto de gama media es un bien normal: sube el ingreso, la demanda se corre a la derecha, suben precio y cantidad.', AV23),
    una('¿Qué sucede cuando un estilo de ropa para varones deja de ser una moda?', [
        'Se expande la oferta, aumentando la cantidad de equilibrio y disminuyendo su precio de equilibrio.', '*Se contrae la demanda, haciendo que la cantidad y el precio de equilibrio disminuyan.',
        'Ninguna de las opciones es correcta.', 'Hay un incremento en el ingreso disponible de los consumidores.'],
        'Cambian los gustos: la demanda se corre a la izquierda y bajan el precio y la cantidad de equilibrio.', AV23),
    una('Si aumentan los aranceles para la compra de algún bien extranjero, ¿qué sucede con un bien sustituto que se produce en el país?', [
        '*Se desplaza la demanda, logrando un mayor precio y cantidad de equilibrio del bien nacional.',
        'Se contrae la oferta del bien nacional, haciendo que el precio de equilibrio sea mayor y la cantidad de equilibrio sea menor.',
        'No se produce ninguna modificación en el mercado del bien local.', 'Aumenta la producción del bien extranjero.'],
        'El importado queda más caro, así que la gente se pasa al sustituto nacional: su demanda se corre a la derecha (más precio y más cantidad).', AV23),
    una('Supongamos que el mal tiempo eleva el precio del trigo. ¿Qué sucede con el mercado del pan, por ejemplo?', [
        'No hay ninguna variación del precio ni la cantidad de equilibrio en el mercado del pan.', 'Aumenta el precio y la cantidad de equilibrio en el mercado del pan',
        '*Hay un desplazamiento de la curva de oferta, disminuyendo la cantidad de equilibrio y aumentando el precio de equilibrio.',
        'Hay un desplazamiento de la curva de demanda, haciendo que aumente el precio y la cantidad de equilibrio.'],
        'El trigo es un insumo del pan: sube el costo y la oferta de pan se corre a la izquierda (sube el precio, baja la cantidad).', AV23),
    vf('Cuando en una paritaria se resuelve un incremento de salarios de los panaderos, se origina un aumento de la cantidad ofertada de pan sin modificar la función oferta.', False,
       'Un aumento de salarios sube los costos: la oferta se <b>desplaza</b> a la izquierda (se ofrece menos a cada precio). No es un movimiento sobre la misma curva.', AV23),
    vf('Cuando en una paritaria se resuelve un incremento de salarios de los panaderos, se origina un aumento de la cantidad ofertada de pan lo que lleva a un nuevo precio de equilibrio mayor que el anterior.', False,
       'El precio de equilibrio sí sube, pero porque la oferta se contrae (se corre a la izquierda); la cantidad ofertada y la de equilibrio bajan.', AV23),
    vf('En un mercado en equilibrio, cuando aumenta la oferta nos encontramos ante una situación de exceso que genera una disminución del precio de equilibrio y un aumento en la cantidad de equilibrio.', True,
       'La oferta se corre a la derecha: al precio viejo sobra producto, el precio baja y la cantidad de equilibrio sube.', AV23),
    una('En un mercado en equilibrio, ante una disminución de la demanda ...', [
        '*nos encontramos ante un exceso de oferta y los productores deberán bajar los precios', 'la curva de la demanda se desplaza a la derecha', 'la curva de la oferta se desplaza a la izquierda',
        'nos encontramos en situación de escasez y los productores deberán subir los precios'],
        'La demanda se corre a la izquierda: al precio anterior se ofrece más de lo que se compra (exceso de oferta) y el precio baja hasta el nuevo equilibrio.', AV23),
    una('En un mercado en equilibrio es correcto afirmar que ...', [
        'siempre se encuentran excedentes del bien o servicio que se trate', 'La demanda depende de las preferencias del productor',
        '*El punto de equilibrio es estable mientras no existan incentivos que generen cambios de comportamiento en los consumidores o los productores',
        'Para obtener la cantidad o el precio de equilibrio se debe analizar la oferta'],
        'En el equilibrio la cantidad ofrecida es igual a la demandada (no hay excedentes) y nadie tiene motivo para cambiar mientras no cambie algún determinante.', AV23),
    una('El equilibrio de mercado de un artículo se determina por:', [
        '*El equilibrio de las fuerzas de oferta y demanda para el artículo', 'La decisión del productor', 'El precio que fija el Estado', 'La cantidad que necesitan los consumidores'],
        'Se forma donde se cruzan la oferta y la demanda: a ese precio, lo que se quiere vender es igual a lo que se quiere comprar.', AV21),
    una('Un exceso de demanda se produce cuando:', [
        '*Un integrante del mercado decide bajar el precio del producto por debajo del precio de equilibrio y los demandantes pagan por encima del precio de equilibrio, volviendo el precio solo al punto de equilibrio',
        'El precio está por encima del de equilibrio', 'Los productores ofrecen más de lo que se compra', 'El Estado fija un precio mínimo'],
        'Con el precio por debajo del equilibrio se demanda más de lo que se ofrece (falta producto); los compradores ofrecen pagar más y el precio vuelve solo al equilibrio. El precio alto o el precio mínimo dan exceso de <b>oferta</b>.', AV21),
    una('Cuando la oferta y la demanda se encuentran en un mercado, es correcto afirmar que ...', [
        'La Oferta Acumulada será igual a la sumatoria de las cantidades demandadas por los actores que participan',
        'La Demanda de Mercado puede calcularse como la sumatoria de las funciones demanda-precio de los consumidores individuales',
        'La Oferta-Precio de Mercado puede estimarse como la suma algebraica de las cantidades ofertadas y las cantidades demandadas individualmente',
        '*La Oferta de ese Mercado puede calcularse como la sumatoria de las ofertas de los productores que participan en él'],
        'La oferta de mercado es la suma (horizontal) de las ofertas de cada productor: a cada precio se suman las cantidades. Lo mismo vale para la demanda, sumando cantidades, no funciones.', AV23),
    vf('Los precios máximos, o precios cuidados en Argentina, se implementan para favorecer al productor y se encuentran por debajo del punto de equilibrio.', False,
       'Están por debajo del equilibrio, pero favorecen al <b>consumidor</b> (y generan escasez). El precio mínimo, por encima del equilibrio, protege al productor.', AV23),
    una('¿Qué pasa en un mercado cuando el Estado fija un precio máximo por debajo del precio de equilibrio?', [
        '*Se demanda más de lo que se ofrece: hay escasez (exceso de demanda)', 'Sobra producto: hay exceso de oferta', 'No pasa nada: el mercado sigue en equilibrio', 'Sube el precio de equilibrio'],
        'A un precio más bajo los consumidores quieren más y los productores ofrecen menos: falta producto (y pueden aparecer mercados negros). Si estuviera por encima del equilibrio no tendría efecto.', TEM),
    una('En un mercado de oferta y demanda se fija un precio mínimo por encima del precio de equilibrio. ¿Qué pasa?', [
        '*Se ofrece más de lo que se demanda: hay excedente (exceso de oferta)', 'Hay escasez del producto', 'La demanda se desplaza a la derecha', 'Baja el precio de equilibrio'],
        'A ese precio los productores quieren vender más y los consumidores compran menos: sobra producto. Es lo que se pide graficar en el ejercicio de oferta y demanda (igual al de la guía).', TEM),
    una('¿Qué pasa con el equilibrio del mercado de helados en verano?', [
        '*Aumenta la demanda: suben el precio y la cantidad de equilibrio', 'Aumenta la oferta: baja el precio', 'Disminuye la demanda: bajan el precio y la cantidad', 'No cambia nada'],
        'El calor cambia los gustos (un determinante de la demanda): la curva se corre a la derecha y el nuevo equilibrio tiene más precio y más cantidad.', TEM),
    una('¿Qué pasa con el equilibrio del mercado de un producto agropecuario cuando hay una inundación?', [
        '*Se contrae la oferta: sube el precio y baja la cantidad de equilibrio', 'Se expande la demanda: suben el precio y la cantidad', 'Se expande la oferta: baja el precio', 'No cambia el equilibrio'],
        'La inundación destruye producción: la oferta se corre a la izquierda y, con la misma demanda, el precio sube y la cantidad baja.', TEM),
    una('La elasticidad de la demanda es', [
        '*Una medida de la intensidad de respuesta de un producto, bien o servicio, ante la variación de los determinantes', 'Una medida de la variación del ingreso disponible del consumidor',
        'Una medida de la variación de la tecnología en el proceso productivo', 'Solo se utiliza para determinar bienes sustitutos de normales'],
        'Mide cuánto cambia (en %) la cantidad demandada cuando cambia (en %) un determinante: el precio (elasticidad precio), el ingreso (renta) o el precio de otro bien (cruzada).', AV23),
    una('La demanda del Bien X es: precio 5 → 0 unidades; 4 → 4; 3 → 8; 2 → 12; 1 → 16; 0 → 20. Si el precio pasa de $4 a $3:', [
        'La elasticidad precio de la demanda del Bien X en ese tramo es perfectamente inelástica.', 'La elasticidad precio de la demanda del Bien X en ese tramo es igual a 1.',
        '*La elasticidad precio de la demanda del Bien X en ese tramo es igual a 4.', 'La elasticidad precio de la demanda del Bien X en ese tramo es perfectamente elástica.'],
        'E = (ΔQ / Q) / (ΔP / P) = (4 / 4) / (1 / 4) = 1 / 0,25 = <b>4</b> (en valor absoluto, con los valores iniciales). Es mayor que 1: demanda elástica.', AV23),
    una('Si la elasticidad renta de la demanda de camperas para nieve en Suecia es de 0,75, se puede afirmar que se trata de ...', [
        'un bien complementario', 'un bien de lujo', '*un bien normal necesario', 'un bien inferior', 'un bien sustituto'],
        'Elasticidad renta entre 0 y 1: bien normal necesario (se compra más, pero menos que proporcional). Mayor que 1: de lujo. Negativa: inferior.', AV23),
    una('Siendo que la elasticidad-ingreso de la demanda de un bien da por resultado un valor NEGATIVO, nos indica que estamos en presencia de:', [
        'Un bien normal', 'Un bien de lujo', '*Un bien inferior', 'Un bien complementario'],
        'Negativa = sube el ingreso y se compra menos de ese bien (se reemplaza por uno mejor).', AV21),
    una('Si aumenta el precio del café en un 1 % y, al mismo tiempo, la demanda de azúcar se reduce en un 6 %, se puede afirmar que el café y el azúcar son:', [
        'bienes inferiores', 'bienes sustitutos', '*bienes complementarios', 'bienes independientes'],
        'Elasticidad cruzada = −6 % / 1 % = −6 &lt; 0: se consumen juntos. Si fuera positiva serían sustitutos; si fuera 0, independientes.', AV23),
    una('Si la elasticidad cruzada entre nafta y vehículos corresponde a un valor menor que cero, puede afirmar que ...', [
        'son bienes independientes entre sí', 'son bienes suplementarios porque al aumentar el precio de uno de ellos aumenta la demanda del otro',
        '*son bienes complementarios porque al aumentar el precio de uno de ellos disminuye la demanda del otro', 'ambos son bienes de lujo'],
        'Cruzada negativa = complementarios: si sube la nafta se compran menos autos.', AV23),
    una('En el caso que la curva de demanda de mi producto sea inelástica, me conviene', [
        'Bajar el precio, ya que aumentará mi ingreso', '*Aumentar el precio, ya que aumentará mi ingreso', 'Mantener el precio, ya que el ingreso no cambia', 'Dejar de producir'],
        'Inelástica (E &lt; 1): la cantidad cae proporcionalmente menos de lo que sube el precio, así que el ingreso total (P × Q) aumenta.', AV21),
    vf('La función de Utilidad Total nos permite asignar un valor numérico a la satisfacción de canastas de consumo posibles, mientras que la Utilidad Marginal nos muestra la utilidad o satisfacción que nos otorga consumir una unidad más del bien en cuestión.', True,
       'UT: satisfacción total de una canasta. UMg: lo que agrega la última unidad consumida (ΔUT / ΔQ).', AV23),
    una('La utilidad marginal se relaciona con la ley...', [
        '*de la utilidad marginal decreciente: cada unidad adicional satisface menos que la anterior', 'de la oferta: a mayor precio, mayor cantidad', 'de los rendimientos crecientes', 'de la demanda: a mayor ingreso, mayor demanda'],
        'Es la satisfacción extra que da consumir una unidad más. Cada unidad adicional satisface menos que la anterior: la utilidad total crece cada vez menos, llega a un máximo y después baja.', TEM),
    una('Un consumidor maximiza su utilidad cuando', [
        'iguala la utilidad total de los productos consumidos por unidad monetaria de peso gastado', 'su utilidad marginal es creciente y la utilidad total alcanza su punto máximo',
        '*iguala la utilidad marginal de los productos consumidos por unidad monetaria de peso gastado', 'organiza su gasto en cualquiera de las posibilidades de consumo según su limitación presupuestaria'],
        'Equilibrio del consumidor: UMg<sub>X</sub> / P<sub>X</sub> = UMg<sub>Y</sub> / P<sub>Y</sub>. Si un bien da más utilidad por peso, conviene gastar más en él hasta igualarlas.', AV23),
]

PRODUCCION = [
    una('La función producción relaciona los factores de producción utilizados para obtener un producto determinado de manera que:', [
        '*Indica la cantidad máxima que puede producirse (PT) con determinada cantidad de factores de producción fijos y variables e insumos en un determinado periodo de tiempo.',
        'Sólo indica la cantidad de factores de producción fijos utilizados en un periodo de tiempo sin importar la cantidad de producto obtenido',
        'Indica la cantidad mínima que puede producirse con determinada cantidad de factores de producción en un período de tiempo determinado',
        'Trabaja variando la tecnología y la información de manera que va disminuyendo su eficiencia'],
        'Es la relación técnica: con tal cantidad de factores (y una tecnología dada), lo <b>máximo</b> que se puede producir en un período.', AV23),
    una('Respecto de la función producción es correcto afirmar que:', [
        'el máximo técnico es el punto óptimo de mayor eficiencia productiva y es el punto en el que se obtendrá el máximo de beneficios',
        'el punto de inflexión indica el momento a partir del cual la función presenta rendimientos decrecientes',
        '*presenta tres tramos, en el primero la función es creciente con rendimientos crecientes, en el segundo la función continúa creciendo con rendimientos decrecientes y en el tercero decrece con rendimientos decrecientes',
        'presenta tres tramos, los dos primeros son crecientes con rendimientos crecientes y el tercero es decreciente con rendimientos decrecientes'],
        'Hasta el punto de inflexión crece cada vez más rápido; desde ahí sigue creciendo pero más despacio (rendimientos decrecientes); pasado el máximo técnico el PT baja (PMg negativo). El máximo técnico no es el de máximo beneficio.', AV23),
    vf('La función producción desde su punto de inflexión crece a ritmo creciente para decrecer en su último tramo debido a que su rendimiento es decreciente.', False,
       'Desde el punto de inflexión crece a ritmo <b>decreciente</b>; a ritmo creciente crece antes de ese punto.', AV23),
    vf('La función producción a partir del punto de inflexión sigue creciendo aunque son rendimientos decrecientes y a partir del máximo técnico es decreciente ya que el producto marginal es negativo.', True,
       'Así son el segundo y el tercer tramo: el PMg baja pero es positivo hasta el máximo técnico, donde vale 0; después es negativo.', AV23),
    vf('La función producción en su primer tramo presenta rendimientos crecientes y en su último tramo resulta decreciente.', True,
       'Primer tramo: cada unidad de factor variable agrega más que la anterior. Último tramo: el producto total cae.', AV23),
    vf('La ley de rendimientos marginales decrecientes indica que los costos totales, al aumentar el PT, alcanzan un máximo y luego decrecen.', False,
       'La ley habla del <b>producto</b>: con un factor fijo, cada unidad más de factor variable agrega cada vez menos producto. Los costos totales siempre crecen con la producción.', AV23),
    una('Sobre el producto medio y el producto marginal, indique la afirmación incorrecta:', [
        'El producto marginal del factor variable se puede definir como el cambio del producto total por unidad adicional de factor variable',
        '*El producto medio del factor variable es el cambio observado en el producto total por cada unidad adicional de factor variable y mide la tasa de crecimiento de la función producción.',
        'El Producto Medio del Factor variable se define como la cantidad de producto total promedio por cada unidad de factor variable y mide su productividad o eficiencia',
        'El producto marginal del factor variable es la pendiente de la función producción y mide la tasa de crecimiento del producto total'],
        'Esa es la definición del producto <b>marginal</b> (ΔPT / ΔFV). El producto medio es PT / FV: mide la productividad.', AV23),
    una('Sobre los factores de producción se afirma que:', [
        'La materia prima y las herramientas son factores de producción variables porque dependen del nivel de producción',
        '*Tanto la materia prima como el trabajo se consideran factores de producción variable porque dependen del nivel de producción',
        'La maquinaria y el alquiler son factores de producción variable porque dependen del nivel de producción',
        'Los bienes de capital y el trabajo son factores de producción fijos porque a corto plazo no dependen del nivel de producción'],
        'Variable: cambia con lo que se produce (materia prima, mano de obra directa). Fijo a corto plazo: maquinaria, edificio, herramientas.', AV23),
    una('¿Qué es la productividad?', [
        '*La relación entre lo producido y los recursos usados (producto por unidad de factor)', 'La cantidad total producida en un año', 'La ganancia por unidad vendida', 'El costo de producir una unidad más'],
        'Productividad = producto / factor (por ejemplo, unidades por hora de trabajo); es el producto medio. Más productividad = más producción con los mismos recursos.', TEM),
    una('En la curva isocuanta, cuando la recta isocosto corta a la curva isocuanta que necesitamos, nos indica que:', [
        '*Tenemos que invertir menos, ya que con esa plata nos pasamos de la cantidad de producción necesaria', 'Estamos en el óptimo del productor',
        'No alcanza el dinero para producir esa cantidad', 'Hay que cambiar la tecnología'],
        'El óptimo es donde la isocosto es <b>tangente</b> a la isocuanta. Si la corta, hay una isocosto más baja (más barata) que también llega a esa producción.', AV21),
    vf('Un costo es considerado fijo cuando no varía con el nivel de producción y mantiene esta característica a lo largo del corto plazo, ya que a largo plazo todos los costos se consideran variables.', True,
       'A largo plazo se puede cambiar todo (mudarse, comprar más máquinas): no hay costos fijos.', AV23),
    vf('Un costo es considerado fijo cuando no varía con el nivel de producción y mantiene esta característica a lo largo del tiempo, sin importar el plazo que estemos analizando.', False,
       'Solo es fijo a corto plazo; a largo plazo todos los costos son variables.', AV23),
    una('Son ejemplos de costos fijos:', [
        'Alquiler del edificio, impuestos y materia prima', 'Alquiler del edificio y sueldo de operarios', 'Sueldos de personal de administración y operarios',
        '*Sueldo de ingeniero de calidad, seguros e impuestos'],
        'No cambian con lo que se produce. La materia prima y los operarios (mano de obra directa) son variables.', AV23),
    una('Son ejemplos de costos variables:', [
        'Materiales y mantenimiento de herramientas y maquinarias', 'Depreciación y sueldos de operarios', '*Materia prima, insumos y materiales',
        'Materia prima y agua, cuando esta última no integra el proceso productivo'],
        'Varían con el volumen producido. El mantenimiento y la depreciación son fijos; el agua que no entra en el proceso también.', AV23),
    una('Los costos de la empresa se consideran variables cuando ...', [
        '... incluyen el sueldo del personal de administración', '*... dependen del volumen de la actividad generada', '... son máximos si la actividad es nula',
        '... son difíciles de gestionar a corto plazo'],
        'Variable = depende de cuánto se produce; si no se produce, vale 0.', AV23),
    una('Sobre los costos fijos, variables y totales, indique la afirmación incorrecta:', [
        'Los costos fijos no dependen del nivel de producción y deben afrontarse aun cuando no se esté produciendo', 'Los costos variables cuando no se produce equivalen a cero',
        '*Los costos totales representan sólo las erogaciones que debo realizar cuando no se produce', 'Los costos totales representan todas las erogaciones a realizar'],
        'CT = CF + CV: todas las erogaciones. Lo que se paga aunque no se produzca es solo el costo fijo.', AV23),
    una('Sobre las curvas de costo marginal y costo medio, indique la afirmación incorrecta:', [
        'La curva del Costo Marginal cae inicialmente, alcanzando un valor mínimo, y luego empieza a incrementarse',
        'Cuando la curva de Costo Marginal se encuentra por encima de la curva de Costo Medio, entonces esta última va en aumento.',
        'La curva de Costo Marginal corta en sus puntos mínimos a las curvas de Costo Variable Medio y la de Costo Medio en el corto plazo',
        '*El Costo Variable Medio alcanzará su máximo cuando se iguale al Costo Marginal'],
        'Donde el CMg corta al CVMe, este está en su <b>mínimo</b>, no en su máximo.', AV23),
    una('La relación entre COSTO MARGINAL y COSTO MEDIO es:', [
        '*Cuando el COSTO MARGINAL está por debajo del COSTO MEDIO, este desciende y cuando está por encima, este asciende; donde se cortan tenemos costo medio mínimo',
        'Son siempre iguales', 'El costo medio corta al marginal en su máximo', 'No tienen relación'],
        'El CMg es el costo de la última unidad: si es menor que el promedio, lo baja; si es mayor, lo sube. Por eso lo corta en su mínimo (el óptimo de explotación).', AV21),
    vf('El óptimo de explotación se define como el punto en el cual el CVMe corta o se iguala al Costo marginal e indica un punto donde se encuentran cubiertos los costos de producción.', False,
       'Donde el CMg corta al CVMe es el <b>mínimo</b> de explotación (punto de cierre: solo cubre los variables). El óptimo de explotación es donde el CMg corta al CMe (costo medio mínimo).', AV23),
    una('En un mercado de competencia perfecta el productor o empresario busca ...', [
        'Maximizar su utilidad por unidad monetaria gastada', 'Determinar cuánto y como producir en función de sus preferencias', '*Minimizar costos y maximizar los beneficios recibidos',
        'Maximizar los beneficios maximizando su utilidad por unidad monetaria invertida'],
        'El productor busca el máximo beneficio (y para eso, producir al menor costo). Maximizar la utilidad por peso gastado es lo que hace el consumidor.', AV23),
    una('¿Cuál de las siguientes opciones nos determina la condición de maximización del beneficio en una Empresa multiproducto?', [
        '*Ingreso marginal = Costo marginal', 'Ingreso total = Costo total', 'Costo medio mínimo', 'Producto marginal = 0'],
        'Conviene producir mientras la última unidad deje más de lo que cuesta; el máximo está donde IMg = CMg. IT = CT es el punto de beneficio nulo.', AV21),
    vf('En un mercado de competencia perfecta, donde el precio del bien X es $50, la empresa A produce una cantidad en la cual su CMg es de $80. La empresa, para maximizar beneficio, debería aumentar su precio de venta a $80.', False,
       'En competencia perfecta la empresa es precio-aceptante: no puede cambiar el precio. Tiene que producir menos, hasta que su CMg baje a $50 (CMg = P).', AV23),
    una('Si la empresa A se encuentra en un mercado de competencia perfecta y está operando en un nivel de producción donde CMg = $150, IMg = $200 y su beneficio es de $400:', [
        'La empresa está maximizando beneficios para ese nivel de producción',
        'La empresa podría maximizar beneficios si disminuyera su nivel de producción, para que haya una mayor diferencia entre el CMg y el IMg.',
        '*La empresa podría maximizar beneficios si aumentara su nivel de producción, para que IMg sea igual que el CMg.', 'Ninguna de las opciones es correcta.'],
        'Cada unidad más deja $200 y cuesta $150: todavía conviene producir más, hasta que IMg = CMg.', AV23),
    vf('Se considera que una empresa minimiza pérdidas cuando el ingreso marginal supera el costo medio.', False,
       'Si el precio (= IMg) supera el costo medio, la empresa tiene <b>ganancias</b>. Minimiza pérdidas cuando el precio está entre el CVMe y el CMe: cubre los variables y parte de los fijos.', AV23),
    una('En un gráfico de costos unitarios se afirma que una empresa maximiza beneficios cuando el ingreso marginal se encuentra:', [
        '*por encima del punto donde el CMe corta el CMg', 'por debajo del punto donde el CVMe corta el CMg', 'por debajo del punto donde el CMe corta el CMg',
        'por encima del punto donde el CVMe corta el CMg y debajo del punto donde el CMe corta el CMg'],
        'Si el precio está por encima del CMe mínimo hay ganancia. Entre el CVMe y el CMe se minimizan pérdidas; por debajo del CVMe conviene cerrar.', AV23),
]

MERCADOS = [
    una('Sobre la competencia perfecta, indique la afirmación correcta:', [
        'Hay competencia perfecta cuando el gobierno establece el precio de venta',
        '*En un mercado de competencia perfecta el IMe es igual al IMg e igual, a su vez, al Precio de venta que resulta del mercado aceptante',
        'En competencia perfecta la curva de la demanda es perfectamente inelástica', 'La función beneficios presenta un mínimo cuando los costos resultan mínimos también.'],
        'Cada empresa vende todo lo que quiera al precio de mercado: cada unidad agrega P al ingreso (IMg = P) y el promedio también es P. Para la empresa, la demanda es perfectamente <b>elástica</b> (horizontal).', AV23),
    una('En un mercado de competencia perfecta es correcto aseverar que', [
        'El bien sobre el que se demanda es heterogéneo', 'Participan solo algunos consumidores y gran cantidad de productores',
        '*El precio lo determina el mercado porque hay igualdad entre sus actores.', 'Los consumidores determinan el precio de un bien homogéneo'],
        'Muchos compradores y vendedores, producto homogéneo, libre entrada y salida e información perfecta: nadie puede fijar el precio, lo fija el mercado.', AV23),
    vf('En un mercado de competencia monopolística el producto es homogéneo y existe una fuerte competencia ya que no hay barreras de entrada y salida.', False,
       'En competencia monopolística el producto está <b>diferenciado</b> (marcas); por eso cada empresa tiene algo de poder sobre su precio.', AV23),
    una('Sobre los tipos de mercado, indique la afirmación correcta:', [
        'Las principales barreras de entrada y salida a los mercados se encuentran en lo que se denomina competencia perfecta',
        'Los monopolios son mercados en equilibrio, donde el precio ha sido determinado con anterioridad por los actores',
        '*En la competencia monopolística el marketing es fundamental para diferenciar el producto',
        'El precio mínimo se encuentra por debajo del punto de equilibrio del mercado y es importante porque mejora la situación del consumidor a corto plazo'],
        'Como el producto se diferencia (marca, calidad, imagen), la publicidad es clave. La competencia perfecta no tiene barreras y el precio mínimo va por encima del equilibrio.', AV23),
    una('La constitución de un MONOPSONIO actúa sobre la demanda de los productos como:', [
        '*Una limitación de hecho', 'No actúa como limitación', 'Una limitación de derecho', 'Ninguna de las anteriores'],
        'Monopolio (un solo vendedor), monopsonio (un solo comprador) y oligopolio son limitaciones <b>de hecho</b>: salen del propio mercado. Las de derecho las impone el Estado (precios máximos, aranceles, cupos).', AV21),
    una('El monopolio es una limitación a la competencia...', [
        '*De hecho: un solo vendedor fija el precio o la cantidad', 'De derecho: la impone el Estado con una ley', 'Que no afecta al precio', 'Que solo existe en el sector público'],
        'El monopolista enfrenta toda la demanda: elige cuánto vender o a qué precio. Es una limitación de hecho (aunque el Estado puede otorgar uno legal, como una patente).', TEM),
    una('Entre las fallas de mercado, las externalidades positivas se generan cuando ...', [
        'se trata de un monopolio natural', 'existe una importante asimetría de información entre productor y consumidor',
        'el marketing es una herramienta importante para diferenciar el producto', '*el productor mejora el ambiente con su actividad'],
        'Externalidad: efecto sobre terceros que no se paga. Es positiva si los beneficia (forestar, vacunarse) y negativa si los perjudica (contaminar).', AV23),
]

# ═════════════════════════ 2º PARCIAL · ECONOMÍA DE LA EMPRESA ═════════════════════════
COSTEO = [
    una('Según su trazabilidad, los costos se clasifican en...', [
        '*Directos (se identifican fácilmente en el producto, como la materia prima) e indirectos (necesarios, pero no se sabe cuánto corresponde a cada producto)',
        'Fijos y variables', 'Del producto y del período', 'De administración y de comercialización'],
        'Es la clasificación que usa el costeo por absorción. Fijos y variables es la de la teoría de los costos (la usa el costeo directo).', PRAC),
    una('El costeo por absorción...', [
        '*Se usa para fines externos y divide los costos en directos e indirectos; los indirectos se reparten con un coeficiente',
        'Se usa para fines internos y divide los costos en fijos y variables', 'No tiene en cuenta los costos fijos', 'Calcula el punto de equilibrio con la contribución marginal'],
        'Todos los costos (también los fijos) van al costo unitario: Cu = CT / Qp. Los indirectos (gastos generales) se distribuyen entre productos con un coeficiente ($MOD, horas MOD, horas máquina, etc.).', PRAC),
    una('El costeo directo...', [
        '*Se usa para fines internos, divide los costos en fijos y variables y los fijos se cubren en el período', 'Se usa para fines externos y reparte los gastos generales con un coeficiente',
        'Incluye los costos fijos en el valor del stock', 'Divide los costos en directos e indirectos'],
        'El costo unitario tiene solo los variables (Cu = CVT / Qp). Ventas − costos variables = contribución marginal; resultado = contribución marginal − CFT.', PRAC),
    una('En el costeo por absorción con el coeficiente $MOD, ¿cómo se calcula el coeficiente?', [
        '*Gastos generales (costos indirectos) / $ de mano de obra directa', 'Mano de obra directa / gastos generales', 'Gastos generales / unidades producidas', 'Materia prima / mano de obra directa'],
        'Coef. = $GG / $MOD: por cada peso de MOD le toca «n» pesos de gastos generales. Ejemplo de la cátedra: GG 90.000 / MOD 36.000 = 2,5; si el producto A tiene MOD 17.000, le tocan 42.500 de GG.', PRAC),
    una('¿Qué es la contribución marginal?', [
        '*Ventas menos costos variables: la parte de las ventas con la que se hace frente a los costos fijos', 'Ventas menos costos totales', 'El costo de producir una unidad más', 'El margen de ganancia sobre el precio'],
        'Es el concepto central del costeo directo. Si la contribución marginal supera a los costos fijos hay ganancia.', PRAC),
    una('¿Cómo se calcula el punto de equilibrio (en unidades) con el costeo directo?', [
        '*CFT / (precio − costo variable unitario)', 'CT / precio', 'CVT / (precio − CFT)', 'Precio / costo unitario'],
        'Es donde IT = CT: P × Q = CFT + CVu × Q, de donde Q = CFT / (P − CVu). Cuántas unidades hay que vender para cubrir todos los costos, sin ganar ni perder.', PRAC),
    una('Con costos fijos de $50.000, un precio de venta de $15 y un costo variable unitario de $8, el punto de equilibrio es:', [
        '*7.142,86 unidades ($107.142,86)', '3.333,33 unidades', '6.250 unidades', '10.000 unidades'],
        'Q = 50.000 / (15 − 8) = 50.000 / 7 = 7.142,86 u; en pesos, × 15 = $107.142,86. Son los datos del bien A del parcial de 2010.', PRAC),
    una('Cuando no se vende todo lo producido (queda stock), ¿qué método muestra un resultado mayor?', [
        '*El costeo por absorción, porque parte de los costos fijos queda en el valor del stock', 'El costeo directo, porque no cuenta los fijos', 'Los dos dan siempre el mismo resultado',
        'Depende solo del precio de venta'],
        'En absorción el stock lleva una parte de los fijos (Cu = CT / Qp) y esa parte no se resta en el período. En directo los fijos se restan enteros. En el parcial de 2010: absorción 18.000 y directo 13.000; la diferencia (5.000) es lo que quedó de fijos en el stock.', PRAC),
    una('Según su comportamiento frente al volumen de producción, los costos se clasifican en...', [
        '*Fijos (no cambian con lo que se produce) y variables (cambian con lo que se produce)', 'Directos e indirectos', 'De fabricación y operativos', 'Del producto y del período'],
        'Es la clasificación de la teoría de los costos y la que usa el costeo directo. Directos e indirectos es la de la trazabilidad (costeo por absorción).', PRAC),
    una('En el parcial de 2010, el bien A tiene materia prima $20.000, MOD $10.000, gastos generales asignados $100.000 y se producen 10.000 unidades. ¿Cuál es su costo unitario por absorción?', [
        '*$13', '$8', '$10', '$15'],
        'Por absorción todos los costos van al producto: CT = 20.000 + 10.000 + 100.000 = 130.000 → cu = 130.000 / 10.000 = <b>$13</b>. Por costeo directo el unitario es solo el variable: $8.', PRAC),
    una('Siguiendo con el bien A (cu por absorción $13, costo variable unitario $8), quedan 1.000 unidades sin vender. ¿Cómo se valúa ese stock final?', [
        '*$13.000 por absorción y $8.000 por costeo directo', '$8.000 por los dos métodos', '$13.000 por los dos métodos', '$15.000, al precio de venta'],
        'El stock se valúa al costo unitario de cada método. La diferencia ($5.000 = 1.000 u × $5 de costo fijo unitario) es la misma que hay entre los dos resultados.', PRAC),
    una('Según su función en la organización, los costos operativos son:', [
        '*De administración, de comercialización y financieros', 'Materia prima, mano de obra directa y costos indirectos de fabricación', 'Fijos y variables', 'Directos e indirectos'],
        'Los otros son los de fabricación (materia prima y materiales, MOD y costos indirectos de fabricación).', PRAC),
]

CAPITAL = [
    una('Sobre el patrimonio de la empresa, indique la afirmación correcta:', [
        'El patrimonio de una empresa incluye solamente sus derechos sobre deudas de sus clientes',
        'El patrimonio de una empresa se integra exclusivamente por los elementos materiales e inmateriales de la misma.',
        '*El patrimonio de una empresa comprende los bienes, derechos y obligaciones de la misma',
        'El patrimonio de una empresa comprende sus obligaciones o responsabilidades con bancos, empleados y proveedores'],
        'Patrimonio: bienes, derechos y obligaciones valorables en dinero. Activo = bienes y derechos; pasivo = obligaciones; PN = activo − pasivo.', AV23),
    una('El capital fijo (K) de la empresa...', [
        '*Son los bienes de uso que permanecen más de un año en la empresa y no se venden ni se transforman', 'Se consume en un acto de producción y se recupera con la venta',
        'Es el efectivo en caja', 'Es la materia prima en stock'],
        'Máquinas, edificios, rodados: sujetos a desgaste, a agotamiento o a ninguno de los dos (el terreno). Lo que se consume y vuelve con la venta es el capital circulante (G).', PRAC),
    una('¿A qué denominamos G\'?', [
        'Es la parte del G que no se cobra.', '*Es la parte del G que retorna a la empresa.', 'Es el capital fijo.', 'Es la parte del G que representa las ventas de la empresa.', 'Ninguna de las anteriores.'],
        'G\' es el capital circulante usado en cada etapa que vuelve a la empresa con las ventas (lo que se cobra). G\'\' es el que queda inmovilizado (stock y ventas no cobradas).', E2010),
    una('¿Qué se busca obtener con el Capital de la Empresa?', ['Mayor utilidad.', 'Mayor producción.', 'Mayor trabajo.', 'Mayores ventas.', '*Mayor rentabilidad.'],
        'La rentabilidad (R = U / (K + G)) mide cuánto deja cada peso invertido. Más utilidad o más ventas no sirven si para lograrlas hay que inmovilizar mucho más capital.', E2010),
    una('La rentabilidad económica de la empresa se calcula como:', [
        '*R = U / (K + G): la utilidad por cada peso de capital invertido', 'R = U / ventas', 'R = (K + G) / U', 'R = precio − costo'],
        'Para aumentarla sin cambiar la utilidad hay que reducir el capital circulante: menos stock de materia prima, de producción en proceso y de terminados, y cobrar antes.', PRAC),
    una('La velocidad de rotación del capital circulante es:', [
        '*N = T / n: cuántos ciclos productivos hace el mismo capital circulante en el período', 'N = n / T', 'El tiempo que tarda un ciclo productivo', 'La cantidad de unidades producidas en el año'],
        'T es el período (generalmente 12 meses) y n el tiempo de producción (el giro del dinero). Con n = 3,75 meses, N = 12 / 3,75 = 3,2 giros por año.', PRAC),
    una('¿Qué es G\'\' en el capital de la empresa?', [
        '*La parte del capital circulante que queda inmovilizada (stock y ventas sin cobrar)', 'La parte del circulante que vuelve con las ventas', 'El capital fijo', 'La utilidad del período'],
        'G = G\' + G\'\'. G\' retorna con las ventas cobradas; G\'\' queda inmovilizado. Cuanto menor es G\'\', menos capital hay que tener invertido.', PRAC),
    una('Un terreno, una mina y una máquina son capital fijo. Según su desgaste:', [
        '*La máquina está sujeta a desgaste, la mina a agotamiento y el terreno a ninguno de los dos', 'Los tres están sujetos a desgaste', 'El terreno está sujeto a agotamiento',
        'La mina está sujeta a desgaste y la máquina a agotamiento'],
        'Desgaste: pierde valor con el uso y el tiempo (se deprecia). Agotamiento: se va extrayendo (mina, pozo). El terreno no se desgasta ni se agota.', PRAC),
    una('Con gastos de explotación GE = $625.000 en el año y un tiempo de producción n = 3,75 meses, ¿cuánto capital circulante G hace falta?', [
        '*$195.312,50 (N = 12 / 3,75 = 3,2 giros)', '$625.000', '$166.666,67', '$2.000.000'],
        'N = T / n = 12 / 3,75 = 3,2; G = GE / N = 625.000 / 3,2 = <b>195.312,50</b>: como el circulante gira 3,2 veces por año, alcanza con tener invertida esa parte de los gastos.', PRAC),
    una('Con K = $137.500, G = $195.312,50, precio $6, costo unitario $5 y 125.000 unidades al año, ¿cuál es la rentabilidad?', [
        '*37,56 %', '20 %', '90,91 %', '64 %'],
        'B = (6 − 5) × 125.000 = 125.000; R = B / (K + G) = 125.000 / 332.812,50 = <b>37,56 %</b>: cada $100 invertidos (fijo + circulante) dejan $37,56 por año. Es el punto 3 del parcial de 2010.', PRAC),
    una('Para aumentar la rentabilidad económica de una empresa se debe...', [
        '*Reducir el capital circulante (stocks, producción en proceso, plazos de cobro)', 'Aumentar el capital fijo', 'Aumentar los stocks de materia prima', 'Alargar el tiempo de producción'],
        'Con la misma utilidad y menos capital inmovilizado, R = U / (K + G) sube. Por eso se trabaja en cada área: materia prima, producción en proceso, producción terminada y comercialización.', PRAC),
]

PROYECTO = [
    una('Las características de una inversión son:', [
        '*Los beneficios esperados, el tiempo en que se obtendrán y el riesgo de recuperarla', 'El precio, la cantidad y la calidad', 'El capital fijo y el circulante', 'Solo la ganancia esperada'],
        'Invertir es usar recursos actuales (que dan una ganancia segura) con la esperanza de una ganancia mayor en el futuro: beneficio, tiempo y riesgo.', PRAC),
    una('Un proyecto que añade al proceso productivo etapas anteriores o posteriores (por ejemplo, fabricar los envases propios) es de...', [
        '*Expansión por integración vertical', 'Expansión por integración horizontal', 'Reposición de activos existentes', 'Utilidad no conmensurable'],
        'Horizontal: aumentar la capacidad de lo mismo. Reposición: reemplazar máquinas obsoletas. Utilidad no conmensurable: su beneficio no se puede medir bien (publicidad).', PRAC),
    una('La factibilidad comercial de un proyecto se determina en la sub-etapa...', [
        '*Estudio de mercado', 'Ingeniería del proyecto', 'Localización', 'Financiamiento'],
        'Factibilidad comercial: que el producto se pueda vender en el mercado al que se apunta. Se ve en el estudio de mercado (consumidores, proveedores, competidores), la primera sub-etapa del proyecto definitivo.', E2010),
    una('La viabilidad técnica de un proyecto se determina en la sub-etapa...', [
        '*Ingeniería del proyecto', 'Estudio de mercado', 'Calendario de inversiones', 'Presupuesto de explotación'],
        'Viabilidad técnica: que el producto se pueda fabricar a un costo razonable con los métodos y tecnologías disponibles. Se define en la ingeniería del proyecto (el capital fijo de la empresa).', E2010),
    una('¿Qué viabilidad se determina en la sub-etapa Tamaño del proyecto?', ['*Financiera', 'Comercial', 'Técnica', 'Legal'],
        'El tamaño (la capacidad de producción) fija cuánto hay que invertir, y eso se tiene que poder financiar. Las sub-etapas Calendario de inversiones y Financiamiento también determinan la viabilidad financiera.', PRAC),
    una('¿Qué viabilidad se determina en la sub-etapa Localización?', ['*Legal y organizacional', 'Comercial', 'Técnica', 'Financiera'],
        'Dónde instalarse depende de lo que permiten las normas (zonificación, habilitaciones) y de cómo se organiza la empresa en ese lugar.', PRAC),
    una('El presupuesto de explotación (ingresos y costos previstos de cada año) determina la viabilidad...', ['*Económica y financiera', 'Comercial', 'Legal', 'Técnica'],
        'Con los ingresos y los costos previstos se ve si el proyecto da ganancia (económica) y si los flujos alcanzan para pagar lo que hay que pagar (financiera). Después viene la evaluación económica (VAN, TIR).', PRAC),
    una('¿Cuál es el orden de las etapas de un proyecto de inversión?', [
        '*Identificación de la idea, proyecto preliminar, proyecto definitivo, ingeniería y puesta en marcha', 'Proyecto definitivo, identificación de la idea, puesta en marcha',
        'Estudio de mercado, identificación de la idea, financiamiento', 'Puesta en marcha, proyecto preliminar, ingeniería'],
        'El proyecto definitivo tiene sus sub-etapas: estudio de mercado, tamaño, localización, ingeniería del proyecto, presupuesto de explotación, programa de trabajos, organización, calendario de inversiones, financiamiento y evaluación económica.', PRAC),
    una('¿Qué métodos de evaluación de proyectos NO tienen en cuenta el valor del dinero en el tiempo?', [
        '*Tasa de rendimiento contable y período de recupero', 'VAN y TIR', 'VAN y período de recupero', 'TIR y tasa de rendimiento contable'],
        'La TRC y el período de recupero suman pesos de distintos años como si valieran lo mismo. El VAN y la TIR descuentan los flujos con una tasa.', PRAC),
    una('La tasa de rendimiento contable (TRC) se calcula como:', [
        '*(Beneficio promedio − depreciación) / inversión total', 'Inversión / beneficio anual', 'Beneficio / ventas', 'VAN / inversión'],
        'Depreciación = valor del bien / años de vida útil. Si la TRC es mayor que la tasa de corte, se acepta. Con la máquina del parcial de 2010: (3.000 − 5.370 / 3) / 5.370 = 1.210 / 5.370 = 22,5 % &gt; 20 %.', PRAC),
    una('Un proyecto tiene un VAN negativo. Entonces:', [
        '*Se rechaza: lo que devuelve, descontado a la tasa de corte, no alcanza a cubrir la inversión', 'Se acepta siempre', 'Se reestudia', 'Hay que mirar solo el período de recupero'],
        'VAN = −I + Σ FF<sub>n</sub> / (1 + k)<sup>n</sup>. VAN &gt; 0 se acepta; VAN &lt; 0 se rechaza; VAN = 0 se reestudia.', PRAC),
    una('Una máquina cuesta $5.370, ahorra $3.000 por año durante 3 años y la tasa de corte es del 20 %. ¿Cuánto da el VAN?', [
        '*Unos $949: se recomienda la compra', 'Unos −$500: no conviene', 'Exactamente 0', '$3.630'],
        'VAN = −5.370 + 3.000 / 1,2 + 3.000 / 1,44 + 3.000 / 1,728 = −5.370 + 2.500 + 2.083,33 + 1.736,11 = <b>949,44</b> &gt; 0. Su TIR (≈ 31 %) es mayor que la tasa de corte y también mayor que el 25 % que pedía verificar el parcial de 2010.', PRAC),
    una('¿Qué es la TIR de un proyecto?', [
        '*La tasa que hace el VAN igual a cero; si es mayor que la tasa de corte, el proyecto se acepta', 'La tasa de interés del banco', 'El tiempo que tarda en recuperarse la inversión', 'El beneficio promedio sobre la inversión'],
        'Es la rentabilidad propia del proyecto. Se busca probando tasas (o interpolando) hasta que el VAN dé 0.', PRAC),
    una('El período de recupero de un proyecto...', [
        '*Es inversión / beneficio anual; se acepta si es menor que la vida útil (en la práctica, menor que la mitad)', 'Es el tiempo de vida útil de la máquina', 'Tiene en cuenta el valor del dinero en el tiempo', 'Es la tasa que hace el VAN igual a cero'],
        'Mide en cuánto tiempo vuelve la plata invertida. Con la máquina de 5.370 que ahorra 3.000 por año: 1,79 años, menos que los 3 de vida útil.', PRAC),
]

EXPOSICIONES = [
    vf('La sustentabilidad involucra el concepto del Triple Impacto.', True,
       'El triple impacto es el económico, el social y el ambiental, los tres pilares del desarrollo sostenible (así lo define también el teórico de macroeconomía).', EXPO),
    una('Las 3R incluyen los conceptos de:', ['Repensar, rediseñar y recomercializar', '*Reducir, reusar y reciclar', 'Redimensionar, recolocar y reimaginar'],
        'Reducir el consumo, reusar lo que se tiene y reciclar lo que ya no se usa (por ejemplo, confeccionar ropa nueva con telas en desuso).', EXPO),
    una('¿Cómo surge el concepto de Desarrollo Sustentable?', ['A partir de los Objetivos del Milenio', '*En el Informe «Nuestro Futuro Común»', 'En el año 2015'],
        'El Informe Brundtland («Nuestro Futuro Común», ONU, 1987) lo define: satisfacer las necesidades del presente sin comprometer las de las generaciones futuras. En 2015 se aprobaron los ODS (Agenda 2030).', EXPO),
    una('Los compromisos internacionales de Argentina en materia de emisiones de gases de efecto invernadero se basan en:', [
        '*La Convención Marco de las Naciones Unidas sobre el Cambio Climático (CMNUCC), la Conferencia de las Partes y las contribuciones determinadas a nivel nacional, según el Acuerdo de París ratificado mediante la Ley 27.270',
        'En leyes de Presupuestos Mínimos y Ordenanzas municipales solamente'],
        'Son compromisos internacionales: la Convención Marco y el Acuerdo de París, que la Argentina ratificó por ley.', EXPO),
    una('La Agenda 2030 establece como uno de sus objetivos «garantizar el acceso a una energía asequible, segura, sostenible y moderna para todos» (ODS 7). En este marco:', [
        'No se incluye entre las acciones el acceso a la energía como un derecho', '*La eficiencia energética es una de las áreas de acción más importantes', 'Las energías renovables no se relacionan con el ODS 7'],
        'El ODS 7 trabaja sobre el acceso universal, las energías renovables y la eficiencia energética.', EXPO),
]

# ═════════════════════════ 3º PARCIAL · MACROECONOMÍA ═════════════════════════
RENTA = [
    una('La Renta Nacional:', [
        'Refleja el valor monetario de los ingresos de los factores productivos.', 'Mide la situación económica de un país o región.', 'Es una medida de desarrollo.', '*Todas las anteriores son correctas.'],
        'Es el valor de los ingresos de los factores (salarios, rentas, intereses y beneficios) y se usa como medida de la actividad económica y del desarrollo.', MAC21),
    vf('La Renta Nacional se define como el Producto Nacional Neto a costo de factores (PNNcf) y puede calcularse desde el producto, desde el ingreso o desde el gasto, obteniéndose el mismo resultado en términos monetarios.', True,
       'Los tres enfoques miden lo mismo desde lados distintos: lo que se produce, lo que se cobra y lo que se gasta.', FORM),
    una('La Renta Nacional de un país:', [
        'Se calcula a través del producto ya que se relaciona con el Producto Bruto Interno (PBI).', 'Se calcula solamente a través del gasto público.',
        'Se calcula a través del ingreso ya que se relaciona con el Ingreso Neto Interno (YNI).',
        '*Puede calcularse desde el enfoque del producto, del gasto o del ingreso, de forma tal que se obtiene el mismo valor.'],
        'Producto = ingreso = gasto: es la identidad básica de la contabilidad nacional.', MAC21),
    una('Para calcular la Renta Nacional desde el Producto:', [
        '*Se deben sumar el total de productos finales en un período determinado.', 'Se deben sumar el total de productos e insumos en un período determinado.',
        'Se deben sumar el Consumo y la Inversión de una economía.', 'Se deben sumar los ingresos del Sector Privado y el Sector Público.'],
        'Solo los bienes finales (o el valor agregado de cada etapa); si se sumaran los insumos se contarían dos veces.', MAC21),
    una('El Producto Bruto Interno (PBI) se define como la sumatoria de:', [
        '*Valor Agregado Bruto de Productos Finales.', 'Valor Agregado Neto y Exportaciones Netas.', 'Consumo de las empresas del sector privado y Gasto del sector público.',
        'Valor Agregado Bruto menos Depreciaciones.'],
        'PBI = suma del valor agregado bruto (producción − insumos) de todas las etapas = valor de los bienes finales. Restar depreciaciones da el producto neto.', MAC21),
    una('Sobre el Producto Bruto Interno (PBI), se afirma que:', [
        'Mide la deuda externa de un país.', 'Incluye en su cálculo la producción de bienes intermedios.', '*Contabiliza bienes y servicios producidos en una región durante un período de tiempo.',
        'Contabiliza bienes y servicios que se comercializan con otros países.'],
        'Interno = producido dentro del territorio, sea por residentes o no; bruto = sin descontar depreciaciones. Los intermedios no entran.', MAC21),
    una('El Producto Bruto Interno (PBI) nos permite cuantificar:', [
        'La calidad de vida de la población', 'La distribución de la riqueza en una economía', '*Los productos finales de una economía',
        'Las externalidades negativas generadas por la actividad productiva'],
        'Mide producción, no bienestar: no dice cómo se reparte ni cuánto se contamina.', MAC21),
    una('El cálculo del Producto Bruto Interno (PBI) incluye:', [
        'La contaminación ambiental, considerada una externalidad negativa', 'La distribución de la riqueza de la población', '*Los bienes finales o de consumo generados por una economía',
        'Las actividades de voluntariado y externalidades positivas'],
        'Solo lo que pasa por el mercado y es final. Lo que no tiene precio (voluntariado, contaminación) queda afuera.', MAC21),
    una('La definición de Producto Bruto Interno (PBI):', [
        '*Prescinde de los costes ecológicos y sociales.', 'Considera las desigualdades en la distribución de la riqueza y género.',
        'Incluye una valoración de la calidad de vida de los habitantes de una región.', 'Incluye las destrucciones ocasionadas por catástrofes naturales, pero no las reconstrucciones.'],
        'Es una de sus críticas: no resta la contaminación ni el agotamiento de recursos. Una catástrofe no se descuenta, y la reconstrucción sí suma.', MAC21),
    una('¿Qué mide el PBI?', [
        '*El valor de todos los bienes y servicios finales producidos dentro de un país en un período (normalmente un año)', 'La producción de los residentes del país en cualquier parte del mundo',
        'Los ingresos del Estado', 'La riqueza acumulada del país'],
        'Es la producción económica total del territorio. La de los residentes, estén donde estén, es el producto <b>nacional</b> (PBN).', REP),
    una('La diferencia entre el PBI y el PBN radica en:', ['Las importaciones', '*Los servicios reales y financieros netos (las remesas con el exterior)', 'Ambas', 'Ninguna'],
        'PBN = PBI + remesas netas del exterior (lo que cobran los factores nacionales afuera menos lo que cobran los extranjeros acá: utilidades, intereses, salarios).', REP),
    una('¿Qué diferencia hay entre una magnitud a precios de mercado (pm) y a costo de factores (cf)?', [
        '*A precios de mercado incluye los impuestos indirectos netos de subsidios; a costo de factores, no', 'A precios de mercado no tiene en cuenta la inflación', 'A costo de factores incluye las depreciaciones',
        'No hay diferencia'],
        'pm es lo que paga el consumidor y cf lo que reciben los productores: X pm = X cf + impuestos indirectos − subsidios. Lo mismo vale para el GBI pm y el GBI cf.', REP),
    una('Es lo mismo PBI que:', ['PBI a costo de factores', 'PBI a precios de mercado', 'PBI per cápita', '*Ninguna: todos son diferentes'],
        'El PBI a secas se usa a precios de mercado, pero cf, pm y per cápita (dividido por la población) son magnitudes distintas.', REP),
    una('Si hay un saldo de remesas externas negativo, el PNN pm será:', [
        'Mayor al PNI cf más las depreciaciones.', '*Menor al PBI pm menos las depreciaciones.', 'Mayor al PBN cf más los impuestos indirectos netos.', 'Mayor al PNI pm.', 'Ninguno anterior.'],
        'PNN pm = PBI pm − depreciaciones + remesas. Con remesas negativas queda por debajo de PBI pm − depreciaciones (que es el PNI pm).', E2306),
    una('Si hay un saldo de remesas negativo, el PNI pm será:', [
        '*Mayor al PNN cf más los impuestos indirectos netos.', 'Mayor al PNI cf.', 'Menor al PNN cf.', 'Menor al PBN pm menos las depreciaciones.', 'Ninguna de las anteriores.'],
        'PNI pm es el producto neto interno: PBI pm − depreciaciones. El nacional suma las remesas: PNN pm = PNI pm + remesas; con remesas negativas, PNI pm &gt; PNN pm = PNN cf + impuestos indirectos netos. La b) depende del signo de los impuestos indirectos, y la d) es el mismo PNN pm, que es menor.', CLS),
    una('Si hay un saldo de impuestos indirectos netos positivo, el PBI pm será:', [
        'Igual al PBN cf menos el saldo de remesas externas.', '*Mayor al PNI cf más las depreciaciones.', 'Menor al PBI cf.', 'Menor al PBI cf más los impuestos indirectos netos.', 'Ninguna anterior.'],
        'PNI cf + depreciaciones = PBI cf, y PBI pm = PBI cf + IIN; con IIN &gt; 0, PBI pm &gt; PBI cf. La d) da igual, no menor.', E2311),
    una('Si hay un saldo de remesas externas positivo, con impuestos indirectos netos negativos, el PBI pm será:', [
        'Mayor al PNI pm más las depreciaciones.', 'Menor al PNI cf más los impuestos indirectos netos.', '*Menor al PBI pm menos los impuestos indirectos netos.', 'Mayor al PBN pm.', 'Ninguna anterior.'],
        'Con IIN &lt; 0, restar los IIN es sumar: PBI pm − IIN &gt; PBI pm. La a) da igual; la b) es el PNI pm, que es menor; y el PBN pm es mayor porque las remesas son positivas.', E16),
    una('Si hay un saldo de remesas positivo, el PBI pm será:', [
        'Menor al PBI pm menos los impuestos indirectos netos.', 'Mayor al PNI pm más las depreciaciones.', '*Menor al PBN cf más los impuestos indirectos netos.', 'Mayor al PBN pm.', 'Ninguna anterior.'],
        'PBN cf + impuestos indirectos netos = PBN pm = PBI pm + remesas; con remesas &gt; 0 queda por encima del PBI pm. La b) da igual (PNI pm + depreciaciones = PBI pm), no mayor.', CLS2),
    una('De las siguientes remuneraciones, ¿cuál pertenece al Factor Trabajo?', ['Impuestos.', 'Interés.', 'Renta.', 'Beneficio.', '*Ninguna de las anteriores.'],
        'Al trabajo le corresponde el <b>salario</b>. Interés → capital; renta → tierra; beneficio → empresario; el impuesto no es remuneración de un factor.', E16),
    una('El YBI a costo de factores se calcula como:', ['Salario + Beneficios', 'Consumo + Gasto Público + Inversión', '*Salario + Alquiler + Interés + Beneficios', 'Productos − Insumos'],
        'Enfoque del ingreso: lo que cobran los cuatro factores. C + G + I (+ X − M) es el enfoque del gasto y productos − insumos, el del producto.', FORM),
    vf('El ingreso (Y) privado se define como la sumatoria de los ingresos producidos por los factores: el alquiler de la tierra, el interés del capital y los salarios y beneficios por los servicios que presta.', True,
       'Renta (tierra) + interés (capital) + salario (trabajo) + beneficio (empresario).', FORM),
    vf('El YNN cf (ingreso nacional neto a costo de factores) resulta de la sumatoria de las remuneraciones a los factores productivos nacionales en un período.', True,
       'Es la renta nacional: salarios + rentas + intereses + beneficios de los factores nacionales.', E16),
    vf('El PBI cf es la diferencia entre la producción bruta del país y los insumos necesarios para lograrla.', True,
       'Producción bruta − insumos (consumo intermedio) = valor agregado, que es lo que cobran los factores.', E2311),
    vf('Si el PBI a precios nominales de un país es de $10.000 en el año 1 y de $12.000 en el año 2, podemos afirmar que hubo crecimiento económico.', False,
       'El nominal sube también por inflación. El crecimiento se ve en el PBI real (a precios constantes): si los precios subieron 20 % o más, no creció.', E16),
    vf('El Ingreso Per Cápita permite evaluar la distribución del ingreso de la población.', False,
       'Es un promedio (ingreso / población): no dice cómo se reparte. La distribución se mide con la curva de Lorenz o el índice de Gini.', CLS2),
    una('Si el ingreso per cápita (en términos reales) pasó de $3.000 en el año 1 a $3.500 en el año 3, podemos decir que:', [
        'Hay un mayor nivel de empleo.', 'Hay una distribución equitativa del ingreso.', '*El nivel de actividad económica ha aumentado.', 'La gente dispone de mayor ingreso disponible.', 'Descendió la Tasa de Desempleo.'],
        'Más ingreso real por habitante = la economía produce más por persona. No dice nada del empleo ni de cómo se reparte, ni del ingreso disponible (depende de los impuestos).', CLS),
    una('La Contabilidad Nacional:', [
        'Proporciona datos del mercado laboral.', 'Suma las transacciones generadas con el sector externo.', '*Es un registro sistematizado de las transacciones de la vida económica de un país.',
        'Suma las transacciones realizadas por los agentes de todos los sectores exceptuando el Sector Público.'],
        'Registra todas las transacciones de todos los sectores (también el público y el externo) para medir el producto, el ingreso y el gasto.', MAC21),
    una('Si la Inversión es el destino del ahorro, se puede afirmar que:', [
        'Un país progresa cuando la Inversión Neta Interna es menor a cero.', '*La Inversión de Reposición representa la depreciación del capital.',
        'La Inversión Bruta Interna se calcula como la diferencia entre la Inversión Neta Interna y la Inversión de Reposición.', 'Un aumento en la Inversión Bruta Interna implica una disminución del Producto Bruto Interno (PBI).'],
        'La inversión de reposición repone lo que se gastó (la depreciación). IBI = INI + reposición; si la INI es negativa, el capital se achica.', MAC21),
    una('Respecto del Ahorro, considerado en economía como Inversión, se puede afirmar que:', [
        'La Inversión Neta Interna representa el valor de la depreciación de los bienes de capital.', 'Un país progresa cuando la Inversión Neta Interna es menor a cero.',
        '*La Inversión Neta Interna se calcula como la diferencia entre la Inversión Bruta Interna y la Inversión de Reposición.', 'Un aumento en la Inversión Bruta Interna implica una disminución del Producto Bruto Interno (PBI).'],
        'INI = IBI − reposición: lo que realmente aumenta el capital del país. Más inversión suma al PBI (es parte del gasto).', MAC21),
    vf('De las funciones Consumo y Ahorro, es correcto afirmar que la suma de la propensión marginal al consumo y la propensión marginal al ahorro es siempre mayor que 1.', False,
       'Cada peso extra de ingreso se consume o se ahorra: PMgC + PMgS = <b>1</b>.', FORM),
    una('Indique cuáles de las siguientes variables macroeconómicas se consideran indicadores de desarrollo, pero no de calidad de vida:', [
        '*Curva de Lorenz y Producto Bruto Interno per cápita (PBI per cápita)', 'Producto Bruto Interno (PBI) y Huella de Carbono', 'Índice de Desarrollo Humano (IDH) y Huella Hídrica'],
        'El PBI per cápita y la curva de Lorenz miden ingreso y su reparto. El IDH (salud, educación, ingreso) y las huellas de carbono e hídrica hablan de la calidad de vida.', FORM),
    una('Son indicadores de calidad de vida:', ['Curva de Lorenz y PBI per cápita', '*Índice de Desarrollo Humano y Huella Hídrica', 'Tipo de cambio y Curva de Lorenz', 'PBI y tipo de cambio'],
        'El IDH combina esperanza de vida, educación e ingreso; las huellas (hídrica, de carbono) miden el impacto ambiental. También vale «IDH y Huella de Carbono».', FORM),
    vf('El Deflactor del PBI es el cociente entre PBI nominal y PBI real, generalmente se expresa como tasa (%) y refleja las variaciones de precios de bienes consumidos, de capital, del sector privado y del sector público.', True,
       'Deflactor = PBI nominal / PBI real × 100. A diferencia del IPC, abarca todos los bienes del PBI, no solo la canasta del consumidor.', MAC21),
    vf('La Paridad de Poder Adquisitivo (PPA) sirve para comparar la producción de bienes y servicios tomando en cuenta las variaciones de los precios, para lo cual se corrige el PBI y se eliminan los tipos de cambio: una apreciación o depreciación de la moneda no afecta al PBI PPA, porque se toma como base una canasta de productos valuada a los precios de EE. UU., el país de referencia.', True,
       'Compara lo que se puede comprar con cada moneda en su país, sin que una devaluación distorsione la comparación entre países.', FORM),
    una('La economía verde hace mención a:', [
        'Al avance tecnológico y el cuidado ambiental.', '*Mejoramiento del bienestar humano, equidad social y reducir los riesgos ambientales.',
        'La tendencia a adquirir, gastar y consumir bienes no siempre necesarios.', 'Reducir los riesgos ambientales.'],
        'Definición del PNUMA: mejora el bienestar y la equidad social a la vez que reduce los riesgos ambientales. La tercera opción es el consumismo.', MAC21),
    vf('Son herramientas que promueve la economía verde para el desarrollo sostenible: los incentivos fiscales, como las subvenciones verdes y los impuestos sobre las emisiones de carbono; la regulación de los sectores que consumen muchos recursos; y la inversión pública en infraestructura sostenible.', True,
       'Son los instrumentos de política para orientar la producción hacia lo sostenible.', MAC21),
    vf('El desarrollo sostenible se define como aquel que respeta los recursos naturales, permite la regeneración de los ecosistemas, y se funda en tres aspectos fundamentales: social, económico y ambiental.', True,
       'Los tres pilares (el triple impacto).', MAC21),
    una('La economía negra analiza economías ilegales como:', ['*El tráfico de armas.', 'La evasión de impuestos.', 'Todas las anteriores son correctas.', 'El trabajo informal.'],
        'Negra: actividades ilegales en sí mismas (armas, drogas, trata). El trabajo informal es la economía <b>gris</b>.', MAC21),
    una('La economía gris:', [
        'Analiza economías ilegales (tráfico de armas, terrorismo, etc.)', 'Tiene por objetivo estudiar el avance tecnológico para reducir costos.',
        '*Analiza trabajos informales, que generan empleo en las economías en desarrollo.', 'Todas las anteriores son correctas.'],
        'Gris: actividades legales hechas en negro (sin registrar). Las ilegales son la economía negra.', MAC21),
]

PUBLICO = [
    una('El Sector Público cumple ciertas funciones en la economía de un país:', [
        'Solamente brinda Justicia, Seguridad y Defensa e incorpora otras funciones ligadas a la economía en épocas extraordinarias (guerras, pandemia, etc.).',
        'Solamente brinda Justicia, Seguridad y Defensa.', '*Su finalidad es modificar o controlar las conductas privadas', 'Ninguna es correcta'],
        'Además de las funciones clásicas, interviene para corregir fallas de mercado, redistribuir el ingreso y regular conductas privadas (precios, ambiente, competencia).', MAC21),
    una('En economía la intervención estatal permite:', [
        'Generar la implementación de nuevas tecnologías para el cuidado del ambiente mediante la regulación a la actividad productiva',
        'A través de impuestos asignar renta beneficiando el acceso a la salud y educación a los sectores más necesitados de la sociedad',
        '*Incrementar la eficacia de los mercados en casos de fallas, asignar renta o distribuir la riqueza a los sectores más vulnerables de la sociedad y regular para cuidar el ambiente, entre otras cuestiones',
        'Incrementar la eficacia en ausencia de competencia y presencia de externalidades negativas'],
        'Es la opción completa: eficiencia (fallas de mercado), equidad (distribución) y regulación. Las otras son partes de esa misma idea.', MAC21),
    una('En economía, a través de la intervención estatal:', [
        'Se establece el funcionamiento de la Administración Pública.', 'Solamente se establecen precios máximos.', 'Los precios máximos benefician a los productores.',
        '*Se regulan procedimientos, productos y mercados.'],
        'La regulación abarca entrada y salida de mercados, precios, calidad, ambiente y licencias. Los precios máximos benefician a los consumidores.', MAC21),
    vf('A través de la regulación se lleva a cabo el control de entrada y salida de mercados, tal como la oferta del producto, el control de precios y calidades, la protección del ambiente, el otorgamiento de licencias, permisos y autorizaciones.', True,
       'Son ejemplos de regulación estatal.', MAC21),
    vf('El estado interviene en la distribución de la riqueza a través del sistema impositivo; de gastos y transferencias; y directamente en el control de precios estableciendo precios máximos y mínimos. Se puede medir la distribución de la riqueza a través de la Curva de Lorenz.', True,
       'Impuestos progresivos, gasto social y control de precios son las herramientas; la curva de Lorenz (y el índice de Gini) lo miden.', MAC21),
    una('Cuando el Estado establece una multa a una empresa química por los vertidos tóxicos que produce, está:', [
        'Produciendo un bien público', 'Eliminando una externalidad negativa', '*Internalizando una externalidad negativa', 'Eliminando una externalidad positiva'],
        'La multa hace que la empresa pague el costo que le causaba a terceros: lo «internaliza». No lo elimina (puede seguir contaminando y pagar).', REP),
    vf('Para calcular el ingreso público se consideran los ingresos genuinos del sector público, donde los más importantes son los tributos o contribuciones que realizamos para el cumplimiento de los fines del Estado: seguridad, justicia, salud, educación, entre otros.', True,
       'Recursos genuinos: impuestos, tasas y contribuciones (no el endeudamiento ni la emisión).', MAC21),
    una('Los impuestos:', [
        'Requieren de una actividad del Estado como contraprestación al pago del contribuyente', 'Existen impuestos nacionales, provinciales y municipales', 'El legislador no puede crear impuestos',
        '*Son obligaciones surgidas de la potestad tributaria del Estado para cumplir con sus fines: brindar seguridad, justicia, salud y educación'],
        'El impuesto no tiene contraprestación directa (la que la tiene es la tasa). Los municipios no cobran impuestos sino tasas; los crean las leyes.', MAC21),
    una('Los impuestos reciben como contraprestación:', ['Un servicio.', 'Un salario.', 'Un bien.', 'Una renta.', '*Ninguna anterior.'],
        'Se paga sin recibir nada a cambio en forma directa; la contraprestación (un servicio) es propia de la tasa.', E2306),
    una('Las tasas:', [
        'Son tributos trasladables a precios.', '*Generan una contraprestación cierta de un servicio público.', 'Son rentas.', 'Se originan en manifestaciones ciertas de la capacidad tributaria.', 'Ninguna anterior.'],
        'La tasa se paga por un servicio concreto (alumbrado, barrido, una partida). Lo trasladable a precios son los impuestos indirectos.', CLS),
    una('Un impuesto se considera progresivo cuando:', [
        'Todos los contribuyentes aportan un monto igual.', 'El porcentaje para aportar no depende de la renta del contribuyente.', '*A mayor renta del contribuyente aporta un porcentaje mayor.',
        'A mayor renta del contribuyente aporta un porcentaje menor.'],
        'Progresivo: la alícuota sube con el ingreso (Ganancias). Proporcional: el mismo porcentaje para todos. Regresivo: pesa más en los que menos tienen (en la práctica, el IVA).', MAC21),
    una('Los impuestos directos:', [
        '*Son progresivos en función de la redistribución del ingreso.', 'Son tributos trasladables a precios.', 'Generan una contraprestación de un servicio público.', 'a) y c) son correctas.', 'Ninguna anterior.'],
        'El que gana o tiene más paga una proporción mayor (Ganancias, Bienes Personales). Los trasladables a precios son los indirectos y la contraprestación es de la tasa.', E16),
    una('Los impuestos directos gravan:', ['El consumo, como el Impuesto al Valor Agregado.', 'La renta y el consumo.', 'El consumo, la renta y la propiedad.', '*La renta, las sucesiones y la propiedad.'],
        'Gravan una manifestación directa de capacidad contributiva: lo que se gana o lo que se tiene. El consumo lo gravan los indirectos.', MAC21),
    una('Los Impuestos indirectos gravan:', ['La propiedad, como inmobiliario y automotores.', '*El consumo, como el Impuesto al Valor Agregado (IVA)', 'La renta y las sucesiones.', 'La renta y la propiedad, como ganancias e inmobiliario.'],
        'Gravan el consumo y se trasladan al precio: el que lo paga es el consumidor final.', MAC21),
    una('¿Cuál de los siguientes es un impuesto directo?', ['IVA', 'Impuestos específicos (internos)', '*Impuesto a las Ganancias', 'Todos'],
        'Ganancias grava la renta. El IVA y los impuestos específicos (combustibles, cigarrillos) gravan el consumo: son indirectos.', REP),
    una('En el Sistema Tributario Argentino:', [
        'Los impuestos aduaneros corresponden a la nación y son coparticipables', '*La nación recauda los impuestos indirectos que son coparticipables',
        'Las provincias y los municipios recaudan impuestos indirectos', 'Los impuestos aduaneros corresponden a las provincias'],
        'La Nación recauda los indirectos (IVA) y los coparticipa con las provincias. Los aduaneros son exclusivos de la Nación y no se coparticipan.', FORM),
    una('Sobre quién cobra cada tributo en el Sistema Tributario Argentino, indique la opción correcta:', [
        'Los impuestos directos como el IVA son coparticipables', 'Los impuestos indirectos corresponden a las provincias y no son coparticipables',
        '*Los municipios cobran tasas, por ejemplo al alumbrado público', 'Los aranceles a la importación y las retenciones corresponden a las provincias'],
        'Los municipios cobran tasas por servicios. El IVA es indirecto y los aranceles y retenciones son de la Nación.', MAC21),
    una('La presión tributaria aumenta cuando:', [
        'Aumenta la recaudación tributaria', 'Disminuye la recaudación tributaria y aumenta el PBI', 'El PBI crece a una tasa mayor que la recaudación tributaria',
        '*La recaudación tributaria crece a una tasa mayor que el PBI'],
        'Presión tributaria = recaudación / PBI. Sube solo si la recaudación crece más rápido que el PBI; si crecen igual, no cambia.', REP),
    una('La financiación del gasto público:', ['Siempre genera déficit público', 'Se realiza emitiendo deuda pública', '*Se realiza con ingresos públicos', 'Se realiza aumentando la cantidad de dinero del país'],
        'El gasto se financia con los recursos públicos (sobre todo tributos). La deuda o la emisión se usan cuando esos ingresos no alcanzan (déficit).', REP),
    una('El presupuesto público se define como:', [
        '*Documento contable que recoge las previsiones para el siguiente ejercicio de todas las operaciones que suponen ingresos y gastos para el sector público',
        'Documento contable que recoge las previsiones de aquellas operaciones que generan el déficit público', 'Documento contable que recoge las previsiones de aquellas operaciones que obligan a la emisión de deuda pública',
        'Documento contable que recoge los ingresos y gastos públicos que sufren variaciones respecto del año anterior'],
        'Es el plan de gobierno en números: todos los ingresos y gastos previstos para el ejercicio. Lo diseña el Ejecutivo y lo aprueba por ley el Congreso.', REP),
    vf('El Presupuesto puede definirse como el Plan de Gobierno, lo diseña el Poder Ejecutivo y lo aprueba mediante ley el Poder Legislativo. En caso de no aprobarse por ley, el Poder Ejecutivo puede implementarlo igual.', False,
       'Si no se aprueba, no se puede aplicar ese presupuesto: se prorroga el del año anterior.', MAC21),
    una('Se entiende por Cuenta de Inversión:', [
        'Al Presupuesto cuando no fue aprobado por ley.', 'Al Presupuesto que no pudo ejecutarse durante un periodo determinado.', 'Al Plan de Gobierno aprobado mediante ley de Presupuesto para un período determinado.',
        '*Al Presupuesto efectivamente ejecutado durante un periodo determinado, que debe aprobarse por ley.'],
        'Es la rendición de cuentas: lo que realmente se gastó y recaudó, que el Congreso también aprueba.', MAC21),
    vf('El gasto corriente es aquel que se destina a bienes de capital, cuya financiación supera un período fiscal.', False,
       'Ese es el gasto de <b>capital</b> (obras, equipamiento). El corriente es el de funcionamiento (sueldos, bienes de consumo, intereses).', FORM),
    una('En caso de déficit fiscal, para lograr el equilibrio el gobierno puede:', [
        '*Aumentar los impuestos y disminuir el gasto público.', 'Aumentar el gasto corriente y así expandir la economía en general.', 'Disminuir los impuestos y activar el sector privado.',
        'Fijar nuevos impuestos para aumentar su recaudación y contraer la economía, afectando en particular al sector privado.'],
        'Déficit = gasto &gt; recursos: hay que subir los recursos o bajar el gasto. Las otras opciones lo agrandan.', MAC21),
    vf('El déficit fiscal resulta de la diferencia entre recursos genuinos y el gasto público de un país.', True,
       'Recursos genuinos (impuestos, tasas, contribuciones) − gasto público = saldo fiscal; si es negativo, hay déficit.', E2306),
    vf('El déficit global resulta de la suma del déficit fiscal más el déficit externo de un país.', False,
       'El resultado global del sector público es el resultado primario menos los intereses de la deuda. El déficit externo es otra cosa (balanza de pagos).', CLS),
    una('¿Cuál es la principal obligación financiera que debe afrontar el Estado cuando obtiene un Superávit Fiscal?', [
        'Aumentar los salarios del sector público.', 'La inversión pública.', 'Constituirlo en reservas.', '*Pagar la deuda pública e intereses.', 'Subsidiar al sector exportador.'],
        'Lo que pide es una <u>obligación financiera</u>: la deuda y sus intereses ya están comprometidos y, si no se pagan, la deuda crece. La inversión pública es un buen destino, pero no una obligación.', E2306),
    una('El superávit fiscal de un país se puede asignar como mejor destino a:', [
        'Otorgar subsidios al sector exportador.', 'Aumentar los salarios de los empleados públicos.', 'Constituirlo en reservas.', 'Pago de intereses y deuda externa privada.', '*Inversión en infraestructura.'],
        'El Estado no tiene fines de lucro: el superávit vuelve a la sociedad como inversión pública, que además genera empleo y crecimiento. La deuda externa <u>privada</u> la pagan las empresas, no el Estado.', E16),
    una('La Deuda Pública se considera externa cuando:', [
        'Se establece su cumplimiento en pesos', 'El acreedor es una persona física o jurídica nacional', '*El acreedor es una persona física o jurídica extranjera',
        'Siempre que sea contraída por el gobierno de un país sin importar quien sea el acreedor'],
        'Lo que define si es externa es quién es el acreedor (no residente), no la moneda.', MAC21),
    vf('Cuando un estado entra en default, ante el no pago de sus obligaciones, puede llevar a cabo un proceso de renegociación de deuda que implica tasas de interés más bajas ante mayor riesgo.', False,
       'A mayor riesgo, los acreedores piden tasas <b>más altas</b>. La renegociación suele alargar plazos o quitar capital, pero el riesgo encarece el crédito.', FORM),
]

EXTERNO = [
    una('La balanza de pagos es:', [
        '*Un registro contable que refleja las transacciones económicas de un país con el resto del mundo en un año', 'Una estadística de las relaciones económicas del interior del país',
        'El registro de las exportaciones solamente', 'Todas correctas'],
        'Registra todo lo que entra y sale con el exterior: bienes, servicios, rentas, transferencias, capital y activos financieros.', REP),
    una('La Balanza de Pagos está compuesta por las cuentas:', [
        'Mercaderías, transferencias unilaterales y servicios.', 'Créditos, amortizaciones e inversiones.', '*Financiera, capital y corriente.', 'Inversiones, créditos y comercio.', 'Ninguna anterior.'],
        'Cuenta corriente (bienes, servicios, rentas y transferencias), cuenta capital (transferencias de capital y activos no producidos, como patentes) y cuenta financiera (inversiones, préstamos, reservas).', CLS),
    una('La Balanza de Pagos:', [
        'En la cuenta de capital se registran transacciones de montos importantes como turismo, transporte y comunicaciones.',
        'Se puede definir como una serie de registros contables sistematizados de las transacciones propias del sector público.', 'En la cuenta de capital se registran las importaciones.',
        '*En la cuenta corriente registra la balanza comercial (exportaciones e importaciones) y la balanza de servicios, entre los que se incluye el turismo y las comunicaciones.'],
        'Bienes y servicios (turismo, fletes, seguros, comunicaciones) van en la cuenta corriente. La balanza registra todas las transacciones con el exterior, no solo las del sector público.', MAC21),
    una('En la balanza de pagos, el pago de patentes de invención (la compra de la patente) va en la...', ['Cuenta corriente', '*Cuenta capital', 'Cuenta financiera', 'Ninguna'],
        'Comprar una patente es adquirir un activo no producido: cuenta capital. Pagar regalías (royalties) por usarla es un servicio: cuenta corriente.', E2306),
    una('En la balanza de pagos, el cobro de royalties (regalías por el uso de una patente o una marca) va en la...', ['*Cuenta corriente', 'Cuenta capital', 'Cuenta financiera', 'Ninguna'],
        'Es un servicio (cargos por el uso de la propiedad intelectual). Si se vendiera la patente, sería cuenta capital.', E16),
    una('En la balanza de pagos, las remesas de inmigrantes (el dinero que mandan a sus familias) van en la...', ['*Cuenta corriente', 'Cuenta capital', 'Cuenta financiera', 'Ninguna'],
        'Son transferencias corrientes (ingreso secundario), no capital.', E2311),
    una('En la balanza de pagos, un crédito del FMI, del BID o la amortización de un préstamo va en la...', ['Cuenta corriente', 'Cuenta capital', '*Cuenta financiera', 'Ninguna'],
        'Los préstamos y sus amortizaciones son activos y pasivos financieros. Los <b>intereses</b> del préstamo, en cambio, son renta: cuenta corriente.', E2306),
    una('En la balanza de pagos, los fletes pagados en dólares y los seguros cobrados en divisas van en la...', ['*Cuenta corriente', 'Cuenta capital', 'Cuenta financiera', 'Ninguna'],
        'Son servicios (transporte y seguros), dentro de la cuenta corriente.', E2306),
    una('En la balanza de pagos, la compra de acciones de una empresa extranjera o de títulos de EE. UU. va en la...', ['Cuenta corriente', 'Cuenta capital', '*Cuenta financiera', 'Ninguna'],
        'Es inversión de cartera: un activo financiero. Los dividendos que paguen después irán a la cuenta corriente.', CLS),
    una('Cuando un país incurre en un déficit de cuenta corriente, sabemos que también:', [
        'Está incurriendo en un déficit comercial', 'Está prestando al resto del mundo', '*Está endeudándose con el resto del mundo (o usando reservas)', 'Está superando un superávit comercial'],
        'Si paga al exterior más de lo que cobra, la diferencia se financia con la cuenta financiera: préstamos, inversiones que entran o reservas. Puede tener déficit corriente con superávit comercial (por los intereses, por ejemplo).', REP),
    una('¿Qué sucede en la cuenta corriente cuando hay superávit comercial?', [
        '*Suma un saldo positivo: las exportaciones superan a las importaciones', 'Queda siempre en déficit', 'No cambia, porque el comercio va en la cuenta financiera', 'Se reduce la deuda automáticamente'],
        'La balanza comercial es parte de la cuenta corriente; su superávit aporta divisas (aunque el saldo final de la cuenta depende también de servicios, rentas y transferencias).', REP),
    una('En caso de déficit de la Balanza de Pagos, el gobierno puede:', [
        'Prestar dinero a otros países y recibir el interés.', 'Incrementar las reservas, a cargo del Banco Central de la República Argentina', 'Adquirir bienes de capital y registrarlos en la Cuenta Corriente.',
        '*Solicitar financiamiento a Bancos u Organismos Internacionales.'],
        'Si salen más divisas de las que entran, hay que financiar la diferencia: con préstamos (FMI, bancos) o usando reservas, que bajan.', MAC21),
    una('Los saldos positivos de nuestra Balanza Comercial se pueden asignar como mejor destino a:', [
        '*Pago de intereses y deuda externa.', 'Inversión en bienes de capital.', 'Financiar el déficit fiscal.', 'Aumentar los salarios de los empleados públicos.', 'Otorgar subsidios al sector exportador.'],
        'El superávit comercial trae divisas. La deuda externa y sus intereses se pagan en divisas, y si no se pagan crecen; los pesos (salarios, déficit fiscal) no se pagan con dólares.', E2311),
    una('La Teoría de las ventajas comparativas explica:', [
        'Cómo a través del comercio internacional, algunos países pierden y otros ganan.', 'Cómo cada país genera mayor eficiencia si produce todo lo que va a consumir.',
        '*Que por más que un país sea más eficiente que el otro, la especialización y el intercambio de bienes beneficia a ambos países.', 'Cómo los aranceles y retenciones benefician al país con más y mejores productos.'],
        'Ricardo: aunque un país sea mejor en todo (ventaja absoluta), conviene que cada uno se especialice en lo que es <b>relativamente</b> más eficiente (menor costo de oportunidad) e intercambie.', MAC21),
    una('El principio de las ventajas comparativas sostiene que cada país se concentrará en la producción de los bienes en los que resulta más eficiente respecto de otro; en consecuencia:', [
        'Importará los bienes en los que resulte comparativamente más eficiente.', 'Exportará los bienes en los que resulte comparativamente menos eficiente.',
        '*Exportará los bienes en los que resulte comparativamente más eficiente.', 'Importará bienes sin considerar su eficiencia productiva.'],
        'Exporta aquello en lo que tiene ventaja comparativa e importa lo demás.', MAC21),
    una('La teoría de las ventajas comparativas:', [
        '*Se basa en un intercambio según su eficiencia comparativa y relativa y permite predecir la dirección del comercio internacional',
        'No permite predecir la dirección del comercio según patrones de especialización de los países', 'Si un país es más eficiente en todo lo que produce, no le conviene intercambiar con otro país',
        'Fundamenta el comercio internacional solo en función del gusto y las costumbres de los países'],
        'Sabiendo dónde tiene cada país ventaja comparativa se puede predecir qué exporta y qué importa.', FORM),
    una('Cuando los países intercambian bienes:', [
        'Solo lo hacen en los casos en que se encuentren en igualdad de producción.', 'No obtienen mayores ventajas a través del intercambio.',
        '*Se benefician a través de economías de escala y crean una serie de ventajas significativas para la producción de esos bienes.', 'No presentan diferencias en los gustos ni preferencias de cada sociedad.'],
        'Al especializarse producen más de menos cosas, bajan sus costos (economías de escala) y ganan con el intercambio.', MAC21),
    una('En una economía abierta:', [
        'Los países pueden intercambiar bienes y servicios entre sí sin que existan barreras arancelarias', 'El comercio internacional se fundamenta en las sociedades que se autoabastecen',
        '*Los países intercambian bienes según sus ventajas comparativas, especializándose en aquello en lo que son más eficientes',
        'Los países intercambian bienes porque las sociedades presentan diferentes preferencias o gustos, aun en igualdad de condiciones de producción'],
        'Abierta significa que comercia con el resto del mundo, no que no haya aranceles.', FORM),
    una('El tipo de cambio:', [
        'Comprador menos vendedor es la cantidad de pesos necesaria para adquirir un dólar', '*Es el precio de la divisa e indica su abundancia o escasez relativa',
        'Nominal es un indicador del precio de una canasta de bienes y servicios de un país respecto de otro', 'Real es el costo de la intermediación del agente cambiario'],
        'Es el precio de una moneda en términos de otra; sube cuando la divisa escasea. La comparación de canastas es el tipo de cambio <b>real</b>.', FORM),
    vf('El tipo de cambio Real se puede definir como la cantidad de moneda nacional necesaria para adquirir una unidad de moneda extranjera, a valor comprador y vendedor; la diferencia es el margen que representa el costo de la intermediación.', False,
       'Eso describe el tipo de cambio <b>nominal</b> (comprador y vendedor). El real compara el poder adquisitivo: lo que se compra con cada moneda.', FORM),
    vf('El tipo de cambio considerado Efectivo o de bolsillo es el efectivamente cobrado por el exportador y pagado por el importador y se calcula a partir del tipo de cambio nominal y los aranceles, gravámenes o derechos al comercio exterior que deba abonar.', True,
       'Exportador: nominal − retenciones. Importador: nominal + aranceles.', MAC21),
    vf('El tipo de cambio de paridad técnica es el determinado por la relación entre la base monetaria y las reservas existentes en el Banco Central.', False,
       'BM / reservas mide cuántos pesos hay por cada dólar de reserva (el respaldo de la moneda); no es un tipo de cambio de mercado. La paridad compara precios: lo que se compra con cada moneda en cada país.', E2306),
    una('Si el euro (€) representa el 125 % del precio del dólar (us$) en el mercado americano de divisas, con aranceles del 15 %, ¿cuál es el tipo de cambio del € con respecto al us$?', [
        '*1 € = 1,44 us$: es el tipo de cambio efectivo (del importador)', '1 € = 1,25 us$: nominal', '1 € = 1,06 us$: efectivo del exportador', '1 € = 0,80 us$: real'],
        'Nominal: 1 € = 1,25 us$. Con aranceles se suma: 1,25 × 1,15 = 1,4375 ≈ <b>1,44 us$</b>, lo que paga de verdad el importador.', CLS),
    una('Si el franco suizo (Fr) representa el 88,20 % del precio de la libra esterlina (£) en el mercado inglés de divisas, ¿cuál es el tipo de cambio del Fr con respecto a la £?', [
        '*1 Fr = 0,88 £: tipo de cambio nominal', '1 Fr = 1,13 £: nominal', '1 Fr = 0,88 £: tipo de cambio real', '1 Fr = 0,79 £: efectivo'],
        'Sin aranceles ni retenciones, y medido en el mercado de divisas, es el nominal: 1 Fr = 0,8820 £ ≈ 0,88 £ (y 1 £ = 1 / 0,882 = 1,13 Fr).', E2311),
    una('Si el peso uruguayo ($u) representa el 3,52 % del poder adquisitivo del dólar (us$), ¿cuál es el tipo de cambio del $u con respecto al us$?', [
        '*1 $u = 0,04 us$ (1 us$ = 28,41 $u): tipo de cambio real', '1 $u = 0,04 us$: nominal', '1 $u = 28,41 us$: real', '1 $u = 0,0352 us$: efectivo'],
        'Habla de poder adquisitivo, así que es el tipo de cambio real: 0,0352 ≈ 0,04 us$ por cada $u; al revés, 1 / 0,0352 = 28,41 $u por dólar.', E16),
    una('Si el renminbi (¥) representa el 13,15 % del precio del euro (€) en el mercado alemán de divisas, con retenciones del 10 %, ¿cuál es el tipo de cambio del ¥ con respecto al €?', [
        '*1 ¥ = 0,12 €: tipo de cambio efectivo (del exportador)', '1 ¥ = 0,13 €: efectivo', '1 ¥ = 0,14 €: efectivo del importador', '1 ¥ = 7,60 €: nominal'],
        'Nominal: 0,1315 €. Con retenciones se resta: 0,1315 × 0,90 = 0,1184 ≈ <b>0,12 €</b>, lo que cobra de verdad el exportador.', E2306),
    vf('En el mercado de divisas, si la moneda local está sobrevaluada se favorece el sector exportador.', False,
       'Con la moneda sobrevaluada (dólar barato) el exportador recibe menos pesos por cada dólar y sus productos son caros afuera; se favorece el importador.', E2311),
    vf('Cuando el tipo de cambio de un país desciende en relación con la moneda de otro país, la moneda nacional sufre una apreciación y la extranjera una depreciación.', False,
       'Acá «el tipo de cambio de un país» es el valor de su moneda frente a la otra: si desciende, la moneda nacional se <b>deprecia</b> (vale menos) y la extranjera se aprecia.', MAC21),
    vf('Cuando el tipo de cambio oficial de un país baja, la moneda sufre una devaluación y cuando aumenta, una revaluación.', False,
       'Es al revés: si sube el tipo de cambio (más pesos por dólar), el peso se devalúa; si baja, se revalúa.', FORM),
    una('En el mercado de divisas del dólar:', [
        'Hay mayor oferta de dólares si aumentan las importaciones.', 'El peso se deprecia cuando disminuye el tipo de cambio del dólar.', 'Hay mayor oferta de dólares si disminuyen las exportaciones.',
        '*El peso se deprecia cuando aumenta el tipo de cambio del dólar.'],
        'Si hacen falta más pesos por dólar, el peso vale menos. Las exportaciones ofrecen dólares y las importaciones los demandan.', MAC21),
    una('El valor del tipo de cambio del dólar respecto al peso:', [
        '*Aumenta si crecen las importaciones netas.', 'Lo determina el Poder Ejecutivo.', 'Se determina en relación a los precios internacionales de los alimentos.', 'Aumenta si crecen las exportaciones netas.'],
        'Más importaciones = más demanda de dólares → sube su precio. Más exportaciones = más oferta de dólares → baja.', MAC21),
    una('El aumento en la compra de bienes y servicios del exterior:', [
        'Genera una mayor oferta de dólares en la economía del país.', '*Aumenta la demanda de divisas en el país.', 'Genera una mayor entrada de divisas al país.', 'Ninguna es correcta'],
        'Para importar hay que pagar en divisas: sube la demanda de dólares (y salen divisas).', MAC21),
    una('En lo que respecta a los sistemas de tipo de cambio:', [
        'Algunos sistemas contemplan la intervención estatal para controlar el valor del tipo de cambio.', 'Algunos sistemas consideran el mercado cambiario el espacio para determinar el valor del tipo de cambio.',
        'Establecen bandas de fluctuación del valor del tipo de cambio.', '*Todas las anteriores son correctas'],
        'Fijo (lo fija el Estado), libre o flexible (lo fija el mercado) y fluctuante o de bandas (el mercado entre un piso y un techo, y el Estado interviene en los bordes).', MAC21),
    una('El estado interviene en un sistema de tipo de cambio:', ['*Fluctuante y Fijo', 'Fijo.', 'Libre', 'Fluctuante.'],
        'En el fijo lo sostiene siempre; en el fluctuante (de bandas), cuando se sale del piso o del techo. En el libre no interviene.', MAC21),
    una('El sistema de tipo de cambio:', [
        '*Puede ser flotante entre un piso y un techo, con intervención estatal cuando resulta mayor al valor superior o menor al inferior.', 'Es fluctuante cuando lo determina el gobierno.',
        'Es fijo cuando es producto del equilibrio de mercado.', 'Se refiere al conjunto de normas que regulan las transacciones nacionales.'],
        'Es el sistema de bandas. Cuando lo determina el gobierno es fijo y cuando lo determina el mercado, libre.', MAC21),
    vf('Un sistema de cambio fijo es aquel en el que el tipo de cambio es determinado enteramente por el mercado, mientras que un sistema de cambio dirigido es aquel en el que el valor de algunas monedas fluctúa libremente y el de otras es el resultado de la intervención del estado.', False,
       'El que determina enteramente el mercado es el tipo de cambio <b>libre</b> (flexible). En el fijo lo establece el Estado.', FORM),
    una('Un aumento del «riesgo país» implica:', [
        'Una disminución de la tasa de interés de los bonos de deuda.', '*Que el país no puede cumplir con sus obligaciones internacionales', 'Una mayor seguridad al momento de invertir en ese país',
        'Que en un proceso de refinanciación de deuda es aconsejable aumentar el plazo para el recupero de la inversión'],
        'Es la sobretasa que se pide a los bonos del país frente a los de EE. UU.: si sube, el mercado ve más probable que no pague, y la tasa sube.', MAC21),
]

FINANCIERO = [
    una('El sistema financiero está conformado por:', [
        '*Entidades que crean dinero como los bancos comerciales y otras que no crean dinero como las Compañías de Seguros',
        'Entidades que crean dinero como el Banco Central, la Bolsa de valores y los Fondos de Inversión y otras que no crean dinero como las AFJP.',
        'Sólo por entidades que crean dinero como las Compañías de Seguros y las AFJP.', 'Sólo por entidades que crean dinero, como los bancos comerciales públicos y privados.'],
        'Crean dinero el BCRA (primario) y los bancos comerciales (secundario, al prestar los depósitos). Bolsa, aseguradoras y fondos intermedian, pero no crean dinero.', MAC21),
    una('En nuestro sector financiero, se afirma que crean o emiten dinero …', [
        '…los Gobernadores de Provincia.', '…todas las entidades que posean personería jurídica.', '*…el Banco Central de la República Argentina y los bancos comerciales públicos y privados.',
        '…la Presidencia de la Nación durante cada gobierno.'],
        'El BCRA emite (dinero primario) y los bancos crean dinero bancario al prestar parte de los depósitos (dinero secundario).', MAC21),
    una('En el Sector Financiero:', [
        'El BCRA es el encargado de la emisión de moneda secundaria y de otorgar préstamos a empresas.', '*El BCRA tiene a su cargo el monopolio de la emisión primaria de moneda y la custodia de las reservas del país.',
        'El BCRA emite moneda juntamente con las demás entidades que integran el sector financiero.',
        'Los bancos comerciales públicos y privados no participan del proceso de emisión monetaria ya que sólo lo hace el BCRA.'],
        'Solo el BCRA emite billetes; los bancos sí participan del proceso, creando dinero secundario con sus préstamos.', MAC21),
    una('Son funciones del Banco Central de la República Argentina (BCRA):', [
        '*Emitir moneda de curso legal (emisión primaria) y regular la emisión secundaria de los bancos comerciales públicos y privados.', 'Emitir moneda de curso legal en función de la política fiscal desarrollada.',
        'Desarrollar y ejecutar la Política Fiscal.', 'Registrar las transacciones de la balanza de pagos.'],
        'El BCRA hace la política monetaria (emisión, encajes, tasas) y custodia las reservas. La política fiscal es del Ministerio de Economía.', MAC21),
    una('El responsable de la regulación y control de la moneda argentina es:', ['*El Banco Central.', 'El Gobierno.', 'El F.M.I.', 'El Ministerio de Economía.', 'Ninguno anterior.'],
        'Es la autoridad monetaria: emite, fija encajes y regula a los bancos.', E2311),
    una('Los bancos comerciales, tanto públicos como privados:', [
        'Participan en la determinación de la Demanda Monetaria a través de los préstamos que otorgan.', 'Determinan la tasa de encaje legal que se aplica en el sector financiero según sus necesidades técnicas de credibilidad.',
        '*Realizan tareas de intermediación financiera, según normas del BCRA, que es la autoridad del sector financiero.',
        'Miden su rentabilidad a través del spread bancario que se calcula como la diferencia entre la tasa de encaje y la tasa de interés.'],
        'Toman depósitos y prestan. El encaje legal lo fija el BCRA, y el spread es la diferencia entre la tasa activa (la que cobran) y la pasiva (la que pagan).', MAC21),
    vf('Se puede afirmar que los beneficios que reciben los bancos comerciales públicos y privados son mayores cuando el encaje técnico coincide con el encaje legal establecido por el BCRA.', True,
       'Si guardan solo lo que exige la ley (sin reservas de más), prestan todo lo demás y ganan más intereses.', MAC21),
    vf('La bolsa de valores es un agente financiero que realiza tareas de intermediación entre la oferta y la demanda de empresas que emiten acciones negociables y de quienes las compran, mediante obligaciones negociables, préstamos que solicitan las empresas a particulares.', True,
       'Intermedia (no crea dinero): las empresas se financian con acciones u obligaciones negociables y los inversores las compran.', MAC21),
    una('La Oferta Monetaria:', [
        '*Incluye efectivo + depósitos y se mide a través de los agregados monetarios M0, M1, M2 y M3', 'Deriva del crédito bancario e incluye efectivo + depósitos',
        'Deriva del crédito bancario e incluye solamente el efectivo circulante', 'Se mide a partir de agregados monetarios M0, M1, M2 y M3'],
        'OM = efectivo en poder del público + depósitos. Es la opción completa (también vale «se mide con los agregados», si no está la otra).', MAC21),
    una('La Oferta Monetaria está compuesta por:', [
        'El volumen total de dinero en efectivo que se encuentra en circulación en el mercado.', 'Efectivo en poder del público más los agregados monetarios.', 'El M2 más los encajes legales.',
        'Efectivo en poder del público más las reservas bancarias.', '*Ninguna de las anteriores.'],
        'OM = efectivo en poder del público + depósitos en los bancos. La d) es la base monetaria y la b) cuenta dos veces el efectivo (ya está en los agregados).', E16),
    una('La Base Monetaria está compuesta por:', [
        'El volumen total de dinero en efectivo que se encuentra en circulación en el mercado.', 'El M1 más los encajes legales.', '*Efectivo en poder del público más las reservas bancarias.',
        'Efectivo en poder del público más los depósitos bancarios.', 'Ninguna de las anteriores.'],
        'BM = efectivo + reservas de los bancos: es lo que emitió el BCRA. Efectivo + depósitos es la oferta monetaria.', E2311),
    una('El primer agregado monetario está compuesto por:', [
        'Efectivo en poder del público más las reservas bancarias.', 'El volumen total de dinero en efectivo.', 'El M1 más los depósitos en cuentas de ahorro.', 'El M1 más los encajes legales.', '*Ninguna anterior.'],
        'M1 = efectivo en poder del público + depósitos a la vista (cuenta corriente). La a) es la base monetaria y la c) es el M2.', E2306),
    una('El segundo agregado monetario (M2) está compuesto por:', [
        'El M0 más los depósitos bancarios.', 'El dinero en efectivo más los depósitos en cuentas de ahorro.', 'El M0 más los encajes legales.', 'El total de dinero bancario.', '*Ninguna de las anteriores.'],
        'M2 = M1 + cajas de ahorro = efectivo en poder del público + depósitos a la vista + cajas de ahorro. A la b) le faltan los depósitos a la vista.', CLS),
    una('Sobre la Oferta Monetaria en relación con la tasa de encaje se puede afirmar que:', [
        '*Si la tasa de encaje aumenta, la Oferta Monetaria disminuye.', 'Si la tasa de encaje disminuye, la Oferta Monetaria disminuye.', 'Si la tasa de encaje aumenta, la Oferta Monetaria aumenta.',
        'La variación en la tasa de encaje no afecta la Oferta Monetaria.'],
        'Más encaje = los bancos prestan menos = menor multiplicador = menos dinero. m = 1 / (c + e·d).', MAC21),
    una('La oferta monetaria se incrementa:', ['Con emisión de moneda del Banco Central', '*Disminuyendo la tasa de encaje', 'Aumentando la tasa de encaje', 'Aumentando la tasa de interés'],
        'Con menos encaje los bancos prestan más y el multiplicador sube. (La emisión también la aumenta, pero la clave marcó el encaje.)', FORM),
    vf('Al disminuir el nivel de encajes, el Banco Central aumenta la cantidad de dinero con el fin de alentar el crédito.', True,
       'Es política monetaria expansiva: con menos encaje los bancos tienen más para prestar.', CLS),
    una('¿Cuál de las siguientes circunstancias puede provocar un aumento de la oferta monetaria?', [
        'Venta de títulos públicos por parte del Banco Central.', 'Aumento del coeficiente de encajes.', '*Un desplazamiento de las preferencias del público en contra del efectivo y a favor de los depósitos.',
        'Todas las respuestas son correctas.', 'Ninguna es correcta.'],
        'Más depósitos → los bancos prestan más → sube el multiplicador. Vender títulos (el BC retira pesos) y subir encajes la bajan.', E2306),
    una('La Demanda Monetaria:', [
        'Disminuye cuando aumenta la credibilidad de la moneda', '*Es la cantidad de efectivo que desean tener los agentes económicos para sus transacciones', 'Es independiente de la tasa de interés',
        'Para los monetaristas es independiente del nivel de ingreso'],
        'Se demanda dinero para transacciones, por precaución y para especular; depende del ingreso y de la tasa de interés (a más tasa, menos dinero ocioso).', MAC21),
    una('Llamamos demanda de dinero a la:', [
        'Proporción de dinero que los agentes económicos desean tener', '*Proporción de dinero que los agentes económicos desean mantener líquida', 'Proporción de dinero que calculan necesaria para cubrir sus gastos',
        'Ninguna es correcta', 'Todas son correctas'],
        'Es la parte de la riqueza que se quiere tener en forma líquida (efectivo y depósitos a la vista), no invertida.', REP),
    una('Con una base monetaria de 75.000, el público deposita el 25 % en cuentas a la vista, el 12 % en cajas de ahorro y el 23 % en plazos fijos, y las reservas bancarias son del 15 %. ¿Cuál es el multiplicador y la oferta monetaria?', [
        '*m = 2,04 y OM = 153.000', 'm = 6,67 y OM = 500.000', 'm = 1,67 y OM = 125.250', 'm = 2,50 y OM = 187.500'],
        'Depósitos d = 25 + 12 + 23 = 60 %; efectivo c = 40 %. m = 1 / (c + e·d) = 1 / (0,40 + 0,15 × 0,60) = 1 / 0,49 = <b>2,04</b>; OM = 75.000 × 2,04 = <b>153.000</b>.', E2306),
    una('Con una base monetaria de 45.000, el público deposita el 30 % a la vista, el 24 % en cajas de ahorro y el 16 % en plazos fijos, y las reservas son del 9 %. ¿Cuál es el multiplicador y la oferta monetaria?', [
        '*m = 2,75 y OM = 123.750', 'm = 11,11 y OM = 500.000', 'm = 2,15 y OM = 96.750', 'm = 1,43 y OM = 64.350'],
        'd = 70 %, c = 30 %. m = 1 / (0,30 + 0,09 × 0,70) = 1 / 0,363 = <b>2,75</b>; OM = 45.000 × 2,75 = <b>123.750</b>.', E2311),
    una('Con una base monetaria de 80.000, el público deposita el 40 % a la vista, el 15 % en cajas de ahorro y el 25 % en plazos fijos, y las reservas son del 18 %. ¿Cuál es el multiplicador y la oferta monetaria?', [
        '*m = 2,91 y OM = 232.800', 'm = 5,56 y OM = 444.800', 'm = 2,63 y OM = 210.400', 'm = 1,25 y OM = 100.000'],
        'd = 80 %, c = 20 %. m = 1 / (0,20 + 0,18 × 0,80) = 1 / 0,344 = <b>2,91</b>; OM = 80.000 × 2,91 = <b>232.800</b>.', E16),
    una('Con una base monetaria de 125.000, el público deposita el 28 % a la vista, el 22 % en cajas de ahorro y el 35 % en plazos fijos, y las reservas son del 5 %. ¿Cuál es el multiplicador y la oferta monetaria?', [
        '*m = 5,19 y OM = 648.750', 'm = 20,00 y OM = 2.500.000', 'm = 6,67 y OM = 833.750', 'm = 1,18 y OM = 147.500'],
        'd = 28 + 22 + 35 = 85 %, c = 15 %. m = 1 / (0,15 + 0,05 × 0,85) = 1 / 0,1925 = <b>5,19</b>; OM = 125.000 × 5,19 = <b>648.750</b>.', CLS),
]

INFLACION = [
    vf('Se puede definir a la Inflación como el aumento sustancial, sostenido y continuo del nivel general de precios de los bienes y servicios de una economía en un período de tiempo determinado; el incremento debe ser importante en su cuantía, en forma repetida y constante.', True,
       'Tiene que ser generalizado (no un solo precio) y sostenido en el tiempo (no una suba aislada).', MAC21),
    una('Respecto de la inflación, se considera que:', [
        '*Es el aumento de los precios de una canasta de productos, bienes y servicios que consumen las familias, en forma continua, por un periodo de tiempo, en un lugar determinado',
        'Se origina por la disminución del tipo de cambio que afecta los costos de los factores de la producción que utilizan materia prima importada',
        'Se origina por la flexibilidad de la oferta para reaccionar rápidamente ante estos cambios, por ejemplo en una región agroindustrial',
        'Tiene como consecuencia un mayor poder adquisitivo de la moneda para el consumidor'],
        'Lo que encarece los insumos importados es la <b>suba</b> del tipo de cambio, y lo que genera inflación es la <b>rigidez</b> de la oferta, no su flexibilidad.', FORM),
    una('La inflación:', [
        'Tiene como consecuencia un mayor poder adquisitivo de la moneda', '*Ocasiona una disminución del poder adquisitivo de los consumidores', 'Fortalece el sistema de precios cuando es elevada',
        'Es la disminución de los precios de una canasta de productos en forma continua por un periodo de tiempo en un lugar determinado'],
        'Con los mismos pesos se compra menos. La baja continua de precios es la deflación.', MAC21),
    una('Ante un aumento inflacionario de precios:', [
        'Se observa una disminución del poder adquisitivo del ingreso afectando en menor medida a los asalariados.',
        '*Es posible medirlo mediante un índice de precios que refleje el incremento de los precios de una canasta de bienes y servicios.',
        'Aquellos que cuentan con menores ingresos tienden a invertir en bienes inmuebles o moneda extranjera.', 'El poder adquisitivo del ingreso disponible de los consumidores se mantiene porque los salarios aumentan en igual proporción.'],
        'Se mide con índices (IPC). Afecta <b>más</b> a los asalariados y a los de menores ingresos, que no tienen cómo cubrirse.', MAC21),
    vf('El nivel general de precios se expresa mediante índices de precios, que son una medida de los precios actuales de un conjunto representativo de bienes y servicios, calculados en términos relativos respecto a un año base y ponderados conforme a la proporción de consumo de cada uno.', True,
       'Así se arma el IPC: una canasta, un año base y ponderaciones según el peso de cada bien en el gasto.', MAC21),
    una('Entre las causas de la inflación se pueden mencionar:', [
        'La disminución del tipo de cambio considerando que la materia prima utilizada es importada.', '*La rigidez de la oferta, por ejemplo en el sector agropecuario y ganadero.',
        'El incremento de la oferta en caso de un incentivo en la producción.', 'La disminución del costo de factores de producción.'],
        'Si la oferta no puede crecer cuando sube la demanda, suben los precios (inflación estructural). Las otras opciones bajan los precios.', MAC21),
    vf('La Inflación de Demanda es la que surge de la suba del gasto público (G) o privado (C), que incrementa la demanda de bienes. Se incrementan el consumo, la inversión, el gasto público y las exportaciones, y se eleva el precio de equilibrio del mercado.', True,
       'La demanda agregada crece más rápido que la oferta y los precios suben.', MAC21),
    vf('Se afirma que la Inflación de costos es aquella que trabaja con dos sectores, agropecuario e industrial, donde existen factores estructurales que determinan un bajo rendimiento.', False,
       'Esa es la inflación <b>estructural</b>. La de costos surge de la suba de los costos de producción (salarios, insumos, tipo de cambio) que se trasladan a los precios.', MAC21),
    vf('La Inflación Monetaria se relaciona con la demanda de dinero, que depende en forma inversa de la tasa de inflación. Cuando es alta, los agentes económicos se desprenden más rápidamente de la moneda nacional, el estado gasta por encima de sus ingresos tributarios y financia el déficit con emisión.', True,
       'Visión monetarista: más dinero del que se demanda → suben los precios; y con inflación alta nadie quiere tener pesos.', MAC21),
    vf('El efecto fiscal de la inflación se produce ante el aumento de los ingresos nominales de los trabajadores en relación de dependencia, que ingresan a categorías superiores del impuesto a las ganancias, generando una disminución del ingreso disponible.', True,
       'Con el sueldo nominal más alto se pasa a una escala que paga más, aunque el poder de compra no haya subido.', MAC21),
    vf('Uno de los efectos de los procesos inflacionarios es la incertidumbre, la que ocurre porque los precios aumentan de forma diferente, lo que perjudica al sector privado, consumidores y productores, al sector público, y principalmente a los inversores.', True,
       'Sin precios estables no se puede calcular: se frena la inversión y se acortan los plazos.', MAC21),
    una('Se considera hiperinflación:', [
        'Cuando la inflación es lenta y predecible', 'Cuando la tasa de inflación es menor al 10 % anual', 'Cuando hay recesión',
        '*Cuando la tasa de inflación supera el 50 % mensual y genera la destrucción del sistema de precios.'],
        'Más del 50 % por mes: la moneda deja de cumplir sus funciones y los precios dejan de informar.', MAC21),
    vf('Se define a la Estanflación como el estancamiento económico con alza de precios y salarios, que combina los términos recesión e inflación. Indica simultaneidad de aumento de precios, desempleo y estancamiento económico, con recesión y distorsión de los mercados.', True,
       'Estancamiento + inflación: lo peor de los dos mundos.', MAC21),
    una('¿Qué diferencia existe entre inflación y deflación?', [
        '*La inflación es un aumento sostenido del nivel general de precios y la deflación, una disminución sostenida', 'Son lo mismo medido de dos maneras', 'La deflación es una inflación muy alta',
        'La inflación afecta solo a los alimentos'],
        'La aceleración extrema de los precios es la hiperinflación.', REP),
]

TEMAS = {
    'eco-1er-parcial': [
        ('Conceptos básicos', 'Economía y escasez, necesidades, bienes, recursos y factores, circuito económico, costo de oportunidad y frontera de posibilidades de producción', CONCEPTOS),
        ('Demanda, oferta y equilibrio', 'Determinantes y desplazamientos, equilibrio, precios máximos y mínimos, elasticidades y utilidad', DEMANDA),
        ('Producción, costos y beneficios', 'Función de producción, producto medio y marginal, costos fijos y variables, costo marginal y medio, maximización del beneficio', PRODUCCION),
        ('Mercados', 'Competencia perfecta, monopolio, competencia monopolística y fallas de mercado', MERCADOS),
    ],
    'eco-2do-parcial': [
        ('Costos y métodos de costeo', 'Clasificación de los costos, costeo por absorción y directo, contribución marginal y punto de equilibrio', COSTEO),
        ('Capital de la empresa', 'Patrimonio, capital fijo y circulante, G\' y G\'\', rentabilidad y velocidad de rotación', CAPITAL),
        ('Proyecto de inversión', 'Categorías, viabilidades, etapas y sub-etapas, TRC, período de recupero, VAN y TIR', PROYECTO),
        ('Temas de las exposiciones', 'Sustentabilidad, 3R, desarrollo sustentable, Acuerdo de París y ODS 7', EXPOSICIONES),
    ],
    'eco-3er-parcial': [
        ('Renta nacional', 'PBI, PBN, precios de mercado y costo de factores, remesas, inversión, indicadores de desarrollo y economías verde, negra y gris', RENTA),
        ('Sector público', 'Intervención del Estado, impuestos y tasas, sistema tributario, presupuesto, déficit, superávit y deuda', PUBLICO),
        ('Sector externo', 'Balanza de pagos, ventajas comparativas, tipos de cambio (nominal, efectivo y real) y sistemas cambiarios', EXTERNO),
        ('Sector financiero', 'BCRA y bancos, base monetaria, agregados, encaje, multiplicador y demanda de dinero', FINANCIERO),
        ('Inflación', 'Definición, causas y tipos, índices de precios, efectos, hiperinflación y estanflación', INFLACION),
    ],
}

TITULOS = {
    'eco-1er-parcial': ('Economía · 1º parcial', 'Microeconomía: el 1º parcial del aula virtual, las preguntas de los parciales escritos y del campus, con el porqué.', 'p1', '1º parcial'),
    'eco-2do-parcial': ('Economía · 2º parcial', 'Economía de la empresa: costos, capital y proyecto de inversión, con el porqué.', 'p2', '2º parcial'),
    'eco-3er-parcial': ('Economía · 3º parcial', 'Macroeconomía: el parcial del aula virtual, el formulario, el Classroom y los parciales escritos, con el porqué.', 'p3', '3º parcial'),
}


def armar():
    qs = {}
    for nombre, temas in TEMAS.items():
        t, d, _, _ = TITULOS[nombre]
        qs[nombre] = dict(titulo=t, descripcion=d, secciones=[dict(titulo=a, descripcion=b, preguntas=ps) for a, b, ps in temas])
    todas = [s for n in ('eco-1er-parcial', 'eco-2do-parcial', 'eco-3er-parcial') for s in qs[n]['secciones']]
    qs['eco-final'] = dict(titulo='Economía · Final', descripcion='Las preguntas de los tres parciales juntas: el final es oral, con un tema de cada parcial.', secciones=todas)
    return qs


def documento(q, cual):
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Economía · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'Las preguntas de los parciales, del aula virtual y de repaso, con la respuesta revisada y por qué')
    doc = doc.replace('del campus y de parciales', 'de parciales y del aula virtual')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están las preguntas de los parciales del aula virtual, del formulario y del Classroom, las de opción múltiple de los parciales escritos y las de repaso de la cátedra, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con el resumen y las clases de la cátedra; las cuentas (multiplicador, tipos de cambio, VAN) se rehicieron una por una.')
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con el resumen y las clases.')
    return doc, n


def comprobar(qs):
    for nombre, q in qs.items():
        if nombre == 'eco-final': continue
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                assert len({o for o, _ in p['op']}) == len(p['op']), p['en'][:60]
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
                if p['tipo'] == 'varias': assert sum(v for _, v in p['op']) >= 2, p['en'][:60]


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
            pags = aco.html_a_pdf(doc, destino, f'Economía · Banco de preguntas del {cual}', f'Economía · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
