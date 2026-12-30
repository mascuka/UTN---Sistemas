#!/usr/bin/env python3
"""Análisis Numérico (22) · finales escritos «en papel», resueltos a mano (07/03/24, 07/08/24, 18/12/24, 19/02/25).
La hoja de la cátedra pasada en limpio (dos ejercicios: un método numérico y un sistema LTI) con la resolución a mano
encima, y abajo de la línea punteada el desarrollo: la tabla de iteraciones de Newton-Raphson o de Euler mejorado
(con 4 decimales, como pide la hoja) y la convolución por intervalos con su gráfico.
Los métodos y las convoluciones se comprueban al correr el script.
Salida: material/analisis-numerico/final/final-<fecha>-resuelto.pdf
Uso, desde la raíz:  python3 herramientas/quiz/an_finales.py
"""
import math, os, sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from an_papel import *            # noqa: E402,F401,F403
import an_papel as P              # noqa: E402
from an_p1 import fig_espectro, dev_filtro   # noqa: E402

E = math.e


def nr(f, df, x0, tol=1e-3, crit='dx', d=4):
    """Newton-Raphson redondeando a d decimales en cada paso, como se hace a mano"""
    filas, x = [], x0
    for i in range(40):
        fx, dfx = round(f(x), d), round(df(x), d)
        x1 = round(x - fx / dfx, d); dx = round(abs(x1 - x), d)
        filas.append((i, x, fx, dfx, x1, dx, round(f(x1), d)))
        if (dx <= tol) if crit == 'dx' else (abs(round(f(x1), d)) <= tol): return filas
        x = x1
    raise AssertionError('no converge')


def tabla_nr(filas, dy=False):
    enc = ['i', 'x<sub>i</sub>', 'f(x<sub>i</sub>)', 'f′(x<sub>i</sub>)', 'x<sub>i+1</sub>', '|x<sub>i+1</sub> − x<sub>i</sub>|'] + (['f(x<sub>i+1</sub>)'] if dy else [])
    return tabla(enc, [(i, n4(x), n4(fx), n4(dfx), n4(x1), n4(dx)) + ((n4(fy),) if dy else ()) for i, x, fx, dfx, x1, dx, fy in filas], resaltar=(len(filas) - 1,))


def fig_f(f, xr, yr, raiz, ticks, rot='f(x)', x0=None):
    tx = [(raiz, n4(raiz))] + [(t, fmt(t)) for t in ticks]
    return P.senal([(xr[0], xr[1], np.vectorize(f))], [], xr, yr, ancho=240, alto=95, ticks=tx, rot_x='x', textos=[((xr[0] + .05 * (xr[1] - xr[0]), yr[1] * .85), rot)],
                   lineas=[((raiz, yr[0] * .3), (raiz, yr[1] * .3))] + ([((x0, 0), (x0, f(x0)))] if x0 is not None else []))


def hoja(fecha, *ejs):
    return cab('Examen Final', fecha, nota=None) + ''.join(ejs) + '</div>'


# ───────────────────────── 07/03/2024 ─────────────────────────
def f240307():
    f = lambda x: math.log(x + 10) - .1 * x * x + x - 4.5
    df = lambda x: 1 / (x + 10) - .2 * x + 1
    filas = nr(f, df, 0); r = filas[-1][4]
    assert abs(r - 2.6767) < 1e-4
    h = hoja('07/03/24',
             ej(1, 'Dadas las funciones de ingresos y egresos de una empresa, ambas expresadas en millones de pesos y con respecto al tiempo en años. '
                '<mark>Se pide determinar cuando la ganancia superará los 2 millones.</mark> Considerar el tiempo inicial 0. Utilizar una precisión de dx&lt;=10-3',
                fm('Ingresos = ln(x+10) + 2,5'), fm('Egresos = 0,1.x<sup>2</sup> - x + 5'),
                mano('f(x) = ln(x + 10) − 0,1x² + x − 4,5 = 0 ; Newton-Raphson desde x₀ = 0 → ' + box(f'x = {n4(r)} años') + ATRAS)),
             ej(2, '<mark>Se pide calcular la salida del sistema LTI y(t) = x(t)*h(t) utilizando la propiedad de convolución</mark> de la Transformada de Fourier a partir de las siguientes señales:',
                fm(m('x(t) = j.sen(3t) + 2cos(5t) − 1')), fm(m('h(t) = 1/2 . ' + F('sen(πt)', 'πt'))),
                mano('H(ω) = ½ si |ω| &lt; π ≈ 3,14 → pasan ω = ±3 y 0 ; se corta ±5 → ' + box('y(t) = ' + F('j', '2') + 'sen(3t) − ½') + ATRAS)))
    d1 = dev_mano('Ganancia = Ingresos − Egresos = ln(x + 10) + 2,5 − 0,1x² + x − 5. Que supere 2 millones: G(x) = 2 →',
                  'f(x) = ln(x + 10) − 0,1x² + x − 4,5 = 0 ; f′(x) = ' + F('1', 'x + 10') + ' − 0,2x + 1',
                  'Newton-Raphson: x<sub>i+1</sub> = x<sub>i</sub> − ' + F('f(x<sub>i</sub>)', 'f′(x<sub>i</sub>)') + ', desde el tiempo inicial x₀ = 0, hasta |x<sub>i+1</sub> − x<sub>i</sub>| ≤ 10<sup>−3</sup>:') + \
        tabla_nr(filas) + figs((fig_f(f, (-.5, 6), (-2.6, 1.4), r, [0, 2, 4], 'f(x) = G(x) − 2'), 'la raíz es donde la ganancia llega a 2')) + \
        dev_mano(f'La ganancia supera los 2 millones a partir de x ≈ {n4(r)} años (f pasa de negativa a positiva: antes de ese momento G &lt; 2).')
    fX = fig_espectro([(-5, 1.4, '2π'), (-3, -1.1, '−π'), (0, -2.2, '−2π'), (3, 1.1, 'π'), (5, 1.4, '2π')], math.pi, 1, 6.3, [(-5, '−5'), (-3, '−3'), (-math.pi, '−π'), (3, '3'), (math.pi, 'π'), (5, '5')])
    d2 = dev_filtro('j·sen(3t) = ' + F('j', '2j') + '(e<sup>j3t</sup> − e<sup>−j3t</sup>) = ½e<sup>j3t</sup> − ½e<sup>−j3t</sup> ; 2cos(5t) = e<sup>j5t</sup> + e<sup>−j5t</sup>',
                    'πδ(ω − 3) − πδ(ω + 3) + 2πδ(ω − 5) + 2πδ(ω + 5) − 2πδ(ω)', '½ si |ω| &lt; π ; 0 si |ω| &gt; π (½·' + F('sen πt', 'πt') + ')',
                    'π = 3,1416 &gt; 3 → H(±3) = ½ ; H(0) = ½ ; H(±5) = 0', '½πδ(ω − 3) − ½πδ(ω + 3) − πδ(ω)', F('j', '2') + 'sen(3t) − ½', fX,
                    ('Por Euler: ¼e<sup>j3t</sup> − ¼e<sup>−j3t</sup> = ' + F('j', '2') + '·sen(3t) (la parte imaginaria de x pasa entera, a la mitad).',))
    return h + desarrollo('Examen final · 07/03/2024', [('1', '', d1), ('2', '', d2)])


# ───────────────────────── 07/08/2024 ─────────────────────────
def f240807():
    f = lambda x: x * x - 3 * x - 2 - math.log(x + 1)
    df = lambda x: 2 * x - 3 - 1 / (x + 1)
    filas = nr(f, df, 4); r = filas[-1][4]
    assert abs(r - 3.9172) < 1e-4
    y = lambda t: .5 * (np.exp(-t) - np.exp(2 - 3 * t)) * u(t - 1)
    tt = np.array([0, 1.5, 2, 4])
    P.igual(P.conv_num(lambda t: np.exp(-t) * u(t - 1), lambda t: np.exp(-3 * t) * u(t), tt, lim=(1, 30)), y(tt), 1e-3, 'f0807 ej2')
    tab = [(x, n4(f(x))) for x in range(0, 6)]
    h = hoja('07/08/24',
             ej(1, 'Dadas las funciones de oferta y demanda de paquetes turísticos durante el transcurso de un año, se espera que la demanda supere a la oferta en algún momento por lo cual, '
                '<mark>se pide determinar el momento en que ello sucede.</mark><br>Ambas funciones están expresadas en miles de paquetes con respecto al tiempo en meses. Considerar el tiempo inicial 0. '
                'Utilizar una precisión de dx&lt;=10<sup>-3</sup>', fm('Oferta = ln(x+1) + 4'), fm('Demanda = x<sup>2</sup> - 3x + 2'),
                mano('f(x) = x² − 3x − 2 − ln(x + 1) = 0 ; cambia de signo entre 3 y 4 → NR desde x₀ = 4 → ' + box(f'x = {n4(r)} meses') + ATRAS)),
             ej(2, '<mark>Se pide encontrar la salida del sistema LTI</mark> y(t) = x(t)*h(t) a partir de las siguientes señales:',
                fm(m('x(t) = e<sup>-t</sup>u(t-1)')), fm(m('h(t) = e<sup>-3t</sup>u(t)')),
                mano('y(t) = ½(e<sup>−t</sup> − e<sup>2−3t</sup>)·u(t − 1)' + ATRAS)))
    d1 = dev_mano('La demanda supera a la oferta cuando Demanda − Oferta pasa a ser positiva: f(x) = x² − 3x + 2 − ln(x + 1) − 4 = x² − 3x − 2 − ln(x + 1) ; f′(x) = 2x − 3 − ' + F('1', 'x + 1'),
                  'Desde el tiempo inicial tabulo f (en x = 0 la oferta es mayor: f(0) = −2):') + tabla(['x', 'f(x)'], tab, resaltar=(4,)) + \
        dev_mano('Cambia de signo entre 3 y 4. (Si arranco Newton en x₀ = 0, f′(0) = −4 y el método se va a x = −0,5, un tiempo negativo: por eso tomo x₀ = 4, el extremo con f·f″ &gt; 0.)',
                 'Newton-Raphson: x<sub>i+1</sub> = x<sub>i</sub> − f(x<sub>i</sub>)/f′(x<sub>i</sub>) hasta |x<sub>i+1</sub> − x<sub>i</sub>| ≤ 10<sup>−3</sup>:') + tabla_nr(filas) + \
        figs((fig_f(f, (-.5, 5.2), (-5.6, 6.5), r, [1, 2, 3, 5], 'Demanda − Oferta'), 'f(x)')) + \
        dev_mano(f'La demanda supera a la oferta a partir de x ≈ {n4(r)} meses (casi a fines del 4º mes), con unos {n4(math.log(r + 1) + 4, 3)} miles de paquetes.')
    fy = P.senal([(1, 6, lambda t: y(t))], [], (-.5, 6), (-.01, .065), ancho=220, alto=80, ticks=[1, 2, 3, 4], yticks=[(y(1 + math.log(3) / 2), n4(y(1 + math.log(3) / 2), 3))])
    d2 = dev_mano('y(t) = ∫ x(τ)·h(t − τ) dτ = ∫ e<sup>−τ</sup>u(τ − 1)·e<sup>−3(t−τ)</sup>u(t − τ) dτ : no nulo si τ ≥ 1 y τ ≤ t',
                  'Intervalo 1: t &lt; 1 → no se superponen → y = 0',
                  'Intervalo 2: t ≥ 1 → y = ∫<sub>1</sub><sup>t</sup> e<sup>−τ</sup>e<sup>−3t+3τ</sup> dτ = e<sup>−3t</sup>∫<sub>1</sub><sup>t</sup> e<sup>2τ</sup> dτ = ' + F('e<sup>−3t</sup>', '2') + '(e<sup>2t</sup> − e<sup>2</sup>)',
                  box('y(t) = ½(e<sup>−t</sup> − e<sup>2−3t</sup>)·u(t − 1)') + ' : arranca en 0 en t = 1, sube hasta t = 1 + ½ln 3 ≈ 1,55 y después decae.') + figs((fy, 'y(t)'))
    return h + desarrollo('Examen final · 07/08/2024', [('1', '', d1), ('2', '', d2)])


# ───────────────────────── 18/12/2024 ─────────────────────────
def f241218():
    g = lambda x, y: 24 - 2 * x * x + 3 * x / y
    x, y, hh, filas = 2.5, 15.0, .25, []
    for i in range(2):
        k1 = round(g(x, y), 4); yp = round(y + hh * k1, 4); k2 = round(g(x + hh, yp), 4); y1 = round(y + hh / 2 * (k1 + k2), 4)
        filas.append((i, x, y, k1, yp, k2, y1)); x, y = x + hh, y1
    assert abs(y - 19.6407) < 1e-4
    yy = lambda t: 2 * np.exp(t + 1) * u(t + 4) - 2 * np.exp(t + 2) * u(t + 5) + (np.exp(t) - np.exp(-2 * t - 9)) / 3 * u(t + 3)
    tt = np.array([-4.5, -3.5, -2, 0, 1])
    P.igual(P.conv_num(lambda t: np.exp(t) * u(t + 3), lambda t: np.exp(-2 * t) * u(t), tt, imps_h=[(-1, 2), (-2, -2)], lim=(-3, 3)), yy(tt), 2e-3, 'f1218 ej2')
    h = hoja('18/12/24',
             ej(1, 'Dada la siguiente ecuación diferencial: y’ + 2x<sup>2</sup> - 3x/y = 24',
                '<p class="sub"><mark>Encontrar el valor de y para x= 3, realizando dos pasos del método de Euler Mejorado</mark> y sabiendo que y(2,5) = 15. Utilizar 4 decimales para los cálculos.</p>',
                mano("y′ = 24 − 2x² + 3x/y ; h = (3 − 2,5)/2 = 0,25 ; y(2,75) ≈ 17,6667 ; " + box('y(3) ≈ 19,6407') + ATRAS)),
             ej(2, '<mark>Se pide encontrar la salida del sistema LTI</mark> y(t) = x(t)*h(t) a partir de las siguientes señales:',
                fm(m('x(t) = e<sup>t</sup>. u(t + 3)')), fm(m('h(t) = 2 [ δ(t + 1) − δ(t + 2) ] + e<sup>−2t</sup>. u(t)')),
                mano('y(t) = 2e<sup>t+1</sup>u(t + 4) − 2e<sup>t+2</sup>u(t + 5) + ⅓(e<sup>t</sup> − e<sup>−2t−9</sup>)·u(t + 3)' + ATRAS)))
    d1 = dev_mano("Despejo: y′ = f(x, y) = 24 − 2x² + " + F('3x', 'y') + " ; x₀ = 2,5 ; y₀ = 15 ; dos pasos hasta x = 3 → h = 0,25",
                  'Euler mejorado (Heun): predigo con Euler y corrijo con el promedio de las pendientes:',
                  'k₁ = f(x<sub>i</sub>, y<sub>i</sub>) ; y* = y<sub>i</sub> + h·k₁ ; k₂ = f(x<sub>i</sub> + h, y*) ; y<sub>i+1</sub> = y<sub>i</sub> + ' + F('h', '2') + '(k₁ + k₂)') + \
        tabla(['i', 'x<sub>i</sub>', 'y<sub>i</sub>', 'k₁', 'y*', 'k₂', 'y<sub>i+1</sub>'], [(i, n4(x, 2), n4(y), n4(k1), n4(yp), n4(k2), n4(y1)) for i, x, y, k1, yp, k2, y1 in filas], resaltar=(1,)) + \
        dev_mano('Paso 1: k₁ = 24 − 12,5 + 0,5 = 12 ; y* = 15 + 0,25·12 = 18 ; k₂ = 24 − 15,125 + 8,25/18 = 9,3333 ; y₁ = 15 + 0,125·21,3333 = 17,6667',
                 'Paso 2: k₁ = 24 − 15,125 + 8,25/17,6667 = 9,342 ; y* = 20,0022 ; k₂ = 24 − 18 + 9/20,0022 = 6,45 ; y₂ = 17,6667 + 0,125·15,792 = 19,6407',
                 box('y(3) ≈ 19,6407'))
    fy = P.senal([(-5, -4, lambda t: yy(t)), (-4, -3, lambda t: yy(t)), (-3, 1, lambda t: yy(t))], [], (-5.5, 1.2), (-.3, .25), ancho=240, alto=90, ticks=[-5, -4, -3, -1],
                 yticks=[(-2 * np.exp(-3), '−2e<tspan font-size="8">−3</tspan>')])
    d2 = dev_mano('Impulsos: x * 2δ(t + 1) = 2x(t + 1) = 2e<sup>t+1</sup>u(t + 4) ; x * [−2δ(t + 2)] = −2x(t + 2) = −2e<sup>t+2</sup>u(t + 5)',
                  'Parte e<sup>−2t</sup>u(t): y₃ = ∫ e<sup>τ</sup>u(τ + 3)·e<sup>−2(t−τ)</sup>u(t − τ) dτ : no nulo si −3 ≤ τ ≤ t',
                  'Intervalo 1: t &lt; −3 → y₃ = 0 ; Intervalo 2: t ≥ −3 → y₃ = e<sup>−2t</sup>∫<sub>−3</sub><sup>t</sup> e<sup>3τ</sup> dτ = ' + F('e<sup>−2t</sup>', '3') + '(e<sup>3t</sup> − e<sup>−9</sup>) = ⅓(e<sup>t</sup> − e<sup>−2t−9</sup>)',
                  'y(t) = −2e<sup>t+2</sup> si −5 ≤ t &lt; −4 ; 2e<sup>t+1</sup> − 2e<sup>t+2</sup> = −2e<sup>t+1</sup>(e − 1) si −4 ≤ t &lt; −3 ; más ⅓(e<sup>t</sup> − e<sup>−2t−9</sup>) desde t = −3.') + figs((fy, 'y(t)'))
    return h + desarrollo('Examen final · 18/12/2024', [('1', '', d1), ('2', '', d2)])


# ───────────────────────── 19/02/2025 ─────────────────────────
def f250219():
    f = lambda x: .5 * x * x - 2 * x - 6 - 2 * math.exp(.1 * x)
    df = lambda x: x - 2 - .2 * math.exp(.1 * x)
    filas = nr(f, df, 7, crit='dy'); r = filas[-1][4]
    assert abs(r - 6.8961) < 1e-4
    x = lambda t: np.exp(-t) * (u(t + 5) - u(t + 3))
    h2 = lambda t: np.exp(-5 * t) * (u(t - 1) - u(t - 3))
    y2 = lambda t: np.where((t >= -4) & (t < -2), (np.exp(-t - 4) - np.exp(-5 * t - 20)) / 4, 0) + np.where((t >= -2) & (t < 0), (np.exp(-5 * t - 12) - np.exp(-t - 12)) / 4, 0)
    tt = np.array([-4.5, -3.5, -2.5, -1, -.3, .5])
    P.igual(P.conv_num(x, h2, tt, lim=(-5, -3)), y2(tt), 1e-3, 'f0219 ej2')
    tab = [(k, n4(f(k))) for k in range(0, 9)]
    h = hoja('19/02/2025',
             ej(1, 'Dadas las siguientes ecuaciones no lineales:',
                fm('Ingresos: f(x) = ½.x<sup>2</sup> - 2.x + 5 &nbsp;&nbsp; x: tiempo en meses, Ingreso expresado en millones de $'),
                fm('Costos: f(x) = 10 + 2. e<sup>0,1x</sup> &nbsp;&nbsp; x: tiempo en meses. Costo expresado en millones de $'),
                '<p class="sub"><mark>Encontrar el momento en que el ingreso supera a los costos por $1.000.000.</mark> Utilizar 4 decimales para los cálculos y un dy &lt;=10<sup>-3</sup></p>',
                mano('f(x) = ½x² − 2x − 6 − 2e<sup>0,1x</sup> = 0 ; cambia de signo entre 6 y 7 → NR desde x₀ = 7 → ' + box(f'x = {n4(r)} meses') + ATRAS)),
             ej(2, '<mark>Se pide encontrar la salida del sistema LTI</mark> y(t) = x(t)*h(t) a partir de las siguientes señales:',
                fm(m('x(t) = e<sup>−t</sup>. [u(t + 5) − u(t + 3)]')), fm(m('h(t) = e<sup>−5t</sup> [ u(t − 1) − u(t − 3) ] + δ(t)')),
                mano('y(t) = x(t) + ¼(e<sup>−t−4</sup> − e<sup>−5t−20</sup>) en [−4 ; −2) + ¼(e<sup>−5t−12</sup> − e<sup>−t−12</sup>) en [−2 ; 0)' + ATRAS)))
    d1 = dev_mano('Ingreso − Costo = 1 (millón): ½x² − 2x + 5 − 10 − 2e<sup>0,1x</sup> − 1 = 0 → f(x) = ½x² − 2x − 6 − 2e<sup>0,1x</sup> ; f′(x) = x − 2 − 0,2e<sup>0,1x</sup>',
                  'Tabulo desde el tiempo inicial (al principio los costos son mayores):') + tabla(['x', 'f(x)'], tab, resaltar=(7,)) + \
        dev_mano('Cambia de signo entre 6 y 7. (Desde x₀ = 0 Newton se va a valores negativos de tiempo, por eso arranco en x₀ = 7, donde f y f″ tienen el mismo signo.)',
                 'Newton-Raphson hasta |f(x<sub>i+1</sub>)| ≤ 10<sup>−3</sup> (dy):') + tabla_nr(filas, dy=True) + \
        figs((fig_f(f, (-.5, 9), (-11.5, 7.5), r, [2, 4, 8], 'f(x)'), 'ingreso − costo − 1')) + \
        dev_mano(f'El ingreso supera a los costos en un millón a los x ≈ {n4(r)} meses.')
    fx = P.senal([(-5, -3, lambda t: np.exp(-t))], [], (-5.6, 1), (-5, 170), ancho=170, alto=70, ticks=[-5, -3], yticks=[(np.exp(5), 'e⁵')])
    tm = -4 + math.log(5) / 4
    fy2 = P.senal([(-4, 0, lambda t: y2(t))], [], (-5, 1), (-.01, .16), ancho=200, alto=75, ticks=[-4, (tm, n4(tm, 2)), -2], yticks=[(float(y2(np.array(tm))), n4(float(y2(np.array(tm))), 3))])
    d2 = dev_mano('y = x * δ(t) + x * h₂ = x(t) + y₂(t) (el impulso es el neutro de la convolución).',
                  'y₂ = ∫ x(τ)h₂(t − τ) dτ : x(τ) ≠ 0 si −5 ≤ τ &lt; −3 ; h₂(t − τ) ≠ 0 si 1 ≤ t − τ &lt; 3 → t − 3 &lt; τ ≤ t − 1',
                  'Intervalo 1: t − 1 &lt; −5 (t &lt; −4) o t − 3 ≥ −3 (t ≥ 0) → no se superponen → y₂ = 0',
                  'Intervalo 2: −4 ≤ t &lt; −2 → τ de −5 a t − 1: y₂ = e<sup>−5t</sup>∫<sub>−5</sub><sup>t−1</sup> e<sup>4τ</sup> dτ = ¼(e<sup>−t−4</sup> − e<sup>−5t−20</sup>)',
                  'Intervalo 3: −2 ≤ t &lt; 0 → τ de t − 3 a −3: y₂ = e<sup>−5t</sup>∫<sub>t−3</sub><sup>−3</sup> e<sup>4τ</sup> dτ = ¼(e<sup>−5t−12</sup> − e<sup>−t−12</sup>)',
                  f'En t = −2 las dos dan ¼(e<sup>−2</sup> − e<sup>−10</sup>) ≈ 0,0338: es continua; el máximo es en t = −4 + ¼ln 5 ≈ {n4(tm, 2)}. y(t) = e<sup>−t</sup>[u(t + 5) − u(t + 3)] + y₂(t).') + figs((fx, 'x(t)'), (fy2, 'y₂(t) = x * h₂'))
    return h + desarrollo('Examen final · 19/02/2025', [('1', '', d1), ('2', '', d2)])


FINALES = [('final-2024-03-07-resuelto', 'Final 07/03/2024 (resuelto)', f240307), ('final-2024-08-07-resuelto', 'Final 07/08/2024 (resuelto)', f240807),
           ('final-2024-12-18-resuelto', 'Final 18/12/2024 (resuelto)', f241218), ('final-2025-02-19-resuelto', 'Final 19/02/2025 (resuelto)', f250219)]


def main():
    ch = P.A.chromium()
    for nombre, titulo, fn in FINALES:
        if len(sys.argv) < 2 or sys.argv[1] in nombre:
            P.guardar([fn()], os.path.join(P.MAT, 'final', nombre + '.pdf'), 'Análisis Numérico · ' + titulo, ch)


if __name__ == '__main__':
    main()
