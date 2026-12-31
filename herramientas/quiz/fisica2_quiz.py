#!/usr/bin/env python3
"""Física 2: el quiz de cada parcial (opción múltiple y verdadero o falso, como en el aula virtual) y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/fisica2-1er-parcial.json   Termología, gases, principios de la termodinámica, electrostática, potencial y corriente eléctrica.
- quiz/fisica2-2do-parcial.json   Capacitores, circuitos, campo magnético, inducción, propiedades magnéticas, y corriente alterna, ondas y óptica.
- material/fisica-2/{p1,p2}/teorico/banco-de-preguntas.pdf

De dónde sale: el banco de preguntas de los cuestionarios del campus (unidades 1 a 7) y el preguntero del 2º parcial que juntaron
alumnos de otros años, más preguntas de práctica armadas con las consignas de teoría de los parciales de 2024 (marcadas «Práctica»).
Los PDF de origen no se publican: acá van transcriptas, una vez cada pregunta (las repetidas, o casi iguales, quedaron en una sola).
En esos PDF la respuesta venía resaltada y muchas veces estaba mal: cada una se revisó con el apunte de la cátedra (Serway) y va la
correcta, con el porqué. No se pasaron las que estaban mal planteadas. Las que van con una figura (el calorímetro, las gráficas p–V, las tres cargas,
las líneas de campo) llevan la figura dibujada de nuevo con fisica2_figuras.py (quiz/img/fisica2/).

Desde la raíz:
  python3 herramientas/quiz/fisica2_quiz.py           (los dos quiz)
  python3 herramientas/quiz/fisica2_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, math, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'fisica-2')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, varias, vf, PRAC  # noqa: E402

B = 'Cuestionario del campus'
PG = 'Preguntero del campus · 2º parcial'


def sub(t): return f'<sub>{t}</sub>'
def sup(t): return f'<sup>{t}</sup>'


# ───────────────────────── 1º parcial ─────────────────────────
CALOR = [  # Unidad 1: temperatura, termómetros, dilatación y calorimetría
    varias('Elija la o las opciones correctas relacionadas con el concepto de temperatura.',
           ['La temperatura de un sistema es la energía calórica del mismo', 'La temperatura es el calor que se transmite a un cuerpo',
            '*La temperatura de un cuerpo es una medida de la energía cinética de los átomos y moléculas del cuerpo',
            '*Una propiedad física que varía con la temperatura se denomina propiedad termométrica',
            'La temperatura es una sensación física que nos provoca un cuerpo cuando lo tocamos'],
           'La temperatura mide la energía cinética media de las partículas, y la propiedad que cambia con ella (el largo de una columna de mercurio, '
           'la presión de un gas, una resistencia) es la propiedad termométrica. No es calor ni «energía calórica» del cuerpo, y el tacto no la mide: '
           'la piel es sensible al ritmo con que se transfiere energía, no a la temperatura.', B),
    vf('La temperatura es la propiedad que permite determinar si un objeto está en equilibrio térmico con otro cuerpo.', True,
       'Es la ley cero: dos cuerpos están en equilibrio térmico cuando tienen la misma temperatura, y entonces no intercambian calor.', B),
    una('¿Cuál de las siguientes afirmaciones es correcta?',
        ['*Es posible que dos objetos estén en equilibrio térmico si no están en contacto mutuo', 'La temperatura de un gas aumenta en una expansión adiabática',
         'La eficiencia de una máquina térmica es e = W/Q' + sub('f'), 'Q y W son variables de estado'],
        'Equilibrio térmico quiere decir misma temperatura, no contacto (por la ley cero, dos cuerpos en equilibrio con un tercero lo están entre sí). '
        'En la expansión adiabática el gas hace trabajo sin recibir calor y se enfría; la eficiencia es W/Q' + sub('c') + ' (el calor del foco caliente), '
        'y Q y W dependen del camino: no son variables de estado.', B),
    vf('Dos objetos están en equilibrio térmico; cuando se los pone en contacto térmico, varía su temperatura.', False,
       'Si están en equilibrio térmico tienen la misma temperatura: al ponerlos en contacto no hay flujo neto de calor y ninguno cambia.', B),
    vf('El termómetro es un instrumento con el cual se puede medir la temperatura de un objeto o sistema con el cual el termómetro está en contacto.', False,
       'Falta una condición: el termómetro marca la temperatura del sistema recién cuando llega al equilibrio térmico con él. Estar en contacto no alcanza.', B),
    vf('El termómetro es un instrumento con el cual se puede medir la temperatura de un objeto o sistema con el cual el termómetro está en contacto y equilibrio térmico.', True,
       'Por la ley cero: en equilibrio térmico el termómetro y el sistema tienen la misma temperatura, así que lo que marca el termómetro es la temperatura del sistema.', B),
    vf('El termómetro se puede calibrar poniéndolo en contacto térmico con ambientes en que la temperatura se puede conocer, denominados puntos fijos, y que dicha temperatura permanezca constante.', True,
       'Así se calibra: con puntos fijos reproducibles, como la fusión del hielo y la ebullición del agua a 1 atm, donde la temperatura no cambia mientras dura el cambio de fase.', B),
    vf('Si calibramos de la misma manera un termómetro de mercurio y uno de alcohol, solo coinciden en los puntos de calibración; para temperaturas intermedias las lecturas son diferentes.', True,
       'Cada líquido se dilata de forma un poco distinta (no exactamente lineal), así que entre los puntos fijos las escalas no coinciden. Por eso se usa como referencia el termómetro de gas a volumen constante.', B),
    vf('Los termostatos son básicamente interruptores de circuitos eléctricos que actúan al alcanzarse ciertas presiones calibradas.', False,
       'Actúan por temperatura: el par bimetálico se curva al calentarse y abre o cierra el circuito.', B),
    vf('El termostato posee un par bimetálico de modo que, cuando se le agrega calor, se curva, y dicha curva está regida por el material de menor alfa.', False,
       'La curva depende de la diferencia entre los dos coeficientes de dilatación: el metal de mayor α se alarga más y queda del lado de afuera de la curva. No la decide uno solo de los materiales.', B),
    vf('Para ciertos materiales o fluidos el coeficiente de dilatación puede adoptar un valor negativo, haciendo que el volumen disminuya con el incremento de la temperatura.', True,
       'El ejemplo es el agua entre 0 °C y 4 °C: al calentarla se contrae.', B),
    vf('La densidad del agua permanece constante e independiente de la temperatura, siendo su valor de 1 g/cm³.', False,
       'Cambia con la temperatura: 1 g/cm³ es el valor máximo, a 4 °C. Por encima y por debajo de 4 °C el agua se dilata y su densidad baja.', B),
    vf('La densidad mínima del agua se observa a una temperatura de 4 °C.', False,
       'A 4 °C la densidad del agua es máxima (1 g/cm³), no mínima: por eso el hielo flota y el fondo de un lago se queda a 4 °C.', B),
    vf('Si existe una cavidad en el interior de un cuerpo, al dilatarse este, el volumen de la cavidad aumenta como lo haría si estuviera llena.', True,
       'La dilatación es como una ampliación fotográfica: todas las dimensiones crecen en la misma proporción, incluidos los huecos.', B),
    vf('La dilatación de un sólido metálico depende del coeficiente de expansión lineal promedio.', True,
       'ΔL = α·L' + sub('0') + '·ΔT (y en volumen, β = 3α): con el mismo salto de temperatura, cada material se dilata según su α.', B),
    vf('Las tensiones de origen térmico que eventualmente se pudieren generar en una estructura dependen del material y del salto térmico.', True,
       'Si la pieza no puede dilatarse, aparece un esfuerzo σ = Y·α·ΔT: depende del material (módulo de Young Y y coeficiente α) y del salto de temperatura.', B),
    vf('Cuando existen problemas de tensiones térmicas en estructuras, la solución es optar por otro material de mayor módulo elástico y resistencia a la rotura.', False,
       'Con σ = Y·α·ΔT, un módulo de Young mayor da un esfuerzo térmico mayor. Lo que se hace es dejar lugar para que la pieza se dilate (juntas de dilatación).', B),
    vf('El calor es energía en tránsito. Se lo puede considerar como un mecanismo de transferencia de energía.', True,
       'El calor es la energía que pasa de un cuerpo a otro por diferencia de temperatura. Un cuerpo no «tiene» calor: tiene energía interna.', B),
    vf('La energía calorífica es energía en tránsito, porque antes y después de ese tránsito queda almacenada como energía interna del sistema.', True,
       'Mientras pasa de un cuerpo a otro es calor; antes y después es energía interna de cada cuerpo.', B),
    vf('La temperatura es una medida de la cantidad de calor que posee un cuerpo.', False,
       'Los cuerpos no poseen calor (es energía en tránsito). La temperatura mide la energía cinética media de sus partículas.', B),
    vf('El calor está determinado por la mayor o menor cantidad de temperatura que manifiesta un determinado cuerpo.', False,
       'Calor y temperatura son cosas distintas: el calor depende de la diferencia de temperatura entre dos cuerpos, y también de las masas y los calores específicos.', B),
    vf('Calor y estado térmico son conceptos sinónimos.', False,
       'El estado térmico (la temperatura) describe al cuerpo en un momento; el calor es energía que se transfiere entre cuerpos con distinto estado térmico.', B),
    vf('La temperatura es un indicador cuantitativo de la energía interna U de un sistema.', False,
       'La temperatura mide la energía cinética media por partícula; la energía interna depende además de cuántas partículas hay y de la fase. '
       'En un cambio de fase, por ejemplo, U cambia y la temperatura no.', B),
    vf('El contacto físico entre cuerpos de diferente temperatura es condición indispensable para producir el intercambio de energía en forma de calor.', False,
       'El calor también se transmite por radiación, sin contacto (así llega la energía del Sol).', B),
    vf('La diferencia de temperatura entre dos sistemas, al igual que la diferencia de calores específicos de los mismos, constituyen el motor del fenómeno de transporte conocido como flujo de calor o energía en tránsito.', False,
       'El calor fluye solo por diferencia de temperatura. Dos cuerpos con distinto calor específico a la misma temperatura no intercambian calor.', B),
    vf('La unidad que usted debe utilizar para referirse a la energía en un informe técnico es la caloría o kilocaloría.', False,
       'En el Sistema Internacional la energía, y por lo tanto el calor, se mide en joule (1 cal = 4,186 J).', B),
    varias('Elija la o las opciones correctas en relación al concepto de calor.',
           ['*La cantidad de calor transferida es igual al producto de la capacidad calorífica del sistema por el cambio de temperatura que experimenta, siempre que no ocurran cambios de fase',
            '*El calor es energía que se transfiere por diferencia de temperatura', 'Si un cuerpo tiene más calor acumulado, entonces está a mayor temperatura',
            'El calor se mide solamente en unidades de calorías', 'El calor latente de vaporización es el calor necesario para evaporar una masa m de una sustancia'],
           'Q = C·ΔT, con C la capacidad calorífica del cuerpo, mientras no haya cambio de fase; y el calor es energía que se transfiere por diferencia de temperatura '
           '(se mide en joule o en calorías). Un cuerpo no acumula calor. El calor latente es por unidad de masa (J/kg): para evaporar una masa m hace falta Q = m·L' + sub('v') + '.', B),
    varias('Elija la o las opciones correctas sobre el calor y la temperatura.',
           ['El agua tiene valores de calor latente de fusión (L' + sub('f') + ') y de vaporización (L' + sub('v') + ') menores que la mayoría de los metales',
            'Cuando agregamos hielo a una jarra con limonada para enfriarla, podemos decir que el calor pasa del hielo a la limonada',
            '*Es necesario llegar a un equilibrio térmico para poder medir adecuadamente la temperatura con un termómetro de contacto',
            'La cantidad de calor transferida es igual al producto del calor específico del material por el cambio de temperatura que experimenta, siempre que no ocurran cambios de fase',
            '*El calor es energía que se transfiere por diferencia de temperatura y puede expresarse en unidades de energía mecánica (joule)'],
           'El termómetro marca la temperatura del cuerpo recién en equilibrio térmico, y el calor es energía: se puede dar en joule. '
           'El calor pasa de la limonada (más caliente) al hielo. Al producto c·ΔT le falta la masa: Q = m·c·ΔT. '
           'Y el agua tiene un calor latente de fusión alto, mayor que el de casi todos los metales.', B),
    una('El calor latente siempre…', ['Forma parte del calor específico', 'Está relacionado con el calor específico', 'Es igual al equivalente mecánico del calor', '*Interviene en el cambio de fase'],
        'El calor latente es la energía por unidad de masa que hace falta para cambiar de fase sin cambiar la temperatura (Q = m·L). No tiene que ver con el calor específico, que es para cambiar la temperatura.', B),
    vf('Una sustancia puede mantener su temperatura constante aunque reciba calor.', True,
       'Pasa durante un cambio de fase: el calor que recibe se usa para romper las uniones entre moléculas (calor latente) y la temperatura queda fija.', B),
    vf('Cuando se produce un cambio de fase en una sustancia se observa un cambio de características físicas junto con la variación de temperatura.', False,
       'Durante el cambio de fase la temperatura no varía: todo el calor se va en el cambio de fase.', B),
    vf('Cuando una sustancia absorbe calor de una fuente externa, puede usar el calor para realizar un cambio de fase y para aumentar su temperatura.', True,
       'Las dos cosas, en etapas: primero sube la temperatura hasta el punto de cambio de fase (Q = m·c·ΔT), después cambia de fase a temperatura constante (Q = m·L) y después sigue subiendo.', B),
    vf('El calor específico es la cantidad de energía necesaria para hacer variar la temperatura de una sustancia en 1 °C entre dos valores de temperatura preestablecidos.', False,
       'Falta «por unidad de masa»: el calor específico es la energía para subir 1 °C la temperatura de 1 g (o 1 kg) de la sustancia, c = Q/(m·ΔT).', B),
    vf('El calor específico es una cantidad constante para cada sustancia y, por lo tanto, no influenciado por la temperatura del sistema.', False,
       'Varía un poco con la temperatura (el del agua, por ejemplo, cambia apenas entre 0 °C y 100 °C). En los problemas se toma constante porque la variación es chica.', B),
    vf('El calor específico del agua es función de la temperatura.', True,
       'Varía levemente con la temperatura: por eso la caloría se definió entre 14,5 °C y 15,5 °C.', B),
    una('Se añaden cantidades iguales de calor a dos objetos distintos que están a la misma temperatura inicial. ¿Qué factores pueden hacer que la temperatura final de los dos objetos sea diferente?',
        ['El calor específico', 'Las masas', '*El calor específico y la masa', 'Las temperaturas'],
        'ΔT = Q/(m·c): con el mismo Q, la temperatura final depende de la masa y del calor específico de cada uno (las temperaturas iniciales son iguales).', B),
    una('Unidades del SI:', ['El calor específico c se mide en J/g', 'El calor de fusión o de vaporización se mide solo en J/°C', 'La capacidad calorífica se mide en J/(kg·°C)', '*Ninguna de las anteriores'],
        'En el SI: calor específico en J/(kg·K), calor latente en J/kg y capacidad calorífica en J/K. Ninguna de las tres está bien.', B),
    una('Imagine que le dan una muestra de metal y le piden determinar el calor específico. Pesa la muestra y obtiene 28,4 N. Añade con mucho cuidado 1,25 × 10⁴ J de energía calorífica a la muestra y observa que su temperatura aumenta 18,0 °C. El calor específico de la muestra:',
        ['*Se puede calcular', 'No se puede: falta la temperatura inicial', 'No se puede: falta la masa del metal', 'No hay datos suficientes'],
        'La masa sale del peso: m = 28,4 N / 9,8 m/s² = 2,90 kg. Y alcanza con el salto de temperatura: c = Q/(m·ΔT) = 1,25 × 10⁴ / (2,90 · 18,0) ≈ 240 J/(kg·°C).', B),
    vf('Es posible considerar un «equivalente en agua» que represente los calores específicos y las masas de cada parte del dispositivo denominado calorímetro.', True,
       'El equivalente en agua π es la masa de agua que absorbería el mismo calor que el recipiente, el agitador y el termómetro juntos: π = Σ m' + sub('i') + '·c' + sub('i') + ' / c' + sub('agua') + ' (se mide en gramos).', B),
]

GASES = [  # Unidades 1 y 2: gas ideal y transformaciones
    vf('La ecuación de estado del gas ideal relaciona p, V, T y el número de moles n a través de una constante R que es la misma para todos los gases.', True,
       'p·V = n·R·T, con R = 8,314 J/(mol·K) para cualquier gas que se comporte como ideal.', B),
    vf('Los gases ideales son aquellos que cumplen estrictamente las leyes de Boyle-Mariotte y de Charles-Gay Lussac.', True,
       'Juntando esas leyes sale la ecuación de estado p·V = n·R·T; los gases reales las cumplen solo a baja presión y alta temperatura.', B),
    vf('El gas ideal es aquel que no posee viscosidad, entre cuyas moléculas no se ejercen fuerzas de gran alcance, que no se licua bajo elevadas presiones y cuyas moléculas ocupan una fracción despreciable del volumen del recipiente que lo contiene.', True,
       'Es el modelo: partículas puntuales que solo interactúan en los choques.', B),
    vf('Los gases que más se aproximan al ideal son los del grupo del He (gases nobles).', True,
       'Son monoatómicos y casi no tienen fuerzas entre átomos, así que se comportan como ideales en un rango muy amplio.', B),
    vf('En un gas ideal, la energía interna depende solo de la temperatura.', True,
       'Como no hay energía potencial entre moléculas, U es solo energía cinética: U = n·c' + sub('v') + '·T. Por eso en una isoterma ΔU = 0.', B),
    vf('La energía interna está asociada a la energía cinética y potencial de las moléculas o átomos que constituyen una sustancia.', True,
       'Es la suma de las energías de las partículas: cinética (traslación, rotación, vibración) y potencial entre ellas.', B),
    vf('El trabajo realizado sobre un gas para llevarlo de un estado inicial a un estado final depende de la trayectoria seguida entre los puntos que definen dichos estados.', True,
       'El trabajo es el área bajo la curva en el diagrama p–V: entre los mismos estados inicial y final, caminos distintos tienen áreas distintas. Por eso W no es variable de estado (U sí).', B),
    vf('El área bajo la curva presión-volumen y entre dos abscisas definidas es igual al trabajo de la transformación desarrollada.', True,
       'W = ∫ p dV entre V' + sub('i') + ' y V' + sub('f') + ': es el área bajo la curva (positiva si el gas se expande).', B),
    vf('En una expansión isotérmica la energía interna (U) del sistema varía entre el estado inicial y el estado final.', False,
       'En un gas ideal U depende solo de T: si T no cambia, ΔU = 0.', B),
    vf('En una transformación isotérmica, el trabajo realizado por el sistema es igual al calor añadido al sistema.', True,
       'Como ΔU = 0, la primera ley da Q = W: todo el calor que entra sale como trabajo.', B),
    vf('En una transformación isotérmica ideal, el trabajo realizado por el sistema puede ser menor que la energía en forma de calor que se le suministra.', False,
       'Con ΔU = 0, Q = W exactamente: no puede ser menor.', B),
    vf('El trabajo de una transformación isotérmica no depende de la temperatura a la que está el sistema, solamente del cociente entre el volumen final y el volumen inicial.', False,
       'W = n·R·T·ln(V' + sub('f') + '/V' + sub('i') + '): con el mismo cociente de volúmenes, a mayor temperatura el trabajo es mayor.', B),
    una('Cuando se añade calor a un sistema de gas ideal durante un proceso de expansión isotérmica:',
        ['Se efectúa trabajo sobre el sistema', 'La energía interna disminuye', 'El efecto es el mismo que el de un proceso isocórico', '*Nada de lo anterior'],
        'En la expansión isotérmica es el gas el que hace trabajo sobre el entorno (W = Q), la energía interna no cambia (T constante) y no se parece al isocórico, donde W = 0 y todo el calor va a energía interna.', B),
    varias('Elija la o las opciones correctas: en un calentamiento isocórico…',
           ['La variación de energía interna es nula', '*La variación de energía interna coincide con el calor absorbido', 'El trabajo es proporcional a la variación de presión del gas',
            '*La energía interna aumenta solamente si se suministra calor', 'La energía interna disminuye'],
           'A volumen constante W = 0, así que ΔU = Q: la energía interna sube solo con el calor que recibe (y sube porque se calienta).', B),
    vf('Si el volumen de un sistema permanece constante mientras experimenta variación de temperatura y presión, la energía interna del gas no varía.', False,
       'Si cambia la temperatura, cambia U (en el gas ideal U depende de T). A volumen constante, ΔU = Q.', B),
    una('Elija la respuesta correcta. En una expansión isobárica:',
        ['El gas cede una cantidad de calor coincidente con el trabajo realizado', 'La energía interna permanece constante', '*El trabajo realizado por el gas es proporcional a la variación de volumen'],
        'A presión constante W = p·ΔV. Al expandirse a p constante el gas se calienta: absorbe calor (no cede), y Q = ΔU + W es mayor que W.', B),
    vf('En una expansión isobárica la energía interna (U) del sistema no permanece constante.', True,
       'Con p constante y V que aumenta, por p·V = n·R·T sube la temperatura, y con ella U.', B),
    vf('En una expansión adiabática la energía interna (U) del sistema disminuye.', True,
       'Q = 0 y el gas hace trabajo (W > 0): ΔU = −W < 0, y el gas se enfría.', B),
    vf('Cuando un gas se expande adiabáticamente, efectúa trabajo sobre su entorno.', True,
       'Todo gas que se expande hace trabajo positivo sobre el entorno; en la adiabática lo paga con su energía interna (ΔU = −W).', B),
    vf('El trabajo (W' + sub('adiab') + ') en una transformación adiabática es proporcional, además de al índice adiabático (γ), a la diferencia entre el producto presión-volumen final y el producto presión-volumen inicial.', False,
       'W = (p' + sub('i') + 'V' + sub('i') + ' − p' + sub('f') + 'V' + sub('f') + ')/(γ − 1): depende de la diferencia de los productos pV, pero dividida por (γ − 1). No es proporcional a γ.', B),
    vf('Una curva adiabática tiene en cualquier punto menor pendiente que una isoterma en el mismo punto.', False,
       'Es al revés: la adiabática es más empinada. Su pendiente es −γ·p/V y la de la isoterma −p/V, con γ > 1.', B),
    vf('En una expansión libre de un gas, este se encuentra más ordenado después de expandirse a todo el recipiente que cuando estaba confinado en un solo lado.', False,
       'Ocupa más volumen y hay más formas de distribuir las moléculas: está más desordenado y su entropía aumentó.', B),
    vf('Cuando hablamos de equilibrio termodinámico de un sistema, implica el equilibrio térmico, mecánico y químico del mismo.', True,
       'Esa es la definición: temperatura uniforme (térmico), sin fuerzas netas ni flujos de materia (mecánico) y sin reacciones que cambien la composición (químico).', B),
]

TERMO = [  # Unidad 2: primera y segunda ley, máquinas térmicas
    vf('La primera ley de la termodinámica describe sistemas para los que el único cambio de energía es el de la energía interna y las transferencias de energía con el medio son mediante calor y trabajo.', True,
       'ΔU = Q − W: la energía interna cambia por el calor que entra y el trabajo que hace el sistema. Es la conservación de la energía.', B),
    una('¿Qué pasa con la energía interna de una máquina de calor cíclica después de un ciclo completo?', ['Aumenta', '*No cambia', 'Disminuye', 'Ninguna de las anteriores'],
        'U es variable de estado: al terminar el ciclo el sistema vuelve al estado inicial, así que ΔU = 0 (y W = Q neto).', B),
    varias('Elija una o más opciones correctas. En un proceso cíclico:',
           ['El estado inicial y el final no siempre coinciden', '*La variación de energía interna en el ciclo es cero', 'El gas no intercambia calor con el medio',
            '*El trabajo neto es la integral de p(V)·dV a lo largo de la trayectoria cerrada', 'No pueden combinarse distintos tipos de transformaciones', '*El trabajo neto puede ser positivo o negativo'],
           'En un ciclo el estado final es el inicial, así que ΔU = 0. El trabajo neto es ∮ p dV, el área encerrada: positivo si el ciclo va en sentido horario (máquina térmica) y negativo si va al revés (refrigerador). '
           'El ciclo combina varias transformaciones e intercambia calor.', B),
    una('El trabajo neto en la transformación cíclica de la gráfica está representado por:',
        ['El área debajo de la curva de la transformación A-B', 'El área debajo de la curva de la transformación B-A', '*El área encerrada entre las curvas de las transformaciones A-B y B-A',
         'No puede representarse el trabajo en una gráfica p–V'],
        'El trabajo de A a B es el área bajo esa curva (positivo, el gas se expande) y el de B a A se resta (se comprime): queda el área encerrada por el ciclo.', B, img='quiz/img/fisica2/ciclo.png'),
    una('En una máquina térmica, el sistema:', ['*Realiza trabajo al exterior', 'Está en equilibrio', 'Recibe trabajo'],
        'La máquina térmica toma calor del foco caliente, entrega trabajo al exterior y tira el resto al foco frío. El que recibe trabajo es el refrigerador.', B),
    una('Si el sistema absorbe calor a una temperatura superior (y entrega trabajo), es una máquina:', ['*Térmica', 'Frigorífica', 'Adiabática'],
        'La máquina térmica absorbe calor del foco caliente; la frigorífica saca calor del foco frío usando trabajo.', B),
    vf('Una máquina térmica es un dispositivo que convierte energía calorífica en otras formas de energía, como trabajo mecánico.', True,
       'Como el motor de un auto: toma calor de la combustión y lo convierte (en parte) en trabajo.', B),
    una('El rendimiento de una máquina térmica es proporcional a:', ['Q' + sub('c'), '*W', 'Q' + sub('f')],
        'e = W/Q' + sub('c') + ': con el mismo calor absorbido, rinde más la que entrega más trabajo.', B),
    varias('En relación a la segunda ley de la termodinámica, indicar la o las opciones correctas.',
           ['*No es posible un proceso cuyo único resultado sea la absorción de calor procedente de un foco y la conversión de este calor en trabajo',
            'Es posible un proceso cuyo único resultado sea la transferencia de calor de un cuerpo de menor temperatura a otro de mayor temperatura',
            '*No es posible un proceso cuyo único resultado sea la transferencia de calor de un cuerpo de menor temperatura a otro de mayor temperatura',
            'Es posible un proceso cuyo único resultado sea la absorción de calor procedente de un foco y la conversión de este calor en trabajo'],
           'Son los dos enunciados de la segunda ley: Kelvin-Planck (ninguna máquina convierte todo el calor en trabajo) y Clausius (el calor no pasa solo del frío al caliente).', B),
    vf('El enunciado de Clausius de la segunda ley de la termodinámica indica que es posible un proceso cuyo único resultado sea la transferencia de calor de un cuerpo de menor temperatura a otro de mayor temperatura.', False,
       'Dice lo contrario: es imposible. Para llevar calor del frío al caliente hace falta trabajo (es lo que hace la heladera).', B),
    vf('Es imposible construir una máquina térmica que, funcionando cíclicamente, pueda absorber energía de un depósito caliente y convertirla completamente en trabajo.', True,
       'Es el enunciado de Kelvin-Planck: siempre se tira algo de calor al foco frío, así que e < 1.', B),
    varias('¿Qué situaciones no incumplen la segunda ley de la termodinámica?',
           ['*Convertir energía mecánica totalmente en calor', 'Convertir calor totalmente en trabajo', '*Una máquina cíclica que transfiere energía desde un objeto a otro a mayor temperatura, con entrada de energía por trabajo'],
           'El trabajo sí se puede convertir entero en calor (el rozamiento lo hace siempre), y pasar calor al cuerpo más caliente se puede si se pone trabajo: es un refrigerador. '
           'Lo que prohíbe la segunda ley es convertir todo el calor en trabajo.', B),
    vf('Carnot demostró que una máquina térmica que funcione reversiblemente entre dos depósitos térmicos es la máquina más eficiente posible.', True,
       'Es el teorema de Carnot: ninguna máquina entre las mismas temperaturas supera e = 1 − T' + sub('f') + '/T' + sub('c') + ' (en kelvin).', B),
    una('En cualquier proceso natural, el cambio de entropía del universo es:', ['*Positivo', 'Negativo', 'Cero', 'Igual al cambio de energía interna'],
        'Los procesos naturales son irreversibles y en ellos la entropía del universo aumenta; solo en uno reversible ideal quedaría igual.', B),
    vf('La conversión de energía mecánica en calor siempre implica un aumento de la aleatoriedad o el desorden, es decir, un aumento de entropía.', True,
       'El movimiento ordenado pasa a ser agitación desordenada de las moléculas: la entropía aumenta (y por eso el proceso no se revierte solo).', B),
]

ELEC = [  # Unidad 3: carga, Coulomb, campo eléctrico y Gauss
    vf('La ley de Coulomb refiere a que la fuerza entre cargas aisladas es directamente proporcional al producto de las cargas y directamente proporcional a la distancia que las separa al cuadrado.', False,
       'Es inversamente proporcional al cuadrado de la distancia: F = k·|q' + sub('1') + '·q' + sub('2') + '|/r².', B),
    una('La magnitud de la fuerza eléctrica es inversamente proporcional a:', ['La distancia entre las cargas', '*La distancia entre las cargas al cuadrado', 'La carga de prueba'],
        'F = k·|q' + sub('1') + '·q' + sub('2') + '|/r²: si la distancia se duplica, la fuerza baja a la cuarta parte.', B),
    vf('El campo eléctrico E' + sub('1') + ' originado por una carga puntual positiva +q = 1 C en un punto ubicado a R' + sub('1') + ' = 1 m de la carga es 4 veces más chico que el campo E' + sub('2') + ' en un punto ubicado a R = 0,5 m; es decir, E' + sub('1') + ' = E' + sub('2') + '/4.', True,
       'E = k·q/r²: a la mitad de distancia el campo es 4 veces mayor.', B),
    vf('La fuerza eléctrica sobre una partícula cargada en un campo eléctrico tiene siempre el mismo sentido que el campo.', False,
       'F = q·E: tiene el sentido del campo si la carga es positiva y el contrario si es negativa.', B),
    vf('En un punto del espacio, una fuerza eléctrica actúa verticalmente hacia abajo sobre un electrón. El sentido del campo eléctrico en ese punto es hacia abajo.', False,
       'El electrón es negativo: la fuerza va al revés del campo. Si la fuerza es hacia abajo, el campo es hacia arriba.', B),
    vf('Se coloca un electrón en un campo eléctrico uniforme en el vacío y luego, en el mismo lugar, un protón. El módulo de la fuerza que actúa sobre el protón es igual al módulo de la fuerza que actúa sobre el electrón.', True,
       '|F| = |q|·E y las dos cargas tienen el mismo módulo (e = 1,6 × 10⁻¹⁹ C). Lo que cambia es el sentido, y la aceleración: el protón, mucho más pesado, acelera mucho menos.', B),
    vf('La segunda ley de Newton, si bien se cumple para una partícula cargada inmersa en un campo eléctrico uniforme, no es necesario tenerla en cuenta al analizar el movimiento de dicha partícula, porque la fuerza eléctrica es mucho más grande que la gravitatoria.', False,
       'Lo que se desprecia es el peso, no la segunda ley: la aceleración a = q·E/m sale justamente de F = m·a.', B),
    una('Las líneas de campo eléctrico de una carga positiva son:', ['Tangenciales', '*Radiales', 'Concéntricas'],
        'Salen de la carga positiva en todas direcciones, como rayos (y entran radialmente en una negativa).', B),
    vf('El campo eléctrico resultante en el punto donde se cruzan dos líneas de fuerza se obtiene aplicando la regla del paralelogramo para la suma de vectores, atento a que el campo eléctrico es un vector.', False,
       'Las líneas de campo nunca se cruzan: en cada punto el campo tiene una sola dirección, la tangente a la línea que pasa por ahí.', B),
    una('¿Qué arreglo de cargas eléctricas con densidad de carga constante puede generar en su entorno un campo eléctrico uniforme (invariable)?',
        ['Esfera maciza uniformemente cargada (C/m³)', 'Alambre de longitud infinita uniformemente cargado (C/m)', '*Plano infinito uniformemente cargado (C/m²)', 'Corteza esférica uniformemente cargada', 'Carga puntual de gran valor (100 C o más)', 'Ninguno de los anteriores'],
        'Por Gauss, el plano infinito da E = σ/(2ε' + sub('0') + '), que no depende de la distancia. Las esferas y la carga puntual dan un campo que baja con 1/r² y el alambre, con 1/r.', B),
    vf('El campo eléctrico creado por una placa infinita cargada uniformemente es uniforme y su valor no depende de la distancia a la misma.', True,
       'E = σ/(2ε' + sub('0') + ') a cualquier distancia: las líneas son paralelas y equiespaciadas.', B),
    vf('El enunciado cuantitativo de la ley de Gauss refiere que el flujo eléctrico neto a través de una superficie cerrada con una carga puntual en el centro depende solamente de la carga neta encerrada por la superficie.', True,
       'Φ' + sub('E') + ' = q' + sub('enc') + '/ε' + sub('0') + ': no depende del tamaño ni de la forma de la superficie.', B),
    varias('Considere dos superficies gaussianas esféricas y concéntricas, S' + sub('1') + ' con radio a y S' + sub('2') + ' con radio 2a, centradas en el origen, donde hay una sola carga +q. Compare el flujo eléctrico Φ' + sub('1') + ' que atraviesa S' + sub('1') + ' con el Φ' + sub('2') + ' que atraviesa S' + sub('2') + '.',
           ['Φ' + sub('2') + ' = Φ' + sub('1') + '/2 (es la mitad)', '*Φ' + sub('2') + ' = Φ' + sub('1') + ' (son iguales)', 'Φ' + sub('2') + ' = Φ' + sub('1') + '/4 (es la cuarta parte)',
            '*El flujo eléctrico depende solamente de la carga +q que está en el origen', 'Ninguna opción es correcta'],
           'En la esfera grande el campo es 4 veces menor pero el área es 4 veces mayor: el flujo es el mismo, q/ε' + sub('0') + ', porque encierran la misma carga.', B),
    una('La magnitud del campo eléctrico en el centro de una esfera conductora en equilibrio tendrá un valor:', ['Menor a cero', 'Mayor a cero', '*Igual a cero'],
        'En un conductor en equilibrio electrostático el campo adentro es cero: la carga se va a la superficie.', B),
    vf('En un conductor en equilibrio electrostático, el valor del campo eléctrico justo abajo de la superficie del conductor cargado es el mismo que justo arriba de la superficie.', False,
       'Justo abajo, adentro del conductor, E = 0; justo arriba, afuera, E = σ/ε' + sub('0') + ', perpendicular a la superficie.', B),
]

POT = [  # Unidad 4: potencial eléctrico
    vf('El potencial eléctrico no es una propiedad del sistema campo-carga: es una propiedad del campo eléctrico E.', True,
       'V = U/q' + sub('0') + ' no depende de la carga de prueba: queda definido en cada punto solo por las cargas que crean el campo.', B),
    vf('La energía potencial U por unidad de carga es independiente del valor de la carga q y arroja un único resultado para cada punto de un campo eléctrico.', True,
       'Ese cociente es el potencial: V = U/q, un valor por punto del espacio que no depende de la carga que se ponga.', B),
    vf('La energía potencial electrostática de dos cargas puntuales es una cantidad vectorial.', False,
       'Es un escalar: U = k·q' + sub('1') + '·q' + sub('2') + '/r (positiva si las cargas son del mismo signo y negativa si son de distinto signo).', B),
    vf('Hablar de diferencia de potencial en una región del espacio donde existe un campo eléctrico E es equivalente a hablar de diferencia de energía potencial.', False,
       'La diferencia de potencial es energía potencial por unidad de carga: ΔV = ΔU/q. Se miden en unidades distintas (volt y joule).', B),
    vf('El trabajo de la fuerza electrostática para llevar una carga de un punto a otro no depende de la variación de potencial eléctrico entre esos dos puntos.', False,
       'Depende justamente de eso: W = −q·ΔV, y no del camino (la fuerza eléctrica es conservativa).', B),
    vf('Las superficies equipotenciales de una carga puntual negativa son cortezas esféricas concéntricas.', True,
       'V = k·q/r depende solo de la distancia: los puntos con el mismo r tienen el mismo potencial, sea la carga positiva o negativa.', B),
    vf('Las superficies equipotenciales que genera un plano cargado uniformemente son planos paralelos al plano cargado.', True,
       'El campo es uniforme y perpendicular al plano; las equipotenciales son perpendiculares al campo: planos paralelos al cargado.', B),
    una('El valor de la diferencia de potencial entre dos puntos ubicados en la misma superficie equipotencial será:', ['Menor a cero', 'Mayor a cero', '*Igual a cero'],
        'Por definición, en una equipotencial todos los puntos tienen el mismo potencial: ΔV = 0, y mover una carga por ella no cuesta trabajo.', B),
    una('Si comparamos el potencial eléctrico de una esfera conductora en equilibrio, en el centro y en la superficie, podemos decir que:',
        ['El potencial en el centro es menor que en la superficie', 'El potencial en el centro es mayor que en la superficie', '*El potencial en el centro es igual al de la superficie'],
        'Adentro el campo es cero, así que el potencial no cambia: todo el conductor está al mismo potencial, k·Q/R.', B),
    vf('El valor de la energía potencial eléctrica de un sistema de 3 cargas positivas de 1 C ubicadas en los vértices de un triángulo equilátero de 1 m de lado es mayor que el de las mismas cargas en los vértices de un triángulo de 1,5 m de lado.', True,
       'U = 3·k·q²/a: con el lado menor la energía es mayor (hubo que hacer más trabajo para juntar cargas que se repelen).', B),
    vf('La energía potencial eléctrica de un sistema de cuatro cargas ubicadas en los vértices de un cuadrado es igual al potencial eléctrico en el centro del cuadrado.', False,
       'Son cosas distintas: la energía del sistema suma k·q' + sub('i') + '·q' + sub('j') + '/r' + sub('ij') + ' por cada par de cargas (en joule); el potencial en el centro suma k·q' + sub('i') + '/r de cada carga (en volt).', B),
]

CORR = [  # Unidad 6: corriente eléctrica, Ohm, resistencia y potencia
    vf('En un conductor metálico, la dirección de la corriente convencional es contraria al flujo real de electrones.', True,
       'La corriente convencional va como irían las cargas positivas; en el metal se mueven los electrones, que son negativos, en sentido contrario.', B),
    una('La unidad de la densidad de corriente en el sistema internacional es:', ['A/s²', 'A·m', '*A/m²', 'C/m²'],
        'J = I/A: corriente por unidad de área de la sección del conductor.', B),
    vf('La curva corriente–diferencia de potencial para un material óhmico será una curva no lineal.', False,
       'En un material óhmico la resistencia es constante: I = V/R es una recta que pasa por el origen.', B),
    una('Cuando analizamos la resistividad de un metal en función de la temperatura, podemos decir que:',
        ['*La resistividad aumenta con el incremento de la temperatura', 'La resistividad disminuye con el incremento de la temperatura', 'La resistividad no es afectada por el incremento de la temperatura'],
        'ρ = ρ' + sub('0') + '·[1 + α·(T − T' + sub('0') + ')]: al calentarse, los átomos vibran más y los electrones chocan más.', B),
    una('¿Cuál es el material cuya resistividad por debajo de la temperatura crítica T' + sub('c') + ' es igual a cero?', ['Metal', '*Superconductor', 'Semiconductor'],
        'Por debajo de T' + sub('c') + ' el superconductor conduce sin resistencia.', B),
    vf('Si la corriente a través de un resistor óhmico se reduce a la mitad, la potencia que disipa el resistor decrece un factor 4.', True,
       'P = I²·R: con la mitad de corriente, la potencia es (½)² = ¼.', B),
]

PR1 = [  # práctica con las consignas de teoría del 1º parcial 2024
    una('¿Por qué la presión, el volumen y la temperatura se llaman variables de estado?',
        ['*Porque definen el estado del sistema y su valor depende solo de ese estado, no de cómo se llegó a él', 'Porque se miden con instrumentos', 'Porque cambian en todo proceso', 'Porque dependen del camino seguido entre dos estados'],
        'Con p, V y T (y n) queda determinado el estado del gas; su cambio entre dos estados es siempre el mismo, sea cual sea el camino. Q y W, en cambio, dependen del camino: no son de estado.', PRAC),
    varias('¿Cuáles de estas magnitudes NO son variables de estado?', ['Presión', '*Calor', 'Energía interna', '*Trabajo', 'Temperatura'],
           'El calor y el trabajo dependen de la trayectoria (son de proceso); la energía interna sí es de estado: en un gas ideal depende solo de T.', PRAC),
    una('La ecuación p·V = n·R·T se llama «ecuación de estado» porque:',
        ['*Relaciona las variables de estado: conocidas dos de ellas (para n moles), la tercera queda determinada', 'Solo vale en estado gaseoso', 'Describe cómo cambia el estado con el tiempo', 'Es la primera ley aplicada a un gas'],
        'Liga p, V y T: sirve para calcular la que falta y para seguir un gas de un estado a otro (por ejemplo, p' + sub('1') + 'V' + sub('1') + '/T' + sub('1') + ' = p' + sub('2') + 'V' + sub('2') + '/T' + sub('2') + ').', PRAC),
    una('La primera ley de la termodinámica para un sistema simple se escribe ΔU = Q − W. Significa que:',
        ['*La energía se conserva: el calor que entra se reparte entre aumentar la energía interna y hacer trabajo', 'Todo el calor se convierte en trabajo', 'La energía interna es siempre constante', 'El calor fluye del cuerpo caliente al frío'],
        'Es la conservación de la energía con la convención de signos de la cátedra: Q > 0 si el sistema recibe calor y W > 0 si el sistema hace trabajo.', PRAC),
    una('Un gas ideal va de un estado 1 a un estado 3 por dos caminos distintos. ¿Qué tienen en común los dos caminos?',
        ['*La variación de energía interna ΔU' + sub('13'), 'El trabajo W', 'El calor Q', 'Nada'],
        'U es función de estado: ΔU' + sub('13') + ' es el mismo por cualquier camino. Por eso, si se conoce ΔU por uno (por ejemplo, una isoterma, donde ΔU = 0), sirve para el otro.', PRAC),
    una('Las líneas de campo eléctrico se dibujan con el criterio de que:',
        ['*En cada punto son tangentes al campo, y están más juntas donde el campo es más intenso', 'Unen cargas del mismo signo', 'Son perpendiculares al campo en cada punto', 'Su largo indica el módulo del campo'],
        'La tangente da la dirección de E y la densidad de líneas da su intensidad; salen de las cargas positivas y llegan a las negativas, y nunca se cruzan.', PRAC),
    varias('Según la norma IRAM 2183, un cable de cobre de 1 mm² tiene 19,5 Ω/km de resistencia y uno de 2,5 mm², 7,98 Ω/km. Elija las opciones correctas.',
           ['*La resistencia aumenta con la longitud del cable', '*La resistencia disminuye cuando aumenta la sección', 'La resistencia no depende del material', '*Al calentarse el conductor, su resistencia aumenta'],
           'R = ρ·L/A: crece con el largo y baja con la sección (2,5 veces más sección, unas 2,5 veces menos Ω/km), y depende del material (ρ). '
           'La corriente calienta el cable por efecto Joule y, en un metal, la resistividad sube con la temperatura.', PRAC),
]

# ───────────────────────── 2º parcial ─────────────────────────
CAPAC = [  # Unidad 5: capacitores y dieléctricos
    vf('La capacitancia de los capacitores depende del valor del voltaje aplicado en sus terminales.', False,
       'C = Q/V es constante: si se duplica V, se duplica Q. Depende solo de la geometría y del dieléctrico (C = κ·ε' + sub('0') + '·A/d en el de placas paralelas).', B),
    vf('Un capacitor de placas paralelas está conectado a una batería. Si un dieléctrico es insertado entre las placas, la capacitancia disminuye.', False,
       'Aumenta: C = κ·C' + sub('0') + ', con κ > 1.', B),
    una('Con el capacitor cargado y desconectado de la batería, colocar un dieléctrico entre las placas provoca que la diferencia de potencial:', ['*Disminuya', 'Aumente', 'No varíe'],
        'Desconectado, la carga Q no cambia; la capacidad sube a κ·C' + sub('0') + ', así que V = Q/C baja a V' + sub('0') + '/κ.', B),
    una('Con el capacitor cargado y desconectado de la batería, colocar un dieléctrico entre las placas provoca que la energía almacenada:', ['No varíe', 'Aumente', '*Disminuya'],
        'Con Q fija, U = Q²/(2C) baja a U' + sub('0') + '/κ: el dieléctrico es atraído hacia adentro y el campo hace trabajo. (Si quedara conectado a la batería, con V fijo, U = C·V²/2 aumentaría.)', B),
    vf('La polarización y el ordenamiento de los dipolos dentro de un dieléctrico generan un campo eléctrico que se opone al campo eléctrico externo.', True,
       'Los dipolos se alinean con el campo y dejan cargas inducidas en las caras que crean un campo opuesto: el campo neto adentro baja a E' + sub('0') + '/κ.', B),
]

PR2_CAP = [
    una('La capacidad eléctrica de un capacitor es:',
        ['*La carga que almacena por unidad de diferencia de potencial: C = Q/V, en faradios', 'La carga máxima que soporta', 'La energía que almacena por unidad de carga', 'La corriente que deja pasar'],
        'C = Q/V y se mide en faradios (1 F = 1 C/V); en la práctica se usan µF, nF y pF.', PRAC),
    una('Un aislante y un dieléctrico, desde el punto de vista eléctrico:',
        ['*Son lo mismo: un dieléctrico es un material aislante que se polariza en un campo eléctrico', 'Son opuestos: el dieléctrico conduce', 'El dieléctrico es un aislante que no se polariza', 'Solo el aislante aumenta la capacidad'],
        'Al poner un aislante entre las placas sus moléculas se polarizan, el campo adentro baja y la capacidad sube κ veces.', PRAC),
]

CIRC = [  # Unidad 7: fem, Kirchhoff y circuito RC
    vf('La fem de una batería es igual al voltaje entre sus terminales cuando la corriente es cero.', True,
       'V = ε − I·r: sin corriente no cae tensión en la resistencia interna r y el voltaje entre bornes es la fem.', B),
    una('La ley de nodos (primera regla de Kirchhoff) dice que:',
        ['*En cualquier unión, la suma de las corrientes debe ser igual a cero', 'La suma de las diferencias de potencial a través de todos los elementos alrededor de cualquier espira de circuito debe ser cero', 'La suma de las diferencias de potencial y la suma de las corrientes deben ser igual a cero'],
        'Lo que entra a un nodo sale (conservación de la carga). La de las diferencias de potencial en una malla es la segunda regla (conservación de la energía).', B),
    vf('Para medir correctamente la corriente de un circuito con un amperímetro, este debe conectarse en serie.', True,
       'Tiene que pasar por él la misma corriente que se quiere medir (y su resistencia es casi cero). El voltímetro, en cambio, va en paralelo.', B),
    vf('Circuito RC: un capacitor está inicialmente descargado. Justo después de cerrar el interruptor, el voltaje a través de C es igual a la fem.', False,
       'Justo al cerrar, el capacitor descargado tiene V' + sub('C') + ' = 0 y toda la fem cae en la resistencia (I = ε/R). V' + sub('C') + ' llega a ε recién cuando se carga (t ≫ τ = R·C).', B),
]

PR2_CIRC = [
    una('A nivel microscópico, ¿qué produce la resistencia a la circulación de corriente en un metal?',
        ['*Los choques de los electrones de conducción con los iones de la red, que vibran más cuanto mayor es la temperatura', 'La falta de electrones libres', 'La fem de la fuente', 'El campo magnético del conductor'],
        'Los electrones se aceleran con el campo y chocan con los iones: avanzan con una velocidad de arrastre chica. Al subir la temperatura hay más choques, la resistencia sube y, con la misma tensión, circula menos corriente.', PRAC),
]

MAG = [  # Unidad 8: fuerza magnética, Biot-Savart y Ampère
    una('Un alambre transporta corriente en el plano del papel hacia la parte superior de la página y experimenta una fuerza magnética hacia el borde derecho. La dirección del campo magnético que crea esta fuerza es:',
        ['En el plano de la página y hacia el borde inferior', 'En el plano de la página y hacia el borde izquierdo', 'Hacia abajo, entrando en la página', '*Hacia arriba, saliendo de la página'],
        'F = I·L × B. Con L hacia arriba (+y), para que F vaya a la derecha (+x) el campo tiene que salir de la hoja (+z): ŷ × ẑ = x̂. Un campo en el plano daría una fuerza perpendicular a la hoja (o nula, si es paralelo al alambre).', PG),
    una('Un hilo por el que circula una corriente de intensidad I:',
        ['Genera un campo magnético en la dirección del hilo', '*No sufre ninguna fuerza magnética en presencia de un campo paralelo al hilo', 'Genera un campo B que no depende de la intensidad de la corriente', 'Ninguna de las anteriores'],
        'F = I·L × B es nula si B es paralelo al hilo. El campo que crea el hilo da vueltas alrededor de él (regla de la mano derecha) y vale B = µ' + sub('0') + '·I/(2π·r): sí depende de I.', PG),
    una('¿Cuál de las siguientes bobinas produce un campo magnético más intenso en su interior cuando por ellas circula una corriente de 1 A?',
        ['Una de 500 vueltas, 30 cm de longitud y 2 cm de diámetro', 'Una de 400 vueltas, 20 cm de longitud y 1 cm de diámetro', '*Una de 200 vueltas, 8 cm de longitud y 1 cm de diámetro', 'Una de 300 vueltas, 15 cm de longitud y 2 cm de diámetro'],
        'En un solenoide B = µ' + sub('0') + '·(N/ℓ)·I: importan las vueltas por metro, no el diámetro. 500/0,30 ≈ 1667; 400/0,20 = 2000; 200/0,08 = 2500; 300/0,15 = 2000.', PG),
]

PR2_MAG = [
    una('El campo magnético que genera un conductor recto y largo por el que circula una corriente I, a una distancia r:',
        ['*Vale B = µ' + sub('0') + '·I/(2π·r) (en tesla), forma circunferencias alrededor del hilo y sale de la ley de Ampère (o de Biot-Savart)', 'Vale B = µ' + sub('0') + '·I·r y apunta en la dirección del hilo', 'Es uniforme alrededor del hilo, a cualquier distancia', 'Es nulo fuera del conductor'],
        'Con la ley de Ampère en una circunferencia de radio r: B·2π·r = µ' + sub('0') + '·I. El sentido lo da la mano derecha (el pulgar con la corriente, los dedos con B).', PRAC),
    una('Dos conductores rectos y paralelos llevan corrientes. ¿Hay fuerza entre ellos?',
        ['*Sí: cada uno está en el campo del otro; se atraen si las corrientes van en el mismo sentido y se repelen si van en sentidos opuestos', 'No: solo hay fuerza entre imanes', 'Sí, pero solo si las corrientes son iguales', 'Solo si están en el vacío'],
        'La fuerza por metro es F/L = µ' + sub('0') + '·I' + sub('1') + '·I' + sub('2') + '/(2π·d). Así se definía el ampere.', PRAC),
]

IND = [  # Unidad 9: flujo, Faraday, Lenz e inductancia
    una('El flujo magnético que atraviesa una espira puede cambiar debido a un cambio de:', ['La intensidad del campo magnético', 'La orientación de la espira', 'El área de la bobina', '*Todo lo anterior'],
        'Φ' + sub('B') + ' = B·A·cos θ: cambia si cambia B, el área A o el ángulo θ entre el campo y la normal a la espira.', PG),
    una('El flujo de un campo magnético B a través de cualquier superficie de área A:', ['No depende del valor del campo magnético', 'Siempre es nulo', '*Es nulo siempre que la superficie sea cerrada', 'Vale B·A'],
        'Es la ley de Gauss del magnetismo: no hay polos magnéticos sueltos, las líneas de B son cerradas y todo lo que entra a una superficie cerrada sale. B·A vale solo si el campo es uniforme y perpendicular a la superficie.', PG),
    una('Un campo magnético uniforme se dirige a lo largo del eje x. ¿Para qué orientación de una bobina rectangular plana el flujo a través del rectángulo es un máximo?',
        ['Es un máximo en el plano xy', '*Es un máximo en el plano yz', 'Es un máximo en el plano xz', 'El flujo es cero en todos los casos'],
        'El flujo es máximo cuando el campo atraviesa la bobina de frente, con la normal paralela a B (eje x): la bobina tiene que estar en el plano yz.', PG),
    una('Una espira circular está en un campo magnético uniforme, con el plano de la espira perpendicular a las líneas de campo. ¿Cuál de los siguientes casos no causará la inducción de una corriente en la espira?',
        ['Retirar la espira fuera del campo', 'Aplastar la espira', 'Girar la espira respecto a un eje perpendicular a las líneas de campo', '*Mover la espira a lo largo de las líneas de campo, conservando fija su orientación'],
        'Solo se induce corriente si cambia el flujo. Moviéndola a lo largo de las líneas en un campo uniforme, B, A y θ no cambian; sacarla, aplastarla o girarla sí cambian el flujo.', PG),
    una('Indique cuál de las siguientes afirmaciones es falsa.',
        ['*Se puede inducir una fem en un circuito cerrado manteniéndolo estático en una zona donde hay un campo magnético constante', 'Se puede inducir una fem en un circuito cerrado variando el flujo magnético que lo atraviesa',
         'Se puede inducir una fem en un circuito cerrado moviéndolo en una zona donde también varía el campo magnético en el tiempo', 'Se puede inducir una fem en un circuito cerrado introduciéndolo en una zona donde exista un campo magnético variable en el tiempo'],
        'ε = −dΦ/dt: con el circuito quieto y el campo constante el flujo no cambia y no hay fem.', PG),
    una('En un generador de CA, una bobina de N vueltas gira en un campo magnético. ¿Cuál de estas opciones no causa un incremento en la fem producida en la bobina?',
        ['Hacer que la bobina gire con mayor rapidez', 'Incrementar el campo magnético', '*Reemplazar el alambre de la bobina por uno de menor resistencia', 'Incrementar el número de vueltas de alambre en la bobina'],
        'La fem máxima es N·B·A·ω: depende de las vueltas, el campo, el área y la rapidez de giro. La resistencia no cambia la fem, cambia la corriente que circula.', PG),
    una('Indique cuál de las siguientes afirmaciones es correcta:',
        ['La fem inducida en una espira según la ley de Faraday es igual a la variación de la densidad del campo magnético que atraviesa la espira', 'La inductancia de un solenoide es proporcional a la variación con el tiempo de la corriente que circula por él',
         '*La ecuación de la fem de movimiento, en su forma más general, implica el producto (vectorial) entre la velocidad y el campo magnético', 'La inductancia de un solenoide es proporcional a la corriente que pasa por él'],
        'ε = ∮ (v × B)·dl; para una barra que se mueve perpendicular al campo, ε = B·ℓ·v. La fem es la rapidez de cambio del flujo (no del campo), y la inductancia depende solo de la geometría: L = µ' + sub('0') + '·N²·A/ℓ.', PG),
    varias('La unidad de la inductancia es:', ['*Henry', '*Ohm · segundo', 'Henry/segundo', 'Ohm'],
           'L = ε/(dI/dt): 1 H = 1 V·s/A = 1 Ω·s. Las dos formas son la misma unidad.', PG),
]

PR2_IND = [
    una('La ley de Faraday-Lenz, ε = −N·dΦ' + sub('B') + '/dt, dice que:',
        ['*Se induce una fem cuando cambia el flujo magnético, y la corriente inducida circula de modo que su campo se opone a ese cambio', 'Una corriente constante crea un campo magnético', 'La fem es proporcional al flujo', 'La corriente inducida refuerza el cambio de flujo'],
        'La fem es la rapidez de cambio del flujo (en volt) y el signo menos es la ley de Lenz, que expresa la conservación de la energía. Aplicaciones: generadores, transformadores, frenos magnéticos, cocinas de inducción.', PRAC),
    una('Una espira entra con rapidez constante en una región con campo B uniforme, la atraviesa y sale. ¿Qué pasa con la corriente inducida?',
        ['*Hay corriente mientras entra y mientras sale (en sentidos opuestos); mientras está toda adentro el flujo no cambia y no hay corriente', 'Hay corriente todo el tiempo que está en el campo', 'No hay corriente nunca, porque el campo es constante', 'Hay corriente solo cuando está toda adentro'],
        'Al entrar el flujo aumenta y al salir disminuye: la corriente inducida cambia de sentido (Lenz). Toda adentro, con B uniforme, el flujo es constante.', PRAC),
    una('El flujo magnético Φ' + sub('B') + ':',
        ['*Es un escalar, Φ' + sub('B') + ' = ∫ B·dA = B·A·cos θ, y se mide en weber (1 Wb = 1 T·m²)', 'Es un vector en la dirección de B', 'Se mide en tesla', 'Es un vector perpendicular a la espira'],
        'Es el producto escalar de B por el vector área: el resultado es un número, no un vector.', PRAC),
]

PROP = [  # Unidad 10: propiedades magnéticas de la materia
    una('Cuando se coloca un material ferromagnético en un campo magnético externo:', ['La orientación de los dominios puede cambiar', 'Se crean nuevos dominios', 'Las fronteras de los dominios pueden cambiar', '*La orientación y las fronteras de los dominios pueden cambiar'],
        'Los dominios alineados con el campo crecen a costa de los otros (se corren las fronteras) y los demás giran hacia la dirección del campo.', PG),
]

CA = [  # Unidades 11 a 13: corriente alterna, ondas y óptica
    una('Un circuito de CA está conformado por elementos de circuito y una fuente que proporciona un voltaje. Indicar la opción correcta.',
        ['*Varían la polaridad y el voltaje en el tiempo', 'Varía el voltaje, pero no la polaridad', 'Varía la polaridad y el voltaje se mantiene constante en el tiempo', 'No varía el voltaje, pero sí la polaridad'],
        'En CA el voltaje es sinusoidal, v = V' + sub('máx') + '·sen(ωt): cambia de valor todo el tiempo y de signo dos veces por ciclo.', PG),
    una('Si el voltaje rms de un circuito de CA se duplica, el voltaje máximo:', ['*Se duplica', 'Se reduce a la mitad', 'Disminuye un factor √2', 'Crece un factor √2'],
        'V' + sub('rms') + ' = V' + sub('máx') + '/√2: son proporcionales, así que si uno se duplica el otro también.', PG),
    una('Se disminuye la capacitancia en un circuito RLC en serie:', ['Aumenta la reactancia inductiva', 'El factor de potencia permanece constante', 'La corriente permanece constante', '*Aumenta la reactancia capacitiva'],
        'X' + sub('C') + ' = 1/(ω·C): con menos capacidad, más reactancia capacitiva. X' + sub('L') + ' no cambia, y al cambiar la impedancia cambian la corriente y el factor de potencia.', PG),
    vf('Se aumenta la capacitancia en un circuito RLC en serie: aumenta la reactancia capacitiva.', False,
       'X' + sub('C') + ' = 1/(ω·C): si C aumenta, X' + sub('C') + ' disminuye.', B),
    una('Se disminuye la inductancia en un circuito RLC en serie:', ['Aumenta la reactancia inductiva', 'La corriente permanece constante', 'Aumenta la reactancia capacitiva', '*Ninguna es correcta'],
        'X' + sub('L') + ' = ω·L baja, X' + sub('C') + ' no cambia y la corriente cambia (cambia la impedancia).', PG),
    una('En un circuito RLC serie en corriente alterna, la corriente está adelantada con respecto a la tensión. ¿Cuál de las siguientes desigualdades es siempre válida en este caso?',
        ['*X' + sub('C') + ' &gt; X' + sub('L'), 'X' + sub('L') + ' &gt; X' + sub('C'), 'R &gt; X' + sub('C'), 'R &gt; X' + sub('L')],
        'tg φ = (X' + sub('L') + ' − X' + sub('C') + ')/R: la corriente adelanta (φ < 0) cuando predomina la reactancia capacitiva.', B),
    una('Marque la opción correcta:',
        ['La unidad de flujo magnético es el T·m', '*En los bornes de una bobina (X' + sub('L') + ' = 2π·f·L), cuando circula corriente alterna, la tensión adelanta 90° respecto de la corriente',
         'En un circuito de corriente alterna existen pérdidas de potencia asociadas a capacitores puros e inductores puros', 'La ley de Lenz implica la conservación de la carga'],
        'En el inductor puro la tensión adelanta 90° a la corriente. El flujo se mide en T·m² (weber), los capacitores e inductores puros no disipan potencia (solo la resistencia) y la ley de Lenz expresa la conservación de la energía.', PG),
    una('En un circuito RC, el capacitor comienza a descargarse. Durante la descarga, en la región del espacio entre las placas del capacitor hay:',
        ['*Corriente de desplazamiento, pero no de conducción', 'Corriente de conducción, pero no de desplazamiento', 'Corriente de conducción y de desplazamiento', 'Ningún tipo de corriente'],
        'Entre las placas no pasan cargas (no hay conducción), pero el campo eléctrico cambia: hay corriente de desplazamiento, I' + sub('d') + ' = ε' + sub('0') + '·dΦ' + sub('E') + '/dt (Maxwell).', PG),
    una('Señale la respuesta correcta acerca de las ondas electromagnéticas:', ['Todas ellas forman el espectro visible', '*Son transversales', 'No se propagan en el vacío', 'Ninguna de las anteriores'],
        'E y B oscilan perpendiculares a la dirección de propagación. Se propagan en el vacío (a c) y la luz visible es solo una parte del espectro.', PG),
    una('Para que exista una onda electromagnética son necesarios un campo eléctrico y un campo magnético. ¿Cómo es la posición relativa entre ambos?',
        ['Forman un ángulo de 180°', 'Forman un ángulo comprendido entre 0° y 90°', '*Son perpendiculares', 'Son paralelos'],
        'E, B y la dirección de propagación son perpendiculares entre sí (E × B apunta hacia donde viaja la onda).', PG),
    una('La velocidad con que se propagan las ondas electromagnéticas en un medio dado:',
        ['*Coincide con la velocidad de propagación de la luz en dicho medio', 'Depende de su frecuencia; no podemos dar una respuesta sin ese dato', 'Depende de su longitud de onda', 'Ninguna de las anteriores'],
        'La luz es una onda electromagnética: en un medio todas viajan a v = 1/√(µ·ε) = c/n.', PG),
    una('Para observar el fenómeno de interferencia de dos fuentes de luz, se debe cumplir que:',
        ['*Las fuentes deben ser coherentes y monocromáticas', 'Las fuentes deben ser incoherentes y monocromáticas', 'Las fuentes deben ser coherentes y cromáticas', 'Las ondas de luz deben ser de una fuente ordinaria, como un foco'],
        'Tienen que mantener una diferencia de fase constante (coherentes) y tener una sola longitud de onda (monocromáticas); por eso Young usó una sola fuente y dos rendijas.', PG),
    una('Experimento de la doble rendija de Young: si la diferencia de trayectoria de dos rayos idénticos y coherentes es 2λ cuando llegan a un punto de la pantalla, el punto estará:', ['Gris', 'Multicoloreado', '*Iluminado', 'Oscuro'],
        'Diferencia de camino igual a un número entero de longitudes de onda (m·λ) → interferencia constructiva: franja brillante (m = 2).', PG),
    una('En un experimento de Young con luz monocromática, si se disminuye la distancia d entre las rendijas, la distancia entre las franjas de interferencia:', ['Queda igual', 'Desaparece', '*Aumenta', 'Disminuye'],
        'La separación entre franjas es Δy = λ·L/d: inversamente proporcional a d.', PG),
    una('¿Qué provoca que las franjas en una configuración de interferencia de dos rendijas se separen?',
        ['*Reducir la separación d entre las rendijas', 'Sumergir en agua el aparato', 'Reducir la distancia L a la pantalla', 'Reducir la longitud de onda de la luz'],
        'Δy = λ·L/d. En el agua la longitud de onda baja (λ/n), y bajar λ o L junta las franjas; reducir d las separa.', PG),
]


# ─── Preguntas del cuestionario que van con una figura (dibujada de nuevo con fisica2_figuras.py) ───
FIG = 'quiz/img/fisica2/'
CALOR += [
    vf('En función del esquema, si la temperatura de equilibrio del sistema es de 40 °C, ¿la capacidad calorífica del hielo es mayor que la del metal?', False,
       'El metal baja solo 30 °C y con eso funde todo el hielo y además lleva esa agua de 0 °C a 40 °C: C' + sub('metal') + '·30 °C = m·L' + sub('f') + ' + m·c' + sub('agua') + '·40 °C. '
       'Para dar tanto calor bajando tan poco, la capacidad calorífica del metal tiene que ser mucho mayor que la del hielo.', B, img=FIG + 'calorimetria-esquema.png'),
    vf('En función del esquema, el calor cedido por el metal es igual al calor latente de fusión de la masa de hielo más el calor necesario para elevar la temperatura del agua a 40 °C.', True,
       'Si el recipiente no intercambia calor, todo lo que cede el metal (de 70 °C a 40 °C) lo absorbe el hielo: primero para fundirse a 0 °C (m·L' + sub('f') + ') y después, ya como agua, '
       'para subir de 0 °C a 40 °C (m·c' + sub('agua') + '·40 °C).', B, img=FIG + 'calorimetria-esquema.png'),
    una('Dada la situación de la figura, elegí la opción correcta.',
        ['*La temperatura de equilibrio quedará más cercana a la del cuerpo de mayor capacidad calorífica', 'Si T' + sub('A') + ' = 2·T' + sub('B') + ', entonces la temperatura de equilibrio es T = T' + sub('A') + '/2',
         'C' + sub('A') + ' y C' + sub('B') + ' son los calores específicos de A y B'],
        'T es el promedio de T' + sub('A') + ' y T' + sub('B') + ' pesado con las capacidades caloríficas: el cuerpo con más C tira más del resultado. Con T' + sub('A') + ' = 2·T' + sub('B')
        + ' queda T = T' + sub('B') + '·(2C' + sub('A') + ' + C' + sub('B') + ')/(C' + sub('A') + ' + C' + sub('B') + '), que no es T' + sub('A') + '/2 salvo que C' + sub('A')
        + ' fuera cero. Y C' + sub('A') + ', C' + sub('B') + ' son capacidades caloríficas (m·c), no calores específicos.', B, img=FIG + 'calorimetro-mezcla.png'),
]
GASES += [
    varias('A partir de la representación gráfica de la figura (pV en función de la temperatura en °C), elegí la o las afirmaciones correctas.',
           ['Representa la ley de variación de un termómetro a volumen constante', '*A partir de la gráfica es posible determinar el cero absoluto de temperatura',
            '*Corresponde a la escala Kelvin de temperaturas: la gráfica representa la ecuación del gas ideal p·V = n·R·T',
            'El punto triple corresponde a −273 °C y es fácilmente realizable en cualquier laboratorio'],
           'pV = nR(t + 273): son rectas que, para cualquier cantidad de gas, se anulan en t = −273 °C, el cero absoluto, donde arranca la escala Kelvin (T = t + 273). '
           'La gráfica es la ecuación de estado en general, no la de un termómetro a volumen constante (que grafica p contra t), y el punto triple del agua está en 0,01 °C.', B, img=FIG + 'pv-t.png'),
    vf('La gráfica p–V muestra transformaciones isotérmicas a distintas temperaturas.', True,
       'Cada curva es pV = nRT con T fija: una hipérbola (p = cte/V), que es la ecuación de estado del gas ideal a temperatura constante. Cuanto más alta la temperatura, más lejos de los ejes queda la curva.',
       B, img=FIG + 'isotermas.png'),
]
TERMO += [
    vf('En la figura, el proceso termodinámico representado es irreversible.', True,
       'El metal caliente y el hielo intercambian calor con una diferencia de temperatura finita, y el sistema no vuelve solo al estado inicial: es irreversible (la entropía del universo aumenta).',
       B, img=FIG + 'calorimetria-esquema.png'),
]
EX_3Q = ('q2 es negativa: las dos positivas la atraen, q1 hacia abajo y q3 hacia la derecha. Son dos fuerzas perpendiculares, así que no se anulan, y la resultante va abajo a la derecha. '
         'Sobre q1, q2 tira hacia arriba y q3 la empuja por la diagonal hacia abajo a la izquierda: la componente x neta es negativa. La fuerza necesita una carga sobre la cual actuar; '
         'lo que es una propiedad del espacio es el campo.')
ELEC += [
    varias('Dado el siguiente sistema de 3 cargas interactuando, indicá la o las opciones correctas.',
           ['La carga q2 es atraída por q1 y rechazada por q3', '*La carga q1 podría desplazarse hacia −x (x negativo) por acción de la fuerza de Coulomb',
            'La fuerza es una propiedad del espacio y no es necesario disponer de cargas para calcularla', '*Sobre la carga 2 la fuerza neta no podría ser nula',
            '*La carga q2 recibe una fuerza neta hacia abajo y a la derecha del plano (cuadrante +x; −y)'], EX_3Q, B, img=FIG + 'tres-cargas.png'),
    varias('Dado el siguiente sistema de 3 cargas interactuando, indicá la o las opciones correctas (otra versión).',
           ['La carga q2 recibe una fuerza neta hacia arriba y a la izquierda del plano (cuadrante −x; +y)', 'Sobre la carga 1 la fuerza neta es cero',
            'La fuerza neta es una propiedad del espacio y puede obtenerse en cualquier punto del espacio cercano al arreglo de cargas', '*La carga q1 no podría nunca desplazarse en dirección +x',
            'Sobre las cargas 1 y 2 no existen fuerzas eléctricas', '*La carga q2 es atraída por q1 y q3'], EX_3Q, B, img=FIG + 'tres-cargas.png'),
]
EX_POS = ('Con dos cargas positivas, V = kq/r' + sub('1') + ' + kq/r' + sub('2') + ' es positivo en todo punto y solo tiende a cero lejos. Las líneas de campo (rojas) salen de las cargas y cortan en ángulo '
          'recto a las equipotenciales (azules). Cuanto más cerca de las cargas, más alto el potencial: V' + sub('3') + ' (la más de afuera) < V' + sub('4') + ' < V' + sub('5') + '. '
          'En el punto medio los dos campos se anulan: ahí E = 0, pero V no.')
EX_DIP = ('En el plano medio del dipolo los dos aportes son iguales y de signo contrario: V' + sub('4') + ' = 0. Del lado de la carga negativa el potencial es negativo y del lado de la positiva, positivo, '
          'con los mismos valores en espejo: V' + sub('1') + ' = −V' + sub('7') + ' y V' + sub('2') + ' = −V' + sub('6') + '. Al alejarse de cada carga el valor absoluto baja: '
          'V' + sub('3') + ' < V' + sub('2') + ' < V' + sub('1') + ' < 0 < V' + sub('7') + ' < V' + sub('6') + ' < V' + sub('5') + '. Las azules son equipotenciales: las líneas de campo las cortan en ángulo recto.')
POT += [
    varias('La figura muestra la modificación que producen 2 cargas positivas en su entorno. Elegí la o las afirmaciones correctas.',
           ['*El potencial eléctrico de la configuración nunca puede ser nulo, salvo en el infinito',
            '*Las líneas rojas representan las líneas de campo eléctrico y las azules, un corte transversal de las superficies equipotenciales',
            'El valor del potencial eléctrico V' + sub('5') + ' es igual a cero siempre en esta configuración', '*El valor del potencial V' + sub('4') + ' es mayor al valor del potencial V' + sub('3'),
            'El campo eléctrico no puede ser nulo en el entorno de las cargas, sólo en el infinito'], EX_POS, B, img=FIG + 'dos-positivas.png'),
    varias('La figura muestra la modificación que producen 2 cargas positivas en su entorno. Elegí la o las afirmaciones correctas (otra versión).',
           ['El potencial eléctrico de la configuración puede ser negativo', 'Las líneas rojas representan las líneas de campo eléctrico y las azules representan superficies gaussianas',
            '*El campo eléctrico puede ser nulo en el espacio entre las cargas, pero no así el potencial', '*El valor del potencial V' + sub('5') + ' es mayor al valor del potencial V' + sub('3') + ' y ambos son positivos',
            'Las líneas de campo eléctrico no siempre son perpendiculares a las superficies equipotenciales que atraviesan'], EX_POS, B, img=FIG + 'dos-positivas.png'),
    varias('La figura muestra la modificación que produce un dipolo eléctrico en su entorno. Elegí la o las afirmaciones correctas.',
           ['*El valor del potencial eléctrico V' + sub('4') + ' es igual a cero siempre en esta configuración', 'Las líneas rojas representan las líneas de campo eléctrico y las azules representan superficies gaussianas',
            'El valor del potencial V' + sub('1') + ' es igual al valor del potencial V' + sub('7'),
            '*Las líneas rojas representan las líneas de campo eléctrico y las azules, un corte transversal de las superficies equipotenciales', '*El potencial V' + sub('7') + ' es menor que el potencial V' + sub('5')],
           EX_DIP, B, img=FIG + 'dipolo.png'),
    varias('La figura muestra la modificación que produce un dipolo eléctrico en su entorno. Elegí la o las afirmaciones correctas (otra versión).',
           ['*El valor del potencial V' + sub('2') + ' es igual al valor del potencial V' + sub('6') + ' cambiando el signo', '*El potencial V' + sub('2') + ' es menor que el potencial V' + sub('1') + ' y ambos son negativos',
            'Las líneas azules representan gaussianas para plantear la integral de Gauss', '*Las líneas rojas son las líneas de campo eléctrico y las azules indican superficies equipotenciales',
            'En la configuración dada el potencial eléctrico nunca puede ser cero, exceptuando el infinito'], EX_DIP, B, img=FIG + 'dipolo.png'),
]

P1 = [
    ('Temperatura y calor', 'Termómetros, dilatación, calor, calor específico y latente, calorimetría', CALOR),
    ('Gases ideales y transformaciones', 'Ecuación de estado, isotérmica, isobárica, isocórica y adiabática', GASES),
    ('Principios de la termodinámica', 'Primera ley, ciclos, máquinas térmicas, segunda ley y entropía', TERMO),
    ('Electrostática', 'Coulomb, campo eléctrico, líneas de campo, Gauss y conductores', ELEC),
    ('Potencial eléctrico', 'Energía potencial, potencial y superficies equipotenciales', POT),
    ('Corriente eléctrica', 'Ley de Ohm, resistividad, temperatura y potencia', CORR),
    ('Como en el parcial', 'Las preguntas de teoría del 1º parcial 2024, en opción múltiple', PR1),
]
P2 = [
    ('Capacitores y dieléctricos', 'Capacidad, dieléctricos, carga y energía', CAPAC + PR2_CAP),
    ('Circuitos', 'Fem, Kirchhoff, instrumentos, circuito RC y resistencia', CIRC + PR2_CIRC),
    ('Campo magnético', 'Fuerza sobre corrientes, campo de un hilo y de un solenoide', MAG + PR2_MAG),
    ('Inducción electromagnética', 'Flujo magnético, Faraday, Lenz e inductancia', IND + PR2_IND),
    ('Propiedades magnéticas', 'Materiales ferromagnéticos y dominios', PROP),
    ('Corriente alterna, ondas y óptica', 'Reactancias, RLC, ondas electromagnéticas e interferencia (unidades 11 a 13)', CA),
]


def comprobar():
    """las cuentas que aparecen en las explicaciones"""
    m = 28.4 / 9.8
    assert abs(1.25e4 / (m * 18.0) - 240) < 1, 'calor específico de la muestra'
    vueltas = {a: n / l for a, n, l in (('a', 500, .30), ('b', 400, .20), ('c', 200, .08), ('d', 300, .15))}
    assert max(vueltas, key=vueltas.get) == 'c' and abs(vueltas['c'] - 2500) < 1e-6, 'solenoide más intenso'
    assert abs(19.5 / 7.98 - 2.5) < 0.1, 'IRAM 2183: Ω/km inversamente proporcional a la sección'
    # Φ1 = Φ2: E·A no depende del radio
    k, q = 8.99e9, 1e-9
    assert abs(k * q / 1 ** 2 * 4 * math.pi * 1 ** 2 - k * q / 2 ** 2 * 4 * math.pi * 2 ** 2) < 1e-9
    # U del triángulo: 3kq²/a baja con a
    assert 3 * k / 1 > 3 * k / 1.5


def armar():
    sec = lambda lista: [dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in lista]
    return {
        'fisica2-1er-parcial': dict(titulo='Física 2 · 1º parcial', descripcion='Termología, gases, termodinámica, electrostática, potencial y corriente: las preguntas de los cuestionarios del campus, revisadas y con el porqué.', secciones=sec(P1)),
        'fisica2-2do-parcial': dict(titulo='Física 2 · 2º parcial', descripcion='Capacitores, circuitos, campo magnético, inducción, propiedades magnéticas, corriente alterna, ondas y óptica: las preguntas del preguntero del campus, revisadas y con el porqué.', secciones=sec(P2)),
    }


def documento(q, cual):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Física 2 · ')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de los cuestionarios del campus y del preguntero que juntaron alumnos de otros años, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con el apunte de la cátedra (Serway) y las cuentas se comprobaron una por una: donde la respuesta que circulaba estaba mal, acá va la correcta, con el porqué.')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span>', '', doc)
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son las consignas de teoría de los parciales de 2024 pasadas a opción múltiple.')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    comprobar()
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                assert sum(v for _, v in p['op']) >= 1, p['en'][:60]
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
                if p['tipo'] == 'varias': assert sum(v for _, v in p['op']) >= 2, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, sub_ in (('fisica2-1er-parcial', '1º parcial', 'p1'), ('fisica2-2do-parcial', '2º parcial', 'p2')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, sub_, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Física 2 · Banco de preguntas del {cual}', f'Física 2 · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
