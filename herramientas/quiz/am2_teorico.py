#!/usr/bin/env python3
"""Análisis Matemático II (AM2): el quiz del teórico de cada parcial (opción múltiple, como en el aula virtual) y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/am2-1er-parcial.json   El teórico del 1º parcial (derivadas, gradiente, diferenciabilidad, compuestas, implícitas, extremos…).
- quiz/am2-2do-parcial.json   El teórico del 2º parcial (integrales múltiples, curvilíneas y de superficie, campos vectoriales, EDO).
- quiz/am2-final.json         Las dos cosas juntas.
- material/analisis-matematico-2/p1/teorico/banco-de-preguntas.pdf y p2/teorico/banco-de-preguntas.pdf.

De dónde sale: el «gran banco» de revisiones del 2º parcial teórico y práctico del campus (2020, unos cuarenta intentos), la revisión
del 2º parcial teórico 2024 y el banco de capturas del 1º parcial teórico. No se publican las capturas ni las revisiones: acá van
transcriptas, una vez cada pregunta, con las fórmulas escritas. La respuesta es la que dio por buena el campus (se ve en los intentos
correctos); cuando ningún intento la acertó, va la que dice la teoría del apunte, y el porqué lo cuenta.

Desde la raíz:
  python3 herramientas/quiz/am2_teorico.py           (los tres quiz)
  python3 herramientas/quiz/am2_teorico.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'analisis-matematico-2')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import varias, vf, escribir  # noqa: E402

GB = '2º parcial teórico · campus 2020'
GBP = '2º parcial práctico · campus 2020-2021'
REV = '2º parcial teórico · campus 2024'
B1 = '1º parcial teórico · campus'


def una(en, ops, ex, f, **k):
    """como la de ACO (mezcla fija por enunciado), pero «Todas…» y «Ninguna…» quedan al final"""
    fin = [o for o in ops if o.lstrip('*').lower().startswith(('todas las', 'ninguna', 'ninguno', 'todas son'))]
    q = aco.una(en, [o for o in ops if o not in fin], ex, f, **k)
    q['op'] += aco._ops(fin)
    return q


def I(*partes):
    """integral con límites: I(('a','b'), ('c','d')) → ∫ₐᵇ∫꜀ᵈ"""
    return ''.join(f'∫<sub>{a}</sub><sup>{b}</sup>' if a or b else '∫' for a, b in partes)


def F(n, d): return f'<span class="qf"><span>{n}</span><span>{d}</span></span>'


# ───────────────────────── 2º parcial ─────────────────────────
MULT = [  # Integrales múltiples
    una('Cuando se requiere conocer el volumen de un cuerpo limitado superiormente por z = φ₁(x; y) e inferiormente por z = φ₂(x; y), ¿cuál es el cálculo correcto?',
        ['∬<sub>R</sub> [φ₁(x; y) + φ₂(x; y)] dy dx', '∬<sub>R</sub> [φ₂(x; y) − φ₁(x; y)] dy dx', '∬<sub>R</sub> [φ₂(x; y) · φ₁(x; y)] dy dx', '*∬<sub>R</sub> [φ₁(x; y) − φ₂(x; y)] dy dx'],
        'El volumen entre dos superficies es la integral de «techo menos piso»: φ₁ (arriba) menos φ₂ (abajo).', GB),
    una('¿En qué caso aplicaría el teorema de la partición de dominios?',
        ['*Cuando el dominio es regular, pero alguno de los límites de integración no puede expresarse con una sola expresión algebraica',
         'Cuando es un dominio irregular, pero al trazar rectas paralelas a un eje coordenado solo corta a su frontera en dos puntos', 'Cuando el dominio es regular',
         'Si toda recta paralela al eje x, que pasa por un punto interior del dominio, corta a su frontera en solo dos puntos',
         'Si toda recta paralela al eje y, que pasa por un punto interior del dominio, corta a su frontera en solo dos puntos'],
        'Se parte el dominio en pedazos cuando un borde cambia de fórmula a mitad de camino (por ejemplo, abajo una recta y después una parábola). Las que hablan de rectas paralelas a un eje que cortan la frontera en solo dos puntos son la definición de dominio regular.', GB),
    una('Si un dominio D está dividido en dos dominios parciales D₁ y D₂ sin puntos interiores comunes y f(x; y) es continua en todo D, la integral doble de f sobre D es la suma de las integrales sobre D₁ y D₂. Esta propiedad se aplica cuando:',
        ['D = D₁ ∪ D₂ sin que D₁ y D₂ tengan puntos interiores comunes', 'Alguno de los límites de integración no puede expresarse con una sola expresión algebraica', 'El dominio D no es regular', '*Todas las opciones son correctas'],
        'Es la propiedad de aditividad respecto del dominio: vale siempre que los pedazos no se superpongan, y se usa justamente cuando un borde cambia de fórmula o el dominio no es regular.', GB),
    una('En la integral triple I = ∫<sub>a</sub><sup>b</sup> [ ∫<sub>φ₁(x)</sub><sup>φ₂(x)</sup> [ ∫<sub>γ₁(x)</sub><sup>γ₂(x)</sup> f(x; y; z) dz ] dy ] dx, cuando se resuelve la integral del corchete de adentro (en z), se obtiene:',
        ['Una función de x y z', 'Una función de x, y, z', 'Una función de y y z', '*Una función de x e y'],
        'Al integrar en z y reemplazar los límites (que dependen de x), la z desaparece: queda una función de x e y, que después se integra en y y en x.', GB),
]

CURV = [  # Integrales curvilíneas y de superficie, Green, Stokes y divergencia
    una('El teorema de Green establece que, dado el campo vectorial S(x; y) = R(x; y) î + T(x; y) ĵ, se cumple:',
        ['∮<sub>C</sub> R dx + T dy = ∬<sub>D</sub> (∂²T/∂x² − ∂²R/∂y²) dx dy', '*∮<sub>C</sub> R dx + T dy = ∬<sub>D</sub> (∂T/∂x − ∂R/∂y) dx dy', '∮<sub>C</sub> R dx + T dy = ∬<sub>D</sub> (∂T/∂x + ∂R/∂y) dx dy'],
        'Green: la circulación sobre la curva cerrada C es la integral doble, sobre el recinto que encierra, de ∂T/∂x − ∂R/∂y (derivada de la segunda componente respecto de x menos la de la primera respecto de y).', GB + ' y ' + REV),
    una('La integral curvilínea representa SIEMPRE:',
        ['*La sumatoria de los productos escalares entre el vector que da el campo en cada punto y el vector de dirección, a lo largo de la trayectoria dada', 'La longitud de la trayectoria a través del campo vectorial',
         'El trabajo realizado por un objeto que se mueve a lo largo de una trayectoria'],
        '∫<sub>C</sub> F · dr suma los productos escalares F · dr a lo largo de la curva. Que sea un trabajo es una interpretación física (cuando F es una fuerza), no lo que representa siempre.', GB),
    una('Si P y Q son funciones continuas y con derivadas parciales continuas en un dominio D, la integral curvilínea ∫<sub>A</sub><sup>B</sup> P dx + Q dy:',
        ['*No depende de la trayectoria si F = P î + Q ĵ es un campo vectorial conservativo', 'No depende de la trayectoria si P′<sub>x</sub> = Q′<sub>y</sub>', 'Depende de la trayectoria si F = P î + Q ĵ es un campo vectorial conservativo', 'No depende de la trayectoria de A a B'],
        'Si el campo es conservativo (es el gradiente de una función potencial) la integral solo depende de los extremos A y B. La condición es P′<sub>y</sub> = Q′<sub>x</sub>, no P′<sub>x</sub> = Q′<sub>y</sub>.', GB),
    una('¿Cómo debe ser un campo escalar para que la integral de línea de su gradiente sea independiente de la trayectoria?',
        ['Derivable sin continuidad en un conjunto abierto y conexo', 'No derivable y con continuidad en un conjunto abierto y conexo', '*Derivable con continuidad en un conjunto abierto y conexo',
         'Con continuidad en un conjunto cerrado y simplemente conexo', 'Derivable con continuidad en un conjunto abierto y no conexo'],
        'Si φ es derivable con continuidad en un abierto conexo, ∫ ∇φ · dr = φ(B) − φ(A): solo depende de los extremos (segundo teorema fundamental para integrales de línea).', GB),
    una('¿Qué establece el teorema de Stokes?',
        ['Relaciona la integral de superficie sobre una superficie ϑ con la integral del rotor de la función', '*Relaciona la integral curvilínea a lo largo de una curva λ con la integral de superficie sobre una superficie ϑ cuya frontera es la curva λ',
         'Relaciona la integral curvilínea a lo largo de una curva λ con la fórmula de Green'],
        'Stokes: la circulación de F sobre la curva borde λ es igual al flujo del rotor de F a través de cualquier superficie ϑ que tenga a λ como frontera (Green es el caso plano).', GB),
]

CAMPOS = [  # Campos, operadores y funciones vectoriales
    una('La matriz DF = (∂f/∂x₁, ∂f/∂x₂, ∂f/∂x₃, …, ∂f/∂xₙ) representa:', ['La matriz jacobiana de una función vectorial', '*La matriz jacobiana de un campo escalar', 'La matriz jacobiana de un campo vectorial'],
        'Un campo escalar f: Rⁿ → R tiene una sola componente: su jacobiana es una fila con las n derivadas parciales (el gradiente).', GB),
    una('La matriz DF = [df₁/dx, df₂/dx, df₃/dx, …, dfₘ/dx] (una columna) representa:', ['La matriz jacobiana de un campo escalar', 'La matriz jacobiana de un campo vectorial', '*La matriz jacobiana de una función vectorial'],
        'Es una función vectorial F: R → Rᵐ (una sola variable x y m componentes): su jacobiana es la columna con la derivada de cada componente. La de un campo vectorial (Rⁿ → Rᵐ) tiene m filas y n columnas.', GB),
    una('Dado un campo vectorial F = P î + Q ĵ + R k̂, su rotor:',
        ['Es una magnitud escalar que representa la proporción por unidad de volumen en la que un fluido circula por un punto', 'Es una magnitud escalar que representa a un ente físico que se genera en el interior de cierta región',
         'Es una magnitud vectorial que representa la velocidad de un fluido en un punto, es decir la proporción en que este es introducido o sustraído del punto', '*Es una magnitud vectorial que mide la velocidad angular en cada punto del campo vectorial F'],
        'rot F = ∇ × F es un vector y mide cuánto «gira» el campo en cada punto (velocidad angular). La divergencia, en cambio, es escalar y mide cuánto sale o entra (fuentes y sumideros).', GB),
]

EDO1 = [  # EDO de primer orden
    una('En una ecuación diferencial exacta P(x; y) dx + Q(x; y) dy = 0, las soluciones son:', ['Superficies de nivel de la función', 'Solución particular a la ecuación de otro tipo', '*Curvas de nivel de la función z = f(x; y)'],
        'Si la ecuación es exacta, P dx + Q dy es el diferencial total de una f(x; y); dz = 0 dice que f es constante: las soluciones son f(x; y) = C, las curvas de nivel.', GB),
]

MULT += [
    una('¿Cuál de los siguientes enunciados NO es una propiedad de las integrales triples?',
        ['∭<sub>R</sub> [f + g] dx dy dz = ∭<sub>R</sub> f dx dy dz + ∭<sub>R</sub> g dx dy dz', '∭<sub>R</sub> f dx dy dz = ∭<sub>R₁</sub> f dx dy dz + ∭<sub>R₂</sub> f dx dy dz (R partido en R₁ y R₂)',
         '*∭<sub>R</sub> [f · g] dx dy dz = ∭<sub>R</sub> f dx dy dz · ∭<sub>R</sub> g dx dy dz', '∭<sub>R</sub> c·f dx dy dz = c·∭<sub>R</sub> f dx dy dz, con c constante'],
        'La integral es lineal (suma y constante) y aditiva respecto de la región, pero la integral de un producto no es el producto de las integrales.', GB),
    una('¿Cuál de las siguientes NO es una propiedad de las integrales dobles?',
        ['Si f₁ ≥ f₂ en todos los puntos del dominio, entonces ∬ f₁ ≥ ∬ f₂', '*∬<sub>R</sub> c·f(x; y) dy dx = c·∬<sub>R</sub> f(c·x; c·y) dy dx', '∬<sub>R</sub> [f + g] dy dx = ∬<sub>R</sub> f dy dx + ∬<sub>R</sub> g dy dx'],
        'La constante sale afuera, pero no se mete adentro de las variables: ∬ c·f = c·∬ f.', GB),
    una('En el cálculo de una integral doble, si la «función piso» es x = f(y; z) = 0, el volumen queda entre:',
        ['La superficie de la función, las superficies laterales y el plano XY de su dominio', '*La superficie de la función, las superficies laterales y el plano YZ de su dominio',
         'La función techo, las superficies laterales y el plano piso z = 0', 'La superficie de la función, las superficies laterales y el plano XZ de su dominio'],
        'Si la función se escribe x = f(y; z), el dominio está en el plano YZ y x = 0 es ese plano: el cuerpo queda entre la superficie y el plano YZ.', GB),
    una('¿Cómo queda formado el jacobiano de la transformación a coordenadas cilíndricas (x = r cos θ, y = r sen θ, z = z)?',
        ['| ∂x/∂r ∂x/∂θ ∂x/∂z ; ∂y/∂r ∂y/∂θ ∂y/∂x ; ∂z/∂r ∂z/∂θ ∂z/∂z |', '| ∂x/∂r ∂x/∂θ ∂x/∂z ; ∂y/∂r ∂y/∂θ ∂y/∂z ; ∂z/∂x ∂z/∂θ ∂z/∂z |', '*| ∂x/∂r ∂x/∂θ ∂x/∂z ; ∂y/∂r ∂y/∂θ ∂y/∂z ; ∂z/∂r ∂z/∂θ ∂z/∂z |'],
        'Cada fila es una de las variables viejas (x, y, z) derivada respecto de cada nueva (r, θ, z). El determinante da r, el factor de dx dy dz = r dr dθ dz.', GB),
]

CURV += [
    vf('El teorema que relaciona las integrales de línea y las integrales dobles es el teorema de Green, y se deben considerar funciones con derivadas parciales continuas en un recinto y su frontera.', True,
       'Green transforma la integral curvilínea sobre la frontera en una doble sobre el recinto; pide P, Q y sus derivadas parciales continuas en el recinto cerrado.', GB),
    una('Si se tiene la función potencial de un campo vectorial conservativo y se quiere calcular el trabajo en una trayectoria desde A hasta B, ¿qué cálculo hay que hacer?',
        ['Una integral curvilínea de la función potencial sobre la trayectoria de A a B', '*Una diferencia de la función potencial entre B y A', 'Una integral doble sobre el dominio de la función potencial', 'Ninguna es correcta'],
        'Si F = ∇φ, W = ∫ F · dr = φ(B) − φ(A): no hace falta parametrizar la trayectoria.', GB),
    una('¿Qué es ∬<sub>ϑ</sub> (P cos α + Q cos β + R cos γ) dϑ?',
        ['*Una integral de superficie: el flujo del campo F = (P; Q; R) a través de la superficie ϑ', 'Una integral curvilínea', 'Una integral triple sobre el volumen encerrado por ϑ'],
        'cos α, cos β y cos γ son los cosenos directores de la normal n: el integrando es F · n, y su integral sobre la superficie es el flujo. Es la integral que aparece en el teorema de la divergencia (Gauss).', GB),
    una('¿Qué significa que en un campo vectorial F el sistema de energías actuantes está en equilibrio?',
        ['La derivada direccional es nula', 'El gradiente de dicho campo es máximo', '*La integral curvilínea cerrada de dicho campo es nula', 'La energía potencial en dos puntos de un mismo plano es diferente', 'La integral curvilínea es dependiente de la trayectoria'],
        'En un campo conservativo el trabajo sobre cualquier curva cerrada es cero: lo que se gana en un tramo se pierde en otro.', GB),
]

CAMPOS += [
    una('¿Qué resulta del producto vectorial del operador nabla y un campo vectorial F(x, y, z) = P î + Q ĵ + R k̂?', ['*El vector rotor', 'El gradiente de la función', 'El vector divergencia'],
        '∇ × F es el rotor. El producto escalar ∇ · F es la divergencia (un escalar) y ∇φ, aplicado a un campo escalar, el gradiente.', GB),
    una('¿Qué condición debe cumplir un campo vectorial F(x, y, z) para ser irrotacional?', ['div F = 0', '∂F/∂x + ∂F/∂y + ∂F/∂z = 0', '*rot F = 0', 'rot(grad F) = 0'],
        'Irrotacional quiere decir rotor nulo. div F = 0 es la condición de solenoidal.', GB),
    una('La función y = f(x₁, x₂, x₃, x₄, …, xₙ) se clasifica como:', ['Campo vectorial', 'Función vectorial', '*Campo escalar'],
        'Tiene varias variables y una sola componente (un número): es un campo escalar, f: Rⁿ → R.', GB),
]

EDO1 += [
    una('¿Cuál es la diferencia entre ecuaciones diferenciales ordinarias (EDO) y ecuaciones diferenciales parciales (EDP)?',
        ['En las EDP la función desconocida depende de varias variables, mientras que en las EDO depende del hessiano', 'En las EDO la función desconocida depende de varias variables, mientras que en las EDP depende de una sola variable',
         'En las EDO la función desconocida depende de varias variables, mientras que en las EDP depende del rotor de la función', 'En las EDP la función desconocida depende del gradiente, mientras que en las EDO depende de la divergencia',
         '*En las EDP la función desconocida depende de varias variables, mientras que en las EDO depende de una sola variable'],
        'Ordinaria: una sola variable independiente (aparecen y′, y″…). Parcial: varias variables, y aparecen derivadas parciales.', GB),
    una('Sea la EDO de primer orden M(x; y) dx + N(x; y) dy = 0. ¿Por qué la condición para que sea total o exacta es ∂M/∂y = ∂N/∂x?',
        ['*Porque entonces se demuestra que M y N son las derivadas parciales de una función U(x; y)', 'Porque entonces se demuestra que M y N son las derivadas parciales de segundo orden de U(x; y)',
         'Porque entonces se demuestra que M y N son homogéneas de grado 0', 'Porque entonces se demuestra que M y N son continuas'],
        'Si M = U<sub>x</sub> y N = U<sub>y</sub>, por Schwarz M<sub>y</sub> = U<sub>xy</sub> = U<sub>yx</sub> = N<sub>x</sub>; y si se cumple, existe esa U y la solución es U(x; y) = C.', GB),
    vf('¿La ecuación diferencial de 1º orden (x²y − sen x) dx + (x³/3 + tg y) dy = 0 es exacta?', True,
       'M<sub>y</sub> = x² y N<sub>x</sub> = x²: son iguales, entonces es exacta.', GB),
    una('Dada la ecuación diferencial y = x·y′ − (y′)², ¿alguna de las siguientes es su solución singular?', ['y = 2x', '*y = x²/4', 'Ninguna es solución singular'],
        'Es de Clairaut: la general es y = Cx − C². Derivando respecto de C: x − 2C = 0 → C = x/2, y queda y = x²/2 − x²/4 = x²/4 (no sale de la general para ningún C).', GB),
    una('Dada la función homogénea de grado cero F = F(x; y), señalar cuál de las siguientes proposiciones es correcta:',
        ['Ambas proposiciones son incorrectas', 'P(x; y) dx + Q(x; y) dy = 0, donde P y Q son funciones homogéneas', '*dy/dx = F(x; y) es una ecuación diferencial homogénea', 'Ambas proposiciones son correctas'],
        'La EDO homogénea es y′ = F(x; y) con F homogénea de grado cero (se resuelve con y = v·x). En la forma P dx + Q dy = 0, P y Q tienen que ser homogéneas del mismo grado, cosa que la opción no dice.', GB),
]

EDO2 = [  # EDO de segundo orden
    una('En las EDO de 2º orden no homogéneas, el método de variación de parámetros, ¿solo puede aplicarse cuando no puede usarse el de coeficientes indeterminados?',
        ['*No, el método es general: siempre se puede aplicar', 'Ambos métodos pueden aplicarse siempre, para cualquier EDO de 2º orden, sin restricción', 'Sí, cuando puede aplicarse el de coeficientes indeterminados no puede aplicarse el de variación de parámetros'],
        'Variación de parámetros sirve para cualquier segundo miembro (conocida la homogénea). Coeficientes indeterminados solo para segundos miembros polinómicos, exponenciales, senos y cosenos.', GB),
    una("Dada la ED lineal homogénea de segundo orden y″ + 2y′ + y = 0, ¿cuál de las siguientes fórmulas define la solución general homogénea?",
        ['y<sub>GH</sub> = C₁ cos(βx) + C₂ sen(βx)', 'y<sub>GH</sub> = C₁ e<sup>k₁x</sup> + C₂ e<sup>k₂x</sup>', '*y<sub>GH</sub> = C₁ e<sup>k₁x</sup> + C₂ x e<sup>k₂x</sup>'],
        'La característica es r² + 2r + 1 = (r + 1)² = 0: raíz doble r = −1. Con raíces iguales, la segunda solución lleva una x: y = C₁e<sup>−x</sup> + C₂x e<sup>−x</sup>.', GB),
    una('¿Cuál es la solución general de una ecuación diferencial lineal homogénea de segundo orden cuando su ecuación característica tiene 2 raíces complejas conjugadas?',
        ['y<sub>GH</sub> = C₁ e<sup>k₁x</sup> + C₂ x e<sup>k₂x</sup>', '*y<sub>GH</sub> = C₁ cos(βx) + C₂ sen(βx) (multiplicada por e<sup>αx</sup> si las raíces son α ± βi)', 'y<sub>GH</sub> = C₁ e<sup>k₁x</sup> + C₂ e<sup>k₂x</sup>'],
        'Con raíces α ± βi la solución es e<sup>αx</sup>(C₁ cos βx + C₂ sen βx); si son imaginarias puras (α = 0) queda C₁ cos βx + C₂ sen βx.', GB),
    una('Si y(x) = y<sub>h</sub>(x) + y<sub>p</sub>(x) es solución de una ecuación diferencial no homogénea:',
        ['y<sub>h</sub> es solución particular de ay″ + by′ + cy = 0 e y<sub>p</sub> es solución particular de la misma', 'y<sub>h</sub> es solución general de la homogénea asociada e y<sub>p</sub> es solución general de la no homogénea',
         '*y<sub>h</sub> es solución general de la homogénea asociada e y<sub>p</sub> es una solución particular de la no homogénea'],
        'La general de la completa es la general de la homogénea (con sus dos constantes) más una particular cualquiera de la completa.', GB),
    una('Dada y″ + p·y′ + q·y = e<sup>2x</sup>·P<sub>n</sub>(x), siendo k₁ = 2 y k₂ = 2 las raíces de la ecuación característica, ¿cuál es la solución particular propuesta?',
        ['y<sub>p</sub> = e<sup>2x</sup>(A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ)·x', 'y<sub>p</sub> = e<sup>2x</sup>(A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ)', '*y<sub>p</sub> = e<sup>2x</sup>(A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ)·x²'],
        'El 2 del exponente es raíz doble de la característica: la propuesta se multiplica por x² (por x si fuera raíz simple, y por nada si no fuera raíz).', GB),
    una('¿Cuál es la forma de las ecuaciones diferenciales lineales homogéneas de segundo orden?', ["(y″)² + a₁y′ + a₂y = f(x)", "y″ + py′ + qy = f(x)", "*y″ + py′ + qy = 0", "y″ + a₁y′ + a₂y² = 0"],
        'Lineal: y, y′ e y″ a la primera potencia. Homogénea: el segundo miembro es cero.', GB),
    una("Dada la ED lineal homogénea de segundo orden y″ + y = 0, ¿cuál de las siguientes fórmulas define la solución general homogénea?",
        ['y<sub>GH</sub> = C₁ e<sup>k₁x</sup> + C₂ x e<sup>k₂x</sup>', 'y<sub>GH</sub> = C₁ e<sup>k₁x</sup> + C₂ e<sup>k₂x</sup>', '*y<sub>GH</sub> = C₁ cos(βx) + C₂ sen(βx)'],
        'r² + 1 = 0 → r = ±i (complejas con α = 0, β = 1): y = C₁ cos x + C₂ sen x.', GB),
]

MULT += [
    una('Siendo R un dominio dividido en dominios parciales R₁ y R₂, sin puntos interiores comunes, y la función continua en todo R, ¿cuál es la respuesta correcta?',
        ['*∬<sub>R</sub> f(x; y) dy dx = ∬<sub>R₁</sub> f(x; y) dy dx + ∬<sub>R₂</sub> f(x; y) dy dx', '∬<sub>R</sub> f(x; y) dy dx = ∬<sub>R₁</sub> f(x; y) dy dx · ∬<sub>R₂</sub> f(x; y) dy dx',
         '∬<sub>R</sub> f(x; y) dy dx = ∬<sub>R₁</sub> f₁(x; y) dy dx + ∬<sub>R₂</sub> f₂(x; y) dy dx'],
        'Aditividad respecto del dominio: la integral sobre R es la suma de las integrales de la misma f sobre cada pedazo.', GB + ' y ' + REV),
    una('¿Cómo queda el jacobiano en el cambio de variables a polares y para qué se usa la integral doble en coordenadas polares?',
        ['Queda r²·sen θ, y se usa para simplificar cálculos de área y volumen de figuras o cuerpos circulares', '*Queda r, y se usa para simplificar cálculos de área y volumen de figuras o cuerpos circulares',
         'Queda |∂x/∂r ∂x/∂θ ; ∂y/∂r ∂y/∂θ|, y se usa para calcular el área de superficies', 'Queda r·sen θ, y se usa para simplificar cálculos de área y volumen de figuras o cuerpos circulares'],
        'Con x = r cos θ, y = r sen θ el determinante da r: dx dy = r dr dθ. Conviene cuando el recinto es un círculo, un anillo o un sector. r² sen θ es el jacobiano de las esféricas.', GB),
    una('¿Cuándo se implementa la suma triple de Riemann?', ['*Cuando se desea calcular el volumen de un subdominio', 'Cuando se desea calcular el área de un dominio', 'Cuando se desea calcular el área del dominio proyectada sobre el plano xy de un cuerpo sólido'],
        'La suma triple (de f·ΔV sobre pequeños paralelepípedos) define la integral triple; con f = 1 da el volumen de la región.', GB),
]

CURV += [
    vf('La correspondencia que existe entre las integrales de superficie y el área de una superficie es la misma que la relación entre la integral de línea y la longitud de arco.', True,
       'Con integrando 1, la integral de superficie da el área de la superficie, como la integral de línea con integrando 1 da la longitud de la curva.', GB),
    una('¿Qué elementos se necesitan para definir completa una integral curvilínea?',
        ['Ecuación de la curva de integración, sentido y extremos de integración', 'Elemento de integración, sentido de integración y extremos de integración', 'Elemento de integración, ecuación de la curva de integración y extremos de integración',
         '*Elemento de integración, ecuación de la curva de integración, sentido de integración y extremos de integración'],
        'Hace falta todo: qué se integra (el elemento, P dx + Q dy), por dónde (la curva), en qué sentido (cambia el signo) y entre qué puntos.', GB),
    una('¿Qué condición debe cumplir un campo vectorial para ser conservativo?',
        ['*Debe ser irrotacional (en un dominio simplemente conexo)', 'Debe ser el gradiente de un campo escalar y su rotor debe ser distinto de cero', 'Debe ser el gradiente de un campo escalar y su divergencia debe ser distinta de cero'],
        'Conservativo = gradiente de un potencial, y eso equivale a rotor nulo en un dominio simplemente conexo (rot ∇φ = 0 siempre).', GB),
    una('¿Cuál sería la condición que debería cumplir el plano σ para que la fórmula de Stokes sea igual a la de Green?',
        ['El plano σ no debe ser paralelo al plano 0xy', 'El plano σ debería ser perpendicular al plano 0xy', '*El plano σ debería ser paralelo al plano 0xy'],
        'Si la superficie es plana y paralela a 0xy, la normal es k̂ y (rot F) · k̂ = ∂Q/∂x − ∂P/∂y: Stokes se convierte en Green.', GB),
]

CAMPOS += [
    una('¿Cuándo un campo vectorial es solenoidal?', ['*Cuando F es el rotor de algún vector, por lo que su divergencia es igual a cero', 'Cuando su divergencia es distinta de cero y F es el rotor de algún vector', 'Cuando su divergencia es cero y su rotor es distinto de cero'],
        'Solenoidal: div F = 0, y eso pasa cuando F = rot G para algún G (div rot G = 0 siempre). No tiene fuentes ni sumideros.', GB),
    una('La función y₁ = f₁(x), y₂ = f₂(x), y₃ = f₃(x), …, yₘ = fₘ(x) se clasifica como:', ['Campo escalar', '*Función vectorial', 'Campo vectorial'],
        'Una sola variable (x) y m componentes: es una función vectorial, F: R → Rᵐ (por ejemplo, una curva).', GB),
    una('¿Cómo se obtiene la derivada sucesiva de una función vectorial?', ['Calculando las derivadas sucesivas de la suma de las funciones escalares componentes', 'Calculando las derivadas sucesivas de la intersección de las funciones escalares componentes',
                                                                           '*Calculando las derivadas sucesivas de cada una de las funciones escalares componentes'],
        'Las funciones vectoriales se derivan (y se integran) componente a componente.', GB),
    una('¿Cómo se obtiene la integral de una función vectorial?', ['Integrando la suma de sus funciones escalares componentes', 'Integrando la intersección de sus funciones escalares componentes', '*Integrando cada una de sus funciones escalares componentes'],
        'Como la derivada: se integra cada componente por separado y se arma el vector.', GB),
]

EDO1 += [
    vf('¿La EDO de 1º orden de Bernoulli es un tipo de ecuación diferencial lineal?', False,
       'y′ + P(x)y = Q(x)yⁿ no es lineal (por el yⁿ, con n ≠ 0, 1); se vuelve lineal con el cambio z = y¹⁻ⁿ.', GB + ' y ' + REV),
    varias('La ecuación diferencial di/dt + (1/RC)·i = 0, donde i es la variable dependiente, t la independiente y R y C constantes, ¿qué tipo de ecuación diferencial es?',
           ['Ninguna es correcta', '*Ecuación diferencial ordinaria de 1º orden con variables separables', 'Ecuación diferencial ordinaria de 2º orden lineal homogénea', '*Ecuación diferencial ordinaria de 1º orden lineal'],
           'Es de primer orden, lineal (i e i′ a la primera potencia) y también de variables separables: di/i = −dt/(RC). En el campus, que pide una sola, la que cuenta es «lineal».', GB),
    vf('¿La ecuación diferencial de 1º orden dy/dx = (x² − y²)/(2xy²) es homogénea de grado cero?', False,
       'El numerador es de grado 2 y el denominador de grado 3: f(λx; λy) = f(x; y)/λ. Para ser homogénea de grado cero, los dos tienen que tener el mismo grado.', GB + ' y ' + REV),
]

EDO2 += [
    vf('En las ecuaciones diferenciales ordinarias lineales de segundo orden, las soluciones propuestas deben ser linealmente independientes.', True,
       'Para armar la general y = C₁y₁ + C₂y₂ hacen falta dos soluciones linealmente independientes (wronskiano distinto de cero).', GB),
    una('¿Cuál es la forma de las ED lineales no homogéneas de 2º orden?', ["y″ + py′ + qy", "(y″)² + a₁y′ + a₂y = f(x)", "y″ + a₁y′ + a₂y = 0", "*y″ + a₁y′ + a₂y = f(x)"],
        'Lineal en y, y′, y″ y con segundo miembro f(x) distinto de cero.', GB),
    una('¿Cuál es la solución particular que corresponde a una ED donde el segundo miembro es de la forma f(x) = P<sub>n</sub>(x) + C·e<sup>αx</sup> (ni 0 ni α son raíces de la característica)?',
        ['*y<sub>p</sub> = A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ + B·e<sup>αx</sup>', 'y<sub>p</sub> = A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ + B', 'y<sub>p</sub> = A + B·e<sup>αx</sup>'],
        'Por superposición, se propone un polinomio completo del mismo grado para P<sub>n</sub>(x) más B·e<sup>αx</sup> para la exponencial.', GB),
    una('¿Cuáles son las soluciones particulares que adoptan las ecuaciones diferenciales lineales homogéneas de orden n cuando su ecuación característica tiene un par de raíces complejas conjugadas k = α ± iβ?',
        ['*e<sup>αx</sup>·cos(βx) y e<sup>αx</sup>·sen(βx)', 'e<sup>αx</sup>·cos(βx), x·e<sup>αx</sup>·cos(βx), …, x<sup>r−1</sup>·e<sup>αx</sup>·cos(βx) y lo mismo con sen(βx)', 'e<sup>kx</sup>, x·e<sup>kx</sup>, x²·e<sup>kx</sup>, …, x<sup>r−1</sup>·e<sup>kx</sup>', 'e<sup>αx</sup>·cos(βx)', 'e<sup>αx</sup>·sen(βx)'],
        'Cada par de raíces complejas simples aporta dos soluciones: e<sup>αx</sup>cos βx y e<sup>αx</sup>sen βx. La lista con x, x², …, x<sup>r−1</sup> es para un par complejo de multiplicidad r.', GB),
    una('Dada y″ + p·y′ + q·y = e<sup>2x</sup>·P<sub>n</sub>(x), siendo k₁ = 2 + 2i y k₂ = 2 − 2i las raíces de la ecuación característica, ¿cuál es la solución particular propuesta?',
        ['*y<sub>p</sub> = e<sup>2x</sup>(A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ)', 'y<sub>p</sub> = e<sup>2x</sup>(A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ)·x²', 'y<sub>p</sub> = e<sup>2x</sup>(A₀xⁿ + A₁xⁿ⁻¹ + … + Aₙ)·x'],
        'El 2 del exponente no es raíz (las raíces son complejas, 2 ± 2i): la propuesta no se multiplica por x.', GB),
    una('La ecuación diferencial d²l/dt² + (K/M)·l = 0, donde l es la variable dependiente, t la independiente y K y M constantes, ¿qué tipo de ecuación diferencial es?',
        ['*Ecuación diferencial ordinaria de 2º orden lineal homogénea', 'Ecuación diferencial con derivadas parciales lineal', 'Ecuación diferencial ordinaria de 1º orden con variables separables', 'Ninguna es correcta'],
        'Derivada segunda (orden 2), una sola variable t (ordinaria), lineal y sin segundo miembro (homogénea). Es la del oscilador armónico.', GB),
    una('¿Cuáles son las soluciones particulares que adoptan las ecuaciones diferenciales lineales homogéneas de orden n cuando su ecuación característica tiene una raíz real k de multiplicidad r?',
        ['e<sup>αx</sup>·cos(βx)', 'e<sup>αx</sup>·cos(βx), x·e<sup>αx</sup>·cos(βx), …, y lo mismo con sen(βx)', 'e<sup>αx</sup>·sen(βx)', '*e<sup>kx</sup>, x·e<sup>kx</sup>, x²·e<sup>kx</sup>, …, x<sup>r−1</sup>·e<sup>kx</sup>', 'y₁·cos(x) + x·y₁'],
        'Una raíz real repetida r veces aporta r soluciones: e<sup>kx</sup> multiplicada por 1, x, x², …, x<sup>r−1</sup>.', GB),
]

MULT += [
    una('¿Cuándo es un dominio regular en la dirección del eje x?',
        ['Cuando toda recta paralela al eje y que pasa por un punto interior del dominio corta a su frontera en solo dos puntos', '*Cuando toda recta paralela a dicho eje que pasa por un punto interior del dominio corta a su frontera en solo dos puntos',
         'Cuando toda recta paralela a dicho eje que pasa por un punto interior del dominio corta a su frontera en más de un punto'],
        'Regular en la dirección de x: cada recta paralela al eje x por un punto interior entra y sale una sola vez (dos puntos de frontera). Así x va de una curva izquierda a una derecha.', GB),
    una('¿Cuáles son los límites de integración y el integrando de una integral triple en coordenadas esféricas para hallar el volumen de una semiesfera de radio 3 sobre el eje z positivo?',
        ['0 ≤ θ ≤ π, 0 ≤ φ ≤ π/2, 0 ≤ r ≤ 3, con integrando r²·sen φ dr dφ dθ', '*0 ≤ θ ≤ 2π, 0 ≤ φ ≤ π/2, 0 ≤ r ≤ 3, con integrando r²·sen φ dr dφ dθ', '0 ≤ θ ≤ 2π, 0 ≤ φ ≤ π, 0 ≤ r ≤ 3, con integrando r² dr dφ dθ'],
        'La vuelta completa alrededor del eje z es 0 ≤ θ ≤ 2π; la mitad de arriba, 0 ≤ φ ≤ π/2 (φ medido desde el eje z); y el jacobiano de las esféricas es r²·sen φ. Da (2/3)π·3³ = 18π.', GB),
    una('La integral doble ∬<sub>R</sub> f(x; y) dy dx representa el volumen de un cuerpo siempre y cuando:', ['La función sea continua en el dominio de integración y f(x; y) &lt; 0', 'La función sea continua en el dominio de integración', '*La función sea continua en el dominio de integración y f(x; y) ≥ 0'],
        'Si f toma valores negativos, esas partes restan: la integral da un volumen «con signo». Para que sea el volumen del cuerpo, f tiene que ser no negativa.', GB),
    una('La expresión ∬<sub>R</sub> √( (∂z/∂x)² + (∂z/∂y)² + 1 ) dx dy permite calcular:', ['El área sobre el plano xy del recinto R', 'El volumen en el espacio dado por z = f(x; y) sobre el recinto R', '*El área de la superficie dada por z = f(x; y) sobre el recinto R'],
        'El factor √(z<sub>x</sub>² + z<sub>y</sub>² + 1) es el elemento de área de la superficie: integrado sobre R da el área de la superficie que se proyecta en R.', GB),
    una('Encontrar el valor de z en coordenadas cartesianas, dado el punto P(0; 2), de la expresión en coordenadas polares r(3 cos θ + 2 sen θ) + 6z = 0:', ['−r/2', '*−2/3', '−r/6', 'No se puede obtener el valor de z'],
        'Pasando a cartesianas (r cos θ = x, r sen θ = y): 3x + 2y + 6z = 0. En P(0; 2): 4 + 6z = 0 → z = −2/3.', GB),
]

CURV += [
    una('¿Cuál es la fórmula para hallar el área limitada por una curva cerrada C?', ['A = ∮<sub>C</sub> (−y dx + x dy)', '*A = ½ ∮<sub>C</sub> (−y dx + x dy)', 'A = ½ ∮<sub>C</sub> (−x dx + y dy)'],
        'Por Green con P = −y y Q = x: ∂Q/∂x − ∂P/∂y = 2, así que ∮ (−y dx + x dy) = 2·Área. Por eso va el ½.', GB + ' y ' + REV),
    una('¿Cuál es la ventaja de aplicar el teorema de la divergencia?', ['*En general es más sencillo calcular una integral triple que una integral de superficie cerrada', 'La ventaja principal es el uso de funciones vectoriales en vez de campos vectoriales',
                                                                      'La ventaja es que la divergencia de un campo vectorial, al ser un vector, simplifica el cálculo'],
        'El flujo a través de una superficie cerrada se cambia por la integral triple de la divergencia en el volumen encerrado, que suele ser más fácil. Y la divergencia es un escalar, no un vector.', GB),
]

CAMPOS += [
    una('¿Cómo está compuesta la matriz jacobiana de una función vectorial?', ['Por las derivadas parciales sucesivas de la función', '*Por la derivada de cada una de las m variables dependientes con respecto a la variable independiente', 'Por la derivada total de la función'],
        'Una función vectorial F: R → Rᵐ tiene una sola variable: su jacobiana es la columna (f₁′, f₂′, …, fₘ′).', GB),
    una('¿Qué representa el dominio de una función vectorial?', ['La intersección de las funciones escalares que la componen en un punto', '*El conjunto de valores de la variable independiente para los que la función está definida', 'La unión de los dominios de cada función escalar componente'],
        'Es el conjunto de valores de t donde existen todas las componentes (la intersección de los dominios de las componentes, no su unión).', GB),
    una('Dada u = f(x, y, z), ¿cuál de los siguientes representa el operador de Laplace?', ['∂²u/∂x² − ∂²u/∂y² + ∂²u/∂z²', '*∂²u/∂x² + ∂²u/∂y² + ∂²u/∂z²', 'grad u = ∂u/∂x î + ∂u/∂y ĵ + ∂u/∂z k̂'],
        'El laplaciano es ∇²u = ∇ · ∇u: la suma de las derivadas segundas puras.', GB),
    una('La divergencia, como operador, es:', ['*∇· = ∂( )/∂x + ∂( )/∂y + ∂( )/∂z', '∇ = ∂( )/∂x î + ∂( )/∂y ĵ + ∂( )/∂z k̂', '∇× = (∂( )/∂x − ∂( )/∂y) + (∂( )/∂y − ∂( )/∂z) + (∂( )/∂z − ∂( )/∂x)', '∇·∇ = ∂²( )/∂x² + ∂²( )/∂y² + ∂²( )/∂z²'],
        'div F = ∇ · F = ∂P/∂x + ∂Q/∂y + ∂R/∂z, un escalar. ∇ solo es el gradiente y ∇·∇ el laplaciano.', GB),
    una('¿Cómo está compuesta la matriz jacobiana de un campo escalar?', ['*Por la derivada de la función con respecto a cada una de las variables independientes', 'Por la derivada total de la función', 'Por las derivadas parciales sucesivas de la función'],
        'Un campo escalar f: Rⁿ → R tiene una fila con sus n derivadas parciales (el gradiente).', GB),
    una('La función y₁ = f₁(x₁, x₂, …, xₙ), y₂ = f₂(x₁, x₂, …, xₙ), …, yₘ = fₘ(x₁, x₂, …, xₙ) se clasifica como:', ['*Campo vectorial', 'Campo escalar', 'Función vectorial'],
        'Varias variables y varias componentes: F: Rⁿ → Rᵐ es un campo vectorial. Con una sola componente sería campo escalar; con una sola variable, función vectorial.', GB),
]

EDO2 += [
    una('Dada y″ + p·y′ + q·y = e<sup>2x</sup>·(2 sen x + 4 cos x), siendo k₁ = 2 y k₂ = 4 las raíces de la ecuación característica, ¿cuál es la solución particular propuesta?',
        ['y<sub>p</sub> = e<sup>2x</sup>(A sen x + B cos x)·x', 'y<sub>p</sub> = e<sup>2x</sup>(A sen x + B cos x)·x²', 'y<sub>p</sub> = e<sup>2x</sup>(A sen 4x + B cos 4x)', '*y<sub>p</sub> = e<sup>2x</sup>(A sen x + B cos x)'],
        'El segundo miembro corresponde a 2 ± i, que no son raíces (las raíces son 2 y 4, reales): se propone e<sup>2x</sup>(A sen x + B cos x), sin multiplicar por x.', GB),
    una('Dada y″ + p·y′ + q·y = e<sup>2x</sup>·(2 sen x + 4 cos x), siendo k₁ = 2 + i y k₂ = 2 − i las raíces de la ecuación característica, ¿cuál es la solución particular propuesta?',
        ['*y<sub>p</sub> = e<sup>2x</sup>(A sen x + B cos x)·x', 'y<sub>p</sub> = e<sup>2x</sup>(A sen x + B cos x)', 'y<sub>p</sub> = e<sup>2x</sup>(A sen 4x + B cos 4x)', 'y<sub>p</sub> = e<sup>2x</sup>(A sen x + B cos x)·x²'],
        'Ahora 2 ± i son raíces (simples) de la característica: la propuesta se multiplica por x.', GB),
    una('La ecuación y″ + q·y = Ax + B, con la constante q ≠ 0, tiene una solución particular del tipo:', ['y<sub>p</sub> = (ax + b)·x²', '*y<sub>p</sub> = ax + b', 'y<sub>p</sub> = (ax + b)·x'],
        'El segundo miembro es un polinomio de grado 1 y 0 no es raíz (porque q ≠ 0): se propone otro polinomio de grado 1.', GB),
    una('Si y₁ e y₂ son soluciones particulares de una ecuación diferencial lineal homogénea de segundo orden a coeficientes constantes, la solución general será y = c₁y₁ + c₂y₂:',
        ['Siempre que c₁ y c₂ sean raíces de la ecuación característica', 'Aun cuando una de las dos soluciones particulares sea nula', 'Si el wronskiano es nulo', '*Solo si y₁ e y₂ son linealmente independientes'],
        'Las dos tienen que ser linealmente independientes: wronskiano distinto de cero.', GB),
]

FIG = lambda n, alt, h=230: f'<img src="quiz/img/am2/{n}" alt="{alt}" style="display:block;max-width:100%;max-height:{h}px;background:#fff;border-radius:6px;margin:8px 0">'

MULT += [
    una('Sea D el recinto de la figura, donde F(x; y) es integrable (bordes: ① y = f₁(x), ② y = f₂(x), ③ y = f₃(x), y la recta x = x₂). ¿Cuál es ∬<sub>D</sub> F(x; y) dx dy?' + FIG('recinto-d.png', 'Recinto D con tres bordes'),
        ['∫<sub>0</sub><sup>y₂</sup> dy ∫<sub>0</sub><sup>x₂</sup> F dx + ∫<sub>y₂</sub><sup>y₃</sup> dy ∫<sub>0</sub><sup>x₂</sup> F dx + ∫<sub>y₃</sub><sup>y₄</sup> dy ∫<sub>g₁(y)</sub><sup>g₂(y)</sup> F dx',
         '∫<sub>0</sub><sup>x₁</sup> dx ∫<sub>f₃(x)</sub><sup>f₁(x)</sup> F dy + ∫<sub>x₁</sub><sup>x₂</sup> dx ∫<sub>0</sub><sup>f₂(x)</sup> F dy',
         '*∫<sub>x₁</sub><sup>x₂</sup> dx ∫<sub>f₃(x)</sub><sup>f₂(x)</sup> F dy + ∫<sub>0</sub><sup>x₁</sup> dx ∫<sub>f₃(x)</sub><sup>f₁(x)</sup> F dy',
         '∫<sub>0</sub><sup>y₂</sup> dy ∫<sub>g₃(y)</sub><sup>x₂</sup> F dx + ∫<sub>y₂</sub><sup>y₄</sup> dy ∫<sub>g₁(y)</sub><sup>g₂(y)</sup> F dx',
         '∫<sub>0</sub><sup>x₁</sup> dx ∫<sub>y₁</sub><sup>f₁(x)</sup> F dy + ∫<sub>x₁</sub><sup>x₂</sup> dx ∫<sub>0</sub><sup>f₂(x)</sup> F dy'],
        'Con franjas verticales el piso es siempre ③ (f₃), pero el techo cambia en x₁: hasta x₁ es ① (f₁) y después ② (f₂). Por eso se parte en dos integrales (el orden de los sumandos no importa).', GB),
    una('¿Cuándo se cumple que ∬ g(x; y) dx dy sobre un dominio R es igual a ∬ f(x; y) dx dy sobre un dominio D, siendo D un subconjunto de R?',
        ['Cuando tomamos un recinto R que contiene a D y g(x; y) definida sobre R tal que f = g dentro de D y g(x; y) &gt; 0 en R fuera de D',
         '*Cuando tomamos un recinto R que contiene a D y g(x; y) definida sobre R tal que f = g dentro de D y g(x; y) = 0 en R fuera de D',
         'Cuando tomamos un recinto R que contiene a D y g(x; y) definida sobre R tal que f = g dentro de D y g(x; y) = 0 en R y dentro de D'],
        'Es la forma de integrar sobre un dominio cualquiera: se lo encierra en un rectángulo R y se extiende f con ceros afuera de D, así lo que se agrega no suma nada.', GB),
    una('¿Cómo queda transformada una integral triple a coordenadas esféricas?',
        ['∭ g(r sen φ cos θ, r sen φ sen θ, r cos φ)·r sen φ dr dφ dθ', '∭ g(r, θ, φ)·sen φ dr dθ dφ', '*∭ g(r, θ, φ)·r² sen φ dr dφ dθ'],
        'El jacobiano de las esféricas es r²·sen φ.', GB),
    una('¿Qué herramienta matemática se puede usar para calcular la masa total de un cuerpo?', ['Integral doble ∬<sub>R</sub> √(1 + (f′<sub>x</sub>)² + (f′<sub>y</sub>)²) dx dy', 'Integral múltiple ∫∫…∫ f(x, y, …, n) dx dy … dn', '*Integral triple ∭<sub>R</sub> ρ(x, y, z) dx dy dz'],
        'La masa es la integral de la densidad ρ en el volumen del cuerpo. La de la raíz con las derivadas parciales es el área de una superficie.', GB),
    vf('Como resultado, ¿la integral doble de la función F(x; y) da una magnitud vectorial?', False, 'La integral doble de un campo escalar da un número (un escalar): un volumen, un área, una masa…', GB),
    una('Dada ∬<sub>R</sub> f(x; y) dx dy, ¿cómo queda el cálculo con el cambio de variables x = g₁(u; v), y = g₂(u; v)?',
        ['∬<sub>S</sub> f(x; y)·|J(x, y / u, v)| du dv', '*∬<sub>S</sub> g(u; v)·|J(x, y / u, v)| du dv', '∬<sub>S</sub> g(u; v)·|J(x, y / u, v)| dx dy'],
        'Se reescribe f en las nuevas variables (g(u; v) = f(g₁, g₂)), se multiplica por el valor absoluto del jacobiano y se integra en du dv sobre la región S del plano uv.', GB),
    una('¿Cuáles son los límites de integración y el integrando de una integral doble en coordenadas polares para hallar el área del sector comprendido entre las circunferencias de radio 1 y 3 y las rectas θ = 30° y θ = 60°?',
        ['π/6 ≤ θ ≤ π/3, 1 ≤ r ≤ 9, con integrando r dr dθ', 'π/6 ≤ θ ≤ π/3, 1 ≤ r ≤ 3, con integrando dr dθ', '*π/6 ≤ θ ≤ π/3, 1 ≤ r ≤ 3, con integrando r dr dθ'],
        '30° = π/6 y 60° = π/3; r va de un radio al otro (1 a 3, no al cuadrado), y el elemento de área en polares es r dr dθ. Da (π/6)(9 − 1)/2 = 2π/3.', GB),
    una('Al calcular una integral doble mediante la expresión I<sub>D</sub> = ∫<sub>a</sub><sup>b</sup>∫<sub>c</sub><sup>d</sup> f(x; y) dx dy:', ['El área calculada dependerá del orden de los diferenciales', '*Siempre obtengo un volumen', 'No puedo calcular un área con una integral doble', 'A veces obtengo un volumen y a veces un área dependiendo del ejercicio'],
        'Geométricamente, la integral doble de f es el volumen bajo la superficie z = f(x; y) sobre D (con f = 1, ese volumen vale lo mismo que el área de D). El orden de integración no cambia el resultado.', GB + ' y ' + REV),
]

CURV += [
    una('¿Qué relaciona el teorema de la divergencia?', ['La integral curvilínea a lo largo de una curva λ y la integral de superficie sobre una superficie ϑ cuya frontera es λ', 'La integral triple de la divergencia del campo con la integral curvilínea a lo largo de una curva λ',
                                                       '*La integral triple de la divergencia del campo con la integral de superficie cerrada que limita el volumen'],
        'Gauss: el flujo de F a través de una superficie cerrada es la integral triple de div F en el volumen que encierra. La que relaciona la integral curvilínea con la de superficie es Stokes.', GB),
]

CAMPOS += [
    una('¿Qué es un campo vectorial?', ['*Una función que a un conjunto de n variables independientes le hace corresponder como imagen un conjunto de m valores, con n ≥ 2 y m ≥ 2', 'Una función que a una variable independiente le hace corresponder un conjunto de m valores',
                                        'Una función que a un conjunto de n variables independientes le hace corresponder un conjunto de n − 1 valores'],
        'Campo vectorial: F: Rⁿ → Rᵐ con varias variables y varias componentes. Con una sola variable es una función vectorial.', GB),
    una('¿Qué representa una curva alabeada de una función vectorial?', ['La derivada de una función vectorial', 'El dominio de una función vectorial', '*La imagen de una función vectorial'],
        'La curva (alabeada si no está en un plano) es el conjunto de puntos F(t): la imagen de la función vectorial.', GB),
    una('Una curva en R³ es:', ['*Una curva alabeada que representa la imagen de una función vectorial', 'Una curva plana que representa la imagen de una función escalar o vectorial', 'Una curva alabeada que representa la imagen de una función escalar o vectorial'],
        'Una curva en el espacio es la imagen de una función vectorial F: R → R³ (no de una escalar).', GB),
    una('¿Cómo se calcula el límite de una función vectorial?', ['Tomando el límite de la intersección de sus funciones escalares componentes', 'Tomando el límite de la suma de sus funciones escalares componentes', '*Tomando los límites de sus funciones escalares componentes'],
        'El límite (como la derivada y la integral) se toma componente a componente.', GB),
    una('¿Qué es el operador de Hamilton u operador nabla?', ['Un vector simbólico que representa la dirección de la normal a la superficie de nivel', '*Un vector simbólico que indica las operaciones de derivación que se deben efectuar con la función', 'Un vector simbólico que representa la orientación de un posible vector de la función'],
        '∇ = (∂/∂x, ∂/∂y, ∂/∂z) no es un vector «de verdad»: indica qué derivadas hacer. Aplicado da el gradiente, la divergencia o el rotor.', GB),
]

EDO2 += [
    una('¿Cuál es la forma de la solución particular de las ecuaciones diferenciales lineales no homogéneas usando el método de variación de parámetros?', ['*y<sub>p</sub> = u(x)·y₁ + v(x)·y₂', 'y<sub>p</sub> = f(x)', "y<sub>p</sub> = u′(x)·y₁ + v′(x)·y₂", "y<sub>p</sub> = u′(x)·y₁′ + v′(x)·y₂′"],
        'Se reemplazan las constantes de la homogénea por funciones: y<sub>p</sub> = u(x)y₁ + v(x)y₂, con u′ y v′ que salen de un sistema (con el wronskiano).', GB),
    vf('Para comprobar si las soluciones propuestas son linealmente independientes hay dos métodos: en un intervalo dado, el cociente de las funciones debe ser distinto de una constante; o, en un intervalo dado, si el wronskiano de las funciones no se anula, son linealmente independientes.', True,
       'Para dos funciones alcanza con ver que el cociente no es constante; en general se usa el wronskiano.', GB),
    una('¿Cuál de los siguientes enunciados corresponde a una propiedad de las ecuaciones diferenciales lineales homogéneas de segundo orden?',
        ['*Si y₁ e y₂ son soluciones particulares y C₁ y C₂ constantes, entonces C₁y₁ + C₂y₂ también lo es', 'Si y₁ e y₂ son soluciones generales linealmente independientes, su solución particular es y = y₁/y₂ + C', 'Las funciones y₁ e y₂ son linealmente independientes cuando su wronskiano es igual a cero'],
        'Principio de superposición: en una lineal homogénea, toda combinación lineal de soluciones es solución. El wronskiano nulo indicaría dependencia.', GB),
]

MULT += [
    una('¿Cómo queda transformada una integral triple a coordenadas cilíndricas?', ['*∭ g(r, θ, z)·r dr dθ dz', '∭ g(r cos θ; r sen θ; z) dr dθ dz', '∭ g(r, θ, z) dr dθ dz'],
        'El jacobiano de las cilíndricas es r: dx dy dz = r dr dθ dz.', GB + ' y ' + REV),
    una('¿Cómo queda una integral doble con cambio de variables rectangulares a polares?', ['∬ f(r cos θ; r sen θ)·r² dr dθ', '*∬ f(r; θ)·r dr dθ', '∬ f(r; θ) dr dθ'],
        'dx dy = r dr dθ (el jacobiano de las polares es r).', GB + ' y ' + REV),
    una('¿Cómo se resuelve una integral doble iterada ∬<sub>R</sub> f(x; y) dy dx?', ['Se resuelven ambas integrales al mismo tiempo teniendo en cuenta ambas variables', '*Se resuelve una integral dejando una de las variables constante y luego se resuelve la otra integral', 'Se resuelve siempre primero la integral respecto de x y luego respecto de y'],
        'Es una integral iterada: primero la de adentro (en dy, con x como constante) y después la de afuera.', GB),
    una('Siendo f(x; y; z), ¿cómo queda el cálculo con el cambio de variables x = g₁(u; v; w), y = g₂(u; v; w), z = g₃(u; v; w)?',
        ['∭ f(x; y; z)·|J(x, y, z / u, v, w)| du dv dw', '∭ g(u; v; w)·|J(x, y, z / u, v, w)| dx dy dz', '*∭ g(u; v; w)·|J(x, y, z / u, v, w)| du dv dw'],
        'Se reescribe la función en u, v, w, se multiplica por el valor absoluto del jacobiano y se integra en du dv dw.', GB),
    una('Determine las coordenadas cartesianas del punto que tiene coordenadas cilíndricas P(3; π/2; 5).', ['No se puede obtener el punto P(x; y; z)', '(3; 90°; 5)', '*(0; 3; 5)', '(3; 0; 5)'],
        'x = r cos θ = 3·cos(π/2) = 0; y = r sen θ = 3·sen(π/2) = 3; z = 5.', GB),
]

CURV += [
    una('Dada una integral de superficie, si la función representa la velocidad de un líquido que corre a través del dominio V, ¿qué representa la integral?',
        ['La potencia con la que el líquido entra o sale de V a través de la superficie ϑ en la unidad de tiempo', 'Indica si V tiene rotor en algún punto de la superficie ϑ en un instante determinado', '*La cantidad de líquido que sale o entra de V a través de la superficie ϑ en la unidad de tiempo'],
        'El flujo del campo de velocidades a través de la superficie es el caudal: volumen de líquido que la atraviesa por unidad de tiempo.', GB),
]

CAMPOS += [
    una('¿Qué es una función armónica?', ['Una función que cumple ∂²u/∂x² + ∂²u/∂y² + ∂²u/∂z² ≠ 0', 'Una función cuya divergencia es igual a cero', '*Una función que satisface la ecuación de Laplace'],
        'Armónica: ∇²u = ∂²u/∂x² + ∂²u/∂y² + ∂²u/∂z² = 0.', GB),
    una('La divergencia de un campo vectorial F(x, y, z) = P î + Q ĵ + R k̂ es:', ['∂F/∂x î + ∂F/∂y ĵ + ∂F/∂z k̂', '∂²F/∂x² + ∂²F/∂y² + ∂²F/∂z²', '*∂P/∂x + ∂Q/∂y + ∂R/∂z'],
        'div F = ∇ · F: la suma de la derivada de cada componente respecto de su variable. Es un escalar.', GB),
]

EDO2 += [
    una('En la ED y″ + p·y′ + q·y = 0, al proponer y = e<sup>rx</sup> queda r²e<sup>rx</sup> + p·r·e<sup>rx</sup> + q·e<sup>rx</sup> = 0. ¿Qué parte recibe el nombre de ecuación característica?',
        ['e<sup>rx</sup>(r² + p·r + q)', 'e<sup>rx</sup>', '*r² + p·r + q = 0', 'e<sup>rx</sup>(r² + p·r + q) = 0'],
        'Como e<sup>rx</sup> nunca es cero, se simplifica: la ecuación característica es r² + p·r + q = 0 (un polinomio en r igualado a cero).', GB),
]

MULT += [
    una('¿Cuándo es un dominio regular en la dirección del eje y?', ['Cuando toda recta paralela a dicho eje que pasa por un punto interior al dominio corta a su frontera en más de un punto',
        '*Cuando toda recta paralela a dicho eje que pasa por un punto interior al dominio corta a su frontera en solo dos puntos', 'Cuando toda recta paralela al eje x que pasa por un punto interior al dominio corta a su frontera en solo dos puntos'],
        'Regular en la dirección de y: las rectas verticales (paralelas al eje y) entran y salen una sola vez. Así el dominio queda entre dos curvas y = φ₁(x) e y = φ₂(x).', GB),
    una('En el espacio, los recintos simples se clasifican en: tipo 1, S = {(x; y; z) / (x; y) ∈ D ∧ f₁(x; y) &lt; z &lt; f₂(x; y)}; tipo 2, S = {(x; y; z) / (x; z) ∈ D ∧ g₁(x; z) &lt; y &lt; g₂(x; z)}; '
        'tipo 3, S = {(x; y; z) / (y; z) ∈ D ∧ h₁(y; z) &lt; x &lt; h₂(y; z)}, donde D es la proyección de S sobre uno de los planos coordenados. Dado el dominio S limitado por z = 4 − x², z = 0, y = z e y = 6, y sabiendo que F(x; y; z) es integrable en él, indique la opción correcta:',
        ['*S es de tipo 2 y ∭<sub>S</sub> F dx dy dz = ' + I(('−2', '2')) + ' dx ' + I(('0', '4 − x²')) + ' dz ' + I(('z', '6')) + ' F(x; y; z) dy',
         'S es de tipo 1 y ∭<sub>S</sub> F dx dy dz = ' + I(('−2', '2')) + ' dx ' + I(('0', '6')) + ' dy ' + I(('0', '4 − x²')) + ' F(x; y; z) dz',
         'S es de tipo 3 y ∭<sub>S</sub> F dx dy dz = ' + I(('0', '6')) + ' dy ' + I(('0', 'y')) + ' dz ' + I(('−√(4 − z)', '√(4 − z)')) + ' F(x; y; z) dx'],
        'Proyectado sobre el plano xz, D es la región bajo la parábola z = 4 − x² (x entre −2 y 2, z entre 0 y 4 − x²), y para cada punto de D la y va de la superficie y = z hasta el plano y = 6. La de tipo 1 olvida que y ≥ z; la de tipo 3 deja subir z hasta y, aunque z nunca pasa de 4.', GB),
    una('En integrales triples, ¿los únicos cambios de coordenadas válidos son cilíndricas y esféricas?',
        ['Sí, ya que son los únicos cambios de coordenadas que se utilizan', 'No, también se pueden aplicar coordenadas polares', '*No, se puede aplicar cualquier cambio de variables, usando el jacobiano para hacer la transformación',
         'Sí, ya que son los cambios de coordenadas que simplifican los ejercicios, dependiendo de si aparecen cilindros o esferas'],
        'Cilíndricas y esféricas son las más usadas, pero vale cualquier cambio x = g₁(u; v; w), y = g₂(u; v; w), z = g₃(u; v; w) con jacobiano distinto de cero: se multiplica por |J|.', GB),
    una('¿Cómo se llama el procedimiento usado en la integral ∫dx ∫dy ∫ f(x; y; z) dz y cómo funciona?',
        ['Se llama cambio de coordenadas: consiste en poner las variables en función de otras', '*Se llama integrales iteradas: se integra respecto de una variable dejando las demás constantes, y así hasta resolver la integral',
         'Se llama integración por partes: se integra respecto de una variable dejando las demás constantes, y así hasta resolver la integral'],
        'Es una integral iterada: primero en z (con x e y constantes), después en y y por último en x.', GB),
]

CURV += [
    una('Si en una integral de Stokes resulta que ∂R/∂y = ∂Q/∂z, ∂P/∂z = ∂R/∂x y ∂Q/∂x = ∂P/∂y, siendo F(x, y, z) = P î + Q ĵ + R k̂, ¿qué significa?',
        ['*El resultado de la integral es cero y la integral curvilínea no depende de la curva de integración', 'El rotor de la función es igual a cero, pero la integral curvilínea es distinta de cero',
         'La integral curvilínea y la integral de superficie del rotor de la función son distintas'],
        'Esas tres igualdades dicen que rot F = 0. Por Stokes, la circulación sobre cualquier curva cerrada es la integral del rotor (cero), así que la integral de línea no depende del camino: el campo es conservativo.', GB),
    una('Teniendo en cuenta la definición de flujo de un campo vectorial a través de una superficie cerrada que es frontera de un volumen τ, señalar cuál de las siguientes opciones <b>no es</b> correcta cuando se aplica a un campo eléctrico:',
        ['Si el flujo es negativo, el volumen τ contiene una cantidad neta de sumideros', 'Si la superficie es paralela a las líneas del campo eléctrico, el flujo es nulo',
         'Si el flujo es positivo, el volumen τ contiene una cantidad neta de fuentes o manantiales', 'Si el flujo es nulo, se dice que el campo es solenoidal', '*El flujo del campo eléctrico es una magnitud vectorial'],
        'El flujo es una integral de superficie del producto escalar F · n: da un número, una magnitud escalar. Las otras cuatro son correctas.', GB),
    una('¿Qué teorema o fórmula permite transformar una integral de superficie cerrada en una integral triple?', ['Teorema de Stokes', '*Teorema de la divergencia', 'Fórmula de Green'],
        'Divergencia (Gauss): el flujo a través de la superficie cerrada es la integral triple de div F en el volumen que encierra. Stokes pasa de una integral de línea a una de superficie, y Green de una de línea a una doble.', GB),
    varias('Marque la o las afirmaciones correctas. En integral curvilínea:',
        ['*Considerando el dominio D limitado por la curva cerrada L, el área encerrada por la curva se puede calcular como ½ ∮<sub>L</sub> (−y) dx + x dy', 'Ninguna afirmación es correcta',
         'Independiente del sentido de integración, el resultado siempre es independiente de la trayectoria', '*La fórmula de Green establece la relación existente entre la integral doble extendida en un dominio D y la integral curvilínea a lo largo de la frontera L de dicho dominio'],
        'Con P = −y y Q = x, Green da ∮ −y dx + x dy = ∬ (1 + 1) dx dy = 2·Área. La integral curvilínea en general sí depende de la trayectoria (y cambia de signo si se invierte el sentido); solo no depende cuando el campo es conservativo.', REV),
    una('Si R y T son funciones continuas y con derivadas parciales también continuas en un dominio D, la integral curvilínea ∫<sub>L</sub> R(x; y) dx + T(x; y) dy:',
        ['Es independiente de la trayectoria elegida si F = R î + T ĵ no es un campo vectorial conservativo', 'Es independiente de la trayectoria elegida si ∂²T/∂x² = ∂²R/∂y²',
         '*Es independiente de la trayectoria elegida si ∂R/∂y = ∂T/∂x', 'Es independiente de la trayectoria elegida si ∂R/∂x = ∂T/∂y', 'Ninguna es correcta'],
        'La condición es ∂R/∂y = ∂T/∂x (en un dominio simplemente conexo): entonces R dx + T dy es un diferencial exacto, el campo es conservativo y la integral solo depende de los extremos.', REV),
]

CAMPOS += [
    una('¿Cuándo una función vectorial es continua?', ['Cuando es continua la suma de las funciones que la componen, en el punto analizado', '*Cuando sus funciones componentes son continuas en el punto analizado',
        'Cuando por lo menos una de sus funciones componentes es continua en el punto analizado'],
        'Una función vectorial es continua en un punto si y solo si cada una de sus componentes lo es (el límite se toma componente a componente).', GB),
    una('¿Para qué se calcula el rotor de un campo vectorial?', ['Para averiguar la medida de la velocidad de rotación y traslación de la función en ese punto', '*Para averiguar la medida de la velocidad angular en cada punto del campo vectorial',
        'Para averiguar la cantidad de vueltas que realiza una partícula'],
        'El rotor mide la tendencia a girar del campo en cada punto: si el campo es de velocidades de un fluido, rot F es el doble de la velocidad angular local.', GB),
    una('Dado un campo vectorial conservativo, ¿cuál de las siguientes conclusiones es correcta?', ['El gradiente del campo vectorial conservativo es igual a cero', '*El rotor del campo vectorial conservativo es igual a cero',
        'El rotor del campo vectorial conservativo es distinto de cero', 'Ninguna es correcta'],
        'Si F = ∇f, entonces rot F = ∇ × ∇f = 0 (las derivadas cruzadas de f son iguales). Un campo conservativo es irrotacional.', GB),
    una('¿Cómo está compuesta la matriz jacobiana de un campo vectorial?', ['Por la derivada segunda de la función respecto de cada una de las n variables independientes',
        'Por el diferencial de la función respecto de cada una de las n variables independientes', '*En sus filas, por los vectores gradientes de las funciones componentes del campo vectorial'],
        'Para F = (f₁, …, fₘ) de n variables, la jacobiana es m × n: la fila i es ∇fᵢ = (∂fᵢ/∂x₁, …, ∂fᵢ/∂xₙ).', GB),
    una('¿Qué es una función vectorial?', ['Son funciones a las que a una variable independiente le corresponde un vector de «m − 1» componentes', '*Son funciones a las que a una variable independiente le corresponde un conjunto de «m» números reales, con m ≥ 2',
        'Son funciones donde a un vector de «n» variables independientes le corresponde un vector de «m» componentes, con n ≥ 2 y m ≥ 2'],
        'Función vectorial: una sola variable independiente (t) y un vector (f₁(t), …, fₘ(t)) con m ≥ 2. La de «n variables independientes» es la definición de campo vectorial.', GB),
    una('¿Cómo se obtiene la derivada de una función vectorial?', ['Derivando el módulo de la función', 'Derivando la unión de sus funciones escalares componentes', '*Derivando cada una de sus funciones escalares componentes'],
        'F′(t) = (f₁′(t), f₂′(t), …, fₘ′(t)): se deriva componente a componente.', GB),
    una('¿Cuál es el dominio de una función vectorial?', ['Es la suma de los dominios de las funciones escalares que la componen', '*Es la intersección de los dominios de las funciones escalares que la componen',
        'Es la unión de los dominios de las funciones escalares que la componen'],
        'Para que F(t) exista tienen que existir todas sus componentes a la vez: el dominio es la intersección de los dominios.', GB),
    una('¿Qué representa una curva plana de una función vectorial?', ['Representa la derivada de una función vectorial', 'Representa el dominio de una función vectorial', '*Representa la imagen de una función vectorial'],
        'La curva (plana en R², alabeada en R³) es el conjunto de puntos que recorre F(t): la imagen de la función.', GB),
]

EDO2 += [
    una('Sea la ecuación diferencial a·y″ + b·y′ + c·y = 0, con a, b y c constantes positivas, e y = f(x) una solución de esa ED. Indicar la afirmación correcta:',
        ['lím<sub>x→∞</sub> f(x) no existe', '*lím<sub>x→∞</sub> f(x) = 0', 'lím<sub>x→∞</sub> f(x) = −∞', 'lím<sub>x→∞</sub> f(x) = ∞'],
        'Con a, b, c > 0 las raíces de a·r² + b·r + c = 0 tienen parte real negativa (suma −b/a &lt; 0 y producto c/a > 0). Todas las soluciones son combinaciones de exponenciales que decrecen (eventualmente por senos y cosenos), así que tienden a 0.', GB),
]

EDO1 += [
    varias('Si f(x; y) = f(λx; λy), señalar la o las afirmaciones correctas:', ['Ninguna es correcta', '*dy/dx = f(x; y) es una ecuación diferencial homogénea', '*f(x; y) es una función homogénea', 'f(x; y) no es una función homogénea'],
        'f(λx; λy) = λ⁰ f(x; y): f es homogénea de grado cero, y una EDO dy/dx = f(x; y) con f homogénea de grado cero es homogénea (se resuelve con y = u·x).', REV),
]


# ───────────────────────── Práctico del campus (2º parcial) ─────────────────────────
# Las áreas llevan una figura dibujada acá (las del campus son capturas): se guardan en quiz/img/am2/ al correr el script.
import numpy as np  # noqa: E402

FIGURAS = {}
COLS = ('#2563eb', '#dc2626', '#16a34a', '#9333ea')


def region(nombre, cond, xr, yr, curvas, ancho=300, paso=1.2):
    """SVG con la región pintada (rosa, como en el campus) y las curvas con su rótulo; escalas iguales en x e y"""
    (x0, x1), (y0, y1) = xr, yr
    esc = ancho / (x1 - x0); alto = (y1 - y0) * esc
    X = lambda x: (x - x0) * esc; Y = lambda y: (y1 - y) * esc
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 {ancho + 20:.0f} {alto + 20:.0f}" width="{ancho + 20:.0f}" height="{alto + 20:.0f}" font-family="Helvetica, Arial, sans-serif">'
    s += f'<rect x="-10" y="-10" width="{ancho + 20:.0f}" height="{alto + 20:.0f}" fill="#fff"/>'
    for t in range(int(np.ceil(x0)), int(np.floor(x1)) + 1):
        s += f'<line x1="{X(t):.1f}" y1="0" x2="{X(t):.1f}" y2="{alto:.1f}" stroke="#e5e7eb" stroke-width=".6"/>'
    for t in range(int(np.ceil(y0)), int(np.floor(y1)) + 1):
        s += f'<line x1="0" y1="{Y(t):.1f}" x2="{ancho}" y2="{Y(t):.1f}" stroke="#e5e7eb" stroke-width=".6"/>'
    n = int(ancho / paso); filas = int(alto / paso)
    xs = x0 + (np.arange(n) + .5) * (x1 - x0) / n; ys = y1 - (np.arange(filas) + .5) * (y1 - y0) / filas
    XX, YY = np.meshgrid(xs, ys)
    with np.errstate(all='ignore'):
        M = cond(XX, YY)
    c = (x1 - x0) / n * esc; rects = []
    for i in range(filas):
        j = 0
        while j < n:
            if M[i][j]:
                k = j
                while k < n and M[i][k]: k += 1
                rects.append(f'<rect x="{j * c:.1f}" y="{i * c:.1f}" width="{(k - j) * c + .3:.1f}" height="{c + .3:.1f}"/>')
                j = k
            else: j += 1
    s += '<g fill="#f9a8d4" opacity=".75">' + ''.join(rects) + '</g>'
    s += f'<g stroke="#475569" stroke-width="1"><line x1="0" y1="{Y(0):.1f}" x2="{ancho}" y2="{Y(0):.1f}"/><line x1="{X(0):.1f}" y1="{alto:.1f}" x2="{X(0):.1f}" y2="0"/></g>'
    for t in range(int(np.ceil(x0)), int(np.floor(x1)) + 1):
        if t: s += f'<text x="{X(t):.1f}" y="{Y(0) + 11:.1f}" font-size="9" text-anchor="middle" fill="#475569">{t}</text>'
    for t in range(int(np.ceil(y0)), int(np.floor(y1)) + 1):
        if t: s += f'<text x="{X(0) - 4:.1f}" y="{Y(t) + 3:.1f}" font-size="9" text-anchor="end" fill="#475569">{t}</text>'
    for k, (tipo, f, rot, (rx, ry)) in enumerate(curvas):
        col = COLS[k % len(COLS)]
        if tipo == 'y':
            u = np.linspace(x0, x1, 500); v = f(u); pts = [(X(a), Y(b)) for a, b in zip(u, v) if y0 - .5 <= b <= y1 + .5]
        elif tipo == 'x':
            v = np.linspace(y0, y1, 500); u = f(v); pts = [(X(a), Y(b)) for a, b in zip(u, v) if x0 - .5 <= a <= x1 + .5]
        elif tipo == 'circ':
            cx, cy, r = f; t = np.linspace(0, 2 * np.pi, 400); pts = [(X(cx + r * np.cos(a)), Y(cy + r * np.sin(a))) for a in t]
        else:  # recta vertical x = f
            pts = [(X(f), Y(y0)), (X(f), Y(y1))]
        s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="1.6"/>'
        s += f'<text x="{X(rx):.1f}" y="{Y(ry):.1f}" font-size="11" fill="{col}" font-style="italic">{rot}</text>'
    FIGURAS[nombre] = s + '</svg>'
    return FIGURAS[nombre]


def AREA(nombre, alt, *a, h=230, **k):
    region(nombre, *a, **k)
    return FIG(nombre, alt, h)


PRAC_INT = [  # integrales dobles, triples y curvilíneas
    una('Calcular el área sombreada entre las curvas y = 4x − x², y = x e y = −½x + 2.' +
        AREA('p-area-1.svg', 'Región entre la parábola y las dos rectas', lambda x, y: (y <= 4 * x - x * x) & (y >= x) & (y >= 2 - x / 2), (-.6, 4.6), (-.6, 4.6),
             [('y', lambda u: 4 * u - u * u, 'y = 4x − x²', (2.6, 4.25)), ('y', lambda u: u, 'y = x', (3.7, 3.2)), ('y', lambda u: 2 - u / 2, 'y = −x/2 + 2', (2.6, .3))]),
        ['175 u.a.', '1325/1296 u.a.', '*175/48 u.a.', '48 u.a.', '425/162 u.a.'],
        'La parábola corta a la recta y = −x/2 + 2 en x = ½ y a y = x en x = 3; las rectas se cortan en x = 4/3. A = ∫<sub>1/2</sub><sup>4/3</sup> (4x − x² + x/2 − 2) dx + ∫<sub>4/3</sub><sup>3</sup> (3x − x²) dx = 175/48.', GBP),
    una('Calcular el área de la región del primer cuadrante que queda debajo de la parábola y = −½x² + (3/2)x + 2, por encima del eje x y fuera de la circunferencia x² + y² = 4.' +
        AREA('p-area-2.svg', 'Región bajo la parábola y fuera de la circunferencia', lambda x, y: (x >= 0) & (y >= 0) & (y <= -x * x / 2 + 1.5 * x + 2) & (x * x + y * y >= 4), (-2.6, 4.6), (-2.6, 3.6),
             [('circ', (0, 0, 2), 'x² + y² = 4', (-2.5, -2.3)), ('y', lambda u: -u * u / 2 + 1.5 * u + 2, 'y = −x²/2 + 3x/2 + 2', (1.2, 3.4))]),
        ['28/3 + π u.a.', '28/5 − π u.a.', '*28/3 − π u.a.', '28/5 + π u.a.'],
        'Debajo de la parábola, de x = 0 a x = 4 (donde corta al eje), hay ∫<sub>0</sub><sup>4</sup> (−x²/2 + 3x/2 + 2) dx = 28/3. Se le resta el cuarto de círculo de radio 2, que es π.', GBP),
    una('Calcular el área de la región del primer cuadrante que queda dentro de la circunferencia x² + y² = 9 y por encima de la parábola y = −x² − 2x + 3.' +
        AREA('p-area-3.svg', 'Región dentro de la circunferencia y sobre la parábola', lambda x, y: (x >= 0) & (y >= 0) & (x * x + y * y <= 9) & (y >= -x * x - 2 * x + 3), (-4.2, 3.6), (-3.4, 4.6),
             [('y', lambda u: -u * u - 2 * u + 3, 'y = −x² − 2x + 3', (-4.1, 4.2)), ('circ', (0, 0, 3), 'x² + y² = 9', (1.6, -3.1))]),
        ['9π/4 + 3/5 u.a.', '*9π/4 − 5/3 u.a.', '9π/4 u.a.', '9π/4 + 5/3 u.a.'],
        'El cuarto de círculo de radio 3 mide 9π/4. La parábola pasa por (0; 3) y corta al eje x en x = 1: se resta lo que queda debajo de ella, ∫<sub>0</sub><sup>1</sup> (−x² − 2x + 3) dx = 5/3.', GBP),
    una('Calcular el área encerrada entre las curvas y = 2x + 7, y = −2x + 3 e y = x² + 2x − 2.' +
        AREA('p-area-4.svg', 'Región entre la parábola y las dos rectas', lambda x, y: (y >= x * x + 2 * x - 2) & (y <= 2 * x + 7) & (y <= 3 - 2 * x), (-4.2, 2.4), (-3.4, 7.4),
             [('y', lambda u: 2 * u + 7, 'y = 2x + 7', (-4.1, 1.4)), ('y', lambda u: 3 - 2 * u, 'y = −2x + 3', (.4, 4.6)), ('y', lambda u: u * u + 2 * u - 2, 'y = x² + 2x − 2', (.3, -2.6))], ancho=230, h=330),
        ['*56/3 u.a.', '23/3 u.a.', '56 u.a.', '11 u.a.'],
        'Las rectas se cortan en x = −1; la parábola corta a y = 2x + 7 en x = −3 y a y = −2x + 3 en x = 1. A = ∫<sub>−3</sub><sup>−1</sup> (9 − x²) dx + ∫<sub>−1</sub><sup>1</sup> (5 − 4x − x²) dx = 28/3 + 28/3 = 56/3.', GBP),
    una('Calcular el área sombreada entre las curvas y = x² − 2x, y = −x + 2 e y = 0.' +
        AREA('p-area-5.svg', 'Región entre la parábola, la recta y el eje x', lambda x, y: (y <= 2 - x) & (y >= np.maximum(x * x - 2 * x, 0)), (-1.6, 3.4), (-1.6, 3.6),
             [('y', lambda u: u * u - 2 * u, 'y = x² − 2x', (2.3, 1.2)), ('y', lambda u: 2 - u, 'y = −x + 2', (-1.5, 3.2))], ancho=250),
        ['13/5 u.a.', '19 u.a.', '1/10 u.a.', '*19/6 u.a.'],
        'La recta corta a la parábola en x = −1 y al eje x en x = 2. De −1 a 0 la región va de la parábola a la recta: ∫<sub>−1</sub><sup>0</sup> (−x² + x + 2) dx = 7/6; de 0 a 2 va del eje x a la recta: un triángulo de área 2. Total 19/6.', GBP),
    una('Calcular el área comprendida entre las curvas 4y = x² y 4x = y².' +
        AREA('p-area-6.svg', 'Región entre las dos parábolas', lambda x, y: (4 * y >= x * x) & (4 * x >= y * y), (-.6, 4.8), (-.6, 4.8),
             [('y', lambda u: u * u / 4, '4y = x²', (3.6, 2.6)), ('x', lambda v: v * v / 4, '4x = y²', (1.2, 3.6))], ancho=230),
        ['*16/3 u.a.', '19/3 u.a.', '4 u.a.', '1 u.a.'],
        'Se cortan en (0; 0) y (4; 4). A = ∫<sub>0</sub><sup>4</sup> (2√x − x²/4) dx = 32/3 − 16/3 = 16/3.', GBP),
    una('Hallar, mediante la integral doble, el área sombreada entre y = 3x + 6, y = x² + 2x e y = 3.' +
        AREA('p-area-7.svg', 'Región entre la recta, la parábola y y = 3', lambda x, y: (y <= 3) & (y >= x * x + 2 * x) & (y <= 3 * x + 6), (-3.6, 1.6), (-1.6, 3.8),
             [('y', lambda u: 3 * u + 6, 'y = 3x + 6', (-3.5, 2.2)), ('y', lambda u: u * u + 2 * u, 'y = x² + 2x', (.5, .5)), ('y', lambda u: 0 * u + 3, 'y = 3', (.6, 3.25))], ancho=260),
        ['11/3 u.a.', '2 u.a.', '15 u.a.', '*15/2 u.a.'],
        'La recta corta a la parábola en x = −2 y a y = 3 en x = −1; la parábola llega a y = 3 en x = 1. A = ∫<sub>−2</sub><sup>−1</sup> (3x + 6 − x² − 2x) dx + ∫<sub>−1</sub><sup>1</sup> (3 − x² − 2x) dx = 13/6 + 16/3 = 15/2.', GBP),
    una('Calcular el área sombreada encerrada por y = x, y = 16/x, x = 8 y el eje x.' +
        AREA('p-area-8.svg', 'Región bajo y = x y bajo y = 16/x hasta x = 8', lambda x, y: (y >= 0) & (x <= 8) & (y <= x) & (y <= 16 / x), (-.6, 8.8), (-.6, 6.2),
             [('y', lambda u: u, 'y = x', (5, 5.6)), ('y', lambda u: 16 / u, 'y = 16/x', (5.6, 3.4)), ('v', 8, 'x = 8', (8.1, 5.6))]),
        ['0,6393 u.a.', '*19,09 u.a.', '9,09 u.a.', '8 u.a.'],
        'Las curvas se cortan en (4; 4). A = ∫<sub>0</sub><sup>4</sup> x dx + ∫<sub>4</sub><sup>8</sup> 16/x dx = 8 + 16 ln 2 ≈ 19,09.', GBP),
    una('Calcular el área del recinto limitado por x = −y² + 4 y x = −½y² + 1.' +
        AREA('p-area-9.svg', 'Región entre las dos parábolas horizontales', lambda x, y: (x >= 1 - y * y / 2) & (x <= 4 - y * y), (-6.2, 4.6), (-3.2, 3.2),
             [('x', lambda v: 4 - v * v, 'x = −y² + 4', (2.2, 2.4)), ('x', lambda v: 1 - v * v / 2, 'x = −y²/2 + 1', (-6, 2.7))]),
        ['4 u.a.', '8 u.a.', '12 u.a.', '*Ninguna es correcta'],
        'Se cortan donde −y² + 4 = −y²/2 + 1, o sea y = ±√6. A = ∫<sub>−√6</sub><sup>√6</sup> (3 − y²/2) dy = 4√6 ≈ 9,80 u.a., que no está entre las opciones.', GBP,
        mal='El campus daba por buena «8 u.a.», pero la cuenta da 4√6 ≈ 9,80.'),
    una('Hallar el área encerrada por la circunferencia de ecuación polar r = 4 cos θ.' +
        AREA('p-area-10.svg', 'Círculo r = 4 cos θ', lambda x, y: (x - 2) ** 2 + y * y <= 4, (-.6, 4.8), (-2.6, 2.6), [('circ', (2, 0, 2), 'r = 4 cos θ', (3, 2.2))], ancho=220),
        ['12 u.a.', '15,56 u.a.', '25,12 u.a.', '*Ninguna es correcta'],
        'Es la circunferencia (x − 2)² + y² = 4, de radio 2, que se recorre una vez con θ entre −π/2 y π/2: A = ½ ∫<sub>−π/2</sub><sup>π/2</sup> 16 cos²θ dθ = 4π ≈ 12,57 u.a. Ninguna opción es ese valor (25,12 = 8π sale de integrar θ de 0 a 2π, que recorre el círculo dos veces).', GBP,
        mal='El campus daba por buena «15,56 u.a.», pero el área es 4π ≈ 12,57.'),
    una('Hallar, mediante la integral doble, el área sombreada entre y = 4x e y = x³ en el primer cuadrante.' +
        AREA('p-area-11.svg', 'Región entre la recta y la cúbica', lambda x, y: (x >= 0) & (y <= 4 * x) & (y >= x ** 3), (-.8, 3.2), (-.8, 8.6), [('y', lambda u: 4 * u, 'y = 4x', (.4, 6.5)), ('y', lambda u: u ** 3, 'y = x³', (2.1, 4))], ancho=150, h=330),
        ['2 u.a.', '*4 u.a.', '8 u.a.', 'Ninguna es correcta'],
        'Se cortan en x = 0 y x = 2. A = ∫<sub>0</sub><sup>2</sup> (4x − x³) dx = 8 − 4 = 4.', GBP),
    una('Indicar cuál de las siguientes opciones representa el volumen comprendido por debajo del paraboloide z = 4 − x² − y², por fuera del cilindro x² + y² = 1 y por encima del plano z = 0.',
        ['V = 48π u.v.', 'V = 12π/7 u.v.', '*V = 9π/2 u.v.', 'V = 729π/8 u.v.'],
        'En cilíndricas, el paraboloide toca z = 0 en r = 2. V = ∫<sub>0</sub><sup>2π</sup> ∫<sub>1</sub><sup>2</sup> (4 − r²) r dr dθ = 2π · 9/4 = 9π/2.', GBP),
    una('Indicar cuál de las siguientes opciones representa el volumen contenido entre los paraboloides z = 4 − x² − y² y z = 9 − x² − y², por encima del plano z = 0 y por dentro del cilindro x² + y² = 4.',
        ['*62,83 u.v.', '70,01 u.v.', '37,81 u.v.', '54,29 u.v.'],
        'Dentro del cilindro (r ≤ 2) el paraboloide de abajo no baja de z = 0, y la altura entre los dos es siempre 9 − 4 = 5. V = 5 · π · 2² = 20π ≈ 62,83.', GBP),
    una('Hallar el volumen bajo la superficie z = 1/y sobre el círculo x² + y² ≤ 6y (de centro (0; 3) y radio 3).',
        ['4π u.v.', '*6π u.v.', '8π u.v.', '9π u.v.'],
        'En polares el círculo es r ≤ 6 sen θ, con θ entre 0 y π, y 1/y = 1/(r sen θ). V = ∫<sub>0</sub><sup>π</sup> ∫<sub>0</sub><sup>6 sen θ</sup> (1/(r sen θ)) r dr dθ = ∫<sub>0</sub><sup>π</sup> 6 dθ = 6π.', GBP),
    una('Calcular la integral de F(x, y) = (x − y) dx + x·y dy sobre la curva x = 4 − y², entre los puntos P(4; 0) y P(0; 2).', ['4', '3/4', '8', '*4/3'],
        'Con y = t, x = 4 − t², dx = −2t dt y t de 0 a 2: ∫<sub>0</sub><sup>2</sup> [(4 − t² − t)(−2t) + (4 − t²) t] dt = ∫<sub>0</sub><sup>2</sup> (t³ + 2t² − 4t) dt = 4 + 16/3 − 8 = 4/3.', GBP),
    una('Calcular la integral curvilínea ∫<sub>L</sub> y dx + x dy, siendo L: x = 2t, y = t + 1, con 2 ≤ t ≤ 3.', ['4', '*12', '6', '10'],
        'y dx + x dy = d(xy): el campo es conservativo y basta evaluar xy en los extremos. En t = 3, xy = 6 · 4 = 24; en t = 2, xy = 4 · 3 = 12. Resultado 12.', GBP),
    una('Indicar el valor de la integral curvilínea ∮ (x² + y) dx + x·y dy en su recorrido (en sentido antihorario) a través de la trayectoria cerrada formada por C₁: y = 4 − x² y C₂: y = 2 − x.',
        ['72/29', '*63/10', '327/10', '123/10'],
        'Por Green, ∮ P dx + Q dy = ∬ (∂Q/∂x − ∂P/∂y) dA = ∬ (y − 1) dA, con la región entre y = 2 − x e y = 4 − x² (se cortan en x = −1 y x = 2): resultado 63/10. En sentido horario da −63/10.', GBP),
    una('¿Cuál de las siguientes opciones representa el valor de la integral curvilínea ∫ (x² + 2y) dx + x·y dy a través de la trayectoria y = 2x³, en el tramo de P(0; 0) a P(2; 8)?',
        ['*5000/21', '618/21', '3500/72', '5000/49'],
        'Con y = 2x³, dy = 6x² dx: ∫<sub>0</sub><sup>2</sup> (x² + 4x³ + x · 2x³ · 6x²) dx = ∫<sub>0</sub><sup>2</sup> (x² + 4x³ + 12x⁶) dx = 8/3 + 16 + 1536/7 = 5000/21.', GBP),
]

PRAC_EDO = [  # ecuaciones diferenciales
    una('Hallar la solución de x·eˣ·y′ + (x + 1)·eˣ·y = 1 con y(−1) = 0.', ['y = −e<sup>−x</sup>(x + 1)/x', 'y = e<sup>−x</sup>(x − 1)/x', 'y = eˣ(x + 1)/x', '*y = e<sup>−x</sup>(x + 1)/x'],
        'Es lineal: el primer miembro es la derivada de x·eˣ·y. Entonces x·eˣ·y = x + C, y la condición y(−1) = 0 da C = 1: y = (x + 1)e<sup>−x</sup>/x.', GBP),
    una('Hallar la solución de y′ = y / (x + √(x·y)).', ['2(y/x)<sup>−1/2</sup> + ln(y/x) = ln x + c', '*2(y/x)<sup>−1/2</sup> − ln(y/x) = ln x + c', '2(y/x)<sup>1/2</sup> − ln(y/x) = −ln x + c', '2(y/x)<sup>1/2</sup> − ln(y/x) = ln x + c'],
        'Es homogénea: con y = u·x queda u + x u′ = u/(1 + √u), es decir (1 + √u)/(u√u) du = −dx/x. Integrando, −2u<sup>−1/2</sup> + ln u = −ln x + c, que es lo mismo que 2(y/x)<sup>−1/2</sup> − ln(y/x) = ln x + c.', GBP),
    una('Hallar la solución de x²·y′ + x·y = y³.', ['y<sup>−2</sup> = x²[(2/3)x³ + c]', '*y<sup>−2</sup> = x²[(2/3)x<sup>−3</sup> + c]', 'y<sup>−2</sup> = −x²[(2/3)x<sup>−3</sup> + c]', 'y<sup>−2</sup> = x²[(3/2)x<sup>−3</sup> + c]'],
        'Es de Bernoulli (n = 3): con z = y<sup>−2</sup> queda z′ − (2/x) z = −2/x², lineal. Su solución es z = x²[(2/3)x<sup>−3</sup> + c].', GBP),
    una('Hallar la solución de (y sen x + sen y + 1/x) dx = −(x cos y − cos x + 1/y) dy.',
        ['c = −y cos x + x sen y + ln x', 'c = −y cos x + x sen y − ln x + ln y', 'c = −y cos x + x sen y + ln x − ln y', '*c = −y cos x + x sen y + ln x + ln y', 'c = y cos x + x sen y + ln x + ln y'],
        'Pasando todo a un miembro, M = y sen x + sen y + 1/x y N = x cos y − cos x + 1/y cumplen ∂M/∂y = sen x + cos y = ∂N/∂x: es exacta. La función potencial es −y cos x + x sen y + ln x + ln y.', GBP),
    una('Hallar la solución de y′ + cotg x · y = cos x.', ['y = sen x · (2 sen²x + c)', 'y = sen x · (½ sen²x + c)', '*y = (½ sen²x + c) / sen x', 'y = (2 sen²x + c) / sen x'],
        'Lineal, con factor integrante e<sup>∫cotg x dx</sup> = sen x: (y sen x)′ = sen x cos x, así que y sen x = ½ sen²x + c.', GBP),
    una('Resolver x·dy/dx + 2y = 4x².', ['*y = x² + c/x²', 'y = x + c/x²', 'y = x²(x⁴ + c)', 'y = (1/x²)(1/x² + c)'],
        'Multiplicando por x queda (x²y)′ = 4x³, así que x²y = x⁴ + c.', GBP),
    una('Hallar la solución de x·y dy = (y² − x·y + x²) dx con y(1) = 0.', ['y/x + ln(1 − y/x) = ln x', '−y/x + ln(1 − y/x) = ln x', '*−y/x − ln(1 − y/x) = ln x', 'y/x − ln(1 − y/x) = ln x + c', 'y/x − ln(1 − y/x) = ln x'],
        'Homogénea: con y = u·x queda x u u′ = 1 − u, o sea u/(1 − u) du = dx/x. Integrando, −u − ln(1 − u) = ln x + c, y como u = 0 en x = 1, c = 0.', GBP),
    una('Resolver (1 + eˣ)·y·dy/dx = eˣ con y(0) = 1.', ['½y² = −ln(1 + eˣ) + 2', '½y² = ln(1 + eˣ) + 2', '*½y² = ln(1 + eˣ) + ½ − ln 2', '2y² = ln(1 + eˣ) + 2'],
        'Separable: y dy = eˣ/(1 + eˣ) dx, así que ½y² = ln(1 + eˣ) + C. Con y(0) = 1: ½ = ln 2 + C, C = ½ − ln 2.', GBP,
        mal='El campus daba por buena «½y² = ln(1 + eˣ) + 2», que no cumple y(0) = 1.'),
    una('Hallar la solución de (y ln x + y) dx = −(x ln x − eʸ) dy con y(1) = 2.', ['e² = x·y·ln x + eʸ', 'c = x·y·ln x − eʸ', '*−e² = x·y·ln x − eʸ', '−e² = x·y·ln x + eʸ'],
        'Es exacta: ∂(y ln x + y)/∂y = ln x + 1 = ∂(x ln x − eʸ)/∂x. La función potencial es x·y·ln x − eʸ = c, y en (1; 2) vale −e².', GBP),
    una('Resolver y′ − 2y/(x + 1) = (x + 1)².', ['y = (x + 1)²(−½x² + x + c)', 'y = (x + 1)(x + c)', '*y = (x + 1)²(x + c)', 'y = (x + 1)³ + c'],
        'Lineal, con factor integrante (x + 1)<sup>−2</sup>: [y/(x + 1)²]′ = 1, así que y = (x + 1)²(x + c).', GBP),
    una('Resolver y″ − y′ − 2y = 3e<sup>−x</sup> + x².',
        ['y = C₁e<sup>−2x</sup> + C₂e<sup>−x</sup> − xe<sup>−x</sup> − ½x² + ½x − ¾', 'y = C₁e<sup>2x</sup> + C₂e<sup>−x</sup> − ½x² + ½x − ¾',
         '*y = C₁e<sup>2x</sup> + C₂e<sup>−x</sup> − xe<sup>−x</sup> − ½x² + ½x − ¾', 'y = C₁e<sup>2x</sup> + C₂e<sup>−x</sup> + xe<sup>−x</sup> + ½x² + ½x + ¾'],
        'Raíces 2 y −1. Para x² se propone Ax² + Bx + C y sale −½x² + ½x − ¾. Para 3e<sup>−x</sup>, como −1 es raíz simple, se propone Axe<sup>−x</sup>: queda −3A = 3, A = −1.', GBP,
        mal='La clave del campus omitía el término −xe<sup>−x</sup>, que hace falta para el 3e<sup>−x</sup> del segundo miembro.'),
    una('Resolver y″ − 4y′ = e<sup>2x</sup>(cos x − 6 sen x).',
        ['y = C₁ + C₂e<sup>2x</sup> + e<sup>2x</sup>[(1/5) cos x + (6/5) sen x]', '*y = C₁ + C₂e<sup>4x</sup> + e<sup>2x</sup>[−(1/5) cos x + (6/5) sen x]',
         'y = C₁ + C₂e<sup>4x</sup> + e<sup>2x</sup>[(1/5) cos x − (6/5) sen x]', 'y = C₁ + C₂e<sup>4x</sup> + e<sup>2x</sup>[−(1/5) cos x − (6/5) sen x]'],
        'Raíces 0 y 4. Se propone e<sup>2x</sup>(A cos x + B sen x) (2 ± i no es raíz): A = −1/5 y B = 6/5.', GBP),
    una('Resolver y″ + 6y′ + 9y = e<sup>2x</sup>·x − e<sup>2x</sup>.',
        ['y = e<sup>−3x</sup>(C₁ + C₂x) + e<sup>2x</sup>(x/25 − 7/12)', '*y = e<sup>−3x</sup>(C₁ + C₂x) + e<sup>2x</sup>(x/25 − 7/125)', 'y = e<sup>−3x</sup>(C₁ + C₂x) + e<sup>2x</sup>(x/25 − 7)', 'y = e<sup>−3x</sup>(C₁ + C₂x) + e<sup>2x</sup>(−x/25 − 7/125)'],
        'Raíz doble −3. Se propone e<sup>2x</sup>(Ax + B): queda 25A x + 10A + 25B = x − 1, A = 1/25 y B = −7/125.', GBP),
    una('Resolver y″ + 4y′ + 4y = 4x·e<sup>2x</sup>.',
        ['y = (C₁ + C₂x)e<sup>−2x</sup> + (−x/4 − 1/8)e<sup>2x</sup>', 'y = (C₁ + C₂x)e<sup>2x</sup> + (x/4 − 1/8)eˣ', '*y = (C₁ + C₂x)e<sup>−2x</sup> + (x/4 − 1/8)e<sup>2x</sup>', 'y = (C₁ + C₂x)e<sup>−2x</sup> + (x/4 + 1/8)e<sup>2x</sup>'],
        'Raíz doble −2. Se propone e<sup>2x</sup>(Ax + B): queda 16A x + 8A + 16B = 4x, A = 1/4 y B = −1/8.', GBP,
        mal='El campus daba por buena (x/4 − 7/64)e<sup>2x</sup>, que no verifica la ecuación: el término independiente es −1/8.'),
    una('Resolver y″ − 4y′ + 3y = e<sup>3x</sup>·x − e<sup>3x</sup>.',
        ['y = C₁e<sup>3x</sup> + C₂eˣ + e<sup>3x</sup>(−x²/4 − 3x/4)', 'y = C₁e<sup>3x</sup> + C₂eˣ + e<sup>3x</sup>(x²/4 + 3x/4)', 'y = C₁e<sup>3x</sup> + C₂eˣ + e<sup>3x</sup>(3x²/4 − x/4)', '*y = C₁e<sup>3x</sup> + C₂eˣ + e<sup>3x</sup>(x²/4 − 3x/4)'],
        'Raíces 3 y 1. Como 3 es raíz simple, se propone x·e<sup>3x</sup>(Ax + B): A = 1/4 y B = −3/4.', GBP),
]


# ───────────────────────── 1º parcial ─────────────────────────
P1_DOM = [  # funciones de varias variables, dominio, conjuntos
    una('El dominio de definición de la función de dos variables es:', ['El conjunto de (x; y) de los valores x e y para los cuales no está definida la función z = f(x; y)',
        '*El conjunto de (x; y) de los valores x e y para los cuales está definida la función z = f(x; y)', 'El conjunto de (x; y) de los valores de la imagen de la función z = f(x; y)',
        'El conjunto de (x; y) de las funciones inversas para los cuales está indefinida la función z = f(x; y)', 'El conjunto de (x; y) de los valores del complemento de A, conjunto de partida de z = f(x; y)'],
        'El dominio es el conjunto de puntos del plano donde la fórmula da un número real.', B1),
    una('Dada la función z = ln(x + y) + √(2 − x² − y²), el dominio es:', ['Df = {(x; y) ∈ R² / y &lt; −x ∧ x² + y² ≤ 2}', 'Df = {(x; y) ∈ R² / y > −x ∧ x² + y² ≥ 2}', '*Df = {(x; y) ∈ R² / y > −x ∧ x² + y² ≤ 2}', 'Df = {(x; y) ∈ R² / y > −x ∧ x² + y² &lt; 2}'],
        'El logaritmo pide x + y > 0 (y > −x) y la raíz pide 2 − x² − y² ≥ 0 (el círculo de radio √2, borde incluido).', B1),
    una('Dada la función z = ln(x + y)·ln(3 − x − y) / √(9 − x² − y²), el dominio es:',
        ['Df = {(x; y) ∈ R² / (y > −x ∧ y &lt; −x + 3) ∧ (x² + y² ≤ 9)}', 'Df = {(x; y) ∈ R² / (y &lt; −x ∧ y &lt; −x + 3) ∧ (x² + y² &lt; 3)}', '*Df = {(x; y) ∈ R² / (y > −x ∧ y &lt; −x + 3) ∧ (x² + y² &lt; 9)}',
         'Df = {(x; y) ∈ R² / (y &lt; −x ∧ y > −x + 3) ∧ (x² + y² ≤ 3)}', 'Df = {(x; y) ∈ R² / (y &lt; −x ∧ y > −x + 3) ∧ (x² + y² &lt; 9)}'],
        'Los logaritmos piden x + y > 0 y 3 − x − y > 0 (la franja entre las dos rectas); la raíz en el denominador pide 9 − x² − y² > 0, estricto porque no puede valer cero.', B1),
    una('El lugar geométrico de todos los puntos M(x; y; z) que satisfacen x²/a² + y²/b² + z²/c² = 1 representa:', ['Ninguna es correcta', 'Un volumen en el espacio', '*Una superficie en el espacio', 'Una recta en el espacio'],
        'Es un elipsoide: una sola ecuación entre x, y, z describe una superficie. El volumen (el elipsoide «lleno») sería x²/a² + y²/b² + z²/c² ≤ 1.', B1),
    una('La figura es una esfera dibujada en el espacio, pensada como gráfica de z = f(x; y). Responder si la función cumple:' + FIG('esfera.png', 'Esfera centrada en el origen', 200), ['*No cumple el criterio de unicidad, pero sí el de existencia', 'Cumple el criterio de unicidad y el de existencia',
        'No cumple ninguno', 'Cumple el de unicidad, pero no el de existencia'],
        'Para cada (x; y) del círculo de la base hay un valor de z (existencia), pero hay dos, uno arriba y otro abajo (no hay unicidad): la esfera entera no es la gráfica de una función z = f(x; y).', B1),
    una('¿Qué es una línea y una superficie de nivel?', ['f(x; y; z) es el conjunto de todos los puntos en los que la función toma el mismo valor', 'Una línea de nivel de una superficie z',
        'Una línea de nivel es el conjunto de puntos que surgen de la intersección entre cualquier plano y la superficie z = f(x; y)',
        '*Línea de nivel es el conjunto de todos los puntos (x; y) en los que la función z = f(x; y) toma el mismo valor, y superficie de nivel es el conjunto de todos los puntos (x; y; z) en los que la función u = f(x; y; z) toma el mismo valor',
        'f(x; y) es el conjunto de todos los puntos (x; y) en donde su imagen es cero'],
        'Curva de nivel: f(x; y) = k (en el plano xy). Superficie de nivel: f(x; y; z) = k (en el espacio). La de «cualquier plano» es incorrecta: el plano tiene que ser horizontal (z = k).', B1),
    una('De la función z = f(x; y), siendo x > 0 e y &lt; 1, y del punto P(2; 1), se puede afirmar que:', ['La función está en su forma explícita y P(2; 1) es un punto interior', 'La función está en su forma implícita y P(2; 1) es un punto exterior',
        '*La función está en su forma explícita y P(2; 1) es un punto frontera'],
        'z = f(x; y) está despejada: forma explícita. P tiene y = 1, justo en el borde de y &lt; 1: todo entorno de P tiene puntos del dominio y puntos fuera, así que es un punto frontera (aunque no pertenezca al dominio).', B1),
    una('De la función f(x; y; z) = 0, siendo x > 0 ∧ y ≤ 1, y del punto P(−1; 4), se puede afirmar que:', ['La función está en su forma explícita y P(−1; 4) es un punto frontera', '*La función está en su forma implícita y P(−1; 4) es un punto exterior',
        'La función está en su forma implícita y P(−1; 4) es un punto interior'],
        'f(x; y; z) = 0 no está despejada: forma implícita. P tiene x = −1 (no cumple x > 0) e y = 4 (no cumple y ≤ 1) y hay un entorno de P sin puntos del dominio: es exterior.', B1),
    una('Un conjunto formado solo por puntos interiores es:', ['Un conjunto cerrado', 'Un conjunto conexo', '*Un conjunto abierto'], 'Abierto: todos sus puntos son interiores (ninguno de sus puntos está en la frontera).', B1),
    una('Dado el entorno reducido de centro P(1; 1) y radio 2:', ['El punto P(3; 3) pertenece al entorno reducido', '*El punto P(0; 1) pertenece al entorno reducido', 'El punto P(1; 1) pertenece al entorno reducido'],
        '(0; 1) está a distancia 1 &lt; 2 del centro. (3; 3) está a √8 ≈ 2,83 > 2. El centro no pertenece: el entorno es reducido.', B1),
    vf('Un conjunto es conexo si y solo si todo par de puntos que pertenecen al mismo puede ser unido por una poligonal incluida en él.', True,
       'Es la definición que usa la cátedra (para conjuntos abiertos): conexo es «de una sola pieza», y se puede ir de un punto a otro sin salir del conjunto.', B1),
    una('¿Qué es un conjunto simplemente conexo?', ['Un conjunto formado por la totalidad de los puntos frontera de dicho conjunto', 'Un conjunto donde dos de sus puntos pueden ser unidos por alguna poligonal íntegramente contenida en el conjunto',
        '*Cuando se puede trazar cualquier poligonal cerrada en él y puede reducirse a un punto por deformación continua sin salirse del conjunto'],
        'Simplemente conexo: conexo y sin «agujeros», toda curva cerrada se puede achicar hasta un punto sin salir del conjunto. La de dos puntos unidos por una poligonal es la definición de conexo.', B1),
]

P1_LIM = [  # límites y continuidad
    una('¿Cuál de los siguientes enunciados define el límite simultáneo de una función?',
        ['El límite de una función cuando P(x; y) tiende a P₀(x₀; y₀) es igual a L si para todo ε > 0 ∃ δ > 0 tal que |f(x; y) − L| > ε para todo ΔS > δ',
         'El límite de la función cuando P(x; y) tiende a P₀(x₀; y₀) es igual a L para todo (ε ∈ R) ∃ (δ ∈ R) tal que |f(x; y) − L| &lt; ε para todo ΔS &lt; δ',
         '*El límite de una función cuando P(x; y) tiende a P₀(x₀; y₀) es igual a L cuando para todo ε > 0 ∃ δ > 0 tal que |f(x; y) − L| &lt; ε para 0 &lt; ΔS &lt; δ'],
        'ΔS es la distancia de P a P₀. Hace falta ε y δ positivos, la distancia mayor que cero (P₀ no cuenta) y menor que δ, y la función a menos de ε de L.', B1),
    una('Si el límite doble existe en el punto P₀(x₀; y₀), la función existe en dicho punto y el límite de la función no es igual a la función en el punto, se puede decir que:',
        ['*La función no es continua y presenta una discontinuidad evitable', 'La función no es continua y presenta una discontinuidad esencial', 'La función es continua'],
        'Existe el límite pero no coincide con f(P₀): se arregla redefiniendo la función en el punto. Es evitable.', B1),
    una('Dada una función z = f(x; y) y un punto (a; b) de acumulación de su dominio, si al tratar de obtener el límite doble de f en (a; b) obtengo una indeterminación, para asegurar la existencia del límite:',
        ['Debo calcularlo usando límites sucesivos, radiales y/o a lo largo de una curva', 'No se puede calcular el límite doble en caso de obtener una indeterminación', '*Debo calcularlo usando la definición', 'Debo calcularlo usando tanto L’Hôpital como métodos algebraicos'],
        'Los límites sucesivos, radiales o por curvas solo sirven para probar que el límite NO existe (si dan distinto). Que coincidan por infinitos caminos no alcanza: para asegurar que existe hay que usar la definición (ε–δ).', B1),
    una('Dados L₁ = lím<sub>y→b</sub>(lím<sub>x→a</sub> f(x; y)) y L₂ = lím<sub>x→a</sub>(lím<sub>y→b</sub> f(x; y)), indicar cuál de las siguientes expresiones es <b>incorrecta</b>:',
        ['Pueden existir los límites reiterados y ser iguales sin que exista el doble', 'Cuando los límites sucesivos son distintos, el límite doble no existe', '*Si L₁ = L₂, me asegura la existencia del límite doble o simultáneo', 'Puede existir el límite doble sin que alguno, o ambos reiterados, exista'],
        'Que los reiterados coincidan es necesario pero no suficiente (por ejemplo, xy/(x² + y²) en el origen: los dos dan 0 y el doble no existe).', B1),
    una('¿Qué es una discontinuidad esencial?', ['Cuando existe un solo límite sucesivo y no existe la función en un punto', 'Cuando los límites sucesivos son finitos e iguales y no existe la función en un punto',
        '*Cuando el límite doble en un punto no existe y la función en dicho punto puede o no existir'],
        'Esencial: no existe el límite, así que no hay forma de redefinir la función para hacerla continua.', B1),
    una('¿Qué significa que una función sea continua y cuáles son las condiciones para serlo?',
        ['A grandes incrementos de las variables independientes de la función z = f(x; y) le corresponden pequeños incrementos de z. Para que la función sea continua debe existir el límite para P(x; y) que tiende a A(x₀; y₀) y la función puede o no estar definida en A',
         '*A pequeños incrementos de las variables independientes de la función z = f(x; y) le corresponderán pequeños incrementos de z. Para que sea continua debe existir el límite para P(x; y) que tiende a A(x₀; y₀), la función debe estar definida en A y el límite debe ser igual al valor de la función en A',
         'La función se puede graficar sin tener que levantar el lápiz del papel. Para que sea continua debe existir el límite de P(x; y) que tiende a A(x₀; y₀) y puede estar definida la función en A'],
        'Las tres condiciones: existe f(A), existe el límite en A y son iguales.', B1),
    una('Si f(x; y) y g(x; y) son dos funciones continuas en un dominio D, la función compuesta h(x; y):', ['Tiene una discontinuidad evitable', 'No es continua', 'No se puede asegurar que la función compuesta sea continua', '*Es continua', 'Tiene una discontinuidad esencial'],
        'La composición de funciones continuas es continua (donde está definida).', B1),
]

P1_DER = [  # derivadas parciales, direccional y gradiente
    una('Las derivadas parciales de z = f(x; y) son un caso particular de la derivada direccional z′<sub>α</sub>(a; b) = f′<sub>x</sub>(a; b)·cos α + f′<sub>y</sub>(a; b)·sen α. ¿Cuándo?', ['*Cuando el ángulo vale 0° o 90°', 'Cuando el ángulo vale 0° o 180°', 'Cuando el ángulo vale 90° o 270°'],
        'Con α = 0° queda f′<sub>x</sub> (dirección del eje x) y con α = 90° queda f′<sub>y</sub> (dirección del eje y).', B1),
    una('Una derivada parcial de f(x; y) se puede hallar en un punto P por definición, por propiedades o por tablas. ¿En qué caso solo se la debe hallar por definición?', ['Cuando al derivarla por propiedades o por tablas adopte valores distintos en los límites',
        'Cuando al derivarla por propiedades o por tablas se obtenga una incongruencia en la derivación', 'Cuando no aparezca en la tabla de derivadas', '*Cuando al derivarla por propiedades o por tablas se indetermine para el punto de trabajo'],
        'Si la fórmula general de la derivada queda indeterminada en ese punto (por ejemplo, 0/0 en el origen) hay que volver a la definición, con el límite del cociente incremental.', B1),
    una('Analizando la función z = f(x; y), si se incrementa la variable independiente y, se obtiene:', ['f(x + Δx; y) − f(x; y)', 'f(x + Δx; y + Δy) − f(x; y)', 'Derivada parcial z′<sub>y</sub>', 'Derivada total Δz', 'Derivada parcial z′<sub>x</sub>', '*f(x; y + Δy) − f(x; y)'],
        'Es el incremento parcial respecto de y: solo cambia y, x queda fija.', B1),
    una('¿A qué equivale el valor numérico de la derivada parcial de una función?', ['Es el valor del incremento de la función z', 'Es el valor de la tangente del ángulo que forma la recta normal a la superficie, en el punto considerado',
        '*Es el valor de la tangente del ángulo de inclinación de la recta tangente a la superficie, en el punto considerado'],
        'f′<sub>x</sub>(a; b) es la pendiente de la recta tangente a la curva que se obtiene cortando la superficie con el plano y = b.', B1),
    una('Se pide obtener la pendiente de la recta tangente a la curva de intersección de la superficie z = f(x; y) con el plano y = cte. Esa pendiente es:', ['*∂z/∂x', 'lím<sub>(x; y)→(0; c)</sub> [f(x + Δx) + c] / Δx', '[f(x + Δx; c) − f(x; c)] / Δx', '∂z/∂y'],
        'Con y fija, la curva depende solo de x: su pendiente es la derivada parcial respecto de x. El cociente incremental sin el límite no es la derivada.', B1),
    una('¿Cuál es la interpretación geométrica de la derivada direccional?', ['Representa el valor del incremento diferencial total de la función', '*Es la pendiente de la recta tangente a la superficie, en el punto considerado, en la dirección del vector S',
        'Es la pendiente de la recta tangente a la superficie, en el punto considerado, en la dirección del vector normal'],
        'Se corta la superficie con el plano vertical que contiene la dirección S: la derivada direccional es la pendiente de la tangente a esa curva.', B1),
    una('La derivada direccional en un punto P y en la dirección de α representa:', ['*La tangente trigonométrica del ángulo formado por la tangente geométrica a la función en el punto dado, según la dirección del vector que forma un ángulo α con el eje x',
        'La tangente trigonométrica del ángulo formado por la tangente geométrica a la función en el punto dado, cuya proyección sobre el plano xy forma el ángulo α con el eje y (es decir, la recta pertenece al plano que forma un ángulo α con el plano zy)',
        'La tangente trigonométrica del ángulo formado por la tangente geométrica a la función en el punto dado, según la dirección del vector normal a la superficie'],
        'Es la pendiente (tangente del ángulo de inclinación) de la recta tangente a la superficie en la dirección del versor (cos α; sen α).', B1),
    una('La derivada direccional en P₀(x₀; y₀) en la dirección S se interpreta como la pendiente, en el punto z₀ = f(x₀; y₀), de la tangente a la curva obtenida como:', ['*Intersección de la superficie z con un plano perpendicular al plano (x; y) que contiene a S',
        'Intersección de la superficie z con un plano paralelo al (x; y) que contiene a S', 'Intersección de la superficie con un plano paralelo al (x; z)'],
        'El plano es vertical (perpendicular al plano xy) y contiene la dirección S. Un plano paralelo a xy daría una curva de nivel.', B1),
    una('La derivada de una función z = f(x; y) en un punto (a; b) en la dirección de un vector v = (v₁; v₂) representa:', ['La derivada parcial de la función (a; b) en la dirección de dicho vector',
        '*La pendiente de la recta tangente a la superficie en (a; b) en la dirección de α = arctg(v₂/v₁)', 'Un caso particular de las derivadas parciales en el punto (a; b) en la dirección de dicho vector', 'La dirección de máximo crecimiento de la función'],
        'El ángulo de la dirección es α = arctg(v₂/v₁); al revés, las parciales son casos particulares de la direccional.', B1),
    una('La derivada direccional en un punto P puede obtenerse mediante el producto escalar entre el vector gradiente de la función y el versor dirección (dz/ds = ∇z · s₀) siempre que:',
        ['*Las derivadas parciales existan y la función sea diferenciable en el punto P', 'La función sea diferenciable en el punto P y las derivadas parciales no existan', 'Las derivadas parciales existan y la función no sea diferenciable en el punto P',
         'Es indistinto si la función es diferenciable en el punto P, y pueden o no existir las derivadas parciales', 'La función sea diferenciable en el punto P, y pueden o no existir las derivadas parciales'],
        'La fórmula del producto escalar sale de la diferenciabilidad. Si la función no es diferenciable, puede tener parciales y aun así la direccional no se calcula así.', B1),
    una('El vector gradiente indica:', ['El sentido de decrecimiento de la función', 'La tasa de variación de la función', '*La dirección según la cual la derivada direccional adquiere su máximo valor'],
        'El gradiente apunta hacia donde la función crece más rápido, y su módulo es ese máximo.', B1),
    una('¿Qué es el vector gradiente de una función z = f(x; y) en el punto P(x₀; y₀)?', ['Es el vector paralelo a la dirección de la recta tangente a la curva de nivel en el punto considerado', 'Es el vector que indica la dirección de crecimiento de la función y está formado por el diferencial total',
        '*Es el vector cuyas componentes son las derivadas parciales de la función valuadas en el punto, y cuya dirección indica dónde la derivada alcanza su máximo valor'],
        '∇f(P) = (f′<sub>x</sub>(P); f′<sub>y</sub>(P)). Es perpendicular, no paralelo, a la curva de nivel.', B1),
    varias('¿Qué características tiene el vector gradiente? (marcá todas las correctas)',
        ['*Siempre es perpendicular a las líneas de nivel, y mientras más cercanas estén las líneas de nivel entre sí, mayor es la pendiente y el gradiente', 'La derivada direccional es máxima en la dirección del vector gradiente, y el gradiente es tangente a las líneas de nivel',
         '*Sus componentes son las derivadas parciales de la función con respecto a las variables independientes del campo escalar, y su módulo es la máxima derivada direccional en ese punto'],
        'El gradiente es normal a las curvas de nivel (no tangente) y su módulo crece donde las curvas de nivel se juntan, porque la función cambia más en menos distancia.', B1),
    una('El gradiente de un campo escalar:', ['En un punto determinado da la dirección de mínima variación de las curvas de nivel de una gráfica', 'En un punto determinado da la dirección de nula variación de las curvas de nivel de una gráfica',
        '*En un punto determinado da la dirección de máxima variación de las curvas de nivel de una gráfica', 'En un punto determinado da la magnitud y el sentido, pero no la dirección, de la máxima variación',
        'En un punto determinado no da ninguna información respecto de la dirección de variación de las curvas de nivel'],
        'Apunta hacia donde la función cambia más rápido, perpendicular a la curva de nivel que pasa por el punto.', B1),
    una('Suponiendo la función z = f(x; y), el valor máximo de la derivada direccional se presenta cuando:', ['Es suficiente que la dirección sea paralela a uno de los ejes x o y', 'La función debe ser derivable y la dirección paralela a uno de los ejes x e y',
        'Es suficiente que la dirección sea perpendicular a la del gradiente', '*La función debe ser derivable (diferenciable) y la dirección coincide con la del gradiente', 'Es suficiente que la dirección coincida con la del gradiente'],
        'D<sub>u</sub>f = ∇f · u = |∇f| cos θ es máximo con θ = 0, pero esa fórmula vale si f es diferenciable.', B1),
    una('¿Cuánto debe valer el ángulo entre el vector gradiente y otro vector cualquiera para que la derivada direccional adquiera su máximo valor?', ['90°', '270°', '135°', '180°', '45°', '*0°'],
        'D<sub>u</sub>f = |∇f| cos θ: el máximo es con cos θ = 1, o sea θ = 0°.', B1),
    una('¿Cuánto debe valer el ángulo entre el vector gradiente y otro vector cualquiera para que la derivada direccional adquiera su mínimo valor?', ['0°', '90°', '*180°', '135°', '270°', '45°'],
        'Con θ = 180° (dirección opuesta al gradiente) cos θ = −1: la derivada direccional vale −|∇f|, el mínimo.', B1),
    una('¿En la dirección de qué vector la derivada direccional adquiere su máximo valor y cuál debe ser el ángulo entre ellos?', ['*En la dirección del vector normal a la superficie de nivel en un punto, y el ángulo debe ser 0°',
        'En la dirección del vector normal a la superficie de nivel en un punto, y el ángulo debe ser π', 'En la dirección contraria al vector normal a la superficie de nivel en un punto, y el ángulo debe ser π/2'],
        'El gradiente es normal a la superficie de nivel; la direccional es máxima en esa dirección, con ángulo 0° entre los vectores.', GB),
    una('¿En qué dirección la derivada direccional en un punto vale cero?', ['Perpendicular a la recta tangente a la línea de nivel en dicho punto', 'Perpendicular al vector normal de la superficie en dicho punto', '*En la dirección de la recta tangente a la curva de nivel en el punto considerado'],
        'A lo largo de la curva de nivel la función no cambia: la dirección tangente es perpendicular al gradiente y ahí D<sub>u</sub>f = 0.', B1),
    una('La temperatura en el punto (x; y; z) de una habitación viene dada por T(x; y; z) = 3x² − 2xy + yz en grados centígrados. Un mosquito situado en el punto P₀(1; 1; −7) tiene frío. Indicar a qué temperatura está sometido el insecto y en qué dirección y sentido debe moverse para entrar en calor lo más rápidamente posible.',
        ['La temperatura es T = −6 °C y v = (4; −5; 1)', '*La temperatura es T = −6 °C y v = (4; −9; 1)', 'Con los datos señalados no es posible realizar el cálculo', 'La temperatura es T = −2 °C y v = (4; −9; 1)'],
        'T(1; 1; −7) = 3 − 2 − 7 = −6. ∇T = (6x − 2y; −2x + z; y) = (4; −9; 1) en P₀: es la dirección de máximo aumento de temperatura.', B1),
    una('¿Qué permite comprobar el teorema de Schwarz?', ['*La igualdad de las derivadas parciales cruzadas (siempre que se compruebe su continuidad): el orden de derivación no altera la derivada, siempre que la cantidad de veces que se derive respecto de cada variable sea la misma',
        'La continuidad de las derivadas parciales cruzadas', 'La igualdad de las derivadas parciales cruzadas, donde el orden de la derivación no altera la derivada, siempre que la cantidad de veces que se derive respecto de cada variable sea por lo menos 2'],
        'Si las derivadas mixtas son continuas, f<sub>xy</sub> = f<sub>yx</sub>.', B1),
    una('¿Cuántas derivadas de n-ésimo orden tiene un campo escalar de tres variables independientes?', ['3n', '3ⁿ − 3', 'n³', '*3ⁿ', 'n³ − 3'],
        'En cada una de las n derivaciones se elige una de las 3 variables: 3 · 3 · … · 3 = 3ⁿ derivadas (contando el orden). Si son continuas, muchas coinciden por Schwarz.', B1),
    una('Si las derivadas de n-ésimo orden de z = f(x; y) son continuas, indicar cuántas de esas derivadas pueden ser diferentes.', ['2n − 1', '2ⁿ', 'n² + 1', '*n + 1'],
        'Por Schwarz solo importa cuántas veces se deriva respecto de x (de 0 a n veces): hay n + 1 posibilidades.', B1),
    una('¿Cuáles son las condiciones para que una función admita derivadas parciales en un punto?', ['*Sus derivadas parciales deben ser únicas y finitas, no siendo condición la continuidad de estas en dicho punto',
        'Sus derivadas parciales son únicas y finitas en ese punto; por ende, las funciones derivables deben ser continuas en ese punto', 'Sus derivadas parciales deben ser únicas, no necesariamente finitas, pero sí deben ser continuas en ese punto'],
        'Basta que los límites de los cocientes incrementales existan y sean finitos. En varias variables tener derivadas parciales no obliga a la función a ser continua: xy/(x² + y²) (con f(0; 0) = 0) tiene parciales en el origen y no es continua ahí.', B1),
    vf('La matriz jacobiana [[2x, −3], [6x²y², 4x³y + 1]] representa la derivada del campo vectorial F(x; y) = [x² − 3y, 2x³y² + y].', True,
       'Fila 1: ∇(x² − 3y) = (2x; −3). Fila 2: ∇(2x³y² + y) = (6x²y²; 4x³y + 1).', B1),
]

P1_DIF = [  # diferencial, diferenciabilidad, plano tangente
    una('¿Cuál es el diferencial total de una función z = f(x; y) y cómo se representa?', ['Es el infinitésimo compuesto de la función y se representa como dz', '*Es la parte principal del incremento de la función y se representa como dz = f′<sub>x</sub>(x; y) dx + f′<sub>y</sub>(x; y) dy',
        'Es el incremento total de la función y se representa como dz', 'Df = f′(x) dx'],
        'Δz = f′<sub>x</sub> Δx + f′<sub>y</sub> Δy + (infinitésimos de orden superior); la parte lineal es dz.', B1),
    una('¿Qué representa el diferencial parcial?', ['Expresa la variación de la función causada por el incremento total de la función Δz', 'Expresa la variación de la función causada por las variaciones de todas sus variables independientes',
        '*Expresa una aproximación a la variación de la función causada por el incremento de una de sus variables independientes, cuando el resto de las variables se mantiene constante'],
        'd<sub>x</sub>z = f′<sub>x</sub> dx: lo que cambia z (aproximadamente) si solo cambia x.', B1),
    una('Dada la función F = F(x; y), señalar cuál de las siguientes opciones es correcta:', ['Todas las opciones son incorrectas', 'Si la función es derivable en el punto P₀(x₀; y₀), es continua en el punto',
        'La diferenciabilidad no me asegura la derivabilidad', '*Si sus derivadas primeras son continuas en un entorno de P₀(x₀; y₀), la función es diferenciable en este punto'],
        'Parciales continuas en un entorno es la condición suficiente de diferenciabilidad. Tener derivadas parciales no asegura continuidad (en varias variables), y la diferenciabilidad sí asegura que existan las parciales.', B1),
    una('Si una función es diferenciable, entonces también será:', ['Derivable pero no necesariamente continua', '*Continua y derivable', 'Continua pero no necesariamente derivable'],
        'Diferenciable ⇒ continua y con derivadas parciales (y direccionales). La vuelta no vale.', B1),
    varias('¿Qué orientación tiene el plano tangente en el punto donde la función presenta un mínimo absoluto (siendo diferenciable)? (marcá todas las correctas)',
        ['*Paralelo al plano XY', '*Perpendicular a los planos ZY y ZX', '*Paralelo al plano que contiene al dominio de la función', 'Perpendicular a los planos XY y ZX', 'Perpendicular a los planos ZY y XY', 'Paralelo al plano ZX'],
        'En un extremo de una función diferenciable las dos parciales son cero: el plano tangente es horizontal, z = cte. Eso es lo mismo que paralelo a XY (el plano del dominio) y que perpendicular a los planos verticales ZY y ZX.', B1),
    una('El plano tangente en un punto a una superficie z = f(x; y) contiene a:', ['Solo las rectas tangentes en el punto y paralelas a los ejes x e y', 'Las rectas tangentes a las curvas contenidas en planos paralelos al plano (y; z)',
        '*Todas las rectas tangentes a las curvas de la superficie que pasan por el punto', 'Las rectas tangentes a las curvas contenidas en planos paralelos al plano (x; z)'],
        'Si la función es diferenciable, todas las curvas de la superficie que pasan por el punto tienen su recta tangente en el plano tangente. Las de los planos x = cte e y = cte son solo dos de ellas.', B1),
]

P1_COMP = [  # funciones compuestas e implícitas
    una('Si y = f(u; v), siendo u = g(r; s) y v = h(r), enuncie la regla de la cadena y el algoritmo resultante al aplicarla con respecto a la variable r.',
        ['La derivada parcial de y respecto de r es la derivada parcial de y respecto de u, por la derivada parcial de u respecto de r, más la derivada parcial de y respecto de v, por la derivada parcial (o total) de v respecto de r: ∂y/∂r = ∂y/∂u · ∂u/∂r + ∂y/∂v · ∂v/∂r',
         '*La derivada parcial de y respecto de r es la derivada parcial de y respecto de su primera variable intermedia u, por la derivada parcial de u respecto de r, más la derivada parcial de y respecto de su segunda variable intermedia v, por la derivada única (o total) de v respecto de r: ∂y/∂r = ∂y/∂u · ∂u/∂r + ∂y/∂v · dv/dr',
         'La derivada parcial de y respecto de r es la derivada total de y respecto de u, por la derivada parcial de u respecto de r, más la derivada parcial de y respecto de v, por la derivada única de v respecto de r: ∂y/∂r = dy/du · ∂u/∂r + ∂y/∂v · dv/dr'],
        'v depende solo de r, así que su derivada es total (dv/dr); u depende de r y s, así que va ∂u/∂r. Y y depende de u y v: van parciales.', B1),
    una('Sea w = f(x; y; z), siendo x = f(y) y z = f(y). La expresión dw/dy = ∂w/∂x · dx/dy + ∂w/∂y + ∂w/∂z · dz/dy representa la derivada de la función compuesta. ¿Qué diferencia hay entre dw/dy y ∂w/∂y?',
        ['∂w/∂y se calcula considerando a las demás variables como variables, mientras que dw/dy se calcula considerando a las demás como constantes', 'Ambas expresiones son iguales, ya que son derivadas de w respecto de y: es solo una cuestión de nomenclatura',
         '*∂w/∂y representa la variación de w solamente con respecto a y, mientras que dw/dy representa la variación de w considerando a todas las variables'],
        'dw/dy es la derivada total: suma el efecto directo de y (∂w/∂y) y el que llega a través de x y de z.', B1),
    una('Seleccione el tipo de función y el nombre correcto de las variables que intervienen en z = f(x; y) con x = φ₁(u; v), y = φ₂(u; v):', ['Función compuesta, donde x e y son las variables independientes y u y v son las variables intermedias',
        'Función simple, donde x e y son las variables intermedias y u y v son las variables independientes', '*Función compuesta, donde x e y son las variables intermedias y u y v son las variables independientes'],
        'z depende de u y v a través de x e y: x e y son intermedias, u y v independientes.', B1),
    una('Dada la función w = x·u − 2y·t, siendo x = sen(u + t) e y = cos(u + t):', ['Es una función implícita de dos variables independientes', 'Es un sistema de funciones implícitas', '*Es una función compuesta de dos variables independientes'],
        'w depende de x, y, u y t, pero x e y dependen de u y t: al final w es función de u y t (dos variables independientes) a través de las intermedias x e y.', B1),
    una('Seleccione el tipo de función y el nombre correcto de las variables que intervienen en f(x; y; z; u; v) = 0 con u = g(x; y; z; v):', ['Función implícita, donde z es la variable dependiente y x, y son variables independientes; u, v son constantes',
        'Función compuesta, donde x e y son variables intermedias y u, v, z son variables independientes', 'Función compuesta, donde u es la variable intermedia y y, u, v, z son variables independientes',
        '*Función implícita, donde u es la variable dependiente y x, y, v, z son variables independientes, existiendo una derivada implícita por cada variable independiente'],
        'La ecuación f = 0 define u en función de las otras cuatro, sin despejarla: hay cuatro derivadas ∂u/∂x = −f′<sub>x</sub>/f′<sub>u</sub>, etc.', B1),
    una('El sistema F₁(u; v; x; y) = 0, F₂(u; v; x; y) = 0, F₃(u; v; x; y) = 0 puede definir implícitamente a:', ['Un campo escalar f: R³ → R', 'Ninguna es correcta', 'Un campo vectorial G: R² → R²', '*Una función vectorial G: R → R³'],
        'Son tres ecuaciones con cuatro variables: se pueden despejar tres de ellas en función de la cuarta. Una variable independiente y tres dependientes es una función vectorial de R en R³.', B1),
    una('Una función compuesta de funciones vectoriales es (con F: A ⊂ Rⁿ → Rᵐ, G: B ⊂ Rᵐ → Rᵖ y F(A) ⊂ B):', ['(G∘F)⁻¹(x₁, …, xₙ) = G(F(x₁, …, xₙ))⁻¹', '(F∘G)(x₁, …, xₙ) = F(G(x₁, …, xₙ))', '(G × F)(x₁, …, xₙ) = G × (F(x₁, …, xₙ))',
        '*(G∘F)(x₁, …, xₙ) = G(F(x₁, …, xₙ))', '(G/F)(x₁, …, xₙ) = G/(F(x₁, …, xₙ))'],
        'Primero se aplica F (de Rⁿ en Rᵐ) y a ese resultado G (de Rᵐ en Rᵖ): G∘F va de Rⁿ en Rᵖ. F∘G no tiene sentido con esos espacios.', B1),
    una('Sea el triángulo de ángulos interiores α, β, φ y sus respectivos lados opuestos x, y, z. Especificar el valor de ∂α/∂x, ∂α/∂y y ∂α/∂z teniendo en cuenta el teorema del coseno.',
        ['∂α/∂x = −2x/(z sen α); ∂α/∂y = (z cos α − y)/(z sen α); ∂α/∂z = (y cos α − z)/(z sen α)', '*∂α/∂x = x/(yz sen α); ∂α/∂y = (z cos α − y)/(yz sen α); ∂α/∂z = (y cos α − z)/(yz sen α)',
         '∂α/∂x = 2x/(yz sen α); ∂α/∂y = (y cos α − z)/(yz sen α); ∂α/∂z = (z cos α − y)/(yz sen α)', '∂α/∂x = −x/(yz sen α); ∂α/∂y = (y − z cos α)/(yz sen α); ∂α/∂z = (z − y cos α)/(yz sen α)'],
        'x² = y² + z² − 2yz cos α define α implícitamente. Derivando respecto de x: 2x = 2yz sen α · ∂α/∂x. Respecto de y: 0 = 2y − 2z cos α + 2yz sen α · ∂α/∂y, así que ∂α/∂y = (z cos α − y)/(yz sen α); y lo mismo con z.', B1),
]

P1_EXT = [  # Taylor y extremos
    una('Sea Pₙ la aproximación por polinomio de Taylor de una función z = f(x; y), hasta el orden n, alrededor del punto (a; b). Para mejorar la aproximación se debería:', ['*Incrementar la cantidad de términos',
        'No se puede mejorar la aproximación: es independiente de la cantidad de términos', 'Evaluar la función en el punto (a; b), luego evaluar en Pₙ y calcular la diferencia'],
        'Más términos (mayor orden) hacen más chico el resto, al menos cerca de (a; b).', B1),
    una('¿Cómo se transforma la serie de Taylor en serie de McLaurin?', ['*Se valúa en x₀ = 0', 'Se valúa en x₀ = n!/(r!(n − r)!)', 'Se valúa en x₀ = ½', 'Se valúa en x₀ = p', 'Se valúa en x₀ = n!'],
        'McLaurin es Taylor alrededor del origen.', B1),
    una('¿En qué se diferencian la serie de Taylor y la de McLaurin?', ['La serie de Taylor utiliza solo el punto P(0; 0) para conocer el valor aproximado de la función, mientras que la de McLaurin se puede utilizar en cualquier punto que pertenezca al dominio',
        'La serie de McLaurin perfeccionó la de Taylor para no solo conocer el valor aproximado sino el valor exacto de la función en un punto conocido',
        '*La serie de Taylor permite conocer el valor aproximado de la función alrededor de cualquier punto que pertenezca al dominio, mientras que la de McLaurin lo hace con respecto al punto P(0; 0)'],
        'Son la misma fórmula; McLaurin es el caso particular del desarrollo alrededor del origen.', B1),
    una('Dada una función z = f(x; y) definida en un dominio D, con derivadas parciales continuas hasta el orden n, y (a; b) un punto interior de ese dominio, la fórmula de Taylor permite:',
        ['Obtener un valor aproximado de f(a; b), ya que f por definición es continua y tiene derivadas parciales sucesivas en (a; b)', 'Obtener un valor aproximado de f(x; y) siempre que podamos estimar un valor de error cometido en la aproximación',
         '*Obtener un valor aproximado de f(x; y) siempre que se conozca f en el punto (a; b) y sus derivadas parciales sucesivas en dicho punto', 'Obtener un valor aproximado de f(x; y) y sus derivadas parciales, siempre que se conozca el valor de la función en el punto (a; b)'],
        'Con f(a; b) y sus derivadas en (a; b) se arma el polinomio que aproxima f(x; y) cerca de (a; b).', B1),
    una('¿Qué representa la fórmula de Taylor?', ['El diferencial de orden 2 de la función', 'Las derivadas sucesivas de la función',
        '*Representa en forma aproximada a una función z = f(x; y) mediante un polinomio Pₙ(x; y), conociendo los valores de la función y sus derivadas en el punto', 'Permite conocer el valor de las derivadas de la función en un punto dado'],
        'Aproxima la función con un polinomio armado con la función y sus derivadas en un punto.', B1),
    una('¿Qué es el hessiano?', ['Es un polinomio que contiene la suma de las derivadas parciales de primer orden de la función', 'Es el nombre que reciben los puntos críticos de la función',
        '*Es el determinante de la matriz formada por las derivadas parciales de segundo orden de la función en un orden determinado'],
        'H = f<sub>xx</sub> f<sub>yy</sub> − (f<sub>xy</sub>)², el determinante de la matriz de las derivadas segundas.', B1),
    una('Según la demostración a través de la serie de Taylor para la existencia de puntos extremos, si f″<sub>xx</sub>(a; b)·f″<sub>yy</sub>(a; b) − (f″<sub>xy</sub>(a; b))² = 0 y f″<sub>xx</sub>(a; b) ≠ 0, resulta:',
        ['*No se puede asegurar si existe un extremo en P(a; b; f(a; b))', 'La función presenta un punto de ensilladura en P(a; b; f(a; b))', 'La función presenta un máximo relativo en P(a; b; f(a; b))'],
        'Con hessiano nulo el criterio no informa: hay que estudiar la función de otra manera.', B1),
    una('Según la demostración a través de la serie de Taylor, si f″<sub>xx</sub>(a; b)·f″<sub>yy</sub>(a; b) − (f″<sub>xy</sub>(a; b))² &lt; 0 y f″<sub>xx</sub>(a; b) > 0, resulta:', ['La función presenta un mínimo relativo en P(a; b; f(a; b))',
        '*La función presenta un punto de ensilladura en P(a; b; f(a; b))', 'La función presenta un máximo relativo en P(a; b; f(a; b))'],
        'Hessiano negativo: punto de ensilladura, sin importar el signo de f″<sub>xx</sub>.', B1),
    una('Según la demostración a través de la serie de Taylor, si f″<sub>xx</sub>(a; b)·f″<sub>yy</sub>(a; b) − (f″<sub>xy</sub>(a; b))² > 0 y f″<sub>xx</sub>(a; b) &lt; 0, resulta:', ['*La función presenta un máximo relativo en P(a; b; f(a; b))',
        'La función presenta un punto de ensilladura en P(a; b; f(a; b))', 'La función presenta un mínimo relativo en P(a; b; f(a; b))'],
        'Hessiano positivo: hay extremo. Con f″<sub>xx</sub> &lt; 0 la superficie es cóncava hacia abajo: máximo.', B1),
    una('Según la demostración a través de la serie de Taylor, si f″<sub>xx</sub>(a; b)·f″<sub>yy</sub>(a; b) − (f″<sub>xy</sub>(a; b))² &lt; 0 y f″<sub>xx</sub>(a; b) &lt; 0, resulta:', ['La función presenta un máximo relativo en P(a; b; f(a; b))',
        'La función presenta un mínimo relativo en P(a; b; f(a; b))', '*La función presenta un punto de ensilladura en P(a; b; f(a; b))'],
        'Hessiano negativo: ensilladura.', B1),
    una('Dada la función z = x²y + ln x − 9y, la función presenta:', ['Dos puntos críticos, en (3; −1/18) y (−3; −1/18)', '*Un punto de ensilladura en (3; −1/18; ln 3)', 'Un máximo en (3; −1/18; ln 3)', 'Un punto crítico en (−3; −1/18)'],
        'z′<sub>y</sub> = x² − 9 = 0 da x = ±3, pero el logaritmo pide x > 0: x = 3. z′<sub>x</sub> = 2xy + 1/x = 0 da y = −1/18. El hessiano es (2y − 1/x²)·0 − (2x)² = −36 &lt; 0: ensilladura, con z = ln 3.', B1),
    una('El gradiente ∇z = (−3x² + 3y) î + (−3y + 3x) ĵ corresponde a una función que presenta:', ['*Un máximo en (1; 1)', 'Un punto de ensilladura en (1; 1)', 'Un máximo en (0; 0)', 'Un mínimo en (0; 0)'],
        'Puntos críticos: y = x² y x = y, o sea (0; 0) y (1; 1). z″<sub>xx</sub> = −6x, z″<sub>yy</sub> = −3, z″<sub>xy</sub> = 3. En (1; 1), H = 18 − 9 = 9 > 0 con z″<sub>xx</sub> &lt; 0: máximo. En (0; 0), H = −9: ensilladura.', B1),
    una('El gradiente ∇z = (x² − y) î + (y² − x) ĵ corresponde a una función que presenta:', ['*Un mínimo en (1; 1)', 'Solo un punto de ensilladura', 'Un máximo en (0; 0)', 'Un mínimo en (−1; 1)', 'Un máximo en (−1; −1)'],
        'Puntos críticos (0; 0) y (1; 1). z″<sub>xx</sub> = 2x, z″<sub>yy</sub> = 2y, z″<sub>xy</sub> = −1. En (1; 1), H = 3 > 0 y z″<sub>xx</sub> > 0: mínimo. En (0; 0), H = −1: ensilladura.', B1),
    una('Dada la función z = y³/3 + x²/2 + y²/2 − 12y − x − 36, la función presenta:', ['*Un punto de ensilladura en (1; −4; −11/6) y un mínimo en (1; 3; −59)', 'Un máximo en (1; −4; −4) y un mínimo en (1; 3; −59)',
        'Dos puntos de ensilladura, en (1; −4; −11/6) y en (1; 3; −59)', 'Un punto de ensilladura en (1; 3; −11/6) y un máximo en (1; −4; 4)'],
        'z′<sub>x</sub> = x − 1, z′<sub>y</sub> = y² + y − 12: puntos (1; 3) y (1; −4). H = 1·(2y + 1): en y = 3 vale 7 (mínimo, z = −59); en y = −4 vale −7 (ensilladura, z = −11/6).', B1),
    una('Calcule los máximos y mínimos relativos y/o puntos de ensilladura de Z = (2/3)x³ − x²y + (1/3)y³ − (1/2)y² − 2y.',
        ['*En P(0; −1; 7/6) y en P(0; 2; −10/3) hay puntos sillas y en P(−2; −2; 2) hay un máximo relativo', 'En P(0; −1; 7/6) y en P(0; 2; −10/3) hay puntos sillas y en P(−2; −2; 2) hay un mínimo relativo',
         'En P(0; −1; 1/6) y en P(0; 2; −10/3) hay puntos sillas y en P(−2; −2; 2) hay un mínimo relativo', 'En P(0; −1; 1/6) y en P(0; 2; −10/3) hay puntos sillas y en P(−2; −2; 2) hay un máximo relativo'],
        'Z′<sub>x</sub> = 2x² − 2xy = 2x(x − y) y Z′<sub>y</sub> = −x² + y² − y − 2. Con x = 0: y = −1 o y = 2; con x = y: y = −2. El hessiano da negativo en (0; −1) y (0; 2), y en (−2; −2) da positivo con Z″<sub>xx</sub> = 4x − 2y = −4 &lt; 0: máximo.', B1),
    una('Dada la función z = x³ + y³ + 3y² − 3x − 9y + 2, indicar la respuesta correcta:', ['La función presenta un mínimo en (1; 1; −5) y un punto de ensilladura en (1; −3; 27)', 'La función presenta un máximo en (1; 1; −5) y un punto de ensilladura en (1; −3; 27)',
        'La función presenta un máximo en (1; 1; −5), un mínimo en (−1; −3; 31) y puntos de ensilladura en (1; −3; 27) y (−1; 1; −1)', '*La función presenta un mínimo en (1; 1; −5), un máximo en (−1; −3; 31) y puntos de ensilladura en (1; −3; 27) y (−1; 1; −1)',
        'La función presenta un mínimo en (1; 1; −5) y un máximo en (1; −3; 27)'],
        'z′<sub>x</sub> = 3x² − 3 (x = ±1) y z′<sub>y</sub> = 3y² + 6y − 9 (y = 1 o −3): cuatro puntos. H = 6x(6y + 6): (1; 1) mínimo, (−1; −3) máximo, (1; −3) y (−1; 1) sillas.', B1),
    una('Dada la función z = f(x; y) = 25 − y² − x², ¿presenta máximos y mínimos condicionados por y² + x² = 4y?', ['Presenta un mínimo condicionado en (0; 0)', '*Presenta un máximo condicionado en (0; 0) y un mínimo condicionado en (0; 4)',
        'No presenta puntos que cumplan esa condición', 'Presenta un punto sin singularidad en (0; 0)'],
        'Sobre la circunferencia x² + y² = 4y, z = 25 − 4y, con y entre 0 y 4: el máximo es en y = 0, el punto (0; 0) (z = 25), y el mínimo en y = 4, el punto (0; 4) (z = 9). Lagrange da los mismos puntos.', B1),
    una('¿Para qué valores de m la función z = x² + mxy + my² presenta extremos locales, y de qué tipo?', ['m &lt; 4, máximo', '*0 &lt; m &lt; 4, mínimo', 'm = 4, mínimo', '−4 &lt; m &lt; 0, mínimo', 'm > 0, máximo'],
        'El punto crítico es (0; 0). H = 2 · 2m − m² = m(4 − m) > 0 si 0 &lt; m &lt; 4, y z″<sub>xx</sub> = 2 > 0: mínimo.', B1),
    una('Calcule los máximos y mínimos relativos y/o puntos de ensilladura de Z = y³ − 6x²y² + (3/4)x⁴.', ['En P(0; 0) no informa, en P(1/8; 1/16) hay punto silla y en P(−1/8; 1/16) hay un mínimo relativo',
        'En P(0; 0) no informa, en P(1/8; 1/16) hay punto silla y en P(−1/8; 1/16) hay un máximo relativo', '*En P(0; 0) no informa y en P(1/8; 1/16) y en P(−1/8; 1/16) hay puntos sillas', 'En P(0; 0), P(1/8; 1/16) y P(−1/8; 1/16) hay puntos sillas'],
        'Z′<sub>x</sub> = −12xy² + 3x³ = 3x(x² − 4y²) y Z′<sub>y</sub> = 3y² − 12x²y. Salen (0; 0), donde el hessiano es 0, y (±1/8; 1/16), donde es negativo.', B1),
    una('Dada la función z = x² + xy + y² − 6x + 2, indicar la respuesta correcta:', ['La función presenta un máximo en el punto (4; −2)', 'La función presenta un máximo en el punto (−4; 2)', 'La función presenta un punto de ensilladura en el punto (4; −2)', '*La función presenta un mínimo en el punto (4; −2)'],
        '2x + y − 6 = 0 y x + 2y = 0 dan (4; −2). H = 4 − 1 = 3 > 0 y z″<sub>xx</sub> = 2 > 0: mínimo.', B1),
    una('Dada la función z = x² + y² + x²y + 4, indicar la respuesta correcta:', ['*La función presenta un mínimo en (0; 0; 4) y puntos de ensilladura en (−√2; −1; 5) y (√2; −1; 5)', 'La función presenta un mínimo en (0; 0; 4) y un punto de ensilladura en (√2; −1; 5)',
        'La función presenta un máximo en (0; 0; 4) y un punto de ensilladura en (√2; −1; 5)', 'La función presenta un máximo en (0; 0; 4), un mínimo en (−√2; −1; 5) y un punto de ensilladura en (√2; −1; 5)', 'La función presenta un máximo en (0; 0; 4) y puntos de ensilladura en (−√2; −1; 5) y (√2; −1; 5)'],
        'z′<sub>x</sub> = 2x(1 + y) y z′<sub>y</sub> = 2y + x²: (0; 0) y (±√2; −1). H = (2 + 2y)·2 − 4x²: en (0; 0) vale 4 (mínimo); en (±√2; −1) vale −8 (sillas).', B1),
    una('Sea la función z = xy³ + 2x⁴ + y³ + 6y². Los puntos del plano xy en los cuales el gradiente de la función es nulo son:', ['PC₁(0; 0), PC₂(1; −2), PC₃(−2; 4), PC₄(0; 1)', 'PC₁(0; 0), PC₂(−1; 2), PC₃(2; −4)', '*PC₁(0; 0), PC₂(1; −2), PC₃(−2; 4)',
        'PC₁(0; 0), PC₂(−1; −2), PC₃(−2; −4), PC₄(1; 0)', 'PC₁(0; 0), PC₂(−1; −2), PC₃(2; 4)'],
        'z′<sub>x</sub> = y³ + 8x³ = 0 da y = −2x. z′<sub>y</sub> = 3y(xy + y + 4) = 0: con y = 0 sale (0; 0), y con xy + y + 4 = 0 e y = −2x queda x² + x − 2 = 0, o sea x = 1 o x = −2: (1; −2) y (−2; 4).', B1),
    una('Sea la función z = 2x³ − 9xy + 16y³; calcular sus extremos y puntos de ensilladura e indicar la opción correcta:', ['La función presenta un mínimo en P(3/4; 3/8; −27/32) y un máximo en P(1/4; 3/4; 0)', 'La función presenta un mínimo en P(1/3; 4/3; −3/2) y un máximo en P(0; 0; 0)',
        'La función presenta un máximo en P(4/3; 3/8; 27/32) y un punto de ensilladura en P(1/4; 3/4; 0)', '*La función presenta un mínimo en P(3/4; 3/8; −27/32) y un punto de ensilladura en P(0; 0; 0)'],
        '6x² = 9y y 48y² = 9x dan (0; 0) y (3/4; 3/8). H = 12x · 96y − 81: en (0; 0) es −81 (silla) y en (3/4; 3/8) es 243 > 0 con z″<sub>xx</sub> > 0 (mínimo, z = −27/32).', B1),
    una('Sea la función z = 3xy − x²y − xy²; calcular sus extremos y puntos de ensilladura e indicar la opción correcta:', ['La función presenta un máximo y un mínimo relativo', 'La función presenta 2 máximos relativos y 2 puntos de ensilladura',
        'La función presenta 3 extremos relativos y un punto de ensilladura', '*La función presenta un máximo relativo en (1; 1; 1) y tres puntos de ensilladura'],
        'z′<sub>x</sub> = y(3 − 2x − y) y z′<sub>y</sub> = x(3 − x − 2y): puntos (0; 0), (3; 0), (0; 3) y (1; 1). En los tres primeros el hessiano es −9 (sillas); en (1; 1) es 3 > 0 con z″<sub>xx</sub> = −2 &lt; 0: máximo.', B1,
        mal='Ninguna de las tres opciones del campus era correcta: hay un solo extremo y tres sillas.'),
    una('Dada la función z = x² − y², indicar la respuesta correcta:', ['La función presenta un mínimo en el punto (0; 0)', '*La función presenta un punto de ensilladura en el punto (0; 0)', 'La función no presenta puntos críticos', 'La función presenta un máximo en el punto (0; 0)'],
        'El único punto crítico es (0; 0) y H = 2 · (−2) = −4 &lt; 0: es la silla de montar típica.', B1),
]


# ───────────────────────── Armado ─────────────────────────
OPER_CLAVES = ('rotor', 'nabla', 'irrotacional', 'solenoidal', 'Laplace', 'divergencia', 'armónica', 'Hamilton', 'conservativo')
OPER = [q for q in CAMPOS if any(c in q['en'] for c in OPER_CLAVES)]
FVEC = [q for q in CAMPOS if q not in OPER]

S_FVEC = ('Funciones vectoriales y campos', 'Clasificación de funciones (campo escalar, función vectorial, campo vectorial), curvas, dominio, límite, continuidad, derivada y matriz jacobiana.', FVEC)
P1 = [('Funciones de varias variables y conjuntos', 'Dominio, curvas y superficies de nivel, forma explícita e implícita, puntos interiores, frontera y exteriores, conjuntos abiertos y conexos.', P1_DOM),
      ('Límites y continuidad', 'Límite doble, límites reiterados y radiales, continuidad y tipos de discontinuidad.', P1_LIM),
      ('Derivadas parciales, direccional y gradiente', 'Interpretación geométrica, gradiente, máxima derivada direccional, Schwarz y derivadas sucesivas.', P1_DER),
      ('Diferencial y diferenciabilidad', 'Diferencial total y parcial, diferenciabilidad y continuidad, plano tangente.', P1_DIF),
      ('Funciones compuestas e implícitas', 'Regla de la cadena, variables intermedias e independientes, funciones definidas implícitamente.', P1_COMP),
      S_FVEC,
      ('Taylor y extremos', 'Polinomio de Taylor y McLaurin, hessiano, máximos, mínimos, sillas y extremos condicionados.', P1_EXT)]
P2 = [('Integrales múltiples', 'Integrales dobles y triples, dominios regulares, propiedades y cambios de variables (polares, cilíndricas y esféricas).', MULT),
      ('Integrales curvilíneas y de superficie', 'Integral de línea, independencia del camino, Green, Stokes, flujo y teorema de la divergencia.', CURV),
      ('Operadores de campos vectoriales', 'Nabla, gradiente, divergencia, rotor, laplaciano, campos conservativos, irrotacionales y solenoidales.', OPER),
      S_FVEC,
      ('EDO de primer orden', 'Variables separables, homogéneas, exactas, lineales y Bernoulli.', EDO1),
      ('EDO de segundo orden', 'Lineales homogéneas y no homogéneas a coeficientes constantes: ecuación característica, coeficientes indeterminados, variación de parámetros, wronskiano.', EDO2),
      ('Práctico: integrales', 'Las preguntas de cuentas del 2º parcial práctico del campus: áreas, volúmenes e integrales curvilíneas, resueltas.', PRAC_INT),
      ('Práctico: ecuaciones diferenciales', 'Las ecuaciones diferenciales del 2º parcial práctico del campus, resueltas.', PRAC_EDO)]


def armar():
    sec = lambda lista: [dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in lista]
    return {
        'am2-1er-parcial': dict(titulo='AM2 · 1º parcial', descripcion='Funciones de varias variables, límites, derivadas, diferenciabilidad, compuestas, implícitas, Taylor y extremos: las preguntas del campus, con el porqué.', secciones=sec(P1)),
        'am2-2do-parcial': dict(titulo='AM2 · 2º parcial', descripcion='Integrales múltiples, curvilíneas y de superficie, campos vectoriales y ecuaciones diferenciales: el teórico del campus y las cuentas del práctico, con el porqué.', secciones=sec(P2)),
        'am2-final': dict(titulo='AM2 · Final', descripcion='Las preguntas de los dos parciales juntas, para repasar toda la materia.', secciones=sec(P1 + [s for s in P2 if s is not S_FVEC])),
    }


def documento(q, cual):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Análisis Matemático II · ')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de los parciales teóricos del campus (el banco de capturas del 1º parcial y unos cuarenta intentos del 2º, de 2020 a 2024) y las cuentas del 2º parcial práctico del campus (2020 y 2021), agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con el apunte del teórico y las cuentas se comprobaron una por una. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.')
    doc = doc.replace('<span class="chip">0 de práctica</span>', '')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span>', '', doc)
    doc = doc.replace(' Al costado de cada una dice de dónde sale; las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' Al costado de cada una dice de dónde sale.')
    doc = doc.replace('src="quiz/', f'src="file://{RAIZ}/quiz/')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    carpeta = os.path.join(RAIZ, 'quiz', 'img', 'am2')
    os.makedirs(carpeta, exist_ok=True)
    for nombre, svg in FIGURAS.items():
        with open(os.path.join(carpeta, nombre), 'w', encoding='utf-8') as f:
            f.write(svg)
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                if p['tipo'] != 'escribir':
                    assert sum(v for _, v in p['op']) >= 1, p['en'][:60]
                    if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        total = sum(len(s['preguntas']) for s in q['secciones'])
        print(f'quiz/{nombre}.json', total, 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, sub in (('am2-1er-parcial', '1º parcial', 'p1'), ('am2-2do-parcial', '2º parcial', 'p2')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, sub, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Análisis Matemático II · Banco de preguntas del {cual}', f'AM2 · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
