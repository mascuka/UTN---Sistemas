#!/usr/bin/env python3
"""Álgebra y Geometría Analítica (AGA): el quiz de cada parcial y del final (opción múltiple, como en el aula virtual) y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/aga-1er-parcial.json   Unidades 1 a 4: vectores, matrices, determinantes y sistemas de ecuaciones lineales.
- quiz/aga-2do-parcial.json   Unidades 5 a 8: espacios vectoriales, transformaciones lineales, valores y vectores propios, producto escalar, vectorial y mixto.
- quiz/aga-3er-parcial.json   Unidades 9 y 10: rectas y planos, cónicas y cuádricas.
- quiz/aga-final.json         Todo junto (el final teórico se toma en opción múltiple con estas preguntas).
- material/algebra-y-geometria-analitica/{p1,p2,p3}/teorico/banco-de-preguntas.pdf

De dónde sale: el banco de preguntas del final (82 capturas del aula virtual, con la respuesta que dio por buena el campus) y los
cuestionarios por unidad del campus de 2023. No se publican las capturas: acá van transcriptas, una vez cada pregunta. Las opciones
van en el orden del campus (muchas dicen «Opciones a y c son correctas»). Cuando la clave del campus está mal, va la correcta y un
«Ojo» que lo cuenta.

Desde la raíz:
  python3 herramientas/quiz/aga_quiz.py           (los cuatro quiz)
  python3 herramientas/quiz/aga_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'algebra-y-geometria-analitica')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import varias, vf  # noqa: E402

F = 'Banco del final · campus'
C = 'Cuestionario del campus · 2023'


def una(en, ops, ex, f, **k):
    """una respuesta, con las opciones en el orden del campus (las «Opciones a y b» se refieren a esas letras)"""
    return aco._q('una', en, ops, ex, f, **k)


def FIG(n, alt, h=220):
    return f'<img src="quiz/img/aga/{n}" alt="{alt}" style="display:block;max-width:100%;max-height:{h}px;background:#fff;border-radius:6px;margin:8px 0">'


def v(x): return f'{x}&#773;'           # x con raya arriba (vector)
def sub(t): return f'<sub>{t}</sub>'
def sup(t): return f'<sup>{t}</sup>'
rMP, rMA = 'r' + sub('MP'), 'r' + sub('MA')


# ───────────────────────── 1º parcial ─────────────────────────
VEC = [  # Unidad 1: vectores
    una('Un vector es:', ['*Un segmento de recta orientado que representa magnitudes vectoriales', 'Un segmento de recta en R² o R³', 'Un segmento de una recta que define su dirección y sentido', 'Ninguna opción es correcta'],
        'Un vector es un segmento orientado: tiene módulo, dirección y sentido, y representa una magnitud vectorial (fuerza, velocidad, desplazamiento).', F),
    una('La expresión cartesiana de un vector en R³ es:', ['x ' + v('i') + ' + y ' + v('j'), '*x ' + v('i') + ' + y ' + v('j') + ' + z ' + v('k'), 'x ' + v('j') + ' + y ' + v('i') + ' + z ' + v('k'), 'x ' + v('i') + ' + y ' + v('k') + ' + z ' + v('j'), 'Ninguna opción es correcta'],
        'Cada componente va con el versor de su eje: x con ' + v('i') + ', y con ' + v('j') + ' y z con ' + v('k') + '. La de dos términos es la de R².', F),
    una('Dado el vector ' + v('a') + ' en R², que forma los ángulos α con el eje x y β con el eje y, llamamos:', ['a' + sub('x') + ' y a' + sub('y') + ' ángulos directores, y la suma de sus cuadrados es 1',
        '*α y β ángulos directores, y la suma de los cuadrados de sus cosenos es 1', 'α y β ángulos directores, y la suma de los cuadrados de sus senos es 1', 'α y β cosenos directores, y su suma es 1'],
        'Los ángulos directores son los que forma el vector con los ejes; sus cosenos son a' + sub('x') + '/|a| y a' + sub('y') + '/|a|, y cos²α + cos²β = (a' + sub('x') + '² + a' + sub('y') + '²)/|a|² = 1.', F),
    una('La condición necesaria y suficiente para que tres vectores sean coplanares es:', ['*Que sean linealmente dependientes', 'Que sean linealmente independientes', 'Que tengan distintas direcciones', 'Ninguna es correcta'],
        'Tres vectores están en un mismo plano si uno es combinación lineal de los otros dos, es decir, si son linealmente dependientes (su producto mixto vale cero).', F),
    una('Varios vectores libres en el plano son linealmente dependientes si:', ['Son distintos de cero todos los coeficientes de la combinación lineal', '*Hay una combinación de ellos, sin que sean cero todos los coeficientes, que da el vector nulo',
        'Hay una combinación de ellos, y son cero todos los coeficientes de la combinación lineal', 'Los vectores son perpendiculares entre sí', 'Los vectores son, necesariamente, paralelos entre sí'],
        'Dependientes: existe una combinación lineal igual a ' + v('0') + ' con algún coeficiente distinto de cero. Si la única es la de todos los coeficientes nulos, son independientes.', F),
]

MAT_ = [  # Unidad 2: matrices
    una('Si A es una matriz de orden n×n y tiene rango n, entonces:', ['A es inversible', 'det(A) ≠ 0', 'Los vectores renglón y columna de A son linealmente independientes', '*Todas las opciones son correctas', 'Ninguna opción es correcta'],
        'Rango máximo en una matriz cuadrada equivale a que sea inversible, a que su determinante no sea cero y a que sus filas (y sus columnas) sean linealmente independientes.', F),
    una('Una matriz reducida por filas es aquella que satisface las siguientes condiciones:', ['Tiene forma escalonada', 'Los elementos conductores son nulos', 'En las columnas de los elementos conductores, los restantes elementos son ceros',
        'Las filas nulas (si existen) están debajo de las no nulas', 'Todas las opciones son correctas', '*Opciones a, c y d son correctas'],
        'Reducida por filas: escalonada, con un 1 como elemento conductor (no un cero) de cada fila no nula, ceros en el resto de la columna de cada conductor, y las filas nulas abajo.', F),
    una('Sean la matriz A y A' + sup('t') + ' su transpuesta; entonces se verifica:', ['(A + B)' + sup('t') + ' = A' + sup('t') + ' + B' + sup('t'), '(A·B)' + sup('t') + ' = B' + sup('t') + '·A' + sup('t'), '(A + B)' + sup('t') + ' = B' + sup('t') + ' + A' + sup('t'),
        '(A·B)' + sup('t') + ' = A' + sup('t') + '·B' + sup('t'), '*Opciones a y b son correctas', 'Opciones c y d son correctas'],
        'La transpuesta de una suma es la suma de las transpuestas, y la de un producto es el producto de las transpuestas en orden inverso. La c también es cierta (la suma conmuta), pero la d no.', F),
    una('Una matriz cuadrada A es invertible si es posible encontrar una matriz cuadrada B del mismo orden que A tal que:', ['*A·B = B·A = I', 'A·B = B·A = A' + sup('t'), 'A·B = B·A = A' + sup('−1'), 'Ninguna opción es correcta', 'Todas las opciones son correctas'],
        'B es la inversa de A si al multiplicarlas, en cualquier orden, da la identidad.', F),
    una('Dadas las matrices A' + sup('n×m') + ', B' + sup('m×p') + ' y C' + sup('p×q') + ', se pueden multiplicar con la condición de que:', ['A·B·C = (A·B)·C = A·(B·C)',
        'El número de columnas de la matriz que premultiplica sea igual al número de filas de la matriz que posmultiplica', 'El número de filas de la matriz que premultiplica sea igual al número de columnas de la matriz que posmultiplica',
        '*Opciones a y b son correctas', 'Opciones a y c son correctas'],
        'Para multiplicar, las columnas de la de la izquierda tienen que coincidir con las filas de la de la derecha (n×m por m×p), y el producto es asociativo.', F),
]

DET = [  # Unidad 3: determinantes
    una('La 3.ª propiedad de los determinantes dice: «Si se multiplican todos los elementos de una línea de una matriz por un mismo número λ, el determinante queda multiplicado por λ». Como consecuencia, «el determinante de una matriz es nulo si los elementos de una línea son proporcionales a los de otra paralela a ella». Entonces:',
        ['Las filas o columnas de esa matriz son vectores linealmente independientes', '*Hay filas o columnas que son vectores linealmente dependientes y λ es el coeficiente de proporcionalidad entre ellos',
         'No podemos relacionar la dependencia o independencia lineal de vectores con el valor de un determinante', 'La matriz es regular o no singular', 'Ninguna opción es correcta'],
        'Dos líneas proporcionales son vectores linealmente dependientes (una es λ veces la otra), y por eso el determinante es cero y la matriz es singular.', F),
    una('Si se permutan dos filas (o dos columnas) de una matriz, los determinantes correspondientes son:', ['Iguales', '*Opuestos', 'Mayores a 1', 'Menores a 1', 'Nulos'],
        'Intercambiar dos líneas cambia el signo del determinante.', F),
    una('La suma de los productos de los elementos de una fila (o columna) de una matriz cuadrada por los adjuntos de los elementos correspondientes de una fila (o columna) paralela a ella es:', ['*Cero', 'Uno', 'Mayor que 1', 'Menor que 1', 'Un número entre 0 y 1'],
        'Es como desarrollar el determinante de una matriz con dos filas iguales, que vale cero. (Con los adjuntos de la misma fila da el determinante.)', F),
    una('Si una línea de una matriz es un vector nulo, entonces su determinante es:', ['*Cero', '1', '−1', 'Menor que −1', 'Mayor que 1'], 'Al desarrollar por esa línea, todos los términos tienen un factor cero.', F),
    una('Si una matriz es triangular, el determinante asociado es igual a:', ['La suma de los elementos de la diagonal principal', '*El producto de los elementos de la diagonal principal', 'El producto de los elementos de la diagonal secundaria', 'El menor complementario', 'Ninguna es correcta'],
        'Desarrollando por la primera columna una y otra vez queda solo el producto de la diagonal principal: por eso se triangula para calcular determinantes.', F),
]

SEL = [  # Unidad 4: sistemas de ecuaciones lineales
    una('Dado un sistema de ecuaciones lineales no homogéneo rectangular vertical (m > n), entonces:', ['Si ' + rMP + ' = ' + rMA + ', el sistema solo admite la solución trivial', 'Si ' + rMP + ' = ' + rMA + ' &lt; n, el sistema es compatible indeterminado y tiene infinitas soluciones',
        'Si las m ecuaciones son linealmente independientes, el sistema no tiene solución', 'Opciones a y c son correctas', '*Opciones b y c son correctas'],
        'Con rangos iguales y menores que n hay infinitas soluciones (Rouché-Frobenius). Si hay más ecuaciones independientes que incógnitas, la ampliada tiene rango n + 1 y la principal a lo sumo n: es incompatible. La solución trivial es cosa de los homogéneos.', F),
    una('Dado un sistema rectangular horizontal (m &lt; n) no homogéneo, se verifica:', ['El rango de la matriz principal es igual al número de ecuaciones: ' + rMP + ' = m', 'El rango de la matriz principal y el de la ampliada son menores que n',
        'El sistema tiene infinitas soluciones', 'Opciones a y b son correctas', '*Opciones a, b y c son correctas'],
        'La cátedra piensa en el caso general, con las m ecuaciones independientes: el rango es m &lt; n y quedan n − m incógnitas libres, así que hay infinitas soluciones. (Si alguna ecuación dependiera de las otras, el rango sería menor y podría ser incompatible.)', F),
    una('Dado un sistema de ecuaciones rectangular horizontal (m &lt; n), entonces:', ['El rango de la matriz principal no puede ser mayor que el número de ecuaciones: ' + rMP + ' ≤ m', 'Si ' + rMP + ' y ' + rMA + ' son iguales y menores que n, el sistema admite una única solución (SCD)',
        'Si ' + rMP + ' y ' + rMA + ' son iguales y menores que n, el sistema admite infinitas soluciones', 'El sistema es compatible indeterminado y, para encontrar las infinitas soluciones, se busca el sistema equivalente cuadrado con m ecuaciones y m incógnitas', '*Opciones a, c y d son correctas'],
        'El rango no supera la cantidad de filas (m). Con rangos iguales y menores que n el sistema es compatible indeterminado: se pasan n − m incógnitas al segundo miembro como parámetros y queda un sistema cuadrado.', F),
    una('Dado un sistema de ecuaciones lineales homogéneo, podemos afirmar que:', ['Tiene sus términos independientes distintos de cero', 'Tiene algunas de sus incógnitas iguales a cero', 'Siempre admite la solución trivial', 'Sus términos independientes son iguales a cero', '*Opciones c y d son correctas', 'Ninguna opción es correcta'],
        'Homogéneo: todos los términos independientes son cero, y por eso x = 0 siempre es solución (la trivial). Nunca es incompatible.', F),
    una('En un sistema de ecuaciones cuadrado (n×n) con ' + rMP + ' = ' + rMA + ' &lt; n, se cumple que:', ['El sistema es compatible y tiene solución', 'El sistema es compatible determinado', 'El sistema es compatible indeterminado', 'El sistema es incompatible', '*Opciones a y c son correctas'],
        'Rangos iguales: compatible. Menores que n: indeterminado (infinitas soluciones).', F,
        mal='En el campus la última opción decía «Opciones a y b son correctas» y figuraba como correcta; pero con rango menor que n el sistema es compatible indeterminado, no determinado.'),
]


# ───────────────────────── 2º parcial ─────────────────────────
EV = [  # Unidad 5: espacios vectoriales
    una('Un subconjunto no vacío W de un espacio vectorial V es un subespacio de V si:', ['W es un espacio vectorial bajo las operaciones de adición y multiplicación por un escalar definidas sobre V',
        'Como W es parte de un conjunto mayor V que ya es un espacio vectorial, no es necesario verificar ciertos axiomas para W, porque se heredan de V', 'Para verificar que W es un subespacio de un espacio vectorial V, solo es necesario verificar los axiomas 1, 4, 5 y 6',
        'a y b son correctas', '*a, b y c son correctas'],
        'W es subespacio si es espacio vectorial con las mismas operaciones; como hereda casi todos los axiomas de V, alcanza con verificar que no esté vacío y que sea cerrado para la suma y el producto por un escalar (los que numera la cátedra).', F),
    una('Se dice que los vectores v₁, v₂, …, vₙ pertenecientes a un espacio vectorial V generan a V si:', ['Son n vectores linealmente dependientes y combinados linealmente generan un vector de V',
        'Todo otro vector de V se puede expresar como combinación lineal de ellos', 'Para todo vector v ∈ V existen escalares a₁, a₂, …, aₙ tales que v = a₁v₁ + a₂v₂ + … + aₙvₙ', '*b y c son correctas', 'a, b y c son correctas'],
        'Generar V es que cualquier vector de V sea combinación lineal de ellos; b y c dicen lo mismo con palabras y con la fórmula. Que sean dependientes no tiene que ver con generar.', F),
    una('Si el conjunto S genera a Rⁿ y es una base para Rⁿ, la base que se conoce como base canónica o estándar para Rⁿ es:', ['S formado por e₁, e₂, …, eₙ, siendo e₁ = (1, 0, …, 0), e₂ = (0, 1, …, 0), …, eₙ = (0, 0, …, 1), y v = v₁e₁ + v₂e₂ + … + vₙeₙ',
        'Los vectores de S son las líneas (filas o columnas) de la matriz identidad de orden n, que tiene determinante 1, es decir que los vectores e₁, …, eₙ son linealmente independientes',
        'S es linealmente independiente en Rⁿ, dado que cualquier vector v = (v₁, …, vₙ) se puede expresar como combinación lineal v = v₁e₁ + … + vₙeₙ', 'Ninguna es correcta', '*Todas son correctas'],
        'La base canónica son las filas de la identidad: son independientes (det I = 1) y cualquier vector se escribe con sus propias componentes como coeficientes.', F),
    una('Dadas dos bases (S₁ y S₂) cualesquiera para un espacio vectorial V de dimensión finita, entonces:', ['Las dos bases tienen el mismo número de vectores', 'La cantidad de vectores en esas bases define la dimensión de V', 'Si S₁ tiene n − 1 vectores, la dimensión de V es n − 1', '*a y b son correctas', 'Ninguna es correcta'],
        'Todas las bases de un espacio de dimensión finita tienen la misma cantidad de vectores, y esa cantidad es la dimensión. (La c también vale si S₁ es una base, pero el campus da por buena «a y b».)', F),
    una('Si se cambia la base de un espacio vectorial V, de una base B hacia otra base B′, la matriz de coordenadas inicial [v]' + sub('B') + ' de un vector v se relaciona con la nueva [v]' + sub("B′") + ' por medio de [v]' + sub("B′") + ' = P [v]' + sub('B') + '. Entonces P es:',
        ['La matriz de transición de B′ hacia B', 'La matriz de transición de B hacia B′', 'Las columnas de P son las coordenadas de los vectores de la base inicial con relación a la nueva base', 'Las columnas de P son las coordenadas de los vectores de la base nueva con relación a la base inicial', '*b y c son correctas', 'a y d son correctas'],
        'P lleva coordenadas de B a B′ (matriz de transición de B hacia B′), y sus columnas son los vectores de B escritos en la base B′.', F),
]

TL = [  # Unidad 6: transformaciones lineales
    una('Si T: Rⁿ → Rᵐ es cualquier transformación lineal, entonces:', ['*Es posible encontrar una matriz A de orden m×n tal que T sea la multiplicación por A', 'Es posible encontrar una matriz A de orden m×m tal que T sea la multiplicación por A',
        'Es posible encontrar una matriz A de orden n×n tal que T sea la multiplicación por A', 'Es posible encontrar una matriz A de orden n×m tal que T sea la multiplicación por A'],
        'Toda TL de Rⁿ en Rᵐ es matricial: T(x) = A·x con A de m×n (sus columnas son las imágenes de la base canónica).', F),
    una('Sea T: R² → R² una transformación lineal; entonces:', ['T aplica vectores en vectores o puntos en puntos', 'La matriz estándar de la TL es de 2×2', 'T(x) = A·x para todo x que pertenece a R²', 'b y c son correctas', '*a, b y c son correctas'],
        'Un operador en el plano lleva vectores (o puntos) del plano al plano, y su matriz estándar es de 2×2.', F),
    una('El gráfico muestra una T: R² → R² (el triángulo ABC se transforma en A′B′C′). Se trata de:' + FIG('tl-reflexion.svg', 'Triángulo y su imagen espejada respecto del eje vertical'),
        ['Una proyección respecto del eje y', '*Una reflexión respecto del eje y', 'Una rotación de 90°', 'Un deslizamiento en x', 'Ninguna es correcta'],
        'Cada punto pasa al otro lado del eje vertical, a la misma distancia: (x; y) → (−x; y). Es la reflexión respecto del eje y.', F),
    una('Las matrices A y B son semejantes si:', ['A y B son matrices cuadradas', 'Existe una matriz inversible P tal que B = P' + sup('−1') + '·A·P', 'Representan el mismo operador lineal (T: V → V) con respecto a bases diferentes', '*a, b y c son correctas', 'b y c son correctas'],
        'Semejantes: B = P⁻¹AP con P inversible (P es el cambio de base); son las matrices de un mismo operador en dos bases. Tienen que ser cuadradas para que eso tenga sentido.', F),
    una('Sea una función T: Rⁿ → Rᵐ definida por T(x) = A·x; entonces:', ['x es una matriz de orden n×1', 'A es una matriz de orden m×n', 'El producto A·x es una matriz de m×1', 'T aplica de Rⁿ hacia Rᵐ y T es lineal', 'Solo b y d son correctas', '*Todas son correctas'],
        'x es un vector columna de n×1; A de m×n; el producto da un vector columna de m×1, que está en Rᵐ. Y la multiplicación por una matriz siempre es lineal.', F),
]

VAP = [  # Unidad 7: valores y vectores propios
    una('Del análisis del gráfico (A transforma x en A·x = λx), se desprende que:' + FIG('vap-lambda-x.svg', 'El vector x y su imagen λx sobre la misma recta'),
        ['A es la matriz de la TL, de orden n×n con elementos reales', 'El número λ (real o complejo) recibe el nombre de valor característico de la matriz A, y x el de vector característico',
         'x y λx son vectores paralelos', 'x y λx son vectores perpendiculares', '*a, b y c son correctas', 'a, b y d son correctas'],
        'Un vector propio no cambia de dirección al aplicarle A: A·x = λx es un múltiplo de x, o sea paralelo. A tiene que ser cuadrada para que x y Ax estén en el mismo espacio.', F),
    una('Sea F(v) = λv y la matriz de la TL, A' + sup('n×n') + ', igual a la matriz identidad I; entonces:', ['A·v = v para todo v que pertenece a V', 'λ = 1 y todo vector v ≠ 0 es un vector característico de la matriz identidad',
        'La matriz A tiene n valores característicos', '*Opciones a, b y c son correctas', 'Ninguna opción es correcta'],
        'I·v = v = 1·v: el único valor propio es 1 (raíz n veces del polinomio (1 − λ)ⁿ) y cualquier vector no nulo es vector propio.', F),
    una('Sea A una matriz de orden n×n y λ un valor característico de A; entonces:', ['Los valores característicos de A dependen del valor de los vectores característicos de V',
        '(A − λI)·v = 0 es el sistema de ecuaciones lineales homogéneo que nos permite encontrar los n valores característicos', '*det(A − λI) = 0 es la ecuación con soluciones no triviales que nos permite encontrar los n valores característicos',
        'Opciones a y c son correctas', 'Opciones b y c son correctas'],
        'La ecuación característica det(A − λI) = 0 da los valores propios; después, con cada λ, el sistema homogéneo (A − λI)v = 0 da los vectores propios.', F),
    una('Se dice que una matriz cuadrada A es diagonalizable si:', ['Existe la matriz P que es la inversa de A', 'Existe la matriz P invertible, con n autovectores linealmente dependientes', 'A tiene n autovalores reales',
        '*Existe la matriz P invertible y A tiene n autovectores linealmente independientes', 'Existe la matriz P invertible tal que P' + sup('−1') + '·A = P'],
        'A es diagonalizable si tiene n vectores propios independientes: con ellos como columnas se arma P y P⁻¹AP es diagonal, con los valores propios.', F),
    una('Si v₁, v₂, …, vₙ son vectores propios de la matriz A correspondientes a valores propios distintos λ₁, λ₂, …, λₙ, entonces:', ['v₁, v₂, …, vₙ son vectores linealmente dependientes', 'v₁, v₂, …, vₙ son vectores linealmente independientes',
        'A tiene n autovalores distintos y es diagonalizable', '*Opciones b y c son correctas', 'Opciones a y c son correctas'],
        'Vectores propios de valores propios distintos son independientes; con n de ellos, A es diagonalizable.', F),
]

# ───────────────────────── 3º parcial ─────────────────────────
RECTA = [  # Unidad 9: la recta
    una('En la forma normal de la ecuación de la recta en el plano, x cos ω + y sen ω − p = 0:', ['*x e y son las coordenadas de un punto cualquiera de la recta, y p es la menor distancia de la recta al origen del sistema coordenado',
        'x e y son las componentes de la normal a la recta que pasa por el origen, y p es la menor distancia de la recta al origen', 'Ninguna es correcta'],
        '(cos ω; sen ω) es el versor normal a la recta, ω el ángulo que forma con el eje x, y p ≥ 0 la distancia del origen a la recta. x e y son las de cualquier punto de la recta.', F),
    una('Dadas dos rectas perpendiculares, se cumple:', ['*El coeficiente angular de una de ellas es la inversa del coeficiente angular de la otra, con signo contrario', 'El coeficiente angular de una de ellas es igual al de la otra, con signo contrario',
        'La suma de los productos de las componentes homólogas de los vectores dirección de las rectas es distinta de cero', 'Ninguna es correcta'],
        'Perpendiculares: m₂ = −1/m₁ (o m₁·m₂ = −1). Con vectores dirección, su producto escalar (la suma de los productos de componentes) es cero.', F),
    una('La dirección de una recta (en R² o R³) que contiene dos puntos dados está determinada por:', ['*El vector determinado por los dos puntos dados', 'El vector determinado por el origen del sistema coordenado y uno de los puntos dados',
        'El vector determinado por el origen del sistema coordenado y un punto cualquiera de la recta', 'Un vector cualquiera del plano o del espacio'],
        'El vector P₁P₂ = P₂ − P₁ va de un punto al otro: está sobre la recta y da su dirección.', F),
    una('La recta de ecuación Ax + By + C = 0 (con A, B y C distintos de cero) representa:', ['Una recta que pasa por el origen del sistema coordenado y es paralela al eje x', 'Una recta que pasa por el origen del sistema coordenado y es paralela al eje y',
        '*Una recta que no pasa por el origen ni es paralela a ningún eje coordenado', 'Ninguna es correcta'],
        'C ≠ 0: (0; 0) no la cumple. A ≠ 0 y B ≠ 0: no es horizontal (A = 0) ni vertical (B = 0).', F),
    una('En la ecuación explícita de una recta, y = mx + b, resulta:', ['m es el coeficiente angular y depende de la relación de los números directores', 'b es la ordenada al origen', 'La recta pasa por el origen del sistema coordenado y es ascendente',
        '*a y b son correctas', 'a, b y c son correctas'],
        'm es la pendiente (el cociente de los números directores, b₂/b₁) y b el valor de y en x = 0. La recta pasa por el origen solo si b = 0, y sube solo si m > 0.', F),
]
RELAC = ['Rectas paralelas', 'Rectas coincidentes', 'Familia de rectas', 'Rectas alabeadas', 'Rectas concurrentes']
def relac(def_, ok, ex):
    return una('¿Cómo se llaman las rectas que «' + def_ + '»?', [('*' if r == ok else '') + r for r in RELAC], ex, F)
RECTA += [
    una('¿Cómo se calcula el ángulo entre dos rectas dadas sus ecuaciones paramétricas vectoriales?', ['Ninguna opción es correcta', '*Usando la fórmula del producto escalar', 'Usando la fórmula de Pitágoras', 'No se puede calcular: se necesitan las ecuaciones explícitas'],
        'El ángulo entre las rectas es el de sus vectores dirección: cos θ = |a·b| / (|a|·|b|).', F),
    una('Para encontrar la ecuación paramétrica vectorial de la recta que pasa por P₁(x₁; y₁) con vector dirección ' + v('a') + ' = (aₓ; a_y), se razona:',
        ['*' + v('OP') + ' = ' + v('OP₁') + ' + ' + v('P₁P') + ', y como ' + v('P₁P') + ' = λ' + v('a') + ': (x; y) = (x₁; y₁) + λ(aₓ; a_y)', v('OP') + ' = ' + v('OP₁') + ' − ' + v('P₁P') + ', y como ' + v('P₁P') + ' = λ' + v('a') + ': (x; y) = (x₁; y₁) − λ(aₓ; a_y)',
         v('OP') + ' = λ' + v('OP₁') + ' + ' + v('a') + ': (x; y) = λ(x₁; y₁) + (aₓ; a_y)', v('OP') + ' = ' + v('OP₁') + ' · ' + v('a')],
        'Para llegar a un punto P cualquiera de la recta se va del origen a P₁ y de ahí se avanza sobre la recta: ese tramo P₁P es paralelo a ' + v('a') + ', o sea λ' + v('a') + '.', F),
    relac('tienen el mismo vector dirección y ningún punto en común', 'Rectas paralelas', 'Misma dirección y sin puntos comunes: paralelas.'),
    relac('tienen el mismo vector dirección e infinitos puntos en común', 'Rectas coincidentes', 'Misma dirección y un punto en común: son la misma recta.'),
    relac('cumplen con una sola condición geométrica', 'Familia de rectas', 'Si se fija una sola condición (pasar por un punto, tener una pendiente) quedan infinitas rectas: un haz o familia.'),
    relac('tienen distinto vector dirección y ningún punto en común', 'Rectas alabeadas', 'No son paralelas y no se cortan: se cruzan en el espacio (solo pasa en R³).'),
    relac('tienen distinto vector dirección y un punto en común', 'Rectas concurrentes', 'Se cortan en un punto.'),
    una('Si las ecuaciones (x; y) = (x₁; y₁) + λ(aₓ; a_y), y = mx + b, Ax + By + C = 0 y x cos ω + y sen ω − p = 0 representan a una misma recta en R², entonces puedo decir que:',
        ['m = a_y / aₓ', '*Todas las opciones son correctas', 'p representa la distancia desde el origen de coordenadas a la recta', 'El vector (A; B) es perpendicular al vector (aₓ; a_y)'],
        'La pendiente es el cociente de los números directores; p es la distancia al origen en la forma normal; y (A; B) es el vector normal, perpendicular al de dirección.', F),
    una('¿Qué ecuaciones nos sirven para representar rectas en R³?', ['Paramétrica vectorial, cartesiana paramétrica, simétrica, implícita y segmentaria', 'Todas las respuestas son correctas',
        'Paramétrica vectorial, cartesiana paramétrica, simétrica, implícita, normal y segmentaria', '*Paramétrica vectorial, cartesiana paramétrica y simétrica', 'Las mismas ecuaciones que se utilizan para rectas en R², agregando la componente en z'],
        'En R³ una sola ecuación implícita (Ax + By + Cz + D = 0) es un plano, no una recta; la recta queda con la vectorial, las paramétricas o las simétricas (o como intersección de dos planos).', F),
]

PLANO = [  # Unidad 9: el plano
    una('Dados los planos π₁: A₁x + B₁y + C₁z + D₁ = 0 y π₂: A₂x + B₂y + C₂z + D₂ = 0, la expresión A₁/A₂ = B₁/B₂ = C₁/C₂ define:', ['Una familia o haz de planos', '*Planos paralelos', 'Planos perpendiculares', 'La recta de intersección de los dos planos'],
        'Coeficientes proporcionales: los vectores normales son paralelos, así que los planos también. (Si además D₁/D₂ es la misma razón, son el mismo plano.)', F),
    una('Dada la ecuación del plano Ax + By + Cz + D = 0, si B = 0 y C = 0, entonces:', ['Corresponde al plano coordenado XY', 'Corresponde al plano coordenado XZ', '*Corresponde a un plano paralelo al plano YZ', 'Ninguna es correcta'],
        'Queda Ax + D = 0, o sea x = −D/A: un plano con x constante, paralelo al plano YZ (si D = 0 es el plano YZ mismo).', F),
    una('Para conocer la ecuación vectorial de un plano en R³ se necesita:', ['Conocer un vector cualquiera del espacio y la normal al plano', 'Conocer dos vectores normales al plano', '*Un vector del plano y un vector normal al plano', 'Conocer dos vectores y un punto del plano', 'Conocer tres puntos del plano y uno genérico'],
        'Con un punto P₀ del plano (su vector posición) y el vector normal n se escribe n · (P − P₀) = 0.', F),
    una('Dada la ecuación general o implícita del plano Ax + By + Cz = 0, entonces:', ['A, B y C son las componentes del vector normal al plano', 'A, B y C son los números directores de la normal al plano y fijan su dirección', 'A, B y C son los cosenos directores de la normal al plano', '*a y b son correctas', 'Ninguna es correcta'],
        '(A; B; C) es un vector normal: sus componentes son números directores de la normal. Serían cosenos directores solo si el vector fuera unitario.', F),
]

CONICAS = [  # Unidad 10: cónicas y cuádricas
    una('La ecuación general que corresponde a la circunferencia del gráfico (centro C(h; k), radio r) es:' + FIG('circunferencia.svg', 'Circunferencia de centro C y un punto P sobre ella'),
        ['x² + y² = r²', '(x − h)² + (y − k)² = r²', 'x² + y² + Dx + Ey + F = 0', 'Todas son correctas', '*b y c son correctas'],
        'Con centro fuera del origen es (x − h)² + (y − k)² = r² (ordinaria), y desarrollando los cuadrados queda x² + y² + Dx + Ey + F = 0 (general). x² + y² = r² es solo la de centro en el origen.', F),
]
CONICAS += [
    una('La condición geométrica que debe cumplir un punto P(x; y) para pertenecer a una circunferencia de centro C(h; k) y radio r es:' + FIG('circunferencia.svg', 'Circunferencia de centro C y un punto P sobre ella'),
        ['*|CP| = r', 'x² + y² = 1', '(x − h)² + (y − k)² = r²', 'Todas las opciones son correctas'],
        'La circunferencia es el lugar de los puntos a distancia r del centro: |CP| = r. La ecuación (x − h)² + (y − k)² = r² sale de escribir esa distancia, pero la condición geométrica es la distancia.', F),
    una('Cuando la superficie cónica es intersectada por un plano, su posición respecto del eje de la superficie define:', ['Una circunferencia si es paralelo al eje y una elipse si es oblicuo',
        '*Una elipse si es oblicuo al eje y una circunferencia si es perpendicular', 'Una hipérbola si es paralelo al eje y una parábola si es perpendicular', 'Una elipse si es oblicuo al eje y una parábola si es paralelo'],
        'Plano perpendicular al eje: circunferencia; oblicuo (cortando todas las generatrices): elipse; paralelo a una generatriz: parábola; paralelo al eje: hipérbola.', F),
    una('Si el punto P pertenece a la elipse de la figura (focos F(c; 0) y F′(−c; 0), vértices A(a; 0) y B(0; b)), entonces se cumple:' + FIG('elipse.svg', 'Elipse horizontal con sus focos y un punto P'),
        ['*|PF| + |PF′| = 2a, donde 2a es el eje mayor y 2b el eje menor', '|PF| + |PF′| > 2a, donde 2a es el eje menor y eje focal', '|PF| + |PF′| &lt; 2a, donde 2a es el eje mayor y 2b el eje focal', '|PF| + |PF′| = 2a, donde 2a es el eje mayor y 2b el eje focal'],
        'La elipse es el lugar de los puntos cuya suma de distancias a los focos es constante e igual al eje mayor 2a. El eje menor es 2b; el eje focal (la distancia entre focos) es 2c.', F),
    una('Una parábola es el lugar geométrico de un punto que se mueve en un plano de tal manera que su distancia a una recta fija, situada en el plano, es siempre igual a su distancia a un punto fijo del plano que no pertenece a la recta. Entonces:',
        ['La recta fija es perpendicular al eje y se llama lado recto', '*El punto fijo se llama foco y la recta fija, directriz de la parábola', 'La recta es la cuerda que pasa por el foco y se denomina cuerda focal', 'La recta se llama radio focal o radio vector'],
        'Punto fijo: foco. Recta fija: directriz. El lado recto es la cuerda que pasa por el foco perpendicular al eje, y el radio vector une el foco con un punto de la parábola.', F),
]

PLANO += [
    una('Se dibuja un plano coordenado perpendicular al plano xz (el plano xy o el yz). Entonces:', ['El plano coordenado lleva por ecuación general Ax + By + Cz + D = 0 con todos sus términos distintos de cero', 'El plano coordenado es paralelo al plano yz',
        '*El plano contiene vectores cuya dirección puede estar representada por vectores del tipo (0; 1; 0)'],
        'Los dos planos coordenados perpendiculares al xz (el xy y el yz) contienen al eje y, así que contienen la dirección (0; 1; 0). Un plano coordenado pasa por el origen: D = 0.', F),
    una('El esquema muestra un plano π₁ que corta al eje x y al eje y y se extiende paralelo al eje z. Indique la opción correcta:' + FIG('plano-paralelo-al-eje-z.png', 'Plano que corta a los ejes x e y, paralelo al eje z'), ['El plano π₁ es paralelo al plano zy', 'El plano π₁ es paralelo al eje x', 'El plano π₁ tendrá una ecuación del tipo Ax + By + Cz + D = 0 donde A = B = 0',
        '*El plano π₁ tendrá una ecuación del tipo Ax + By + Cz + D = 0 donde C = 0', 'El plano π₁ es paralelo al plano xy'],
        'Un plano paralelo al eje z no depende de z: su normal (A; B; C) es perpendicular a (0; 0; 1), así que C = 0 y queda Ax + By + D = 0.', F),
    una('Un plano corta a los ejes coordenados en M(3; 0; 0), R(0; 4; 0) y S(0; 0; 5). Indique la opción correcta:', ['*Es posible expresar una ecuación segmentaria del tipo x/3 + y/4 + z/5 = 1', 'La ecuación general del plano será Ax + By + Cz + D = 0 en donde A = B = 0',
        'Es posible expresar una ecuación simétrica del tipo x/3 + y/4 + z/5 = 1'],
        'Con las tres intersecciones con los ejes (a; b; c) se escribe la segmentaria x/a + y/b + z/c = 1. La simétrica es de la recta, no del plano.', F),
    una('En la ecuación paramétrica vectorial del plano es posible leer:', ['Un vector perpendicular al plano de interés', 'Tres puntos coordenados', 'Un punto y un vector normal al plano', '*Un punto y dos vectores dirección del plano'],
        '(x; y; z) = P₀ + λ·u + μ·w: un punto P₀ y dos vectores no paralelos del plano.', F),
    una('El esquema muestra un plano horizontal (paralelo al plano xy) que corta al eje z. Indique la opción correcta:' + FIG('plano-horizontal.png', 'Plano horizontal que corta al eje z'), ['Se trata de un plano coordenado paralelo al eje z', 'Se trata de un plano cuya ecuación general es Ax + By + Cz + D = 0 en donde todos los términos son distintos de cero',
        '*Se trata de un plano que lleva como ecuación general Cz + D = 0', 'Se trata de un plano paralelo al plano yz'],
        'Paralelo al plano xy: z constante. A = B = 0 y queda Cz + D = 0 (z = −D/C).', F),
]

VECOP = [  # Unidad 8: producto escalar, vectorial y mixto
    vf('El producto vectorial de un vector no nulo por un vector nulo da por resultado el mismo vector no nulo.', False, 'Da el vector nulo: |a × 0| = |a|·0·sen θ = 0.', F),
    vf('El producto escalar es conmutativo.', True, 'a · b = b · a: es la suma de los productos de las componentes, que no depende del orden.', F),
    vf('El producto vectorial es conmutativo.', False, 'Es anticonmutativo: a × b = −(b × a). Mismo módulo y dirección, sentido opuesto.', F),
    vf('Si el producto mixto de tres vectores da cero, puede ser porque dos de ellos o los tres son paralelos.', True,
       'El producto mixto es el volumen del paralelepípedo: es cero si los tres son coplanares, y eso pasa en particular si dos (o los tres) son paralelos.', F),
]

VECOP += [
    una('En la definición de producto escalar, si el producto escalar de dos vectores (no nulos) es cero significa que:', ['*Son perpendiculares', 'Su ángulo es cero', 'Por casualidad, al sumar los productos de las componentes homólogas dio cero', 'Uno de los vectores es nulo', 'Son paralelos'],
        'a · b = |a|·|b|·cos θ: si los dos tienen módulo distinto de cero, el producto se anula solo con cos θ = 0, o sea θ = 90°.', F),
    una('El módulo del producto vectorial de dos vectores es:', ['Un número que representa un volumen', 'La altura que forman los dos vectores', '*El módulo de un vector perpendicular al plano que ellos forman', 'La multiplicación del módulo de cada uno de los vectores por el coseno del ángulo que forman', 'La suma de la multiplicación de sus componentes homólogas'],
        'a × b es un vector perpendicular a los dos, de módulo |a|·|b|·sen θ (el área del paralelogramo). El coseno y la suma de productos son del producto escalar; el volumen, del mixto.', F),
    una('Teniendo en cuenta que los vectores del gráfico son vectores libres, marque la opción correcta:' + FIG('vectores-libres.svg', 'Vectores a, v, u, w y b en una cuadrícula', 260),
        ['b · (a × v) = 0', '|a| = 4', '|v| = 13', 'La proyección de b en el eje y es (0; 6)', '*a) y d) son correctas', 'a) y b) son correctas', 'c) y d) son correctas', 'Ninguna es correcta'],
        'a = (3; 0) y v = (−4; 0) son paralelos, así que a × v = 0 y el producto mixto da cero. |a| = 3 y |v| = 4. b = (−3; 6): su proyección sobre el eje y es (0; 6).', F),
]

MAT_ += [
    una('Sea C una matriz inversible. Encontrar el cuadrado de la matriz C, es decir C², teniendo en cuenta que la inversa de 5C es (5C)' + sup('−1') + ' = [[1, −1], [−1, 2]].',
        ['*C² = [[1/5, 3/25], [3/25, 2/25]]', 'C² = [[2/5, 1/5], [1/5, 1/5]]', 'C² = [[4/25, 1/25], [1/25, 1/25]]', 'C² = [[10, 5], [5, 5]]'],
        '5C es la inversa de [[1, −1], [−1, 2]] (determinante 1): 5C = [[2, 1], [1, 1]], así que C = (1/5)[[2, 1], [1, 1]] y C² = (1/25)[[5, 3], [3, 2]].', F),
]

TL += [
    varias('Sea una transformación lineal F la multiplicación por la matriz A = [[1, −1, 3], [5, 6, −4], [7, 4, 2]]. ¿Cuáles de las siguientes afirmaciones son correctas?',
        ['*Rango = 2 y nulidad = 1', 'Una posible base para el núcleo es N(F) = (0; 0)', 'Una posible base para el núcleo es N(F) = (−14; 19; 1)', '*La transformación es de R³ → R³', 'Rango = 1 y nulidad = 2',
         '*Una posible base para la imagen es I(F) = (1; 0; 2); (0; 1; 1)', 'Ninguna de las opciones es correcta', 'La transformación es de R² → R³'],
        'det A = 0 y A tiene rango 2: nulidad 3 − 2 = 1. El núcleo lo genera (−14; 19; 11): (−14; 19; 1) no sirve, porque A·(−14; 19; 1) = (−30; 40; −20). La imagen es el espacio de las columnas; reduciendo las filas de Aᵗ queda la base (1; 0; 2), (0; 1; 1).', F,
        mal='En las capturas del banco también aparecía marcada la de (−14; 19; 1), que no es del núcleo.'),
]

VAP += [
    una('Sea T: R³ → R³ la transformación lineal T(x; y; z) = (5x − 5y + 5z; (k − 2)y + 2z; kz), para cierto k ∈ R. Se sabe que existe un vector no nulo v ∈ R³ tal que T(v) = 3v y que T es un monomorfismo. Consideremos las proposiciones: 1) la matriz asociada a T en las bases canónicas es diagonalizable; 2) el rango de la matriz asociada a T es 2.',
        ['Ambas proposiciones son falsas', '*La primera proposición es verdadera y la segunda es falsa', 'La segunda proposición es verdadera y la primera es falsa', 'Ambas proposiciones son verdaderas'],
        'La matriz es triangular: sus valores propios son 5, k − 2 y k. Que 3 sea valor propio da k = 5 o k = 3, y los dos hacen T inyectiva (det ≠ 0). Con k = 3 los valores propios son distintos; con k = 5 el 5 aparece dos veces pero su subespacio propio tiene dimensión 2: en los dos casos es diagonalizable. Y como es monomorfismo, el rango es 3, no 2.', F),
]

PLANO += [
    una('Hallar la ecuación del plano que corta al eje y en y = −5 y además es paralelo a la recta r₁ definida por P(−1; 5; 7) y Q(7; −3; 8) y a la recta r₂: (x − 8)/5 = (y + 4) = z/2.',
        ['*17x + 11y − 48z + 55 = 0', '17x + 11y + 32z + 55 = 0', '17x + 11y − 48z − 92 = 0', '(x; y; z) = (−1; 5; 7) + α(8; −8; 1)', '(x; y; z) = (7; −3; 8) + α(5; 1; 2) + β(8; −8; 1)'],
        'Las direcciones son PQ = (8; −8; 1) y (5; 1; 2); su producto vectorial da la normal (−17; −11; 48), o sea (17; 11; −48). Con el punto (0; −5; 0): 17·0 + 11·(−5) − 48·0 + D = 0, D = 55.', F,
        mal='En las capturas del banco aparecía marcada la de +32z, que no es perpendicular a las dos direcciones.'),
    una('Los valores de t ∈ R y k ∈ R para que el plano π: 2x + ty + z = k sea paralelo a la recta L: (x; y; z) = (6; 0; 2) + λ(1; 2; 4), que L no esté incluida en π y que la distancia del plano al origen sea √14 son:',
        ['t = −1 y k = 3', 'Ninguna de las otras opciones es correcta', 't = −3 y k = −3', 't = 1 y k = −3', 't = 3 y k = 14', '*t = −3 y k = −14'],
        'Paralelo: la normal (2; t; 1) es perpendicular a (1; 2; 4): 2 + 2t + 4 = 0, t = −3. Distancia al origen |k|/√14 = √14: k = ±14. Con k = 14 el punto (6; 0; 2) está en el plano (12 + 2 = 14) y L quedaría adentro, así que k = −14.', F),
]

CONICAS += [
    una('Observe el gráfico (una parábola con vértice V(−4; 3) y foco F(−1; 3)) y marque la opción correcta:' + FIG('parabola.svg', 'Parábola horizontal con vértice V y foco F'),
        ['Es una parábola de ecuación x² − 12y − 6x − 39 = 0', 'El punto (6; −8) pertenece a la parábola', '*El valor del lado recto es L' + sub('R') + ' = 12', 'La recta directriz tiene como ecuación x − 7 = 0', 'Ninguna opción es correcta'],
        'Abre hacia la derecha con p = |VF| = 3: (y − 3)² = 12(x + 4), o sea y² − 6y − 12x − 39 = 0 (la primera opción tiene x e y cambiadas). El lado recto es 4p = 12. La directriz es x = −7 (x + 7 = 0). (6; −8): (−11)² = 121 y 12·10 = 120, no pertenece.', F),
]

EV += [
    una('Sean B = {(1, 0, 0, b²), (0, b, −2, 0), (1, 1, 1, 4)} y S = {(x₁, x₂, x₃, x₄) ∈ R⁴ / 4x₁ − x₄ = 0}. B es una base de S para:', ['*b = 2', 'b = −1', 'b = 0', 'Ningún valor de b'],
        'Los tres vectores tienen que estar en S (4x₁ = x₄): el primero pide 4 = b², o sea b = ±2; los otros dos ya cumplen. S tiene dimensión 3 y con b = 2 los tres son independientes. (La captura del campus dice b = 2.)', F),
    una('Sean B = {(1, 0, 0, b²), (0, b, −2, 0), (1, 1, 1, 4)} linealmente independiente y [(−1, 1, 0, 5)]' + sub('B') + ' = (−3; 1; 2). Entonces:', ['b = 2', '*b = −1', 'b = 1', 'b = −2'],
        '−3·(1, 0, 0, b²) + 1·(0, b, −2, 0) + 2·(1, 1, 1, 4) = (−1, b + 2, 0, 8 − 3b²). Igualando a (−1, 1, 0, 5): b + 2 = 1, b = −1 (y 8 − 3 = 5 cierra).', F),
    una('Considere [a]' + sub('B') + ' = [α, γ], en donde B = {v₁, v₂}. Seleccione la opción correcta:', ['*a = α·v₁ + γ·v₂', 'a = (α; γ)', 'α = k₁·v₁'],
        'La matriz de coordenadas guarda los coeficientes de a en la base B: a = α·v₁ + γ·v₂. Solo es a = (α; γ) si B es la base canónica.', F),
]

TL += [
    una('Sean f y g dos transformaciones lineales de R² en R². La matriz asociada a g en las bases canónicas es M(g) = [[1, 2], [2, 5]] y (f∘g)(x, y) = (−26x − 68y; −4x − 11y). Si M(f) es la matriz asociada a f en la base canónica, entonces:',
        ['La traza de M(f) es −3 y su determinante es −14', '*La traza de M(f) es 3 y su determinante es 14', 'La traza de M(f) es 2 y su determinante es 14', 'La traza de M(f) es 3 y su determinante es −14'],
        'M(f∘g) = M(f)·M(g), así que M(f) = M(f∘g)·M(g)⁻¹ = [[−26, −68], [−4, −11]]·[[5, −2], [−2, 1]] = [[6, −16], [2, −3]]: traza 6 − 3 = 3 y determinante −18 + 32 = 14. Atajo para el determinante: det M(f∘g) / det M(g) = 14 / 1.', F,
        mal='El campus daba como respuesta «traza −3 y determinante −14», pero la cuenta da 3 y 14.'),
]

CONICAS += [
    una('En la ecuación 9x² + Ay² + Bz² = 72, ¿qué valores de A y B hacen que represente un hiperboloide de una hoja de eje z?', ['*A positivo y B negativo', 'A negativo y B positivo', 'A y B negativos', 'A = 9 y B = 0'],
        'Una hoja: dos cuadrados positivos y uno negativo; el eje es la variable del negativo (z). Con dos negativos sería de dos hojas.', F),
    una('En la ecuación 9x² + Ay² + Bz² = 72, ¿qué valores de A y B hacen que represente un cilindro circular recto con eje paralelo al eje de cotas (z)?', ['A positivo y B negativo', '*A = 9 y B = 0', 'A = 0 y B = 9', 'A = B = 9'],
        'Sin z (B = 0) es un cilindro de eje z; con A = 9 la sección es la circunferencia 9x² + 9y² = 72, o sea x² + y² = 8.', F),
    una('¿A qué cónica pertenece la ecuación Ax² + Cy² + Dx + Ey + F = 0 si A es igual a C?', ['Hipérbola', 'Parábola', 'Elipse', '*Circunferencia'],
        'Con los dos coeficientes cuadráticos iguales (y sin término xy) se puede dividir por A y completar cuadrados: (x − h)² + (y − k)² = r². (Si el segundo miembro da negativo o cero no hay curva o es un punto.)', F),
]

VECOP += [
    vf('Si el producto escalar entre dos vectores es igual a cero, los vectores son perpendiculares.', True, 'a · b = |a||b| cos θ = 0 con vectores no nulos da θ = 90°.', F),
    vf('El módulo de un vector es siempre positivo.', False, 'Es siempre mayor o igual que cero: el vector nulo tiene módulo 0.', F),
    una('Dados un vector a y un escalar ø > 0, el producto a·ø es:', ['*Otro vector de la misma dirección e igual sentido que a, y módulo igual a ø veces el módulo de a', 'Otro vector de dirección contraria, distinto sentido que a y módulo igual a ø veces el módulo de a', 'Ninguna es correcta', 'Todas son correctas'],
        'Multiplicar por un escalar positivo estira (o achica) el vector sin cambiar dirección ni sentido. Si el escalar fuera negativo, se daría vuelta el sentido.', F),
    una('El producto escalar entre vectores goza de las siguientes propiedades:', ['Conmutativa', 'Distributiva respecto de la suma de vectores', 'Si se multiplica uno de los vectores por un número, el producto escalar queda multiplicado por ese número', '*Todas las anteriores son correctas'],
        'a·b = b·a; a·(b + c) = a·b + a·c; (k a)·b = k (a·b). Las tres valen.', F),
]

VEC += [
    una('Dos vectores son iguales si:', ['Tienen el mismo módulo y dirección', 'Ninguna es correcta', 'Sus componentes son proporcionales', 'Su producto escalar da cero', '*Tienen las mismas componentes en cualquier sistema de coordenadas'],
        'Iguales: mismo módulo, dirección y sentido, o sea las mismas componentes. Componentes proporcionales es la condición de paralelismo.', F),
    una('Dos vectores son iguales si se cumplen las siguientes premisas:', ['*Tienen el mismo módulo, dirección y sentido', 'Tienen igual dirección, igual sentido y distinto módulo', 'Tienen igual dirección, igual módulo y distinto sentido', 'Ninguna de las anteriores es correcta'],
        'Hacen falta las tres cosas: con distinto sentido serían opuestos; con distinto módulo, solo paralelos.', F),
    una('La condición necesaria y suficiente para que dos vectores sean paralelos es:', ['Que todas sus componentes sean proporcionales entre sí', '*Que sus componentes homólogas sean proporcionales', 'Que su producto escalar sea distinto de cero', 'Que su producto escalar sea igual a cero'],
        'Paralelos: b = k·a, o sea b₁/a₁ = b₂/a₂ = b₃/a₃ (cada componente con la del mismo eje). Producto escalar cero es perpendicularidad.', F),
]

SEL += [
    una('¿Cuándo un sistema de ecuaciones lineales es homogéneo?', ['*Cuando los términos independientes son todos iguales a cero', 'Cuando los términos independientes son todos distintos de cero', 'Cuando algunos términos independientes son iguales a cero'],
        'Homogéneo: todos los términos independientes son cero (AX = 0). Basta que uno no lo sea para que sea no homogéneo.', F),
]

PLANO += [
    una('Para encontrar el ángulo entre dos planos debemos:', ['Hacer el producto vectorial entre las normales a los planos', '*Hacer el producto escalar entre las normales a los planos', 'Conocer la intersección de ambos planos con los ejes coordenados', 'Ninguna es correcta'],
        'El ángulo entre los planos es el de sus vectores normales: cos θ = |n₁·n₂| / (|n₁|·|n₂|). El producto vectorial de las normales da la dirección de la recta de intersección.', C),
]


# ───────────────────────── Figuras (se dibujan acá; van a quiz/img/aga/) ─────────────────────────
AZ, RO, VE, GR = '#2563eb', '#dc2626', '#16a34a', '#475569'
def _svg(w, h, cuerpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif">'
            f'<defs><marker id="pf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>'
            f'<rect width="{w}" height="{h}" fill="#fff"/>{cuerpo}</svg>')

def _grilla(x0, x1, y0, y1, e, ox, oy):
    """cuadrícula con ejes y números; devuelve (svg, X, Y)"""
    X = lambda x: ox + x * e; Y = lambda y: oy - y * e
    s = ''.join(f'<line x1="{X(x)}" y1="{Y(y0)}" x2="{X(x)}" y2="{Y(y1)}" stroke="#e5e7eb"/>' for x in range(x0, x1 + 1))
    s += ''.join(f'<line x1="{X(x0)}" y1="{Y(y)}" x2="{X(x1)}" y2="{Y(y)}" stroke="#e5e7eb"/>' for y in range(y0, y1 + 1))
    s += f'<line x1="{X(x0)}" y1="{Y(0)}" x2="{X(x1)}" y2="{Y(0)}" stroke="{GR}"/><line x1="{X(0)}" y1="{Y(y0)}" x2="{X(0)}" y2="{Y(y1)}" stroke="{GR}"/>'
    s += ''.join(f'<text x="{X(x)}" y="{Y(0) + 12}" font-size="9" text-anchor="middle" fill="{GR}">{x}</text>' for x in range(x0, x1 + 1) if x)
    s += ''.join(f'<text x="{X(0) - 4}" y="{Y(y) + 3}" font-size="9" text-anchor="end" fill="{GR}">{y}</text>' for y in range(y0, y1 + 1) if y)
    return s, X, Y

def _flecha(X, Y, a, b, col, rot, dx=4, dy=-4):
    return (f'<line x1="{X(a[0])}" y1="{Y(a[1])}" x2="{X(b[0])}" y2="{Y(b[1])}" stroke="{col}" stroke-width="2.2" marker-end="url(#pf)"/>'
            f'<text x="{(X(a[0]) + X(b[0])) / 2 + dx}" y="{(Y(a[1]) + Y(b[1])) / 2 + dy}" font-size="13" font-style="italic" font-weight="700" fill="{col}">{rot}</text>')

def figuras():
    import math
    F_ = {}
    # reflexión respecto del eje y
    s = f'<line x1="150" y1="10" x2="150" y2="190" stroke="{GR}" stroke-width="1.5"/><text x="156" y="22" font-size="12" fill="{GR}">eje y</text>'
    T = [(40, 40), (80, 150), (110, 100)]
    for pts, nom in ((T, ("C", "A", "B")), ([(300 - x, y) for x, y in T], ("C′", "A′", "B′"))):
        s += f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="#99d5d0" stroke="#0f766e" stroke-width="1.5"/>'
        s += ''.join(f'<text x="{x + (-14 if x < 150 else 6)}" y="{y + 4}" font-size="12" fill="#0f766e">{n}</text>' for (x, y), n in zip(pts, nom))
    s += f'<line x1="40" y1="40" x2="260" y2="40" stroke="#94a3b8" stroke-dasharray="4 3"/><line x1="80" y1="150" x2="220" y2="150" stroke="#94a3b8" stroke-dasharray="4 3"/>'
    F_['tl-reflexion.svg'] = _svg(300, 200, s)
    # x y λx
    s = (f'<line x1="30" y1="170" x2="290" y2="170" stroke="{GR}"/><line x1="60" y1="190" x2="60" y2="20" stroke="{GR}"/><line x1="60" y1="170" x2="20" y2="200" stroke="{GR}"/>'
         f'<text x="292" y="174" font-size="11" fill="{GR}">y</text><text x="64" y="24" font-size="11" fill="{GR}">z</text><text x="14" y="198" font-size="11" fill="{GR}">x</text>'
         f'<line x1="60" y1="170" x2="190" y2="70" stroke="#94a3b8" stroke-dasharray="4 3"/>'
         f'<line x1="60" y1="170" x2="250" y2="24" stroke="{AZ}" stroke-width="2" marker-end="url(#pf)"/><text x="232" y="56" font-size="14" font-style="italic" fill="{AZ}">λx = Ax</text>'
         f'<line x1="60" y1="170" x2="128" y2="118" stroke="{RO}" stroke-width="3" marker-end="url(#pf)"/><text x="84" y="128" font-size="14" font-style="italic" fill="{RO}">x</text>')
    F_['vap-lambda-x.svg'] = _svg(300, 205, s)
    # circunferencia de centro C(h; k) y un punto P
    s, X, Y = '', (lambda x: 50 + x * 30), (lambda y: 200 - y * 30)
    s += f'<line x1="20" y1="{Y(0)}" x2="290" y2="{Y(0)}" stroke="{GR}"/><line x1="{X(0)}" y1="10" x2="{X(0)}" y2="215" stroke="{GR}"/><text x="292" y="{Y(0) + 4}" font-size="11" fill="{GR}">x</text><text x="{X(0) + 4}" y="16" font-size="11" fill="{GR}">y</text>'
    h, k, r = 4, 3.2, 2.2; px, py = h + r * math.cos(.9), k + r * math.sin(.9)
    s += f'<circle cx="{X(h)}" cy="{Y(k)}" r="{r * 30}" fill="none" stroke="{RO}" stroke-width="1.8"/>'
    s += f'<line x1="{X(h)}" y1="{Y(k)}" x2="{X(px)}" y2="{Y(py)}" stroke="{AZ}" stroke-width="1.8"/><text x="{(X(h) + X(px)) / 2 - 12}" y="{(Y(k) + Y(py)) / 2 - 2}" font-size="12" font-style="italic" fill="{AZ}">r</text>'
    s += f'<circle cx="{X(h)}" cy="{Y(k)}" r="3" fill="{GR}"/><text x="{X(h) - 34}" y="{Y(k) + 16}" font-size="12" fill="{GR}">C(h; k)</text>'
    s += f'<circle cx="{X(px)}" cy="{Y(py)}" r="3" fill="{AZ}"/><text x="{X(px) + 5}" y="{Y(py) - 5}" font-size="12" fill="{AZ}">P(x; y)</text>'
    F_['circunferencia.svg'] = _svg(300, 220, s)
    # elipse con focos
    a, b, c = 4, 2.4, 3.2
    X, Y = (lambda x: 190 + x * 32), (lambda y: 110 - y * 32)
    s = f'<line x1="10" y1="{Y(0)}" x2="370" y2="{Y(0)}" stroke="{GR}"/><line x1="{X(0)}" y1="15" x2="{X(0)}" y2="205" stroke="{GR}"/>'
    s += f'<ellipse cx="{X(0)}" cy="{Y(0)}" rx="{a * 32}" ry="{b * 32}" fill="none" stroke="{VE}" stroke-width="1.8"/>'
    px, py = a * math.cos(1.1), b * math.sin(1.1)
    s += f'<polyline points="{X(-c)},{Y(0)} {X(px)},{Y(py)} {X(c)},{Y(0)}" fill="none" stroke="{RO}" stroke-width="1.5"/>'
    for (x, y), t, dx, dy in (((-c, 0), "F′(−c; 0)", -18, 14), ((c, 0), "F(c; 0)", -14, 14), ((a, 0), "A(a; 0)", 4, -4), ((-a, 0), "A′(−a; 0)", -58, -4), ((0, b), "B(0; b)", 4, -4), ((0, -b), "B′(0; −b)", 4, 14), ((px, py), "P(x; y)", 4, -4)):
        s += f'<circle cx="{X(x)}" cy="{Y(y)}" r="2.6" fill="{GR}"/><text x="{X(x) + dx}" y="{Y(y) + dy}" font-size="11" fill="{GR}">{t}</text>'
    F_['elipse.svg'] = _svg(380, 220, s)
    # parábola V(−4; 3), F(−1; 3): (y − 3)² = 12(x + 4)
    g, X, Y = _grilla(-7, 4, -4, 8, 22, 7 * 22 + 12, 8 * 22 + 10)
    ys = [i / 10 for i in range(-40, 81)]
    g += f'<polyline points="{" ".join(f"{X((y - 3) ** 2 / 12 - 4):.1f},{Y(y):.1f}" for y in ys if (y - 3) ** 2 / 12 - 4 <= 4.2)}" fill="none" stroke="{VE}" stroke-width="2"/>'
    g += f'<circle cx="{X(-4)}" cy="{Y(3)}" r="3.5" fill="#1e3a8a"/><text x="{X(-4) + 4}" y="{Y(3) - 6}" font-size="11" fill="#1e3a8a">V</text>'
    g += f'<circle cx="{X(-1)}" cy="{Y(3)}" r="3.5" fill="#1e3a8a"/><text x="{X(-1) + 4}" y="{Y(3) - 6}" font-size="11" fill="#1e3a8a">F</text>'
    F_['parabola.svg'] = _svg(7 * 22 + 4 * 22 + 30, 12 * 22 + 30, g)
    # vectores libres
    g, X, Y = _grilla(-8, 8, -4, 4, 24, 8 * 24 + 14, 4 * 24 + 12)
    g += _flecha(X, Y, (1, -3), (4, -3), '#334155', 'a', 0, -6) + _flecha(X, Y, (-1, 1), (-5, 1), '#334155', 'v', 0, -6) + _flecha(X, Y, (1, 1), (3, 4), '#334155', 'u', -14, 0)
    g += _flecha(X, Y, (-1, -4), (-1, -1), '#334155', 'w', 4, 6) + _flecha(X, Y, (-3, -4), (-6, 2), '#334155', 'b', 6, 4)
    F_['vectores-libres.svg'] = _svg(16 * 24 + 28, 8 * 24 + 24, g)
    return F_


# ───────────────────────── Armado ─────────────────────────
P1 = [('Vectores', 'Unidad 1: vectores libres, expresión cartesiana, ángulos directores, dependencia e independencia lineal.', VEC),
      ('Matrices', 'Unidad 2: operaciones, transpuesta, matriz reducida por filas, rango e inversa.', MAT_),
      ('Determinantes', 'Unidad 3: propiedades y cálculo.', DET),
      ('Sistemas de ecuaciones lineales', 'Unidad 4: homogéneos y no homogéneos, Rouché-Frobenius, sistemas cuadrados y rectangulares.', SEL)]
P2 = [('Espacios vectoriales', 'Unidad 5: subespacios, conjunto generador, bases, dimensión, coordenadas y cambio de base.', EV),
      ('Transformaciones lineales', 'Unidad 6: transformaciones matriciales, núcleo e imagen, operadores en el plano, matrices semejantes.', TL),
      ('Valores y vectores propios', 'Unidad 7: ecuación característica, vectores propios y diagonalización.', VAP),
      ('Producto escalar, vectorial y mixto', 'Unidad 8: propiedades, perpendicularidad, paralelismo y aplicaciones.', VECOP)]
P3 = [('Rectas', 'Unidad 9: ecuaciones de la recta en R² y R³, posiciones relativas y ángulos.', RECTA),
      ('Planos', 'Unidad 9: ecuaciones del plano, planos paralelos a los ejes y a los planos coordenados, ángulos y distancias.', PLANO),
      ('Cónicas y cuádricas', 'Unidad 10: circunferencia, parábola, elipse, hipérbola y superficies cuádricas.', CONICAS)]


def armar():
    sec = lambda lista: [dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in lista]
    return {
        'aga-1er-parcial': dict(titulo='AGA · 1º parcial', descripcion='Vectores, matrices, determinantes y sistemas de ecuaciones lineales: las preguntas del campus, con el porqué.', secciones=sec(P1)),
        'aga-2do-parcial': dict(titulo='AGA · 2º parcial', descripcion='Espacios vectoriales, transformaciones lineales, valores y vectores propios, y producto escalar, vectorial y mixto: las preguntas del campus, con el porqué.', secciones=sec(P2)),
        'aga-3er-parcial': dict(titulo='AGA · 3º parcial', descripcion='Rectas, planos, cónicas y cuádricas: las preguntas del campus, con el porqué.', secciones=sec(P3)),
        'aga-final': dict(titulo='AGA · Final', descripcion='Las preguntas de los tres parciales juntas: el banco del final teórico, que se toma en opción múltiple.', secciones=sec(P1 + P2 + P3)),
    }


def documento(q, cual):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Álgebra y Geometría Analítica · ')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas del banco del final (las del aula virtual, con la respuesta que dio por buena el campus) y de los cuestionarios por unidad de 2023, agrupadas por tema y sin repetir. Las opciones van en el orden del campus.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con el apunte de la cátedra y las cuentas se comprobaron una por una. Las de «emparejar» del campus van de a una pregunta por renglón. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.')
    doc = doc.replace('<span class="chip">0 de práctica</span>', '')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span>', '', doc)
    doc = doc.replace(' Al costado de cada una dice de dónde sale; las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' Al costado de cada una dice de dónde sale.')
    doc = doc.replace('src="quiz/', f'src="file://{RAIZ}/quiz/')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    carpeta = os.path.join(RAIZ, 'quiz', 'img', 'aga')
    os.makedirs(carpeta, exist_ok=True)
    for nombre, svg in figuras().items():
        with open(os.path.join(carpeta, nombre), 'w', encoding='utf-8') as f:
            f.write(svg)
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                assert sum(v for _, v in p['op']) >= 1, p['en'][:60]
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, sub_ in (('aga-1er-parcial', '1º parcial', 'p1'), ('aga-2do-parcial', '2º parcial', 'p2'), ('aga-3er-parcial', '3º parcial', 'p3')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, sub_, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Álgebra y Geometría Analítica · Banco de preguntas del {cual}', f'AGA · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
