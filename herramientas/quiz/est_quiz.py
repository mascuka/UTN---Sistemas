#!/usr/bin/env python3
"""Probabilidad y Estadística: el quiz de cada parcial (opción múltiple y verdadero o falso, como en el aula virtual) y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/est-1er-parcial.json   Estadística descriptiva, probabilidad, variables aleatorias y distribuciones (binomial, hipergeométrica,
                              Poisson, uniforme, exponencial y normal).
- quiz/est-2do-parcial.json   Muestreo, distribuciones muestrales, estimación, pruebas de hipótesis, control de calidad, regresión y ANOVA.
- material/probabilidad-y-estadistica/{p1,p2}/teorico/banco-de-preguntas.pdf

De dónde sale: los cuestionarios del campus (el parcial práctico de distribuciones y la evaluación teórica de inferencia, que circulan
como capturas de pantalla), las consignas de opción múltiple del 1º parcial por filas de otra comisión y las de verdadero o falso de un
modelo de la cátedra, más un 1º parcial de opción múltiple de otro curso (2020). Las capturas no se publican (tienen datos de alumnos): acá van transcriptas, una vez cada pregunta. La pregunta de la gráfica de la densidad exponencial va con
la gráfica dibujada de nuevo (est_figuras.py, quiz/img/est/). Los problemas
numéricos se recalcularon con scipy (la normal con z de dos decimales, como en la tabla; la aproximación de la binomial por la normal
con z = (x − n·p)/√(n·p·q), como en el apunte), y la respuesta correcta sale de esa cuenta, no de lo que estaba marcado. Las marcadas
«Práctica» son consignas de los parciales escritos pasadas a opción múltiple, o preguntas armadas con el resumen de la cátedra.

Desde la raíz:
  python3 herramientas/quiz/est_quiz.py           (los dos quiz)
  python3 herramientas/quiz/est_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium, pymupdf y scipy)
"""
import argparse, json, math, os, re, sys
from scipy import stats

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'probabilidad-y-estadistica')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, varias, vf, PRAC, tabla  # noqa: E402

CP = 'Campus · parcial práctico'
CT = 'Campus · evaluación teórica'
FI = '1º parcial por filas'
M6 = 'Modelo de 1º parcial (Fila 1)'
P22 = '2º parcial 2022'
MP2 = 'Modelo de 2º parcial'
OC = 'Parcial de otro curso (2020)'

B, PO, H, N = stats.binom, stats.poisson, stats.hypergeom, stats.norm


def fi(z): return round(N.cdf(round(z, 2)), 4)


def zq(p):
    z0 = N.ppf(p)
    return min((round(z0 + k / 100, 2) for k in range(-3, 4)), key=lambda z: abs(N.cdf(z) - p))


def c(x, d=4): return f'{x:.{d}f}'.replace('.', ',')


def nq(en, ok, malas, ex, f, d=4):
    """opción múltiple numérica: la correcta es la cuenta; las otras, las del campus o los errores más comunes"""
    ops = ['*' + (ok if isinstance(ok, str) else c(ok, d))] + [m if isinstance(m, str) else c(m, d) for m in malas]
    assert len({o.lstrip('*') for o in ops}) == len(ops), (en[:60], ops)
    return una(en, ops, ex, f)


def grupo(base, items, f, d=4):
    """un problema del campus con varios ítems: una pregunta por ítem, con el enunciado completo"""
    return [nq(f'{base}<br><b>{sub}</b>', ok, malas, ex, f, d) for sub, ok, malas, ex in items]


def tvar(xs, ps):
    return tabla([['x'] + [str(x) for x in xs], ['f(x)'] + [c(p, 2).rstrip('0').rstrip(',') if p else '0' for p in ps]])


def momentos(xs, ps):
    e = sum(x * p for x, p in zip(xs, ps)); e2 = sum(x * x * p for x, p in zip(xs, ps))
    return e, e2, e2 - e * e


# ───────────────────────── 1º parcial ─────────────────────────
DESC = [  # estadística descriptiva
    varias('Indicar cuál o cuáles de las siguientes son variables discretas:',
           ['*Número de quejas de los clientes', 'Estatura de una persona', '*Número de empleados de una fábrica', '*Cantidad de autos en un estacionamiento',
            'Distancia entre ciudades', 'Precios en el supermercado', '*Cantidad de hijos que tiene una familia', '*Número de productos defectuosos'],
           'Las discretas se cuentan (toman valores aislados: 0, 1, 2…). La estatura, la distancia y el precio se miden: entre dos valores siempre hay otro posible, son continuas.', FI),
    varias('Indicar cuál o cuáles de las siguientes son variables continuas:',
           ['Número de quejas de los clientes', '*Distancia entre ciudades', '*Estatura de una persona', '*Precios en el supermercado', 'Número de empleados de una fábrica', 'Cantidad de hijos que tiene una familia'],
           'Las continuas surgen de medir y pueden tomar cualquier valor de un intervalo. Las cantidades de quejas, empleados o hijos se cuentan: son discretas.', FI),
    una('¿Qué medida de posición se utiliza para describir un valor que se encuentra en el centro de un conjunto de datos ordenados?', ['Media aritmética', 'Moda', '*Mediana', 'Rango'],
        'La mediana deja la mitad de los datos ordenados por debajo y la mitad por encima. La media es el promedio (puede estar corrida por los extremos), la moda es el más frecuente y el rango es una medida de dispersión.', FI),
    una('Si la mediana de una distribución vale 12, eso quiere decir:',
        ['Que la mitad de la población es 12', 'Que hay 12 sujetos por debajo y 12 por encima', 'Que el 12 % de la población está por debajo', '*Que hay la misma cantidad de datos por debajo de 12 que por encima'],
        'La mediana divide los datos ordenados en dos mitades iguales: el 50 % queda por debajo de 12 y el 50 % por encima. No dice nada de cuántos datos hay.', FI),
    una('El rango intercuartílico es:', ['*La diferencia entre el tercer cuartil y el primero', 'La diferencia entre el primer cuartil y el segundo', 'El 25 % superior menos el 25 % inferior'],
        'RIC = Q3 − Q1: el ancho del 50 % central de los datos. Es la caja del diagrama de caja.', FI),
    una('¿Cuál de las siguientes afirmaciones describe mejor el gráfico de cajas?',
        ['Es un gráfico circular que muestra la distribución porcentual de categorías', 'Es un gráfico de barras que muestra la importancia relativa de diferentes categorías',
         'Es un gráfico utilizado para representar la tendencia temporal de una variable', '*Es un gráfico que muestra la distribución de un conjunto de datos mediante cuartiles y valores atípicos'],
        'La caja va de Q1 a Q3 con una línea en la mediana; los bigotes llegan hasta los datos no atípicos y los atípicos se marcan aparte.', FI),
    una('Si los datos de una distribución tienen asimetría positiva, ¿cuál de las medidas de tendencia central será mayor: la media aritmética o la mediana?',
        ['*Media aritmética', 'Ambas serán iguales', 'Mediana', 'No se puede determinar sin más información'],
        'Con asimetría positiva la cola va hacia los valores altos y arrastra a la media: Mo < Me < x̄.', FI),
    una('En una distribución asimétrica positiva o derecha:', ['*La media se sitúa por encima de la moda', 'La media se sitúa en el mismo lugar que la moda', 'La moda es mayor que la media', 'El coeficiente de variación es positivo', 'La media se sitúa debajo de la moda'],
        'La cola derecha tira de la media hacia los valores grandes: x̄ > Me > Mo. El CV siempre es positivo (no dice nada de la asimetría).', CT),
    una('Una distribución tiene la cola hacia la izquierda (la mayoría de los datos son altos y unos pocos muy bajos). ¿Qué tipo de asimetría tiene y cómo se ordenan las medidas?',
        ['*Asimetría negativa: x̄ < Me < Mo', 'Asimetría positiva: Mo < Me < x̄', 'Asimetría negativa: Mo < Me < x̄', 'Es simétrica: x̄ = Me = Mo'],
        'La cola marca el signo: a la izquierda es negativa. Los pocos valores bajos arrastran a la media hacia la izquierda; la moda queda en el pico.', FI),
    una('¿Cómo se comportan la media, la moda y la mediana en una distribución normal?',
        ['La media es menor que la mediana y que la moda', 'Todas son falsas, porque la normal es una distribución de probabilidad', 'La mediana es mayor que la moda', 'La media es mayor que la mediana', '*La moda, la media y la mediana tienen el mismo valor'],
        'La normal es simétrica respecto de μ: el pico (moda), el punto que deja la mitad del área a cada lado (mediana) y la media coinciden.', CT),
    vf('La mediana es un valor que, en una distribución con pocos datos muy alejados (asimétrica), casi siempre se encuentra entre la media y la moda.', True,
       'En una distribución asimétrica el orden es Mo < Me < x̄ o x̄ < Me < Mo: la mediana queda en el medio.', CT),
    vf('Cuando usamos la desviación estándar, el valor de la variable asociado a la tendencia central, así como el correspondiente a la dispersión, se corresponden con la unidad de medida original de la variable.', True,
       'La desviación estándar es la raíz de la varianza, así que vuelve a la unidad de la variable (la varianza está en la unidad al cuadrado).', M6),
    una('Para comparar la dispersión de los pesos (en kg) y las estaturas (en m) de un mismo grupo de personas, conviene usar:',
        ['*El coeficiente de variación', 'La varianza', 'La desviación estándar', 'El rango'],
        'El CV = S/x̄ no tiene unidades: permite comparar variables medidas en unidades distintas o con medias muy diferentes. La varianza y la desviación dependen de la unidad.', M6),
    una('La tabla de contingencia es una forma de trabajo en probabilidades que muestra:',
        ['*Cantidades de observaciones que corresponden a las categorías mutuamente excluyentes y colectivamente exhaustivas en las que está dividido cada atributo',
         'Cantidades expresadas como frecuencia absoluta o relativa de cada valor de una variable numérica discreta',
         'Cantidades expresadas como frecuencia absoluta acumulada de cada valor de una variable numérica',
         'Cantidades expresadas en % de observaciones de categorías no mutuamente excluyentes'],
        'Cruza dos atributos (sexo y preferencia, turno y aceptación…). Cada atributo se divide en categorías que no se superponen y que juntas cubren todo: así cada caso cae en una sola celda.', CT),
    una('En un polígono de frecuencias, cada punto se ubica:', ['*Sobre la marca de clase, a la altura de la frecuencia de la clase', 'Sobre el límite superior, a la altura de la frecuencia acumulada', 'Sobre el límite inferior, a la altura de la frecuencia relativa acumulada', 'En el centro del gráfico, a la altura de la media'],
        'Se unen los puntos (marca de clase, frecuencia) de cada intervalo. Con las frecuencias acumuladas sobre los límites superiores se arma la ojiva, que es otro gráfico.', PRAC),
    una('Las escalas de medición, de menor a mayor información, son:', ['*Nominal, ordinal, de intervalo y de razón', 'Ordinal, nominal, de razón y de intervalo', 'De intervalo, de razón, nominal y ordinal', 'Nominal, de intervalo, ordinal y de razón'],
        'Nominal solo clasifica (color), ordinal además ordena (nivel de inglés), la de intervalo agrega distancias con un cero arbitrario (temperatura en °C) y la de razón tiene cero absoluto (peso, ingreso).', PRAC),
]

ex_venn = 'Los eventos mutuamente excluyentes no tienen puntos muestrales en común: A ∩ B = ∅, los círculos no se tocan.'
PROB = [  # probabilidad, condicional, Bayes y conteo
    una('Los eventos mutuamente excluyentes son aquellos que:', ['Tienen la misma probabilidad de ocurrencia', '*No tienen puntos muestrales en común', 'Tienen todos los puntos muestrales en común', 'Comparten algunos puntos muestrales'],
        ex_venn + ' Si uno ocurre, el otro no puede ocurrir.', FI),
    una('Un espacio muestral tiene cinco resultados igualmente posibles: E1, E2, E3, E4 y E5. Sean A = {E1, E2}, B = {E3, E4} y C = {E3, E5}. ¿Cuál de las afirmaciones es correcta?',
        ['*A y C son mutuamente excluyentes', 'B y C son mutuamente excluyentes', 'A es complemento de B', 'C es complemento de A'],
        'A ∩ C = ∅. B y C comparten E3. El complemento de A es {E3, E4, E5}, que no es ni B ni C.', FI),
    una('Un espacio muestral tiene ocho resultados igualmente posibles: E1 a E8. Sean A = {E1, E2, E3}, B = {E4, E5, E6} y C = {E5, E7}. ¿Cuál de las afirmaciones es correcta?',
        ['*A y B son excluyentes', 'A es el complemento de B', 'B y C son excluyentes', 'C es el complemento de A'],
        'A ∩ B = ∅. B y C comparten E5, y A ∪ B no es todo el espacio (faltan E7 y E8), así que no son complementos.', FI),
    una('Dos sucesos A y B se dicen independientes cuando:', ['*La probabilidad de A condicionada por B es igual a la probabilidad de A', 'La probabilidad de la unión es igual a la suma de las probabilidades', 'La intersección de A y B es el suceso imposible', 'A y B no pueden ocurrir simultáneamente'],
        'P(A/B) = P(A): saber que ocurrió B no cambia la probabilidad de A; equivale a P(A ∩ B) = P(A)·P(B). Las otras tres describen eventos excluyentes, que justamente son dependientes (si ocurre uno, el otro no).', FI),
    una('Se llama probabilidad de A condicionada a B a la probabilidad de que ocurra A dado que ha sucedido B. Entonces se cumple que:',
        ['*P(A/B) = P(A ∩ B) / P(B), si P(B) > 0', 'P(A/B) = P(A ∩ B) / P(A), si P(B) > 0', 'P(B/A) = P(A ∩ B) / P(B), si P(B) > 0', 'P(A/B) = P(A ∩ B) / P(B), si P(A) > 0', 'Todas las respuestas son incorrectas'],
        'B pasa a ser el nuevo espacio muestral: se divide por P(B), que tiene que ser positiva.', CT),
    una('A y B son eventos de un mismo espacio probabilístico. Uno de los siguientes enunciados es incorrecto, ¿cuál es?',
        ['*Si B es el complemento de A, entonces P(B) = 1 + P(A)', 'Si son mutuamente excluyentes, entonces P(A ∪ B) = P(A) + P(B)', 'Si B está incluido en A, entonces P(A) ≥ P(B)', 'Si A está incluido en B, entonces P(B − A) = P(B) − P(A)'],
        'El complemento cumple P(B) = 1 − P(A). Con un + daría más de 1.', CT),
    nq('Diez ingenieros se postularon para un puesto. Se seleccionará a cuatro como finalistas. ¿De cuántas maneras se puede hacer la selección?', str(math.comb(10, 4)), ['5040', '40', '10000'],
       'No importa el orden: combinaciones C(10, 4) = 10!/(4!·6!) = 210. 5040 = 10·9·8·7 serían variaciones (si importara el orden).', FI),
    nq('Una compañía contrató a 15 empleados y debe asignar seis al turno mañana, cinco al tarde y cuatro al noche. ¿De cuántas maneras se puede hacer la asignación?', '630.630', ['5005', '3.603.600', '2.145'],
       'Permutaciones con repetición (o combinaciones en cadena): 15!/(6!·5!·4!) = C(15,6)·C(9,5) = 5005·126 = 630.630.', FI),
    nq('Hay 10 bolas verdes, 12 azules y 5 rojas. Se saca una bola y luego otra, sin reponer la primera. ¿Cuál es la probabilidad de que la primera sea verde y la segunda roja?', 50 / 702, [50 / 729, 15 / 27, 10 / 27 * 4 / 26],
       'Sin reposición: P(V)·P(R/V) = 10/27 · 5/26 = 50/702 = 0,0712. Con reposición sería 10/27 · 5/27.', M6),
    nq('Los pozos de la región A producen con probabilidad 0,2 y los de la región B con 0,09, de manera independiente. Se perfora un pozo en cada región. ¿Cuál es la probabilidad de que al menos uno produzca?', 1 - .8 * .91, [.29, .018, .728],
       'Al menos uno = 1 − ninguno = 1 − 0,8·0,91 = 0,272. Sumar 0,2 + 0,09 cuenta dos veces el caso en que producen los dos.', FI, d=3),
]
PROB += grupo('Dadas las probabilidades P(J/L) = 0,81; P(J) = 0,63 y P(L) = 0,12 (J′ y L′ son los complementos):', [
    ('P(L/J) es igual a:', .81 * .12 / .63, [.09, .53, .02], 'P(J ∩ L) = P(J/L)·P(L) = 0,81·0,12 = 0,0972 → P(L/J) = 0,0972/0,63 = 0,15.'),
    ('P(J ∪ L) es igual a:', .63 + .12 - .0972, [.47, .10, .35], 'P(J ∪ L) = 0,63 + 0,12 − 0,0972 = 0,65.'),
    ('P(L′ ∩ J) es igual a:', .63 - .0972, [.98, .35, .65], 'Lo de J que no es L: 0,63 − 0,0972 = 0,53.'),
    ('P(L′/J) es igual a:', (.63 - .0972) / .63, [.71, .53, .10], 'P(L′/J) = 1 − P(L/J) = 1 − 0,15 = 0,85.')], CP, d=2)
PROB += grupo('En un club social, el 70 % de los socios son aficionados al tenis y el resto prefiere el golf. De los aficionados al tenis, el 60 % son mujeres; de los aficionados al golf, el 90 % son varones.', [
    ('Probabilidad de que un socio elegido al azar sea aficionado al tenis y mujer:', .42, [.60, .28, .45], 'P(T ∩ M) = 0,7·0,6 = 0,42.'),
    ('Probabilidad de que sea aficionado al golf o varón:', .3 + .55 - .27, [.85, .27, .55], 'P(V) = 0,7·0,4 + 0,3·0,9 = 0,55; P(G ∩ V) = 0,27 → P(G ∪ V) = 0,30 + 0,55 − 0,27 = 0,58.'),
    ('Probabilidad de que sea aficionado al tenis dado que es mujer:', .42 / .45, [.60, .42, .0667], 'P(M) = 0,42 + 0,03 = 0,45 → P(T/M) = 0,42/0,45 = 0,9333.'),
    ('Probabilidad de que sea aficionado al golf dado que es varón:', .27 / .55, [.90, .27, .5091], 'P(G/V) = 0,27/0,55 = 0,4909.')], CP)
PROB += grupo('En una consultora, el 70 % de los empleados son desarrolladores, el 20 % testeadores y el resto analistas. Dominan el inglés el 60 % de los desarrolladores, el 30 % de los testeadores y el 40 % de los analistas.', [
    ('Probabilidad de que un empleado sea testeador o domine el inglés:', .2 + .52 - .06, [.72, .52, .06], 'P(I) = 0,42 + 0,06 + 0,04 = 0,52 → P(T ∪ I) = 0,20 + 0,52 − 0,06 = 0,66.'),
    ('Probabilidad de que sea desarrollador dado que domina el inglés:', .42 / .52, [.60, .42, .70], 'P(D/I) = 0,42/0,52 = 0,8077 (Bayes).'),
    ('Probabilidad de que sea analista dado que no domina el inglés:', .06 / .48, [.60, .10, .06], 'P(I′) = 0,48; P(A ∩ I′) = 0,1·0,6 = 0,06 → 0,06/0,48 = 0,125.'),
    ('Probabilidad de que sea desarrollador y domine el inglés:', .42, [.60, .70, .8077], 'P(D ∩ I) = 0,7·0,6 = 0,42.')], CP)
pd_ = .44 * .05 + .56 * .03
PROB += grupo('En una población el 56 % de los habitantes son mujeres. El 5 % de los varones son daltónicos y el 3 % de las mujeres son daltónicas. Se elige un habitante al azar.', [
    ('¿Cuál es la probabilidad de que sea daltónico?', pd_, [.08, .04, .022], 'P(D) = 0,44·0,05 + 0,56·0,03 = 0,022 + 0,0168 = 0,0388.'),
    ('¿Cuál es la probabilidad de que sea daltónico o varón?', .44 + .0168, [.4788, .0388, .44], 'P(D ∪ V) = 0,44 + 0,0388 − 0,022 = 0,4568.'),
    ('¿Cuál es la probabilidad de que no sea daltónico y sea mujer?', .56 * .97, [.97, .5826, .0168], 'P(D′ ∩ M) = 0,56·0,97 = 0,5432.'),
    ('¿Cuál es la probabilidad de que sea varón, sabiendo que no es daltónico?', .44 * .95 / (1 - pd_), [.44, .418, .5651], 'P(V ∩ D′) = 0,44·0,95 = 0,418; P(D′) = 0,9612 → 0,418/0,9612 = 0,4349.')], CP)
on = .1035 + .17 * .15 + .38 * .31
PROB += grupo('Una clínica atiende tres obras sociales: el 45 % de las consultas son de Osme, el 17 % de Suizomedic y el resto de Afross. Se hicieron online el 23 % de las consultas de Osme, el 15 % de las de Suizomedic y el 31 % de las de Afross; el resto, presenciales.', [
    ('Probabilidad de que un paciente tenga Osme y haya consultado online:', .1035, [.45, .346, .593], 'P(O ∩ On) = 0,45·0,23 = 0,1035.'),
    ('Probabilidad de que haya consultado en forma presencial:', 1 - on, [.69, .1035, .346], f'P(On) = 0,1035 + 0,17·0,15 + 0,38·0,31 = {c(on)} → presencial = 1 − {c(on)} = {c(1 - on)}.'),
    ('Probabilidad de que haya consultado online o tenga Afross:', on + .38 - .38 * .31, [.31, .1178, .2468], f'P(On ∪ A) = {c(on)} + 0,38 − 0,1178 = {c(on + .38 - .1178)}.'),
    ('Si el paciente consultó online, probabilidad de que tenga Suizomedic:', .17 * .15 / on, [.688, .15, .0255], f'P(S/On) = 0,0255/{c(on)} = {c(.0255 / on)}.')], CP)
pa_ = .6 * .9 + .25 * .7 + .15 * .8
PROB += grupo('Una fábrica produce piezas en tres turnos: el 60 % a la mañana, el 25 % a la tarde y el resto a la noche. Son aceptadas el 90 % de las piezas de la mañana, el 70 % de las de la tarde y el 80 % de las de la noche.', [
    ('Probabilidad de que una pieza elegida al azar sea aceptada:', pa_, [.80, .54, .165], 'P(A) = 0,54 + 0,175 + 0,12 = 0,835 (probabilidad total).'),
    ('Probabilidad de que haya sido producida a la tarde, dado que fue aceptada:', .175 / pa_, [.25, .175, .70], 'P(T/A) = 0,175/0,835 = 0,2096 (Bayes).'),
    ('Probabilidad de que sea aceptada o producida a la mañana:', pa_ + .6 - .54, [1.435, .835, .54], 'P(A ∪ M) = 0,835 + 0,60 − 0,54 = 0,895.'),
    ('Probabilidad de que sea rechazada y producida a la noche:', .03, [.20, .15, .165], 'P(R ∩ N) = 0,15·0,20 = 0,03.')], CP)
PROB += grupo('En una empresa el 70 % de los empleados son casados y el 20 % son gerentes. Los eventos «casado» y «gerente» son independientes.', [
    ('Probabilidad de que un empleado esté casado o sea gerente:', .76, [.90, .14, .70], 'Independientes: P(C ∩ G) = 0,7·0,2 = 0,14 → P(C ∪ G) = 0,7 + 0,2 − 0,14 = 0,76.'),
    ('Probabilidad de que esté casado, dado que es gerente:', .70, [.14, .20, .76], 'Por ser independientes, P(C/G) = P(C) = 0,70.')], CP, d=2)
pv_ = .47 * .52 + .12 * .73 + .41 * .49
PROB += grupo('Del total de socios de un club, el 47 % practica tenis, el 12 % atletismo y el resto natación. Son varones el 52 % de los de tenis, el 73 % de los de atletismo y el 49 % de los de natación.', [
    ('Probabilidad de que un socio elegido al azar sea varón:', pv_, [.58, .4671, .2444], f'P(V) = 0,2444 + 0,0876 + 0,2009 = {c(pv_)}.'),
    ('Probabilidad de que practique tenis, sabiendo que es varón:', .2444 / pv_, [.52, .47, .2444], f'P(T/V) = 0,2444/{c(pv_)} = {c(.2444 / pv_)}.'),
    ('Probabilidad de que practique tenis y sea mujer:', .47 * .48, [.48, .2444, .4829], 'P(T ∩ M) = 0,47·0,48 = 0,2256.')], CP)
ph_ = .4 * .3 + .35 * .6 + .25 * .7
PROB += grupo('En un estudio sobre hipertensión y tabaco, el 40 % son no fumadores (el 30 % de ellos tiene hipertensión), el 35 % fumadores moderados (el 40 % de ellos no tiene hipertensión) y el resto fumadores empedernidos (el 70 % tiene hipertensión).', [
    ('Probabilidad de que tenga hipertensión dado que es fumador empedernido:', .70, [.175, .347, .80], 'Es un dato: P(H/E) = 0,70.'),
    ('Probabilidad de que tenga hipertensión y no fume:', .12, [.30, .40, .2376], 'P(H ∩ NF) = 0,4·0,3 = 0,12.'),
    ('Probabilidad de que sea fumador empedernido dado que tiene hipertensión:', .175 / ph_, [.175, .70, .458], f'P(H) = 0,12 + 0,21 + 0,175 = {c(ph_, 3)} → P(E/H) = 0,175/{c(ph_, 3)} = {c(.175 / ph_, 3)}.')], CP, d=3)
pub_ = .41 * .25 + .30 * .6 + .29 * .2
PROB += grupo('Los usuarios de una biblioteca son estudiantes (41 %), profesionales (30 %) y docentes (el resto). De los estudiantes, el 75 % prefiere libros; de los profesionales, el 60 % prefiere publicaciones científicas; de los docentes, el 80 % prefiere libros. Se elige un usuario al azar.', [
    ('La probabilidad de que prefiera un libro, ya que es docente, es:', .80, [.35, .23, .70], 'Es un dato del enunciado: P(L/D) = 0,80.'),
    ('La probabilidad de que sea profesional o prefiera una publicación científica es:', .30 + pub_ - .18, [.2987, .5645, .1850], f'P(Pub) = 0,1025 + 0,18 + 0,058 = {c(pub_)} → P(P ∪ Pub) = 0,30 + {c(pub_)} − 0,18 = {c(.30 + pub_ - .18)}.'),
    ('La probabilidad de que sea estudiante y prefiera una publicación científica es:', .41 * .25, [.3075, .756, .2055], 'P(E ∩ Pub) = 0,41·0,25 = 0,1025.')], OC)
PROB += [
    una('Si un proceso se repite un gran número n de veces y un evento E ocurre m veces, la frecuencia m/n es aproximadamente igual a la probabilidad de E. Esto es según:', ['*La teoría de la frecuencia relativa', 'La teoría clásica', 'La teoría de la frecuencia absoluta', 'La teoría subjetiva'],
        'Es la definición frecuencial (a posteriori). La clásica (Laplace) es casos favorables sobre casos posibles, igualmente probables; la subjetiva es el grado de creencia de quien estima.', OC),
    nq('Un ingeniero hace el 60 % de las cotizaciones de una empresa y se equivoca en el 2 % de ellas; otro hace el 40 % y se equivoca en el 4 %. Se encuentra un error en una cotización. ¿Cuál es la probabilidad de que la haya hecho el segundo ingeniero?',
       .016 / .028, [.40, .4286, .04], 'Bayes: P(E) = 0,6·0,02 + 0,4·0,04 = 0,028 → P(I2/E) = 0,016/0,028 = 0,5714. Es más probable que haya sido el segundo, aunque hace menos cotizaciones.', FI),
    nq('Un estudiante va en auto el 75 % de los días y en colectivo el resto. En auto llega tarde el 30 % de los días; en colectivo llega a tiempo solo el 15 %. Sabiendo que llegó tarde, ¿cuál es la probabilidad de que haya ido en auto?',
       .225 / .4375, [.75, .30, .4857], 'P(T) = 0,75·0,30 + 0,25·0,85 = 0,4375 → P(A/T) = 0,225/0,4375 = 0,5143.', FI),
]

xs1, ps1 = [30, 32, 35, 37, 38, 40], [.05, .1, .25, .3, .2, .1]
e1, e21, v1 = momentos(xs1, ps1)
xs2, ps2 = [3, 4, 5, 7, 8, 9], [.06, .14, .24, .28, .2, .08]
e2, e22, v2 = momentos(xs2, ps2)
xs3, ps3 = [0, 1, 2, 3, 4], [.1, .2, 0, .4, .3]
e3, e23, v3 = momentos(xs3, ps3)
VA = [  # variables aleatorias
    varias('La función de densidad de una variable aleatoria continua:', ['*El área encerrada por ella y el eje X vale uno', '*Es la derivada de la función de distribución', '*Siempre es no negativa', 'Da directamente la probabilidad de cada valor'],
           'f(x) ≥ 0, ∫f(x)dx = 1 y f(x) = F′(x). Pero f(x) no es una probabilidad: en una continua P(X = a) = 0 y las probabilidades son áreas.', CT),
    vf('Una variable aleatoria es una función que asocia un número real con cada elemento del espacio muestral: es un evento numérico que asume distintos valores según procesos aleatorios.', True,
       'Así se define: X: S → ℝ. A cada resultado del experimento le corresponde un número.', CT),
    vf('Cuando los valores de la variable aleatoria surgen de procesos de medición, se trata de una variable aleatoria continua.', True,
       'Medir da valores en un intervalo (peso, tiempo, longitud): continua. Contar da valores aislados: discreta.', CT),
    vf('Una variable aleatoria es discreta si se puede contar su conjunto de resultados posibles, que surgen de procesos de medición.', False,
       'La primera parte está bien, pero los valores de una discreta surgen de contar, no de medir.', CT),
    una('Para verificar que una función F(x) es la función de distribución de una variable aleatoria continua, hay que constatar que:', ['*F(−∞) = 0, F(+∞) = 1 y F es no decreciente', 'F(−∞) = 1 y F(+∞) = 0', 'F(+∞) = 0,5 y F(−∞) = 0,5', 'F(x) puede tomar valores negativos'],
        'F(x) = P(X ≤ x) acumula probabilidad: arranca en 0, termina en 1 y nunca baja.', CT),
]
VA += grupo('Las suscripciones a un canal en sus primeros tres meses tienen esta función de cuantía:' + tvar(xs1, ps1), [
    ('La probabilidad de que las suscripciones superen las 35 es:', .60, [.15, .25, .85], 'P(X > 35) = 0,3 + 0,2 + 0,1 = 0,60 (el 35 no entra).'),
    ('La esperanza de la variable aleatoria es:', e1, [1313.15, 36.24, 35.0], f'E(X) = Σx·f(x) = 1,5 + 3,2 + 8,75 + 11,1 + 7,6 + 4 = {c(e1, 2)}.'),
    ('La desviación estándar de la variable aleatoria es:', math.sqrt(v1), [6.33, 1.84, 1313.15], f'E(X²) = {c(e21, 2)} → V(X) = {c(e21, 2)} − {c(e1, 2)}² = {c(v1, 2)} → σ = {c(math.sqrt(v1), 2)}.'),
    ('V(X + 4) es:', v1, [10.33, 6.52, 40.15], 'Sumar una constante corre los valores pero no cambia la dispersión: V(X + 4) = V(X) = 6,33.')], CP, d=2)
VA += grupo('La cantidad de libros que retiran por año los alumnos de primer año de la biblioteca tiene esta distribución:' + tvar(xs2, ps2), [
    ('El valor esperado de la variable es:', e2, [6.46, 6.36, 10.14], f'E(X) = 0,18 + 0,56 + 1,2 + 1,96 + 1,6 + 0,72 = {c(e2, 2)}.'),
    ('Si en otro año retiraran 4 libros menos cada uno, la cantidad esperada sería:', e2 - 4, [6.22, 10.22, 6.14], 'E(X − 4) = E(X) − 4 = 2,22.'),
    ('La varianza de la variable es:', v2, [41.78, 1.76, 2.22], f'E(X²) = {c(e22, 2)} → V(X) = {c(e22, 2)} − 6,22² = {c(v2, 2)}.'),
    ('P(4 < X < 8) es:', .52, [.66, .86, .26], 'Solo entran el 5 y el 7: 0,24 + 0,28 = 0,52.')], CP, d=2)
VA += grupo('La variable aleatoria X toma los valores 0, 1 y 2 con probabilidades 0,7; 0,2 y 0,1.', [
    ('La esperanza de X + 0,1 es:', .5, [.4, .44, .16], 'E(X) = 0,2 + 0,2 = 0,4 → E(X + 0,1) = 0,5.'),
    ('La desviación estándar de X es:', math.sqrt(.44), [.44, .16, .54], 'E(X²) = 0,2 + 0,4 = 0,6 → V = 0,6 − 0,16 = 0,44 → σ = 0,66.'),
    ('La probabilidad de que X tome un valor menor que 1 es:', .7, [.9, .3, .2], 'Solo el 0: P(X < 1) = 0,7.'),
    ('P(0 < X < 2) es:', .2, [.6, .3, .1], 'Solo el 1: 0,2.')], CP, d=2)
VA += grupo('La cantidad de piezas con defectos de forma por lote tiene esta distribución:' + tvar(xs3, ps3), [
    ('La probabilidad de que la variable tome como máximo el valor 3 es:', .7, [.3, .4, .1], 'P(X ≤ 3) = 1 − P(4) = 0,7.'),
    ('La esperanza de X − 1 es:', e3 - 1, [-1.6, 2.6, 3.6], f'E(X) = 0,2 + 1,2 + 1,2 = {c(e3, 1)} → E(X − 1) = {c(e3 - 1, 1)}.'),
    ('La varianza de X es:', v3, [7.6, 3.8, 1.96], f'E(X²) = 0,2 + 3,6 + 4,8 = 8,6 → V = 8,6 − 2,6² = {c(v3, 2)}.')], CP, d=2)
VA += grupo('Esta tabla da la función de distribución (acumulada) de la variable X:' + tabla([['x', '0', '1', '2'], ['F(x)', '0,7', '0,9', '1']]), [
    ('P(X > 1) es:', .1, [.3, 0.0, .2], 'P(X > 1) = 1 − F(1) = 0,1.'),
    ('La esperanza de X es:', .4, [.6, .44, .16], 'De F salen f(0) = 0,7; f(1) = 0,2; f(2) = 0,1 → E = 0,2 + 0,2 = 0,4.'),
    ('La probabilidad de que X tome valores entre 0 y 1 (ambos inclusive) es:', .9, [.1, .7, .6], 'P(0 ≤ X ≤ 1) = F(1) = 0,9.')], CP, d=2)

DISC = [  # binomial, hipergeométrica y Poisson
    una('Una variable que cuenta el número de éxitos en n pruebas de Bernoulli sigue una distribución binomial cuando:',
        ['*Las pruebas son independientes y la probabilidad de éxito permanece constante', 'El número de pruebas es suficientemente grande', 'La probabilidad de éxito tiende a cero', 'Al aumentar el número de pruebas el producto n·p permanece constante'],
        'Son las condiciones del modelo: n pruebas independientes, dos resultados posibles y p igual en todas. n grande con n·p constante (y p → 0) es la Poisson como límite.', CT),
    una('Los parámetros media y desviación típica de una binomial se calculan:', ['*n·p y √(n·p·q)', 'n/p y n/(p·q)', 'n·p y n·p·q', 'n/p y p·q'],
        'μ = n·p, σ² = n·p·q y σ = √(n·p·q).', CT),
    varias('X sigue una distribución B(5; 0,4). ¿Cuáles de estos valores corresponden al modelo?', ['μ = 2,7', 'σ² = 2,05', '*μ = 2', '*σ = 1,095', '*σ² = 1,2'],
           'μ = n·p = 5·0,4 = 2; σ² = n·p·q = 5·0,4·0,6 = 1,2; σ = √1,2 = 1,095.', CP),
    vf('Una binomial es simétrica cuando p = 0,5.', True, 'Con p = q = 0,5, P(X = k) = P(X = n − k). Si p < 0,5 tiene asimetría positiva y si p > 0,5, negativa.', PRAC),
    una('Si se conocen los parámetros n, p y q de una binomial, para saber si se puede aproximar por una normal:', ['*No se puede prescindir de ningún parámetro', 'Se puede prescindir de p', 'Se puede prescindir de p y q', 'Se puede prescindir de n y p'],
        'Hace falta n·p y n·q (ambos mayores que 5, o n·p·q grande): intervienen n, p y q.', CP),
    una('La variable aleatoria discreta X puede tomar valores de 0 a n (o hasta k, si k < n), y el modelo se aplica cuando la muestra representa más del 5 % de la población. Nos referimos al modelo:',
        ['*Hipergeométrico', 'Binomial', 'Poisson', 'Normal'],
        'Se extrae sin reposición de una población finita (N elementos, k éxitos): las pruebas no son independientes. Si n es menor que el 5 % de N, la binomial da casi lo mismo.', CT),
    vf('En la distribución hipergeométrica las pruebas se efectúan con reemplazo cuando la población es finita (en la binomial los eventos son independientes porque se trabaja con reemplazo en una población finita).', False,
       'La hipergeométrica es sin reemplazo: por eso las pruebas no son independientes y la probabilidad cambia en cada extracción.', M6),
    vf('Las distribuciones de probabilidad se clasifican en continuas: binomial, hipergeométrica y Poisson; o discretas: exponencial, Weibull y normal.', False,
       'Está al revés. Discretas: binomial, hipergeométrica y Poisson. Continuas: exponencial, Weibull y normal.', M6),
    una('Con la función de probabilidad (función de cuantía) del modelo Poisson se calcula:',
        ['*La probabilidad de que un suceso se presente cierta cantidad de veces en un intervalo de tiempo', 'El promedio de veces que se presenta un suceso en un intervalo', 'El tamaño del intervalo en que se presenta o no un suceso', 'La probabilidad de que en un intervalo se presente o no el suceso'],
        'f(x) = e^(−λ)·λ^x / x! da P(X = x): la probabilidad de exactamente x ocurrencias en el intervalo. El promedio es el parámetro λ.', CT),
    nq('En un embarque muy grande de circuitos integrados, la probabilidad de que falle uno cualquiera es 0,10. ¿Cuál es la probabilidad de que en una muestra de 20 fallen a lo sumo 3?', B.cdf(3, 20, .1), [B.pmf(3, 20, .1), 1 - B.cdf(3, 20, .1), B.cdf(2, 20, .1)],
       'Binomial n = 20, p = 0,1: P(X ≤ 3) = P(0) + P(1) + P(2) + P(3) = 0,1216 + 0,2702 + 0,2852 + 0,1901 = 0,8670.', FI),
    nq('El 30 % de un pueblo ve un concurso de televisión. Se llama a 10 personas al azar. ¿Cuál es la probabilidad de que alguna de ellas esté viendo el programa?', 1 - .7 ** 10, [.7 ** 10, .3, B.pmf(1, 10, .3)],
       'Alguna = al menos una: 1 − P(0) = 1 − 0,7¹⁰ = 0,9718.', M6),
    nq('La probabilidad de reacción a un suero es 0,001. ¿Cuál es la probabilidad de que, de 2000 personas, más de 2 tengan reacción?', 1 - PO.cdf(2, 2), [PO.pmf(3, 2), PO.cdf(2, 2), 1 - PO.cdf(3, 2)],
       'n grande y p chico: Poisson con λ = n·p = 2. P(X > 2) = 1 − e⁻²(1 + 2 + 2) = 1 − 0,6767 = 0,3233.', M6),
]
DISC += grupo('Una moneda perfectamente balanceada se arroja 10 veces. ¿Cuál es la probabilidad de que el número de caras sea…', [
    ('por lo menos 4 y no más de 6?', B.cdf(6, 10, .5) - B.cdf(3, 10, .5), [.3769, .2051, .8281], 'B(10; 0,5): P(4) + P(5) + P(6) = (210 + 252 + 210)/1024 = 672/1024 = 0,65625.'),
    ('menor que 7?', B.cdf(6, 10, .5), [.9453, .1718, .6230], 'P(X ≤ 6) = 0,8281.'),
    ('mayor que 4?', 1 - B.cdf(4, 10, .5), [.3769, .2461, .6562], 'P(X ≥ 5) = 1 − P(X ≤ 4) = 1 − 0,3770 = 0,6230.'),
    ('a lo sumo 3?', B.cdf(3, 10, .5), [.0546, .9453, .8281], 'P(X ≤ 3) = (1 + 10 + 45 + 120)/1024 = 0,1719.')], CP)
DISC += grupo('Al probar neumáticos para camión en terreno escabroso, el 25 % de los camiones no completa la prueba sin pinchaduras. De los siguientes 15 camiones, ¿cuál es la probabilidad de que…', [
    ('de tres a seis tengan pinchaduras?', B.cdf(6, 15, .25) - B.cdf(2, 15, .25), [.5387, .9434, .4821], 'B(15; 0,25): P(X ≤ 6) − P(X ≤ 2) = 0,9434 − 0,2361 = 0,7073.'),
    ('menos de cuatro tengan pinchaduras?', B.cdf(3, 15, .25), [.6865, .2252, .5387], 'P(X ≤ 3) = 0,4613.'),
    ('más de cinco tengan pinchaduras?', 1 - B.cdf(5, 15, .25), [.0566, .8516, .1651], 'P(X > 5) = 1 − 0,8516 = 0,1484.'),
    ('al menos 10 no tengan pinchaduras?', B.cdf(5, 15, .25), [.1484, .6865, .3135], 'Al menos 10 sin pinchar = a lo sumo 5 pinchados: P(X ≤ 5) = 0,8516.')], CP)
DISC += grupo('La probabilidad de que un estudiante obtenga el título de arquitecto es 0,3. En un grupo de 7 estudiantes de primer año, ¿cuál es la probabilidad de que…', [
    ('ninguno de los 7 termine la carrera?', .7 ** 7, [.9176, .0002, 0.0], 'B(7; 0,3): P(0) = 0,7⁷ = 0,0824.'),
    ('al menos 2 terminen la carrera?', 1 - B.cdf(1, 7, .3), [.3294, .6471, .2471], 'P(X ≥ 2) = 1 − P(X ≤ 1) = 1 − 0,3294 = 0,6706.'),
    ('a lo sumo 3 no terminen la carrera?', 1 - B.cdf(3, 7, .3), [.0972, .2269, .8740], 'A lo sumo 3 que no terminan = al menos 4 que terminan: 1 − P(X ≤ 3) = 1 − 0,8740 = 0,1260.')], CP)
DISC += grupo('Se estima que 4000 de los 10.000 votantes de una ciudad están en contra de un nuevo impuesto. Se eligen al azar y sin reposición 15 votantes. ¿Cuál es la probabilidad de que…', [
    ('a lo sumo siete estén en contra?', H.cdf(7, 10000, 4000, 15), [.9051, .0948, .2129], 'Hipergeométrica N = 10.000, a = 4000, n = 15: P(X ≤ 7) = 0,7871. Como n es mucho menor que el 5 % de N, da casi lo mismo que la binomial p = 0,4 (0,7869).'),
    ('diez o más estén a favor?', 1 - H.cdf(9, 10000, 6000, 15), [.2170, .7829, .5968], 'A favor: a = 6000 (≈ binomial p = 0,6): P(X ≥ 10) = 0,4031.'),
    ('menos de 7 estén a favor?', H.cdf(6, 10000, 6000, 15), [.1181, .9051, .2129], 'P(X ≤ 6) con p ≈ 0,6 = 0,0949.')], CP)
DISC += grupo('Un vendedor debe visitar 6 de las 10 ciudades de su zona: 6 son de mercado primario y 4 de mercado secundario. Las elige al azar.', [
    ('¿Cuál es la probabilidad de que 4 ciudades sean de mercado primario y 2 de secundario?', H.pmf(4, 10, 6, 6), [.119048, .928571, .071429], 'Hipergeométrica: C(6,4)·C(4,2)/C(10,6) = 15·6/210 = 0,428571.'),
    ('¿Cuál es la probabilidad de que al menos 4 sean de mercado primario?', 1 - H.cdf(3, 10, 6, 6), [.004762, .380952, .995238], '(90 + 24 + 1)/210 = 0,547619.'),
    ('¿Cuál es la probabilidad de que entre 3 y 5 (ambos inclusive) sean de mercado primario?', H.cdf(5, 10, 6, 6) - H.cdf(2, 10, 6, 6), [.542857, .114286, .452381], '(80 + 90 + 24)/210 = 0,923810.')], CP, d=6)
DISC += [
    nq('Las 6 carreras de la facultad eligieron cada una dos alumnos para un sorteo de tres becas. Con la distribución correcta de X: «cantidad de alumnos de Sistemas sorteados», ¿cuál es la probabilidad de que salgan uno o ningún alumno de Sistemas?',
       1 - H.pmf(2, 12, 2, 3), [.92589, .6666, .84374], 'Hipergeométrica N = 12 alumnos, a = 2 de Sistemas, n = 3 becas: P(X ≤ 1) = 1 − P(2) = 1 − C(2,2)·C(10,1)/C(12,3) = 1 − 10/220 = 0,95455.', CP, d=5),
    nq('En un club de 1000 socios, 300 son mujeres. Se eligen al azar y sin reposición 10 socios para una encuesta. ¿Cuál es la probabilidad de que haya a lo sumo 7 varones?', 1 - H.cdf(2, 1000, 300, 10), [.65, .35, .2682], 'A lo sumo 7 varones = al menos 3 mujeres: hipergeométrica N = 1000, a = 300, n = 10 → 1 − P(X ≤ 2) = 0,6182.', CP),
    nq('Veinte empresas están bajo sospecha y 3 de ellas infringen el reglamento. Si se inspeccionan 5 al azar, ¿cuál es la probabilidad de no encontrar ninguna infracción?', H.pmf(0, 20, 3, 5), [.7 ** 5 * 0 + .85 ** 5, H.pmf(1, 20, 3, 5), .25],
       'Sin reposición en una población chica: hipergeométrica. C(17,5)/C(20,5) = 6188/15.504 = 0,3991. Con la binomial (p = 0,15) daría 0,4437, que no corresponde.', FI),
]
vs_ = 8 * .25 * .75 * 32 / 39
DISC += grupo('De un lote de 40 semillas, 10 no están en buenas condiciones. Se toman al azar 8 semillas y se analizan.', [
    ('La probabilidad de que 3 semillas de la muestra no estén en buenas condiciones es:', H.pmf(3, 40, 10, 8), [.2525, .3087, .4224], 'Sin reposición de un lote chico: hipergeométrica N = 40, a = 10, n = 8 → C(10,3)·C(30,5)/C(40,8) = 0,2224. La binomial (p = 0,25) daría 0,2076.'),
    ('La probabilidad de que entre 4 y 6 (ambos inclusive) no estén en buenas condiciones es:', H.cdf(6, 40, 10, 8) - H.cdf(3, 40, 10, 8), [.1025, .0756, .0398], f'P(4) + P(5) + P(6) = {c(H.cdf(6, 40, 10, 8) - H.cdf(3, 40, 10, 8))}.'),
    ('La esperanza y la varianza de X, como par (E(X) ; V(X)), son:', f'(2 ; {c(vs_, 2)})', ['(2 ; 1,50)', '(2,5 ; 1,50)', '(1,15 ; 2,5)'],
     f'E(X) = n·a/N = 8·10/40 = 2; V(X) = n·(a/N)·(1 − a/N)·(N − n)/(N − 1) = 8·0,25·0,75·32/39 = {c(vs_, 2)}. Sin el factor de corrección (N − n)/(N − 1) quedaría 1,50, que es la binomial.')], OC)
DISC += grupo('Los clientes llegan a un servicio automotriz según una Poisson con media de 7 por hora.', [
    ('Probabilidad de que lleguen más de 10 en dos horas:', 1 - PO.cdf(10, 14), [.1757, .0662, .7399], 'λ = 14: 1 − P(X ≤ 10) = 1 − 0,1757 = 0,8243.'),
    ('Número medio de llegadas en dos horas:', '14', ['7', '12', '20'], 'λ es proporcional al intervalo: 7·2 = 14.'),
    ('Probabilidad de que lleguen menos de 20 en tres horas:', PO.cdf(19, 21), [.4710, .5290, .6157], 'λ = 21: P(X ≤ 19) = 0,3843.'),
    ('Probabilidad de que lleguen entre 15 y 25 en dos horas:', PO.cdf(25, 14) - PO.cdf(14, 14), [.6694, .9974, .3280], f'λ = 14: P(X ≤ 25) − P(X ≤ 14) = {c(PO.cdf(25, 14))} − {c(PO.cdf(14, 14))} = {c(PO.cdf(25, 14) - PO.cdf(14, 14))}.')], CP)
DISC += grupo('La probabilidad de que un estudiante tenga escoliosis es 0,004. Se revisan 1875 estudiantes. ¿Cuál es la probabilidad de que…', [
    ('menos de cinco presenten el problema?', PO.cdf(4, 7.5), [.8679, .7586, .2414], 'n grande y p chico: Poisson λ = 1875·0,004 = 7,5. P(X ≤ 4) = 0,1321.'),
    ('ocho, nueve o diez presenten el problema?', PO.cdf(10, 7.5) - PO.cdf(7, 7.5), [.3380, .5246, .6620], 'P(X ≤ 10) − P(X ≤ 7) = 0,8622 − 0,5246 = 0,3376.'),
    ('entre 5 y 15 presenten el problema?', PO.cdf(15, 7.5) - PO.cdf(4, 7.5), [.2414, .7540, .9954], 'P(X ≤ 15) − P(X ≤ 4) = 0,9954 − 0,1321 = 0,8633.')], CP)
DISC += grupo('En la inspección de hojalata se identifican en promedio 0,5 imperfecciones por minuto. Probabilidad de identificar…', [
    ('una imperfección en 5 minutos:', PO.pmf(1, 2.5), [.1219, .8781, .2681], 'λ = 2,5: P(1) = 2,5·e^(−2,5) = 0,2052.'),
    ('al menos una imperfección en 3 minutos:', 1 - PO.pmf(0, 1.5), [.0175, .1839, .9197], 'λ = 1,5: 1 − e^(−1,5) = 0,7769.'),
    ('cuando más cinco imperfecciones en 15 minutos:', PO.cdf(5, 7.5), [.4060, .9502, .1494], 'λ = 7,5: P(X ≤ 5) = 0,2414.'),
    ('entre 2 y 4 imperfecciones en 20 minutos:', PO.cdf(4, 10) - PO.cdf(1, 10), [.3907, .3712, .6288], 'λ = 10: P(X ≤ 4) − P(X ≤ 1) = 0,0293 − 0,0005 = 0,0288.')], CP)
DISC += grupo('Un área es afectada en promedio por seis grandes tormentas tropicales por año.', [
    ('Probabilidad de que en un año la afecten menos de 4 tormentas:', PO.cdf(3, 6), [.2563, .1820, .5210], 'Poisson λ = 6: P(X ≤ 3) = 0,1512.'),
    ('Probabilidad de que la afecten más de dos pero menos de 5:', PO.pmf(3, 6) + PO.pmf(4, 6), [.4442, .1587, .3230], 'P(3) + P(4) = 0,0892 + 0,1339 = 0,2231.')], CP)
DISC += grupo('El sistema de stock de una ferretería detecta en promedio 7 faltantes cada 15 minutos.', [
    ('¿Cuál es la probabilidad de que no detecte faltantes o solo 1?', PO.cdf(1, 7), [.0033, .1333, .0064], 'Poisson λ = 7: e⁻⁷(1 + 7) = 0,0073.'),
    ('¿Cuál es la probabilidad de que en los próximos 5 minutos detecte algún faltante?', 1 - math.exp(-7 / 3), [.9932, .0970, .0068], 'λ = 7/3 en 5 minutos: 1 − e^(−2,33) = 0,9030.'),
    ('El tiempo promedio entre una detección y la siguiente es:', 'Aproximadamente 2 minutos', ['Aproximadamente 0,5 minuto', 'Aproximadamente 15 minutos', 'Aproximadamente 7 minutos'],
     'El tiempo entre eventos de una Poisson es exponencial con media 1/λ: 15/7 = 2,14 minutos.')], CP)
DISC += grupo('Unos encuestadores hacen en promedio 30 entrevistas en 80 minutos.', [
    ('Probabilidad de que hagan más de 40 entrevistas en ese tiempo:', 1 - PO.cdf(40, 30), [.0139, .9676, .0067], 'Poisson λ = 30: 1 − P(X ≤ 40) = 0,0323.'),
    ('Probabilidad de que hagan menos de 10 entrevistas en 40 minutos:', PO.cdf(9, 15), [.8815, .1185, .1522], 'λ = 15: P(X ≤ 9) = 0,0699.')], CP)
DISC += [
    nq('En un control de motores los defectos son de conducción eléctrica (0,56), del dispositivo de arranque (0,30) o de partes componentes (0,14). Hay 5 motores defectuosos en el banco de pruebas. ¿Cuál es la probabilidad de que el defecto de partes componentes aparezca en ninguno o en uno de ellos?',
       .86 ** 5 + 5 * .14 * .86 ** 4, [.14, .4704, .5928], 'Para un solo tipo de defecto la multinomial se reduce a una binomial n = 5, p = 0,14: 0,86⁵ + 5·0,14·0,86⁴ = 0,4704 + 0,3829 = 0,8533.', CP),
]

CONT = [  # distribuciones continuas
    una('¿Qué diferencia a una distribución normal tipificada de una normal general?', ['*Su media es 0 y su desviación típica es 1', 'Su rango de valores oscila entre 0 y 3', 'Su media es 1 y su desviación típica es 0', 'El área bajo su función de densidad es igual a 0,50'],
        'Z = (X − μ)/σ tiene μ = 0 y σ = 1, y por eso se tabula una sola vez. El área total es 1 en cualquier normal (no la distingue).', CT),
    una('La expresión F(x) = 1 − e^(−λx), para x ≥ 0, corresponde a:', ['*La función de acumulación exponencial', 'La función de densidad exponencial', 'La función de densidad normal', 'La función de acumulación normal'],
        'La densidad exponencial es f(x) = λ·e^(−λx); integrándola desde 0 queda F(x) = P(X ≤ x) = 1 − e^(−λx).', CT),
    una('Si se presentan eventos en el contexto de un proceso de Poisson, la longitud del tiempo o del espacio entre eventos sucesivos tiene una distribución de probabilidad:', ['Poisson', '*Exponencial', 'Normal', 'Gamma'],
        'Si las llegadas son Poisson con media λ por unidad de tiempo, el tiempo entre llegadas es exponencial con media 1/λ. La Poisson cuenta eventos; la exponencial mide el intervalo entre ellos.', OC),
    una('La función f(x) = 1/(σ√(2π)) · e^(−½·((x − μ)/σ)²) es:', ['La función de densidad t', 'La función de densidad normal estándar', '*La función de densidad normal', 'La función de cuantía normal'],
        'Es la densidad de una normal con media μ y desviación σ. La estándar es el caso μ = 0, σ = 1; y «cuantía» se usa para las discretas.', OC),
    nq('X se distribuye uniformemente en el intervalo (2, 4). P(2,2 < X < 3,5) es:', 1.3 / 2, [1.3, .55, .35], 'En la uniforme la probabilidad es proporcional al largo: (3,5 − 2,2)/(4 − 2) = 1,3/2 = 0,65.', CP, d=2),
    nq('La corriente en un alambre es uniforme en [0, 20] mA, con f(x) = 0,05. ¿Cuál es su varianza?', 400 / 12, [10.0, 20.0, 5.77], 'Uniforme en [a, b]: E = (a + b)/2 = 10 y V = (b − a)²/12 = 400/12 = 33,33 (σ = 5,77).', CP, d=2),
    nq('La vida de un marcapasos es exponencial con media 16 años. Si ya funciona correctamente hace 5 años, ¿cuál es la probabilidad de que haya que cambiarlo antes de los 25 años?',
       1 - math.exp(-20 / 16), [1 - math.exp(-25 / 16), math.exp(-20 / 16), 1 - math.exp(-5 / 16)],
       'La exponencial no tiene memoria: P(T < 25 / T > 5) = P(T < 20) = 1 − e^(−20/16) = 0,7135.', CP),
    nq('En una distribución N(9; 0,5), calcular K para que P(X < K) = 0,8212.', 9 + zq(.8212) * .5, [9.92, 8.54, 9.82], f'Φ(z) = 0,8212 → z = {c(zq(.8212), 2)} → K = 9 + {c(zq(.8212), 2)}·0,5 = {c(9 + zq(.8212) * .5, 2)}.', CP, d=2),
    nq('En una distribución N(9; 0,5), calcular K para que P(X ≥ K) = 0,8830.', 9 + zq(1 - .883) * .5, [9.60, 8.81, 7.81], f'P(X < K) = 0,117 → z = {c(zq(.117), 2)} → K = 9 − 1,19·0,5 = {c(9 + zq(.117) * .5, 2)}.', CP, d=2),
    nq('Z sigue una N(0, 1). Hallar K para que P(1 ≤ Z ≤ K) = 0,15.', zq(fi(1) + .15), [1.15, .39, 1.04], f'Φ(K) = Φ(1) + 0,15 = 0,8413 + 0,15 = 0,9913 → K = {c(zq(.9913), 2)}.', CP, d=2),
    nq('En una normal de media 4 y desviación 2, calcular a para que P(4 − a < X < 4 + a) = 0,5934.', 2 * zq((1 + .5934) / 2), [.83, 1.18, .5934], 'El intervalo es simétrico: Φ(a/2) = (1 + 0,5934)/2 = 0,7967 → a/2 = 0,83 → a = 1,66.', CP, d=2),
    nq('Un test se aplica a 200 opositores; las puntuaciones son normales con media 60 y desviación 10. ¿Cuántos opositores obtuvieron 70 puntos o más?', '32', ['159', '16', '68'], 'P(X ≥ 70) = P(Z ≥ 1) = 0,1587 → 0,1587·200 = 31,7 ≈ 32.', CP),
    nq('La altura de los candidatos al ejército es normal con media 1,7 y desviación 0,1. ¿Cuál es la probabilidad de que un candidato mida entre 1,7 y 1,9?', fi(2) - .5, [fi(2), .3413, .9544], 'z = 0 y z = 2: Φ(2) − 0,5 = 0,9772 − 0,5 = 0,4772.', CP),
    nq('Una máquina llena latas según una normal de media 34 cl y desviación 1,5 cl. ¿En qué media habría que ajustarla para que solo el 1 % de las latas tenga menos de 33 cl?', 33 + 2.33 * 1.5, [34 - 2.33 * 1.5, 33 + 1.645 * 1.5, 35.5], 'P(X < 33) = 0,01 → z = −2,33 → μ = 33 + 2,33·1,5 = 36,495 cl.', CP, d=3),
    nq('Una máquina llena latas según una normal de media 34 cl y desviación 1,5 cl. Si se desechan las latas con menos de 33 cl, ¿qué proporción se desecha?', fi(-.67), [fi(.67), .33, fi(-1.5)], 'z = (33 − 34)/1,5 = −0,67 → Φ(−0,67) = 0,2514.', CP),
]
CONT += grupo('El número de partículas de amianto en 1 cm² de polvo es una Poisson con media 1000. Se toman 10 cm² de polvo.', [
    ('La probabilidad de que haya menos de 10.200 partículas es:', fi(2), [.9927, .0228, .9544], 'λ = 10.000 es enorme: la Poisson se aproxima por la normal con μ = λ = 10.000 y σ = √λ = 100 → z = 2 → 0,9772.'),
    ('La probabilidad de que haya entre 9800 y 10.200 partículas es:', fi(2) - fi(-2), [.9772, .6826, .9997], 'z = ±2: Φ(2) − Φ(−2) = 0,9544.')], OC)
CONT += grupo('La duración de un láser semiconductor es normal con media 7000 horas y desviación 600 horas.', [
    ('La probabilidad de que falle antes de las 5000 horas es:', fi(-2000 / 600), [.0008, .9996, .9992], 'z = −2000/600 = −3,33 → Φ(−3,33) = 0,0004.'),
    ('La duración que solo supera el 2,5 % de los láseres es:', '8176 horas', ['8150 horas', '8726 horas', '5824 horas'], 'z = 1,96 → 7000 + 1,96·600 = 8176 horas (5824 es el valor que deja el 2,5 % por debajo).'),
    ('El porcentaje de láseres que duran entre 6000 y 8000 horas es:', '90,50 %', ['95,44 %', '97,72 %', '99,30 %'], 'z = ±1000/600 = ±1,67 → Φ(1,67) − Φ(−1,67) = 0,9525 − 0,0475 = 0,9050.')], OC)
CONT += grupo('El salario por hora de una compañía es normal con media 15,90 dólares y desviación 1,50.', [
    ('El porcentaje de trabajadores que ganan entre 13,75 y 16,22 dólares por hora es:', '50,68 %', ['85,15 %', '55,75 %', '62,50 %'], 'z = −1,43 y z = 0,21: Φ(0,21) − Φ(−1,43) = 0,5832 − 0,0764 = 0,5068.'),
    ('El 5 % que más gana tiene un salario por hora mayor que:', '18,37', ['18,84', '17,40', '16,65'], 'z = 1,645 → 15,90 + 1,645·1,50 = 18,37 dólares.'),
    ('La probabilidad de que el salario no se aleje del promedio más de 3 dólares es:', fi(2) - fi(-2), [.9772, .9000, .9750], '±3 dólares son ±2 desviaciones: Φ(2) − Φ(−2) = 0,9544.')], CP)
CONT += [
    nq('El diámetro de unas tuercas es normal con media 1,275 cm y desviación 0,0125 cm. Se aceptan las que miden entre 1,26 y 1,29 cm. ¿Qué porcentaje de tuercas es defectuoso?', '23,02 %', ['76,98 %', '11,51 %', '15,87 %'],
       'z = ±1,2: aceptadas Φ(1,2) − Φ(−1,2) = 0,8849 − 0,1151 = 0,7698 → defectuosas 23,02 %.', FI),
    nq('La temperatura de septiembre es normal con media 18,7 °C y desviación 5 °C. ¿Cuál es la probabilidad de que esté entre 15 °C y 20 °C?', fi(.26) - fi(-.74), [fi(.26), 1 - fi(.46), .2296], 'z = −0,74 y z = 0,26: 0,6026 − 0,2296 = 0,3730.', FI),
    nq('La resistencia de una aleación es normal con media 10 GPa y desviación 1,4 GPa. ¿Cuál es la probabilidad de que una muestra resista más de 13 GPa?', 1 - fi(3 / 1.4), [fi(3 / 1.4), .0668, .1587], 'z = 3/1,4 = 2,14 → 1 − 0,9838 = 0,0162.', FI),
    nq('Se lanza un dado 720 veces. ¿Cuál es la probabilidad de que salga al menos 110 veces el seis?', 1 - fi(-1), [fi(-1), .5, .9772], 'Binomial aproximada por la normal: μ = 720/6 = 120, σ = √(720·1/6·5/6) = 10 → z = (110 − 120)/10 = −1 → P = 1 − Φ(−1) = 0,8413.', CP),
    nq('El 25 % de las viviendas de una región tiene internet. Se eligen 80. ¿Cuál es la probabilidad de que entre 10 y 30 estén conectadas?', fi(10 / math.sqrt(15)) - fi(-10 / math.sqrt(15)), [.9544, .5, .4951],
       'μ = 80·0,25 = 20, σ = √(80·0,25·0,75) = 3,873 → z = ±2,58 → 0,9951 − 0,0049 = 0,9902.', CP),
    nq('El 90 % de los socios de un club veranea en la playa. En un grupo de 60, ¿cuál es la probabilidad de que 50 o menos vayan a la playa?', fi(-4 / math.sqrt(5.4)), [.0655, .9573, .1616],
       'μ = 54, σ = √(60·0,9·0,1) = 2,324 → z = (50 − 54)/2,324 = −1,72 → Φ(−1,72) = 0,0427.', CP),
    nq('El 15 % de la población leyó más de tres libros en el año. En una muestra de 60 personas, ¿cuál es la probabilidad de que más de cinco hayan leído más de tres libros?', 1 - fi(-4 / math.sqrt(7.65)), [fi(-4 / math.sqrt(7.65)), .8980, .5],
       'μ = 9, σ = √(60·0,15·0,85) = 2,766 → z = (5 − 9)/2,766 = −1,45 → 1 − 0,0735 = 0,9265.', CP),
    nq('El 75 % de las personas cree que los tranquilizantes funcionan muy bien. De 80 entrevistadas, ¿cuál es la probabilidad de que entre 55 y 65 coincidan?', fi(5 / math.sqrt(15)) - fi(-5 / math.sqrt(15)), [.7854, .6578, .9842],
       'μ = 60, σ = √(80·0,75·0,25) = 3,873 → z = ±1,29 → 0,9015 − 0,0985 = 0,8030.', CP),
    nq('Se tira 100 veces una moneda perfecta. ¿Cuál es la probabilidad de que el número de caras esté entre 40 y 53?', fi(.6) - fi(-2), [fi(.6), .9544, .6826], 'μ = 50, σ = √(100·0,5·0,5) = 5 → z = −2 y z = 0,6 → 0,7257 − 0,0228 = 0,7029.', CP),
]


# ───────────────────────── 2º parcial ─────────────────────────
MUES = [  # muestreo y distribuciones muestrales
    una('El método asegura una muestra regularmente espaciada, una representación uniforme de los elementos de la población y permite una estimación precisa. Se trata de:',
        ['Muestreo por cuotas', 'Muestreo aleatorio simple', '*Muestreo sistemático', 'Muestreo de criterio', 'Muestreo por conglomerados'],
        'En el sistemático se sortea el primer elemento entre 1 y k = N/n y después se toma uno cada k: la muestra queda pareja en toda la lista.', CT),
    una('En el muestreo sistemático, si la población es adecuada para este tipo de muestreo:',
        ['No se puede calcular la muestra', 'La muestra se reparte uniformemente por toda la población y no es necesario calcular el error del estimador',
         'Se puede calcular el error, que será elevado si la población es heterogénea', '*La muestra se reparte uniformemente por toda la población, pero no se puede calcular el error del estimador solo con la muestra seleccionada'],
        'Cubre toda la población de manera pareja, pero como solo se sortea el arranque, con una única muestra sistemática no se puede estimar su error.', CT),
    una('Se aplica en poblaciones pequeñas y homogéneas, y requiere identificar todos los elementos de la población. Se trata del muestreo:', ['*Aleatorio simple', 'Estratificado', 'Por conglomerados', 'Por cuotas'],
        'Para sortear con la misma probabilidad hace falta el listado completo, y si la población es homogénea no hace falta dividirla en estratos.', CT),
    una('Una población se divide en estratos con distinta participación en el total y desviaciones parecidas. ¿Qué afijación conviene?', ['*Proporcional al tamaño de cada estrato', 'Óptima (de Neyman)', 'Igual para todos los estratos', 'Ninguna: hay que usar muestreo por conglomerados'],
        'Si las desviaciones son parecidas, alcanza con repartir n según el tamaño N_h. Si además las desviaciones son distintas, la afijación óptima le da más muestra al estrato más disperso: n_h = n·N_h·σ_h/ΣN_h·σ_h.', CT),
    una('En el muestreo por conglomerados, los conglomerados son:', ['*Heterogéneos por dentro y parecidos entre sí', 'Homogéneos por dentro y distintos entre sí', 'Siempre del mismo tamaño', 'Elegidos por el criterio del investigador'],
        'Cada conglomerado (un barrio, un curso) es como una población en miniatura; se sortean conglomerados enteros. Los estratos son al revés: homogéneos por dentro.', PRAC),
    una('Para calcular el tamaño de muestra n hace falta disponer de:',
        ['*El error máximo de muestreo que se acepta, la desviación típica de la variable en la población y el nivel de confianza', 'El error máximo de muestreo y la desviación típica del estimador',
         'El error máximo de muestreo y el nivel de confianza', 'La desviación típica del estimador, el nivel de confianza y el riesgo'],
        'n = (z·σ/E)²: entran z (del nivel de confianza), σ de la población y el error E que se tolera.', CT),
    vf('Para estimar el tamaño de muestra de una proporción sin datos previos, se usa P = Q = 0,5.', True, 'P·Q es máximo en 0,5: así se toma el caso más desfavorable y el n alcanza para cualquier proporción.', CT),
    una('Para la secuencia de parámetros (μ, σ², σ, P), la secuencia correcta de estimadores es:', ['*(x̄, s², s, p̂)', '(x̄, s, s², p̂)', '(p̂, s², s, x̄)', '(μ, σ², σ, P)'],
        'Cada parámetro poblacional se estima con su análogo muestral: la media muestral, la varianza muestral (con n − 1), la desviación muestral y la proporción muestral.', CT),
    una('Por el teorema central del límite, la distribución de la media muestral x̄ (n > 30) es aproximadamente normal con:', ['*Media μ y desviación σ/√n', 'Media μ y desviación σ', 'Media μ/n y desviación σ/n', 'Media μ y desviación σ·√n'],
        'E(x̄) = μ y σ(x̄) = σ/√n (el error estándar): con más muestra, la media muestral se concentra más cerca de μ.', PRAC),
    una('En la distribución de la proporción muestral, con muestras grandes y con reposición:', ['*Es aproximadamente normal con media P y varianza P·Q/n', 'Es binomial con media n·P', 'Es una t de Student con n − 1 grados de libertad', 'Tiene varianza P·Q, sin importar n'],
        'p̂ = X/n con X binomial: E(p̂) = P y V(p̂) = P·Q/n; con n grande se aproxima por la normal.', CT),
    una('La varianza de la distribución es σ² = 2ν, siendo ν los grados de libertad. Se trata de la distribución:', ['Poisson', 'Exponencial', '*Chi-cuadrado', 't de Student', 'Normal estándar'],
        'La χ² con ν grados de libertad tiene media ν y varianza 2ν.', CT),
]
ESTI = [  # estimación
    una('Un estimador es insesgado cuando:', ['*Su esperanza coincide con el parámetro', 'Tiene la menor varianza posible', 'Se acerca al parámetro al aumentar n', 'Usa toda la información de la muestra'],
        'E(θ̂) = θ. Por eso la varianza muestral se calcula con n − 1: así es insesgada.', CT),
    una('Un estimador es eficiente cuando:', ['*Entre los insesgados, tiene la menor varianza', 'Su esperanza coincide con el parámetro', 'Se acerca al parámetro al aumentar n', 'Usa toda la información de la muestra'],
        'Es el más concentrado alrededor del parámetro: el de menor dispersión.', CT),
    una('Un estimador es consistente cuando:', ['*Se acerca al parámetro a medida que aumenta el tamaño de la muestra', 'Tiene la menor varianza', 'Su esperanza coincide con el parámetro para cualquier n', 'No depende de la muestra'],
        'Si n → ∞, el sesgo y la varianza tienden a 0.', CT),
    una('Un estimador es suficiente cuando:', ['*Incluye toda la información relevante de la muestra sobre el parámetro', 'Tiene la menor varianza', 'Su esperanza es el parámetro', 'Se acerca al parámetro al crecer n'],
        'Ningún otro estimador calculado con la misma muestra aporta información adicional sobre el parámetro.', CT),
    una('En relación con las técnicas de estimación estadística, elija la afirmación correcta:', ['Solo se rechaza una hipótesis nula si esta es falsa', 'La media muestral es un parámetro', 'Un intervalo de confianza es una estimación confidencial de un parámetro', 'La media poblacional es una estimación puntual', '*Todas las otras son falsas'],
        'Se puede rechazar H₀ siendo verdadera (error tipo I); la media muestral es un estimador (el parámetro es μ); el intervalo es una estimación por intervalos, no «confidencial»; y la media poblacional es el parámetro, no una estimación.', CT),
    vf('La estimación puntual de un parámetro permite determinar el error de estimación.', False, 'Un solo valor no dice cuán lejos está del parámetro: el error y la confianza aparecen en la estimación por intervalos.', CT),
    vf('La inferencia estadística es el procedimiento que usa resultados muestrales para estimar o sacar conclusiones sobre la población.', True, 'Va de la muestra a la población: estimación (puntual o por intervalos) y pruebas de hipótesis.', CT),
    una('En una estimación por intervalos de la media poblacional con varianza desconocida y muestra pequeña se usa la distribución:', ['*t de Student', 'Normal', 'Chi-cuadrado', 'F de Fisher'],
        'Al reemplazar σ por S, (x̄ − μ)/(S/√n) sigue una t con n − 1 grados de libertad. Con muestra grande (n > 30) se puede usar z.', CT),
    una('El intervalo de confianza para la varianza poblacional de una población normal se construye con la distribución:', ['*Chi-cuadrado con n − 1 grados de libertad', 't de Student', 'Normal estándar', 'Binomial'],
        '(n − 1)S²/σ² sigue una χ² con n − 1 gl: (n − 1)S²/χ²_sup < σ² < (n − 1)S²/χ²_inf.', PRAC),
    nq('Con 95 % de confianza, una muestra de 16 datos da media 7,5 y varianza 3,3489. ¿Cuál es el error de estimación?', 2.131 * 1.83 / 4, [1.96 * 1.83 / 4, 2.131 * 3.3489 / 4, 2.131 * 1.83 / 16], 'σ desconocida y n chica: E = t₁₅;₀,₀₂₅·S/√n = 2,131·1,83/4 = 0,9749.', P22),
    nq('En 36 sitios de un río la concentración media de zinc es 2,6 g/ml, con σ = 0,3 conocida. ¿Cuál es el intervalo de confianza del 95 % para la media?', '(2,502 ; 2,698)', ['(2,471 ; 2,729)', '(2,012 ; 3,188)', '(2,551 ; 2,649)'], 'σ conocida → z = 1,96: E = 1,96·0,3/6 = 0,098 → 2,6 ± 0,098. El de 99 % (z = 2,575) es (2,471 ; 2,729).', P22),
    nq('Con 29 datos y una varianza muestral de 9, ¿cuál es el intervalo de confianza del 90 % para la varianza poblacional?', '(6,096 ; 14,887)', ['(5,664 ; 16,460)', '(7,201 ; 11,250)', '(2,469 ; 3,858)'],
       'χ² con 28 gl: 41,337 y 16,928 → 28·9/41,337 < σ² < 28·9/16,928 → (6,096 ; 14,887).', P22),
    nq('Para estimar una proporción con error menor del 1 % y confianza del 95 %, sabiendo que la proporción muestral es 0,07, ¿qué tamaño de muestra hace falta?', '2501', ['2500', '9604', '1764'], 'n = z²·p̂·q̂/E² = 1,96²·0,07·0,93/0,01² = 2500,1 → se redondea hacia arriba: 2501.', P22),
    nq('Veinte observaciones del tiempo de atención dan x̄ = 34 min y S = 2,3. ¿Cuál es el intervalo de confianza del 95 % para la media?', '(32,92 ; 35,08)', ['(32,99 ; 35,01)', '(29,19 ; 38,81)', '(33,75 ; 34,25)'],
       't₁₉;₀,₀₂₅ = 2,093 → E = 2,093·2,3/√20 = 1,076 → 34 ± 1,076. Con z = 1,96 daría (32,99 ; 35,01), que no corresponde con n = 20.', MP2),
    nq('Una población de estudiantes se divide en tres estratos de 450, 1050 y 750 alumnos, con desviaciones 3,15; 2,10 y 4,95. Con afijación óptima, ¿cuántos de los 150 de la muestra corresponden al estrato de 750?', '76', ['50', '29', '45'],
       'Neyman: n_h = n·N_h·σ_h/ΣN_h·σ_h. N·σ = 1417,5; 2205; 3712,5 (Σ 7335) → 150·3712,5/7335 = 75,9 ≈ 76. La proporcional daría 50.', P22),
]
HIPO = [  # pruebas de hipótesis
    varias('El nivel de significación de un test de hipótesis:', ['*Suele ser pequeño y lo fija el investigador o un convenio generalmente aceptado', '*Al disminuir hace aumentar la probabilidad del error de tipo II',
                                                                  '*Da la probabilidad de declarar significativo el resultado de un test cuando en realidad no lo es', 'Es la probabilidad de aceptar la hipótesis nula siendo falsa'],
           'α = P(rechazar H₀ / H₀ verdadera): es declarar significativo algo que no lo es (error tipo I). Se fija de antemano (1 %, 5 %), y si se achica α se agranda la zona de aceptación y sube β. Aceptar H₀ siendo falsa es el error tipo II (β).', CT),
    una('Para tomar la decisión de rechazar la hipótesis nula:', ['El parámetro debe pertenecer al área α', '*El estimador debe caer en la zona de rechazo', 'El parámetro debe pertenecer a la zona de rechazo', 'El estadístico debe pertenecer al área β'],
        'Lo que se compara es el valor observado del estimador (o del estadístico) con la zona de rechazo; el parámetro no se conoce.', CT),
    una('En las pruebas de hipótesis, la distribución t se utiliza para:', ['Pruebas de proporciones poblacionales', 'Pruebas de medias con varianzas poblacionales conocidas', '*Pruebas de medias poblacionales con varianzas poblacionales desconocidas', 'Pruebas de proporciones con muestras pequeñas'],
        'Cuando σ se reemplaza por S, el estadístico es t con n − 1 gl (sobre todo con n chica). Con σ conocida se usa z.', CT),
    una('En una prueba de hipótesis de la media poblacional con varianza poblacional conocida se aplica la distribución:', ['*Normal', 'F', 'Binomial', 'Chi-cuadrado', 't de Student'],
        'z = (x̄ − μ₀)/(σ/√n) es normal estándar si H₀ es cierta.', CT),
    una('En una prueba bilateral de la media con varianza conocida, los puntos críticos que separan las zonas de rechazo y de no rechazo son:', ['*±z de α/2', '±z de α', 'z de α, solo a la derecha', '±t de α/2 con n − 1 gl'],
        'El α se reparte en las dos colas: α/2 en cada una (al 5 %, ±1,96).', CT),
    una('Señale la afirmación falsa sobre los contrastes de hipótesis:', ['Si no se rechaza la hipótesis nula, los resultados no son concluyentes', 'La hipótesis alternativa se opone a la nula', 'La hipótesis nula puede ser rechazada', 'La hipótesis alternativa puede ser aceptada', '*La hipótesis nula es aquella para la que buscamos evidencia a favor'],
        'Se busca evidencia en contra de H₀ (a favor de H₁). No rechazarla no prueba que sea cierta: solo que la muestra no alcanza para descartarla.', CT),
    una('Un contraste de hipótesis se considera no significativo si:', ['*Una muestra aleatoria es coherente con la hipótesis nula', 'Una muestra aleatoria no es coherente con la hipótesis nula', 'La hipótesis nula es más probable que la alternativa', 'El estadístico cae en la zona de rechazo'],
        'No significativo = la diferencia entre lo observado y H₀ se explica por el azar del muestreo: no se rechaza H₀.', CT),
    una('Cuando se relacionan todos los valores posibles del parámetro según la hipótesis alternativa con sus probabilidades (1 − β), se forma:', ['*La curva de potencia', 'La curva operatoria característica', 'La curva alternativa', 'La curva compuesta'],
        '1 − β es la potencia: la probabilidad de rechazar H₀ cuando es falsa. La curva OC grafica β (la probabilidad de aceptar).', CT),
    una('En una dócima lateral derecha, a los valores del estimador que caen en la zona de rechazo se los considera:',
        ['*Con una diferencia significativa con el valor de H₀ y, por lo tanto, poco significativa con un valor del parámetro mayor que el de H₀',
         'Con una diferencia poco significativa con el valor de H₀ y significativa con un valor menor',
         'Con una diferencia significativa con el valor de H₀ y poco significativa con un valor menor',
         'Con una diferencia poco significativa con el valor de H₀ y con cualquier otro valor'],
        'Un valor muy alto del estimador está lejos de θ₀ (diferencia significativa: se rechaza H₀) y es coherente con un parámetro mayor, que es lo que dice H₁.', CT),
    vf('En una dócima lateral izquierda no se rechaza la hipótesis nula si el valor observado del estimador es mayor que el valor crítico.', True, 'La zona de rechazo está a la izquierda del valor crítico: si el estimador queda a la derecha, cae en la zona de no rechazo.', CT),
    vf('El error tipo I es rechazar la hipótesis nula siendo cierta.', True, 'Su probabilidad es α. El error tipo II es aceptarla siendo falsa (β).', CT),
    vf('Una hipótesis estadística es una aseveración o conjetura sobre un parámetro de una o más poblaciones.', True, 'Se plantea sobre la población (μ, σ², P…), no sobre la muestra.', CT),
    vf('En una dócima lateral derecha, si el p-valor es mayor que el nivel de significación, el valor observado del estadístico pertenece a la zona de no rechazo.', True,
       'p-valor > α quiere decir que el resultado no es tan extremo como para rechazar: no se rechaza H₀.', CT),
    una('La potencia de una prueba es:', ['*La probabilidad de rechazar H₀ cuando es falsa: 1 − β', 'La probabilidad de rechazar H₀ cuando es verdadera: α', 'La probabilidad de aceptar H₀ cuando es falsa: β', 'El nivel de confianza: 1 − α'],
        'Es la probabilidad de no cometer el error tipo II. Para un α fijo, crece con n y con la distancia entre el valor real y el de H₀.', PRAC),
    nq('Se cree que el tiempo medio en paro es 13,5 meses. Una muestra de 45 da media 17,2 y desviación 15,3. Con α = 5 % (bilateral), el estadístico y la decisión son:', 'z = 1,62: no se rechaza H₀', ['z = 1,62: se rechaza H₀', 'z = 0,24: no se rechaza H₀', 'z = 10,88: se rechaza H₀'],
       'z = (17,2 − 13,5)/(15,3/√45) = 3,7/2,281 = 1,62; como |z| < 1,96 no se rechaza H₀.', MP2),
    nq('Una marca dice que a lo sumo el 6 % de sus nueces están vacías. De 300 nueces, 21 están vacías. Con α = 1 %, el estadístico y la decisión son:', 'z = 0,73 < 2,33: se acepta la afirmación', ['z = 0,73 > −2,33: se rechaza la afirmación', 'z = 2,33: se rechaza la afirmación', 'z = 7,29: se rechaza la afirmación'],
       'p̂ = 0,07; H₀: p ≤ 0,06; σ_p = √(0,06·0,94/300) = 0,0137 → z = 0,01/0,0137 = 0,73, menor que z crítico 2,33 (cola derecha).', P22),
    nq('Se sospecha que una máquina produce piezas con varianza mayor que 8 mm². Una muestra de 25 piezas da S² = 9,1 mm². Con α = 0,05, el estadístico y la decisión son:', 'χ² = 27,3 < 36,415: no se rechaza H₀', ['χ² = 27,3 > 13,848: se rechaza H₀', 'χ² = 28,4: se rechaza H₀', 'χ² = 21,1: no se rechaza H₀'],
       'χ² = (n − 1)S²/σ₀² = 24·9,1/8 = 27,3; el crítico de la cola derecha con 24 gl es 36,415: no hay evidencia de que la varianza haya subido.', MP2),
]
CAL = [  # control de calidad, regresión y ANOVA
    una('En control de calidad, las causas asignables de variación son:', ['*Variaciones grandes e inusuales con una causa identificable (mala puesta a punto, material defectuoso, error del operario)', 'Variaciones pequeñas y propias del proceso (desgaste normal, vibración)', 'Las que se ven solo en el muestreo de aceptación', 'Las que no se pueden eliminar'],
        'Las causas comunes o aleatorias son pequeñas e inevitables; las asignables se pueden encontrar y eliminar. Un punto fuera de los límites indica una causa asignable.', PRAC),
    una('Los límites de un gráfico de control de medias con μ y σ conocidas son:', ['*μ ± 3σ/√n', 'μ ± 1,96σ', 'μ ± 3σ', 'x̄ ± 2S'],
        'LSC = μ + 3σ/√n y LIC = μ − 3σ/√n, con n el tamaño de cada muestra: se grafican medias, cuya desviación es σ/√n.', PRAC),
    una('En un gráfico de control se observan ciclos (subidas y bajadas que se repiten), aunque todos los puntos están dentro de los límites. ¿Qué se debería hacer?', ['*Buscar la causa asignable que los produce y eliminarla: el proceso no está bajo control', 'Nada: todos los puntos están dentro de los límites', 'Ensanchar los límites de control', 'Achicar el tamaño de las muestras'],
        'Un patrón no aleatorio (ciclos, tendencias, rachas) es señal de una causa asignable aunque no haya puntos afuera.', MP2),
    una('En el control de procesos, ajustar un proceso que en realidad está bajo control es:', ['*Un error tipo I', 'Un error tipo II', 'Una decisión correcta', 'Un error de muestreo de aceptación'],
        'Es como rechazar H₀ («el proceso está bajo control») siendo cierta. Seguir con un proceso fuera de control es el error tipo II.', PRAC),
    una('El coeficiente de determinación r² indica:', ['*La proporción de la variación total de Y explicada por la regresión', 'La pendiente de la recta de regresión', 'Si la relación es directa o inversa', 'El error estándar de la estimación'],
        'r² = variación explicada / variación total. Si r = 0,9, la recta explica el 81 % de la variación.', PRAC),
    una('Un coeficiente de correlación lineal r = −0,95 indica:', ['*Una relación lineal fuerte e inversa', 'Una relación lineal débil', 'Que no hay relación entre las variables', 'Una relación lineal fuerte y directa'],
        'r va de −1 a 1: el signo dice si es directa o inversa y el valor absoluto, cuán bien los puntos siguen una recta.', PRAC),
    una('La recta de regresión por mínimos cuadrados es la que:', ['*Minimiza la suma de los cuadrados de las diferencias entre los valores observados y los estimados de Y', 'Pasa por todos los puntos', 'Une el primer punto con el último', 'Maximiza el coeficiente de correlación'],
        'Elige a y b de y = a + bx de modo que Σ(yᵢ − yc)² sea mínima.', PRAC),
    una('En el análisis de varianza (ANOVA) de un factor, lo que se prueba es:', ['*Si las medias de los tratamientos son todas iguales', 'Si las varianzas de los tratamientos son distintas', 'Si las variables están correlacionadas', 'Si la muestra es aleatoria'],
        'H₀: μ₁ = μ₂ = … = μ_k. Se compara la variación entre tratamientos con la variación dentro de ellos mediante F = CM entre / CM dentro.', PRAC),
    una('En el ANOVA, si el estadístico F es mucho mayor que el valor crítico de la tabla:', ['*Se rechaza la igualdad de las medias: al menos un tratamiento difiere', 'Se acepta que todas las medias son iguales', 'Las varianzas son iguales', 'Hay que usar una prueba t'],
        'Un F grande significa que la variación entre grupos es mucho mayor que la que hay dentro de cada grupo.', PRAC),
]


# ─── Preguntas de la evaluación teórica del campus que circulan como fotos (las opciones con fórmulas van como texto;
#     la de la gráfica de la densidad, con la gráfica dibujada de nuevo con est_figuras.py) ───
PIEZA = ('<span style="display:inline-flex;align-items:center;gap:6px;vertical-align:middle">f(x) ='
         '<span style="font-size:2.4em;font-weight:200;line-height:1">{</span>'
         '<span style="display:inline-block;line-height:1.45">q &nbsp;si x = 0<br>p &nbsp;si x = 1<br>0 &nbsp;en otro caso</span></span>')
DESC += [
    una('Se pregunta a los individuos su opinión sobre una cuestión, pudiendo valorar estos su respuesta en términos de: en contra, en parte a favor, muy a favor, totalmente de acuerdo. Elija la afirmación correcta:',
        ['*La variable es de tipo ordinal', 'La variable es de tipo cualitativo nominal', 'Podemos calcular el coeficiente de variación', 'Podemos calcular la media', 'Ninguna de las anteriores es cierta'],
        'Las categorías tienen un orden (de «en contra» a «totalmente de acuerdo») pero no son números: es una variable cualitativa ordinal. Como no hay distancias medibles entre categorías, '
        'no se pueden calcular la media ni el coeficiente de variación; sí la moda y la mediana.', CT),
    una('El coeficiente se obtiene de esta forma: [(1/n)·Σ(x<sub>i</sub> − x̄)⁴] / s⁴ − 3. Su información se usa para saber:',
        ['La representatividad de la muestra', 'Los límites muestrales', '*La curtosis de un conjunto de datos', 'La simetría de un conjunto de datos', 'La asimetría de un conjunto de datos'],
        'Es el momento de orden 4 respecto de la media dividido por s⁴: mide el apuntamiento (curtosis). Se le resta 3, lo que da la normal: si queda positivo la distribución es más apuntada que la normal '
        '(leptocúrtica) y si queda negativo, más aplastada (platicúrtica). La asimetría se mide con el momento de orden 3.', CT),
    una('En una distribución normal:',
        ['*La moda, la media y la mediana tienen el mismo valor', 'La media es mayor que la mediana', 'La media es menor que la mediana y menor que la moda', 'La mediana es mayor que la moda', 'Ninguna de las anteriores'],
        'La normal es simétrica y tiene un solo pico en μ: media = mediana = moda = μ.', CT),
    una('Señale cuál de las siguientes afirmaciones es verdadera:',
        ['Las marcas de clase de una variable cualitativa se calculan como los puntos medios de los intervalos', 'La media, la mediana y la moda resumen todo tipo de información de los datos',
         'La media, la mediana y el rango orientan sobre la tendencia central de los datos', 'El rango orienta sobre la simetría de la distribución', '*La desviación típica orienta sobre la «validez» (representatividad) de la media'],
        'Cuanto más chica es la desviación típica, más se parecen los datos a la media y mejor la representa. El rango es una medida de dispersión, no de tendencia central ni de simetría, '
        'y una variable cualitativa no tiene intervalos ni marcas de clase.', CT),
    una('El coeficiente de variación:',
        ['*Permite comparar la dispersión de dos poblaciones', 'No depende de la media ni de la desviación típica', 'Depende de la escala que se use al medir la variable', 'Es menor que la media', 'Es menor que la desviación típica'],
        'CV = s/x̄: es la desviación medida en «medias», sin unidades. Por eso sirve para comparar la dispersión de poblaciones o variables distintas, y no cambia si se cambia la unidad. '
        'No tiene por qué ser menor que la media ni que la desviación (si x̄ < 1, CV > s).', CT),
]
PROB += [
    una('Un «espacio probabilístico» puede ser:',
        ['Aleatorio o determinístico', 'Mutuamente excluyente o no mutuamente excluyente', 'Cuantitativo o cualitativo', 'Elemental o compuesto', '*Discreto o continuo'],
        'Depende de cuántos resultados tenga: discreto si son finitos o se pueden numerar (tirar un dado) y continuo si son todos los valores de un intervalo (medir un tiempo). '
        'Los que son elementales o compuestos, y mutuamente excluyentes o no, son los sucesos.', CT),
]
VA += [
    una('Sea una variable X y una constante k. La varianza (V) cumple la siguiente propiedad:',
        ['V(k·X) = k²·[V(X)]²', 'V(k·X) = k²·V(k)', '*V(k·X) = k²·V(X)', 'V(k·X) = k·V(X²)', 'V(k·X) = k·V(X)'],
        'V(kX) = E[(kX − kμ)²] = k²·E[(X − μ)²] = k²·V(X): la constante sale al cuadrado. Sumar una constante, en cambio, no cambia la varianza.', CT),
    una('Si se tiene la variable Y y una constante k, la media aritmética cumple la propiedad:',
        ['*M(k + Y) = k + M(Y)', 'M(k + X) = k·M(X)', 'M(k + Y) = x·M(Y)', 'M(k + Y) = k·M(Y)', 'M(k·Y) = k + M(Y)'],
        'Sumar k a todos los datos corre la media en k: M(k + Y) = k + M(Y). Multiplicarlos por k la multiplica: M(k·Y) = k·M(Y).', CT),
]
DISC += [
    una('Si la variable aleatoria X toma los valores x₁, x₂, …, x<sub>k</sub> con idénticas probabilidades, la distribución de probabilidades está dada por f(x; k) = 1/k. Se trata de la distribución:',
        ['*Uniforme discreta', 'Poisson', 'Binomial', 'Uniforme continua', 'Hipergeométrica'],
        'Son k valores sueltos, todos con la misma probabilidad 1/k (como las caras de un dado): uniforme discreta. La uniforme continua reparte la probabilidad en todo un intervalo.', CT),
    una('La esperanza matemática y la varianza de esta distribución de variable aleatoria discreta son iguales, ya que tiene un único parámetro. Nos referimos a la distribución:',
        ['Binomial', '*Poisson', 'Bipuntual', 'Hipergeométrica', 'Uniforme'],
        'En la Poisson E(X) = V(X) = λ. En la binomial E = n·p y V = n·p·q, que es menor.', CT),
    una('Si la función de probabilidad es ' + PIEZA + ' se trata de la función de probabilidad de la distribución:',
        ['Poisson', '*Bernoulli', 'Binomial', 'Uniforme discreta', 'Uniforme continua'],
        'Es un solo ensayo: éxito (x = 1) con probabilidad p o fracaso (x = 0) con probabilidad q = 1 − p. La binomial cuenta los éxitos en n ensayos de Bernoulli.', CT),
]
CONT += [
    una('Una de las siguientes distribuciones de probabilidad corresponde a una variable aleatoria continua:',
        ['Bernoulli', '*Normal', 'Poisson', 'Hipergeométrica', 'Binomial'],
        'Bernoulli, binomial, hipergeométrica y Poisson cuentan (toman valores enteros). La normal toma cualquier valor real.', CT),
    vf('La distribución exponencial se aplica si lo que interesa es el tiempo o el espacio hasta la ocurrencia del primer evento, el tiempo entre dos eventos sucesivos, '
       'o el tiempo que transcurre hasta que se presenta el primer evento después de cualquier punto elegido al azar.', True,
       'Es el tiempo de espera de un proceso de Poisson. Como no tiene memoria, da lo mismo empezar a contar en un evento o en un instante cualquiera.', CT),
    vf('La gráfica típica que muestra los valores de la función de densidad del modelo exponencial es la de la figura.', False,
       'La densidad exponencial f(x) = α·e<sup>−αx</sup> vale α en x = 0 y desde ahí baja siempre: la curva arranca arriba, pegada al eje vertical, y no tiene joroba. '
       'La de la figura sube y después baja, como una chi-cuadrado.', CT, img='quiz/img/est/densidad-con-joroba.png'),
]
MUES += [
    una('En la distribución de la media muestral para MCR (muestreo con reposición), se afirma que:',
        ['E(x̄) = σ²', 'E(x̄) = σ', 'E(x) = μ', '*E(x̄) = μ', 'E(x̄) ≠ μ'],
        'El promedio de todas las medias muestrales posibles es la media de la población: E(x̄) = μ (con reposición o sin ella). E(x) = μ habla de la variable, no de la media muestral.', CT),
    una('En la distribución de la media muestral para MSR (muestreo sin reposición), se afirma que:',
        ['V(x̄) = (σ²/N)·(N − n)/(N − 1)', 'V(x̄) = (σ²/√n)·(N − n)/(N − 1)', 'V(x) = σ²/n', '*V(x̄) = (σ²/n)·(N − n)/(N − 1)', 'V(x̄) ≠ (σ²/n)·(N − n)/(N − 1)'],
        'Sin reposición, la varianza de x̄ es la de con reposición (σ²/n) por el factor de corrección para poblaciones finitas (N − n)/(N − 1), que es menor que 1.', CT),
    una('Si se trabaja con una población, la varianza se obtiene con la siguiente fórmula teórica o conceptual:',
        ['*σ² = Σ<sub>i=1</sub><sup>N</sup> (x<sub>i</sub> − μ)² / N', 'σ² = Σ<sub>i=1</sub><sup>N</sup> (x̄<sub>i</sub> − μ)² / N', 'σ² = Σ<sub>i=1</sub><sup>N</sup> (x<sub>i</sub> − μ)² / n',
         'σ² = Σ<sub>i=1</sub><sup>n</sup> (x<sub>i</sub> − μ)² / N'],
        'En la población entran los N elementos y la media poblacional μ, y se divide por N. Con una muestra se usan los n datos y x̄, y se divide por n − 1.', CT),
]
ESTI += [
    una('En una estimación por intervalos de la proporción poblacional se utiliza:',
        ['Z = (p̂ − P) / √(q(1 − p)/n)', 'Z = (q − P) / √(p(1 − p)/n)', '*Z = (p̂ − P) / √(p̂(1 − p̂)/n)', 'Z = (p̂ − P) / √(p(1 − p)/N)', 't = (p̂ − P) / √(p(1 − p)/n)'],
        'Con n grande, p̂ es casi normal con media P y desviación √(P(1 − P)/n). Como P es lo que se busca, en el intervalo se reemplaza por p̂: p̂ ± z·√(p̂(1 − p̂)/n). Va z (no t) y n, el tamaño de la muestra.', CT),
    una('En estimación por intervalos de la proporción poblacional, con muestras grandes, se utiliza la:',
        ['Distribución F', 'Distribución hipergeométrica', 'Distribución binomial', '*Distribución normal', 'Distribución chi-cuadrado'],
        'La cantidad de éxitos es binomial, pero con n grande (n·p y n·q mayores que 5) p̂ se aproxima por una normal y el intervalo se arma con z.', CT),
    una('En general, los límites de un intervalo de confianza se obtienen de la siguiente manera:',
        ['Estimador ± desviación estándar del estimador', 'Estimador ± desviación estándar muestral', 'Parámetro ± desviación estándar muestral', '*Estimador ± error de estimación', 'Parámetro ± error de estimación'],
        'El intervalo se centra en la estimación puntual y se abre a cada lado el error de estimación (por ejemplo, z·σ/√n para la media): θ̂ ± e. El parámetro no se conoce: es lo que se estima.', CT),
    una('La estimación por intervalos consiste en obtener un cierto intervalo aleatorio (L<sub>i</sub>; L<sub>s</sub>). Para obtenerlo se parte de:',
        ['El parámetro', 'Un estimador sesgado', '*La estimación puntual', 'Un valor cualquiera de la muestra', 'Un valor constante'],
        'Primero se calcula la estimación puntual (por ejemplo, x̄) con un estimador insesgado, y a partir de ella se suma y resta el error de estimación.', CT),
    una('Un elemento para la estimación por intervalo es el «coeficiente de confianza». ¿Cuál es su expresión general?',
        ['1 − α = Pr[k₁ < k = f(θ) < k₂]', '1 − α = Pr[θ̂ − k₁ < k = f(θ) < θ̂ − k₂]', '*1 − α = Pr[k₁ < k = f(θ, θ̂) < k₂]', '1 − α = Pr[k = f(θ, θ̂) < k₁] + Pr[k = f(θ, θ̂) > k₂]',
         '1 − α = Pr[θ̂ − k₁ < k = f(θ̂ − θ) < θ̂ − k₂]'],
        'Se usa una variable pivote k = f(θ, θ̂) que depende del parámetro y del estimador y tiene distribución conocida (por ejemplo, z = (x̄ − μ)/(σ/√n)). 1 − α es la probabilidad de que caiga entre k₁ y k₂; '
        'despejando θ salen los límites. La suma de las dos colas da α, no 1 − α.', CT),
]
HIPO += [
    una('Para tomar la decisión de no rechazar la hipótesis nula:',
        ['El estimador debe caer en zona de rechazo', 'El parámetro debe pertenecer a la zona de no rechazo', '*El estimador debe caer en zona de no rechazo', 'El parámetro debe pertenecer a la zona de aceptación', 'El estadístico debe pertenecer al área β'],
        'Se decide con lo que da la muestra (el estimador o el estadístico), nunca con el parámetro, que no se conoce: si cae en la zona de no rechazo, no se rechaza H₀.', CT),
    una('En una prueba de hipótesis de media poblacional, cuando la varianza poblacional es desconocida y la muestra es pequeña, se aplica la:',
        ['Distribución chi-cuadrado', 'Distribución hipergeométrica', 'Distribución F', '*Distribución t de Student', 'Distribución normal'],
        'Sin σ se usa s, y con n < 30 el estadístico (x̄ − μ₀)/(s/√n) sigue una t de Student con n − 1 grados de libertad.', CT),
    vf('Una prueba es de una cola lateral derecha (zona de rechazo a la derecha) cuando la hipótesis alternativa plantea un valor del parámetro o una serie de valores mayores al valor del parámetro propuesto en la hipótesis nula.', True,
       'H₀: θ ≤ θ₀ y H₁: θ > θ₀. Los valores del estimador que contradicen a H₀ son los grandes, así que la zona de rechazo (de área α, sin dividir por 2) queda a la derecha.', CT),
]

P1 = [
    ('Estadística descriptiva', 'Variables, gráficos, medidas de posición y dispersión, asimetría', DESC),
    ('Probabilidad', 'Eventos, condicional, independencia, probabilidad total, Bayes y conteo', PROB),
    ('Variables aleatorias', 'Función de cuantía, de densidad y de distribución, esperanza y varianza', VA),
    ('Binomial, hipergeométrica y Poisson', 'Las distribuciones discretas', DISC),
    ('Uniforme, exponencial y normal', 'Las distribuciones continuas y la aproximación de la binomial por la normal', CONT),
]
P2 = [
    ('Muestreo y distribuciones muestrales', 'Tipos de muestreo, tamaño de muestra y teorema central del límite', MUES),
    ('Estimación', 'Propiedades de los estimadores e intervalos de confianza', ESTI),
    ('Pruebas de hipótesis', 'Hipótesis, errores, nivel de significación y potencia', HIPO),
    ('Control de calidad, regresión y ANOVA', 'Gráficos de control, correlación y análisis de varianza', CAL),
]


def comprobar():
    """las respuestas que se dan como texto"""
    assert abs(e1 - 36.15) < 1e-9 and round(v1, 2) == 6.33 and round(e2, 2) == 6.22 and round(v2, 2) == 3.09 and round(v3, 2) == 1.84
    assert round(B.cdf(6, 10, .5) - B.cdf(3, 10, .5), 4) == .6562 and round(1 - B.cdf(4, 10, .5), 4) == .6230
    assert round(H.pmf(4, 10, 6, 6), 6) == .428571 and round(1 - H.pmf(2, 12, 2, 3), 5) == .95455
    assert round(1 - H.cdf(2, 1000, 300, 10), 4) == .6182
    assert abs(on - .2468) < 1e-9 and round(.17 * .15 / on, 3) == .103
    assert round(PO.cdf(4, 7.5), 4) == .1321 and round(PO.cdf(19, 21), 4) == .3843
    assert round(fi(.21) - fi(-1.43), 4) == .5068 and round(15.9 + 1.645 * 1.5, 2) == 18.37
    assert round(200 * (1 - fi(1))) == 32 and round(1 - fi(-1.2) * 2, 4) == .7698
    assert zq(.8212) == .92 and zq(.117) == -1.19 and zq(.9913) == 2.38 and zq(.79670) == .83
    assert round(150 * 3712.5 / 7335) == 76 and math.ceil(1.96 ** 2 * .07 * .93 / .01 ** 2) == 2501
    assert round(2.093 * 2.3 / math.sqrt(20), 3) == 1.076 and round(24 * 9.1 / 8, 1) == 27.3 and round(stats.chi2.ppf(.95, 24), 3) == 36.415
    assert round(28 * 9 / stats.chi2.ppf(.95, 28), 3) == 6.096 and round((17.2 - 13.5) / (15.3 / math.sqrt(45)), 2) == 1.62
    assert round(.01 / math.sqrt(.06 * .94 / 300), 2) == .73
    assert round(H.pmf(3, 40, 10, 8), 4) == .2224 and round(pub_, 4) == .3405 and round(fi(1.67) - fi(-1.67), 4) == .9050 and round(7000 + 1.96 * 600) == 8176


def armar():
    sec = lambda lista: [dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in lista]
    return {
        'est-1er-parcial': dict(titulo='Probabilidad y Estadística · 1º parcial', descripcion='Estadística descriptiva, probabilidad, variables aleatorias y distribuciones: las preguntas del campus y de los parciales, con las cuentas rehechas y el porqué.', secciones=sec(P1)),
        'est-2do-parcial': dict(titulo='Probabilidad y Estadística · 2º parcial', descripcion='Muestreo, estimación, pruebas de hipótesis, control de calidad, regresión y ANOVA: las preguntas de la evaluación teórica del campus y de los parciales, con el porqué.', secciones=sec(P2)),
    }


def documento(q, cual):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Probabilidad y Estadística · ')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de los cuestionarios del campus y de los parciales (las consignas de opción múltiple y de verdadero o falso), agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada problema se recalculó: la normal con z de dos decimales, como en la tabla, y la aproximación de la binomial por la normal con z = (x − n·p)/√(n·p·q), como en el apunte. Los problemas del campus con varios ítems van de a una pregunta por ítem.')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span>', '', doc)
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con el resumen de la cátedra.')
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
        for nombre, cual, sub_ in (('est-1er-parcial', '1º parcial', 'p1'), ('est-2do-parcial', '2º parcial', 'p2')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, sub_, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Probabilidad y Estadística · Banco de preguntas del {cual}', f'Probabilidad y Estadística · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
