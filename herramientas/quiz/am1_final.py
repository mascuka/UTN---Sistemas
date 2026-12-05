#!/usr/bin/env python3
"""Análisis Matemático 1 · Final: el banco del multiple choice (el examen de 15 minutos que se rinde antes del práctico).

Arma, desde una sola lista de preguntas:
- quiz/am1-final.json: el quiz para practicar (por tema o todo mezclado).
- quiz/img/am1-*.svg: los gráficos, redibujados (herramientas/quiz/am1_graficos.py); no se publican las capturas del campus.
- material/analisis-matematico-1/final/teorico/banco-de-preguntas-multiple-choice.pdf: el banco con el formato de los otros
  bancos (opciones con las correctas en verde, la respuesta como la muestra el campus y el porqué).

De dónde sale: el banco que circula entre los alumnos (capturas de intentos del campus con la opción marcada). Cada respuesta se
revisó con la teoría o con la cuenta. Cuando la marcada en el banco está mal, la pregunta lleva la correcta y un «Ojo» que
lo explica. Las de «emparejar» del campus (un desplegable por renglón) quedan como una pregunta por renglón. Las repetidas
van una sola vez. Las que el banco marca como confirmadas en el campus llevan «confirmada».

Necesita Chromium (el de Playwright) y pymupdf para el PDF. Desde la raíz:
  python3 herramientas/quiz/am1_final.py           (quiz y gráficos)
  python3 herramientas/quiz/am1_final.py --pdf     (además, el PDF)
"""
import argparse, html, json, os, re, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import am1_graficos  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
QUIZ = os.path.join(RAIZ, 'quiz', 'am1-final.json')
IMG = os.path.join(RAIZ, 'quiz', 'img')
PDF = os.path.join(RAIZ, 'material', 'analisis-matematico-1', 'final', 'teorico', 'banco-de-preguntas-multiple-choice.pdf')
FUENTE = 'Banco del final'


# ───────────────────────── Cómo se escribe cada pregunta ─────────────────────────
# Las opciones van en el orden del campus; las correctas empiezan con «*».
def _ops(ops):
    return [[o[1:].strip(), True] if o.startswith('*') else [o, False] for o in ops]


def _q(tipo, en, ops, ex, mal=None, img=None, conf=False, **k):
    q = dict(tipo=tipo, en=en)
    if img: q['img'] = f'quiz/img/am1-{img}.svg'
    if ops is not None: q['op'] = _ops(ops)
    q.update(k)
    q['ex'] = ex
    if mal: q['mal'] = mal
    q['fuente'] = FUENTE + (' · confirmada en el campus' if conf else '')
    return q


def una(en, ops, ex, **k): return _q('una', en, ops, ex, **k)
def varias(en, ops, ex, **k): return _q('varias', en, ops, ex, **k)
def vf(en, v, ex, **k): return _q('una', en, ['*Verdadero' if v else 'Verdadero', 'Falso' if v else '*Falso'], ex, vf=True, **k)
def numerica(en, resp, ex, **k): return _q('num', en, None, ex, num=resp, **k)


def I(a='a', b='b'):
    """El signo de integral con sus límites"""
    return f'∫<sub>{a}</sub><sup>{b}</sup>'


CLASIF = ['Continua', 'Discontinua Evitable', 'Discontinua Esencial de Primer Especie de Salto Finito',
          'Discontinua Esencial de Primer Especie de Salto Asintótico']


def clasif(correcta):
    return ['*' + c if c == correcta else c for c in CLASIF]


def marcar(ops, correcta):
    return ['*' + o if o == correcta else o for o in ops]


# ───────────────────────── Las preguntas, por tema ─────────────────────────
S = []

S.append(('Números reales, intervalos y entornos', 'Conjuntos numéricos, cotas, intervalos y entornos', [
    varias('Indicá cuál o cuáles de las siguientes afirmaciones son correctas:',
           ['*Cualquier conjunto de números puede representarse mediante una línea recta.', 'La recta tiene un número finito de puntos.',
            '*El segmento que representa la distancia entre dos puntos tiene infinitos puntos.', 'Los números irracionales no son infinitos.',
            'El número cero no se representa por un punto.'],
           'Cada número real es un punto de la recta y cada punto, un número. Entre dos puntos cualesquiera hay infinitos números, así que un segmento tiene infinitos puntos. La recta también tiene infinitos, los irracionales son infinitos y el cero es el origen.'),
    varias('Es correcto decir:',
           ['*La suma de dos números reales no es siempre un número natural.', '*Los números negativos son infinitos.',
            'El conjunto de los números racionales no contiene a los números enteros.', '*El logaritmo de un número racional positivo es siempre un número real.',
            'El conjunto de los números irracionales contiene a los números naturales.'],
           '1,5 + 2 = 3,5 no es natural; hay infinitos negativos; el logaritmo de cualquier positivo existe y es real. Los enteros son racionales (3 = 3/1) y los naturales también, así que no pueden ser irracionales.'),
    vf('Dado el conjunto A = {x ∈ ℝ / x ≤ 3}, se puede decir que A es un conjunto acotado debido a que tiene cota inferior.', False,
       'A = (−∞; 3]: tiene cota superior (el 3 o cualquier número mayor) pero no inferior, porque sigue hacia −∞. Acotado es tener las dos.', conf=True),
    vf('Un entorno reducido es un entorno que no contiene a su centro.', True,
       'E′(a; r) = (a − r; a) ∪ (a; a + r): el entorno sin el punto a. Se usa en la definición de límite, porque no importa qué pasa justo en a.'),
    una('Hallá el conjunto solución del siguiente entorno e indicá su radio r y su centro c: |x − 1/2| &lt; 3/2',
        ['[−2; 1], r = 3/2, c = 1/2', '(−1; 2), r = 1/2, c = 3/2', '[−2; 1], r = −1/2, c = 3/2', '*(−1; 2), r = 3/2, c = 1/2'],
        '|x − c| &lt; r es el entorno de centro c y radio r: c = 1/2 y r = 3/2. Despejando: −3/2 &lt; x − 1/2 &lt; 3/2 ⇒ −1 &lt; x &lt; 2. Es abierto (la desigualdad es estricta) y el radio nunca es negativo.'),
    una('Expresá mediante notación de intervalos el conjunto {x ∈ ℝ / |x| &gt; 4}:',
        ['ℝ − {4; −4}', '*(−∞; −4) ∪ (4; +∞)', '(4; +∞)', '(−∞; −4)'],
        '|x| &gt; 4 ⇔ x &gt; 4 o x &lt; −4: dos semirrectas abiertas. ℝ − {4; −4} incluiría, por ejemplo, al 0.'),
    una('¿Cuál de las siguientes opciones NO corresponde a un intervalo infinito?',
        ['{x ∈ ℝ / x &lt; a}', '{x ∈ ℝ / x ≥ a}', '*{x ∈ ℝ / a ≤ x ≤ b}', '{x ∈ ℝ / x &gt; a}', '{x ∈ ℝ / x ≤ a}'],
        '[a; b] es un intervalo cerrado y acotado. Las otras son semirrectas: siguen hasta +∞ o hasta −∞.'),
]))

S.append(('Funciones y límites', 'Dominio, inversa, límites en el infinito, laterales e infinitésimos', [
    una('Indicá el dominio de la función f(x) = 1/√(x + 3):',
        ['*{x ∈ ℝ / x ∈ (−3; +∞)}', '{x ∈ ℝ / x ∉ (−3; +∞)}', '{x ∈ ℝ / x ≠ −3}', '{x ∈ ℝ / x ∉ (−3; 3)}'],
        'La raíz pide x + 3 ≥ 0 y, como está en el denominador, no puede valer 0: x + 3 &gt; 0 ⇒ x &gt; −3.'),
    una('Indicá el dominio de la función f(x) = (3x² − 2x)/(x² − 2x − 3):',
        ['{x ∈ ℝ / x ≠ 1 ∧ x ≠ −3}', '{x ∈ ℝ / x ≠ 0 ∧ x ≠ −2/3}', '*{x ∈ ℝ / x ≠ −1 ∧ x ≠ 3}', '{x ∈ ℝ / x ≠ 0 ∧ x ≠ 2/3}'],
        'Se saca lo que anula el denominador: x² − 2x − 3 = (x − 3)(x + 1) = 0 ⇒ x = 3 o x = −1. Las raíces del numerador (0 y 2/3) no molestan.'),
    vf('Dada la función f(x) = x² + 1, cuyo dominio son todos los números reales, se puede decir que esta función admite inversa.', False,
       'Para tener inversa tiene que ser inyectiva, y no lo es: f(−1) = f(1) = 2. Restringida a x ≥ 0 sí tendría (√(x − 1)).'),
    una('Sea g(x) la función inversa de la función f(x); entonces se cumple lo siguiente:',
        ['g(f(x)) = 2x', '*g(f(x)) = x', 'g(f(x)) = −1', 'g(f(x)) = 1', 'g(f(x)) = x²'],
        'La inversa deshace lo que hace f: la composición da la identidad, g(f(x)) = x (y también f(g(x)) = x).'),
    varias('Indicá cuál o cuáles de las siguientes afirmaciones son correctas:',
           ['El límite de un cociente de dos funciones es igual a la diferencia de los límites.',
            '*En el concepto de límite de una variable, los valores que puede asumir x cuando tiende al número a son infinitos.',
            'Un límite notable es aquel cuyo resultado siempre es el número e.',
            '*En el concepto de límite de una variable, el valor de x se diferencia en un épsilon del valor hacia el cual tiende.',
            'Los límites laterales iguales en un punto significan que la función es continua en ese punto.'],
           'Cuando x → a, x recorre infinitos valores cada vez más cerca de a (|x − a| &lt; ε). El límite de un cociente es el cociente de los límites; hay límites notables que no dan e (sen x / x → 1); y laterales iguales solo dicen que existe el límite: para que sea continua además tiene que valer f(a).'),
    varias('Considerá la función cociente f(x) = g(x)/h(x). Determiná la afirmación correcta:',
           ['El límite de f(x) es igual al cociente de los límites de g(x) sobre h(x).',
            '*El límite de f(x) es igual al cociente de los límites de g(x) sobre h(x), siempre que el límite de h(x) no sea cero.',
            'El límite de f(x) es igual al cociente de los límites de g(x) sobre h(x), siempre que el límite de g(x) no sea cero.',
            '*El límite de f(x) es igual a infinito si el límite de h(x) es cero.'],
           'El límite de un cociente es el cociente de los límites mientras el del denominador no sea 0. Si el denominador tiende a 0 (y el numerador no), el cociente se va a infinito.',
           mal='La d vale cuando el numerador no tiende a 0: si los dos tienden a 0 es una indeterminación 0/0. En el banco están marcadas la b y la d.'),
    una('Dado el siguiente límite: lím<sub>x→∞</sub> (ax² + bx + c)/(dx³ + ex² + fx + g), donde a, b, c, d, e, f y g son los coeficientes de los polinomios:',
        ['Ninguna de las opciones es correcta.', 'El límite es igual a c/g.', 'El límite es infinito.', 'El límite es igual a a/d.', '*El límite es cero.'],
        'En el infinito manda el término de mayor grado: ax²/(dx³) = a/(dx) → 0. Si el grado del numerador es menor que el del denominador, el límite es 0.'),
    una('Dado el siguiente límite: lím<sub>x→∞</sub> (ax³ + bx² + cx + d)/(ex³ + fx² + gx + h), donde a, b, c, d, e, f, g y h son los coeficientes de los polinomios:',
        ['Ninguna de las opciones es correcta.', '*El límite es igual a a/e.', 'El límite es igual a d/h.', 'El límite es infinito.', 'El límite es cero.'],
        'Mismo grado arriba y abajo: el límite es el cociente de los coeficientes principales, ax³/(ex³) = a/e.'),
    varias('Dada la función a trozos f(x) = −x² + 4 si x &lt; 2; x + 2 si x ≥ 2. Calculá los límites laterales en x = 2 y seleccioná las opciones correctas:',
           ['*Los límites laterales son finitos y distintos.', 'Existe un salto infinito en x = 2.', '*Existe un salto finito en x = 2.',
            'Existe límite finito en x = 2.', 'No existe ningún salto en x = 2.', '*No existe límite finito en x = 2.'],
           'Por izquierda: −2² + 4 = 0. Por derecha: 2 + 2 = 4. Son finitos y distintos: hay un salto finito (de 4) y el límite no existe, porque para existir los laterales tienen que coincidir.',
           mal='En el banco aparece marcada la d y no la f: con laterales distintos el límite no existe.'),
    una('Mirando el gráfico: lím<sub>x→−3⁻</sub> f(x) =', ['*Tiende a −1', 'Tiende a −3', 'Tiende a 5', 'No existe'],
        'Por izquierda de −3 se viene por la recta, que llega al punto lleno (−3; −1). El 5 es el límite por derecha (el círculo vacío).',
        mal='En el banco figura «tiende a −3», pero −3 es la abscisa, no el valor al que tiende f.', img='a-trozos'),
    una('Mirando el gráfico: lím<sub>x→4⁺</sub> f(x) =', ['*Tiende a 1', 'Tiende a 4', 'Tiende a 0', 'No existe, porque f(4) no está definida'],
        'Cerca de 4 la recta pasa por el círculo vacío (4; 1): el límite es 1 aunque f(4) no exista. Es una discontinuidad evitable.', img='a-trozos'),
    una('Mirando el gráfico: lím<sub>x→−∞</sub> f(x) =', ['*Tiende a −∞', 'Tiende a +∞', 'Tiende a −1', 'Tiende a 0'],
        'La recta de la izquierda baja sin parar: cuando x → −∞, f(x) → −∞.',
        mal='En el banco figura «tiende a ∞», pero hacia la izquierda la recta baja.', img='a-trozos'),
    una('Mirando el gráfico: lím<sub>x→0⁻</sub> f(x) =', ['*Tiende a 0', 'Tiende a 1', 'Tiende a −1', 'No existe'],
        'Entre −1 y 1 la función es la parábola x², que en 0 vale 0 (y por los dos lados tiende a 0).', img='limites-1', conf=True),
    una('Mirando el gráfico: lím<sub>x→−∞</sub> f(x) =', ['Tiende a 0', '*Tiende a 1', 'Tiende a −1', 'Tiende a −∞'],
        'Para x &lt; −1 la función es constante, vale 1: hacia −∞ sigue valiendo 1.', img='limites-1', conf=True),
    una('Mirando el gráfico: lím<sub>x→1⁺</sub> f(x) =', ['Tiende a 0', 'Tiende a 1', '*Tiende a −1', 'No existe'],
        'Por derecha de 1 la función vale −1 (el punto lleno). El 1 es el límite por izquierda, por la parábola.', img='limites-1', conf=True),
    una('Mirando el gráfico: lím<sub>x→−3⁻</sub> f(x) =', ['*1', '3', '+∞', '−∞'],
        'Por izquierda se llega por la recta al punto lleno (−3; 1).', img='limites-2', conf=True),
    una('Mirando el gráfico: lím<sub>x→−3⁺</sub> f(x) =', ['1', '*3', '+∞', '2'],
        'Por derecha arranca la rama del círculo vacío (−3; 3): el límite es 3 aunque ese punto no sea de la función.', img='limites-2', conf=True),
    una('Mirando el gráfico: lím<sub>x→−2⁻</sub> f(x) y lím<sub>x→−2⁺</sub> f(x) son:', ['*+∞ y +∞', '+∞ y −∞', '−∞ y +∞', '3 y 3'],
        'En x = −2 hay una asíntota vertical y las dos ramas suben: por los dos lados f(x) → +∞.', img='limites-2', conf=True),
    una('Mirando el gráfico: lím<sub>x→−1</sub> f(x) =', ['*3', '2', '+∞', 'No existe'],
        'En x = −1 la rama es continua y pasa por (−1; 3): los dos laterales valen 3.', img='limites-2', conf=True),
    una('El orden de los infinitésimos está relacionado con:',
        ['La función y = f(x).', '*La velocidad con que los infinitésimos se aproximan a cero.', 'La gráfica de la función.', 'Ninguna opción es correcta.'],
        'Se comparan con el límite del cociente: si α/β → 0, α es de orden superior (va a 0 más rápido); si da un número distinto de 0, son del mismo orden.'),
]))

S.append(('Continuidad', 'Condiciones de continuidad, Bolzano y tipos de discontinuidad', [
    varias('Decimos que una función f es continua en un punto a de su dominio:',
           ['*Cuando los límites laterales son iguales y coinciden con el valor de f en a.', 'Cuando los límites laterales son iguales.',
            'Cuando la tangente a la curva en x = a no es horizontal.', 'Cuando existe una asíntota vertical en x = a.'],
           'Las tres condiciones: existe f(a), existe el límite (laterales iguales) y el límite vale f(a). Con laterales iguales solamente, f(a) puede no existir o ser distinto (discontinuidad evitable).'),
    varias('Para el caso de funciones continuas, es correcto afirmar:',
           ['La función será siempre convexa.', '*Si en un intervalo de abscisas (valores de x) cambia el signo de la función, habrá un valor cero de la función en dicho intervalo.',
            'La función no tendrá raíces en ese intervalo.', 'La función será siempre creciente.'],
           'Es el teorema de Bolzano: f continua en [a; b] con f(a) y f(b) de distinto signo ⇒ existe c en (a; b) con f(c) = 0. La continuidad no dice nada de la concavidad ni del crecimiento.'),
    varias('Una función y = f(x) es continua en el intervalo cerrado [a, b] si se cumplen las siguientes condiciones:',
           ['lím<sub>x→b⁺</sub> f(x) = f(b)', '*La función es continua en (a, b).', '*lím<sub>x→a⁺</sub> f(x) = f(a)', 'La función es discontinua en [a, b].',
            'lím<sub>x→a⁻</sub> f(x) = f(a)', '*lím<sub>x→b⁻</sub> f(x) = f(b)'],
           'Continua en el abierto y, en los extremos, solo los laterales que miran hacia adentro: por derecha en a y por izquierda en b (afuera de [a, b] la función puede ni estar definida).',
           mal='En el banco solo están marcadas la c y la f; falta la b: sin continuidad en (a, b) no alcanza con los extremos.'),
    una('La función y = f(x) del gráfico posee asíntota vertical en x = 1:',
        ['*Ninguna opción es correcta.', 'La función posee asíntota vertical en x = 1 y es derivable en dicho valor.',
         'La función posee asíntota vertical en x = 1 y no es derivable en dicho valor.', 'La función no posee asíntota vertical en x = 1 y es derivable en dicho valor.'],
        'En x = 1 hay un salto finito (los laterales son −2 y 2): no hay asíntota vertical, porque nada se va a infinito. Y como no es continua, tampoco es derivable. Ninguna opción dice «no tiene asíntota y no es derivable».',
        mal='En el banco figura la c, con la duda «a) ninguna… tal vez»: la correcta es la a.', img='salto'),
    vf('La siguiente imagen corresponde a una discontinuidad de salto infinito:', True,
       'En x = a la función se va a infinito (por izquierda a +∞ y por derecha a −∞): hay asíntota vertical. Es una discontinuidad inevitable de salto infinito (de salto asintótico).', img='salto-infinito'),
    una('Mirando el gráfico, en x = −1 la función es:', clasif('Continua'),
        'En x = −1 la parábola pasa sin cortarse: existe f(−1), existe el límite y coinciden.', img='continuidad-1'),
    una('Mirando el gráfico, en x = 0 la función es:', clasif('Discontinua Evitable'),
        'El límite existe y vale 4 (el círculo vacío), pero f(0) = 1: existe y es distinto del límite. Se evita redefiniendo f(0) = 4.', img='continuidad-1'),
    una('Mirando el gráfico, en x = 1 la función es:', clasif('Discontinua Esencial de Primer Especie de Salto Finito'),
        'Por izquierda tiende a 3 y por derecha a 2: los laterales existen, son finitos y distintos. Salto finito.', img='continuidad-1'),
    una('Mirando el gráfico, en x = 2 la función es:', clasif('Discontinua Evitable'),
        'El límite existe (vale 1) pero f(2) no está definida (círculo vacío): discontinuidad evitable.', img='continuidad-1'),
    una('Mirando el gráfico, en x = 0 la función es:', clasif('Discontinua Esencial de Primer Especie de Salto Finito'),
        'Por izquierda tiende a 0 y por derecha vale 3: laterales finitos y distintos.', img='continuidad-2'),
    una('Mirando el gráfico, en x = 2 la función es:', clasif('Discontinua Evitable'),
        'El límite existe (el círculo vacío, cerca de 1,5) pero f(2) = −2, el punto suelto: existe y es distinto del límite.', img='continuidad-2'),
    una('Mirando el gráfico, en x = 4 la función es:', clasif('Continua'), 'En x = 4 la curva pasa sin cortarse.', img='continuidad-2'),
    una('Mirando el gráfico, en x = 6 la función es:', clasif('Discontinua Esencial de Primer Especie de Salto Asintótico'),
        'Las dos ramas se van a +∞: hay asíntota vertical en x = 6.', img='continuidad-2'),
    una('Mirando el gráfico, en x = 0 la función es:', clasif('Continua'), 'x = 0 está en el medio de la parábola, que es continua.', img='a-trozos', conf=True),
    una('Mirando el gráfico, en x = 1 la función es:', clasif('Discontinua Esencial de Primer Especie de Salto Finito'),
        'Por izquierda tiende a −3 (círculo vacío) y por derecha vale −2: laterales finitos y distintos.', img='a-trozos', conf=True),
    una('Mirando el gráfico, en x = 4 la función es:', clasif('Discontinua Evitable'),
        'La recta pasa por (4; 1) pero ese punto está vacío: el límite existe y f(4) no.', img='a-trozos', conf=True),
    una('Mirando el gráfico, en x = −3 la función es:', clasif('Discontinua Esencial de Primer Especie de Salto Finito'),
        'Por izquierda tiende a −1 y por derecha a 5: laterales finitos y distintos.', img='a-trozos', conf=True),
]))

S.append(('Derivada', 'Definición, interpretación geométrica y reglas de derivación', [
    una('La derivada de la función en un punto es:',
        ['La tangente trigonométrica de un ángulo formado por la recta y el semieje negativo de las x.', 'La pendiente de la secante que pasa por el punto considerado.',
         '*La pendiente de la recta tangente en el punto considerado.', 'La tangente geométrica en el punto considerado.'],
        'f′(a) = lím Δy/Δx: cuando Δx → 0 la secante se vuelve tangente, y la derivada es su pendiente (la tangente trigonométrica del ángulo con el semieje positivo de las x).', conf=True),
    una('¿Qué enunciado corresponde a la interpretación geométrica de la derivada en el punto A, de acuerdo al gráfico?',
        ['El valor de la derivada de f(x) en el punto A es igual a la tangente trigonométrica del ángulo que forma la secante a la curva con respecto al semieje positivo de las x.',
         'El valor de la derivada de f(x) en el punto A es igual a la tangente trigonométrica del ángulo que forma la tangente geométrica a la curva en el punto considerado con respecto al semieje negativo de las x.',
         '*El valor de la derivada de f(x) en el punto A es igual a la tangente trigonométrica del ángulo que forma la tangente geométrica a la curva en el punto considerado con respecto al semieje positivo de las x.',
         'El valor de la derivada de f(x) en el punto A es igual a la tangente geométrica a la curva en el punto considerado con respecto al semieje positivo de las x.'],
        'f′(a) = tg α, con α el ángulo que forma la recta tangente en A con el semieje positivo de las x. La secante corresponde al cociente incremental, antes de tomar el límite.', img='interpretacion'),
    una('En el gráfico, Δy/Δx representa:',
        ['El cociente incremental cuando Δy tiende a cero.', 'La tangente trigonométrica del ángulo α.', 'La pendiente de la recta tangente en el punto A.',
         '*La pendiente de la recta secante.', 'El cociente del diferencial de y respecto al diferencial de x.'],
        'Δy/Δx, sin límite, es la pendiente de la secante que pasa por A y B: la tangente trigonométrica de β. Recién cuando Δx → 0 pasa a ser la pendiente de la tangente en A (tg α = f′(a)).',
        mal='En el banco figura la b (tg α), pero α es el ángulo de la tangente roja, no el de la secante.', img='secante'),
    una('Respecto al valor numérico de la derivada de una función en un punto, se puede afirmar:',
        ['Si su signo es negativo, la gráfica de la función es creciente.', 'Es el valor de la pendiente de la recta secante a la curva.',
         '*Es el valor de la pendiente de la recta tangente a la curva.', 'No se puede obtener a través del límite del cociente incremental.'],
        'f′(a) es la pendiente de la tangente y sale justamente del límite del cociente incremental. Si es negativa, la función decrece.',
        mal='En el banco aparece marcada la a, con un «ojo» y una flecha hacia la c: la correcta es la c.'),
    varias('En el caso del valor numérico de la derivada en un punto, podemos afirmar:',
           ['*Su signo nos indica si la función es creciente o decreciente.', 'Es el ángulo de la recta tangente a la curva en ese punto.',
            '*Se utiliza para saber si hay un extremo de la función.', 'Ninguna correcta.', 'No representa nada significativo.'],
           'f′ &gt; 0: crece; f′ &lt; 0: decrece; donde f′ = 0 (y cambia de signo) hay un extremo. No es el ángulo de la tangente sino la tangente trigonométrica de ese ángulo (la pendiente).',
           mal='En el banco figuran la a y la b. La b confunde el ángulo con su tangente.'),
    una('Una función es creciente en el punto P(c; f(c)), donde la función es continua y derivable, si y solo si:',
        ['f(c) &lt; 0', 'f″(c) &gt; 0', '*f′(c) &gt; 0', 'Ninguna de las opciones es correcta.', 'f(c) &gt; 0', 'f′(c) &lt; 0', 'f″(c) &lt; 0'],
        'Derivada positiva: la tangente sube y la función crece en ese punto. f″ habla de la concavidad y el signo de f(c), de si la curva está arriba o abajo del eje.'),
    una('La derivada de la función en un punto es lím<sub>Δx→0</sub> Δy/Δx = f′(x). Si se aplica el teorema fundamental del límite resulta:',
        ['Δy/Δx = f(x) + ε, donde ε es un infinitésimo.', '*Δy/Δx = f′(x) + ε, donde ε es un infinitésimo.', 'Δy = f′(x) + ε, donde ε es un infinitésimo.',
         'Δy/Δx = f″(x) + ε, donde ε es un infinitésimo.'],
        'Si una variable tiene límite L, se puede escribir como L más un infinitésimo: Δy/Δx = f′(x) + ε, con ε → 0 cuando Δx → 0. De ahí sale Δy = f′(x)·Δx + ε·Δx: el diferencial más un infinitésimo de orden superior.'),
    una('Dada la función f(x) = 1/x y el punto x = 1/3, ¿cuál de las siguientes ecuaciones corresponde a la recta tangente de f(x)?',
        ['y = 9x + 6', '*y = −9x + 6', 'y = 6x + 9', 'y = −6x + 9'],
        'f(1/3) = 3; f′(x) = −1/x² ⇒ f′(1/3) = −9. Recta: y − 3 = −9(x − 1/3) ⇒ y = −9x + 6.'),
    una('Si y = x<sup>1/n</sup>, entonces:',
        ['y′ = (1/n)·x<sup>−(1−n)/n</sup>', 'Ninguna opción es correcta.', '*y′ = (1/n)·x<sup>−(n−1)/n</sup>', 'y′ = (1/n)·x<sup>(n−1)/n</sup>'],
        'Regla de la potencia: y′ = (1/n)·x<sup>1/n − 1</sup>, y 1/n − 1 = (1 − n)/n = −(n − 1)/n.'),
    una('Si y = log<sub>b</sub> u, entonces:',
        ['*y′ = (u′/u)·log<sub>b</sub> e', 'Ninguna opción es correcta.', 'y′ = u′·log<sub>b</sub> e', 'y′ = (u′/u)·ln b'],
        'y′ = u′/(u·ln b), y como 1/ln b = log<sub>b</sub> e, queda y′ = (u′/u)·log<sub>b</sub> e. La d multiplica por ln b en lugar de dividir.'),
    varias('Con respecto a las reglas de derivación, podemos afirmar que:',
           ['La derivada de un producto es el producto de las derivadas.', '*La derivada de una suma es igual a la suma de las derivadas.',
            'La derivada de la función compuesta no se resuelve aplicando la regla de la cadena.', 'La derivada de la función f(x) = tg x es f′(x) = cosec x.'],
           '(f + g)′ = f′ + g′. El producto es (f·g)′ = f′·g + f·g′; la compuesta se deriva con la regla de la cadena; y (tg x)′ = sec² x.',
           mal='En el banco aparece marcada también la a, pero es falsa: por ejemplo, (x·x)′ = 2x y no 1·1 = 1.'),
    una('La función f(x) = |x² − 9| del gráfico, en x = 3, es:',
        ['f′(3) = 0 (la derivada de la función en x = 3 vale cero).', 'Continua en x = 3 y derivable en ese punto.',
         'Discontinua en x = 3 pero derivable en ese punto.', '*Continua en x = 3, pero no derivable en ese punto.'],
        'En x = 3 vale 0 y no se corta: es continua. Pero hace una punta: por izquierda la pendiente es −6 y por derecha +6, así que no es derivable.', img='valor-absoluto'),
]))

S.append(('Diferencial', 'Qué es, su interpretación y cómo se calcula', [
    varias('A través del diferencial de una función podemos:',
           ['Calcular la integral de la función.', 'Encontrar la distancia entre dos puntos.',
            '*Aproximar el valor de la función en un punto mediante la recta tangente.', 'Determinar la existencia de asíntotas.'],
           'dy = f′(x)·dx es lo que sube la recta tangente: f(x + Δx) ≈ f(x) + f′(x)·Δx.'),
    varias('Respecto al diferencial de una función se puede afirmar:',
           ['De acuerdo a su interpretación geométrica es la pendiente de la curva.', 'Es función de la derivada.',
            'En su interpretación geométrica representa una distancia.', 'Es la operación inversa a la derivación.',
            '*Para su cálculo son de aplicación las mismas reglas de la derivación.'],
           'dy = f′(x)·dx: se calcula con las mismas reglas que la derivada (d(x²) = 2x·dx). La pendiente es la derivada, no el diferencial, y la operación inversa de derivar es integrar.'),
    una('¿Cuál de los siguientes segmentos corresponde al diferencial de la función?', ['Ninguno', 'PR', '*SR', 'QR'],
        'El diferencial es lo que sube la recta tangente cuando x avanza Δx: el segmento SR. PR es Δx, QR es Δy (lo que sube la curva) y la diferencia QS es el infinitésimo de orden superior.', img='diferencial'),
    una('El incremento total de la función, Δy = f(x + Δx) − f(x), es igual:',
        ['A la derivada de la función f′(x) valuada en el punto.', '*Al diferencial de la función dy = f′(x)·dx más un infinitésimo de orden superior.',
         'A la derivada de la función f′(x + Δx) valuada en el punto incrementado.', 'Al diferencial de la función dy = f′(x)·dx.'],
        'Δy = dy + ε·Δx: el diferencial más un infinitésimo de orden superior. Solo cuando Δx es chico Δy ≈ dy; no son iguales.',
        mal='En el banco figura la d, que se olvida de ese infinitésimo.'),
    una('Dada la función f(x) = 2x² + 3x − 1, ¿cuál es el incremento para x = 1 y Δx = 0,08?',
        ['Δy = f(x + Δx) − f(x)', '*Δy = (2(x + Δx)² + 3(x + Δx) − 1) − 2x² − 3x + 1', 'Δy = 0,5782'],
        'Δy = f(1,08) − f(1) = 4,5728 − 4 = 0,5728. La b es la definición aplicada a esta función; la c tiene los dígitos cambiados (0,5782 no es el valor).'),
    una('Sean p(x) y q(x) dos funciones continuas de x. Entonces el diferencial del producto de dichas funciones es:',
        ['*d(p·q) = q·dp + p·dq', 'd(p·q) = dp·dq', 'd(p·q) = p·dp + q·dq'],
        'Es la regla del producto en diferenciales: d(p·q) = (p·q)′dx = (p′q + pq′)dx = q·dp + p·dq.'),
    vf('Dada y = 4x³ − 2x² + 5x, entonces dy = (12x² − 4x + 5).', False,
       'Falta el dx: dy = (12x² − 4x + 5)·dx. Sin el dx es la derivada y′, no el diferencial.', conf=True),
]))

MAX_MIN = ['es la condición suficiente para la existencia de mínimo relativo', 'es la condición suficiente', 'es la condición necesaria',
           'es la condición suficiente para la existencia de máximo relativo', 'No se encuentra la opción correcta']
CONC = ['La función tiene concavidad positiva', 'La función tiene concavidad negativa', '1 punto de inflexión', 'Ningún punto de inflexión']
S.append(('Máximos, mínimos, inflexión y teoremas', 'Condiciones de extremos, concavidad, Rolle, Cauchy y L’Hôpital', [
    varias('Sea a un punto crítico de una función f; entonces:',
           ['*Si la derivada segunda de f en a es positiva, entonces f tiene un mínimo en a.', 'Si la derivada segunda de f en a es negativa, entonces f tiene un mínimo en a.',
            'Si la derivada primera de f en a es cero, entonces f tiene un mínimo en a.', 'Si la derivada primera de f en a es cero, entonces f tiene un máximo en a.'],
           'Con f′(a) = 0 y f″(a) &gt; 0 la curva es cóncava hacia arriba: mínimo (condición suficiente). Con f″ &lt; 0 sería máximo. f′(a) = 0 es solo la condición necesaria: puede no haber extremo (x³ en 0).'),
    varias('Para encontrar máximos y mínimos relativos de una función:',
           ['*Se iguala a cero la derivada primera de la función.', 'Se calculan las raíces de la derivada segunda.', 'Se iguala a cero la derivada segunda.',
            'Se iguala a cero la función original.', '*Se calcula la derivada primera de la función.'],
           'Se calcula f′, se iguala a cero y se resuelve (los puntos críticos); después se confirma con el signo de f′ a los lados o con f″. Igualar f″ a cero sirve para los puntos de inflexión.'),
    una('Condiciones para la existencia de máximos y/o mínimos relativos en un punto xᵢ del dominio: «para x &lt; xᵢ, f′(x) &gt; 0 y para x &gt; xᵢ, f′(x) &lt; 0»',
        marcar(MAX_MIN, MAX_MIN[3]), 'Antes de xᵢ crece y después decrece: en xᵢ hay un máximo relativo.'),
    una('Condiciones para la existencia de máximos y/o mínimos relativos en un punto xᵢ del dominio: «para x &lt; xᵢ, f′(x) &lt; 0 y para x &gt; xᵢ, f′(x) &gt; 0»',
        marcar(MAX_MIN, MAX_MIN[0]), 'Antes de xᵢ decrece y después crece: en xᵢ hay un mínimo relativo.'),
    una('Condiciones para la existencia de máximos y/o mínimos relativos en un punto xᵢ del dominio: «f′(xᵢ) = 0»',
        marcar(MAX_MIN, MAX_MIN[2]), 'Si hay un extremo (y f es derivable), la tangente es horizontal: f′(xᵢ) = 0 es necesaria, pero no alcanza.'),
    varias('Respecto de los puntos de inflexión podemos afirmar:',
           ['Todas las funciones tienen uno.', 'Siempre tienen tangente horizontal.', 'Definen el signo de la función a ambos lados del mismo.',
            '*Pueden tener tangente horizontal.', '*Definen la concavidad o convexidad de las funciones.'],
           'En un punto de inflexión cambia la concavidad (f″ cambia de signo). Puede tener tangente horizontal (x³ en 0) o no (sen x en 0), y hay funciones sin ninguno (x²).',
           mal='En el banco esta pregunta aparece tres veces y siempre con la c marcada (junto con la d o la e): el signo que cambia a los lados es el de la derivada segunda, no el de la función.'),
    una('Dada la gráfica de una función y = f(x) cuyo dominio son los números reales excluidos −2 y 2: en (−∞; −2)…', marcar(CONC, CONC[0]),
        'La rama izquierda se curva hacia arriba: concavidad positiva (f″ &gt; 0).', img='concavidad'),
    una('Dada la gráfica de una función y = f(x) cuyo dominio son los números reales excluidos −2 y 2: en (−2; 2)…', marcar(CONC, CONC[1]),
        'La rama del medio, con el máximo en (0; −1), se curva hacia abajo: concavidad negativa.',
        mal='En el banco figura «1 punto de inflexión», pero en (−2; 2) la concavidad no cambia.', img='concavidad'),
    una('Dada la gráfica de una función y = f(x) cuyo dominio son los números reales excluidos −2 y 2: en (2; +∞)…', marcar(CONC, CONC[0]),
        'Igual que la rama izquierda: baja hacia 1 curvándose hacia arriba, concavidad positiva.',
        mal='En el banco figura «concavidad negativa».', img='concavidad'),
    una('Dada la gráfica de una función y = f(x) cuyo dominio son los números reales excluidos −2 y 2: la función tiene…', marcar(CONC, CONC[3]),
        'La concavidad cambia solo en x = −2 y x = 2, que no son del dominio: no hay puntos de inflexión.',
        mal='En el banco figura «1 punto de inflexión».', img='concavidad'),
    una('El teorema de Rolle enuncia que:',
        ['*Si y = f(x) es una función continua en el intervalo [a, b], derivable en (a, b) y se anula en los extremos x = a y x = b o tiene el mismo valor de imagen en dichos extremos, entonces su derivada se anula por lo menos para un valor de x = c comprendido entre a y b.',
         'Si y = f(x) es una función continua en [a, b] y derivable en (a, b), la razón de las diferencias extremas de la función y de la variable es igual a la derivada de la función en un punto intermedio.',
         'Sean f(x) y g(x) dos funciones que satisfacen el teorema de Cauchy en [a, b] y se anulan para x = a, es decir f(a) = g(a) = 0; entonces puede resolverse lím<sub>x→a</sub> f(x)/g(x) derivando numerador y denominador en forma independiente.',
         'Si dos funciones y = f(x) e y = g(x) son continuas en [a, b] y derivables en (a, b), entonces la razón de sus diferencias extremas es igual a la razón de las derivadas en un punto x = c intermedio entre a y b, siendo g′(x) ≠ 0 en (a, b) y g(b) ≠ g(a).'],
        'Rolle: f(a) = f(b) ⇒ hay un c con tangente horizontal. La b es Lagrange (valor medio), la c es L’Hôpital y la d es Cauchy (valor medio generalizado).'),
    una('Respecto de la regla de L’Hôpital, podemos decir:',
        ['*Es un procedimiento para levantar indeterminaciones mediante el cálculo de la derivada de un cociente.', 'Se aplica únicamente para la forma 0/0.',
         'No es un procedimiento general.', 'Se fundamenta en el teorema de Cauchy (teorema del valor medio generalizado).'],
        'Sirve para levantar las indeterminaciones 0/0 e ∞/∞ (y las otras, llevándolas a esas): se derivan numerador y denominador por separado.',
        mal='Ojo con la letra: no es la derivada del cociente sino el cociente de las derivadas. Y la d también es cierta (se demuestra con Cauchy); el banco marca la a.'),
    una('Si lím<sub>x→a</sub> f(x)·g(x) = 0·∞, ¿cuál es la transformación que debe realizarse para aplicar la regla de L’Hôpital correctamente?',
        ['ln K = lím<sub>x→a</sub> g(x)·ln f(x) = 0·∞', 'lím<sub>x→a</sub> (1/g(x) − 1/f(x)) / (1/(f(x)·g(x))) = 0/0', 'No se debe realizar transformación alguna.',
         '*lím<sub>x→a</sub> f(x) / (1/g(x)) = 0/0 ó lím<sub>x→a</sub> g(x) / (1/f(x)) = ∞/∞'],
        '0·∞ se pasa a cociente: f·g = f/(1/g) da 0/0, o g/(1/f) da ∞/∞, y ahí se aplica L’Hôpital. La a es para las potencias (0⁰, ∞⁰, 1<sup>∞</sup>) y la b, para ∞ − ∞.'),
]))

ELEM = ['Integrando', 'Elemento de integración', 'Primitiva', 'Diferencial', 'Símbolo integral', 'Constante de integración', 'Integral indefinida']
PROP = ['f(x)·dx', 'f(x) + C', 'f(x)', 'a por la integral indefinida de f(x)·dx']
S.append(('Integral indefinida y métodos', 'Primitivas, propiedades, sustitución, partes, fracciones simples e irracionales', [
    varias('En una integral indefinida, la constante de integración significa:',
           ['Que la primitiva de una función es única.', '*Que al integrar obtenemos una familia infinita de funciones.',
            '*Un número que siempre se debe sumar al resultado.', 'Sólo una formalidad matemática.'],
           'Si F es primitiva de f, F + C también lo es (la derivada de una constante es 0): la integral indefinida es una familia infinita de funciones, y por eso se suma C al resultado.'),
    varias('En la integral indefinida es correcto decir:',
           ['Cualquier integral se puede resolver por el método de sustitución.', 'Nos permite encontrar una única función llamada primitiva.',
            '*Es el procedimiento inverso a la diferenciación.', 'Representa el área debajo de la curva.'],
           'Integrar es lo inverso de derivar: buscar F con F′ = f. La primitiva no es única (difieren en una constante), no todas salen por sustitución y el área es cosa de la integral definida.',
           mal='En el banco aparece marcada también la b, pero la primitiva no es única.'),
    una('Dada la expresión ∫f(x)·dx = F(x) + C, ¿qué es f(x)·dx?', marcar(ELEM, 'Elemento de integración'),
        'f(x) es el integrando y f(x)·dx, el elemento de integración (lo que se integra, con su diferencial).'),
    una('Dada la expresión ∫f(x)·dx = F(x) + C, ¿qué es F(x)?', marcar(ELEM, 'Primitiva'), 'F es una primitiva: una función cuya derivada es f.'),
    una('Dada la expresión ∫f(x)·dx = F(x) + C, ¿qué es F(x) + C?', marcar(ELEM, 'Integral indefinida'),
        'F(x) + C son todas las primitivas juntas: eso es la integral indefinida.',
        mal='En el banco figura «Primitiva». Si en el campus no está «integral indefinida», es la opción más cercana (una primitiva cualquiera).'),
    una('Propiedades de la integral indefinida: d(∫f(x)·dx) =', marcar(PROP, 'f(x)·dx'), 'El diferencial deshace la integral: d(∫f dx) = f(x)·dx.'),
    una('Propiedades de la integral indefinida: (∫f(x)·dx)′ =', marcar(PROP, 'f(x)'),
        'Derivar deshace integrar: la derivada de cualquier primitiva es f(x) (la constante se va al derivar).',
        mal='En el banco esta y la de ∫df(x) están cruzadas: acá figura f(x) + C.'),
    una('Propiedades de la integral indefinida: ∫a·f(x)·dx =', marcar(PROP, 'a por la integral indefinida de f(x)·dx'), 'Las constantes salen afuera: ∫a·f(x)dx = a·∫f(x)dx.'),
    una('Propiedades de la integral indefinida: ∫df(x) =', marcar(PROP, 'f(x) + C'),
        'Integrar un diferencial da la función más una constante: ∫df(x) = f(x) + C.', mal='En el banco figura f(x), sin la constante.'),
    una('Dada ∫(x + 1)·dx, ¿cuánto vale la constante de integración para que la primitiva pase por el punto P(2; 1)?',
        ['C = 3', 'C = 2', 'C = 0', '*C = −3', 'C = −1', 'C = −2', 'C = 1'],
        '∫(x + 1)dx = x²/2 + x + C. En x = 2 tiene que dar 1: 2 + 2 + C = 1 ⇒ C = −3.'),
    una('La función F(x) = x³/3 es la primitiva de:', ['f(x) = 3x', 'f(x) = x/3', 'f(x) = x⁴', 'f(x) = x²/3', 'f(x) = x⁴/12', '*f(x) = x²'],
        'Se deriva la primitiva: (x³/3)′ = 3x²/3 = x².', conf=True),
    una('El planteo de la integral indefinida ∫x·dx / ((x² + 2x + 1)·(x − 5)) por el método de descomposición en fracciones simples es igual a:',
        ['*∫[A/(x + 1)² + B/(x + 1) + C/(x − 5)]·dx', '∫[(Ax + B)/(x² + 2x + 1) + C/(x − 5)]·dx', '∫[A/(x + 1)² + B/(x − 5)]·dx',
         '∫[A/(x − 1)² + B/(x − 1) + C/(x − 5)]·dx', 'Ninguna de las opciones es correcta.'],
        'x² + 2x + 1 = (x + 1)²: raíz doble en −1 y simple en 5. Por una raíz múltiple va un término por cada potencia: A/(x + 1)² + B/(x + 1) + C/(x − 5).',
        mal='En el banco dice «elegir opción D», pero la d usa (x − 1)², que no es el denominador: la correcta es la a.'),
    varias('En la resolución de integrales por el método de descomposición en fracciones simples:',
           ['Es un método general que se puede aplicar para resolver cualquier integral.', 'Las constantes que se determinan dependen de las derivadas.',
            'Las constantes que se determinan dependen de los diferenciales.', '*Las constantes que se determinan dependen del número de raíces del denominador.',
            'Las constantes que se determinan dependen del número de raíces del numerador.'],
           'Se factoriza el denominador y cada raíz (real simple, múltiple o compleja) aporta sus constantes A, B, C…: cuántas haya depende de las raíces del denominador. Solo sirve para funciones racionales.'),
    una('Dada la integral ∫x²·dx / ((x − 1)·(x − 2)·(x − 3)), se debe aplicar:',
        ['Se dividen los polinomios y luego se aplica ∫(C(x) + R(x)/Q(x))·dx', 'El método de sustitución.', 'El método de descomposición.',
         '*El método de descomposición en fracciones simples.', 'El método de integración por partes.'],
        'Es racional y el grado de arriba (2) es menor que el de abajo (3), que ya está factorizado: fracciones simples, A/(x − 1) + B/(x − 2) + C/(x − 3). Dividir hace falta solo si el grado de arriba es mayor o igual.'),
    varias('En el método de integración por partes:',
           ['*La fórmula utilizada surge de la derivada de un producto de dos funciones.', 'La fórmula utilizada es una igualdad que se obtiene a partir de la diferenciación.',
            'No es necesario realizar ninguna derivación.', '*Sólo es necesario integrar una parte.', 'Siempre obtenemos un resultado al aplicar la integración por descomposición.'],
           'Sale de d(u·v) = u·dv + v·du ⇒ ∫u·dv = u·v − ∫v·du: se deriva una parte (u) y se integra la otra (dv).'),
    varias('En el método de sustitución para la resolución de integrales definidas:',
           ['Es necesario integrar una parte del integrando.', 'Es necesario derivar una parte del integrando.', 'Sólo es necesario sustituir dx por du.',
            '*Siempre el resultado debe ser una integral inmediata.', '*Es necesario realizar un cambio de variable y de diferencial.'],
           'Se cambia la variable y también el diferencial (u = g(x), du = g′(x)·dx) para llegar a una integral inmediata. En la definida, además, se cambian los límites (o se vuelve a x antes de Barrow).'),
    una('Si I = ∫f(x<sup>m/n</sup>; x<sup>p/q</sup>; …; x<sup>r/s</sup>)·dx y se realiza la sustitución x = t<sup>α</sup> → dx = α·t<sup>α−1</sup>·dt:',
        ['Ninguna opción es correcta.', 'α se obtiene al sacar el máximo común divisor entre los denominadores de los exponentes fraccionarios.',
         'α se obtiene al sacar el mínimo común múltiplo entre los numeradores de los exponentes fraccionarios.',
         '*α se obtiene al sacar el mínimo común múltiplo entre los denominadores de los exponentes fraccionarios.',
         'α se obtiene al sacar el máximo común divisor entre los numeradores de los exponentes fraccionarios.'],
        'Con α = mcm de los denominadores, cada x<sup>m/n</sup> = t<sup>α·m/n</sup> queda con exponente entero y la integral pasa a ser racional.',
        mal='En el banco el alumno eligió la del máximo común divisor (y en otra captura, la e): con el MCD los exponentes no quedan enteros.'),
]))

RECT = ['Su área es menor o igual que la integral (rectángulo inscripto)', 'Su área es igual a la integral', 'Su área es mayor o igual que la integral (rectángulo circunscripto)',
        'No tiene relación con la integral']
S.append(('Integral definida, Barrow y áreas', 'Integral definida, TVM, función integral, TFC, Barrow y áreas', [
    varias('En la integral definida es correcto decir:',
           ['Cualquier integral se puede resolver por el método de sustitución.', 'Nos permite encontrar una única función llamada primitiva.',
            'Siempre da como resultado un número positivo.', '*Si la función es positiva, representa el área debajo de la curva.'],
           'Con f ≥ 0, ' + I() + ' f(x)dx es el área bajo la curva. Si f es negativa da un número negativo, así que no siempre es positiva; y el resultado es un número, no una primitiva.',
           mal='En el banco aparece un punto también en la c, pero sin recuadro: es falsa.'),
    varias('En la integral definida se puede afirmar:',
           ['*Su resultado depende de los límites de integración.', 'Los límites de integración son números enteros.', 'Obtenemos el área debajo de la curva en todo el dominio de la función.',
            'No obtenemos un resultado numérico.', 'No resulta de aplicación la regla de Barrow.'],
           I() + ' f(x)dx = F(b) − F(a): depende de a y de b (que pueden ser cualquier real), da un número y se calcula con Barrow. El área es entre a y b, no en todo el dominio.',
           mal='En el banco aparece marcada también la b, con un «ojo»: los límites no tienen por qué ser enteros.'),
    vf('El teorema del valor medio del cálculo integral determina que la integral definida de una función en un intervalo [a; b] es igual al área de un rectángulo de altura mínima y de base la amplitud de dicho intervalo.', False,
       'El rectángulo tiene altura f(ε), un valor intermedio entre el mínimo m y el máximo M: ' + I() + ' f(x)dx = f(ε)·(b − a). Con la altura mínima el área queda menor o igual.'),
    una('Considerando el teorema del valor medio del cálculo integral: el rectángulo de altura m y base b − a…', marcar(RECT, RECT[0]),
        'm es el mínimo de f en [a; b]: el rectángulo queda debajo de la curva, así que m·(b − a) ≤ ' + I() + ' f(x)dx.', img='tvm'),
    una('Considerando el teorema del valor medio del cálculo integral: el rectángulo de altura f(ε) y base b − a…', marcar(RECT, RECT[1]),
        'Es lo que dice el teorema: existe ε en [a; b] con ' + I() + ' f(x)dx = f(ε)·(b − a).', img='tvm'),
    una('Considerando el teorema del valor medio del cálculo integral: el rectángulo de altura M y base b − a…', marcar(RECT, RECT[2]),
        'M es el máximo: el rectángulo cubre a la curva, así que ' + I() + ' f(x)dx ≤ M·(b − a).', img='tvm'),
    numerica('Área = ' + I() + ' f(x)·dx = (b − a)·f(ε). Para la función f(x) = x + 3 en el intervalo [−2; 2], ¿cuánto vale f(ε)?',
             'f(ε) = <span class="resp">3</span>',
             I('−2', '2') + ' (x + 3)dx = [x²/2 + 3x] entre −2 y 2 = (2 + 6) − (2 − 6) = 12. Como b − a = 4: f(ε) = 12/4 = 3 (y ε = 0).'),
    una('La función integral se define como:',
        ['La derivada de la función integral, que se define manteniendo el extremo superior fijo y haciendo variable el extremo inferior, al que llamamos con la variable x, y a la variable de la función la llamamos t, es igual al integrando.',
         'La derivada de la función integral, definida por sus extremos, a los que designamos como a y b, y a la variable de la función la llamamos x, es el producto del valor medio de la función f(ε) por la amplitud del intervalo (b − a).',
         'La derivada de la función integral, definida por sus extremos, a los que designamos como a y b, y a la variable de la función la llamamos x, es igual al integrando.',
         '*La derivada de la función integral, que se define manteniendo el extremo inferior fijo y haciendo variable el extremo superior, al que llamamos con la variable x, y a la variable de la función la llamamos t, es igual al integrando.',
         'La derivada de la función integral, que se define manteniendo el extremo superior fijo y haciendo variable el extremo inferior, al que llamamos con la variable x, y a la variable de la función la llamamos t, es igual al producto del valor medio de la función f(ε) por la amplitud del intervalo (b − a).'],
        'F(x) = ' + I('a', 'x') + ' f(t)dt: el extremo inferior queda fijo y el superior es la variable x (por eso adentro se usa t). Por el teorema fundamental, F′(x) = f(x), el integrando.'),
    vf('El teorema fundamental del cálculo integral enuncia que: si f(x) es una función continua y g(x) = ' + I('a', 'x') + ' f(t)dt, se verifica que la derivada de la función integral es igual al integrando.', True,
       'Es el teorema fundamental: g′(x) = f(x). De ahí sale la regla de Barrow.'),
    una('¿Cuál de las siguientes expresiones corresponde a la regla de Barrow?',
        ['*' + I() + ' f(t)dt = F(b) − F(a)', I('a', 'a') + ' f(t)dt = F(a) − F(b)', I() + ' f(t)dx = F(b) − F(a)', I() + ' f(t)dt = F(a) − F(b)'],
        'Con F primitiva de f: ' + I() + ' f(t)dt = F(b) − F(a), el superior menos el inferior, y con el diferencial de la variable de integración (dt).'),
    una('Considerando la regla de Barrow, ¿cuál es el área que se calcula en la gráfica presentada?',
        ['Ninguna opción es correcta.', 'Corresponde al área limitada por la función continua positiva y = f(x), por el eje «y» y las rectas x = a y x = b.',
         'Corresponde al área limitada por la función continua y negativa y = f(x), y las rectas x = a y x = b.',
         'Corresponde al área limitada por la función continua positiva y = f(x), y las rectas x = a y x = b.',
         '*Corresponde al área limitada por la función continua positiva y = f(x), por el eje x y las rectas x = a y x = b.'],
        'f continua y positiva entre a y b: la integral es el área entre la curva, el eje x y las rectas x = a y x = b. Sin el eje x la figura no queda cerrada.', img='barrow'),
    varias('Para calcular el área entre dos curvas:',
           ['Es necesario calcular los límites de integración.', 'Los límites de integración son siempre las raíces de los gráficos de las funciones.',
            'Los límites de integración dependen de las ordenadas al origen de las funciones.', '*Se deben sumar los valores que resultan de la aplicación de la regla de Barrow.',
            '*El valor resultante siempre es positivo.'],
           'Se integra la diferencia (la de arriba menos la de abajo) en cada tramo y se suman los resultados de aplicar Barrow; así el área siempre da positiva. Los límites no son las raíces de cada función ni dependen de las ordenadas al origen: son los puntos de corte o las rectas que da el problema.',
           mal='La a parece cierta (muchas veces hay que buscar los cortes), pero en las tres capturas del banco las marcadas son la d y la e.'),
    una('Dada la función del gráfico, determiná el área sombreada:',
        ['A = ' + I('−1', '0') + ' f(x)dx + ' + I('0', '1') + ' f(x)dx + ' + I('1', '1,5') + ' f(x)dx', 'Ninguna opción es correcta.',
         '*A = |' + I('−1', '0') + ' f(x)dx| + ' + I('0', '1') + ' f(x)dx + |' + I('1', '1,5') + ' f(x)dx|', 'A = ' + I('−1', '1,5') + ' f(x)dx',
         'A = |' + I('−1', '1,5') + ' f(x)dx|'],
        'Donde f es negativa la integral da negativa: hay que tomar el valor absoluto de esos tramos ([−1; 0] y [1; 1,5]) y sumarlos al positivo. Integrar de −1 a 1,5 de una vez restaría las áreas.', img='area-signos'),
    vf('En el gráfico, el área de la función que se encuentra sombreada es igual a la suma de las áreas A1 + A2 + A3.', True,
       'El área total es la suma de las áreas de cada parte, todas positivas, estén a la derecha o a la izquierda del eje.', img='areas-y'),
]))

S.append(('Integrales impropias', 'Tipos y qué pasa con el límite', [
    una('¿En qué caso estamos en presencia de una integral impropia tipo I?',
        ['Ninguna opción es correcta.', 'Cuando la integral a calcular no presenta los extremos de integración.', '*Cuando el intervalo de integración es infinito.',
         'Cuando los extremos de integración son finitos.'],
        'Tipo I: algún límite de integración es infinito (de a a ∞, o de −∞ a b). Tipo II: el intervalo es finito pero la función no está acotada (tiene una discontinuidad infinita).'),
    una('¿En qué caso estamos en presencia de una integral impropia?',
        ['La función es acotada.', '*La función es no acotada o tiene una discontinuidad infinita.', 'Ninguna opción es correcta.', 'Ambos límites de integración son finitos.'],
        'Es impropia si el intervalo es infinito (tipo I) o si la función no está acotada en él (tipo II, discontinuidad infinita). De las opciones, la b.'),
    vf('La función f(x) de una integral impropia debe estar definida y acotada en un intervalo cerrado [a; b].', False,
       'Al revés: es impropia justamente cuando el intervalo no es acotado o la función no está acotada en él. Definida y acotada en [a; b] es una integral definida común.'),
    una('Los posibles resultados del cálculo de integrales impropias: si el límite es infinito, en cuyo caso…',
        ['La integral converge', 'La integral oscila', '*La integral diverge', 'Ninguna opción es correcta'],
        'Se calcula como un límite: si da infinito, la integral diverge.'),
    una('Los posibles resultados del cálculo de integrales impropias: si el límite no existe, en cuyo caso…',
        ['La integral converge', '*La integral oscila', 'La integral diverge', 'Ninguna opción es correcta'],
        'Si el límite no existe (por ejemplo, va y viene como el seno), se dice que la integral oscila.'),
    una('Los posibles resultados del cálculo de integrales impropias: si el límite es un número finito, en cuyo caso…',
        ['*La integral converge', 'La integral oscila', 'La integral diverge', 'Ninguna opción es correcta'],
        'Límite finito: la integral converge, y su valor es ese número.'),
    vf('Si el resultado de resolver una integral impropia, luego de aplicar el correspondiente límite, es infinito, entonces se dirá que la integral impropia es convergente.', False,
       'Si el límite da infinito, la integral diverge. Converge solo si da un número finito.', conf=True),
]))

APLIC = ['La longitud de arco', 'El área de un cuerpo de revolución en torno al eje x', 'El área de un cuerpo de revolución en torno al eje y', 'El volumen de un cuerpo de revolución']
APROX = ['El volumen de un sólido de revolución', 'El área lateral de un cuerpo de revolución', 'La longitud de arco']
METOD = ['Una parábola de grado dos', 'Tronco de cono', 'Trapecios rectangulares', 'Rectángulos inferiores y superiores', 'Un polinomio de grado superior']
S.append(('Aplicaciones de la integral', 'Volumen, superficie, longitud de arco, centro de gravedad e integración aproximada', [
    varias('La siguiente expresión: y<sub>g</sub> = ' + I() + ' y²·dx / (2A) se utiliza:',
           ['Para calcular un área entre dos curvas.', 'Para calcular la segunda coordenada de cualquier punto.',
            '*Para calcular la ubicación del centro de gravedad de una figura plana.', 'Para determinar un área.', 'Para determinar un volumen.'],
           'Es la ordenada del centro de gravedad de una figura plana: el momento estático respecto del eje x dividido por el área.'),
    varias('La siguiente expresión: π·' + I() + ' f²(x)·dx = π·' + I() + ' y²·dx',
           ['Se utiliza para calcular el área de la superficie lateral de un sólido de revolución.', '*Se utiliza para calcular el volumen de un sólido de revolución.',
            'Se utiliza para calcular el momento estático de un área.', 'Ninguna es correcta.'],
           'Se suman discos de radio f(x) y espesor dx: es el volumen al girar la curva alrededor del eje x.'),
    una('Dada la función y = f(x), el volumen del sólido de revolución al girar la función alrededor del eje x en el intervalo [a; b] es:',
        ['π·' + I() + ' f(x)·√(1 + (f′(x))²)·dx', I() + ' f(x)·√(1 + (f′(x))²)·dx', 'Ninguna de las opciones es correcta.', '*π·' + I() + ' [f(x)]²·dx',
         I() + ' √(1 + (f′(x))²)·dx', 'π²·' + I() + ' f(x)·dx', '2π·' + I() + ' f(x)·√(1 + (f′(x))²)·dx'],
        'V = π·' + I() + ' [f(x)]²dx (discos). La g es el área de la superficie de revolución y la e, la longitud de arco.',
        mal='En la captura del banco el alumno eligió la g y el campus la marcó mal.'),
    una('¿Cuál de las siguientes expresiones corresponde a una aplicación de la integración definida?',
        ['L = ' + I() + ' √(1 + f′(x))·dx', 'L = ' + I() + ' √(1 + f²(x))·dx', 'L = ' + I() + ' √(1 + f″(x))·dx', '*Ninguna es correcta.'],
        'La longitud de arco es L = ' + I() + ' √(1 + [f′(x)]²)dx: lo que va al cuadrado es la derivada. Ninguna de las tres lo tiene así.'),
    una('¿Qué se calcula con la fórmula S = ' + I() + ' √(1 + [f′(x)]²)·dx?', marcar(APLIC, APLIC[0]), 'Es la longitud de arco de la curva entre a y b.', conf=True),
    una('¿Qué se calcula con la fórmula S = 2π·' + I() + ' f(x)·√(1 + [f′(x)]²)·dx?', marcar(APLIC, APLIC[1]),
        'El radio de giro es f(x), la distancia al eje x: es el área de la superficie de revolución alrededor del eje x.', conf=True),
    una('¿Qué se calcula con la fórmula S = 2π·' + I() + ' x·√(1 + [f′(x)]²)·dx?', marcar(APLIC, APLIC[2]),
        'Ahora el radio de giro es x, la distancia al eje y: superficie de revolución alrededor del eje y.', conf=True),
    una('¿Qué se calcula con la fórmula V = π·' + I() + ' [f(x)]²·dx?', marcar(APLIC, APLIC[3]), 'Discos de radio f(x): el volumen del cuerpo de revolución.', conf=True),
    una('En las aplicaciones de la integral definida se usan distintos recursos para aproximar. La fórmula del área del tronco de cono se utiliza para aproximar:',
        marcar(APROX, APROX[1]), 'Cada tramo de la curva, al girar, barre la superficie de un tronco de cono: se suman para el área lateral.',
        mal='En el banco esta y la del cilindro están cruzadas.'),
    una('En las aplicaciones de la integral definida se usan distintos recursos para aproximar. La fórmula del cilindro se utiliza para aproximar:',
        marcar(APROX, APROX[0]), 'Cada rebanada de espesor dx es un cilindro (un disco) de radio f(x): se suman para el volumen.', mal='En el banco esta y la del tronco de cono están cruzadas.'),
    una('En las aplicaciones de la integral definida se usan distintos recursos para aproximar. La línea quebrada inscripta se utiliza para aproximar:',
        marcar(APROX, APROX[2]), 'Se aproxima la curva con segmentos y se suman sus largos: en el límite da la longitud de arco.'),
    varias('Por medio de la integral definida se puede obtener:',
           ['*El volumen de un tronco de cono.', 'La superficie de un triángulo.', '*La superficie lateral de un cilindro.', 'La longitud de una recta.',
            '*La longitud de cualquier curva.'],
           'Son las tres aplicaciones que se ven: el volumen de un sólido de revolución (un tronco de cono lo es), la superficie lateral de revolución (la del cilindro) y la longitud de arco (de cualquier curva).',
           mal='Es la respuesta que marcó un alumno y no está confirmada: el área de un triángulo también se puede sacar con una integral.'),
    una('¿Qué recurso utiliza el método de los trapecios para aproximar el valor buscado?', marcar(METOD, METOD[2]),
        'Une los puntos de la curva con segmentos: cada franja es un trapecio rectangular.'),
    una('¿Qué recurso utiliza el método de los rectángulos para aproximar el valor buscado?', marcar(METOD, METOD[3]),
        'Cada franja se aproxima con un rectángulo, por debajo (inferiores) o por arriba (superiores) de la curva.'),
    una('¿Qué recurso utiliza el método de Simpson para aproximar el valor buscado?', marcar(METOD, METOD[0]),
        'Simpson aproxima cada par de franjas con una parábola (un polinomio de grado dos), por eso pide un número par de intervalos.',
        mal='En el banco figura «un polinomio de grado superior».'),
    una('La función f(x) es cóncava hacia arriba en el intervalo [0, 2] y la función g(x) es cóncava hacia abajo en [0, 2]. Aplicando el método de los trapecios con n = 4, se pretende calcular el área sombreada:',
        ['No se puede aplicar ese método de integración gráfica.', 'La integral de f(x) arroja un valor menor al real y la integral de g(x) un valor mayor al real.',
         '*La integral de f(x) arroja un valor mayor al real y la integral de g(x) un valor menor al real.'],
        'Los trapecios unen los puntos con cuerdas. Si la curva es cóncava hacia arriba, las cuerdas quedan por encima y el método da de más; si es cóncava hacia abajo, quedan por debajo y da de menos.',
        mal='En el banco figura marcada la a («no se puede aplicar»), pero el método de los trapecios sirve para cualquier función continua en [0; 2].', img='trapecios'),
]))


# ───────────────────────── Quiz ─────────────────────────
def armar_quiz():
    secciones = [dict(titulo=t, preguntas=ps) for t, _, ps in S]
    return dict(titulo='AM1 · Final: multiple choice',
                descripcion='El banco de preguntas del multiple choice del final (el examen de 15 minutos que se aprueba antes del práctico), con la respuesta revisada y el porqué.',
                secciones=secciones)


def guardar_graficos():
    os.makedirs(IMG, exist_ok=True)
    usados = {q['img'].split('am1-')[1][:-4] for _, _, ps in S for q in ps if q.get('img')}
    for k in sorted(usados):
        with open(os.path.join(IMG, f'am1-{k}.svg'), 'w', encoding='utf-8') as f:
            f.write(am1_graficos.GRAFICOS[k]())
    return usados


# ───────────────────────── PDF (formato de los otros bancos) ─────────────────────────
CSS = """
@page { size: A4; margin: 14mm 14mm 16mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, 'DejaVu Sans', sans-serif; font-size: 9.6pt; color: #1e293b; margin: 0; line-height: 1.45; }
.cab { background: linear-gradient(120deg, #1e3a5f, #0f766e); color: #fff; border-radius: 10pt; padding: 16pt 18pt 14pt; }
.cab small { display: block; font-size: 8pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; opacity: .85; }
.cab h1 { font-size: 22pt; font-weight: 800; margin: 4pt 0 3pt; }
.cab p { margin: 0 0 9pt; font-size: 10.5pt; opacity: .92; }
.chip { display: inline-block; font-size: 7.6pt; font-weight: 600; background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.3); border-radius: 9pt; padding: 2pt 8pt; margin-right: 4pt; }
.intro { background: #ccfbf1; border: 1px solid #99f6e4; border-radius: 8pt; padding: 9pt 12pt; margin: 10pt 0 6pt; }
.intro b.t { display: block; color: #115e59; font-size: 10pt; margin-bottom: 2pt; }
.intro p { margin: 0 0 4pt; }
.intro .tip { font-size: 8.2pt; color: #334155; margin: 0; }
.indice { break-inside: avoid; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8pt; padding: 8pt 12pt; margin: 6pt 0 10pt; columns: 2; font-size: 8.8pt; }
.indice b.t { display: block; color: #1e3a5f; font-size: 10pt; margin-bottom: 3pt; column-span: all; }
.indice div { break-inside: avoid; padding: 1pt 0; }
h2 { break-after: avoid; background: #1e3a5f; color: #fff; font-size: 11pt; font-weight: 700; border-radius: 6pt; padding: 5pt 10pt; margin: 12pt 0 8pt; }
.q { display: grid; grid-template-columns: 76pt 1fr; gap: 8pt; break-inside: avoid; margin-bottom: 9pt; }
.lado { border: 1px solid #e2e8f0; border-radius: 6pt; padding: 6pt 7pt; align-self: start; font-size: 7.8pt; color: #64748b; }
.lado b { display: block; color: #0f172a; font-size: 9.6pt; }
.lado .tipo { padding-bottom: 5pt; border-bottom: 1px solid #e2e8f0; margin-bottom: 5pt; }
.lado .conf { display: inline-block; margin-top: 3pt; background: #dcfce7; color: #15803d; font-weight: 700; border-radius: 6pt; padding: 1pt 6pt; }
.form { background: #e8f1f4; border-radius: 6pt; padding: 7pt 10pt 6pt; }
.en { font-size: 10.2pt; margin-bottom: 3pt; }
.fig { display: block; max-width: 72%; max-height: 62mm; margin: 4pt 0 6pt; border: 1px solid #cbd5e1; border-radius: 5pt; }
.sel { font-size: 7.8pt; color: #475569; margin-bottom: 3pt; }
.op { display: flex; gap: 5pt; padding: 2pt 5pt; border-radius: 4pt; font-size: 9.4pt; }
.op.ok { background: #d1fae5; }
.op .m { width: 11pt; flex: none; color: #64748b; }
.op.ok .m, .op .v { color: #15803d; }
.rc { background: #fdf0dc; border-radius: 6pt; padding: 6pt 10pt; margin-top: 5pt; font-size: 8.6pt; color: #7c4a03; }
.pq { background: #f0fdfa; border-left: 2.5pt solid #0f766e; border-radius: 0 6pt 6pt 0; padding: 6pt 10pt; margin-top: 5pt; font-size: 8.6pt; }
.pq b.t { color: #115e59; }
.ojo { background: #fef2f2; border-radius: 6pt; padding: 5pt 10pt; margin-top: 4pt; font-size: 8.4pt; }
sub, sup { font-size: .72em; line-height: 0; }
"""
LETRAS = 'abcdefgh'


def sin_html(t):
    return html.unescape(re.sub(r'<[^>]+>', '', t))


def pregunta_html(p, n):
    if p.get('vf'): tipo = 'Verdadero o falso'
    else: tipo = {'num': 'Respuesta numérica', 'varias': 'Varias respuestas'}.get(p['tipo'], 'Una respuesta')
    conf = '<span class="conf">✓ Confirmada</span>' if 'confirmada' in p['fuente'] else ''
    cuerpo = f'<div class="en">{p["en"]}</div>'
    if p.get('img'): cuerpo += f'<img class="fig" src="file://{os.path.join(RAIZ, p["img"])}">'
    if p['tipo'] == 'num':
        rc = 'La respuesta correcta es: ' + sin_html(p['num'])
    else:
        varias_ = p['tipo'] == 'varias'
        cuerpo += f'<div class="sel">{"Seleccione una o más de una:" if varias_ else "Seleccione una:"}</div>'
        for i, (o, v) in enumerate(p['op']):
            marca = ('☑' if v else '☐') if varias_ else ('◉' if v else '○')
            letra = '' if p.get('vf') else f'{LETRAS[i]}. '
            cuerpo += f'<div class="op{" ok" if v else ""}"><span class="m">{marca}</span><span>{letra}{o}{" <span class=v>✓</span>" if v else ""}</span></div>'
        ok = [sin_html(o).rstrip('.') for o, v in p['op'] if v]
        rc = html.escape(f'La respuesta correcta es: {ok[0]}' if len(ok) == 1 else 'Las respuestas correctas son: ' + ', '.join(ok))
    return (f'<div class="q"><div class="lado"><b>Pregunta {n}</b><div class="tipo">{tipo}</div>{conf}</div>'
            f'<div><div class="form">{cuerpo}</div><div class="rc">{rc}</div><div class="pq"><b class="t">Por qué:</b> {p["ex"]}</div>'
            + (f'<div class="ojo"><b>Ojo:</b> {p["mal"]}</div>' if p.get('mal') else '') + '</div></div>')


def documento(q):
    todas = [p for s in q['secciones'] for p in s['preguntas']]
    conf = sum(1 for p in todas if 'confirmada' in p['fuente'])
    corregidas = sum(1 for p in todas if p.get('mal'))
    indice = ''.join(f'<div>{i} · {html.escape(s["titulo"])} <span style="color:#64748b">({len(s["preguntas"])})</span></div>' for i, s in enumerate(q['secciones'], 1))
    h = f"""<div class="cab"><small>Análisis Matemático 1 · Final</small><h1>Banco del multiple choice</h1>
      <p>Las preguntas del cuestionario previo al final, como en el campus, con la respuesta revisada y por qué</p>
      <span class="chip">{len(todas)} preguntas</span><span class="chip">{conf} confirmadas en el campus</span><span class="chip">{corregidas} con un «Ojo»</span></div>
    <div class="intro"><b class="t">Cómo usar este banco</b>
      <p>El final empieza con un <b>multiple choice de 15 minutos</b>; si lo aprobás, pasás al práctico (salvo que hayas promocionado) y después al teórico. Acá están las preguntas que circulan de ese cuestionario, agrupadas por tema y sin repetir. Las opciones van como en el campus, con las correctas en verde, la respuesta como la muestra el campus y una explicación corta.</p>
      <p>Cada respuesta se revisó con la teoría o con la cuenta. Cuando la opción marcada en el banco original estaba mal, acá va la correcta y un recuadro <b>«Ojo»</b> que cuenta qué figuraba. Las preguntas de «emparejar» (un desplegable por renglón) van de a un renglón por pregunta, y los gráficos están redibujados.</p>
      <p class="tip">Tip: tapá las opciones en verde y respondé primero. Para practicar con corrección al instante, está el quiz en la página de la materia (Final · Práctica).</p></div>
    <div class="indice"><b class="t">Temas</b>{indice}</div>"""
    n = 0
    for i, s in enumerate(q['secciones'], 1):
        h += f'<h2>{i} · {html.escape(s["titulo"])}</h2>'
        for p in s['preguntas']:
            n += 1
            h += pregunta_html(p, n)
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>', n


def armar_pdf(q):
    import pymupdf
    chromium = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium')) if c and os.path.exists(c)), None)
    if not chromium:
        import glob
        chromium = next(iter(sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux/chrome'))), None)
    if not chromium: raise SystemExit('No encuentro Chromium (poné su ruta en la variable CHROMIUM).')
    doc, n = documento(q)
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'banco.html'); open(h, 'w', encoding='utf-8').write(doc)
        crudo = os.path.join(tmp, 'banco.pdf')
        subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
        d = pymupdf.open(crudo)
        for i, pag in enumerate(d):
            r = pag.rect
            pag.insert_text((40, r.height - 22), 'Análisis Matemático 1 · Banco del multiple choice del final', fontsize=6.5, color=(.39, .45, .55))
            t = f'{i + 1} / {len(d)}'
            pag.insert_text((r.width - 40 - pymupdf.get_text_length(t, fontsize=6.5), r.height - 22), t, fontsize=6.5, color=(.39, .45, .55))
        d.set_metadata({'title': 'AM1 · Banco del multiple choice del final', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        d.del_xml_metadata()
        d.save(PDF, garbage=4, deflate=True)
        print(os.path.relpath(PDF, RAIZ), len(d), 'páginas,', n, 'preguntas')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, el PDF del banco')
    a = ap.parse_args()
    q = armar_quiz()
    usados = guardar_graficos()
    with open(QUIZ, 'w', encoding='utf-8') as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
    total = sum(len(s['preguntas']) for s in q['secciones'])
    print(os.path.relpath(QUIZ, RAIZ), total, 'preguntas en', len(q['secciones']), 'temas,', len(usados), 'gráficos')
    for s in q['secciones']: print(' ', len(s['preguntas']), s['titulo'])
    if a.pdf: armar_pdf(q)


if __name__ == '__main__':
    main()
