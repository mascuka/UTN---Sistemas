#!/usr/bin/env python3
"""Análisis Numérico (22) · 1º parcial «en papel», resuelto a mano.
Cada examen es una página del alto que haga falta: arriba la hoja de la cátedra pasada en limpio (encabezado, temas,
nota, consignas con sus fórmulas y gráficos) con la resolución a mano encima, y abajo, después de la línea punteada,
el desarrollo: los gráficos paso a paso, las integrales de convolución por intervalos, los espectros y las
demostraciones. Las fotos no se publican (traen nombres, legajos y notas): va solo la transcripción.
Cada resultado se comprueba con numpy al correr el script (convoluciones numéricas, coeficientes de la serie).
Salida: material/analisis-numerico/p1/parciales/parcial-<fecha>-<tema>-resuelto.pdf
Uso, desde la raíz:  python3 herramientas/quiz/an_p1.py [parte del nombre]
"""
import os, sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from an_papel import *            # noqa: E402,F401,F403
import an_papel as P              # noqa: E402

E = np.e
TEMAS_24 = 'Señales y sistemas – Convolución de señales continuas – Serie de Fourier -Transformada de Fourier – Aplicaciones: Muestreo y filtros'
TEMAS_25 = 'Señales y sistemas – Convolución de señales continuas y discretas – Serie y transformada de Fourier – Análisis de Fourier en tiempo discreto – Muestreo y Filtros'


# ───────────────────────── demostraciones (se repiten en varios parciales) ─────────────────────────
def dem_desplazamiento():
    return dev_mano(
        'Par de transformadas: X(ω) = ∫<sub>−∞</sub><sup>∞</sup> x(t)·e<sup>−jωt</sup> dt &nbsp; ⟷ &nbsp; x(t) = ' + F('1', '2π') + '∫<sub>−∞</sub><sup>∞</sup> X(ω)·e<sup>jωt</sup> dω',
        'Transformo la señal desplazada: F{x(t − t₀)} = ∫<sub>−∞</sub><sup>∞</sup> x(t − t₀)·e<sup>−jωt</sup> dt',
        'Cambio de variable: λ = t − t₀ → t = λ + t₀ ; dt = dλ ; los límites siguen siendo −∞ y ∞',
        'F{x(t − t₀)} = ∫ x(λ)·e<sup>−jω(λ + t₀)</sup> dλ = e<sup>−jωt₀</sup> · ∫ x(λ)·e<sup>−jωλ</sup> dλ  (e<sup>−jωt₀</sup> no depende de λ: sale afuera)',
        'La integral que queda es X(ω) → ' + box('x(t − t₀) ⟷ e<sup>−jωt₀</sup>·X(ω)'),
        'Desplazar en el tiempo no cambia el módulo del espectro: |e<sup>−jωt₀</sup>| = 1; solo le suma una fase lineal −ωt₀.')


def dem_convolucion():
    return dev_mano(
        'Sistema LTI: x(t) → [h(t)] → y(t) = x(t) * h(t) = ∫<sub>−∞</sub><sup>∞</sup> x(τ)·h(t − τ) dτ',
        'Transformo la salida: Y(ω) = ∫<sub>−∞</sub><sup>∞</sup> [ ∫<sub>−∞</sub><sup>∞</sup> x(τ)·h(t − τ) dτ ] e<sup>−jωt</sup> dt',
        'Cambio el orden de integración: Y(ω) = ∫ x(τ) · [ ∫ h(t − τ)·e<sup>−jωt</sup> dt ] dτ',
        'El corchete es la transformada de h desplazada τ: por la propiedad de desplazamiento vale e<sup>−jωτ</sup>·H(ω)',
        'Y(ω) = ∫ x(τ)·e<sup>−jωτ</sup>·H(ω) dτ = H(ω) · ∫ x(τ)·e<sup>−jωτ</sup> dτ = H(ω)·X(ω)',
        box('x(t) * h(t) ⟷ X(ω) · H(ω)') + ' : la convolución en el tiempo es un producto en la frecuencia; '
        'por eso la salida se calcula como y(t) = F<sup>−1</sup>{X(ω)·H(ω)}.')


def dem_par():
    sv = P.senal([(-6, 6, lambda w: 3 * np.abs(np.sinc(w / 6)))], [(k, 3 * abs(np.sinc(k / 6)), '') for k in range(-5, 6)], (-6.5, 6.5), (-.4, 3.6),
                 ancho=230, alto=90, ticks=[(1, 'ω₀'), (2, '2ω₀')], rot_x='ω', textos=[((1.5, 3.3), 'X(ω) envolvente'), ((-6, 2.2), 'T₀·a<tspan font-size="8">k</tspan>')])
    return dev_mano(
        'x(t): señal no periódica de duración finita. Armo x̃(t), periódica de período T₀, que coincide con x(t) en un período.',
        'Serie de x̃(t): x̃(t) = Σ<sub>k=−∞</sub><sup>∞</sup> a<sub>k</sub>·e<sup>jkω₀t</sup> ; a<sub>k</sub> = ' + F('1', 'T₀') +
        '∫<sub>T₀</sub> x̃(t)·e<sup>−jkω₀t</sup> dt = ' + F('1', 'T₀') + '∫<sub>−∞</sub><sup>∞</sup> x(t)·e<sup>−jkω₀t</sup> dt (fuera del período x es 0)',
        'Defino X(ω) = ∫<sub>−∞</sub><sup>∞</sup> x(t)·e<sup>−jωt</sup> dt → a<sub>k</sub> = ' + F('1', 'T₀') + 'X(kω₀): los coeficientes son muestras de la envolvente X(ω) cada ω₀.',
        'Reemplazo en la serie con ' + F('1', 'T₀') + ' = ' + F('ω₀', '2π') + ': x̃(t) = ' + F('1', '2π') + 'Σ X(kω₀)·e<sup>jkω₀t</sup>·ω₀',
        'Hago T₀ → ∞: x̃(t) → x(t); ω₀ → dω; kω₀ → ω; la suma pasa a ser una integral (el área bajo X(ω)·e<sup>jωt</sup>):') + \
        figs((sv, 'a) las muestras T₀·a<sub>k</sub> se juntan al crecer T₀')) + dev_mano(
        box('X(ω) = ∫<sub>−∞</sub><sup>∞</sup> x(t)·e<sup>−jωt</sup> dt') + ' (análisis) &nbsp; ' +
        box('x(t) = ' + F('1', '2π') + '∫<sub>−∞</sub><sup>∞</sup> X(ω)·e<sup>jωt</sup> dω') + ' (síntesis)',
        'Condiciones de convergencia (Dirichlet): x(t) absolutamente integrable (∫|x(t)| dt &lt; ∞), con un número finito de máximos, mínimos y discontinuidades finitas en cualquier intervalo finito.')


def dem_serie():
    return dev_mano(
        'x(t) periódica de período T₀ (ω₀ = 2π/T₀) se escribe como combinación lineal de armónicas φ<sub>k</sub>(t) = e<sup>jkω₀t</sup>, todas periódicas con T₀:',
        box('x(t) = Σ<sub>k=−∞</sub><sup>∞</sup> a<sub>k</sub>·e<sup>jkω₀t</sup>') + ' &nbsp; (k = 0: valor medio; k = ±1: fundamental; k = ±N: N-ésima armónica)',
        'Para despejar a<sub>n</sub> multiplico los dos miembros por e<sup>−jnω₀t</sup> e integro en un período:',
        '∫<sub>T₀</sub> x(t)·e<sup>−jnω₀t</sup> dt = Σ a<sub>k</sub> ∫<sub>T₀</sub> e<sup>j(k−n)ω₀t</sup> dt',
        'Ortogonalidad: ∫<sub>T₀</sub> e<sup>j(k−n)ω₀t</sup> dt = ∫ cos((k−n)ω₀t) dt + j∫ sen((k−n)ω₀t) dt = 0 si k ≠ n (períodos completos) y T₀ si k = n',
        'Solo queda el término k = n: ∫<sub>T₀</sub> x(t)·e<sup>−jnω₀t</sup> dt = a<sub>n</sub>·T₀ → ' + box('a<sub>k</sub> = ' + F('1', 'T₀') + '∫<sub>T₀</sub> x(t)·e<sup>−jkω₀t</sup> dt'),
        'a₀ = ' + F('1', 'T₀') + '∫<sub>T₀</sub> x(t) dt es el valor medio. Si x(t) es real, a<sub>−k</sub> = a<sub>k</sub>* (conjugados).',
        'Convergencia (Dirichlet): ∫<sub>T₀</sub>|x(t)| dt finita y, en un período, finitos máximos, mínimos y discontinuidades.',
        'Las señales básicas son las exponenciales complejas armónicas: un SLIT les responde con la misma exponencial multiplicada por H(kω₀); '
        'por eso conviene descomponer la entrada en ellas.')


def muestreo(Fm, alto, W, A=1, n=2, forma='rect', ancho=360, F_lim=None, extra=''):
    """el espectro muestreado: copias de X(F) (rectángulo o triángulo de semiancho W y altura A) cada Fm, escaladas por Fm"""
    F_lim = F_lim or (n + .7) * Fm
    tr = []
    for k in range(-n, n + 1):
        c = k * Fm
        if forma == 'rect': tr.append((c - W, c + W, A * Fm))
        else: tr.append((c - W, c + W, (lambda cc: (lambda F: A * Fm * (1 - np.abs(F - cc) / W)))(c)))
    tk = sorted({-W, W} | {k * Fm for k in range(-n, n + 1) if k})
    return P.senal(tr, [], (-F_lim, F_lim), (-.12 * alto, alto * 1.25), ancho=ancho, alto=95, ticks=[(t, fmt(t)) for t in tk], rot_x='F',
                   yticks=[(A * Fm, fmt(A * Fm))], textos=[((-F_lim + .2, alto * 1.15), extra)] if extra else ())


# ───────────────────────── 1º parcial 28/09/2024 · Tema 1 ─────────────────────────
def t24_1():
    # 1) x(t) = (t+2)[u(t+3) − u(t−2)] + δ(t−4)e^{−4t}; z(t) del gráfico; se pide x(t/2 − 2)·z(t)
    z = lambda t: np.where((t >= -18) & (t < -6), 2, 0) + np.where((t >= -6) & (t < 9), 1, 0) + np.where((t >= 9) & (t < 12), (12 - t) / 3, 0)
    xs = lambda t: np.where((t / 2 - 2 >= -3) & (t / 2 - 2 < 2), t / 2, 0)
    ts = np.linspace(-20, 20, 4001)
    P.igual(xs(ts) * z(ts), np.where((ts >= -2) & (ts < 8), ts / 2, 0), que='24-1 ej1')
    assert z(12.0) == 0
    zfig = P.senal([(-18, -6, 2), (-6, 9, 1), (9, 12, lambda t: (12 - t) / 3)], [], (-20, 15), (-.4, 2.6), ancho=200, alto=70, mano=False,
                   ticks=[-18, -6, 9, 12], textos=[((-4.6, 2.3), 'z(t)'), ((-2.6, 2.05), '2'), ((5.2, 1.25), '1')], eje_y=-1)
    # 2) y = x(t−1) − 2x(t−2) + x * e^{−2t}u(t−4)
    x2 = lambda t: np.exp(-t) * u(t + 1)
    h3 = lambda t: np.exp(-2 * t) * u(t - 4)
    y2 = lambda t: np.exp(1 - t) * u(t) - 2 * np.exp(2 - t) * u(t - 1) + (np.exp(-t - 4) - np.exp(-2 * t - 1)) * u(t - 3)
    tt = np.array([-0.5, 0.5, 1.5, 2.5, 3.5, 5.0, 7.0])
    P.igual(P.conv_num(x2, h3, tt, imps_h=[(1, 1), (2, -2)], lim=(-2, 30)), y2(tt), que='24-1 ej2')
    # 3) serie: T0 = 6, −2 en [0, 2] y δ(t − 4)
    w0 = np.pi / 3
    ak = lambda k: -1 / 2 if k == 0 else -(2 * np.sin(np.pi * k / 3) / (np.pi * k)) * np.exp(-1j * np.pi * k / 3) + np.exp(-4j * np.pi * k / 3) / 6
    tq = np.linspace(0, 6, 600001)[:-1]
    for k in range(-4, 5):
        num = np.sum(np.where(tq < 2, -2, 0) * np.exp(-1j * k * w0 * tq)) * (tq[1] - tq[0]) / 6 + np.exp(-1j * k * w0 * 4) / 6
        P.igual(num, ak(k), 1e-4, f'24-1 ej3 a{k}')
    xfig = P.senal([(-6, -4, -2), (0, 2, -2), (6, 8, -2), (12, 14, -2)], [(-2, 1, '1'), (4, 1, ''), (10, 1, '')], (-7, 15), (-2.6, 1.6), ancho=260, alto=70,
                   mano=False, ticks=list(range(1, 13)), yticks=[(-2, '−2')], textos=[((.3, 1.4), 'x(t)')])
    XF = P.senal([(-1, 1, 3)], [], (-2.6, 2.6), (-.4, 3.8), ancho=120, alto=70, mano=False, ticks=[-1, 1], rot_x='F', textos=[((.1, 3.5), 'X(F)'), ((.1, 2.7), '3')])

    hoja = cab('1er.Parcial', '28/09/24', 'TEMA 1', TEMAS_24) + \
        ej(1, 'Dadas las siguientes señales: ' + m('x(t) = (t + 2)[u(t + 3) − u(t − 2)] + δ(t − 4).e<sup>−4t</sup>'), fig(zfig),
           '<p class="sub"><mark>Se pide encontrar el gráfico de la multiplicación</mark> de las siguientes señales: ' + m('x(' + F('1', '2') + 't − 2).z(t)') + '</p>',
           mano('x(½t − 2)·z(t) = ' + F('t', '2') + '·[u(t + 2) − u(t − 8)] &nbsp; (rampa de −1 a 4; el impulso cae en t = 12, donde z = 0)' + ATRAS)) + \
        ej(2, '<mark>Se pide encontrar la salida y(t)</mark> del sistema LTI siendo x(t) y h(t) las siguientes señales:',
           fm(m('x(t) = e<sup>−t</sup>.u(t + 1)')), fm(m('h(t) = δ(t − 1) − 2δ(t − 2) + e<sup>−2t</sup>u(t − 4)')),
           mano('y(t) = e<sup>−(t−1)</sup>u(t) − 2e<sup>−(t−2)</sup>u(t − 1) + (e<sup>−t−4</sup> − e<sup>−2t−1</sup>)·u(t − 3)' + ATRAS)) + \
        ej(3, 'Dada la siguiente señal x(t) se pide encontrar <mark>la representación en serie de Fourier y los coeficientes</mark> de la serie.', fig(xfig),
           mano('T₀ = 6 ; ω₀ = π/3 ; a₀ = −½ ; a<sub>k</sub> = −' + F('2 sen(πk/3)', 'πk') + '·e<sup>−jπk/3</sup> + ⅙·e<sup>−j4πk/3</sup> ; x(t) = Σ a<sub>k</sub>·e<sup>jkπt/3</sup>' + ATRAS)) + \
        ej(4, 'Dadas las siguientes señales:', fm(m('x(t) = e<sup>j5(t−7)</sup> + 6 − 2cos(8t + 4)'), True), fm(m('h(t) = ' + F('sen(6t)', 'πt')), True),
           '<p class="sub">Se pide <mark>calcular la salida del sistema LTI y(t) = x(t)*h(t) utilizando la propiedad de convolución</mark> de la Transformada de Fourier. '
           'Dejar expresado y detallados todos los pasos, propiedades y tablas utilizadas.</p>',
           mano('H(ω) = 1 si |ω| &lt; 6 → deja pasar ω = 5 y ω = 0 y corta ω = ±8 → ' + box('y(t) = e<sup>j5(t−7)</sup> + 6') + ATRAS)) + \
        ej(5, 'Dada una señal x(t), cuyo espectro es x(F):', fig(XF, False),
           '<div class="it">a) <mark>Realice el <u>desarrollo completo</u> de un muestreo periódico</mark> de manera esquemática y analítica de x(t) con Δt = ' + m(F('1', '6')) +
           '<br>Mencione todas las propiedades aplicadas y especifique todos los valores numéricos posibles. Grafique el espectro de la señal muestreada <b>X^(F)</b></div>',
           mano('Fm = 1/Δt = 6 Hz ; X^(F) = X(F) * R(F) = 6·Σ X(F − 6k): rectángulos de altura 18 en [6k − 1 ; 6k + 1]' + ATRAS),
           '<div class="it">b) <mark>¿En base al valor de Fm se podría recuperar x(t)? con que filtro</mark> se recuperaría? Justifique</div>',
           mano('Sí: Fm = 6 ≥ 2·F<sub>máx</sub> = 2 (las copias no se pisan). Con un filtro paso bajo ideal de corte 1 &lt; Fc &lt; 5 Hz y ganancia Δt = ⅙.')) + \
        ej(6, '<mark>Demuestre la propiedad de Desplazamiento en el tiempo</mark> de la Transformada de Fourier.',
           mano('x(t − t₀) ⟷ e<sup>−jωt₀</sup>·X(ω)' + ATRAS)) + '</div>'

    g = lambda tr, im, xr, yr, tk, txt=(): P.senal(tr, im, xr, yr, ancho=175, alto=72, ticks=tk, textos=txt)
    f1 = figs((g([(-3, 2, lambda t: t + 2)], [(4, .6, 'e<tspan font-size="8">−16</tspan>')], (-4, 6), (-1.4, 4.6), [-3, 2, 4]), 'a) x(t)'),
              (g([(-1, 4, lambda t: t)], [(6, .6, 'e<tspan font-size="8">−16</tspan>')], (-2, 8), (-1.4, 4.6), [-1, 4, 6]), 'b) x(t − 2)'),
              (g([(-2, 8, lambda t: t / 2)], [(12, .9, '2e<tspan font-size="8">−16</tspan>')], (-3, 14), (-1.4, 4.6), [-2, 8, 12]), 'c) x(½t − 2)'),
              (g([(-2, 8, lambda t: t / 2)], [], (-3, 14), (-1.4, 4.6), [-2, 8], [((1, 4.1), '4')]), 'd) x(½t − 2)·z(t)'))
    d1 = dev_mano('Orden: primero desplazo y después escalo. x(t) es la rampa t + 2 entre −3 y 2 (vale −1 y 4) más un impulso de área e<sup>−16</sup> en t = 4 (δ(t − 4)·e<sup>−4t</sup> = e<sup>−16</sup>δ(t − 4)).',
                  'x(t − 2): todo 2 a la derecha. x(½t − 2): estiro al doble, cada t se multiplica por 2: la rampa va de −2 a 8 (con t/2 = (½t − 2) + 2) y el impulso pasa a t = 12 con área 2e<sup>−16</sup> (δ(½t − 6) = 2δ(t − 12)).',
                  'z(t) vale 1 entre −6 y 9 → la rampa queda igual. En t = 12, z(12) = 0 → el impulso se anula.')
    fy = P.senal([(0, 1, lambda t: np.exp(1 - t)), (1, 3, lambda t: np.exp(1 - t) - 2 * np.exp(2 - t)), (3, 9, lambda t: y2(t))], [], (-1, 9), (-5.4, 3.2), ancho=230, alto=90,
                 ticks=[1, 3, 5, 7], yticks=[(E, 'e'), (-2 * E + 1, '1 − 2e')])
    d2 = dev_mano('Por los impulsos: x(t) * δ(t − 1) = x(t − 1) = e<sup>−(t−1)</sup>u(t) ; x(t) * [−2δ(t − 2)] = −2x(t − 2) = −2e<sup>−(t−2)</sup>u(t − 1)',
                  'Parte e<sup>−2t</sup>u(t − 4): y₃(t) = ∫ x(τ)·h₃(t − τ) dτ, con x(τ) ≠ 0 si τ ≥ −1 y h₃(t − τ) ≠ 0 si t − τ ≥ 4 → τ ≤ t − 4',
                  'Intervalo 1: t − 4 &lt; −1 → t &lt; 3 → no se superponen: y₃ = 0',
                  'Intervalo 2: t ≥ 3 → y₃ = ∫<sub>−1</sub><sup>t−4</sup> e<sup>−τ</sup>·e<sup>−2(t−τ)</sup> dτ = e<sup>−2t</sup>∫<sub>−1</sub><sup>t−4</sup> e<sup>τ</sup> dτ = e<sup>−2t</sup>(e<sup>t−4</sup> − e<sup>−1</sup>) = e<sup>−t−4</sup> − e<sup>−2t−1</sup>',
                  'y(t) = 0 si t &lt; 0 ; e<sup>1−t</sup> si 0 ≤ t &lt; 1 ; e<sup>1−t</sup> − 2e<sup>2−t</sup> si 1 ≤ t &lt; 3 ; e<sup>1−t</sup> − 2e<sup>2−t</sup> + e<sup>−t−4</sup> − e<sup>−2t−1</sup> si t ≥ 3') + figs((fy, 'y(t)'))
    d3 = dev_mano('T₀ = 6 (se repite el pulso de −2 entre 0 y 2 y el impulso en t = 4) → ω₀ = 2π/6 = π/3',
                  'a<sub>k</sub> = ' + F('1', '6') + '[ ∫<sub>0</sub><sup>2</sup> −2·e<sup>−jkπt/3</sup> dt + ∫ δ(t − 4)·e<sup>−jkπt/3</sup> dt ]',
                  '∫<sub>0</sub><sup>2</sup> −2·e<sup>−jkπt/3</sup> dt = ' + F('−2', '−jkπ/3') + '(e<sup>−j2πk/3</sup> − 1) = ' + F('−2', 'jkπ/3') + '(1 − e<sup>−j2πk/3</sup>) ; el impulso da e<sup>−j4πk/3</sup> (propiedad de muestreo)',
                  'Con 1 − e<sup>−j2θ</sup> = 2j·sen θ·e<sup>−jθ</sup> (θ = πk/3): a<sub>k</sub> = −' + F('2 sen(πk/3)', 'πk') + '·e<sup>−jπk/3</sup> + ' + F('1', '6') + 'e<sup>−j4πk/3</sup> (k ≠ 0)',
                  'a₀ = valor medio = ' + F('1', '6') + '(−2·2 + 1) = −½ &nbsp; → &nbsp; ' + box('x(t) = Σ<sub>k=−∞</sub><sup>∞</sup> a<sub>k</sub>·e<sup>jkπt/3</sup>'))
    fX = P.senal([], [(-8, -1.2, '−2πe<tspan font-size="8">−j4</tspan>'), (0, 2.6, '12π'), (5, 1.4, '2πe<tspan font-size="8">−j35</tspan>'), (8, -1.2, '−2πe<tspan font-size="8">j4</tspan>')],
                 (-10, 10), (-1.8, 3.2), ancho=230, alto=85, ticks=[-8, -6, 5, 6, 8], rot_x='ω', lineas=[((-6, 1), (6, 1)), ((-6, 0), (-6, 1)), ((6, 0), (6, 1))],
                 textos=[((6.3, 1.1), 'H(ω)')])
    d4 = dev_mano('Por Euler: −2cos(8t + 4) = −e<sup>j(8t+4)</sup> − e<sup>−j(8t+4)</sup> = −e<sup>j4</sup>e<sup>j8t</sup> − e<sup>−j4</sup>e<sup>−j8t</sup> ; e<sup>j5(t−7)</sup> = e<sup>−j35</sup>·e<sup>j5t</sup>',
                  'Tabla: e<sup>jω₀t</sup> ⟷ 2πδ(ω − ω₀) ; 1 ⟷ 2πδ(ω) ; ' + F('sen Wt', 'πt') + ' ⟷ H(ω) = 1 si |ω| &lt; W, 0 si |ω| &gt; W (W = 6)',
                  'X(ω) = 2πe<sup>−j35</sup>δ(ω − 5) + 12πδ(ω) − 2πe<sup>j4</sup>δ(ω − 8) − 2πe<sup>−j4</sup>δ(ω + 8)',
                  'Propiedad de convolución: y(t) = x(t) * h(t) ⟷ Y(ω) = X(ω)·H(ω). Como f(ω)·δ(ω − ω₀) = f(ω₀)·δ(ω − ω₀), cada impulso queda multiplicado por H en su frecuencia:',
                  'H(5) = 1 ; H(0) = 1 ; H(±8) = 0 → Y(ω) = 2πe<sup>−j35</sup>δ(ω − 5) + 12πδ(ω)',
                  'Antitransformo con la misma tabla: ' + box('y(t) = e<sup>j5(t−7)</sup> + 6') + ' (el filtro paso bajo eliminó el coseno de ω = 8)') + figs((fX, 'X(ω) y H(ω)'))
    fR = P.senal([], [(k * 1 / 6, 1, '') for k in range(-3, 4)], (-.6, .6), (-.3, 1.5), ancho=160, alto=60, ticks=[(-1 / 6, '−⅙'), (1 / 6, '⅙'), (2 / 6, '⅓')], textos=[((.05, 1.3), 'r(t) = Σ δ(t − n/6)')])
    fRF = P.senal([], [(6 * k, 1, '6' if k == 1 else '') for k in range(-2, 3)], (-15, 15), (-.3, 1.5), ancho=160, alto=60, ticks=[-12, -6, 6, 12], rot_x='F', textos=[((-14, 1.3), 'R(F) = 6·Σ δ(F − 6k)')])
    d5 = dev_mano('Muestrear es multiplicar x(t) por un tren de impulsos separados Δt: x^(t) = x(t)·r(t), con r(t) = Σ<sub>n</sub> δ(t − nΔt) y Fm = 1/Δt = 6 Hz.',
                  'El tren de impulsos es periódico: su transformada es otro tren, R(F) = Fm·Σ<sub>k</sub> δ(F − kFm) = 6·Σ δ(F − 6k).',
                  'Propiedad de modulación: un producto en el tiempo es una convolución en la frecuencia → X^(F) = X(F) * R(F) = 6·Σ<sub>k</sub> X(F − 6k)',
                  '(el impulso es el neutro de la convolución: cada impulso de R(F) copia X(F) en su lugar, multiplicado por su área 6).') + \
        figs((fR, 'r(t)'), (fRF, 'R(F)')) + figs((muestreo(6, 18, 1, 3, extra='X^(F)'), 'X^(F): altura 3·6 = 18 en [6k − 1 ; 6k + 1]')) + \
        dev_mano('b) F<sub>máx</sub> = 1 Hz y Fm = 6 Hz ≥ 2F<sub>máx</sub> = 2 Hz: se cumple el teorema del muestreo y las copias no se superponen (no hay aliasing).',
                 'Se recupera x(t) con un filtro paso bajo ideal H(F) = Δt = ⅙ para |F| &lt; Fc, con F<sub>máx</sub> = 1 &lt; Fc &lt; Fm − F<sub>máx</sub> = 5 Hz: deja solo la copia central y le devuelve la altura 3.')
    dev = desarrollo('1º parcial · 28/09/2024 · Tema 1', [('1', '', f1 + d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', d5), ('6', '', dem_desplazamiento())])
    return hoja + dev


# ───────────────────────── piezas que se repiten ─────────────────────────
TABLA_TF = ('Tabla: e<sup>jω₀t</sup> ⟷ 2πδ(ω − ω₀) ; 1 ⟷ 2πδ(ω) ; ' + F('sen Wt', 'πt') + ' ⟷ 1 si |ω| &lt; W y 0 si |ω| &gt; W ; '
            'por Euler sen(at) ⟷ ' + F('π', 'j') + '[δ(ω − a) − δ(ω + a)] y cos(at) ⟷ π[δ(ω − a) + δ(ω + a)]')
CONV_TF = ('Propiedad de convolución: y(t) = x(t) * h(t) ⟷ Y(ω) = X(ω)·H(ω). Como f(ω)·δ(ω − ω₀) = f(ω₀)·δ(ω − ω₀), '
           'cada impulso de X(ω) queda multiplicado por lo que vale H en su frecuencia:')


def fig_espectro(imps, W, Gv, xr, ticks, rot='H(ω)'):
    """impulsos de X(ω) y la ventana del filtro (punteada) de ancho ±W y altura Gv (alturas solo de dibujo)"""
    ys = [a for _, a, _ in imps] + [Gv]
    return P.senal([], imps, (-xr, xr), (min(min(ys), 0) - .5, max(ys) + .9), ancho=270, alto=100, ticks=ticks, rot_x='ω',
                   lineas=[((-W, Gv), (W, Gv)), ((-W, 0), (-W, Gv)), ((W, 0), (W, Gv))], textos=[((W + xr * .04, Gv + .15), rot)])


def dev_filtro(euler, X, H, pasa, Y, y, fig, extra=()):
    return dev_mano(*([('Por Euler: ' + euler)] if euler else []), TABLA_TF, 'X(ω) = ' + X, 'H(ω) = ' + H, CONV_TF, pasa,
                    'Y(ω) = ' + Y, 'Antitransformo con la misma tabla: ' + box('y(t) = ' + y), *extra) + figs((fig, 'X(ω) y la ventana del filtro'))


def tabla_ak(filas):
    return tabla(['k', 'a<sub>k</sub>'], filas)


def dev_muestreo(A, W, Fm, dt, F_lim=None, b=None):
    """muestreo de un rectángulo de altura A en |F| &lt; W con Δt = dt (texto); b: el texto del punto de la recuperación"""
    fR = P.senal([], [(k, 1, '') for k in range(-3, 4)], (-3.6, 3.6), (-.3, 1.5), ancho=170, alto=60, ticks=[(-1, '−Δt'), (1, 'Δt'), (2, '2Δt')],
                 textos=[((.2, 1.3), 'r(t) = Σ δ(t − nΔt)')])
    fRF = P.senal([], [(k, 1, fmt(Fm) if k == 1 else '') for k in range(-2, 3)], (-2.6, 2.6), (-.3, 1.5), ancho=170, alto=60,
                  ticks=[(-2, fmt(-2 * Fm)), (-1, fmt(-Fm)), (1, fmt(Fm)), (2, fmt(2 * Fm))], rot_x='F', textos=[((-2.5, 1.3), f'R(F) = {fmt(Fm)}·Σ δ(F − {fmt(Fm)}k)')])
    h = dev_mano(f'Muestrear es multiplicar x(t) por un tren de impulsos separados Δt = {dt}: x^(t) = x(t)·r(t), con r(t) = Σ<sub>n</sub> δ(t − nΔt) y Fm = 1/Δt = {fmt(Fm)} Hz.',
                 f'El tren de impulsos es periódico: su transformada es otro tren, R(F) = Fm·Σ<sub>k</sub> δ(F − kFm) = {fmt(Fm)}·Σ δ(F − {fmt(Fm)}k).',
                 f'Propiedad de modulación: un producto en el tiempo es una convolución en la frecuencia → X^(F) = X(F) * R(F) = {fmt(Fm)}·Σ<sub>k</sub> X(F − {fmt(Fm)}k)',
                 '(el impulso es el neutro de la convolución: cada impulso de R(F) copia X(F) en su lugar, multiplicado por su área Fm).') + \
        figs((fR, 'r(t)'), (fRF, 'R(F)')) + figs((muestreo(Fm, A * Fm, W, A, F_lim=F_lim, extra='X^(F)'),
                                                 f'X^(F): copias de altura {fmt(A)}·{fmt(Fm)} = {fmt(A * Fm)} en [{fmt(Fm)}k − {fmt(W)} ; {fmt(Fm)}k + {fmt(W)}]'))
    return h + (dev_mano(*b) if b else '')


def fig_banda(f1, n=2, Fm=None, ancho=360, rot='X(f)', mano=True):
    """espectro genérico limitado a ±f1 (la forma de la hoja) y, si se da Fm, sus copias cada Fm"""
    forma = lambda c: (lambda f: np.where(np.abs(f - c) < f1, .55 + .45 * np.cos(np.clip((f - c) / f1, -1, 1) * np.pi / 2) ** .6, 0))
    if Fm is None:
        return P.senal([(-f1, f1, forma(0))], [], (-1.8 * f1, 1.8 * f1), (-.2, 1.3), ancho=170, alto=60, ticks=[(-f1, '−f1'), (f1, 'f1')], rot_x='f', textos=[((.08 * f1, 1.15), rot)], mano=mano)
    tr = [(k * Fm - f1, k * Fm + f1, forma(k * Fm)) for k in range(-n, n + 1)]
    tk = [(-f1, '−f1'), (f1, 'f1')] + [(k * Fm, ('' if abs(k) == 1 else str(k)) + 'Fm' if k > 0 else '−' + ('' if k == -1 else str(-k)) + 'Fm') for k in range(-n, n + 1) if k]
    return P.senal(tr, [], (-(n + .8) * Fm, (n + .8) * Fm), (-.2, 1.3), ancho=ancho, alto=70, ticks=tk, rot_x='f', textos=[((-(n + .7) * Fm, 1.15), rot)])


def dem_propiedades_lti():
    return dev_mano('Un SLIT queda definido por su respuesta al impulso h(t): y(t) = x(t) * h(t). Sus propiedades se leen en h(t):',
                    '• Memoria: es sin memoria si la salida depende solo de la entrada en ese instante → h(t) = K·δ(t) (y(t) = K·x(t)).',
                    '• Causalidad: la salida no depende de valores futuros de la entrada → h(t) = 0 para t &lt; 0.',
                    '• Estabilidad (EASA): toda entrada acotada da una salida acotada → ∫<sub>−∞</sub><sup>∞</sup> |h(t)| dt &lt; ∞.',
                    '• Invertibilidad: existe un sistema inverso h<sub>i</sub>(t) tal que h(t) * h<sub>i</sub>(t) = δ(t).',
                    'Además, por ser lineal e invariante, vale la superposición y un corrimiento de la entrada corre la salida lo mismo.')


def dem_fft():
    return dev_mano('a) N ≥ Nx y potencia de 2 (N = 2<sup>m</sup>) para que se pueda aplicar la FFT; si N &gt; Nx se completa con ceros. Cuanto más grande N, más fina la grilla de frecuencias.',
                    'b) x1[n] = x(n·Δt) para n = 0, 1, …, Nx − 1 (las muestras) y x1[n] = 0 para n = Nx, …, N − 1 (relleno con ceros).',
                    'c) Teorema del muestreo: Fm = 1/Δt ≥ 2·F<sub>máx</sub> → Δt ≤ ' + F('1', '2·F<sub>máx</sub>') + '. Si no, las copias del espectro se superponen (aliasing) y las muestras no representan a x(t).',
                    'd) t<sub>i</sub> = i·Δt con i = 0, 1, …, N − 1 → t ∈ [0 ; (N − 1)·Δt] (duración total T = N·Δt).',
                    'F<sub>i</sub> = i·ΔF con ΔF = ' + F('1', 'N·Δt') + ' = ' + F('Fm', 'N') + ' e i = 0, 1, …, N − 1 → F ∈ [0 ; Fm − ΔF]. '
                    'X1 es simétrico: los índices i &gt; N/2 son las frecuencias negativas (F<sub>i</sub> − Fm); lo útil llega hasta Fm/2.')


def dem_filtros():
    return dev_mano('Partimos de un paso bajo ideal de corte fc: H<sub>PB</sub>(f) = 1 si |f| &lt; fc ; h<sub>PB</sub>(t) = 2fc·sinc(2fc·t) = ' + F('sen(2πfc·t)', 'πt'),
                    '• Paso alto: H<sub>PA</sub>(f) = 1 − H<sub>PB</sub>(f) (deja lo que el paso bajo corta) → antitransformando, ' + box('h<sub>PA</sub>(t) = δ(t) − h<sub>PB</sub>(t)') + ' (1 ⟷ δ(t)).',
                    '• Paso banda (fc1 &lt; fc2): H<sub>PBa</sub>(f) = H<sub>PB,fc2</sub>(f) − H<sub>PB,fc1</sub>(f) → ' + box('h<sub>PBa</sub>(t) = h<sub>PB,fc2</sub>(t) − h<sub>PB,fc1</sub>(t)') +
                    '; también, como producto de un paso alto fc1 y un paso bajo fc2: h = h<sub>PA,fc1</sub> * h<sub>PB,fc2</sub>.',
                    '• Rechazo de banda: H = 1 − H<sub>PBa</sub> → h(t) = δ(t) − h<sub>PBa</sub>(t) (o la suma de un paso bajo fc1 y un paso alto fc2).',
                    'Justificación: la transformada es lineal; sumar o restar respuestas en frecuencia es sumar o restar los núcleos h(t), y un producto en frecuencia es una convolución en el tiempo.')


# ───────────────────────── 1º parcial 28/09/2024 · Tema 2 ─────────────────────────
def t24_2():
    z = lambda t: np.where((t >= -18) & (t < -6), 2, 0) + np.where((t >= -6) & (t < 9), 1, 0) + np.where((t >= 9) & (t <= 12), (12 - t) / 3, 0)
    xs = lambda t: np.where((t / 2 - 2 >= -2) & (t / 2 - 2 < 2), t / 2 + 1, 0)
    ts = np.linspace(-20, 20, 4001) + 1e-7
    res = np.where((ts >= 0) & (ts <= 2), ts / 2 + 1, 0) + np.where((ts > 2) & (ts <= 6), ts + 2, 0)
    P.igual(xs(ts) * z(-3 * ts), res, que='24-2 ej1')
    x2 = lambda t: np.exp(-t) * u(t - 1)
    h3 = lambda t: np.exp(-4 * t) * u(t - 2)
    y2 = lambda t: -2 * np.exp(-t - 1) * u(t) + np.exp(1 - t) * u(t - 2) + (np.exp(-t - 6) - np.exp(3 - 4 * t)) / 3 * u(t - 3)
    tt = np.array([-0.5, 0.5, 1.5, 2.5, 3.5, 5.0, 7.0])
    P.igual(P.conv_num(x2, h3, tt, imps_h=[(-1, -2), (1, 1)], lim=(-2, 30)), y2(tt), que='24-2 ej2')
    w0 = np.pi / 3
    ak = lambda k: .5 if k == 0 else 2 * np.sin(np.pi * k / 3) / (np.pi * k) * np.exp(-1j * np.pi * k / 3) - np.exp(-5j * np.pi * k / 3) / 6
    tq = np.linspace(0, 6, 600001)[:-1]
    for k in range(-4, 5):
        num = np.sum(np.where(tq < 2, 2, 0) * np.exp(-1j * k * w0 * tq)) * (tq[1] - tq[0]) / 6 - np.exp(-1j * k * w0 * 5) / 6
        P.igual(num, ak(k), 1e-4, f'24-2 ej3 a{k}')
    zfig = P.senal([(-18, -6, 2), (-6, 9, 1), (9, 12, lambda t: (12 - t) / 3)], [], (-20, 15), (-.4, 2.6), ancho=200, alto=70, mano=False,
                   ticks=[-18, -6, 9, 12], textos=[((-4.6, 2.3), 'z(t)'), ((-2.6, 2.05), '2'), ((5.2, 1.25), '1')], eje_y=-1)
    xfig = P.senal([(-6, -4, 2), (0, 2, 2), (6, 8, 2), (12, 14, 2)], [(-1, -1, '−1'), (5, -1, ''), (11, -1, '')], (-7, 15), (-1.6, 2.6), ancho=260, alto=70,
                   mano=False, ticks=list(range(1, 13)), yticks=[(2, '2')], textos=[((.3, 2.4), 'x(t)')])
    XF = P.senal([(-1, 1, 2)], [], (-2.6, 2.6), (-.4, 2.8), ancho=120, alto=70, mano=False, ticks=[-1, 1], rot_x='F', textos=[((.1, 2.5), 'X(F)'), ((.1, 1.7), '2')])
    hoja = cab('1er.Parcial', '28/09/24', 'TEMA 2', TEMAS_24) + \
        ej(1, 'Dadas las siguientes señales: ' + m('x(t) = (t + 3)[u(t + 2) − u(t − 2)] + δ(t − 5).e<sup>−3t</sup>'), fig(zfig),
           '<p class="sub"><mark>Se pide encontrar el gráfico de la multiplicación</mark> de las siguientes señales: ' + m('x(' + F('1', '2') + 't − 2).z(−3t)') + '</p>',
           mano('= (½t + 1) en [0 ; 2] y (t + 2) en (2 ; 6] ; 0 en el resto (el impulso cae en t = 14, donde z(−42) = 0)' + ATRAS)) + \
        ej(2, '<mark>Se pide encontrar la salida y(t)</mark> del sistema LTI siendo x(t) y h(t) las siguientes señales:',
           fm(m('x(t) = e<sup>−t</sup>.u(t − 1)')), fm(m('h(t) = −2δ(t + 1) + δ(t − 1) + e<sup>−4t</sup>u(t − 2)')),
           mano('y(t) = −2e<sup>−(t+1)</sup>u(t) + e<sup>−(t−1)</sup>u(t − 2) + ⅓(e<sup>−t−6</sup> − e<sup>3−4t</sup>)·u(t − 3)' + ATRAS)) + \
        ej(3, 'Dada la siguiente señal x(t) se pide encontrar <mark>la representación en serie de Fourier y los coeficientes</mark> de la serie.', fig(xfig),
           mano('T₀ = 6 ; ω₀ = π/3 ; a₀ = ½ ; a<sub>k</sub> = ' + F('2 sen(πk/3)', 'πk') + '·e<sup>−jπk/3</sup> − ⅙·e<sup>−j5πk/3</sup> ; x(t) = Σ a<sub>k</sub>·e<sup>jkπt/3</sup>' + ATRAS)) + \
        ej(4, 'Dadas las siguientes señales:', fm(m('x(t) = e<sup>j4(t−6)</sup> + 3 − 2cos(6t + 2)'), True), fm(m('h(t) = ' + F('sen(5t)', 'πt')), True),
           '<p class="sub">Se pide <mark>calcular la salida del sistema LTI y(t) = x(t)*h(t) utilizando la propiedad de convolución</mark> de la Transformada de Fourier. '
           'Dejar expresado y detallados todos los pasos, propiedades y tablas utilizadas.</p>',
           mano('H(ω) = 1 si |ω| &lt; 5 → pasan ω = 4 y ω = 0 ; se corta ω = ±6 → ' + box('y(t) = e<sup>j4(t−6)</sup> + 3') + ATRAS)) + \
        ej(7, 'Dada una señal x(t), cuyo espectro es x(F):', fig(XF, False),
           '<div class="it">c) <mark>Realice el <u>desarrollo completo</u> de un muestreo periódico</mark> de manera esquemática y analítica de x(t) con Δt = ' + m(F('1', '5')) +
           '<br>Mencione todas las propiedades aplicadas y especifique todos los valores numéricos posibles. Grafique el espectro de la señal muestreada <b>X^(F)</b></div>',
           mano('Fm = 5 Hz ; X^(F) = X(F) * R(F) = 5·Σ X(F − 5k): rectángulos de altura 10 en [5k − 1 ; 5k + 1]' + ATRAS),
           '<div class="it">d) <mark>En base al valor de Fm se podría recuperar x(t)? con que filtro</mark> se recuperaría? Justifique</div>',
           mano('Sí: Fm = 5 ≥ 2·F<sub>máx</sub> = 2 → no hay aliasing. Paso bajo ideal con 1 &lt; Fc &lt; 4 Hz y ganancia Δt = ⅕.')) + \
        ej(8, '<mark>Demuestre la propiedad de Convolución</mark> de la Transformada de Fourier.', mano('x(t) * h(t) ⟷ X(ω)·H(ω)' + ATRAS)) + '</div>'
    g = lambda tr, im, xr, yr, tk, txt=(): P.senal(tr, im, xr, yr, ancho=175, alto=72, ticks=tk, textos=txt)
    f1 = figs((g([(-2, 2, lambda t: t + 3)], [(5, .7, 'e<tspan font-size="8">−15</tspan>')], (-3, 6.5), (-.6, 5.6), [-2, 2, 5]), 'a) x(t)'),
              (g([(0, 8, lambda t: t / 2 + 1)], [(14, 1, '2e<tspan font-size="8">−15</tspan>')], (-1, 15.5), (-.6, 5.6), [8, 14]), 'b) x(½t − 2)'),
              (g([(-4, -3, lambda t: 4 + t), (-3, 2, 1), (2, 6, 2)], [], (-5, 7), (-.4, 2.6), [-4, -3, 2, 6]), 'c) z(−3t)'),
              (g([(0, 2, lambda t: t / 2 + 1), (2, 6, lambda t: t + 2)], [], (-1, 7), (-.6, 8.8), [2, 6], [((2.2, 4.3), '4'), ((6.1, 8.2), '8')]), 'd) x(½t − 2)·z(−3t)'))
    d1 = dev_mano('x(½t − 2): x(s) = s + 3 entre s = −2 y 2 → ½t − 2 ∈ [−2 ; 2) ⇒ t ∈ [0 ; 8) y vale ½t − 2 + 3 = ½t + 1 (de 1 a 5). '
                  'El impulso: ½t − 2 = 5 ⇒ t = 14, con área 2e<sup>−15</sup> (δ(½t − 7) = 2δ(t − 14)).',
                  'z(−3t): invierto y comprimo a un tercio: −3t ∈ [−18 ; −6) ⇒ t ∈ (2 ; 6] vale 2 ; −3t ∈ [−6 ; 9) ⇒ t ∈ (−3 ; 2] vale 1 ; −3t ∈ [9 ; 12] ⇒ t ∈ [−4 ; −3] vale ' + F('12 + 3t', '3') + ' = 4 + t.',
                  'Producto: en [0 ; 2] (½t + 1)·1 ; en (2 ; 6] (½t + 1)·2 = t + 2 (de 4 a 8) ; después z = 0, y en t = 14 también → el impulso se anula.')
    fy = P.senal([(0, 2, lambda t: -2 * np.exp(-t - 1)), (2, 3, lambda t: y2(t)), (3, 9, lambda t: y2(t))], [], (-1, 9), (-.9, .5), ancho=230, alto=90,
                 ticks=[2, 3, 5, 7], yticks=[(-2 / E, '−2/e')])
    d2 = dev_mano('Por los impulsos: x(t) * [−2δ(t + 1)] = −2x(t + 1) = −2e<sup>−(t+1)</sup>u(t) ; x(t) * δ(t − 1) = x(t − 1) = e<sup>−(t−1)</sup>u(t − 2)',
                  'Parte e<sup>−4t</sup>u(t − 2): y₃(t) = ∫ x(τ)·h₃(t − τ) dτ, con x(τ) ≠ 0 si τ ≥ 1 y h₃(t − τ) ≠ 0 si t − τ ≥ 2 → τ ≤ t − 2',
                  'Intervalo 1: t − 2 &lt; 1 → t &lt; 3 → no se superponen: y₃ = 0',
                  'Intervalo 2: t ≥ 3 → y₃ = ∫<sub>1</sub><sup>t−2</sup> e<sup>−τ</sup>·e<sup>−4(t−τ)</sup> dτ = e<sup>−4t</sup>∫<sub>1</sub><sup>t−2</sup> e<sup>3τ</sup> dτ = ' + F('e<sup>−4t</sup>', '3') + '(e<sup>3t−6</sup> − e<sup>3</sup>) = ⅓(e<sup>−t−6</sup> − e<sup>3−4t</sup>)',
                  'y(t) = 0 si t &lt; 0 ; −2e<sup>−t−1</sup> si 0 ≤ t &lt; 2 ; −2e<sup>−t−1</sup> + e<sup>1−t</sup> si 2 ≤ t &lt; 3 ; −2e<sup>−t−1</sup> + e<sup>1−t</sup> + ⅓(e<sup>−t−6</sup> − e<sup>3−4t</sup>) si t ≥ 3') + figs((fy, 'y(t)'))
    d3 = dev_mano('T₀ = 6 (se repite el pulso de 2 entre 0 y 2 y el impulso −δ(t − 5)) → ω₀ = 2π/6 = π/3',
                  'a<sub>k</sub> = ' + F('1', '6') + '[ ∫<sub>0</sub><sup>2</sup> 2·e<sup>−jkπt/3</sup> dt − ∫ δ(t − 5)·e<sup>−jkπt/3</sup> dt ]',
                  '∫<sub>0</sub><sup>2</sup> 2·e<sup>−jkπt/3</sup> dt = ' + F('2', 'jkπ/3') + '(1 − e<sup>−j2πk/3</sup>) = ' + F('12 sen(πk/3)', 'πk') + 'e<sup>−jπk/3</sup> (con 1 − e<sup>−j2θ</sup> = 2j·sen θ·e<sup>−jθ</sup>) ; el impulso da e<sup>−j5πk/3</sup>',
                  'a<sub>k</sub> = ' + F('2 sen(πk/3)', 'πk') + '·e<sup>−jπk/3</sup> − ' + F('1', '6') + 'e<sup>−j5πk/3</sup> (k ≠ 0) ; a₀ = ' + F('1', '6') + '(2·2 − 1) = ½',
                  box('x(t) = Σ<sub>k=−∞</sub><sup>∞</sup> a<sub>k</sub>·e<sup>jkπt/3</sup>') + ' (los a<sub>k</sub> con k múltiplo de 3 solo tienen el término del impulso: a₃ = ⅙, a₆ = −⅙…)')
    fX = fig_espectro([(-6, -1.2, '−2πe<tspan font-size="8">−j2</tspan>'), (0, 2.6, '6π'), (4, 1.4, '2πe<tspan font-size="8">−j24</tspan>'), (6, -1.2, '−2πe<tspan font-size="8">j2</tspan>')],
                      5, 1, 8, [-6, -5, 4, 5, 6])
    d4 = dev_filtro('−2cos(6t + 2) = −e<sup>j2</sup>e<sup>j6t</sup> − e<sup>−j2</sup>e<sup>−j6t</sup> ; e<sup>j4(t−6)</sup> = e<sup>−j24</sup>·e<sup>j4t</sup>',
                    '2πe<sup>−j24</sup>δ(ω − 4) + 6πδ(ω) − 2πe<sup>j2</sup>δ(ω − 6) − 2πe<sup>−j2</sup>δ(ω + 6)', '1 si |ω| &lt; 5 ; 0 si |ω| &gt; 5 (W = 5)',
                    'H(4) = 1 ; H(0) = 1 ; H(±6) = 0', '2πe<sup>−j24</sup>δ(ω − 4) + 6πδ(ω)', 'e<sup>j4(t−6)</sup> + 3', fX)
    d7 = dev_muestreo(2, 1, 5, '⅕', b=('d) F<sub>máx</sub> = 1 Hz y Fm = 5 Hz ≥ 2F<sub>máx</sub> = 2 Hz: las copias no se superponen (no hay aliasing) → se puede recuperar.',
                                        'Con un filtro paso bajo ideal H(F) = Δt = ⅕ para |F| &lt; Fc, con 1 &lt; Fc &lt; 5 − 1 = 4 Hz: deja solo la copia central y le devuelve la altura 2.'))
    dev = desarrollo('1º parcial · 28/09/2024 · Tema 2', [('1', '', f1 + d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('7', '', d7), ('8', '', dem_convolucion())])
    return hoja + dev


# ───────────────────────── 1º parcial 04/05/2024 · Tema 2 ─────────────────────────
def t24_05():
    x = lambda t: np.exp(-2 * t) * (u(t - 2) - u(t - 3))
    tt = np.linspace(-12, 12, 49) + .013
    y = 3 * x(tt + 5) - 3 * x(tt - 6) + 3 * x(tt)
    P.igual(y, 3 * np.exp(-2 * (tt + 5)) * (u(tt + 3) - u(tt + 2)) - 3 * np.exp(-2 * (tt - 6)) * (u(tt - 8) - u(tt - 9)) + 3 * np.exp(-2 * tt) * (u(tt - 2) - u(tt - 3)), que='24-05 ej2')
    hoja = cab('1er.Parcial', '04/05/24', 'TEMA 2', 'Señales y sistemas – Convolución de señales continuas – Serie y transformada de Fourier en tiempo continuo') + \
        ej(1, 'Dada la siguiente señal: ' + m('z(t) = 4t . [u(t − 3) − u(t − 4)]'),
           '<p class="sub"><mark>Se pide encontrar el gráfico de la señal z(0,5t + 1).</mark> <b>(10%)</b></p>',
           mano('z(0,5t + 1) = (2t + 4)·[u(t − 4) − u(t − 6)] : rampa de 12 a 16 entre t = 4 y t = 6' + ATRAS)) + \
        ej(2, 'Un sistema LTI tiene como señal de respuesta al impulso la siguiente señal:', fm(m('h(t) = 3[δ(t + 5) − δ(t − 6) + δ(t)]')),
           '<p class="sub"><mark>Se pide calcular la salida del sistema</mark> para la siguiente entrada: <b>(20%)</b></p>', fm(m('x(t) = e<sup>−2t</sup> [u(t − 2) − u(t − 3)]')),
           mano('y(t) = 3x(t + 5) − 3x(t − 6) + 3x(t) = 3e<sup>−2(t+5)</sup>[u(t + 3) − u(t + 2)] − 3e<sup>−2(t−6)</sup>[u(t − 8) − u(t − 9)] + 3e<sup>−2t</sup>[u(t − 2) − u(t − 3)]')) + \
        ej(3, 'Dada la siguiente señal: ' + m('x(t) = 4cos(8πt + 8) + 2cos(14πt) + 5'),
           '<p class="sub">Se pide encontrar <mark>los coeficientes a₀, a₁, a₄, a₇ y a₁₀</mark> de la serie de Fourier que representa a la señal, además de su expresión. <b>(15%)</b></p>',
           mano('ω₀ = 2π (T₀ = 1) ; a₀ = 5 ; a₁ = 0 ; a₄ = 2e<sup>j8</sup> ; a₇ = 1 ; a₁₀ = 0'),
           mano('x(t) = 5 + 2e<sup>j8</sup>e<sup>j8πt</sup> + 2e<sup>−j8</sup>e<sup>−j8πt</sup> + e<sup>j14πt</sup> + e<sup>−j14πt</sup>')) + \
        ej(4, 'Se poseen las siguientes señales:', fm(m('x(t) = 8sen(3πt) + 4cos(0,5πt) + 12'), True), fm(m('h(t) = 2' + F('sen(πt)', 'πt')), True),
           '<p class="sub">Se pide <mark>calcular la salida del sistema LTI y(t) = x(t)*h(t)</mark> utilizando la propiedad de convolución de la Transformada de Fourier. <b>(15%)</b></p>',
           mano('H(ω) = 2 si |ω| &lt; π → pasan 0,5π y 0 ; se corta 3π → ' + box('y(t) = 8cos(0,5πt) + 24') + ATRAS)) + \
        ej(5, 'Para un filtro paso bajo, cuya frecuencia de corte es Fc = 500 hz, <mark>representar gráficamente su función de respuesta en frecuencia (H(f)). Obtener la expresión del núcleo del filtro</mark> '
           '(respuesta al impulso h(t)). <mark>Indique cuál sería su respuesta</mark>, a una señal de entrada x(t), cuyo espectro posee un contenido de frecuencias entre los 100 hz y 350 hz. <b>(20%)</b>',
           mano('H(f) = 1 si |f| &lt; 500 Hz ; 0 si |f| &gt; 500 Hz ; h(t) = 2Fc·sinc(2Fc·t) = ' + F('sen(1000πt)', 'πt')),
           mano('100 a 350 Hz cae entero en la banda de paso → ' + box('y(t) = x(t)') + ATRAS)) + \
        ej(6, '<mark>Defina y demuestre la obtención del par de expresiones</mark> correspondientes a la Transformada de Fourier a partir de la Serie. Utilice para su respuesta todos los gráficos y '
           'desarrollos matemáticos pertinentes, justificando cada paso del proceso. <b>(20%)</b>',
           mano('X(ω) = ∫ x(t)e<sup>−jωt</sup> dt ; x(t) = ' + F('1', '2π') + '∫ X(ω)e<sup>jωt</sup> dω' + ATRAS)) + '</div>'
    g = lambda tr, xr, yr, tk, txt=(): P.senal(tr, [], xr, yr, ancho=200, alto=78, ticks=tk, textos=txt)
    f1 = figs((g([(3, 4, lambda t: 4 * t)], (-1, 5), (-1, 17.5), [3, 4], [((2.2, 12.6), '12'), ((4.1, 16.3), '16')]), 'a) z(t)'),
              (g([(2, 3, lambda t: 4 * (t + 1))], (-1, 5), (-1, 17.5), [2, 3]), 'b) z(t + 1)'),
              (g([(4, 6, lambda t: 2 * t + 4)], (-1, 7), (-1, 17.5), [4, 6], [((3.1, 12.6), '12'), ((6.1, 16.3), '16')]), 'c) z(0,5t + 1)'))
    d1 = dev_mano('Primero desplazo y después escalo: z(t + 1) = 4(t + 1) entre t = 2 y 3 ; después estiro al doble (cambio t por 0,5t): entre t = 4 y 6.',
                  'Cuenta directa: 3 ≤ 0,5t + 1 &lt; 4 ⇒ 4 ≤ t &lt; 6 ; vale 4(0,5t + 1) = 2t + 4 → 12 en t = 4 y 16 en t = 6.')
    fy = P.senal([(-3, -2, lambda t: 3 * np.exp(-2 * (t + 5))), (2, 3, lambda t: 3 * np.exp(-2 * t)), (8, 9, lambda t: -3 * np.exp(-2 * (t - 6)))], [],
                 (-4, 10), (-.06, .06), ancho=300, alto=90, ticks=[-3, -2, 2, 3, 8, 9], yticks=[(3 * np.exp(-4), '3e<tspan font-size="8">−4</tspan>'), (-3 * np.exp(-4), '−3e<tspan font-size="8">−4</tspan>')])
    d2 = dev_mano('Propiedad del impulso: x(t) * δ(t − t₀) = x(t − t₀) (corre la señal). Por linealidad:',
                  'y(t) = 3x(t + 5) − 3x(t − 6) + 3x(t) : el pulso exponencial (de e<sup>−4</sup> a e<sup>−6</sup> entre 2 y 3) aparece tres veces:',
                  '• 3x(t + 5) entre −3 y −2 ; • 3x(t) entre 2 y 3 ; • −3x(t − 6) entre 8 y 9 (invertido). Las tres tienen la misma forma y altura máxima 3e<sup>−4</sup>.') + figs((fy, 'y(t)'))
    d3 = dev_mano('Frecuencias: 8π y 14π → ω₀ = MCD(8π ; 14π) = 2π → T₀ = 2π/ω₀ = 1 ; 8π = 4ω₀ (k = 4) y 14π = 7ω₀ (k = 7).',
                  'Por Euler: 4cos(8πt + 8) = 2e<sup>j8</sup>e<sup>j8πt</sup> + 2e<sup>−j8</sup>e<sup>−j8πt</sup> ; 2cos(14πt) = e<sup>j14πt</sup> + e<sup>−j14πt</sup> ; 5 = 5·e<sup>j0</sup>',
                  'Comparando con x(t) = Σ a<sub>k</sub>e<sup>jk2πt</sup>:') + tabla_ak([('0', '5'), ('±1', '0'), ('4', '2e<sup>j8</sup>'), ('−4', '2e<sup>−j8</sup>'), ('±7', '1'), ('10', '0'), ('otros', '0')])
    fX = fig_espectro([(-3, 1.3, 'j8π'), (-.5, 1.4, '4π'), (0, 2.6, '24π'), (.5, 1.4, '4π'), (3, -1.3, '−j8π')], 1, 1, 3.7, [(-3, '−3π'), (-1, '−π'), (1, 'π'), (3, '3π')])
    d4 = dev_filtro('8sen(3πt) = ' + F('8', '2j') + '(e<sup>j3πt</sup> − e<sup>−j3πt</sup>) ; 4cos(0,5πt) = 2e<sup>j0,5πt</sup> + 2e<sup>−j0,5πt</sup>',
                    '−j8πδ(ω − 3π) + j8πδ(ω + 3π) + 4πδ(ω − 0,5π) + 4πδ(ω + 0,5π) + 24πδ(ω)', '2 si |ω| &lt; π ; 0 si |ω| &gt; π',
                    'H(±0,5π) = 2 ; H(0) = 2 ; H(±3π) = 0', '8πδ(ω − 0,5π) + 8πδ(ω + 0,5π) + 48πδ(ω)', '8cos(0,5πt) + 24', fX)
    fH = P.senal([(-500, 500, 1)], [], (-900, 900), (-.3, 1.5), ancho=200, alto=70, ticks=[(-500, '−500'), (500, '500')], rot_x='f', yticks=[(1, '1')], textos=[((30, 1.3), 'H(f)')])
    fh = P.senal([(-.006, .006, lambda t: np.sinc(1000 * t))], [], (-.0065, .0065), (-.35, 1.2), ancho=230, alto=80, ticks=[(-.001, '−1/1000'), (.001, '1/1000'), (.002, '2/1000')],
                 yticks=[(1, '1000')], textos=[((.0004, 1.05), 'h(t)')])
    d5 = dev_mano('Paso bajo ideal: deja pasar sin cambios las frecuencias |f| &lt; Fc = 500 Hz y elimina las demás.',
                  'Núcleo: h(t) = F<sup>−1</sup>{H(f)} = ∫<sub>−500</sub><sup>500</sup> e<sup>j2πft</sup> df = ' + F('sen(2π·500t)', 'πt') + ' = 2Fc·sinc(2Fc·t) = 1000·sinc(1000t)',
                  '(sinc(x) = ' + F('sen(πx)', 'πx') + '): vale 1000 en t = 0 y se anula en t = k/1000 s.',
                  'Respuesta: Y(f) = X(f)·H(f). Todo el contenido de x (100 a 350 Hz) cae donde H = 1 → Y(f) = X(f) → ' + box('y(t) = x(t)') + ', la señal sale igual.') + figs((fH, 'H(f)'), (fh, 'h(t)'))
    dev = desarrollo('1º parcial · 04/05/2024 · Tema 2', [('1', '10%', f1 + d1), ('2', '20%', d2), ('3', '15%', d3), ('4', '15%', d4), ('5', '20%', d5), ('6', '20%', dem_par())])
    return hoja + dev


# ───────────────────────── 1º parcial 21/10/2023 ─────────────────────────
def t23_10():
    h = lambda t: np.exp(-4 * t) * u(t + 2)
    tt = np.array([-4.5, -3, 0, 2, 5])
    P.igual(P.conv_num(lambda t: u(t + 3), h, tt, lim=(-3, 40)), (np.exp(8) - np.exp(-4 * tt - 12)) / 4 * u(tt + 5), .5, '23-10 ej2b')
    hoja = cab('1er.Parcial', '21/10/23', '', TEMAS_25) + \
        ej(1, 'Dada la siguiente señal: ' + m('z(t) = 3t[u(t − 1) − u(t − 5)]'),
           '<p class="sub"><mark>Se pide encontrar el gráfico de la señal z(−0,5t + 2).</mark></p>',
           mano('z(−0,5t + 2) = (6 − 1,5t) para −6 &lt; t ≤ 2 : recta de 15 (en t = −6) a 3 (en t = 2)' + ATRAS)) + \
        ej(2, 'Un sistema LTI tiene como señal de respuesta al impulso la siguiente señal:',
           fm(m('h(t) = e<sup>−4t</sup> u(t + 2)') + ';&nbsp; <mark>Se pide calcular la salida del sistema</mark> para las siguientes entradas:'),
           it('a) ' + m('x(t) = δ(t − 4)')), mano('y(t) = h(t − 4) = e<sup>−4(t−4)</sup>u(t − 2)'),
           it('b) ' + m('x(t) = u(t + 3)')), mano('y(t) = ¼(e<sup>8</sup> − e<sup>−4t−12</sup>)·u(t + 5)' + ATRAS)) + \
        ej(3, 'Dada la siguiente señal: ' + m('x(t) = −2sen(2π.15.t + 4) + cos(2π.18.t − 2) + 11'),
           '<p class="sub">Se pide encontrar <mark>los coeficientes a₀, a₁, a₃, a₅ y a₉</mark> de la serie de Fourier que representa a la señal.</p>',
           mano('F₀ = 3 Hz (ω₀ = 6π) ; a₀ = 11 ; a₁ = 0 ; a₃ = 0 ; a₅ = j·e<sup>j4</sup> ; a₉ = 0' + ATRAS)) + \
        ej(4, 'Se poseen las siguientes señales:', fm(m('x(t) = 2sen(10πt + 2) + 10cos(5πt) + 12'), True), fm(m('h(t) = 0,5' + F('sen(7πt)', 'πt')), True),
           '<p class="sub">Se pide <mark>calcular la salida del sistema LTI y(t) = x(t)*h(t)</mark> utilizando la propiedad de convolución de la Transformada de Fourier.</p>',
           mano('H(ω) = 0,5 si |ω| &lt; 7π → pasan 5π y 0 ; se corta 10π → ' + box('y(t) = 5cos(5πt) + 6') + ATRAS)) + \
        ej(5, 'Sea Nx, el número de puntos muestreados en una señal analógica x(t), separados un cierto Δt, cuyo espectro es despreciable para frecuencias mayores a una frecuencia Fmáx, '
           'y a la que se quiere aplicar la FFT sobre N puntos:',
           it('a) <mark>Exprese las condiciones que debe cumplir el valor de N.</mark>'), mano('N ≥ Nx y potencia de 2 (N = 2<sup>m</sup>)'),
           it('b) <mark>Cómo se definen los elementos del vector x1[n].</mark> al que se desea aplicar la fft de las muestras obtenidas de x(t).'),
           mano('x1[n] = x(nΔt) para 0 ≤ n ≤ Nx − 1 ; x1[n] = 0 para Nx ≤ n ≤ N − 1'),
           it('c) <mark>Exprese las condiciones que debe cumplir el valor de Δt</mark> (Justifique su respuesta).'), mano('Δt ≤ 1/(2F<sub>máx</sub>) (Fm ≥ 2F<sub>máx</sub>: sin aliasing)'),
           it('d) Para graficar x1 vs t(s) y X1 vs F (hz), con X1=fft(x1); <mark>defina los valores de ti y Fi</mark>, correspondientes a las variables independientes analógicas, indicando el intervalo de '
              'valores de las mismas, suponiendo que la primer muestra corresponde a t=0.'),
           mano('t<sub>i</sub> = iΔt ∈ [0 ; (N−1)Δt] ; F<sub>i</sub> = i/(NΔt) ∈ [0 ; Fm − ΔF], i = 0…N−1' + ATRAS)) + \
        ej(6, '<mark>Defina y demuestre, las expresiones correspondientes a x(t) y los coeficientes ak</mark>, en la serie de Fourier de tiempo continuo. Justifique cada paso del proceso deductivo '
           'necesario, para definir los coeficientes, e <mark>indique a qué tipo de funciones es aplicable</mark>. <mark>Describa las características principales de las señales básicas</mark> utilizadas, '
           'que justifiquen su utilización.', mano('x(t) = Σ a<sub>k</sub>e<sup>jkω₀t</sup> ; a<sub>k</sub> = ' + F('1', 'T₀') + '∫<sub>T₀</sub> x(t)e<sup>−jkω₀t</sup> dt ; periódicas que cumplen Dirichlet' + ATRAS)) + '</div>'
    g = lambda tr, xr, yr, tk, txt=(): P.senal(tr, [], xr, yr, ancho=200, alto=80, ticks=tk, textos=txt)
    f1 = figs((g([(1, 5, lambda t: 3 * t)], (-1, 6), (-1, 16.5), [1, 5], [((.1, 3.6), '3'), ((5.1, 15.3), '15')]), 'a) z(t)'),
              (g([(-1, 3, lambda t: 3 * (t + 2))], (-2, 4), (-1, 16.5), [-1, 3]), 'b) z(t + 2)'),
              (g([(-6, 2, lambda t: 6 - 1.5 * t)], (-7, 3), (-1, 16.5), [-6, 2], [((-5.9, 15.3), '15'), ((2.1, 3.6), '3')]), 'c) z(−0,5t + 2)'))
    d1 = dev_mano('Desplazo primero: z(t + 2) = 3(t + 2) para 1 ≤ t + 2 &lt; 5 → entre t = −1 y 3. Después cambio t por −0,5t: invierte y estira al doble → entre t = −6 y 2.',
                  'Cuenta directa: 1 ≤ −0,5t + 2 &lt; 5 ⇒ −6 &lt; t ≤ 2 ; vale 3(−0,5t + 2) = 6 − 1,5t → 3 en t = 2 y 15 en t = −6 (la rampa quedó al revés).')
    fy = P.senal([(-5, 3, lambda t: (np.exp(8) - np.exp(-4 * t - 12)) / 4)], [], (-6, 3.5), (-60, 900), ancho=220, alto=80, ticks=[-5, -2], yticks=[(np.exp(8) / 4, 'e⁸/4')])
    d2 = dev_mano('a) Propiedad del impulso: x * δ(t − 4) corre h 4 a la derecha: y(t) = h(t − 4) = e<sup>−4(t−4)</sup>u(t − 4 + 2) = e<sup>−4t+16</sup>u(t − 2).',
                  'b) y(t) = ∫ x(τ)·h(t − τ) dτ = ∫ u(τ + 3)·e<sup>−4(t−τ)</sup>u(t − τ + 2) dτ: no nulo si τ ≥ −3 y τ ≤ t + 2',
                  'Intervalo 1: t + 2 &lt; −3 → t &lt; −5 → y = 0',
                  'Intervalo 2: t ≥ −5 → y = ∫<sub>−3</sub><sup>t+2</sup> e<sup>−4t</sup>e<sup>4τ</sup> dτ = ' + F('e<sup>−4t</sup>', '4') + '(e<sup>4t+8</sup> − e<sup>−12</sup>) = ¼(e<sup>8</sup> − e<sup>−4t−12</sup>)',
                  'Para t → ∞ tiende a e<sup>8</sup>/4 = ∫ h(t) dt (la respuesta al escalón es la integral de h).') + figs((fy, 'b) y(t)'))
    d3 = dev_mano('Frecuencias 15 Hz y 18 Hz → F₀ = MCD(15 ; 18) = 3 Hz → ω₀ = 2π·3 = 6π ; T₀ = ⅓ s ; 15 = 5F₀ (k = 5) y 18 = 6F₀ (k = 6).',
                  'Por Euler: −2sen(θ) = −2·' + F('e<sup>jθ</sup> − e<sup>−jθ</sup>', '2j') + ' = j·e<sup>jθ</sup> − j·e<sup>−jθ</sup> (1/j = −j), con θ = 2π15t + 4',
                  '→ a₅ = j·e<sup>j4</sup> = e<sup>j(4 + π/2)</sup> ; a₋₅ = −j·e<sup>−j4</sup>',
                  'cos(2π18t − 2) = ½e<sup>−j2</sup>e<sup>j2π18t</sup> + ½e<sup>j2</sup>e<sup>−j2π18t</sup> → a₆ = ½e<sup>−j2</sup> ; a₋₆ = ½e<sup>j2</sup> ; a₀ = 11') + \
        tabla_ak([('0', '11'), ('1', '0'), ('3', '0'), ('5', 'j·e<sup>j4</sup>'), ('9', '0')]) + dev_mano('x(t) = 11 + j e<sup>j4</sup>e<sup>j30πt</sup> − j e<sup>−j4</sup>e<sup>−j30πt</sup> + ½e<sup>−j2</sup>e<sup>j36πt</sup> + ½e<sup>j2</sup>e<sup>−j36πt</sup>')
    fX = fig_espectro([(-10, 1.2, 'j2πe<tspan font-size="8">−j2</tspan>'), (-5, 1.6, '10π'), (0, 2.6, '24π'), (5, 1.6, '10π'), (10, -1.2, '−j2πe<tspan font-size="8">j2</tspan>')],
                      7, 1, 12, [(-10, '−10π'), (-7, '−7π'), (-5, '−5π'), (5, '5π'), (7, '7π'), (10, '10π')])
    d4 = dev_filtro('2sen(10πt + 2) = ' + F('2', '2j') + '(e<sup>j2</sup>e<sup>j10πt</sup> − e<sup>−j2</sup>e<sup>−j10πt</sup>) ; 10cos(5πt) = 5e<sup>j5πt</sup> + 5e<sup>−j5πt</sup>',
                    '−j2πe<sup>j2</sup>δ(ω − 10π) + j2πe<sup>−j2</sup>δ(ω + 10π) + 10πδ(ω − 5π) + 10πδ(ω + 5π) + 24πδ(ω)', '0,5 si |ω| &lt; 7π ; 0 si |ω| &gt; 7π',
                    'H(±5π) = 0,5 ; H(0) = 0,5 ; H(±10π) = 0', '5πδ(ω − 5π) + 5πδ(ω + 5π) + 12πδ(ω)', '5cos(5πt) + 6', fX)
    dev = desarrollo('1º parcial · 21/10/2023', [('1', '', f1 + d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', dem_fft()), ('6', '', dem_serie())])
    return hoja + dev


# ───────────────────────── 1º parcial 2025 · Tema 1.1 y Tema 1.2 ─────────────────────────
def _t25(tema):
    """los dos temas de 2025 tienen las mismas consignas con otros números"""
    if tema == '1.1':
        a, ex = .5, '0,5t'; imps = '2δ(t − 1) + δ(t + 5)'; ximp = [(1, 2), (-5, 1)]; b = 2; xs = '4cos(14πt + 8) + 2cos(49πt) + 5'
        w = (14, 49); kk = (2, 7); w0 = 7; serie_a = [('0', '5'), ('2', '2e<sup>j8</sup>'), ('−2', '2e<sup>−j8</sup>'), ('±7', '1')]
        x3 = '2sen(6πt) + 10cos(2πt) + 5cos(4πt + 2π) − 20'; W3, G3 = 5, 5; H3b = '1'
        y3 = '50cos(2πt) + 25cos(4πt) − 100'; y3b = 'y(t) = x(t)'
    else:
        a, ex = 2, '2t'; imps = '2δ(t − 9) + 3δ(t + 3)'; ximp = [(9, 2), (-3, 3)]; b = 3; xs = '4cos(27πt + 8) − 2 sen(63πt) + 8'
        w = (27, 63); kk = (3, 7); w0 = 9; serie_a = [('0', '8'), ('3', '2e<sup>j8</sup>'), ('−3', '2e<sup>−j8</sup>'), ('7', 'j'), ('−7', '−j')]
        x3 = '2sen(6πt) + 10cos(8πt) + 5cos(4πt) − 20'; W3, G3 = 7, 5; H3b = '3'
        y3 = '10sen(6πt) + 25cos(4πt) − 100'; y3b = 'y(t) = 3x(t) = 6sen(6πt) + 30cos(8πt) + 15cos(4πt) − 60'
    c = 5 * a                                    # h(t) = e^{−c t}u(t)
    hf = lambda t: np.exp(-c * t) * u(t)
    yb = lambda t: -(np.exp(-b * t) - np.exp(-c * t)) / (c - b) * u(t)
    tt = np.array([-1, .2, .5, 1, 2, 4])
    P.igual(P.conv_num(lambda t: -np.exp(-b * t) * u(t), hf, tt, lim=(0, 30)), yb(tt), 2e-3, f'25 {tema} ej1b')
    cs, cb = fmt(c), fmt(c - b)
    yimp = ' + '.join(f'{fmt(A) if A != 1 else ""}e<sup>−{cs}(t{"−" if t0 > 0 else "+"}{abs(t0)})</sup>u(t {"−" if t0 > 0 else "+"} {abs(t0)})' for t0, A in ximp)
    yb_txt = f'−{F("1", cb)}(e<sup>−{b}t</sup> − e<sup>−{cs}t</sup>)·u(t)'
    cuarto = ('Se analiza una señal en el tiempo x(t), cuyo espectro es X(F) = u(F+5)-u(F-5). Al realizar un muestreo periódico de la misma, con un Δt = 1/15 s, se obtiene x1(t). <b>(20%)</b>')
    hoja = cab('1er.Parcial', '', '', TEMAS_25 + f' (T.{tema})', nota=P.NOTA_68) + \
        ej(1, 'Un sistema LTI tiene como señal de respuesta al impulso la siguiente señal: <b>(25%)</b>', fm(f'h(t) = z({ex}); Siendo z(t) = e<sup>-5t</sup> u(t)'),
           '<p class="sub"><mark>Se pide calcular la salida del sistema</mark> teniendo en cuenta las siguientes entradas:</p>',
           it(f'a) x(t) = {imps}'), mano(f'h(t) = e<sup>−{cs}t</sup>u(t) → y(t) = {yimp}'),
           it(f'b) x(t) = -e<sup>-{b}t</sup> u(t)'), mano(f'y(t) = {yb_txt}' + ATRAS)) + \
        ej(2, 'Dada la siguiente señal: ' + m(f'x(t) = {xs}') + ', Se pide encontrar: <b>(15%)</b>',
           it('a) <mark>Los coeficientes no nulos de la serie de Fourier</mark> que representa a la señal, indicando el valor de “k” correspondiente para cada uno.'),
           mano(f'ω₀ = {w0}π ; ' + ' ; '.join(f'a<sub>{k.replace("−", "−")}</sub> = {v}' for k, v in serie_a)),
           it('b) <mark>La representación de la serie de Fourier</mark> correspondiente a la misma señal pero suponiendo que el primer término es 4cos(14t+ 8).'),
           mano(f'No tiene: 14/({w[1]}π) es irracional → la suma no es periódica y no hay serie de Fourier.')) + \
        ej(3, 'Se poseen las siguientes señales: <b>(20%)</b>', fm(m('x(t) = ' + x3), True), fm(m(f'h(t) = 5' + F(f'sen({W3}πt)', 'πt')), True),
           '<p class="sub">Se pide: a) <mark>Calcular la salida del sistema LTI</mark> y(t) = x(t)*h(t) utilizando la propiedad de convolución de la Transformada de Fourier. '
           f'b) <mark>Calcular la salida del sistema LTI si {m(f"H(ω) = {H3b}")}</mark></p>',
           mano(f'a) H(ω) = 5 si |ω| &lt; {W3}π → ' + box(f'y(t) = {y3}') + ATRAS), mano(f'b) {y3b}')) + \
        ej(4, cuarto,
           it('a) <mark>Representar gráficamente X(F) y X1(F)</mark> (transformada de Fourier de x1(t)), justificando los resultados obtenidos.'),
           mano('X1(F) = 15·Σ X(F − 15k): rectángulos de altura 15 en [15k − 5 ; 15k + 5]' + ATRAS),
           it('b) Indique, justificando su respuesta a partir del gráfico del punto a), <mark>si las muestras obtenidas en x1(t), son representativas</mark> de x(t).'),
           mano('Sí: Fm = 15 ≥ 2·5 = 10 → las copias no se pisan (queda un hueco de 5 a 10 Hz).'),
           it('c) Indique, justificando su respuesta a partir del gráfico del punto a), <mark>si al obtener las muestras con un Δt = 1/8 s, la señal es representativa</mark> de x(t).'),
           mano('No: Fm = 8 &lt; 10 → las copias se superponen entre 3 y 5 Hz (aliasing).' + ATRAS)) + \
        ej(5, '<mark>Defina y demuestre la obtención del par de expresiones</mark> correspondientes a la Transformada de Fourier, a partir de la Serie. Utilice para su respuesta todos los gráficos y '
           'desarrollos matemáticos pertinentes, justificando cada paso del proceso. <b>(20%)</b>',
           mano('X(ω) = ∫ x(t)e<sup>−jωt</sup> dt ; x(t) = ' + F('1', '2π') + '∫ X(ω)e<sup>jωt</sup> dω' + ATRAS)) + '</div>'
    fh = P.senal([(0, 3, lambda t: np.exp(-c * t))], [], (-1, 3), (-.2, 1.3), ancho=170, alto=60, ticks=[1, 2], yticks=[1])
    d1 = dev_mano(f'h(t) = z({ex}) = e<sup>−5·{ex}</sup>u({ex}) = e<sup>−{cs}t</sup>u(t) (u({ex}) = u(t): escalar no mueve el escalón).',
                  'a) Propiedad del impulso: x(t) * δ(t − t₀) = h(t − t₀) corrido; por linealidad cada impulso deja una copia de h con su área: ' + f'y(t) = {yimp}',
                  f'b) y(t) = ∫ x(τ)h(t − τ) dτ = −∫ e<sup>−{b}τ</sup>u(τ)·e<sup>−{cs}(t−τ)</sup>u(t − τ) dτ : no nulo si 0 ≤ τ ≤ t',
                  'Intervalo 1: t &lt; 0 → y = 0',
                  f'Intervalo 2: t ≥ 0 → y = −e<sup>−{cs}t</sup>∫<sub>0</sub><sup>t</sup> e<sup>{cb}τ</sup> dτ = −' + F(f'e<sup>−{cs}t</sup>', cb) + f'(e<sup>{cb}t</sup> − 1) = ' + box(yb_txt)) + figs((fh, 'h(t)'))
    d2 = dev_mano(f'Frecuencias: {w[0]}π y {w[1]}π → ω₀ = MCD = {w0}π → T₀ = 2π/ω₀ = 2/{w0} ; {w[0]}π = {kk[0]}ω₀ (k = ±{kk[0]}) y {w[1]}π = {kk[1]}ω₀ (k = ±{kk[1]}).',
                  'Por Euler: A·cos(θ) = ' + F('A', '2') + 'e<sup>jθ</sup> + ' + F('A', '2') + 'e<sup>−jθ</sup> ; A·sen(θ) = ' + F('A', '2j') + 'e<sup>jθ</sup> − ' + F('A', '2j') + 'e<sup>−jθ</sup> ; la constante es a₀.') + \
        tabla_ak(serie_a + [('otros', '0')]) + \
        dev_mano(f'b) Con 4cos(14t + 8) las frecuencias son 14 rad/s y {w[1]}π rad/s: su cociente 14/({w[1]}π) no es un número racional, no hay un período común T₀ '
                 '(ni un ω₀ del que las dos sean múltiplos enteros). La señal no es periódica → no se puede representar con una serie de Fourier (se analiza con la transformada).')
    imps3 = ([(-6, 1.1, 'j2π'), (-4, 1.5, '5π'), (-2, 2, '10π'), (0, -2.4, '−40π'), (2, 2, '10π'), (4, 1.5, '5π'), (6, -1.1, '−j2π')] if tema == '1.1' else
             [(-8, 1.8, '10π'), (-6, 1.1, 'j2π'), (-4, 1.5, '5π'), (0, -2.4, '−40π'), (4, 1.5, '5π'), (6, -1.1, '−j2π'), (8, 1.8, '10π')])
    fX = fig_espectro(imps3, W3, 1, 9.5, [(k, f'{k}π'.replace('-', '−')) for k in sorted({W3, -W3} | {i for i, _, _ in imps3 if i})])
    if tema == '1.1':
        d3 = dev_filtro('2sen(6πt) = −j e<sup>j6πt</sup> + j e<sup>−j6πt</sup> ; 10cos(2πt) = 5e<sup>j2πt</sup> + 5e<sup>−j2πt</sup> ; 5cos(4πt + 2π) = 5cos(4πt) = 2,5e<sup>j4πt</sup> + 2,5e<sup>−j4πt</sup> (sumar 2π a la fase no cambia nada)',
                        '−j2πδ(ω − 6π) + j2πδ(ω + 6π) + 10π[δ(ω − 2π) + δ(ω + 2π)] + 5π[δ(ω − 4π) + δ(ω + 4π)] − 40πδ(ω)', '5 si |ω| &lt; 5π ; 0 si |ω| &gt; 5π (5·' + F('sen 5πt', 'πt') + ')',
                        'H(±2π) = H(±4π) = H(0) = 5 ; H(±6π) = 0', '50π[δ(ω − 2π) + δ(ω + 2π)] + 25π[δ(ω − 4π) + δ(ω + 4π)] − 200πδ(ω)', y3, fX,
                        ('b) H(ω) = 1 para toda ω → Y(ω) = X(ω) → y(t) = x(t) (h(t) = δ(t): el sistema no cambia la señal).',))
    else:
        d3 = dev_filtro('2sen(6πt) = −j e<sup>j6πt</sup> + j e<sup>−j6πt</sup> ; 10cos(8πt) = 5e<sup>j8πt</sup> + 5e<sup>−j8πt</sup> ; 5cos(4πt) = 2,5e<sup>j4πt</sup> + 2,5e<sup>−j4πt</sup>',
                        '−j2πδ(ω − 6π) + j2πδ(ω + 6π) + 10π[δ(ω − 8π) + δ(ω + 8π)] + 5π[δ(ω − 4π) + δ(ω + 4π)] − 40πδ(ω)', '5 si |ω| &lt; 7π ; 0 si |ω| &gt; 7π',
                        'H(±6π) = H(±4π) = H(0) = 5 ; H(±8π) = 0', '−j10πδ(ω − 6π) + j10πδ(ω + 6π) + 25π[δ(ω − 4π) + δ(ω + 4π)] − 200πδ(ω)', y3, fX,
                        ('b) H(ω) = 3 para toda ω → Y(ω) = 3X(ω) → ' + y3b + ' (h(t) = 3δ(t): solo amplifica).',))
    f15 = muestreo(15, 15, 5, 1, F_lim=40, extra='X1(F), Δt = 1/15')
    f8 = muestreo(8, 8, 5, 1, F_lim=22, extra='Δt = 1/8')
    XF = P.senal([(-5, 5, 1)], [], (-9, 9), (-.3, 1.5), ancho=150, alto=60, ticks=[-5, 5], rot_x='F', yticks=[1], textos=[((.5, 1.3), 'X(F)')])
    d4 = dev_mano('X(F) = u(F + 5) − u(F − 5): rectángulo de altura 1 entre −5 y 5 Hz → F<sub>máx</sub> = 5 Hz.',
                  'Muestrear: x1(t) = x(t)·Σ δ(t − nΔt) ; por modulación X1(F) = X(F) * Fm·Σ δ(F − kFm) = Fm·Σ<sub>k</sub> X(F − kFm): copias de X(F) cada Fm, multiplicadas por Fm.',
                  'a) Δt = 1/15 s → Fm = 15 Hz: copias de altura 15 centradas en 0, ±15, ±30… ocupando [15k − 5 ; 15k + 5].') + figs((XF, 'X(F)')) + figs((f15, 'X1(F) con Fm = 15 Hz')) + \
        dev_mano('b) Entre una copia y la siguiente queda un hueco (de 5 a 10 Hz): no se superponen, porque Fm = 15 ≥ 2F<sub>máx</sub> = 10. '
                 'Las muestras son representativas: con un paso bajo (5 &lt; Fc &lt; 10 Hz, ganancia 1/15) se recupera x(t).',
                 'c) Δt = 1/8 s → Fm = 8 Hz &lt; 2F<sub>máx</sub> = 10: la copia en 8 ocupa [3 ; 13] y se pisa con la central [−5 ; 5] entre 3 y 5 Hz (aliasing). '
                 'Ese tramo queda sumado (altura 16) y no se puede separar → no es representativa.') + figs((f8, 'Fm = 8 Hz: las copias se superponen'))
    dev = desarrollo(f'1º parcial · 2025 · Tema {tema}', [('1', '25%', d1), ('2', '15%', d2), ('3', '20%', d3), ('4', '20%', d4), ('5', '20%', dem_par())])
    return hoja + dev


def t25_11(): return _t25('1.1')
def t25_12(): return _t25('1.2')


# ───────────────────────── 1º parcial 2025 · Tema 01 ─────────────────────────
def t25_01():
    x = lambda t: np.exp(-2 * t) * u(t - 2)
    h1 = lambda t: u(1 - t)
    y = lambda t: np.where(t <= 3, np.exp(-4) / 2, np.exp(-2 * t + 2) / 2) + np.exp(-2 * t + 4) * u(t - 4)
    tt = np.array([0, 2.5, 3.5, 4.5, 6])
    P.igual(P.conv_num(x, h1, tt, imps_h=[(2, 1)], lim=(2, 40)), y(tt), 2e-3, '25-01 ej1')
    hoja = cab('1er.Parcial', '', 'TEMA 1', TEMAS_25) + \
        ej(1, '<mark>Se pide encontrar la salida y(t)</mark> del sistema LTI siendo x(t) y h(t) las siguientes señales:',
           fm(m('x(t) = e<sup>−2t</sup>.u(t − 2)'), True), fm(m('h(t) = u(−t + 1) + δ(t − 2)'), True),
           mano('y(t) = ½e<sup>−4</sup> si t ≤ 3 ; ½e<sup>−2t+2</sup> si t &gt; 3 ; + e<sup>−2(t−2)</sup>u(t − 4)' + ATRAS)) + \
        ej(2, 'Dada la siguiente señal x(t) se pide encontrar <mark>la representación en serie de Fourier y los coeficientes</mark> de la serie.', fm(m('x(t) = cos(6t + 2) + sen(4t) + 5'), True),
           mano('ω₀ = 2 (T₀ = π) ; a₀ = 5 ; a<sub>±2</sub> = ∓' + F('j', '2') + ' ; a₃ = ½e<sup>j2</sup> ; a₋₃ = ½e<sup>−j2</sup> ; x(t) = Σ a<sub>k</sub>e<sup>j2kt</sup>')) + \
        ej(3, 'Se pide encontrar <mark>la transformada X(w)</mark> de la siguiente señal <mark>aplicando la propiedad de Modulación</mark>:', fm(m('x(t) = cos(2t).e<sup>−5t</sup>.u(t)'), True),
           mano('X(ω) = ½' + F('1', '5 + j(ω − 2)') + ' + ½' + F('1', '5 + j(ω + 2)') + ' = ' + F('5 + jω', '(5 + jω)² + 4'))) + \
        ej(4, 'Dadas las siguientes señales:', fm(m('x(t) = 2.sen(πt) − cos(8πt + 4) − 10'), True), fm(m('h(t) = 2.' + F('sen(6πt)', 'πt')), True),
           '<p class="sub">Se pide <mark>calcular la salida del sistema LTI y(t) = x(t)*h(t)</mark> utilizando la propiedad de Convolución de la Transformada de Fourier. '
           'Dejar expresado y detallados todos los pasos, propiedades y tablas utilizadas.</p>',
           mano('H(ω) = 2 si |ω| &lt; 6π → pasan π y 0 ; se corta 8π → ' + box('y(t) = 4sen(πt) − 20') + ATRAS)) + \
        ej(5, '<mark>Se pide calcular el espectro P(F)</mark>, de la señal p(t), que se obtiene de multiplicar las señales x(t) y r(t)<br>p(t)= x(t).r(t) &nbsp; [ Muestreo periódico de la señal x(t) ]'
           '<br>Conocemos lo siguiente de las señales:',
           '<div class="figs" style="margin-left:20pt;align-items:center"><div style="text-align:left">' + m('r(t) = Σ<sub>k=−∞</sub><sup>∞</sup> δ(t − kΔt)') + '<br>con un ' + m('Δt = 0,001 s') + '</div>' +
           P.senal([(200, 400, 1), (400, 600, -2)], [], (-60, 1000), (-2.6, 1.8), ancho=250, alto=80, mano=False, ticks=[200, 400, 600], rot_x='F (Hz)',
                   yticks=[(1, '1'), (-2, '−2')], textos=[((240, 1.5), 'X(F)')]) + '</div>',
           '<p class="sub">Se pide: a) <mark>Representar analítica y gráficamente R(F) y P(F)</mark> (por lo menos 3 períodos consecutivos y 1 que sea negativo)</p>',
           mano('R(F) = 1000·Σ δ(F − 1000k) ; P(F) = 1000·Σ X(F − 1000k): +1000 en [200 ; 400] + 1000k y −2000 en [400 ; 600] + 1000k' + ATRAS),
           '<p class="sub">b) <mark>Indique si la muestra es representativa</mark>, justifique la respuesta de manera concreta.</p>',
           mano('No: F<sub>máx</sub> = 600 Hz → 2F<sub>máx</sub> = 1200 Hz &gt; Fm = 1000 Hz (aliasing).')) + '</div>'
    fy = P.senal([(-2, 3, np.exp(-4) / 2), (3, 4, lambda t: np.exp(-2 * t + 2) / 2), (4, 7, lambda t: y(t))], [], (-2.5, 7), (-.004, .035), ancho=230, alto=85,
                 ticks=[3, 4], yticks=[(np.exp(-4) / 2, '½e<tspan font-size="8">−4</tspan>'), (y(4.0001), '')])
    d1 = dev_mano('Por linealidad: y = x * u(1 − t) + x * δ(t − 2). La segunda: x(t − 2) = e<sup>−2(t−2)</sup>u(t − 4).',
                  'y₁(t) = ∫ x(τ)·u(1 − (t − τ)) dτ = ∫ e<sup>−2τ</sup>u(τ − 2)·u(τ − t + 1) dτ → τ ≥ 2 y τ ≥ t − 1 (u(1 − t) es un escalón invertido: vale 1 para t ≤ 1).',
                  'Intervalo 1: t − 1 ≤ 2 → t ≤ 3 → τ desde 2: y₁ = ∫<sub>2</sub><sup>∞</sup> e<sup>−2τ</sup> dτ = ½e<sup>−4</sup> (constante)',
                  'Intervalo 2: t &gt; 3 → τ desde t − 1: y₁ = ∫<sub>t−1</sub><sup>∞</sup> e<sup>−2τ</sup> dτ = ½e<sup>−2(t−1)</sup>',
                  'y(t) = ½e<sup>−4</sup> si t ≤ 3 ; ½e<sup>−2t+2</sup> si 3 &lt; t &lt; 4 ; ½e<sup>−2t+2</sup> + e<sup>−2t+4</sup> si t ≥ 4 (en t = 4 salta e<sup>−4</sup>).') + figs((fy, 'y(t)'))
    d2 = dev_mano('Frecuencias 6 y 4 rad/s → ω₀ = MCD(6 ; 4) = 2 → T₀ = 2π/2 = π ; 6 = 3ω₀ (k = ±3) y 4 = 2ω₀ (k = ±2).',
                  'cos(6t + 2) = ½e<sup>j2</sup>e<sup>j6t</sup> + ½e<sup>−j2</sup>e<sup>−j6t</sup> ; sen(4t) = ' + F('1', '2j') + 'e<sup>j4t</sup> − ' + F('1', '2j') + 'e<sup>−j4t</sup> = −' + F('j', '2') + 'e<sup>j4t</sup> + ' + F('j', '2') + 'e<sup>−j4t</sup>') + \
        tabla_ak([('0', '5'), ('2', '−j/2'), ('−2', 'j/2'), ('3', '½e<sup>j2</sup>'), ('−3', '½e<sup>−j2</sup>'), ('otros', '0')]) + \
        dev_mano(box('x(t) = 5 − ' + F('j', '2') + 'e<sup>j2t</sup> + ' + F('j', '2') + 'e<sup>−j2t</sup> + ½e<sup>j2</sup>e<sup>j6t</sup> + ½e<sup>−j2</sup>e<sup>−j6t</sup>'))
    d3 = dev_mano('Tabla: e<sup>−at</sup>u(t) ⟷ ' + F('1', 'a + jω') + ' (a &gt; 0) → g(t) = e<sup>−5t</sup>u(t) ⟷ G(ω) = ' + F('1', '5 + jω'),
                  'Modulación: g(t)·cos(ω₀t) = ½g(t)e<sup>jω₀t</sup> + ½g(t)e<sup>−jω₀t</sup> ⟷ ½G(ω − ω₀) + ½G(ω + ω₀) (multiplicar por e<sup>jω₀t</sup> corre el espectro ω₀)',
                  'Con ω₀ = 2: X(ω) = ½·' + F('1', '5 + j(ω − 2)') + ' + ½·' + F('1', '5 + j(ω + 2)'),
                  'Sumando: ½·' + F('(5 + jω + j2) + (5 + jω − j2)', '(5 + jω)² − (j2)²') + ' = ' + box('X(ω) = ' + F('5 + jω', '(5 + jω)² + 4')))
    fX = fig_espectro([(-8, -1.2, '−πe<tspan font-size="8">−j4</tspan>'), (-1, 1.2, 'j2π'), (0, -2.4, '−20π'), (1, -1.2, '−j2π'), (8, -1.2, '−πe<tspan font-size="8">j4</tspan>')],
                      6, 1.6, 9.5, [(-8, '−8π'), (-6, '−6π'), (-1, '−π'), (1, 'π'), (6, '6π'), (8, '8π')])
    d4 = dev_filtro('2sen(πt) = −j e<sup>jπt</sup> + j e<sup>−jπt</sup> ; −cos(8πt + 4) = −½e<sup>j4</sup>e<sup>j8πt</sup> − ½e<sup>−j4</sup>e<sup>−j8πt</sup>',
                    '−j2πδ(ω − π) + j2πδ(ω + π) − πe<sup>j4</sup>δ(ω − 8π) − πe<sup>−j4</sup>δ(ω + 8π) − 20πδ(ω)', '2 si |ω| &lt; 6π ; 0 si |ω| &gt; 6π',
                    'H(±π) = 2 ; H(0) = 2 ; H(±8π) = 0', '−j4πδ(ω − π) + j4πδ(ω + π) − 40πδ(ω)', '4sen(πt) − 20', fX)
    copias = []
    for k in (-1, 0, 1, 2):
        copias += [(200 + 1000 * k, 400 + 1000 * k, 1000), (400 + 1000 * k, 600 + 1000 * k, -2000)]
    fP = P.senal(copias, [], (-1100, 2900), (-2600, 1600), ancho=380, alto=100, ticks=[(-800, '−800'), (-400, '−400'), (200, '200'), (600, '600'), (1200, '1200'), (1600, '1600'), (2200, '2200'), (2600, '2600')],
                 rot_x='F', yticks=[(1000, '1000'), (-2000, '−2000')], textos=[((-1050, 1350), 'P(F)')])
    fR = P.senal([], [(1000 * k, 1, '1000' if k == 1 else '') for k in range(-1, 3)], (-1500, 2800), (-.3, 1.5), ancho=230, alto=60, ticks=[(-1000, '−1000'), (1000, '1000'), (2000, '2000')], rot_x='F',
                 textos=[((-1450, 1.3), 'R(F)')])
    d5 = dev_mano('a) r(t) es un tren de impulsos de período Δt = 0,001 s → Fm = 1/Δt = 1000 Hz. Su transformada es otro tren: R(F) = Fm·Σ δ(F − kFm) = 1000·Σ<sub>k</sub> δ(F − 1000k).',
                  'p(t) = x(t)·r(t) → por modulación (producto en el tiempo = convolución en la frecuencia): P(F) = X(F) * R(F) = 1000·Σ<sub>k</sub> X(F − 1000k).',
                  'Cada copia: +1000 entre 200 + 1000k y 400 + 1000k, y −2000 entre 400 + 1000k y 600 + 1000k. Dibujo k = −1 (el período negativo), 0, 1 y 2:') + \
        figs((fR, 'R(F)')) + figs((fP, 'P(F): copias cada 1000 Hz')) + \
        dev_mano('b) No es representativa. La frecuencia más alta de x(t) es F<sub>máx</sub> = 600 Hz y el teorema del muestreo pide Fm ≥ 2F<sub>máx</sub> = 1200 Hz; con Fm = 1000 Hz no se cumple.',
                 'x(t) es real, así que su espectro también ocupa de −600 a −200 Hz; esa parte, copiada en k = 1, cae entre 400 y 800 Hz, encima de la copia central: hay aliasing y no se puede separar x(t). '
                 'Haría falta Δt ≤ 1/1200 s ≈ 0,00083 s.')
    dev = desarrollo('1º parcial · 2025 · Tema 1', [('1', '', d1), ('2', '', d2), ('3', '', d3), ('4', '', d4), ('5', '', d5)])
    return hoja + dev


# ───────────────────────── 1º parcial · Reparcialización 18/02/2026 (dos versiones) ─────────────────────────
def _t26(v):
    if v == 'a':
        ex, c, s = '0,5t + 3', 3, (.5, 3)            # h = z(s0 t + s1), z = e^{−ct}u(t)
        xa, Aa, ta = '-12δ(t − 1)', -12, 1
        xb, b, tb = 'e<sup>-2t</sup> u(t + 1)', 2, -1
        x2 = '4cos(14πt + 8) + 2cos(70πt) + 5'; pedidos = 'a₀, a₁, a₂, a₋₅ y a₁₀'
        x3, h3, h3b = '2sen(15πt) + 10cos(3πt) + 12', '8' + F('sen(2πt)', 'πt'), '10πδ(t)'
        f1, demo = 180, 'Demostrar la propiedad de desplazamiento de señales, para la transformada de Fourier de tiempo continuo.'
    else:
        ex, c, s = '2t - 3', 2, (2, -3)
        xa, Aa, ta = '-10δ(t + 5)', -10, -5
        xb, b, tb = 'e<sup>-3t</sup> u(t + 1)', 3, -1
        x2 = '4cos(10πt + 8) + 2cos(120πt) + 5'; pedidos = 'a₀, a₁, a₋₁₂, a₋₇ y a₁₀'
        x3, h3, h3b = '2sen(4πt) + 10cos(2πt)', '−5' + F('sen(8πt)', 'πt'), '2πδ(t)'
        f1, demo = 150, 'Demostrar la propiedad de convolución de señales, para la transformada de Fourier de tiempo continuo.'
    # h(t) = e^{−c(s0 t + s1)} u(s0 t + s1) = e^{−c s0 t − c s1} u(t + s1/s0)
    k_, d_ = c * s[0], c * s[1]; t0 = -s[1] / s[0]
    hf = lambda t: np.exp(-k_ * t - d_) * u(t - t0)
    xbf = lambda t: np.exp(-b * t) * u(t - tb)
    ini = tb + t0
    yb = lambda t: np.exp(-d_) * np.exp(-k_ * t) * (np.exp((k_ - b) * (t - t0)) - np.exp((k_ - b) * tb)) / (k_ - b) * u(t - ini)
    tt = np.array([ini - 1, ini + .3, ini + 1, ini + 3])
    P.igual(P.conv_num(xbf, hf, tt, lim=(tb, tb + 30)), yb(tt), 2e-3, f'26{v} ej1b')
    hs = f'e<sup>−{fmt(k_)}t {"−" if d_ > 0 else "+"} {fmt(abs(d_))}</sup>u(t {"+" if t0 < 0 else "−"} {fmt(abs(t0))})'
    # y_a = A h(t − ta)
    ea = -k_ * (-ta) - d_  # exponente constante: −k(t − ta) − d = −k t + k ta − d
    ya = f'{fmt(Aa)}e<sup>−{fmt(k_)}t {"+" if ea > 0 else "−"} {fmt(abs(ea))}</sup>u(t {"+" if (t0 + ta) < 0 else "−"} {fmt(abs(t0 + ta))})'
    # y_b = e^{−d} e^{−kt} [e^{(k−b)(t−t0)} − e^{(k−b)tb}]/(k − b) = [e^{−bt −(k−b)t0 − d} − e^{−kt + (k−b)tb − d}]/(k−b)
    kb = k_ - b
    e1 = -kb * t0 - d_; e2 = kb * tb - d_
    t1 = f'e<sup>−{b}t {"+" if e1 > 0 else "−"} {fmt(abs(e1))}</sup>'; t2 = f'e<sup>−{fmt(k_)}t {"+" if e2 > 0 else "−"} {fmt(abs(e2))}</sup>'
    if kb < 0: t1, t2 = t2, t1
    q = 1 / abs(kb)
    coef = '' if q == 1 else (fmt(q) if abs(q - round(q)) < 1e-9 else F('1', fmt(abs(kb))))
    yb_txt = coef + f'({t1} − {t2})·u(t {"+" if ini < 0 else "−"} {fmt(abs(ini))})'
    if v == 'a':
        serie = [('0', '5'), ('1', '2e<sup>j8</sup>'), ('2', '0'), ('−5', '1'), ('10', '0')]; w0, k2 = '14π', 'k = ±1 (14π) y k = ±5 (70π)'
        expr = '5 + 2e<sup>j8</sup>e<sup>j14πt</sup> + 2e<sup>−j8</sup>e<sup>−j14πt</sup> + e<sup>j70πt</sup> + e<sup>−j70πt</sup>'
        y3, y3b = '96', '20π·sen(15πt) + 100π·cos(3πt) + 120π'
        pasa3 = 'H(0) = 8 ; H(±3π) = 0 y H(±15π) = 0 (3π &gt; 2π)'
        Y3 = '8·24πδ(ω) = 192πδ(ω)'
        imps3 = [(-15, 1.1, 'j2π'), (-3, 1.6, '10π'), (0, 2.6, '24π'), (3, 1.6, '10π'), (15, -1.1, '−j2π')]; W3, xr3 = 2, 17
        eu3 = '2sen(15πt) = −j e<sup>j15πt</sup> + j e<sup>−j15πt</sup> ; 10cos(3πt) = 5e<sup>j3πt</sup> + 5e<sup>−j3πt</sup>'
        X3 = '−j2πδ(ω − 15π) + j2πδ(ω + 15π) + 10π[δ(ω − 3π) + δ(ω + 3π)] + 24πδ(ω)'
        H3 = '8 si |ω| &lt; 2π ; 0 si |ω| &gt; 2π'
    else:
        serie = [('0', '5'), ('1', '2e<sup>j8</sup>'), ('−12', '1'), ('−7', '0'), ('10', '0')]; w0, k2 = '10π', 'k = ±1 (10π) y k = ±12 (120π)'
        expr = '5 + 2e<sup>j8</sup>e<sup>j10πt</sup> + 2e<sup>−j8</sup>e<sup>−j10πt</sup> + e<sup>j120πt</sup> + e<sup>−j120πt</sup>'
        y3, y3b = '−10sen(4πt) − 50cos(2πt)', '4π·sen(4πt) + 20π·cos(2πt)'
        pasa3 = 'H(±4π) = H(±2π) = −5 (las dos están dentro de |ω| &lt; 8π)'
        Y3 = '−5·X(ω)'
        imps3 = [(-4, 1.1, 'j2π'), (-2, 1.6, '10π'), (2, 1.6, '10π'), (4, -1.1, '−j2π')]; W3, xr3 = 8, 10
        eu3 = '2sen(4πt) = −j e<sup>j4πt</sup> + j e<sup>−j4πt</sup> ; 10cos(2πt) = 5e<sup>j2πt</sup> + 5e<sup>−j2πt</sup>'
        X3 = '−j2πδ(ω − 4π) + j2πδ(ω + 4π) + 10π[δ(ω − 2π) + δ(ω + 2π)]'
        H3 = '−5 si |ω| &lt; 8π ; 0 si |ω| &gt; 8π'
    figx = P.senal([(-3, 3.5, lambda t: .9 + .25 * np.sin(1.3 * t) - .2 * np.cos(2.7 * t))], [], (-3.5, 3.8), (-.3, 1.5), ancho=170, alto=65, mano=False, rot_x='t', textos=[((.1, 1.35), 'x(t)')])
    hoja = cab('1er.Parcial – Reparcialización', '18/02/26', '', TEMAS_25) + \
        ej(1, 'Un sistema LTI tiene como señal de respuesta al impulso la siguiente señal: <b>(25%)</b>', fm(f'h(t) = z({ex}); Siendo z(t) = ' + m(f'e<sup>−{c}t</sup>u(t)')),
           '<p class="sub"><mark>Se pide calcular la salida del sistema</mark> teniendo en cuenta las siguientes entradas:</p>',
           it(f'a) x(t) = {xa}'), mano(f'h(t) = {hs} → y(t) = {ya}'),
           it(f'b) x(t) = {xb}'), mano(f'y(t) = {yb_txt}' + ATRAS)) + \
        ej(2, 'Dada la siguiente señal: ' + m(f'x(t) = {x2}'),
           f'<p class="sub">Se pide encontrar <mark>los coeficientes {pedidos}</mark> de la serie de Fourier que representa a la señal, además de su expresión. <b>(15%)</b></p>',
           mano(f'ω₀ = {w0} ; ' + ' ; '.join(f'a<sub>{k}</sub> = {val}' for k, val in serie)), mano('x(t) = ' + expr)) + \
        ej(3, 'Se poseen las siguientes señales: <b>(20%)</b>', fm(m('x(t) = ' + x3), True), fm(m('h(t) = ' + h3), True),
           '<p class="sub">Se pide: a) <mark>Calcular la salida del sistema LTI</mark> y(t) = x(t)*h(t) utilizando la propiedad de convolución de la Transformada de Fourier. '
           f'b) <mark>Calcular la salida del sistema LTI si {m("h(t) = " + h3b)}</mark>.</p>',
           mano('a) ' + box('y(t) = ' + y3) + ' ; b) y(t) = ' + h3b.replace('δ(t)', '') + '·x(t) = ' + y3b + ATRAS)) + \
        ej(4, f'Dada la señal x(t) y su respectivo espectro X(f), que se muestran en las figuras, donde f1 = {f1}hz. Se pide:',
           '<div class="figs" style="justify-content:space-around">' + figx + fig_banda(1, rot='X(f)', mano=False) + '</div>',
           it('d) <mark>Representar gráfica y analíticamente, el muestreo periódico de x(t)</mark>, indicando las señales y operaciones matemáticas utilizadas.'),
           mano('x̂(t) = x(t)·r(t) = Σ x(nΔt)·δ(t − nΔt), con r(t) = Σ δ(t − nΔt)' + ATRAS),
           it('e) <mark>Representar gráfica y analíticamente, el espectro de la señal muestreada</mark> de x(t) obtenida en el punto a), indicando las propiedades y operaciones matemáticas utilizadas.'),
           mano('X̂(f) = X(f) * R(f) = Fm·Σ X(f − kFm) (modulación)' + ATRAS),
           it('f) <mark>Demostrar el teorema del muestreo</mark>, a partir del espectro obtenido en el punto b), <mark>indicando los valores válidos de Δt</mark> para que la muestra sea representativa.'),
           mano(f'Fm − f1 ≥ f1 → Fm ≥ 2f1 = {2 * f1} Hz → ' + box(f'Δt ≤ 1/{2 * f1} s'))) + \
        ej(5, f'<mark>{demo}</mark>', mano(('x(t − t₀) ⟷ e<sup>−jωt₀</sup>X(ω)' if v == 'a' else 'x(t) * h(t) ⟷ X(ω)·H(ω)') + ATRAS)) + '</div>'
    d1 = dev_mano(f'h(t) = z({ex}) = e<sup>−{c}({ex.replace("-", "−")})</sup>u({ex.replace("-", "−")}) = {hs} (el escalón empieza donde {ex.replace("-", "−")} = 0 → t = {fmt(t0)}).',
                  f'a) Propiedad del impulso: x * δ(t − t₀) = h(t − t₀) → y(t) = {fmt(Aa)}·h(t {"−" if ta > 0 else "+"} {abs(ta)}) = {ya}',
                  f'b) y(t) = ∫ x(τ)h(t − τ) dτ, con x(τ) ≠ 0 si τ ≥ {tb} y h(t − τ) ≠ 0 si t − τ ≥ {fmt(t0)} → τ ≤ t {"−" if t0 > 0 else "+"} {fmt(abs(t0))}',
                  f'Intervalo 1: t {"−" if t0 > 0 else "+"} {fmt(abs(t0))} &lt; {tb} → t &lt; {fmt(ini)} → y = 0',
                  f'Intervalo 2: t ≥ {fmt(ini)} → y = ∫<sub>{tb}</sub><sup>t {"−" if t0 > 0 else "+"} {fmt(abs(t0))}</sup> e<sup>−{b}τ</sup>·e<sup>−{fmt(k_)}(t − τ) {"−" if d_ > 0 else "+"} {fmt(abs(d_))}</sup> dτ = '
                  f'e<sup>−{fmt(k_)}t {"−" if d_ > 0 else "+"} {fmt(abs(d_))}</sup>∫ e<sup>{fmt(kb)}τ</sup> dτ',
                  '= ' + box(yb_txt) + f' (en t = {fmt(ini)} vale 0: la salida arranca continua)')
    d2 = dev_mano(f'Frecuencias: {x2.split("cos(")[1].split("t")[0]} y {x2.split("cos(")[2].split("t")[0]} → ω₀ = MCD = {w0} → {k2}.',
                  'Por Euler: 4cos(θ + 8) = 2e<sup>j8</sup>e<sup>jθ</sup> + 2e<sup>−j8</sup>e<sup>−jθ</sup> ; 2cos(φ) = e<sup>jφ</sup> + e<sup>−jφ</sup> ; la constante 5 es a₀. Los demás a<sub>k</sub> son 0.') + \
        tabla_ak(serie) + dev_mano(box('x(t) = ' + expr))
    fX = fig_espectro(imps3, W3, 1, xr3, [(k, f'{k}π'.replace('-', '−')) for k in sorted({W3, -W3} | {i for i, _, _ in imps3 if i})])
    d3 = dev_filtro(eu3, X3, H3, pasa3, Y3, y3, fX,
                    (f'b) h(t) = {h3b} → y(t) = x(t) * {h3b} = {h3b.replace("δ(t)", "")}·x(t) (el impulso es el neutro de la convolución; H(ω) = {h3b.replace("δ(t)", "")} constante) → y(t) = {y3b}',))
    fr = P.senal([], [(k, 1, '') for k in range(-3, 4)], (-3.6, 3.6), (-.3, 1.5), ancho=170, alto=60, ticks=[(-1, '−Δt'), (1, 'Δt'), (2, '2Δt')], textos=[((.2, 1.3), 'r(t)')])
    fxs = P.senal([], [(k * .5, .9 + .25 * np.sin(1.3 * k * .5) - .2 * np.cos(2.7 * k * .5), '') for k in range(-6, 7)], (-3.5, 3.8), (-.3, 1.5), ancho=170, alto=65,
                  textos=[((.1, 1.35), 'x̂(t)')])
    d4 = dev_mano('d) Muestrear es multiplicar x(t) por el tren de impulsos r(t) = Σ<sub>n</sub> δ(t − nΔt): x̂(t) = x(t)·r(t) = Σ<sub>n</sub> x(nΔt)·δ(t − nΔt) '
                  '(propiedad de muestreo del impulso: x(t)δ(t − t₀) = x(t₀)δ(t − t₀)). Queda un tren de impulsos con las alturas de x en cada nΔt.') + figs((fr, 'r(t)'), (fxs, 'x̂(t)')) + \
        dev_mano('e) r(t) es periódica (T = Δt): su serie tiene todos los a<sub>k</sub> = 1/Δt, así que R(f) = Fm·Σ<sub>k</sub> δ(f − kFm), Fm = 1/Δt.',
                 'Propiedad de modulación (producto en el tiempo = convolución en la frecuencia): X̂(f) = X(f) * R(f) = Fm·Σ<sub>k</sub> X(f − kFm): copias de X(f) cada Fm, multiplicadas por Fm.') + \
        figs((fig_banda(1, 2, 2.6, rot='X̂(f), Fm ≥ 2f1'), 'copias separadas'), (fig_banda(1, 2, 1.5, ancho=300, rot='Fm &lt; 2f1'), 'copias superpuestas (aliasing)')) + \
        dev_mano(f'f) La copia central ocupa [−f1 ; f1] y la siguiente [Fm − f1 ; Fm + f1]. No se superponen si Fm − f1 ≥ f1 → ' + box('Fm ≥ 2·f1') + ' (teorema del muestreo, Nyquist).',
                 f'Con f1 = {f1} Hz: Fm ≥ {2 * f1} Hz → Δt = 1/Fm ≤ 1/{2 * f1} s ≈ ' + f'{1000 / (2 * f1):.2f}'.replace('.', ',') + ' ms. Así un paso bajo con f1 &lt; Fc &lt; Fm − f1 y ganancia Δt devuelve x(t).')
    dev = desarrollo(f'1º parcial · Reparcialización 18/02/2026 · versión {v.upper()}', [('1', '25%', d1), ('2', '15%', d2), ('3', '20%', d3), ('4', '', d4),
                                                                                       ('5', '', dem_desplazamiento() if v == 'a' else dem_convolucion())])
    return hoja + dev


def t26_a(): return _t26('a')
def t26_b(): return _t26('b')


# ───────────────────────── 1º parcial intensivo 23/02/2023 (Matemática Superior) ─────────────────────────
def t23_int():
    import sympy as sp
    t, s = sp.symbols('t s', real=True)
    y = (-sp.Rational(9, 2) * sp.exp(-t) + 24 * sp.exp(-2 * t) - sp.Rational(39, 2) * sp.exp(-3 * t))
    x = 3 * sp.exp(-2 * t)
    assert sp.simplify(sp.diff(y, t, 2) + 4 * sp.diff(y, t) + 3 * y - (2 * x + 5 * sp.diff(x, t))) == 0
    assert y.subs(t, 0) == 0 and sp.diff(y, t).subs(t, 0) == 15            # y'(0⁺) = 5·x(0⁺)
    assert sp.simplify(sp.apart((s + 1) / ((s + 2) * (s + 3)), s) - (-1 / (s + 2) + 2 / (s + 3))) == 0
    assert sp.simplify(sp.apart(3 * (5 * s + 2) / ((s + 1) * (s + 2) * (s + 3)), s) - (-sp.Rational(9, 2) / (s + 1) + 24 / (s + 2) - sp.Rational(39, 2) / (s + 3))) == 0
    g = lambda tt: 2 * np.exp(-2 * tt + 1) * u(tt - 3)
    tt = np.array([0, 2, 5, 6.5, 8])
    P.igual(P.conv_num(lambda q: g(q) + 0, g, tt, lim=(3, 40)) + 2 * np.exp(-2 * (tt + 2) + 1) * u(tt - 1),
            4 * (tt - 6) * np.exp(-2 * tt + 2) * u(tt - 6) + 2 * np.exp(-2 * tt - 3) * u(tt - 1), 2e-4, 'int ej1')
    hoja = cab('1er.Parcial – 1H90MS', '23/02/2023', '', 'Señales y sistemas – Convolución de señales continuas – Serie y transformada de Fourier – Aplicaciones en la resolución de ecuaciones diferenciales',
               curso=False, catedra='Cátedra de Matemática Superior') + \
        ej(1, '<b><mark>Encontrar la salida del siguiente sistema LTI</mark>, a partir de los siguientes datos, siendo x(t) y h(t) las señales de entrada y respuesta al impulso. (30%)</b>',
           fm(m('x(t) = 2e<sup>−2t+1</sup>u(t − 3) + δ(t + 2)')), fm(m('h(t) = x(t) − δ(t + 2)')),
           mano('h(t) = 2e<sup>−2t+1</sup>u(t − 3) → y(t) = 4(t − 6)e<sup>−2t+2</sup>u(t − 6) + 2e<sup>−2t−3</sup>u(t − 1)' + ATRAS)) + \
        ej(2, '<b><mark>Encontrar la salida del sistema LTI</mark> descripto por la siguiente ecuación diferencial: (20%)</b>',
           fm(m(F('d²y(t)', 'dt²') + ' + 4' + F('dy(t)', 'dt') + ' + 3y(t) = 2x(t) + 5' + F('dx(t)', 'dt'))), '<p class="sub">Sabiendo que:</p>', fm(m('x(t) = 3e<sup>−2t</sup>u(t)')),
           mano('H(ω) = ' + F('5jω + 2', '(jω + 1)(jω + 3)') + ' ; y(t) = (−' + F('9', '2') + 'e<sup>−t</sup> + 24e<sup>−2t</sup> − ' + F('39', '2') + 'e<sup>−3t</sup>)·u(t)' + ATRAS)) + \
        ej(3, '<i><mark>Encontrar la anti-transformada de Fourier</mark> de la siguiente señal: (20%)</i>',
           fm(m('x(ω) = 2δ(ω − 4) − 2δ(ω + 4) − ' + F('jω + 1', '(jω)² + 5jω + 6') + ' − 8'), True),
           mano('x(t) = ' + F('2j', 'π') + 'sen(4t) + e<sup>−2t</sup>u(t) − 2e<sup>−3t</sup>u(t) − 8δ(t)' + ATRAS)) + \
        ej(4, '<mark>Explicar tres propiedades de los sistemas LTI.</mark> <b>(15%)</b>', mano('memoria (h = Kδ), causalidad (h = 0 si t &lt; 0), estabilidad (∫|h| &lt; ∞)' + ATRAS)) + \
        ej(5, '<mark>Demostrar la propiedad de desplazamiento</mark> de la Transformada de Fourier. <b>(15%)</b>', mano('x(t − t₀) ⟷ e<sup>−jωt₀</sup>X(ω)' + ATRAS)) + '</div>'
    d1 = dev_mano('h(t) = x(t) − δ(t + 2) = 2e<sup>−2t+1</sup>u(t − 3) = g(t). Entonces x(t) = g(t) + δ(t + 2) e y = x * h = g * g + δ(t + 2) * g.',
                  'δ(t + 2) * g = g(t + 2) = 2e<sup>−2(t+2)+1</sup>u(t − 1) = 2e<sup>−2t−3</sup>u(t − 1)',
                  'g * g = ∫ g(τ)·g(t − τ) dτ : g(τ) ≠ 0 si τ ≥ 3 ; g(t − τ) ≠ 0 si t − τ ≥ 3 → 3 ≤ τ ≤ t − 3 (hace falta t ≥ 6)',
                  'Intervalo 1: t &lt; 6 → 0 ; Intervalo 2: t ≥ 6 → ∫<sub>3</sub><sup>t−3</sup> 4e<sup>−2τ+1</sup>e<sup>−2(t−τ)+1</sup> dτ = 4e<sup>−2t+2</sup>∫<sub>3</sub><sup>t−3</sup> dτ = 4(t − 6)e<sup>−2t+2</sup>',
                  box('y(t) = 2e<sup>−2t−3</sup>u(t − 1) + 4(t − 6)e<sup>−2t+2</sup>u(t − 6)'))
    d2 = dev_mano('Transformo la ecuación (derivar ⟷ multiplicar por jω): [(jω)² + 4jω + 3]·Y(ω) = [2 + 5jω]·X(ω)',
                  'H(ω) = ' + F('Y(ω)', 'X(ω)') + ' = ' + F('5jω + 2', '(jω)² + 4jω + 3') + ' = ' + F('5jω + 2', '(jω + 1)(jω + 3)') + ' ; X(ω) = ' + F('3', 'jω + 2') + ' (e<sup>−at</sup>u(t) ⟷ ' + F('1', 'a + jω') + ')',
                  'Y(ω) = H(ω)·X(ω) = ' + F('3(5jω + 2)', '(jω + 1)(jω + 2)(jω + 3)') + ' = ' + F('A', 'jω + 1') + ' + ' + F('B', 'jω + 2') + ' + ' + F('C', 'jω + 3'),
                  'Fracciones simples (llamo s = jω y tapo cada factor): A = ' + F('3(−5 + 2)', '(1)(2)') + ' = −' + F('9', '2') + ' ; B = ' + F('3(−10 + 2)', '(−1)(1)') + ' = 24 ; C = ' + F('3(−15 + 2)', '(−2)(−1)') + ' = −' + F('39', '2'),
                  'Antitransformo término a término: ' + box('y(t) = (−' + F('9', '2') + 'e<sup>−t</sup> + 24e<sup>−2t</sup> − ' + F('39', '2') + 'e<sup>−3t</sup>)·u(t)') + ' (y(0) = 0 y y′(0⁺) = 15 = 5·x(0⁺))')
    d3 = dev_mano('Impulsos: δ(ω − ω₀) ⟷ ' + F('1', '2π') + 'e<sup>jω₀t</sup> → 2δ(ω − 4) − 2δ(ω + 4) ⟷ ' + F('1', 'π') + '(e<sup>j4t</sup> − e<sup>−j4t</sup>) = ' + F('2j', 'π') + 'sen(4t)',
                  'Constante: 1 ⟷ δ(t) → −8 ⟷ −8δ(t)',
                  'Fracción: (jω)² + 5jω + 6 = (jω + 2)(jω + 3) → ' + F('jω + 1', '(jω + 2)(jω + 3)') + ' = ' + F('A', 'jω + 2') + ' + ' + F('B', 'jω + 3') + ' ; A = ' + F('−2 + 1', '−2 + 3') + ' = −1 ; B = ' + F('−3 + 1', '−3 + 2') + ' = 2',
                  '−' + F('jω + 1', '(jω)² + 5jω + 6') + ' = ' + F('1', 'jω + 2') + ' − ' + F('2', 'jω + 3') + ' ⟷ e<sup>−2t</sup>u(t) − 2e<sup>−3t</sup>u(t)',
                  box('x(t) = ' + F('2j', 'π') + 'sen(4t) + (e<sup>−2t</sup> − 2e<sup>−3t</sup>)u(t) − 8δ(t)'))
    dev = desarrollo('1º parcial · intensivo 23/02/2023', [('1', '30%', d1), ('2', '20%', d2), ('3', '20%', d3), ('4', '15%', dem_propiedades_lti()), ('5', '15%', dem_desplazamiento())])
    return hoja + dev


EXAMENES = [
    ('parcial-2024-09-28-tema-1-resuelto', '1º parcial 28/09/2024 · Tema 1 (resuelto)', t24_1),
    ('parcial-2024-09-28-tema-2-resuelto', '1º parcial 28/09/2024 · Tema 2 (resuelto)', t24_2),
    ('parcial-2024-05-04-tema-2-resuelto', '1º parcial 04/05/2024 · Tema 2 (resuelto)', t24_05),
    ('parcial-2023-10-21-resuelto', '1º parcial 21/10/2023 (resuelto)', t23_10),
    ('parcial-2025-tema-1-1-resuelto', '1º parcial 2025 · Tema 1.1 (resuelto)', t25_11),
    ('parcial-2025-tema-1-2-resuelto', '1º parcial 2025 · Tema 1.2 (resuelto)', t25_12),
    ('parcial-2025-tema-1-resuelto', '1º parcial 2025 · Tema 1 (resuelto)', t25_01),
    ('parcial-2026-02-18-reparcializacion-a-resuelto', '1º parcial · Reparcialización 18/02/2026 · versión A (resuelto)', t26_a),
    ('parcial-2026-02-18-reparcializacion-b-resuelto', '1º parcial · Reparcialización 18/02/2026 · versión B (resuelto)', t26_b),
    ('parcial-2023-02-23-intensivo-resuelto', '1º parcial intensivo 23/02/2023 (resuelto)', t23_int),
]


def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    ch = P.A.chromium()
    for nombre, titulo, fn in EXAMENES:
        if filtro in nombre:
            P.guardar([fn()], os.path.join(P.MAT, 'p1', 'parciales', nombre + '.pdf'), 'Análisis Numérico · ' + titulo, ch)


if __name__ == '__main__':
    main()
