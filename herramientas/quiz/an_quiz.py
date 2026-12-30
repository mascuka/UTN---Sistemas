#!/usr/bin/env python3
"""Análisis Numérico: el quiz del cuestionario (2º parcial: Fourier en tiempo discreto, muestreo, FFT y filtros FIR) y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/an-2do-parcial.json
- material/analisis-numerico/p2/teorico/banco-de-preguntas.pdf

De dónde sale: los cuestionarios del aula virtual (las preguntas de «indicar las afirmaciones verdaderas», que se corrigen todo o
nada) y los cuestionarios en papel de las reparcializaciones. Las capturas no se publican: acá van transcriptas, una vez cada
pregunta. Cada número se recalculó (frecuencia digital f = F·Δt, ceros de relleno N − Nx, duración N·Δt, resolución 1/(N·Δt),
largo de la convolución L1 + L2 − 1, altura del sinc 2·fc); cuando la clave del campus no coincidía con la teoría de la cátedra
(la altura del lóbulo principal del sinc es 2·fc), va lo correcto. Las marcadas «Práctica» son consignas de los cuestionarios en
papel pasadas a opción múltiple.

Desde la raíz:
  python3 herramientas/quiz/an_quiz.py           (el quiz)
  python3 herramientas/quiz/an_quiz.py --pdf     (además, el banco en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, math, os, re, sys
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'analisis-numerico')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, varias, vf, PRAC  # noqa: E402

CV = 'Cuestionario del aula virtual'
CP = 'Cuestionario en papel (reparcialización)'


def c(x): return f'{x:g}'.replace('.', ',')


def conv(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r


MUES = [  # muestreo y frecuencia digital
    varias('La señal x(t) = 5·sen(2π·2500·t) se muestrea con distintas frecuencias Fm. Indicar las afirmaciones verdaderas:',
           ['*Con Fm = 10000 Hz la muestra es representativa: f = 2500/10000 = 0,25 &lt; 0,5',
            '*Con Fm = 200 Hz hay aliasing: f = 12,5 y x[n] = 5·sen(25πn) = 0 para todo n',
            'Con Fm = 7500 Hz la muestra no es representativa, porque f = 1/3',
            'Con Fm = 1250 Hz la muestra es representativa, porque f = 2 es un número entero'],
           'Teorema del muestreo: Fm ≥ 2·F<sub>máx</sub> = 5000 Hz, o sea f = F/Fm ≤ 0,5. Con 10000 y 7500 Hz se cumple (f = 0,25 y f = 1/3: las dos representativas). '
           'Con 200 y 1250 Hz no: f = 12,5 y f = 2 caen sobre los cruces por cero del seno y las muestras dan todas 0.', CV),
    varias('La señal x(t) = 2·cos(2π·4000·t) se muestrea. Indicar las afirmaciones verdaderas:',
           ['*Con Fm = 20000 Hz la frecuencia digital es f = 1/5 y la muestra es representativa',
            '*Fm = 10000 Hz es una frecuencia de muestreo válida (f = 0,4)',
            'Con Fm = 6000 Hz la muestra es representativa',
            'La mínima frecuencia de muestreo válida es 4000 Hz'],
           'f = F/Fm: 4000/20000 = 0,2 y 4000/10000 = 0,4, los dos ≤ 0,5. Con 6000 Hz, f = 2/3 &gt; 0,5: aliasing (se confunde con f = 2/3 − 1 = −1/3). La mínima es 2·4000 = 8000 Hz.', CV),
    una('Una señal analógica tiene F<sub>máx</sub> = 2000 Hz y se muestrea con Δt = 0,0001 s. ¿Cuál es la frecuencia de Nyquist (la máxima que se puede representar)?',
        ['*5000 Hz', '2000 Hz', '10000 Hz', '4000 Hz'],
        'Fm = 1/Δt = 10000 Hz; la máxima frecuencia representable es Fm/2 = 5000 Hz ≥ 2000 Hz, así que la muestra es representativa.', PRAC),
    varias('Se muestrea x(t) = 2·cos(2π·1500·t) + 3·sen(2π·50·t) con Fm = 10000 Hz. Indicar las afirmaciones verdaderas:',
           ['*Las frecuencias digitales son f₁ = 0,15 y f₂ = 0,005', '*La muestra es representativa', 'Hay aliasing en la componente de 1500 Hz', 'f₁ = 1500 y f₂ = 50, en ciclos por muestra'],
           'f = F·Δt = F/Fm: 1500/10000 = 0,15 y 50/10000 = 0,005. Las dos son menores que 0,5: no hay aliasing.', CP),    varias('Se muestrea x(t) = 2·cos(2π·2200·t) + 3·sen(2π·700·t), con 0 ≤ t ≤ 5 s y x(t) = 0 para otros t. Indicar las opciones correctas:',
           ['*Con Δt = 0,002 s la muestra no es representativa y es idéntica a muestras de 2·cos(2π·200·t) + 3·sen(2π·200·t)',
            '*Con Δt = 0,0001 s la muestra es representativa y su FFT puede obtenerse con 150000 muestras, muchas de ellas nulas',
            'Con Δt = 0,002 s la muestra no es representativa y es idéntica a muestras de 2·cos(2π·1400·t) + 3·sen(2π·300·t)',
            'Con Δt = 0,002 s la muestra es representativa y las frecuencias digitales son f₁ = 4,4 y f₂ = 1,4'],
           'Hace falta Fm ≥ 2·2200 = 4400 Hz. Con Δt = 0,002 s, Fm = 500 Hz: no es representativa. Las frecuencias digitales se ven por su parte fraccionaria: '
           '2200·0,002 = 4,4 → 0,4 y 700·0,002 = 1,4 → 0,4, lo mismo que 200·0,002 = 0,4. En cambio 1400·0,002 = 2,8 → 0,2: no coincide. '
           'Con Δt = 0,0001 s, Fm = 10000 Hz y hay 5/0,0001 = 50000 muestras: la FFT se obtiene con cualquier N ≥ 50000 completando con ceros.', CP),
    varias('Se muestrea x(t) = 2·cos(2π·200·t) + 3·sen(2π·15·t), con 0 ≤ t ≤ 10 s y x(t) = 0 para otros t. Indicar las opciones correctas:',
           ['*Con Δt = 0,0005 s la muestra es representativa y su FFT puede obtenerse con 30000 muestras',
            '*Con Δt = 0,005 s la muestra no es representativa y las frecuencias digitales son f₁ = 1,0 y f₂ = 0,075',
            'Con Δt = 0,0002 s la muestra es representativa y su FFT puede obtenerse con 10000 muestras',
            'Con Δt = 0,004 s la muestra es representativa y las frecuencias digitales son f₁ = 0,80 y f₂ = 0,06'],
           'Hace falta Fm ≥ 400 Hz. Δt = 0,0005 → Fm = 2000 Hz y 20000 muestras ≤ 30000. Δt = 0,005 → Fm = 200 Hz: no representativa; f = F·Δt = 1,0 y 0,075. '
           'Δt = 0,0002 da 50000 muestras: con 10000 no alcanza. Δt = 0,004 → Fm = 250 Hz &lt; 400: no es representativa.', CP),
]

FFT = [  # FFT, relleno con ceros, duración y resolución
    varias('Se registran 10 s de una señal con Δt = 0,1 s y se calcula la FFT con N = 512 puntos. Indicar las afirmaciones verdaderas:',
           ['*La duración total que representa la FFT es T = N·Δt = 51,2 s', '*La resolución en frecuencia es ΔF = 1/(N·Δt) = 10/512 Hz',
            'Se agregan 512 ceros', 'Se obtienen 100 frecuencias distintas'],
           'Muestras: 10/0,1 + 1 = 101. Ceros de relleno: 512 − 101 = 411. T = 512·0,1 = 51,2 s y ΔF = 1/51,2 = 10/512 ≈ 0,0195 Hz. La FFT da N = 512 valores (la mitad útiles, hasta Fm/2).', CV),
    varias('Con los mismos datos (10 s, Δt = 0,1 s, N = 512), indicar las afirmaciones verdaderas:',
           ['*Se agregan 411 ceros al vector de muestras', '*La frecuencia de máxima oscilación que se puede representar es F = 5 Hz', 'La FFT representa T = 10 s', 'La resolución en frecuencia es ΔF = 0,1 Hz'],
           '101 muestras → 512 − 101 = 411 ceros. Fm = 10 Hz → la máxima es Fm/2 = 5 Hz. T = N·Δt = 51,2 s (no 10 s) y ΔF = 1/51,2 Hz (no 0,1).', CV),
    varias('Se registran 100 s de una señal con Δt = 0,5 s y se aplica la FFT con N = 512. Indicar las afirmaciones verdaderas:',
           ['*Se agregan 311 ceros', '*La frecuencia máxima representable es 1 Hz', 'La FFT representa T = 100 s', 'La resolución en frecuencia es ΔF = 0,5 Hz'],
           'Muestras: 100/0,5 + 1 = 201 → 512 − 201 = 311 ceros. Fm = 2 Hz → F<sub>máx</sub> = 1 Hz. T = 512·0,5 = 256 s y ΔF = 1/256 Hz.', CV),
    una('Se tienen Nx = 10000 muestras con Δt = 0,0001 s. ¿Qué N conviene para la FFT?',
        ['*16384 (la potencia de 2 siguiente a 10000)', '10000', '8192', '5000'],
        'N ≥ Nx y potencia de 2: 2¹³ = 8192 no alcanza; 2¹⁴ = 16384. Se completan 6384 ceros.', PRAC),
    vf('Para calcular la convolución de dos señales con la FFT, los dos vectores se completan con ceros hasta un largo N ≥ L1 + L2 − 1.', True,
       'Si N es menor, la FFT calcula una convolución circular y las colas se pisan. Con N ≥ L1 + L2 − 1 (y potencia de 2) el resultado coincide con la convolución lineal: y = ifft(fft(x1)·fft(x2)).', CV),
]

DISC = [  # señales discretas, TF de tiempo discreto y serie discreta
    varias('Sea x[n] = 2·cos(2π·(5/7)·n). Indicar las afirmaciones verdaderas:',
           ['*Es periódica con N = 7', '*Es idéntica a 2·cos(2π·(19/7)·n)', 'Es idéntica a 2·cos(2π·(5/14)·n)', 'No es periódica porque 5/7 no es entero'],
           'Una sinusoide discreta es periódica si f es racional: f = 5/7 = k/N → N = 7. Las frecuencias que difieren en un entero dan las mismas muestras: 19/7 = 5/7 + 2.', CV),
    varias('Sea x[n] = 2·cos(2π·(7/9)·n). Indicar las afirmaciones verdaderas:',
           ['*Es periódica con N = 9', '*Es idéntica a 2·cos(2π·(25/9)·n)', 'Es periódica con N = 7', 'Es idéntica a 2·cos(2π·(7/18)·n)'],
           'f = 7/9 (fracción irreducible) → N = 9. 25/9 = 7/9 + 2: mismas muestras.', CV),
    varias('Sea x[n] = 3·sen(2π·(6/9)·n). Indicar las afirmaciones verdaderas:',
           ['*Es periódica con N = 3', '*Da las mismas muestras que 3·sen(2π·(15/9)·n)', 'Es periódica con N = 9', 'Su frecuencia digital está en el rango representable sin ambigüedad (f ≤ 0,5)'],
           'f = 6/9 = 2/3 → N = 3 (se simplifica antes). 15/9 = 6/9 + 1. Como f = 2/3 &gt; 0,5, se confunde con 2/3 − 1 = −1/3: la misma señal se ve como una de frecuencia 1/3.', CP),
    varias('Una señal discreta de duración finita x[n]. Indicar las afirmaciones verdaderas sobre su transformada de Fourier de tiempo discreto X(f):',
           ['*X(f) es una función continua de f y periódica de período 1', '*Tomando un período de N muestras en f<sub>k</sub> = k/N se obtienen las muestras que calcula la DFT/FFT',
            'X(f) es discreta y no periódica', 'X(f) solo existe si x[n] es periódica'],
           'Una señal discreta tiene espectro periódico (período 1 en f, 2π en ω) y, si es de duración finita, continuo. La DFT toma N muestras de un período, en f<sub>k</sub> = k/N.', CV),
    varias('Una señal discreta está almacenada en un vector de 100 elementos no nulos. Indicar las opciones correctas sobre su transformada discreta de Fourier:',
           ['*Se puede obtener adoptando un período N = 500, en las frecuencias f<sub>k</sub> = k·0,002, con k = 0 a 499',
            '*Se puede obtener con la FFT, guardando la señal en un vector de 200 elementos con 100 de ellos nulos',
            'Se puede obtener adoptando N = 500, en las frecuencias f<sub>k</sub> = k·0,01, con k = 0 a 100',
            'Es una función discreta y no periódica de la frecuencia'],
           'Con N ≥ 100 (completando con ceros) la DFT da N valores en f<sub>k</sub> = k/N, k = 0 … N − 1: con N = 500, f<sub>k</sub> = k/500 = k·0,002. '
           'La FFT sirve con cualquier N ≥ 100. La DFT es discreta y periódica (se repite cada N valores).', CP),
    varias('Una señal discreta periódica de período N = 8 se representa con su serie de Fourier discreta. Indicar las afirmaciones verdaderas:',
           ['*Tiene 8 armónicas distintas', '*La serie con 8 términos la representa en forma exacta', 'Hacen falta infinitos términos, como en la serie continua', 'Tiene 4 armónicas distintas'],
           'En tiempo discreto e<sup>j2πkn/N</sup> se repite cada N valores de k: solo hay N armónicas distintas y la suma de N términos es exacta (no hay fenómeno de Gibbs).', CV),
]

FIR = [  # filtros FIR: sinc, ventanas y convolución
    varias('Se filtra una señal de N = 200 muestras (Δt = 0,001 s) con un paso bajo de corte 300 Hz, con un núcleo de M = 41 coeficientes y ventana de Hamming. Indicar las afirmaciones verdaderas:',
           ['*La ventana de Hamming tiene 41 elementos', '*La salida (convolución) tiene 240 elementos', '*La altura del lóbulo principal del sinc sin normalizar es 0,6',
            'La frecuencia de corte digital es fc = 0,3 Hz', 'La salida tiene 200 elementos'],
           'fc = Fc·Δt = 300·0,001 = 0,3 (ciclos por muestra, sin unidad de Hz). El núcleo es h[n] = 2fc·sinc(2fc·n): en n = 0 vale 2fc = 0,6. '
           'La ventana tiene tantos elementos como el núcleo (41) y la convolución N + M − 1 = 240.', CV),
    varias('Se quiere un paso bajo para una señal con F<sub>máx</sub> de interés 20 Hz, muestreada con Δt = 0,01 s (300 muestras), con M = 31 coeficientes. Indicar las afirmaciones verdaderas:',
           ['*La ventana de Hamming tiene 31 elementos', '*La frecuencia de corte digital es fc = 0,2', 'La altura del lóbulo principal es 0,5', 'La salida tiene 300 elementos'],
           'fc = 20·0,01 = 0,2 → altura 2fc = 0,4. Ventana: 31 elementos. Salida: 300 + 31 − 1 = 330.', CV),
    varias('h1 es un paso bajo de corte fc1 y h2 un paso alto de corte fc2. Indicar las afirmaciones verdaderas:',
           ['*Si fc1 &lt; fc2, h1 + h2 es un filtro rechazo de banda', '*Si fc1 &gt; fc2, h1 * h2 es un filtro paso banda', 'Si fc1 &lt; fc2, h1 * h2 es un paso banda', 'Si fc1 &gt; fc2, h1 + h2 es un rechazo de banda'],
           'En paralelo se suman las respuestas en frecuencia: si las bandas no se tocan (fc1 &lt; fc2) queda un hueco entre fc1 y fc2 → rechazo de banda. '
           'En cascada se multiplican: solo pasa lo que dejan los dos, entre fc2 y fc1 (si fc1 &gt; fc2) → paso banda.', CV),
    vf('El núcleo de un paso alto se obtiene del de un paso bajo con la misma fc como h<sub>PA</sub>[n] = δ[n] − h<sub>PB</sub>[n].', True,
       'H<sub>PA</sub> = 1 − H<sub>PB</sub>, y 1 es la transformada de δ[n] (inversión espectral).', PRAC),
    vf('Truncar el sinc con una ventana rectangular produce oscilaciones en la banda de paso y de rechazo (fenómeno de Gibbs); la ventana de Hamming las reduce a cambio de una transición más ancha.', True,
       'La ventana rectangular tiene lóbulos laterales altos; Hamming los atenúa (w[n] = 0,54 − 0,46·cos(2πn/(M − 1))).', PRAC),
]
_y = conv([1, 2, 4], [4, -3])
assert _y == [4, 5, 10, -12]
FIR += [
    varias('De una señal no nula para 0 ≤ t &lt; 3 s, con F<sub>máx</sub> = 5000 Hz, se obtiene x[n] de N = 200000 elementos con Fm = 40000 Hz. Para eliminar lo que pasa de 1200 Hz se usa un FIR sinc enventanado. Indicar las opciones correctas:',
           ['*La DFT tiene valores en las frecuencias de 0 a 40000 Hz, cada ΔF = 0,2 Hz', '*La frecuencia de corte digital es fc = 0,03',
            'x[n] se obtiene con Δt = 3/200000 s', 'La ventana de Hamming debe tener 200000 elementos, como x[n]'],
           'ΔF = Fm/N = 40000/200000 = 0,2 Hz y k = 0 … N − 1 recorre un período, de 0 a Fm. fc = 1200/40000 = 0,03. Δt = 1/Fm = 1/40000 s '
           '(hay 3·40000 = 120000 muestras no nulas y el resto son ceros). La ventana tiene tantos elementos como el núcleo, no como la señal.', CP),
    varias('De una señal no nula para 0 ≤ t &lt; 0,5 s, con F<sub>máx</sub> = 500 Hz, se obtiene x[n] de N = 2000 elementos con Δt = 0,0005 s. Para eliminar lo que pasa de 100 Hz se usa un FIR sinc enventanado. Indicar las opciones correctas:',
           ['*x[n] tiene 1000 elementos nulos', '*La DFT tiene 2000 muestras separadas ΔF = 1 Hz', 'La frecuencia de corte digital es fc = 0,1', 'El núcleo del filtro debe tener 1000 elementos como mínimo'],
           'No nulas: 0,5/0,0005 = 1000; nulas: 2000 − 1000 = 1000. Fm = 2000 Hz → ΔF = 2000/2000 = 1 Hz y fc = 100/2000 = 0,05. El largo del núcleo se elige; no depende de la señal.', CP),
]
FIR.append(una('x1[n] = [1, 2, 4] para n = 5, 6, 7 y x2[n] = [4, −3] para n = −10, −9. ¿Cuál es y[n] = x1[n] * x2[n]?',
               ['*y[n] = [4, 5, 10, −12] para n = −5 … −2', 'y[n] = [4, 5, 10, −12] para n = 5 … 8', 'y[n] = [4, −3, 8, −6, 16, −12] para n = −5 … 0', 'y[n] = [4, 11, 10, −12] para n = −5 … −2'],
               'Largo 3 + 2 − 1 = 4 y empieza en 5 + (−10) = −5. y[−5] = 1·4 = 4 ; y[−4] = 1·(−3) + 2·4 = 5 ; y[−3] = 2·(−3) + 4·4 = 10 ; y[−2] = 4·(−3) = −12.', CP))

P2 = [('Muestreo', 'Teorema del muestreo, frecuencia digital y aliasing', MUES),
      ('FFT', 'Relleno con ceros, duración, resolución y convolución con FFT', FFT),
      ('Señales discretas', 'Periodicidad, frecuencias equivalentes, TF de tiempo discreto y serie discreta', DISC),
      ('Filtros FIR', 'Sinc, ventanas, combinación de filtros y convolución discreta', FIR)]


def armar():
    return {'an-2do-parcial': dict(titulo='Análisis Numérico · 2º parcial (cuestionario)',
                                   descripcion='Fourier en tiempo discreto, muestreo, FFT y filtros FIR: las preguntas del cuestionario del aula virtual y de los cuestionarios en papel, con las cuentas y el porqué.',
                                   secciones=[dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in P2])}


def documento(q, cual):
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Análisis Numérico · ')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas del cuestionario del aula virtual (las de «indicar las afirmaciones verdaderas», que se corrigen todo o nada) y de los cuestionarios en papel, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada número se recalculó (f = F·Δt, ceros = N − Nx, T = N·Δt, ΔF = 1/(N·Δt), largo de la convolución L1 + L2 − 1, altura del sinc 2·fc).')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span>', '', doc)
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son consignas de los cuestionarios en papel pasadas a opción múltiple.')
    return doc, n


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--pdf', action='store_true'); a = ap.parse_args()
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]; vistos.add(p['en'])
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
                if p['tipo'] == 'varias': assert sum(v for _, v in p['op']) >= 2, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas')
    if a.pdf:
        doc, n = documento(qs['an-2do-parcial'], '2º parcial')
        destino = os.path.join(MAT, 'p2', 'teorico', 'banco-de-preguntas.pdf')
        pags = aco.html_a_pdf(doc, destino, 'Análisis Numérico · Banco de preguntas del cuestionario', 'Análisis Numérico · Banco de preguntas del cuestionario')
        print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
