#!/usr/bin/env python3
"""Análisis Numérico (22) · 2º parcial: los cuestionarios en papel (Fourier en tiempo discreto, muestreo, FFT y filtros FIR),
resueltos a mano.
Cada examen va en una página larga: la hoja de la cátedra pasada en limpio (encabezado, temas, NOTA y las cuatro cuestiones
con sus opciones) con las opciones correctas encerradas y la cuenta corta abajo de cada cuestión; abajo de la línea punteada,
el desarrollo con las tablas (el muestreo opción por opción y la convolución). Las hojas se elijen «la o las opciones
correctas» y una opción mal elegida resta: acá van encerradas todas las correctas y solo ellas.
Las cuentas se comprueban al correr el script.
Salida: material/analisis-numerico/p2/parciales/<nombre>.pdf
Uso, desde la raíz:  python3 herramientas/quiz/an_p2.py [parte del nombre]
"""
import os, sys
from fractions import Fraction as Fr

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from an_papel import *            # noqa: E402,F401,F403
import an_papel as P              # noqa: E402

P.CSS += """
.an .ar { font-family: Arial, 'Liberation Sans', sans-serif; font-size: 10.4pt; }
.an .ins { margin: 0 0 8pt; font-size: 11pt; }
.an .op { margin: 2pt 0 1pt 36pt; padding-left: 18pt; text-indent: -18pt; }
.an .op > .l { display: inline-block; width: 18pt; text-indent: 0; }
.an .circ { display: inline-block; border: 1.3pt solid #1d4ed8; border-radius: 50%; padding: 0 2.5pt; margin: -2pt 0 -2pt -4pt;
            transform: rotate(-8deg); line-height: 1.1; }
.an .ej .mano.r { margin-top: 3pt; }
table.tm.cv td { min-width: 22pt; }
"""

TEMAS = ('Señales y sistemas – Convolución de señales continuas y discretas – Serie y transformada de Fourier – Análisis de Fourier'
         ' en tiempo discreto – Muestreo y Filtros')
INS = ('<div class="ins">En todas las cuestiones planteadas, seleccionar la o las opciones que considere correctas. Tener claro que'
       ' la elección de una opción incorrecta restará puntaje.</div>')


def c(x):
    """número con coma; las fracciones como en la hoja"""
    if isinstance(x, Fr): return f'{x.numerator}/{x.denominator}' if x.denominator != 1 else str(x.numerator)
    return f'{x:g}'.replace('.', ',')


# ───────────────────────── cuentas ─────────────────────────
def muestreo(F, T, dt, N=None):
    """Fm, si es representativa, cuántas muestras no nulas tiene x[n] y las frecuencias digitales F·Δt (con lo que se ven)"""
    dt = Fr(str(dt))
    fm = 1 / dt
    rep = fm >= 2 * max(F)
    nm = Fr(str(T)) / dt
    fd = [Fr(f) * dt for f in F]
    alias = [abs(f - round(f)) for f in fd]          # la frecuencia que se ve, en [0; 0,5]
    return dict(fm=fm, rep=rep, nm=nm, fd=fd, alias=alias, fft=None if N is None else N >= nm)


def conv(x, nx, h, nh):
    y = [0] * (len(x) + len(h) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(h): y[i + j] += a * b
    return y, list(range(nx + nh, nx + nh + len(y)))


def tabla_conv(x, nx, h, nh):
    """la convolución «multiplicando como una cuenta»: cada fila es x por un valor de h, corrida un lugar"""
    y, ny = conv(x, nx, h, nh)
    L = len(y)
    filas = [['x[n]'] + [str(v) for v in x] + [''] * (L - len(x))]
    for j, b in enumerate(h):
        filas.append([f'× {b}'] + [''] * j + [str(a * b) for a in x] + [''] * (L - len(x) - j))
    filas.append(['y[n]'] + [str(v) for v in y])
    filas.append(['n'] + [str(v) for v in ny])
    h_ = '<table class="tm cv">' + ''.join('<tr>' + ''.join(f'<td{" class=hl" if k == len(filas) - 2 and i else ""}>{v}</td>'
                                                               for i, v in enumerate(f)) + '</tr>' for k, f in enumerate(filas)) + '</table>'
    return h_, y, ny


def tabla_muestreo(F, T, opciones, N=None):
    """una fila por opción: Δt → Fm → ¿Fm ≥ 2·Fmáx? → muestras no nulas → frecuencias digitales"""
    enc = ['', 'Δt', 'Fm = 1/Δt', f'Fm ≥ {c(2 * max(F))}?', f'muestras = {c(T)}/Δt'] + [f'f{"₁₂"[i]} = {c(f)}·Δt' for i, f in enumerate(F)]
    filas = []
    for letra, dt in opciones:
        r = muestreo(F, T, dt)
        fd = [c(float(f)) + ('' if a == f else f' ≡ {c(float(a))}') for f, a in zip(r['fd'], r['alias'])]
        filas.append([letra + ')', c(float(Fr(str(dt)))), f'{c(float(r["fm"]))} Hz', 'sí' if r['rep'] else 'no', c(int(r['nm']))] + fd)
    return tabla(enc, filas)


# ───────────────────────── piezas de la hoja ─────────────────────────
def op(letra, texto, bien=False):
    l = f'<span class="circ">{letra})</span>' if bien else f'{letra})'
    return f'<div class="op"><span class="l">{l}</span>{texto}</div>'


def cuestion(n, texto, ops, correctas, nota):
    """ops: [(letra, texto)], correctas: 'bd'"""
    return ej(n, texto, *[op(L, t, L in correctas) for L, t in ops], mano(nota))


def hoja(cabecera, *ejs):
    return cabecera + INS + '<div class="ar">' + ''.join(ejs) + '</div></div>'


def senal(a1, f1, a2, f2, T):
    return (m(f'x(t) = {a1}<span class="r"> . </span>cos(2π {f1} t) + {a2}<span class="r"> . </span>se n(2π {f2} t)')
            + f' con 0≤t ≤{T}s y x(t) = 0 para otros t')


# ───────────────────────── exámenes ─────────────────────────
def rep_1():
    """2do.Parcial – Reparcialización 28/02/25 · temas (1)"""
    FQ, T = (1500, 50), 10
    a = muestreo(FQ, T, '0.0005'); b = muestreo(FQ, T, '0.0002', 100000); cc = muestreo(FQ, T, '0.001'); d = muestreo(FQ, T, '0.0004', 50000)
    assert (a['rep'], b['rep'], b['fft'], cc['rep'], d['rep']) == (False, True, True, False, False)
    assert cc['fd'] == [Fr(3, 2), Fr(1, 20)]
    tc, y, ny = tabla_conv([1, 2, 4], 5, [4, -3], -10)
    assert y == [4, 5, 10, -12] and ny == [-5, -4, -3, -2]
    fm3, N3 = 10000, 10000
    assert Fr(fm3, N3) == 1 and Fr(200, fm3) == Fr(2, 100)
    h = hoja(cab('2do.Parcial', 'Reparcialización 28/02/25', temas=TEMAS + ' (1)', escudo=False),
        cuestion(1, f'Para la señal x[n] = 3 . {m(f"sen(2π {F(6, 9)} n)")}:', [
            ('a', f'Es idéntica a {m(f"y[n] = 3 . se n(2π {F(8, 3)} n)")}.'),
            ('b', 'Es periódica con N=9.'),
            ('c', f'Es idéntica a {m(f"y[n] = 3 . sen(2π {F(12, 9)} n)")}.'),
            ('d', 'Es periódica con N=3.')], 'ad',
            f'{F(6, 9)} = {F(2, 3)} (mínima expresión) → N = 3 ; {F(2, 3)} + 2 = {F(8, 3)} → idéntica (difiere en un entero) ; '
            f'{F(12, 9)} − {F(6, 9)} = {F(2, 3)} no es entero'),
        cuestion(2, f'Para el muestreo de una señal {senal(2, 1500, 3, 50, 10)}:', [
            ('a', 'Con un Δt = 0.0005s se obtiene una muestra representativa de x(t), y las frecuencias digitales en x[n] son f1 = 0.75 y f2 = 0.025.'),
            ('b', 'El vector x[n] obtenido con un Δt = 0.0002s, es una muestra representativa de x(t). Su FFT puede obtenerse con una cantidad de 100000 muestras.'),
            ('c', 'Con un Δt = 0.001s se obtiene una muestra no representativa de x(t), y las frecuencias digitales en x[n] son f1 = 1.5 y f2 = 0.05.'),
            ('d', 'El vector x[n] obtenido con un Δt = 0.0004s, es una muestra representativa de x(t). Su FFT puede obtenerse con una cantidad de 50000 muestras.')], 'bc',
            'Representativa si Fm ≥ 2·1500 = 3000 Hz ; la FFT necesita N ≥ muestras (el resto, ceros)' + ATRAS),
        cuestion(3, 'Del muestreo de una señal de tiempo continuo, no nula para 0 ≤ t &lt; 0.5s, cuyo espectro posee una Fmax = 2000hz, se obtiene un vector x[n] de dimensión '
                 'N = 10000, utilizando un intervalo de muestreo Δt = 0.0001s. Con el objeto de filtrar dicha señal, eliminando el contenido de frecuencias superior a 200 hz, '
                 'se utiliza un filtro FIR sinc enventanado.', [
            ('a', 'El núcleo del filtro, debe poseer 5000 elementos como mínimo.'),
            ('b', 'La ventana de Hamming utilizada, debe poseer la misma cantidad de elementos que x[n].'),
            ('c', 'La transformada discreta de Fourier, posee 10000 muestras con un intervalo en frecuencia ΔF = 1hz entre ellas.'),
            ('d', 'La frecuencia de corte digital del filtro es fc = 0.02.')], 'cd',
            f'Fm = 1/Δt = 10000 Hz ; ΔF = {F("Fm", "N")} = {F(10000, 10000)} = 1 Hz (c) ; fc = {F(200, 10000)} = 0,02 (d) ; '
            'el largo M del núcleo se elige (no depende de x[n]) y la ventana tiene M elementos, como el núcleo'),
        cuestion(4, 'Se realiza la convolución entre dos señales discretas x[n] y h[n], siendo los correspondientes valores de x[n] = [1,2,4] para n = 5,6,7 y '
                 'h[n] = [4,-3] para n = -10,-9.', [
            ('a', 'La longitud de y[n] (considerando valores no nulos) será 5.'),
            ('b', 'Los valores de la salida son y[n] = [4,5,12,-12].'),
            ('c', 'y[n] queda definida para n = -5,-4,-3,-2.'),
            ('d', 'y[n] queda definida para n = 1,2,3,4.')], 'c',
            'L = 3 + 2 − 1 = 4 ; empieza en 5 + (−10) = −5 → n = −5 … −2 ; y[n] = [4, 5, 10, −12]' + ATRAS))
    dev = desarrollo('2do. Parcial · Reparcialización 28/02/2025 · (1)', [
        ('2', '', tabla_muestreo(FQ, T, [('a', '0.0005'), ('b', '0.0002'), ('c', '0.001'), ('d', '0.0004')])
         + dev_mano('a) Fm = 2000 &lt; 3000: no es representativa (y 1500·0,0005 = 0,75 &gt; 0,5 se ve como 0,25).',
                    'b) representativa y 50000 muestras ≤ 100000 → la FFT se obtiene completando con ceros. ✔',
                    'c) no representativa; f₁ = 1500/1000 = 1,5 y f₂ = 50/1000 = 0,05. ✔',
                    'd) Fm = 2500 &lt; 3000: no es representativa.')),
        ('4', '', tc + dev_mano('y[n] = [4, 5, 10, −12] para n = −5, −4, −3, −2 → solo la c).'))])
    return h + dev


def rep_2():
    """2do.Parcial – Reparcialización · temas (2) (la hoja no muestra la fecha)"""
    FQ, T = (200, 15), 10
    a = muestreo(FQ, T, '0.0002', 10000); b = muestreo(FQ, T, '0.004'); cc = muestreo(FQ, T, '0.0005', 30000); d = muestreo(FQ, T, '0.005')
    assert (a['rep'], a['fft'], b['rep'], cc['rep'], cc['fft'], d['rep']) == (True, False, False, True, True, False)
    assert d['fd'] == [Fr(1), Fr(3, 40)]
    tc, y, ny = tabla_conv([1, 2, 4], 5, [4, -3], -10)
    dt3 = Fr(5, 10000)
    assert Fr(1, 2) / dt3 == 1000 and 2000 - 1000 == 1000 and Fr(100) * dt3 == Fr(1, 20) and (1 / dt3) / 2000 == 1
    h = hoja(cab('2do.Parcial', 'Reparcialización', temas=TEMAS + ' (2)', escudo=False),
        cuestion(1, 'Dada una señal de tiempo discreto, con sólo N1 elementos no nulos, indique las opciones correctas respecto a su transformada discreta de Fourier:', [
            ('a', f'Para poder calcularla, se debe adoptar un periodo N &gt; N1, obteniendo así sus valores para las frecuencias {m("f<span class=r>i</span> = " + F("i", "N"))}.'),
            ('b', 'El algoritmo FFT (transformada rápida de Fourier), se puede utilizar para obtenerla.'),
            ('c', 'Esta transformada, es una función continua y periódica de la frecuencia.'),
            ('d', 'Esta transformada, es un vector de N1 elementos.')], 'ab',
            'Se completa con ceros hasta N valores y se obtiene en fᵢ = i/N ; la FFT la calcula ; es discreta (N valores), no continua, y tiene N elementos, no N1'),
        cuestion(2, f'Para el muestreo de una señal {senal(2, 200, 3, 15, 10)}, indique las opciones correctas.', [
            ('a', 'El vector x[n] obtenido con un Δt = 0.0002s, es una muestra representativa de x(t). Su FFT puede obtenerse con una cantidad de 10000 muestras.'),
            ('b', 'Con un Δt = 0.004s se obtiene una muestra representativa de x(t), y las frecuencias digitales en x[n] son f1 = 0.80 y f2 = 0.06.'),
            ('c', 'El vector x[n] obtenido con un Δt = 0.0005s, es una muestra representativa de x(t). Su FFT puede obtenerse con una cantidad de 30000 muestras.'),
            ('d', 'Con un Δt = 0.005s se obtiene una muestra no representativa de x(t), y las frecuencias digitales en x[n] son f1 = 1.0 y f2 = 0.075.')], 'cd',
            'Representativa si Fm ≥ 2·200 = 400 Hz ; la FFT necesita N ≥ muestras' + ATRAS),
        cuestion(3, 'Del muestreo de una señal de tiempo continuo, no nula para 0 ≤ t &lt; 0.5s, cuyo espectro posee una Fmax = 500hz, se obtiene un vector x[n] de dimensión '
                 'N = 2000, utilizando un intervalo de muestreo Δt = 0.0005s. Con el objeto de filtrar dicha señal, eliminando el contenido de frecuencias superior a 100 hz, '
                 'se utiliza un filtro FIR sinc enventanado.', [
            ('a', 'El vector x[n], posee 1000 elementos nulos.'),
            ('b', 'La frecuencia de corte digital del filtro es fc = 0.1.'),
            ('c', 'La transformada discreta de Fourier, posee 2000 muestras con un intervalo en frecuencia ΔF = 1hz entre ellas.'),
            ('d', 'El núcleo del filtro, debe poseer 1000 elementos como mínimo.')], 'ac',
            f'No nulas: 0,5/0,0005 = 1000 → 2000 − 1000 = 1000 nulos (a) ; Fm = 2000 Hz → fc = {F(100, 2000)} = 0,05 (no 0,1) ; '
            f'ΔF = {F("Fm", "N")} = {F(2000, 2000)} = 1 Hz (c) ; el largo del núcleo se elige'),
        cuestion(4, 'Se realiza la convolución entre dos señales discretas x[n] y h[n], siendo los correspondientes valores de x[n] = [1,2,4] para n = 5,6,7 y '
                 'h[n] = [4,-3] para n = -10,-9.', [
            ('a', 'Los valores de la salida son y[n] = [4,5,10,-12].'),
            ('b', 'La longitud de y[n] (considerando valores no nulos) será 6.'),
            ('c', 'y[n] queda definida para n = 1,2,3,4.'),
            ('d', 'y[n] queda definida para n = -5,-4,-3,-2.')], 'ad',
            'L = 3 + 2 − 1 = 4 (no 6) ; empieza en 5 + (−10) = −5 → n = −5 … −2' + ATRAS))
    dev = desarrollo('2do. Parcial · Reparcialización · (2)', [
        ('2', '', tabla_muestreo(FQ, T, [('a', '0.0002'), ('b', '0.004'), ('c', '0.0005'), ('d', '0.005')])
         + dev_mano('a) representativa, pero tiene 50000 muestras: con 10000 no alcanza.',
                    'b) Fm = 250 &lt; 400: no es representativa (200·0,004 = 0,8 se ve como 0,2).',
                    'c) representativa y 20000 muestras ≤ 30000 → la FFT se obtiene completando con ceros. ✔',
                    'd) no representativa; f₁ = 200/200 = 1,0 y f₂ = 15/200 = 0,075. ✔')),
        ('4', '', tc + dev_mano('y[n] = [4, 5, 10, −12] para n = −5, −4, −3, −2 → a) y d).'))])
    return h + dev


def cuest_100():
    """2do.Parcial (cuestionario en papel; la foto no muestra el encabezado)"""
    FQ, T = (2200, 700), 5
    a = muestreo(FQ, T, '0.002'); cc = muestreo(FQ, T, '0.0001', 150000)
    assert not a['rep'] and cc['rep'] and cc['fft'] and cc['nm'] == 50000
    assert a['alias'] == [Fr(2, 5), Fr(2, 5)] and Fr(200) * Fr(2, 1000) == Fr(2, 5)
    al_a = [abs(f - round(f)) for f in (Fr(1400) * Fr(2, 1000), Fr(300) * Fr(2, 1000))]
    assert al_a == [Fr(1, 5), Fr(2, 5)]            # 1400 Hz se ve como 0,2 ≠ 0,4 → la a) no es idéntica
    tc, y, ny = tabla_conv([2, 0, 2], 3, [1, 1], 7)
    assert y == [2, 2, 2, 2] and ny == [10, 11, 12, 13]
    assert Fr(40000, 200000) == Fr(1, 5) and Fr(1200, 40000) == Fr(3, 100) and 3 * 40000 <= 200000
    h = hoja(cab('2do.Parcial', '', temas=TEMAS, escudo=False),
        cuestion(1, 'Dada una señal de tiempo discreto, almacenada en un vector de 100 elementos no nulos, indique las opciones correctas, respecto a su transformada '
                 'discreta de Fourier:', [
            ('a', 'Se puede obtener la misma, adoptando un período N = 500, en valores de frecuencias fk = k.0.01, con k = 0 a 100.'),
            ('b', 'Se puede obtener la misma, adoptando un período N = 500, en valores de frecuencias fk = k x 0.002, con k = 0 a 499.'),
            ('c', 'Se puede obtener con el algoritmo FFT (transformada rápida de Fourier), almacenando la señal en un vector de 200 elementos con 100 de los mismos nulos.'),
            ('d', 'Esta transformada, es una función discreta y no periódica de la frecuencia.')], 'bc',
            f'fk = {F("k", "N")} = {F("k", 500)} = k·0,002 con k = 0 … 499 (N valores) → b, no a ; 200 ≥ 100 (100 ceros) → la FFT sirve (c) ; '
            'es discreta y periódica (período N) → d no'),
        cuestion(2, f'Para el muestreo de una señal {senal(2, 2200, 3, 700, 5)}, indique las opciones correctas.', [
            ('a', f'Con un Δt = 0.002s se obtiene una muestra no representativa de x(t) e idéntica a muestras de {m("x(t) = 2 . cos(2π 1400 t) + 3 . se n(2π 300 t)")}.'),
            ('b', 'Con un Δt = 0.002s se obtiene una muestra representativa de x(t), y las frecuencias digitales en x[n] son f1 = 4.4 y f2 = 1.4.'),
            ('c', 'El vector x[n] obtenido con un Δt = 0.0001s, es una muestra representativa de x(t). Su FFT puede obtenerse con una cantidad de 150000 muestras muchas de ellas con valores nulos.'),
            ('d', f'Con un Δt = 0.002s se obtiene una muestra no representativa de x(t) e idéntica a muestras de {m("x(t) = 2 . cos(2π 200 t) + 3 . se n(2π 200 t)")}.')], 'cd',
            'Representativa si Fm ≥ 2·2200 = 4400 Hz. Con Δt = 0,002: Fm = 500 Hz, no representativa (b no)' + ATRAS),
        cuestion(3, 'Del muestreo de una señal de tiempo continuo, no nula para 0 ≤ t &lt; 3s, cuyo espectro posee una Fmax = 5000hz, se obtiene un vector x[n] de dimensión '
                 'N = 200000, utilizando una frecuencia de muestreo Fm=40000 hz. Con el objeto de filtrar dicha señal, eliminando el contenido de frecuencias superior a 1200 hz, '
                 'se utiliza un filtro FIR sinc enventanado.', [
            ('a', 'La transformada discreta de Fourier, posee valores correspondientes a frecuencias de 0 hz a 40000 hz cada ΔF = 0.2hz.'),
            ('b', 'El vector x[n], se obtiene utilizando un Δt = 3/200000s.'),
            ('c', 'La ventana de Hamming, debe poseer 200000 elementos en correspondencia con x[n].'),
            ('d', 'La frecuencia de corte digital del filtro es fc = 0.03.')], 'ad',
            f'ΔF = {F("Fm", "N")} = {F(40000, 200000)} = 0,2 Hz y k = 0 … N−1 cubre de 0 a Fm = 40000 Hz (a) ; Δt = {F(1, "Fm")} = {F(1, 40000)} s (b no) ; '
            f'la ventana tiene tantos elementos como el núcleo (c no) ; fc = {F(1200, 40000)} = 0,03 (d)'),
        cuestion(4, 'Se realiza la convolución entre dos señales discretas x[n] y h[n], siendo los correspondientes valores de x[n] = [2,0,2] para n = 3,4,5 y '
                 'h[n] = [1,1] para n = 7,8.', [
            ('a', 'La longitud de y[n] (considerando valores no nulos) será 4.'),
            ('b', 'Los valores de la salida son y[n] = [2,2,0,0].'),
            ('c', 'y[n] queda definida para n = 10,11,12,13.'),
            ('d', 'y[n] queda definida para n = 3,4,5,6,7,8.')], 'ac',
            'L = 3 + 2 − 1 = 4 ; empieza en 3 + 7 = 10 → n = 10 … 13 ; y[n] = [2, 2, 2, 2]' + ATRAS))
    dev = desarrollo('2do. Parcial · cuestionario', [
        ('2', '', tabla_muestreo(FQ, T, [('a, b, d', '0.002'), ('c', '0.0001')])
         + dev_mano('Con Δt = 0,002 cada frecuencia digital se ve por su parte fraccionaria (se le resta el entero más cercano):',
                    '2200·0,002 = 4,4 → 0,4 y 700·0,002 = 1,4 → 0,4: las dos se ven como 0,4 = 200·0,002 → idéntica a 2cos(2π200t) + 3sen(2π200t) (d) ✔',
                    'a) 1400·0,002 = 2,8 → 0,2 (se ve como 100 Hz), no 0,4: no es idéntica.',
                    'c) Fm = 10000 ≥ 4400 y 5/0,0001 = 50000 muestras ≤ 150000: el resto, ceros. ✔')),
        ('4', '', tc + dev_mano('y[n] = [2, 2, 2, 2] para n = 10 … 13 → a) y c).'))])
    return h + dev


PARCIALES = [
    ('parcial-2025-02-28-reparcializacion-1-resuelto', '2º parcial · reparcialización 28/02/2025 (1) (resuelto)', rep_1),
    ('parcial-reparcializacion-2-resuelto', '2º parcial · reparcialización (2) (resuelto)', rep_2),
    ('cuestionario-100-elementos-resuelto', '2º parcial · cuestionario en papel (resuelto)', cuest_100),
]


def main():
    ch = P.A.chromium()
    for nombre, titulo, fn in PARCIALES:
        if len(sys.argv) < 2 or sys.argv[1] in nombre:
            P.guardar([fn()], os.path.join(P.MAT, 'p2', 'parciales', nombre + '.pdf'), 'Análisis Numérico · ' + titulo, ch)


if __name__ == '__main__':
    main()
