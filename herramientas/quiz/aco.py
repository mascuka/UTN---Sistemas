#!/usr/bin/env python3
"""Arquitectura de Computadoras (ACO): los quiz del 1º y del 2º parcial, el del final (todo junto) y los bancos en PDF.

Arma, desde una sola lista de preguntas:
- quiz/aco-1er-parcial.json   Unidad 1 (sistemas numéricos, complementos, códigos, IEEE 754) y Unidad 2 hasta combinacionales.
- quiz/aco-2do-parcial.json   Secuenciales, memorias, arquitectura, instrucciones, ensamblador y buses / E-S (unidades 2 a 6).
- quiz/aco-final.json         Las dos cosas juntas, para el final.
- material/arquitectura-de-computadoras/p1/teorico/banco-de-preguntas.pdf y p2/teorico/banco-de-preguntas.pdf:
  los bancos con el formato de los otros (opciones con las correctas en verde, la respuesta y el porqué).

De dónde sale: los cuestionarios de autoevaluación del campus (2023, casi todos con 10), las revisiones de los parciales
(2020 y 2023) y los enunciados de los 1º parciales de 2023 (1K4, 1K6 y 1K11). No se publican las capturas ni las
revisiones del campus: acá van transcriptas. Cada respuesta se revisó con la teoría o con la cuenta (las numéricas se
verifican al correr el script). Las de «emparejar» quedan como una pregunta por renglón. Cuando la clave del campus
está mal, va la correcta y un «Ojo» que lo cuenta. Las que llevan «Práctica» son ejercicios armados con el mismo estilo.

Desde la raíz:
  python3 herramientas/quiz/aco.py           (los tres quiz)
  python3 herramientas/quiz/aco.py --pdf     (además, los dos bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, hashlib, html, json, os, random, re, shutil, struct, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'arquitectura-de-computadoras')

# Fuentes
AU1, AU2 = 'Autoevaluación U1 · campus 2023', 'Autoevaluación U2 · campus 2023'
CSEC, CU3, CU4, CU6 = 'Cuestionario U2 secuenciales · campus 2023', 'Cuestionario U3 · campus 2023', 'Cuestionario U4 · campus 2023', 'Cuestionario U6 · campus 2023'
P1K6, P1K4, P1K11 = '1º parcial 1K6 · 2023', '1º parcial 1K4 · 27/09/2023', '1º parcial 1K11 · 18/05/2023'
P2020T, P2020P = '1º parcial teórico · 2020', '1º parcial práctico · 2020'
P2_23, P2_20 = '2º parcial · 2023', '2º parcial · 2020'
PRAC = 'Práctica'


# ───────────────────────── Cómo se escribe cada pregunta ─────────────────────────
# Las opciones van en el orden del campus; las correctas empiezan con «*».
def _ops(ops):
    return [[o[1:].strip(), True] if o.startswith('*') else [o, False] for o in ops]


def _q(tipo, en, ops, ex, f, mal=None, practica=False, **k):
    q = dict(tipo=tipo, en=en)
    if ops is not None: q['op'] = _ops(ops)
    q.update(k)
    q['ex'] = ex
    if mal: q['mal'] = mal
    q['fuente'] = f
    if practica or f == PRAC: q['practica'] = True
    return q


def una(en, ops, ex, f, **k):
    """Las opciones se mezclan siempre igual (la semilla es el enunciado): el quiz no las mezcla y, en las armadas acá,
    la correcta quedaba casi siempre primera. «Ninguna de las anteriores» y parecidas quedan al final."""
    fijas = [o for o in ops if 'anteriores' in o.lower()]
    resto = [o for o in ops if o not in fijas]
    random.Random(hashlib.sha1(en.encode()).hexdigest()).shuffle(resto)
    return _q('una', en, resto + fijas, ex, f, **k)
def varias(en, ops, ex, f, **k): return _q('varias', en, ops, ex, f, **k)
def vf(en, v, ex, f, **k): return _q('una', en, ['*Verdadero' if v else 'Verdadero', 'Falso' if v else '*Falso'], ex, f, vf=True, **k)
def escribir(en, resp, ex, f, ph='Escribí la respuesta', **k): return _q('escribir', en, None, ex, f, resp=resp, ph=ph, **k)


def tabla(filas, cab=None):
    """Una tabla chica dentro del enunciado (línea de tiempo de un flip-flop, mapa de Karnaugh…)"""
    h = '<div class="qz-tabla"><table>'
    if cab: h += '<tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<th>{c}</th>' if i == 0 else f'<td>{c}</td>' for i, c in enumerate(f)) + '</tr>'
    return h + '</table></div>'


def b(n, base):
    return f'{n}<sub>{base}</sub>'


# ───────────────────────── Las cuentas se verifican acá ─────────────────────────
def a_base(x, base, dec=0):
    """Entero y fracción de x en la base pedida (dec dígitos fraccionarios, truncado)"""
    dig = '0123456789ABCDEF'
    e = int(x); f = x - e
    s = ''
    while True:
        s = dig[e % base] + s; e //= base
        if not e: break
    if dec:
        s += ','
        for _ in range(dec):
            f *= base; s += dig[int(f)]; f -= int(f)
    return s


def de_base(s, base):
    e, _, f = s.partition(',')
    return int(e, base) + sum(int(c, base) / base ** (k + 1) for k, c in enumerate(f))


def ieee(x):
    u = int.from_bytes(struct.pack('>f', x), 'big'); s = f'{u:032b}'
    return f'{s[0]} {s[1:9]} {s[9:]}'


def comprobar():
    assert a_base(de_base('10011110100,0001', 2), 10, 4) == '1268,0625'
    assert a_base(de_base('705,26', 8), 16, 2) == '1C5,58'
    assert a_base(de_base('650,72', 8), 10, 3) == '424,906'
    assert a_base(107.25, 2, 2) == '1101011,01'
    assert a_base(145.35, 2, 4) == '10010001,0101'
    assert a_base(de_base('111010101010,0101', 2), 16, 1) == 'EAA,5'
    assert a_base(de_base('D0AC,0F', 16), 8, 3) == '150254,036'
    assert a_base(de_base('F0E,B3', 16), 8, 3) == '7416,546'
    assert a_base(157.28, 2, 4) == '10011101,0100'
    assert a_base(de_base('8DE1,6C', 16), 2, 8) == '1000110111100001,01101100'
    assert a_base(0b1000000 - 0b101011, 2) == '10101'
    assert a_base(0xCFB07 + 0xDF9C, 16) == 'DDAA3'
    assert a_base(int('7564', 8) + int('4767', 8), 8) == '14553'
    assert a_base(0xC0001 - 0xBE8A, 16) == 'B4177'
    assert a_base(int('3765', 8) + int('746', 8), 8) == '4733'
    assert a_base(int('5702', 8) - int('345', 8), 8) == '5335'
    assert a_base(0xE67 + 0xDBA, 16) == '1C21'
    assert a_base(int('5663', 8) + int('4756', 8), 8) == '12641'
    # Complementos
    c1 = (~0b1110100) & 0xFF; s = c1 + 0b101011; s = (s & 0xFF) + (s >> 8)
    assert (f'{c1:08b}', f'{s:08b}') == ('10001011', '10110110')
    assert f'{(256 - 0b101101 - 0b11001) % 256:08b}' == '10111010'
    assert f'{(0b11101 - 0b1011) % 64:06b}' == '010010'
    r = ((~0b11101) & 0x7F) + 0b100001; r = (r & 0x7F) + (r >> 7)
    assert f'{r:07b}' == '0000100'
    r = (0b11101011 + 4096 - int('1250', 8)) % 4096
    assert f'{r:012b}' == '111001000011' and 4096 - r == 445 and (oct(445), hex(445)) == ('0o675', '0x1bd')
    # IEEE 754
    assert ieee(float(0x2A45C7)) == '0 10010100 01010010001011100011100'
    assert ieee(float(0x2F501)) == '0 10010000 01111010100000001000000'
    assert ieee(-(int('10110111111001101011', 2) + 7 / 16)) == '1 10010010 01101111110011010110111'
    assert struct.unpack('>f', bytes.fromhex('C4603000'))[0] == -896.75


# ───────────────────────── 1º parcial ─────────────────────────
P1 = []

P1.append(('Sistemas de numeración', 'Sistemas posicionales, numeral y cantidad, el polinomio y las bases', [
    varias('Seleccione de las siguientes las que sean alguna característica de los sistemas numéricos posicionales:', [
        'Que los numerales representen cantidades consecutivas', '*Que la cantidad de símbolos sea la que le da el nombre al sistema',
        '*Tener al menos dos símbolos, uno que represente la cantidad cero y otro la unidad', 'Que la cantidad de símbolos sea finita',
        'Que los numerales representen todas las cantidades posibles', 'Que los símbolos del sistema numérico estén ordenados',
        '*Que los símbolos del sistema representen cantidades consecutivas', 'Que el último símbolo represente la cantidad de símbolos en cualquier base'],
        'La base (la cantidad de símbolos) le da el nombre al sistema; hacen falta al menos el 0 y el 1, y los símbolos representan cantidades consecutivas (0, 1, 2… b−1). El último símbolo vale b−1, no b.', P2020T),
    varias('La diferencia entre signo o símbolo, numeral, cantidad o número y cifras o dígitos es (seleccione las opciones correctas):', [
        '*Que las cantidades o números se representan con numerales', 'Que los símbolos o signos del sistema numérico se usan para formar las cantidades',
        '*Que las cifras o dígitos son la cantidad de símbolos o signos de un numeral', '*Que los símbolos o signos del sistema numérico se usan para formar los numerales',
        'Que las cantidades o números se representan con cifras o dígitos'],
        'Con los símbolos se escriben los numerales, y un numeral representa una cantidad. Los dígitos (o cifras) son cuántos símbolos tiene el numeral.', P2020T),
    varias('La suma 1000 + 1000 (seleccione las respuestas correctas):', [
        '*Es igual a 2000 en cualquier base menos en la base binaria', '*Es igual a 2000 en cualquier base que tenga más de dos símbolos básicos',
        'Es igual a 2000 en cualquier base menos en la base hexadecimal', 'Es igual a 2000 solamente en la base binaria', 'Es igual a 2000 en cualquier base'],
        '1 + 1 da 2 en cualquier base que tenga el símbolo 2, o sea con más de dos símbolos. En binario 1 + 1 = 10, así que da 10000.', P2020T),
    varias('La suma 2000 + 2000 (seleccione las respuestas correctas):', [
        '*Es igual a 4000 en cualquier base que tenga más de seis símbolos básicos', '*Es igual a 4000 en cualquier base que tenga más de cuatro símbolos básicos',
        'Es igual a 4000 solamente en la base 5', 'Es igual a 4000 en cualquier base menos en la base binaria',
        '*Es igual a 4000 en cualquier base que tenga más de diez símbolos básicos', '*Es igual a 4000 en cualquier base que tenga más de cinco símbolos básicos',
        'Es igual a 4000 en cualquier base que tenga más de tres símbolos', 'Es igual a 4000 en cualquier base'],
        'Para escribir 4 hace falta el símbolo 4: base 5 o mayor, o sea más de cuatro símbolos (y entonces también más de cinco, seis o diez). En base 4, 2 + 2 = 10.', P2020T),
    varias('Sea un sistema numérico posicional con tres símbolos M, P y Q. Seleccione todas las opciones que tengan 3 valores propios posibles para esos tres símbolos:', [
        'Q = 1, P = 3 y M = 2', '*Q = 0, P = 2 y M = 1', '*Q = 0, P = 1 y M = 2', 'M = 2, P = 3 y Q = 1',
        'P = 2, M = 3 y Q = 1', 'M = 0, P = 3 y Q = 1', '*Q = 2, P = 0 y M = 1', '*M = 2, P = 0 y Q = 1'],
        'Con tres símbolos la base es 3 y los valores propios son 0, 1 y 2 (consecutivos, empezando en cero). Cualquier reparto de 0, 1 y 2 sirve; el 3 no existe en base 3.', P2020T),
    varias('Sea el numeral binario A y el numeral hexadecimal B que representan la misma cantidad (seleccione las respuestas correctas):', [
        'Si X = A + A en binario y Z = B + B en hexadecimal, X y Z a veces representan la misma cantidad',
        'Si X = A + A en binario y Z = B + B en hexadecimal, X y Z nunca representan la misma cantidad',
        'Si X = A + A en binario y Z = B + B en hexadecimal, X y Z nunca son numerales iguales',
        '*Si X = A + A en binario y Z = B + B en hexadecimal, X y Z representan siempre la misma cantidad',
        'Si X = A + A en binario y Z = B + B en hexadecimal, X y Z son siempre numerales distintos',
        '*Si X = A + A en binario y Z = B + B en hexadecimal, X y Z son numerales iguales únicamente si A = 0'],
        'Duplicar la misma cantidad da la misma cantidad, en la base que sea. Lo que cambia es cómo se escribe: los dos numerales solo coinciden cuando todo vale 0.', P2020T),
    escribir('La máxima cantidad de bits que un computador puede procesar en una sola operación se denomina…', ['longitud de palabra', 'palabra'],
             'Es la longitud de palabra: 8, 16, 32 o 64 bits según la arquitectura.', AU1),
    una('Para pasar un número entero en base decimal a base 3 se usa:', ['División y potenciación', 'Polinomio de potencia de la base 3', '*División', 'Potenciación'],
        'Divisiones sucesivas por 3: los restos, leídos del último al primero, son los dígitos. El polinomio (potencias) se usa para el camino inverso, de otra base a decimal.', P1K6),
    una('En el polinomio representativo N = Σ d<sub>j</sub>·b<sup>j</sup> (con j de −p a n−1), ¿qué representa b<sup>j</sup>?', [
        '*Peso de la posición j', 'Índice que indica la posición del dígito', 'Valor absoluto del dígito en la posición j',
        'Cantidad de símbolos distintos del sistema'],
        'b<sup>j</sup> es el peso: lo que vale una unidad en la posición j. El dígito d<sub>j</sub> dice cuántas veces está ese peso.', AU1),
    una('En el mismo polinomio, ¿qué representa b<sup>−p</sup>?', [
        'Peso del dígito más significativo', '*Peso de la fracción de menor valor: la precisión del sistema de representación',
        'Valor del dígito menos significativo', 'Cantidad de dígitos fraccionarios'],
        'Con p dígitos fraccionarios, el último pesa b<sup>−p</sup>: es el salto más chico que se puede representar, o sea la precisión.', AU1),
    una('En el mismo polinomio, ¿qué representa b?', [
        'El dígito de la posición j', '*La cantidad de símbolos distintos del sistema de numeración (la base)', 'El índice de la posición', 'El peso de la posición más significativa'],
        'b es la base: en binario 2, en octal 8, en hexadecimal 16.', AU1),
]))

P1.append(('Conversiones y operaciones', 'Pasar entre bases y sumar o restar en binario, octal y hexadecimal', [
    una(f'Convertir a decimal el número {b("10011110100,0001", 2)}:', ['1264,0025', '1268,00625', '1268,0825', '*1268,0625'],
        '10011110100₂ = 1024 + 128 + 64 + 32 + 16 + 4 = 1268, y 0,0001₂ = 2<sup>−4</sup> = 0,0625.', P1K6),
    una(f'Convertir {b("705,26", 8)} a hexadecimal:', ['2C5,25', '3D5,58', '1E5,55', '*1C5,58', '1F5,58'],
        'Por binario: cada dígito octal son 3 bits (111 000 101 , 010 110) y se reagrupa de a 4 desde la coma: 1 1100 0101 , 0101 1000 = 1C5,58.', P2020P),
    una(f'Convertir {b("650,72", 8)} a decimal:', ['324,906…', '425,006…', '224,916…', '1424,906…', '*424,906…'],
        '6·64 + 5·8 + 0 = 424 y 7/8 + 2/64 = 0,90625.', P2020P),
    una(f'Convertir {b("107,25", 10)} a binario:', ['*1101011,01', '1010101,100', '11011111,110', '1010110,011', '101011,111'],
        '107 = 64 + 32 + 8 + 2 + 1 = 1101011, y 0,25·2 = 0,5 → 0; 0,5·2 = 1 → 1: queda ,01.', P2020P),
    una(f'Convertir {b("145,35", 10)} a binario (hasta 4 decimales):', ['*10010001,0101', '1010001,0101', '100100101,011101'],
        '145 = 128 + 16 + 1 = 10010001. La fracción, multiplicando por 2: 0,7 → 0; 1,4 → 1; 0,8 → 0; 1,6 → 1.', P1K4),
    una(f'Convertir {b("111010101010,0101", 2)} a hexadecimal:', ['E9A,5', '*EAA,5', 'FAA,5'],
        'De a 4 bits desde la coma: 1110 1010 1010 , 0101 = E A A , 5.', P1K4),
    una(f'Convertir {b("D0AC,0F", 16)} a octal:', ['*150254,036', '152540,36', '170254,306'],
        'A binario (1101 0000 1010 1100 , 0000 1111) y de a 3 desde la coma: 1 101 000 010 101 100 , 000 011 110 = 150254,036.', P1K4),
    una(f'Convertir {b("F0E,B3", 16)} a octal:', ['7416,263', '*7416,546', '7426,546', '17016,546'],
        '1111 0000 1110 , 1011 0011 → de a 3: 111 100 001 110 , 101 100 110 = 7416,546. La parte fraccionaria se agrupa hacia la derecha y se completa con ceros.', P2020P),
    una(f'Convertir {b("157,28", 10)} a binario (hasta 4 decimales):', ['*10011101,0100', '10011101,0010', '10111001,0100', '10011100,0100'],
        '157 = 128 + 16 + 8 + 4 + 1. La fracción: 0,56 → 0; 1,12 → 1; 0,24 → 0; 0,48 → 0.', P2020P),
    una(f'Convertir {b("8DE1,6C", 16)} a binario:', ['*1000110111100001,01101100', '1000110111100001,01100011', '1000110111010001,01101100', '1010110111100001,01101100'],
        'Cada dígito hexadecimal son 4 bits: 8 = 1000, D = 1101, E = 1110, 1 = 0001, 6 = 0110, C = 1100.', P2020P),
    una(f'Resta binaria {b("1000000", 2)} − {b("101011", 2)}:', ['10010', '1001', '1101', '100101', '*10101'],
        '64 − 43 = 21 = 10101.', P2020P),
    una(f'Suma hexadecimal {b("CFB07", 16)} + {b("DF9C", 16)}:', ['*DDAA3', 'D0AA3', 'DDBA3', 'DADA3', 'DDAB0'],
        'De derecha a izquierda: 7 + C = 19 = 13₁₆ (3, me llevo 1); 0 + 9 + 1 = A; B + F = 26 = 1A₁₆ (A, me llevo 1); F + D + 1 = 29 = 1D₁₆ (D, me llevo 1); C + 1 = D.', P2020P),
    una(f'Suma octal {b("7564", 8)} + {b("4767", 8)}:', ['24453', '*14553', '15463'],
        '4 + 7 = 11 = 13₈ (3, me llevo 1); 6 + 6 + 1 = 13 = 15₈ (5, me llevo 1); 5 + 7 + 1 = 13 = 15₈; 7 + 4 + 1 = 12 = 14₈.', P1K4),
    una(f'Resta hexadecimal {b("C0001", 16)} − {b("BE8A", 16)}:', ['C4177', 'B5177', '*B4177'],
        'En decimal: 786433 − 48778 = 737655 = B4177₁₆. Se puede comprobar sumando: B4177 + BE8A = C0001.', P1K4),
    una(f'Suma octal {b("3765", 8)} + {b("746", 8)}:', ['4723', '*4733', '4633', '3733'],
        '5 + 6 = 11 = 13₈; 6 + 4 + 1 = 11 = 13₈; 7 + 7 + 1 = 15 = 17₈; 3 + 1 = 4.', P2020P),
    una(f'Resta octal {b("5702", 8)} − {b("345", 8)}:', ['5345', '*5335', '5235', '5435'],
        'En decimal: 3010 − 229 = 2781 = 5335₈. Comprobación: 5335 + 345 = 5702 en octal.', P2020P),
    una(f'En una máquina de 12 bits, {b("E67", 16)} + {b("DBA", 16)} =', ['1B21', '*1C21', '1D21', '1C31'],
        '3687 + 3514 = 7201 = 1C21₁₆. Ojo: no entra en 12 bits; en el registro queda C21 y el acarreo (1) va a la bandera de carry.', P1K11),
    una(f'{b("5663", 8)} + {b("4756", 8)} =', ['12631', '*12641', '12541', '11641'],
        '3 + 6 = 9 = 11₈; 6 + 5 + 1 = 12 = 14₈; 6 + 7 + 1 = 14 = 16₈; 5 + 4 + 1 = 10 = 12₈.', P1K11),
]))

P1.append(('Enteros con signo y complementos', 'Complemento a la base y a la base − 1, rango, operaciones y desbordamiento', [
    una('En la expresión C<sub>2</sub>(x) = 2<sup>n</sup> − x, que define el complemento a dos de un número binario x, ¿qué representa n?', [
        'La base del sistema de numeración', 'La cantidad de dígitos del número', '*La cantidad de dígitos del número incluido el bit de signo'],
        'n es el módulo: todos los bits con los que se trabaja, contando el de signo.', AU1),
    una('En la expresión C<sub>1</sub>(x) = (2<sup>n</sup> − 1) − x, que define el complemento a uno, ¿qué representa n?', [
        '*La cantidad de dígitos del número incluido el bit de signo', 'La cantidad de dígitos del número', 'La base del sistema de numeración'],
        'Igual que en el complemento a dos: n son todos los bits, con el de signo.', AU1),
    vf('El overflow o desbordamiento se produce únicamente cuando se quieren sumar o restar dos números enteros con el mismo signo.', True,
       'Así lo da el campus. La resta se hace sumando el complemento, así que todo termina siendo una suma: solo puede desbordar si los dos sumandos tienen el mismo signo. Con signos distintos, el resultado siempre entra en el rango.', AU1),
    vf('En el sistema de representación de los números enteros denominado complemento a la base, los números positivos se representan de la misma manera que en signo y magnitud.', True,
       'Los positivos van con 0 adelante y la magnitud en binario; solo los negativos se complementan.', AU1),
    vf('El complemento a dos se usa porque permite representar los números negativos de forma tal que se pueden sumar o restar con los mismos circuitos lógicos.', True,
       'A − B = A + C₂(B): con un solo sumador se hacen sumas y restas.', AU1),
    varias('Algunas formas de obtener el complemento a la base de un número en binario son (seleccione las correctas):', [
        '*Teniendo en cuenta el módulo, cambiar los unos por ceros y los ceros por unos y sumarle 1',
        '*Teniendo en cuenta el módulo, ubicar el último 1 de la derecha y, de ahí hacia la izquierda, cambiar los unos por ceros y los ceros por unos',
        '*Elevar la base al módulo y restarle el número a complementar',
        'Teniendo en cuenta el módulo, cambiar los unos por ceros y los ceros por unos',
        'Teniendo en cuenta el módulo, cambiar los unos por ceros y los ceros por unos y restarle 1'],
        'C₂(x) = 2ⁿ − x. Atajos: invertir y sumar 1, o copiar desde la derecha hasta el primer 1 inclusive e invertir el resto. Invertir solo da el complemento a uno.', P2020T),
    varias('Algunas formas de obtener el complemento a la base menos uno de un número en binario son:', [
        '*Restarle el número a 2ⁿ − 1 (n bits, todos en 1)', '*Cambiar los unos por ceros y los ceros por unos, teniendo en cuenta el módulo',
        '*Restarle 1 al complemento a la base', 'Invertir los bits y sumarle 1', 'Elevar la base al módulo y restarle el número'],
        'C₁(x) = (2ⁿ − 1) − x, que es invertir cada bit; y como C₂ = C₁ + 1, también es C₂ − 1. Invertir y sumar 1, o 2ⁿ − x, da el complemento a dos.', PRAC),
    una(f'Operar en complemento a la base − 1 con 8 bits (signo incluido): −{b("1110100", 2)} + {b("101011", 2)}. El resultado es:', [
        '10011011', '00110011', '*10110110', '10001011', '01001001'],
        '1º operando: C₁(01110100) = 10001011; 2º: 00101011. Suma: 10110110, sin acarreo final, así que no hay que sumarlo. Empieza con 1: es negativo y su magnitud es C₁ = 01001001 = 73 (−116 + 43 = −73).', P1K6),
    una(f'Dados A = {b("101101", 2)} y B = {b("11001", 2)}, operar −A − B en complemento a la base con n = 8 bits:', [
        '01110100', '1101100', '*10111010', '0101100', '10111011'],
        '−45 − 25 = −70, y en complemento a dos de 8 bits −70 es 256 − 70 = 186 = 10111010.', P2020P),
    una(f'Dados A = {b("11101", 2)} y B = {b("1011", 2)}, operar +A − B en complemento a la base con n = 6 bits:', ['110010', '*010010', '010011', '101110'],
        'A = 011101; −B = C₂(001011) = 110101. Suma: 1 010010; el acarreo final se descarta. Resultado +18 (29 − 11).', P2020P),
    una(f'Con A = {b("11101", 2)} y B = {b("100001", 2)}, operar −A + B en complemento a la base − 1 binario con n = 7 bits:', ['0000101', '*0000100', '1000100'],
        '−A = C₁(0011101) = 1100010; + B (0100001) = 1 0000011. En complemento a uno, el acarreo final se suma al resultado: 0000100 = +4 (33 − 29).', P1K4),
    una(f'En una máquina de 12 bits: A = {b("11101011", 2)}, B = {b("1250", 8)}. ¿Cuánto da A − B sumando el complemento a dos de B?', [
        '000110111101', '*111001000011', '111001000100', '101001000011'],
        'A = 000011101011 (235) y B = 001010101000 (680). C₂(B) = 110101011000; A + C₂(B) = 111001000011. Empieza con 1: es negativo (235 − 680 = −445).', P1K11),
    una('Del resultado anterior (111001000011, negativo), la magnitud en binario, octal y hexadecimal es:', [
        '*110111101₂ = 675₈ = 1BD₁₆', '110111101₂ = 675₈ = 1DB₁₆', '111001000011₂ = 7103₈ = E43₁₆', '110111110₂ = 676₈ = 1BE₁₆'],
        'La magnitud es el complemento a dos del resultado: 000110111101 = 445. De a 3 bits: 110 111 101 = 675; de a 4: 1 1011 1101 = 1BD.', P1K11),
    una('Luego de esa resta (A − B = 111001000011 en 12 bits), las banderas de acarreo (AC), desbordamiento (OV) y signo (S) quedan:', [
        '*AC = 0, OV = 0, S = 1', 'AC = 1, OV = 0, S = 1', 'AC = 0, OV = 1, S = 1', 'AC = 0, OV = 0, S = 0'],
        'La suma A + C₂(B) no produce acarreo final; no hay desbordamiento porque A y −B tienen signos distintos; y el resultado empieza con 1, así que S = 1.', P1K11),
    varias('Con n bits (signo incluido), ¿cuáles rangos son correctos?', [
        '*Complemento a dos: de −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1', '*Complemento a uno: de −(2ⁿ⁻¹ − 1) a 2ⁿ⁻¹ − 1', '*Signo y magnitud: de −(2ⁿ⁻¹ − 1) a 2ⁿ⁻¹ − 1',
        'Complemento a dos: de −(2ⁿ⁻¹ − 1) a 2ⁿ⁻¹', 'Sin signo: de 0 a 2ⁿ'],
        'En complemento a dos hay un solo cero y sobra un negativo (con 8 bits, de −128 a 127). En complemento a uno y en signo y magnitud hay dos ceros (+0 y −0). Sin signo, el máximo es 2ⁿ − 1.', PRAC),
    una('En coma fija con n = 5 bits en complemento a dos, el rango de enteros que se puede representar es:', ['*De −16 a +15', 'De −15 a +15', 'De −32 a +31', 'De 0 a 31'],
        '−2⁴ ≤ Z ≤ 2⁴ − 1. Es el ejemplo del TP de coma fija.', PRAC),
]))

P1.append(('Códigos', 'BCD natural, XS-3, Aiken y Gray, ASCII y EBCDIC, paridad y Hamming', [
    varias('¿Cuáles de los siguientes códigos son de longitud fija?', ['*Exceso de tres', '*ASCII', '*BCD natural', '*BCD Aiken', '*Gray'],
           'Todos: cada símbolo usa siempre la misma cantidad de bits (4 los BCD y el Gray de 4 bits, 7 el ASCII).', AU1),
    una('El código XS-3 (exceso de tres) es un código:', ['BCD, de longitud fija y ponderado', '*BCD, de longitud fija y no ponderado',
                                                          'De longitud fija, continuo y no ponderado', 'BCD, de longitud variable y ponderado'],
        'Cada dígito decimal se codifica como su valor + 3 en 4 bits. Las posiciones no tienen un peso fijo: no es ponderado.', AU1),
    una('El código Aiken es un código:', ['*BCD, de longitud fija y ponderado', 'BCD, de longitud fija y no ponderado',
                                         'De longitud fija, continuo y no ponderado', 'BCD, de longitud variable y ponderado'],
        'Es un BCD de pesos 2-4-2-1: cada posición tiene un peso.', AU1),
    una('El código de Gray es un código:', ['BCD, de longitud fija y ponderado', 'BCD, de longitud fija y no ponderado',
                                           '*De longitud fija, continuo y no ponderado', 'BCD, de longitud variable y ponderado'],
        'Entre dos valores consecutivos cambia un solo bit (por eso es continuo). Las posiciones no tienen peso.', AU1),
    varias('Indique cuáles de las siguientes opciones son correctas:', [
        '*El código ASCII es un código alfanumérico de longitud fija con palabras de 7 bits que permite codificar letras, números y caracteres no imprimibles que se usan para controlar dispositivos, como las impresoras',
        '*El código ASCII es un código alfanumérico de longitud fija con palabras de 7 bits que permite codificar los caracteres del teclado de una computadora personal',
        '*El código EBCDIC es un código alfanumérico de longitud fija con palabras de 8 bits que permite codificar el mismo tipo de información que el código ASCII',
        '*El código ASCII y el EBCDIC son códigos alfanuméricos de longitud fija con palabras de 7 y 8 bits respectivamente',
        'El código EBCDIC es un código alfanumérico de longitud fija con palabras de 8 bits que permite representar el doble de información que el código ASCII de 7 bits'],
        'ASCII usa 7 bits (128 códigos: letras, dígitos, signos y caracteres de control); EBCDIC, de IBM, usa 8. Los dos codifican el mismo tipo de información.', AU1),
    una('Si se transmite un código ASCII de 7 bits y se quiere corregir un error que se produzca en la transmisión, ¿cuál debe ser la longitud de la palabra código?', [
        '8 bits', '9 bits', '10 bits', '*11 bits', '12 bits'],
        'Con Hamming hacen falta p bits de control tales que 2ᵖ ≥ m + p + 1. Con m = 7: p = 4 (16 ≥ 12). Total 7 + 4 = 11.', AU1),
    una('Si se transmite el código ASCII del número 8 (38₁₆) con paridad impar, ¿cuánto vale el bit de paridad?', ['*0', '1'],
        '38₁₆ en 7 bits es 011 1000: tiene tres unos, ya es impar, así que el bit de paridad es 0.', AU1),
    una('La distancia entre dos combinaciones de un código se define como:', [
        'Ninguna', 'La variación de la cantidad de ceros entre ellas', 'La variación de la cantidad de unos entre ellas',
        '*La cantidad de bits que cambian entre una y otra', 'La cantidad de ceros de una combinación menos la cantidad de unos de la otra'],
        'Es la distancia de Hamming: en cuántas posiciones difieren. Para detectar un error hace falta distancia mínima 2; para corregirlo, 3.', P1K6),
    una(f'Codificación en BCD exceso de tres (XS-3) de {b("7038,62", 10)}:', [
        '1101 0000 0011 0001 , 1100 0010', '0111 0000 0011 1000 , 0110 0010', '*1010 0011 0110 1011 , 1001 0101',
        '1000 1111 1100 0111 , 1001 1101', '1011 0011 1111 1000 , 0110 0010'],
        'Cada dígito + 3 en 4 bits: 7 → 1010, 0 → 0011, 3 → 0110, 8 → 1011, 6 → 1001, 2 → 0101.', P2020P),
    una(f'Codificación en BCD Aiken de {b("7038,62", 10)}:', [
        '0111 0000 0011 1000 , 0110 0010', '*1101 0000 0011 1110 , 1100 0010', '1010 0011 0110 1011 , 1001 0101', '1101 0000 0011 1000 , 1100 0010'],
        'Aiken (2-4-2-1): del 0 al 4 igual que en BCD natural; del 5 al 9 es el complemento a 1 del dígito que suma 9: 5 = 1011, 6 = 1100, 7 = 1101, 8 = 1110, 9 = 1111.', P2020P),
    una('El número en BCD XS-3 1010 0110 1011 , 1100 1000 0101 en decimal es:', ['759,251', '*738,952', '348,321', '738,925'],
        'Restando 3 a cada grupo: 1010 → 7, 0110 → 3, 1011 → 8, 1100 → 9, 1000 → 5, 0101 → 2.', P1K6),
    una(f'{b("8024,75", 10)} en BCD natural es:', ['*1000000000100100,01110101', '1000000001001000,0110101', '1001000000100101,0111101'],
        'Cada dígito en 4 bits: 8 = 1000, 0 = 0000, 2 = 0010, 4 = 0100, 7 = 0111, 5 = 0101.', P1K4),
    una(f'{b("8024,75", 10)} en BCD Aiken es:', ['*1110000000100100,11011011', '1110001110100100,11011011', '1010000000100100,110110100'],
        '8 = 1110, 0 = 0000, 2 = 0010, 4 = 0100, 7 = 1101, 5 = 1011.', P1K4),
    una(f'{b("8024,75", 10)} en BCD XS-3 es:', ['1011001001010111,101010', '*1011001101010111,10101000', '1011001101010011,10111000'],
        '8 → 1011, 0 → 0011, 2 → 0101, 4 → 0111, 7 → 1010, 5 → 1000.', P1K4),
    varias('El grupo de 8 símbolos X = 11000101 puede ser un numeral binario o una codificación de 4 bits (BCD natural, XS-3, Aiken o Gray). Seleccione las correctas:', [
        '*X es una codificación Gray y representa el símbolo 8 y el símbolo 6', '*X no es una codificación BCD natural',
        '*X es una codificación XS-3 y representa el símbolo 9 y el símbolo 2', 'X es una codificación Gray y representa el símbolo 8 y el símbolo 5',
        '*X como numeral binario representa la cantidad 197', 'X no es un numeral binario', '*X no es una codificación Aiken',
        'X es una codificación Aiken y representa el símbolo 6 y el símbolo 5'],
        '1100 no es BCD natural (12 > 9). En XS-3: 1100 → 9 y 0101 → 2. En Gray: 1100 → 1000 = 8 y 0101 → 0110 = 6. En Aiken 0101 no se usa, así que no es Aiken. Como binario: 128 + 64 + 4 + 1 = 197.', P2020T),
]))

P1.append(('Coma flotante e IEEE 754', 'Normalización, el formato de simple precisión y cómo representar un número', [
    una('¿Cuál de las siguientes opciones corresponde al formato de coma flotante de precisión simple establecido por la IEEE en 1985, conocido como IEEE 754?', [
        'Palabra de 32 bits, mantisa en complemento a dos de 23 bits más 1 bit implícito (precisión de 24 bits). Exponente de 8 bits en exceso de 64',
        '*Palabra de 32 bits, mantisa en signo y magnitud de 24 bits más 1 bit implícito, lo que da una precisión de 24 bits. Exponente de 8 bits representado en exceso de 127',
        'Palabra de 32 bits, mantisa en signo y magnitud de 23 bits (precisión de 24 bits). Exponente de 8 bits en complemento a dos',
        'Palabra de 64 bits, mantisa en signo y magnitud de 52 bits más 1 bit implícito (precisión de 53 bits). Exponente de 11 bits en exceso de 1024'],
        '32 bits: 1 de signo, 8 de exponente en exceso de 127 y 23 de mantisa. La mantisa va en signo y magnitud (el bit de signo + 23 bits) y con el 1 implícito se llega a 24 bits de precisión. La de 64 bits es la doble precisión, con exceso de 1023.',
        AU1, mal='La clave del campus es esta opción, que cuenta el signo dentro de los «24 bits» de la mantisa. Hay otra muy parecida («23 bits con 1 bit implícito… exceso de 127 bits») que el campus da por mal.'),
    varias('¿Cuáles de las siguientes afirmaciones son verdaderas respecto de la representación normalizada en coma flotante?', [
        'Una vez normalizado, el primer bit después de la coma siempre es uno', '*Permite lograr una representación con la mayor exactitud o precisión',
        '*Permite conservar la mayor cantidad de dígitos significativos'],
        'Normalizar es correr la coma para no gastar bits en ceros a la izquierda: se guardan más dígitos significativos. En IEEE 754 el 1 queda antes de la coma (1,xxx) y no se guarda.', AU1),
    varias('Dado un numeral X no binario, el orden de los pasos para representarlo en IEEE 754 es (seleccione las correctas):', [
        '*Segundo hay que convertir X al sistema numérico binario', 'Segundo hay que normalizar X', '*Primero se determina el primer bit con el signo del numeral X',
        'Tercero hay que convertir X normalizado a binario', '*Cuarto hay que calcular el exponente', '*Tercero hay que normalizar X cuando ya está convertido a binario',
        'Primero hay que normalizar X'],
        'Signo → pasar a binario → normalizar (1,xxx · 2ᵉ) → exponente en exceso (e + 127) → mantisa (los bits después de la coma).', P2020T),
    varias('Para representar en IEEE 754 una cantidad expresada en decimal (seleccione las correctas):', [
        '*La cantidad debe estar convertida al sistema numérico binario', 'La cantidad debe estar normalizada y convertida al sistema hexadecimal',
        'El exponente se puede calcular si la cantidad está convertida a binario y sin normalizar', 'La mantisa se puede calcular cuando la cantidad está en binario y sin normalizar',
        '*El exponente se puede calcular cuando la cantidad está convertida a binario y normalizada', '*La mantisa se puede calcular cuando la cantidad está convertida a binario y normalizada',
        '*Si la cantidad convertida a binario no está normalizada, hay que normalizarla', 'La cantidad debe estar normalizada en binario, octal o hexadecimal'],
        'El exponente y la mantisa salen del número binario normalizado: el exponente es cuánto se corrió la coma y la mantisa, los bits que quedan después del 1.', P2020T),
    una('En IEEE 754 de simple precisión, ¿cuál es el rango del exponente (números normalizados)?', ['*[−126, 127]', '[−127, 128]', '[0, 255]', '[−128, 127]'],
        'El campo de 8 bits va de 0 a 255, pero 0 y 255 están reservados (cero y desnormalizados; infinito y NaN). Del 1 al 254, menos 127: de −126 a 127.', P1K6),
    una('En simple precisión, ¿cómo se obtiene el exponente real a partir de los 8 bits del campo exponente?', [
        '*Restándole 127 (el exceso)', 'Sumándole 127', 'Leyéndolo en complemento a dos', 'Restándole 128'],
        'El exponente se guarda en exceso de 127: guardado = real + 127. Para volver, se resta 127.', P1K6),
    una(f'Representar {b("2A45C7", 16)} en IEEE 754 de simple precisión (signo · exponente · mantisa):', [
        '*0 10010100 01010010001011100011100', '0 10010100 10101001000101110001110', '1 10010101 01010010001011100011100', '0 10010110 01010010001011100011100'],
        '2A45C7 = 10 1010 0100 0101 1100 0111 = 1,010100100010111000111 · 2²¹. Exponente 21 + 127 = 148 = 10010100; la mantisa son los bits después de la coma, completados con ceros hasta 23.', P1K6),
    una(f'Representar {b("2F501", 16)} en IEEE 754 de simple precisión:', [
        '0 10010001 01111010100000001000000', '*0 10010000 01111010100000001000000', '0 10001111 01111010100000001000000', '0 10010000 10111101010000000100000'],
        '2F501 = 10 1111 0101 0000 0001 = 1,01111010100000001 · 2¹⁷. Exponente 17 + 127 = 144 = 10010000. En hexadecimal queda 483D4040.', P1K4),
    una(f'Representar −{b("10110111111001101011,0111", 2)} en IEEE 754 de simple precisión:', [
        '0 10010010 01101111110011010110111', '*1 10010010 01101111110011010110111', '1 10010011 01101111110011010110111', '1 10010010 10110111111001101011011'],
        'Negativo: signo 1. Normalizado: 1,01101111110011010110111 · 2¹⁹ (la coma se corre 19 lugares). Exponente 19 + 127 = 146 = 10010010. Los 23 bits de mantisa justo alcanzan. En hexadecimal: C937E6B7.', P1K11),
    una('Sea C4603000 la representación de una cantidad en IEEE 754 de simple precisión. ¿Qué cantidad es?', ['*−896,75', '896,75', '−448,375', '−1793,5'],
        'C4603000 = 1 10001000 11000000011000000000000. Signo negativo; exponente 136 − 127 = 9; 1,11000000011 · 2⁹ = 1110000000,11 = 896,75.', P2020T),
]))

P1.append(('Álgebra de Boole y Karnaugh', 'Postulados y teoremas, formas canónicas, mapas de Karnaugh y NAND / NOR', [
    varias('¿Cuáles de las siguientes afirmaciones son verdaderas respecto de los mapas de Karnaugh?', [
        '*Son un medio para minimizar una función lógica expresada en forma canónica mediante una gráfica tabular',
        '*Mediante su aplicación podemos obtener un circuito lógico con la menor cantidad de compuertas y la menor cantidad de entradas por compuerta',
        '*A partir de una suma de productos canónica podemos obtener un circuito equivalente con la menor cantidad de compuertas NOR',
        '*A partir de una suma de productos canónica podemos obtener un circuito equivalente con la menor cantidad de compuertas NAND',
        '*La información del mapa K es la misma que está representada en la tabla de verdad que describe el funcionamiento del circuito'],
        'Todas: el mapa es la tabla de verdad acomodada para agrupar; agrupando unos sale la suma de productos mínima (que se pasa a NAND-NAND) y agrupando ceros, el producto de sumas mínimo (que se pasa a NOR-NOR).', AU2),
    una('La expresión de una función minimizada por Karnaugh:', ['Es única', 'Siempre existen varias expresiones', '*Puede existir más de una', 'Ninguna de las anteriores'],
        'A veces hay dos agrupamientos igual de buenos (o las X se pueden usar de distintas formas) y salen expresiones mínimas distintas pero equivalentes.', P1K6),
    una('Un minitérmino es:', ['*Un producto (AND) en el que aparecen todas las variables de la función, negadas o no', 'Una suma (OR) en la que aparecen todas las variables',
                              'Un producto con la menor cantidad de variables posible', 'El grupo más chico de un mapa de Karnaugh'],
        'Cada minitérmino vale 1 en una sola fila de la tabla de verdad. La suma de los minitérminos donde la función vale 1 es la forma canónica suma de productos. Una suma con todas las variables es un maxitérmino.', P2_20),
    varias('Si en un mapa de Karnaugh de 4 variables la forma simplificada de la sumatoria es f(A, B, C, D) = A + B·C·D, quiere decir que se formaron (seleccione las correctas):', [
        'Un grupo de 4 unos', '*Un grupo de 8 unos', 'Un grupo de 8 unos y otro grupo de 4 unos', 'Un grupo de 8 ceros', '*Un grupo de 2 unos', 'Un grupo de 2 ceros', 'Un grupo de 4 ceros'],
        'En una suma de productos cada término es un grupo de unos. Con 4 variables, un término de 1 variable (A) agrupa 8 celdas y uno de 3 variables (B·C·D) agrupa 2.', P2020T),
    varias('Si en un mapa de Karnaugh de 4 variables la forma simplificada de la productoria es f(A, B, C, D) = A·(B + C + D), se formaron:', [
        '*Un grupo de 8 ceros', '*Un grupo de 2 ceros', 'Un grupo de 8 unos', 'Un grupo de 2 unos', 'Un grupo de 4 ceros'],
        'En un producto de sumas cada factor es un grupo de ceros: A (una variable) agrupa 8 ceros y (B + C + D), tres variables, agrupa 2.', P2_20),
    una('Simplificar por el método algebraico f(a, b, c) = <span style="text-decoration:overline">a̅·b + c̅·(a̅·b + c + a)</span> (la barra niega toda la expresión):', [
        "*f = a·c + a̅·b̅", "f = a̅·b + a·c̅", "f = a·c + b̅", "f = a̅ + c"],
        'Adentro: c̅·(a̅b + c + a) = a̅bc̅ + c̅c + ac̅ = a̅bc̅ + ac̅; y a̅b + a̅bc̅ = a̅b (absorción). Queda la negación de a̅b + ac̅; por De Morgan (a + b̅)(a̅ + c) = ac + a̅b̅ + b̅c, y b̅c sobra (consenso).', P1K11),
    una('Dado este mapa de Karnaugh (filas ab, columnas cd; X = indiferente), la suma de productos mínima es:' + tabla(
        [['00', 'X', '1', '0', '1'], ['01', 'X', '1', '1', 'X'], ['11', '0', 'X', '1', '0'], ['10', '1', '1', '0', 'X']], ['ab \\ cd', '00', '01', '11', '10']), [
        "*f = c̅·d + b·d + b̅·d̅", "f = c̅·d + b·d", "f = b̅·d̅ + b·d", "f = c̅·d + b̅·d̅ + a̅·b"],
        'Tres grupos de 4 usando las X: la columna cd = 01 (c̅d), el cuadrado b = 1, d = 1 (bd) y las cuatro esquinas, b = 0, d = 0 (b̅d̅). Con NAND: f = ((c̅d)′·(bd)′·(b̅d̅)′)′.', P1K11),
    una('Un decodificador de BCD natural a 7 segmentos que solo muestra los números primos (2, 3, 5 y 7). Con las combinaciones 10 a 15 como indiferentes, el segmento de arriba (S1) simplificado es:', [
        "*S1 = B̅·C + B·D", "S1 = A̅·B̅·C + A̅·B·D", "S1 = B̅·C + D", "S1 = C + B·D"],
        'S1 se enciende en 2, 3, 5 y 7. En el mapa: 2, 3, 10 y 11 forman B̅C; 5, 7, 13 y 15 forman BD (10 a 15 son X).', P1K4),
    una('La expresión NAND-NAND de S1 = B̅·C + B·D es:', ["*S1 = ((B̅·C)′ · (B·D)′)′", "S1 = (B̅ + C)′ + (B + D)′", "S1 = ((B̅ + C)′ · (B + D)′)′", "S1 = (B̅·C·B·D)′"],
        'Doble negación y De Morgan: x + y = ((x)′·(y)′)′. Cada producto es una NAND y la suma final, otra NAND.', P1K4),
    una('Según De Morgan, (A + B)′ es igual a:', ["*A′ · B′", "A′ + B′", "A · B", "(A · B)′"],
        'Negar una suma da el producto de las negaciones, y negar un producto, la suma de las negaciones.', PRAC),
    una('Por la ley de absorción, A + A·B es igual a:', ['*A', 'B', 'A·B', 'A + B'],
        'A + AB = A(1 + B) = A·1 = A. Y la otra forma: A·(A + B) = A.', PRAC),
    varias('Algunas formas analíticas de las funciones de salida de un comparador de magnitud de dos entradas X e Y son (seleccione las correctas):', [
        '*f(X, Y) = X̅·Y̅ + X·Y, cuando X es igual a Y', '*f(X, Y) = (X + Y̅)·(X̅ + Y), cuando X es igual a Y', 'f(X, Y) = X̅·Y, cuando X es mayor que Y',
        'f(X, Y) = (X̅ + Y̅)·(X + Y), cuando X es igual a Y', 'f(X, Y) = X̅ + Y, cuando X es menor que Y', 'f(X, Y) = X·Y̅, cuando X es menor que Y',
        '*f(X, Y) = X̅·Y, cuando X es menor que Y', '*f(X, Y) = X·Y̅, cuando X es mayor que Y'],
        'X > Y solo si X = 1 e Y = 0 (XY̅); X < Y si X = 0 e Y = 1 (X̅Y); X = Y es la XNOR: X̅Y̅ + XY, que también se escribe (X + Y̅)(X̅ + Y).', P2020T),
]))

P1.append(('Circuitos combinacionales', 'Codificadores, decodificadores, multiplexores, comparadores, sumadores y paridad', [
    vf('Un multiplexor es un circuito combinacional que tiene n entradas de datos y 2ⁿ entradas de control o selección, y su salida es igual a la entrada seleccionada por la combinación de los bits de selección.', False,
       'Es al revés: 2ⁿ entradas de datos y n de selección (por ejemplo, 4 entradas de datos y 2 de selección).', AU2),
    vf('Un circuito combinacional está compuesto por compuertas lógicas, el valor de sus salidas queda determinado por el de sus entradas y su operación puede describirse con tablas de verdad o con funciones lógicas.', True,
       'Es la definición: sin memoria, la salida depende solo de las entradas de ese momento.', AU2),
    varias('¿Cuáles de las siguientes son propiedades de los circuitos combinacionales?', [
        '*El valor de sus entradas define sin ambigüedades el valor de sus salidas', '*La descripción de su funcionamiento puede hacerse con funciones lógicas',
        '*El valor de las salidas depende únicamente del valor de las entradas', '*Su funcionamiento se describe con tablas de verdad', '*Están implementados con compuertas lógicas'],
        'Todas. Lo que no tienen es memoria: eso es de los secuenciales.', AU2),
    varias('¿Cuáles de las siguientes opciones se pueden usar para describir el funcionamiento de un circuito combinacional?', [
        'Diagramas de estado', '*Tablas de verdad', 'Símbolos lógicos', '*Ecuaciones o funciones lógicas', 'Circuitos lógicos'],
        'Así lo da el campus: el funcionamiento se describe con la tabla de verdad o con la función. Los diagramas de estado son de los secuenciales.', AU2),
    una('¿A qué escala de integración pertenecen los codificadores?', ['LSI: integración grande', 'VLSI: integración muy grande', '*MSI: integración media', 'ULSI: integración ultra grande'],
        'Codificadores, decodificadores, multiplexores, sumadores y comparadores son MSI (decenas a cientos de compuertas en un chip). SSI son las compuertas sueltas.', AU2),
    una('¿Qué combinación muestra el 3 (0011) en un display de 7 segmentos, con el bit más significativo para el segmento «a» y el último para el «g»?', [
        '1110000', '1011011', '*1111001', '1011111'],
        'El 3 enciende a, b, c, d y g (no e ni f): a b c d e f g = 1 1 1 1 0 0 1.', AU2),
    una('Un circuito combinacional con 2ⁿ entradas y n salidas, en el que las salidas dan el número binario de la única entrada activa, se denomina:', [
        'Multiplexor', '*Codificador sin prioridad', 'Codificador con prioridad', 'Decodificador', 'Demultiplexor'],
        'Codifica cuál entrada está activa. Si puede haber varias activas a la vez y gana la de mayor número, es con prioridad.', AU2),
    vf('Un decodificador BCD a 7 segmentos es un circuito combinacional que tiene como entrada un número decimal codificado en cualquiera de los códigos BCD de 4 bits y tiene 7 salidas, una por cada LED.', False,
       'Así lo da el campus: el decodificador está armado para un código BCD en particular (el natural, 8-4-2-1), no para cualquiera; con XS-3 o Aiken mostraría otra cosa.', AU2),
    una('Un demultiplexor es un circuito que tiene:', ['*Una entrada de datos, n entradas de selección y 2ⁿ salidas', '2ⁿ entradas de datos, n de selección y una salida',
                                                      'n entradas y 2ⁿ salidas, sin entrada de datos', '2ⁿ entradas y n salidas'],
        'Manda la única entrada a la salida que eligen los bits de selección. El de 2ⁿ entradas y una salida es el multiplexor.', PRAC),
    una('Un decodificador de n entradas:', ['*Tiene 2ⁿ salidas y activa solo la que corresponde a la combinación de entrada', 'Tiene n salidas y activa la de mayor número',
                                           'Tiene 2ⁿ entradas y n salidas', 'Elige una de 2ⁿ entradas de datos'],
        'Cada salida es un minitérmino de las entradas. Por eso con un decodificador y una OR se arma cualquier función: se suman las salidas de los minitérminos.', PRAC),
    una('En un sumador total (full adder) con entradas A, B y el acarreo anterior Cin:', ['*S = A ⊕ B ⊕ Cin y Cout = A·B + Cin·(A ⊕ B)', 'S = A ⊕ B y Cout = A·B',
                                                                                   'S = A + B + Cin y Cout = A·B·Cin', 'S = (A ⊕ B)·Cin y Cout = A + B'],
        'La suma es 1 cuando hay una cantidad impar de unos; hay acarreo cuando al menos dos de las tres entradas valen 1. El semisumador (sin Cin) es S = A ⊕ B y C = A·B.', P2020P),
    una('Un generador de bit de paridad impar para BCD natural (dígito ABCD) da:', ['*P = (A ⊕ B ⊕ C ⊕ D)′', 'P = A ⊕ B ⊕ C ⊕ D', 'P = A·B·C·D', 'P = A + B + C + D'],
        'La XOR de los 4 bits vale 1 cuando hay una cantidad impar de unos; para que el total (con P) quede impar, P tiene que ser su negación.', P2020P),
    una('Dadas f = Σ(1, 3, 5, 7), g = Σ(0, 2, 4, 6) y h = Σ(0, 1, 2, 3, 4) de 3 variables, ¿cómo se implementan f y h con un decodificador y g con un multiplexor?', [
        '*Decodificador de 3 a 8: f es la OR de las salidas 1, 3, 5 y 7, y h la OR de las salidas 0 a 4. Multiplexor de 8 a 1: entradas 0, 2, 4 y 6 en 1 y las demás en 0',
        'Decodificador de 3 a 8: f es la AND de las salidas 1, 3, 5 y 7. Multiplexor de 8 a 1: entradas 1, 3, 5 y 7 en 1',
        'Decodificador de 2 a 4 para f y h. Multiplexor de 4 a 1 con todas las entradas en 1',
        'Decodificador de 3 a 8: f es la NOR de las salidas 0, 2, 4 y 6. Multiplexor con las variables como entradas de datos'],
        'Cada salida del decodificador es un minitérmino, así que la función es la OR de sus minitérminos. En el multiplexor, las variables van a la selección y en cada entrada de datos se pone el valor de la función para esa combinación.', P1K11),
]))


# ───────────────────────── 2º parcial ─────────────────────────
P2 = []

def linea(fila_t, filas):
    return tabla(filas, ['Clock'] + fila_t)


T = [f't{i}' for i in range(9)]

P2.append(('Circuitos secuenciales', 'Latches y flip-flops (RS, JK, D y T), registros y contadores', [
    una('Los sistemas secuenciales son:', [
        'Aquellos sistemas digitales cuyas salidas solo dependen de sus entradas en un momento dado',
        '*Aquellos sistemas digitales cuyas salidas no solo dependen de sus entradas en un momento dado, sino también de cómo han evolucionado estas anteriormente',
        'Aquellos sistemas digitales cuyas entradas no solo dependen de sus entradas en un momento dado, sino también de cómo han evolucionado anteriormente'],
        'Tienen memoria: la salida depende de las entradas y del estado, que guarda lo que pasó antes.', P2_23),
    escribir('Se denominan así los circuitos secuenciales que cambian de estado cuando cambian sus entradas, sin esperar a un reloj:', ['asíncronos', 'asincronos', 'asincrónicos', 'asíncrono'],
             'Asíncronos. Los que cambian cuando los habilita la señal de reloj son los síncronos.', CSEC),
    una('Los circuitos secuenciales se caracterizan por tres tipos de variables. Son las variables de:', ['*Entrada, salida y estado', 'Entrada, salida y reloj', 'Datos, control y estado', 'Entrada, proceso y salida'],
        'Las de estado son las que guarda la memoria (los biestables) y, con las entradas, deciden la salida y el próximo estado.', CSEC),
    varias('Indique cuáles de las siguientes son características de los circuitos secuenciales:', [
        'Para describir su funcionamiento alcanza con conocer las variables de entrada, porque las salidas dependen solo de ellas', '*Son circuitos con memoria',
        '*Tienen biestables que almacenan el estado del circuito', '*Se implementan con compuertas lógicas y biestables',
        '*Su funcionamiento puede describirse con dos funciones: una de salida y otra que da el próximo estado en función del estado actual y la entrada actual'],
        'La primera describe a un combinacional. Los secuenciales agregan memoria: biestables que guardan el estado.', CSEC),
    una('La célula de memoria es:', ['*El circuito más pequeño capaz de almacenar la información de un bit; el dispositivo más simple es el flip-flop D',
                                     'El circuito más pequeño capaz de almacenar un byte; el más simple es el flip-flop D',
                                     'El circuito más pequeño capaz de almacenar varios bits; el más simple es el flip-flop D'],
        'Un biestable guarda un bit. Un registro de n bits son n biestables.', P2_23),
    vf('La principal diferencia entre un latch (cerrojo) tipo D y un flip-flop tipo D es que el primero es asíncrono y el segundo es síncrono.', True,
       'El latch copia D mientras está habilitado; el flip-flop solo en el flanco del reloj.', CSEC),
    varias('Indique cuáles de las siguientes son propiedades de los latches D:', [
        'Cuando la entrada vale 0, el latch no cambia de estado', '*Cuando la entrada vale 0, el próximo estado será 0', '*Cuando la entrada vale 1, el próximo estado será 1',
        'Cuando la entrada vale 1, el latch cambia de estado', '*La ecuación que describe su funcionamiento es Q(t+1) = D(t)'],
        'El D copia la entrada: el próximo estado es D, valga lo que valga Q. Mantener y cambiar de estado son cosas del JK y del T.', CSEC),
    varias('Indique cuáles de las siguientes son propiedades de los flip-flops J-K:', [
        '*Cuando J vale 0 y K vale 1, el próximo estado vale 0 si el reloj lo habilita', 'Las entradas J y K no pueden valer 1 al mismo tiempo',
        '*Cuando las dos entradas valen 0, el flip-flop no cambia de estado', '*Si el reloj lo habilita, con J = 0 y K = 1 el próximo estado es 0',
        '*Cuando J vale 1 y K vale 0, el próximo estado vale 1 si el reloj lo habilita', '*Cuando J y K valen 1, el próximo estado es el complemento del actual si el reloj lo habilita'],
        'JK: 00 mantiene, 01 pone en 0, 10 pone en 1 y 11 invierte. La prohibición de las dos entradas en 1 es del RS; el JK la resuelve invirtiendo.', CSEC),
    una('En un flip-flop JK, con J = 1 y K = 1, cuando llega el flanco del reloj la salida:', ['*Se complementa (toggle)', 'Queda igual', 'Pasa a 1', 'Es indeterminada'],
        'Por eso un JK con J = K = 1 se comporta como un T, la base de los contadores.', P2_20),
    una('Un flip-flop D se activa en los flancos del reloj. Con estas entradas y Q = 1 en t0, ¿cuánto vale Q de t1 a t8?' + linea(T, [['D', 0, 1, 1, 0, 0, 1, 1, 1, 0]]), [
        '*11001110', '01100111', '10011000', '11001111'],
        'En cada flanco Q toma el valor de D: de t1 a t8 copia 1 1 0 0 1 1 1 0.', CSEC),
    una('Un flip-flop JK con entradas asíncronas PR (preset) y CLR (clear), activas en 1. Con Q = 0 en t0, ¿cuánto vale Q de t1 a t8?' + linea(T, [
        ['PR', 0, 1, 0, 0, 0, 0, 0, 1, 0], ['CLR', 0, 0, 1, 0, 0, 0, 0, 0, 0], ['J', 0, 1, 1, 1, 0, 1, 0, 0, 1], ['K', 0, 1, 0, 0, 0, 1, 1, 1, 1]]), [
        '*10110010', '10110100', '11010010', '00110010'],
        't1: PR → 1. t2: CLR → 0. t3: J = 1, K = 0 → 1. t4: 00 → mantiene 1. t5: 11 → invierte, 0. t6: 01 → 0. t7: PR → 1. t8: 11 → invierte, 0. PR y CLR mandan sobre J y K.', CSEC),
    una('Un flip-flop T activado por flanco ascendente. Con Q = 0 en t0, ¿cuánto vale Q de t1 a t8?' + linea(T, [['T', 0, 1, 1, 0, 0, 1, 1, 1, 0]]), [
        '*10001011', '01100111', '10001010', '11001011'],
        'Con T = 1 invierte y con T = 0 mantiene: 1, 0, 0, 0, 1, 0, 1, 1.', CSEC),
    vf('En un computador, la capacidad de un registro (la cantidad de bits que se accede en una sola operación) está relacionada con la longitud de palabra.', True,
       'Los registros de propósito general tienen el ancho de la palabra: 16, 32 o 64 bits.', CSEC),
    vf('Un registro es un conjunto de flip-flops que pueden ser accedidos simultáneamente.', True, 'Se leen o escriben todos juntos, como una palabra.', CSEC),
    vf('Un registro compuesto por n flip-flops es leído o escrito en instantes establecidos por un reloj.', True, 'Es un circuito secuencial síncrono.', CSEC),
    vf('Un registro de desplazamiento está formado por flip-flops en configuración T y con cada pulso de reloj la información se desplaza de la entrada a la salida.', False,
       'Se arma con flip-flops D: cada uno copia la salida del anterior en cada pulso. Con T se arman contadores.', CSEC),
    vf('En algunos registros de desplazamiento la información de entrada es de varios bits, se carga en todos los flip-flops al mismo tiempo y después se corre de a un bit por cada ciclo de reloj.', True,
       'Es la carga en paralelo con salida en serie: así se pasa de paralelo a serie.', CSEC),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto de los registros de almacenamiento:', [
        '*La capacidad de un registro se mide por su cantidad de flip-flops', '*Un registro de 32 bits tiene 32 flip-flops',
        '*La capacidad de un registro está relacionada con la longitud de palabra del computador', '*Un registro de n bits tiene n flip-flops', 'Un registro de 5 bits tiene 5 estados posibles'],
        'Un flip-flop por bit. Los estados posibles de n bits son 2ⁿ: con 5 bits, 32.', CSEC),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto de los registros de desplazamiento:', [
        '*Un registro de desplazamiento de n bits puede producir un retardo de n unidades de tiempo entre la entrada y la salida',
        '*Puede leer la información de entrada a cada flip-flop al mismo tiempo y después trasladarla hacia la izquierda',
        '*Su capacidad se mide por su cantidad de flip-flops D', 'Su unidad básica de construcción es el flip-flop T',
        '*La información puede entrar de a un bit por vez y con cada ciclo de reloj correrse al flip-flop conectado a la salida',
        '*Puede leer la información de entrada a cada flip-flop al mismo tiempo y después trasladarla hacia la derecha'],
        'Se arma con flip-flops D; la carga puede ser en serie o en paralelo y el corrimiento, a la izquierda o a la derecha. Un bit tarda n pulsos en atravesar n flip-flops.', CSEC),
    vf('Un reloj con un período de 1 ns (nanosegundo) tiene una frecuencia de 1 MHz.', False,
       'f = 1 / T = 1 / 10⁻⁹ s = 10⁹ Hz = 1 GHz. Un período de 1 µs es el que da 1 MHz.', CSEC,
       mal='En el cuestionario del campus figura como verdadera, pero la cuenta da 1 GHz.'),
    una('¿Cuántos flip-flops hacen falta, como mínimo, para un contador módulo 10?', ['3', '*4', '5', '10'],
        'Con n flip-flops hay 2ⁿ estados: 2³ = 8 no alcanza y 2⁴ = 16 sí. Con el resto de los estados sin usar, es un contador de módulo incompleto.', PRAC),
    una('Un contador binario de n bits cuenta, como máximo, hasta:', ['*2ⁿ − 1', '2ⁿ', 'n', '2n − 1'],
        'De 0 a 2ⁿ − 1: 2ⁿ estados.', PRAC),
    una('En un contador asíncrono (de rizado):', ['*Solo el primer flip-flop recibe el reloj; cada uno de los otros se dispara con la salida del anterior',
                                                'Todos los flip-flops reciben el mismo reloj y cambian a la vez', 'No hay reloj: cambia cuando cambian las entradas de datos',
                                                'Los flip-flops son D conectados en cadena'],
        'Por eso los cambios se propagan con retardo, como una onda. En el síncrono todos comparten el reloj y cambian juntos.', PRAC),
]))

P2.append(('Memorias', 'Clasificación, RAM y ROM, tiempos, jerarquía y caché', [
    una('El tiempo que transcurre desde la solicitud del dato hasta que la memoria lo hace disponible en el bus se denomina tiempo de…', ['*Acceso', 'Ciclo', 'Búsqueda', 'Latencia'],
        'Tiempo de acceso. El de ciclo es el que hay que esperar entre dos accesos consecutivos (es mayor o igual que el de acceso).', CU3),
    escribir('El tiempo que transcurre entre dos accesos consecutivos para una operación de lectura o escritura se denomina tiempo de…', ['ciclo', 'tiempo de ciclo'],
             'Tiempo de ciclo: el acceso más lo que la memoria necesita para quedar lista otra vez.', CU3),
    escribir('Una memoria se dice que es ______ cuando al cortarse el suministro de energía eléctrica los datos se pierden.', ['volátil', 'volatil'],
             'Volátil, como la RAM. Si los conserva, es no volátil (ROM, flash, discos).', CU3),
    varias('Indique cuáles de las siguientes son características de las memorias RAM:', [
        '*Son memorias que soportan operaciones de actualización de sus contenidos', 'Son memorias donde el tiempo de acceso a una palabra depende de su ubicación',
        '*Son memorias electrónicas, construidas con semiconductores', '*Son memorias volátiles'],
        'Se leen y se escriben, son de semiconductores y se borran al cortar la energía. El acceso es aleatorio: tarda lo mismo esté donde esté el dato.', CU3),
    varias('Indique cuáles de las siguientes son características de las memorias ROM:', [
        '*Algunas tecnologías de construcción de estas memorias se usan para construir dispositivos de almacenamiento secundario', '*Son memorias electrónicas, construidas con semiconductores',
        'Son memorias volátiles', '*El tiempo de acceso de estas memorias es mayor que el de las memorias RAM',
        'Son memorias que soportan operaciones de actualización de sus contenidos en forma permanente', 'Son memorias donde el tiempo de acceso a una palabra depende de su ubicación'],
        'Son de semiconductores, no volátiles y más lentas que la RAM. Con la tecnología de las EEPROM / flash se hacen los SSD y los pendrives.', CU3),
    varias('Indique cuáles de las siguientes memorias tienen una celda con una compuerta flotante:', ['*EPROM', 'PROM', '*EEPROM', 'ROM', '*Flash'],
           'La compuerta flotante guarda carga y por eso se puede borrar y reprogramar: con luz ultravioleta (EPROM) o eléctricamente (EEPROM y flash). La ROM y la PROM no se borran.', CU3),
    varias('Indique cuáles de las siguientes memorias permiten leer o escribir dos bits por ciclo de reloj del bus:', ['*DDR3', '*DDR4', 'SRAM', '*DDR2', 'SDRAM', '*DDR'],
           'DDR = Double Data Rate: transfieren en el flanco de subida y en el de bajada. La SDRAM común transfiere una vez por ciclo.', CU3),
    vf('Una memoria RAM dinámica es una memoria volátil, de lectura/escritura, de acceso aleatorio y realizada con semiconductores.', True,
       'Además necesita refresco, porque cada bit es la carga de un capacitor que se descarga.', CU3),
    vf('Una memoria ROM es una memoria no volátil, de lectura/escritura, de acceso aleatorio y realizada con semiconductores.', False,
       'La ROM es de solo lectura: el resto de la frase está bien.', CU3),
    vf('Una memoria DDR es una memoria dinámica síncrona de acceso aleatorio.', True, 'Es una SDRAM (DRAM síncrona) que transfiere dos veces por ciclo.', CU3),
    una('La SRAM y la DRAM se diferencian en que:', [
        '*La SRAM guarda cada bit en un flip-flop (no necesita refresco); la DRAM, en un capacitor con un transistor (necesita refresco)',
        'La SRAM es dinámica y la DRAM estática', 'La SRAM es no volátil y la DRAM volátil', 'La DRAM es más rápida y más cara por bit que la SRAM'],
        'La SRAM es más rápida y más cara (se usa en la caché); la DRAM es más densa y barata (es la memoria principal). Las dos son volátiles.', P2_20),
    varias('¿Cuáles de estas características corresponden a la SRAM (y no a la DRAM)?', [
        '*Se la encuentra en la memoria caché', '*La celda de memoria está formada por un flip-flop', 'Permite una alta densidad de integración',
        'La celda de memoria está formada por un transistor y un capacitor', 'La memoria principal está constituida de este tipo', '*Ocupa una mayor área para implementar un bit'],
        'Las otras tres son de la DRAM: un transistor y un capacitor por bit, mucha densidad, y por eso es la memoria principal.', CU3),
    vf('En una jerarquía de memorias, siempre se almacena una parte o bloque de una memoria lenta de nivel n en una memoria más rápida de nivel n − 1.', True,
       'Así funciona la jerarquía: cada nivel guarda una copia de lo que más se usa del nivel de abajo.', CU3),
    vf('En la punta de la pirámide de la jerarquía de memorias se ubican las memorias más rápidas, de mayor capacidad, pero más caras por unidad de almacenamiento.', False,
       'Arriba están las más rápidas y caras, pero son las de menor capacidad (registros y caché).', CU3),
    una('Ordenadas de menor a mayor capacidad (y también de más rápida y cara a más lenta y barata):', [
        '*Registros, caché, DRAM, discos de estado sólido, discos duros, cintas magnéticas', 'Caché, registros, DRAM, discos duros, discos de estado sólido, cintas magnéticas',
        'Registros, DRAM, caché, discos de estado sólido, cintas magnéticas, discos duros', 'Registros, caché, discos de estado sólido, DRAM, discos duros, cintas magnéticas'],
        'Es la pirámide: el mismo orden vale para capacidad (creciente), tiempo de acceso (creciente) y costo por byte (decreciente).', CU3),
    una('Los tiempos de acceso típicos son:', ['*SRAM: unos pocos ns; DRAM: algunas decenas de ns; disco duro: ms', 'SRAM: ms; DRAM: ns; disco duro: µs',
                                              'SRAM y DRAM: decenas de ms; disco duro: segundos', 'SRAM: decenas de ns; DRAM: pocos ns; disco duro: ns'],
        'Del disco a la RAM hay un salto de unas 100.000 veces: por eso la jerarquía y la caché.', CU3),
    una('¿A qué nivel de caché corresponde, típicamente, una capacidad de decenas de MB?', ['L1', 'L2', '*L3'],
        'L1: decenas de KB; L2: centenas de KB o pocos MB; L3: decenas de MB (y suele ser compartida entre los núcleos).', CU3),
    una('Memoria donde el tiempo de acceso es el mismo sin importar la ubicación del dato:', ['*De acceso aleatorio', 'De acceso secuencial', 'De acceso directo', 'Asociativa'],
        'Aleatorio (RAM). En el secuencial (cintas) depende de la ubicación y de los accesos anteriores; en el directo (discos) se va a un bloque y el tiempo varía según dónde esté.', CU3),
    una('Memoria donde se accede a un bloque de datos y el tiempo es variable según la ubicación:', ['De acceso aleatorio', 'De acceso secuencial', '*De acceso directo', 'Asociativa'],
        'Es el de los discos: se va directo a la pista y se espera a que pase el sector.', CU3),
    una('Memoria no volátil de solo lectura que se puede programar una vez, pero después no se puede borrar:', ['*PROM', 'EPROM', 'EEPROM', 'Flash NAND'],
        'Programmable ROM: se «queman» fusibles. La EPROM se borra con ultravioleta y la EEPROM, eléctricamente.', CU3),
    una('Memoria de solo lectura que se puede programar, borrar con luz ultravioleta y volver a programar:', ['PROM', '*EPROM', 'EEPROM', 'Flash NOR'],
        'Tiene una ventanita de cuarzo para la luz ultravioleta.', CU3),
    una('En la fabricación de los discos sólidos se prefiere la configuración ______, mientras que para las memorias de la BIOS se usa la ______:', [
        '*NAND · NOR', 'NOR · NAND', 'NAND · NAND', 'NOR · NOR'],
        'La flash NAND es más densa y barata por bit (ideal para guardar mucho); la NOR permite leer byte a byte de forma aleatoria (ideal para ejecutar el código de la BIOS).', CU3),
    una('Una memoria de semiconductores se organiza en una matriz de celdas formada por:', ['*Filas o líneas de palabra y columnas o líneas de bit', 'Pistas y sectores',
                                                                                        'Filas o líneas de bit y columnas o líneas de palabra', 'Platos y cilindros'],
        'Además tiene la lógica de selección (decodifica la dirección), la lógica de control (lectura o escritura) y los buffers de entrada-salida hacia el bus de datos.', CU3),
    una('Los principios de localidad en los que se basa la caché son:', [
        '*Localidad temporal (lo que se usó se va a volver a usar pronto) y localidad espacial (se van a usar las posiciones vecinas)',
        'Localidad física y lógica', 'Localidad temporal (las posiciones vecinas) y espacial (lo que se usó se vuelve a usar)', 'Localidad de datos y de instrucciones'],
        'Por la temporal conviene guardar lo recién usado; por la espacial se trae un bloque entero (la línea de caché), no un byte solo.', CU3),
    una('Existen distintos niveles de caché. ¿En cuál se buscan primero las instrucciones y los datos para ser ejecutados?', ['Nivel 3 (L3)', '*Nivel 1 (L1)', 'Nivel 2 (L2)'],
        'L1 es la más chica y rápida, pegada al núcleo; si no está ahí se busca en L2, después en L3 y al final en la RAM.', CU3),
    escribir('La caché de nivel 1 guarda instrucciones y datos en memorias separadas, con un bus para cada una, lo que permite acceder a las dos al mismo tiempo. Esta característica se conoce como arquitectura…',
             ['Harvard'], 'Harvard: memorias (y buses) separados para instrucciones y datos. Von Neumann las tiene juntas.', CU3),
    vf('La memoria caché tiene una memoria donde guarda direcciones de memoria que pueden ser comparadas con las generadas por la CPU.', True,
       'Son las etiquetas (tags): se comparan con la dirección pedida para saber si el dato está (acierto) o no (fallo).', CU3),
    vf('La memoria caché es una memoria DRAM ubicada entre los registros del procesador y la memoria SRAM.', False,
       'Es al revés: la caché es SRAM y está entre los registros y la memoria principal, que es DRAM.', CU3),
    varias('Sobre la memoria caché (hay más de una correcta):', [
        'Es una memoria rápida, de gran capacidad', '*Es una memoria rápida, de poca capacidad', '*El tiempo para acceder a ella es mucho menor que en la RAM',
        'La más rápida de acceder es L3, luego L2 y la más lenta es L1', '*Su finalidad es hacer que el acceso a la información por parte del procesador sea lo más rápido posible'],
        'Es chica y rápida. El orden es al revés: L1 es la más rápida.', P2_23),
]))

P2.append(('Almacenamiento secundario', 'Discos rígidos, discos ópticos, SSD y cintas', [
    una('El disco rígido está formado por un conjunto de ______; cada uno tiene ______ concéntricas divididas en ______ de tamaño fijo, y las pistas a la misma distancia del eje forman un ______.', [
        '*platos · pistas · sectores · cilindro', 'cilindros · sectores · pistas · plato', 'platos · sectores · clusters · cilindro', 'cabezas · pistas · sectores · cluster'],
        'Plato → caras → pistas → sectores. El cilindro son todas las pistas de igual radio, una por cara: se leen sin mover el brazo.', CU3),
    una('El tiempo de acceso de un disco rígido es la suma de:', ['*El tiempo de búsqueda + la latencia rotacional + el tiempo de transferencia',
                                                                 'La latencia rotacional + el tiempo de ciclo', 'El tiempo de búsqueda + el tiempo de ciclo', 'El tiempo de transferencia solamente'],
        'Búsqueda (seek): el brazo va a la pista. Latencia: esperar que gire hasta el sector (en promedio, media vuelta). Transferencia: leer o escribir los datos.', CU3),
    una('En un disco rígido, ¿cómo se llama el tiempo que tarda la cabeza en posicionarse sobre la pista?', ['*Tiempo de búsqueda (seek)', 'Latencia rotacional', 'Tiempo de transferencia', 'Tiempo de ciclo'],
        'Es el movimiento del brazo; después falta que el sector pase por debajo de la cabeza (latencia).', P2_20),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto del cálculo de la capacidad de un disco rígido:', [
        '*La capacidad de una pista es el tamaño de un sector por el número de sectores de la pista', 'La capacidad de una cara es el número de pistas por la cantidad de pistas de una cara',
        '*La capacidad de un sector es un valor constante', '*La capacidad de una cara es la capacidad de una pista por el número de pistas',
        '*La capacidad del disco es la capacidad de una cara por el número de cabezas de lectura/escritura'],
        'Sector × sectores por pista = pista; pista × pistas = cara; y como hay una cabeza por cara, cara × cabezas = disco.', CU3),
    varias('Seleccione cuáles de las siguientes afirmaciones son verdaderas:', [
        '*Un cluster es un conjunto de sectores que se leen o escriben como una unidad', 'Las cabezas de lectura/escritura tocan la superficie del disco',
        '*Una pista tiene varios sectores y no todas las pistas tienen la misma cantidad de sectores', 'Un cilindro es un conjunto de pistas concéntricas',
        '*Un sector generalmente tiene una capacidad de 512 bytes', 'Un cilindro es un conjunto de sectores', '*Un cilindro es un conjunto de pistas ubicadas a la misma distancia del eje de los platos'],
        'Las cabezas «vuelan» sobre un colchón de aire, sin tocar. Las pistas de afuera, más largas, tienen más sectores (grabación por zonas). Un cilindro son pistas de distintas caras con el mismo radio.', CU3),
    varias('Indique cuáles de las siguientes afirmaciones son correctas respecto de las cintas magnéticas:', [
        '*Son memorias secundarias para guardar información off-line (no disponible de inmediato): por eso se usan para copias de resguardo (back-up)',
        '*La información se escribe en pistas paralelas, con tantas cabezas de lectura-escritura como pistas', 'Son memorias no volátiles y de acceso directo, como los discos duros',
        '*Son memorias secundarias de acceso secuencial y bajo costo por byte',
        '*Su tiempo de acceso depende de la posición de la información en la cinta; ocupan la base de la pirámide de la jerarquía de memorias'],
        'Son de acceso secuencial (hay que pasar la cinta hasta el dato), no directo.', CU3),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto de los discos ópticos:', [
        '*Las pistas se escriben con un láser cuya potencia permite «quemar» algunas zonas y otras no', '*Las pistas están formadas por zonas elevadas (mesetas) y otras profundas (valles)',
        '*El tamaño de las mesetas y valles depende de la longitud de onda del láser', 'La lectura y la escritura las hace el mismo láser',
        '*La lectura se hace con un láser y un sistema de espejos que desvían el haz según incida en un valle o una meseta', '*Las pistas se leen con otro láser de menor potencia',
        'El disco, como los discos duros, está formado por pistas concéntricas'],
        'Se escribe con un láser potente y se lee con uno débil. La pista es una sola espiral, no círculos concéntricos. Con longitud de onda más corta (Blu-ray) los pozos son más chicos y entra más.', CU3),
    varias('Indique cuáles de las siguientes afirmaciones respecto de los SSD son verdaderas:', [
        '*La celda de memoria es un transistor MOSFET con una compuerta flotante', '*Son memorias no volátiles, como las ROM', '*Son memorias de semiconductores, como las RAM',
        '*Como las EEPROM, se pueden borrar y volver a escribir con corriente eléctrica', '*Como las DRAM, pueden ser leídas y escritas'],
        'Todas: un SSD es flash NAND (una EEPROM por bloques). Por eso comparte cosas con la ROM, la EEPROM y la RAM, sin partes móviles.', CU3),
    vf('La capacidad de un disco duro depende de la cantidad de cabezas de lectura/escritura, de la cantidad de cilindros y del tamaño de los sectores.', True,
       'Así lo da el campus: capacidad = cabezas × cilindros × sectores por pista × bytes por sector.', CU3),
]))

P2.append(('Arquitectura del computador', 'Von Neumann y Harvard, buses, la CPU, sus registros y el ciclo de instrucción', [
    varias('Indique cuáles de las siguientes forman parte de la arquitectura de Von Neumann:', [
        '*Bus de control', 'Memoria de datos', '*Buses de direcciones y datos', '*Subsistema de entrada-salida', 'Memoria caché', '*Unidad central de proceso', '*Memoria principal', 'Memoria de instrucciones'],
        'CPU, memoria principal (una sola, para instrucciones y datos), E/S y los buses. Memorias separadas de datos e instrucciones son de Harvard; la caché vino después.', CU4),
    varias('Indique cuáles de las siguientes NO forman parte de la arquitectura de Von Neumann:', [
        '*Memoria caché', 'Memoria principal', 'Buses de direcciones y datos', '*Buses dobles de direcciones y datos', 'Unidad central de proceso', '*Memoria de datos', '*Memoria de instrucciones', 'Bus de control'],
        'Buses dobles y memorias separadas son lo que define a Harvard.', CU4),
    varias('¿Cuáles de los siguientes módulos forman parte de la unidad central de proceso en la arquitectura de Von Neumann?', ['*Registros', '*Unidad aritmético-lógica', '*Unidad de control', '*Buses internos'],
           'Todos: la UC busca y decodifica, la ALU calcula, los registros guardan lo que se está usando y los buses internos los conectan.', CU4),
    varias('Cuáles de las siguientes afirmaciones son ciertas respecto de la memoria principal en la arquitectura de Von Neumann:', [
        '*Almacena instrucciones y datos', '*En parte se la identifica con la ROM-BIOS', '*Se la identifica con la DRAM', 'Se la identifica con los contenidos de la memoria caché',
        'El elemento más pequeño direccionable es el bit', '*El elemento más pequeño direccionable es el byte', 'Almacena solo los datos del programa'],
        'Programa almacenado: instrucciones y datos en la misma memoria. Cada dirección apunta a un byte.', CU4),
    vf('La memoria principal está organizada, desde el punto de vista lógico, como un arreglo unidimensional de bytes, donde cada uno se distingue por un número llamado dirección de memoria.', True,
       'Un vector de bytes: la dirección es el índice.', CU4),
    escribir('Los buses de la arquitectura de Von Neumann se clasifican según el tipo de información que transportan en buses de datos, de direcciones y de…', ['control'],
             'Control: lectura, escritura, reloj, interrupciones, etc.', CU4),
    escribir('Las memorias rápidas que almacenan datos e instrucciones dentro de la unidad central de proceso se denominan…', ['registros', 'registro'],
             'Registros: el nivel más alto de la jerarquía.', CU4),
    varias('Algunas líneas del bus de control establecen la dirección de la transferencia entre la memoria principal y la CPU. ¿Cuáles de las siguientes afirmaciones son verdaderas?', [
        'Una señal de lectura especifica que la transferencia es de la CPU a la memoria principal', '*Una señal de escritura especifica que la transferencia es de la CPU a la memoria principal',
        'Una señal de escritura especifica que la transferencia es de la memoria principal a los registros de la CPU',
        '*Una señal de lectura especifica que la transferencia es de la memoria principal a los registros de la CPU'],
        'Se mira desde la CPU: leer es traer de la memoria; escribir es mandar a la memoria.', CU4),
    varias('El bus de datos permite la transferencia de información entre la memoria principal y la CPU. ¿Qué tipo de información transfiere?', ['Comandos', 'Sentencias', '*Instrucciones', '*Datos'],
           'Por el bus de datos viajan las instrucciones (en la búsqueda) y los datos (operandos y resultados).', CU4),
    una('En la arquitectura Von Neumann, el bus de datos:', ['Conduce únicamente instrucciones que van a ser manipuladas por la CPU', 'Conduce únicamente datos que van a ser manipulados por la CPU',
                                                         '*Conduce datos y/o instrucciones que van a ser manipulados por la CPU'],
        'Como instrucciones y datos están en la misma memoria, comparten el bus.', P2_23),
    una('¿Qué afirmación es correcta respecto del bus de direcciones?', ['Es un bus paralelo bidireccional entre la CPU y la memoria principal', 'Es un bus paralelo unidireccional de la memoria a la CPU',
                                                                       'Es un bus serie unidireccional de la memoria principal a la CPU', 'Es un bus serie unidireccional de la CPU a la memoria principal',
                                                                       '*Es un bus paralelo unidireccional de la CPU a la memoria principal'],
        'Las direcciones las pone siempre la CPU, todas a la vez (una línea por bit). El de datos sí es bidireccional.', CU4),
    vf('El bus de datos está formado por líneas que comunican la CPU con la memoria principal: algunas llevan la información hacia la CPU y otras en sentido contrario.', False,
       'Cada línea del bus de datos es bidireccional: todas llevan en un sentido al leer y en el otro al escribir.', CU4),
    varias('Si el bus de direcciones tiene 20 líneas, la CPU puede seleccionar:', ['10⁶ bytes', '*1 mebibyte', '*2²⁰ posiciones de memoria', '1 megabyte', '10²⁰ posiciones de memoria'],
           '2²⁰ = 1.048.576 posiciones de un byte = 1 MiB. El megabyte (MB) son 10⁶ bytes, apenas menos.', CU4),
    una('¿Cuál es el potencial de direccionamiento de un procesador que tiene n líneas (patas) en el bus de direcciones?', ['*2ⁿ posiciones de memoria', 'n posiciones', 'n² posiciones', '2n posiciones'],
        'Con n bits de dirección hay 2ⁿ combinaciones distintas. El 8086, con 20 líneas, direcciona 1 MiB.', P2_20),
    varias('¿Cuáles de las siguientes son funciones de las interfaces o unidades de E/S?', ['*Almacenamiento temporal de datos', '*Direccionamiento de los dispositivos externos', '*Sincronismo',
                                                                                         '*Control de las transferencias entre periféricos y la CPU', '*Transferencia de información entre periféricos y la CPU'],
           'Todas: la interfaz adapta un periférico lento y distinto a los buses de la CPU.', CU4),
    varias('Indique cuáles de las siguientes afirmaciones son ciertas respecto del subsistema de entrada-salida:', [
        '*Permite sincronizar las transferencias entre la CPU o la memoria y los periféricos, que son más lentos y no tienen un reloj común',
        '*Permite que la CPU identifique los registros de los controladores de los dispositivos de E/S',
        '*Permite que la CPU controle el funcionamiento o el estado de los dispositivos de entrada y salida',
        '*Se comunica con la CPU por los buses de direcciones, datos y control, y con los periféricos por buses de entrada/salida',
        'Permite coordinar las transferencias con periféricos que son más rápidos que la CPU y la memoria principal'],
        'Los periféricos son más lentos, no más rápidos: justamente por eso hace falta sincronizar.', CU4),
    una('Su contenido es la instrucción que va a ser decodificada por la unidad de control:', ['*Registro de instrucción (IR)', 'Puntero de instrucción o contador de programa (IP / PC)',
                                                                                          'Registro de datos de memoria', 'Acumulador'],
        'El IR guarda la instrucción que se está ejecutando; el IP / PC, la dirección de la próxima.', CU4),
    vf('El puntero de instrucciones, también llamado contador de programa (PC), es un registro que guarda la instrucción para su decodificación y posterior ejecución.', False,
       'Guarda la dirección de la próxima instrucción; la instrucción misma va al registro de instrucción (IR).', CU4),
    vf('El registro de instrucción (IR) es el registro que guarda la dirección de memoria de la próxima instrucción a ejecutarse.', False,
       'Eso es el IP / PC. El IR guarda la instrucción ya traída de memoria.', CU4),
    varias('¿Cuál es el tamaño de los siguientes registros de la arquitectura Intel? Marque los correctos:', ['*EAX: 32 bits', '*AL: 8 bits', '*AX: 16 bits', 'DS: 32 bits', '*RAX: 64 bits', 'SP: 8 bits'],
           'RAX (64) ⊃ EAX (32) ⊃ AX (16) ⊃ AH y AL (8). DS y SP son de 16 bits (los de segmento son de 16 en todas las versiones).', CU4),
    varias('En la arquitectura Intel de 16 bits, la dirección física de una instrucción sale de sumar dos registros. ¿Cuáles?', ['IR', 'SS', 'SP', 'BP', 'DS', '*CS', '*IP'],
           'CS:IP: segmento de código × 16 + puntero de instrucción. Los datos usan DS y la pila SS:SP.', CU4),
    varias('¿Cuáles de los siguientes registros del Intel de 16 bits son de propósito general?', ['*CX', 'DS', '*AX', 'SI', 'SP', '*BX', 'BP', '*DX'],
           'AX, BX, CX y DX. SI, SP y BP son punteros e índices, y DS es de segmento.', CU4),
    vf('Los registros de segmento son de 16 bits tanto en las arquitecturas de 16 como en las de 32 o 64 bits.', True, 'CS, DS, SS, ES (y FS, GS) siguen siendo de 16 bits.', CU4),
    una('Los registros punteros e índice sirven para:', ['Apuntar a direcciones de registros dentro de cada segmento', 'Apuntar a direcciones de memoria dentro de cada registro',
                                                         '*Apuntar a direcciones de memoria dentro de cada segmento'],
        'SI, DI, BP y SP dan el desplazamiento (offset) dentro de un segmento: la dirección es segmento:desplazamiento.', P2_23),
    varias('Indique cuáles de las siguientes afirmaciones son ciertas respecto de una arquitectura de 16 bits:', [
        '*La unidad de cálculo hace operaciones con 16 bits a la vez', '*La memoria principal está organizada en palabras de 16 bits', '*Los buses de datos son paralelos y de 16 líneas',
        'El bus de direcciones es necesariamente de 16 bits', '*Los registros de la CPU son mayormente de 16 bits'],
        'El ancho de la arquitectura es el de los datos. El bus de direcciones puede ser distinto: el 8086 era de 16 bits con 20 líneas de dirección.', CU4),
    vf('La unidad aritmético-lógica se ubica entre el procesador y la unidad de control, y se encarga de ejecutar las instrucciones aritméticas y lógicas.', False,
       'La ALU está dentro del procesador, junto a la unidad de control; no «entre» los dos.', CU4),
    vf('La unidad de control es la parte de la CPU que se encarga de la búsqueda y decodificación de las instrucciones almacenadas en la memoria principal.', True,
       'Y después genera las señales de control para ejecutarlas.', CU4),
    una('La función de la unidad de control es:', ['*Generar las señales de control a partir de la decodificación de la instrucción guardada en el registro de instrucción',
                                                   'Hacer las operaciones aritméticas y lógicas', 'Guardar la dirección de la próxima instrucción', 'Guardar los datos que se están usando'],
        'Las otras son la ALU, el IP y los registros.', CU4),
    una('¿Qué parte genera las órdenes elementales (microórdenes) que ejecutan las instrucciones?', ['*El secuenciador o controlador', 'La unidad aritmético-lógica', 'El registro de instrucción', 'El bus'],
        'Dentro de la unidad de control, el secuenciador da la secuencia de microórdenes de cada instrucción (cableado o microprogramado).', P2_23),
    una('Las etapas del ciclo de instrucción, en orden, son:', [
        '*Búsqueda de la instrucción, decodificación, búsqueda de los operandos, ejecución y escritura de los resultados',
        'Decodificación, búsqueda de la instrucción, ejecución, búsqueda de los operandos y escritura',
        'Búsqueda de los operandos, búsqueda de la instrucción, decodificación, ejecución y escritura',
        'Búsqueda de la instrucción, ejecución, decodificación, escritura y búsqueda de los operandos'],
        'La búsqueda de operandos puede no hacer falta (si están en registros). Son las cinco etapas de la cola de ejecución (pipeline).', CU4),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto de la fase de búsqueda de la instrucción:', [
        '*El contenido del IP se pone en el bus de direcciones para seleccionar la posición de memoria con la instrucción a ejecutar',
        '*El puntero de instrucciones o contador de programa guarda la dirección de la instrucción que va a ser decodificada',
        '*Para esta fase, la unidad de control genera una señal de lectura de memoria', 'Para esta fase, la unidad de control genera una señal de escritura de memoria',
        'El contenido del IP se pone en el bus de datos para seleccionar la posición de memoria', 'El contenido leído se guarda en el registro de datos de memoria',
        '*El contenido de la posición de memoria direccionada se guarda en el registro de instrucción'],
        'IP → bus de direcciones, lectura de memoria, la instrucción llega por el bus de datos y va al IR. Después se incrementa el IP.', CU4),
    vf('En la búsqueda de la instrucción, el procesador pone el contenido del registro de instrucción (IR) en el bus de direcciones para seleccionar la posición de memoria de la instrucción.', False,
       'Lo que va al bus de direcciones es el IP (contador de programa); el IR recibe la instrucción.', CU4),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto de la etapa de decodificación:', [
        '*Un decodificador activa una señal de salida como función lógica de los bits del registro de instrucción', 'Un decodificador activa una señal como función de los bits del registro de datos',
        '*La unidad de control interpreta el código de operación guardado en el registro de instrucción', 'La unidad de control interpreta el código de operación guardado en el registro de datos de memoria',
        'La decodificación no está vinculada con los modos de direccionamiento', '*La decodificación permite saber si se necesitan operandos en memoria',
        '*Se hace después de la búsqueda de la instrucción y antes de su ejecución'],
        'Se decodifica lo que está en el IR, y de ahí sale qué hacer y dónde están los operandos (según el modo de direccionamiento).', CU4),
    una('En la arquitectura Harvard:', ['*Las instrucciones y los datos están en memorias separadas, con buses separados, y se puede acceder a las dos a la vez',
                                        'Instrucciones y datos comparten la memoria y el bus', 'Solo hay memoria de datos', 'La caché L1 es única para instrucciones y datos'],
        'Ventaja: busca la próxima instrucción mientras accede a un dato. Se usa en microcontroladores, DSP y en la caché L1 (dividida en instrucciones y datos).', P2_20),
    varias('Indique cuáles de las siguientes afirmaciones son ciertas respecto de los modos de direccionamiento:', [
        '*Usan partes de la instrucción que se denominan campos de dirección u operandos', '*Permiten, mediante registros, constantes o direcciones de memoria, ubicar los operandos de una instrucción',
        '*Cuantos más modos tiene el procesador, más complicada es la implementación de la unidad de control',
        'Los procesadores RISC tienen pocas instrucciones pero muchos modos de direccionamiento', '*Establecen las formas en que una instrucción hace referencia a los operandos'],
        'Los RISC tienen pocas instrucciones y también pocos modos (simples y del mismo largo); los CISC, muchas instrucciones y muchos modos.', CU4),
]))

P2.append(('Instrucciones y modos de direccionamiento', 'Tipos de instrucciones, formato y modos: inmediato, directo, por registro, indirecto, indexado…', [
    una('La instrucción CMP pertenece a las instrucciones:', ['*Aritméticas', 'De transferencia', 'Lógicas', 'De ruptura de secuencia'],
        'CMP resta los operandos sin guardar el resultado, solo para actualizar las banderas. Las de ruptura de secuencia son los saltos (JMP, Jxx, CALL).', CU4),
    una('Las instrucciones CALL y JMP son:', ['*De ruptura de secuencia', 'De transferencia', 'Aritméticas', 'De entrada/salida'],
        'Cambian el IP, así que el programa sigue en otro lado.', CU4),
    una('Las instrucciones MOV y PUSH son:', ['*De transferencia', 'Aritméticas', 'Lógicas', 'De ruptura de secuencia'],
        'Copian datos de un lugar a otro (PUSH, a la pila). AND y NOT son lógicas; IN y OUT, de entrada y salida.', CU4),
    una('Modo de direccionamiento donde el operando se especifica por su dirección en memoria principal (la dirección efectiva):', ['Relativo', '*Directo', 'Implícito', 'Inmediato'],
        'Ejemplo: MOV AX, [2A5F]: el dato está en la posición 2A5F del segmento de datos.', CU4),
    una('Modo de direccionamiento donde la ubicación del operando está dada por el propio código de operación:', ['Relativo', 'Directo', '*Implícito', 'Inmediato'],
        'Implícito o inherente: la instrucción ya sabe qué usar (CLC, NOP, o el AX en MUL).', CU4),
    una('Modo donde el operando se especifica por su dirección, contenida en un registro del procesador que actúa como puntero:', ['Relativo', 'Inmediato', 'Implícito', '*Indirecto por registro', 'Directo'],
        'Ejemplo: MOV AL, [BX]: la dirección efectiva es el contenido de BX.', CU4),
    una('Modo donde el operando se especifica explícitamente en un campo de la instrucción:', ['Implícito', '*Inmediato', 'Directo', 'Relativo'],
        'El dato viene en la instrucción: MOV BX, 1.', CU4),
    una('Modo donde la dirección del operando es el contenido de un registro (puntero) más una constante llamada desplazamiento u offset:', [
        'Inmediato', 'Indirecto por registro', 'Directo', '*Relativo a registro base', 'Indexado'],
        'Ejemplo: MOV AX, [BP+4]. Si el registro es un índice (SI, DI), se lo llama indexado.', CU4),
    vf('La dirección efectiva es la dirección en memoria principal donde se encuentra el operando de la instrucción en curso.', True, 'Es la que calcula el modo de direccionamiento.', CU4),
    vf('En el modo de direccionamiento directo a memoria, el dato está dado por su dirección efectiva.', True, 'La dirección viene escrita en la instrucción.', CU4),
    vf('En el modo indirecto por registro, la dirección efectiva está dada por el contenido de un registro.', True, 'El registro funciona como puntero.', CU4),
    vf('En el modo de direccionamiento inmediato, el dato está referenciado directamente en el código de operación de la instrucción.', False,
       'El dato viene en un campo de la instrucción (el operando), no en el código de operación. «En el código de operación» es el modo implícito.', CU4),
    vf('En el modo relativo de registro, la dirección efectiva está dada por el contenido de un registro más una constante llamada desplazamiento u offset.', True, 'Por ejemplo [BX+10].', CU4),
    una('El formato de una instrucción tiene un campo llamado ______, que dice qué debe hacer el procesador, y otros llamados campos de ______, que hacen referencia a los ______:', [
        '*código de operación · direcciones · operandos', 'operando · control · registros', 'código de operación · datos · resultados', 'mnemónico · operandos · registros'],
        'Código de operación + campos de dirección (operandos).', CU4),
    varias('¿Cuántos campos de direcciones u operandos puede tener una instrucción en las distintas arquitecturas?', ['*Dos', '*Ninguno', 'Cuatro', '*Uno', '*Tres'],
           'Hay máquinas de 0 direcciones (de pila), de 1 (con acumulador), de 2 y de 3.', CU4),
    varias('Los operandos de una instrucción pueden definirse de distintas formas. ¿Cuáles son válidas?', [
        '*Por el contenido de un registro que hace referencia a una posición de memoria', '*Por la dirección de una posición de memoria', '*Por el contenido de un registro de propósito general',
        '*Formando parte de la misma instrucción', '*Por el contenido de un registro más una constante'],
        'Todas: indirecto por registro, directo, por registro, inmediato y relativo / indexado.', CU4),
    una('En una llamada a procedimiento (CALL):', ['*Se guarda el IP en la pila y se carga la dirección del procedimiento; RET saca esa dirección de la pila y vuelve',
                                                   'Se guarda el IP en un registro y RET lo vuelve a cargar', 'Se cambia el IP sin guardar nada', 'Se guarda la instrucción en la pila'],
        'La pila (stack) permite volver al lugar justo después del CALL, aunque haya llamadas anidadas.', CU4),
    una('En las instrucciones de control de flujo:', ['*El salto incondicional cambia siempre el IP; el condicional lo cambia según el resultado de una operación anterior (las banderas)',
                                                      'Los dos tipos cambian siempre el IP', 'El condicional cambia el IP siempre y el incondicional nunca', 'Ninguno modifica el IP'],
        'JMP salta siempre; JNE, JZ, JC… miran las banderas que dejó, por ejemplo, un CMP.', CU4),
    una('La instrucción no tiene operando o el operando está definido implícitamente en el código de operación:', ['*Inherente (implícito)', 'Inmediato', 'De registro', 'Directo'],
        'Ejemplos: NOP, CLC, STI.', P2_23),
    una('MOV BX, 1 es una instrucción:', ['*De transferencia, con direccionamiento inmediato', 'Aritmética, con direccionamiento inmediato', 'De transferencia, por registro', 'De transferencia, directo'],
        'Copia la constante 1 (que viene en la instrucción) a BX.', P2_23),
    una('CMP AX, SI es una instrucción:', ['*Aritmética, con direccionamiento por registro', 'Lógica, por registro', 'Aritmética, indirecto por registro', 'De ruptura de secuencia, relativo'],
        'Compara (resta) dos registros.', P2_23),
    una('JNE 0111 es una instrucción:', ['*De ruptura de secuencia, con direccionamiento relativo', 'Aritmética, directo', 'De ruptura de secuencia, inmediato', 'De transferencia, relativo'],
        'Los saltos condicionales guardan un desplazamiento respecto del IP: son relativos.', P2_23),
    una('ADD AX, [DI] es una instrucción:', ['*Aritmética, con direccionamiento indirecto por registro', 'Aritmética, por registro', 'De transferencia, indexado', 'Lógica, directo'],
        'El operando está en la memoria, en la dirección que tiene DI. «Por registro» sería ADD AX, DI.', P2_23),
    una('SUB DX, FA01 es una instrucción:', ['*Aritmética, con direccionamiento inmediato', 'Aritmética, directo', 'Lógica, inmediato', 'Aritmética, por registro'],
        'Le resta a DX la constante FA01. Directo sería SUB DX, [FA01].', P2_23),
    una('OR CX, 2A es una instrucción:', ['*Lógica, con direccionamiento inmediato', 'Lógica, por registro', 'Aritmética, inmediato', 'De transferencia, inmediato'],
        'OR bit a bit con la constante 2A.', P2_23),
    una('MOV [SI+A], 01FF es una instrucción:', ['*De transferencia, con direccionamiento indexado', 'De desplazamiento y rotación, indexado', 'De transferencia, inmediato', 'Aritmética, indexado'],
        'Copia la constante a la dirección SI + A: índice más desplazamiento.', P2_23),
    una('ADD AL, BL (en 179A:0104) usa el modo de direccionamiento:', ['*Por registro', 'Indexado', 'Directo', 'Inmediato'],
        'Los dos operandos son registros.', P2_20),
    una('MOV [34], AX usa el modo de direccionamiento:', ['*Directo', 'Inmediato', 'Indirecto por registro', 'Por registro'],
        'La dirección (DS:0034) viene en la instrucción. Guarda AL en 0034 y AH en 0035 (el byte menos significativo primero: little endian).', P2_20),
]))

P2.append(('Ensamblador y Debug', 'Programas cortos en assembler x86, los comandos de Debug y las interrupciones de software', [
    una('Para cargar una tabla descendente desde EEH, a partir de B000H y de 200H bytes:<br><code>MOV SI,B000 · MOV CL,EE · MOV [SI],CL · ____ · INC SI · CMP SI,B200 · JNE 105 · INT 3</code><br>¿Qué instrucción falta?', [
        'INC CX', '*DEC CL', 'INC CL', 'DEC SI'],
        'Descendente: después de guardar cada valor hay que bajarlo (EE, ED, EC…). SI avanza de a una posición hasta B200 = B000 + 200.', P2_23),
    una('En ese mismo programa, ¿por qué se compara SI con B200?', ['*Porque la tabla ocupa 200H bytes desde B000H, así que termina en B1FFH', 'Porque la tabla tiene 200 bytes en decimal',
                                                                   'Porque B200 es el valor final de la tabla', 'Porque es la dirección del programa'],
        'Cuando SI llega a B200 ya se escribieron las 200H posiciones (B000 a B1FF) y JNE deja de saltar.', P2_23),
    una('En Debug, ¿qué hace INT 3 al final del programa?', ['*Detiene la ejecución y devuelve el control a Debug (punto de ruptura)', 'Llama a los servicios del DOS', 'Lee una tecla', 'Reinicia la máquina'],
        'Es la interrupción de breakpoint. Para servicios del DOS se usa INT 21h.', P2_23),
    una('El comando D de Debug:', ['*Muestra (dump) el contenido de 128 posiciones de memoria consecutivas', 'Desensambla el código', 'Ejecuta el programa', 'Muestra los registros'],
        'D = dump. U desensambla, G ejecuta, R muestra los registros.', P2_20),
    una('El comando A [dirección] de Debug:', ['*Permite escribir instrucciones en assembler (mnemónicos) a partir de esa dirección', 'Muestra la memoria', 'Ejecuta paso a paso', 'Sale de Debug'],
        'A = assemble. Después se ejecuta con G o paso a paso con T (trace) o P (proceed).', P2_20),
    una('¿Qué comando de Debug ejecuta una sola instrucción y muestra cómo quedaron los registros?', ['*T (trace)', 'G (go)', 'U (unassemble)', 'D (dump)'],
        'T avanza de a una instrucción (entra en las llamadas); P también, pero ejecuta los CALL e INT de una.', PRAC),
    una('¿Qué comando de Debug sirve para desensamblar (ver como instrucciones el código de una zona de memoria)?', ['*U', 'A', 'E', 'F'],
        'U = unassemble. E edita bytes de memoria y F la llena con un valor.', PRAC),
    una('La dirección física del 8086 en 179A:0104 es:', ['*17AA4', '17A9E', '18D3A', '179A4'],
        'Segmento × 16 + desplazamiento: 179A0 + 0104 = 17AA4 (20 bits).', PRAC),
    una('La instrucción LOOP etiqueta:', ['*Decrementa CX y salta a la etiqueta mientras CX no sea cero', 'Salta siempre', 'Incrementa CX y salta si es cero', 'Repite la instrucción anterior'],
        'Por eso CX es el registro contador.', PRAC),
    una('¿Qué bandera se pone en 1 cuando el resultado de una operación es cero?', ['*ZF (cero)', 'CF (acarreo)', 'SF (signo)', 'OF (desbordamiento)'],
        'JZ / JE saltan con ZF = 1; JNZ / JNE, con ZF = 0. CF marca acarreo, SF copia el bit de signo y OF el desbordamiento con signo.', PRAC),
    una('Los registros de segmento del 8086 son:', ['*CS, DS, SS y ES', 'AX, BX, CX y DX', 'SI, DI, BP y SP', 'IP y FLAGS'],
        'Código, datos, pila y extra. Los otros grupos son los de propósito general, los punteros e índices, y el IP con las banderas.', PRAC),
    una('Al registro BX, llamado registro base, se lo usa:', ['*Como registro de propósito general y como base (puntero) para direccionar datos en memoria', 'Solo como contador de los LOOP',
                                                             'Solo para multiplicaciones y divisiones', 'Para guardar la dirección de la próxima instrucción'],
        'Es el único de los cuatro generales que sirve como puntero ([BX]). CX es el contador y AX el acumulador.', P2_20),
    una('INT 21h sirve para:', ['*Llamar a los servicios del sistema operativo DOS (según el valor de AH)', 'Terminar en Debug', 'Atender el teclado por hardware', 'Volver de una subrutina'],
        'Por ejemplo AH = 02h muestra un carácter, AH = 09h una cadena y AH = 4Ch termina el programa.', PRAC),
    una('El proceso para pasar de un programa en assembler a uno que corre es:', ['*Ensamblar (fuente → objeto), enlazar o linkear (objetos → ejecutable) y cargarlo en memoria (cargador)',
                                                                                 'Compilar, interpretar y ejecutar', 'Enlazar, ensamblar y cargar', 'Cargar, ensamblar y enlazar'],
        'El ensamblador traduce los mnemónicos, el linker une los módulos y resuelve referencias, y el cargador lo pone en memoria.', PRAC),
]))

P2.append(('Buses y entrada/salida', 'Buses, ancho de banda, métodos de E/S, interrupciones y periféricos', [
    varias('Sobre el ancho de banda de un bus, seleccione las opciones correctas:', [
        'Está relacionado con la capacidad de direccionar del procesador', '*También se denomina data rate o velocidad de transferencia',
        '*Es igual al número de líneas del bus de datos por la frecuencia del reloj', '*Se mide en bytes por segundo', 'Es igual al número de líneas del bus de direcciones por la frecuencia del reloj'],
        'Cuánta información pasa por segundo: ancho del bus de datos × transferencias por segundo. Con el de direcciones se calcula cuánta memoria se direcciona, no la velocidad.', P2_23),
    una('¿Qué ancho de banda tiene un bus de datos de 32 bits a 100 MHz (una transferencia por ciclo)?', ['*400 MB/s', '3200 MB/s', '100 MB/s', '32 MB/s'],
        '32 bits = 4 bytes por transferencia × 100 millones por segundo = 400 MB/s.', PRAC),
    escribir('Buses que no tienen una línea de reloj y necesitan líneas de control especiales para sincronizar las transferencias. Se llaman buses…', ['asíncronos', 'asincronos', 'asíncrono', 'asincrono', 'asincrónicos'],
             'Asíncronos: se sincronizan con señales de control (handshaking). El síncrono comparte un reloj.', P2_23),
    vf('Un bus síncrono tiene una línea de reloj que comparten el transmisor y el receptor, y las transacciones de E/S se hacen en los flancos de subida o de bajada de ese reloj.', True, '', CU6),
    vf('Los buses paralelos usan más de dos conductores entre el transmisor y el receptor y transmiten más de un bit al mismo tiempo.', True, 'Un bit por línea, todos a la vez.', CU6),
    vf('Los buses seriales usan dos conductores entre el transmisor y el receptor y transmiten de a un bit por vez.', True, 'Por eso necesitan mucha más frecuencia para el mismo ancho de banda.', CU6),
    vf('Una interface es un conjunto de reglas de hardware y software que establecen cómo conectar dos sistemas diferentes.', True, '', CU6),
    vf('Las transferencias de información con los dispositivos externos (periféricos) son síncronas respecto del procesamiento de la CPU.', False,
       'Son asíncronas: el periférico tiene sus propios tiempos y la CPU no sabe cuándo va a tener un dato. Por eso existen la consulta, las interrupciones y el DMA.', CU6),
    varias('Indique cuáles de las siguientes interfaces de discos rígidos son seriales:', ['*SATA', 'IDE', 'SCSI', '*SAS', 'ATA'],
           'SATA y SAS son las versiones seriales de ATA (IDE) y SCSI, que eran paralelas.', CU6),
    varias('¿Cuáles de las siguientes son señales presentes en un cable de monitor con interfaz VGA?', ['*Sincronismo horizontal', '*GND (masa)', 'Luminancia', '*Señal de color rojo',
                                                                                                       '*Señal de color azul', '*Sincronismo vertical', '*Señal de color verde', 'Crominancia'],
           'VGA es analógica RGB: rojo, verde y azul por separado, los dos sincronismos y masa. Luminancia y crominancia son del video compuesto.', CU6),
    varias('Indique cuáles de las siguientes afirmaciones son verdaderas respecto de la necesidad de las interfaces de E/S:', [
        '*Una de sus principales funciones es el almacenamiento temporal de los datos a transmitir', '*Los dispositivos externos tienen distintas características mecánicas, eléctricas y tecnológicas',
        '*Permiten la comunicación entre la memoria principal y algunos dispositivos sin intervención de la CPU', '*La comunicación entre la CPU y los dispositivos externos es asíncrona',
        '*Los buses de E/S pueden ser paralelos o seriales, y los buses entre la CPU y la memoria principal son paralelos'],
        'La interfaz adapta, guarda en un buffer y sincroniza. Con DMA la transferencia va directo entre el periférico y la memoria.', CU6),
    varias('Indique en cuáles de los siguientes métodos de E/S la CPU tiene el control absoluto de todas las operaciones del intercambio con los periféricos:', [
        'Excepciones', 'Acceso directo a memoria', '*Consulta o polling', '*Entrada-salida programada', 'Interrupciones'],
        'En la E/S programada (por consulta) la CPU pregunta, espera y transfiere cada dato. Con interrupciones avisa el periférico; con DMA transfiere el controlador.', CU6),
    vf('En el método de E/S programada (polling), la CPU es la responsable de la inicialización, el control y la transferencia de la información.', True,
       'Por eso desperdicia tiempo esperando: consulta el estado una y otra vez.', CU6),
    varias('Indique cuáles de los siguientes son métodos válidos para controlar las transferencias con las interfaces de E/S:', ['*Acceso directo a memoria', '*Consulta o polling',
                                                                                                                                  'Subrutina de interrupciones', 'Excepciones', '*Interrupciones'],
           'Los tres métodos: E/S programada (consulta), por interrupciones y por DMA.', CU6),
    vf('En el acceso directo a memoria (DMA), los datos de los periféricos se envían o reciben de la memoria principal sin pasar por los registros del procesador.', True,
       'El controlador de DMA toma los buses y la CPU solo inicia la transferencia y recibe el aviso al final. Conviene para bloques grandes (discos).', CU6),
    varias('¿Cuáles de las siguientes afirmaciones son verdaderas respecto de la E/S mapeada en E/S (aislada)?', [
        'Las instrucciones para procesar datos en memoria principal se pueden usar para operaciones de E/S', 'Las direcciones de los puertos de las interfaces son direcciones de la memoria principal',
        '*Las direcciones de los puertos o registros de las interfaces son de un espacio propio de direcciones', '*Las instrucciones para procesar datos en memoria no se pueden usar para operaciones de E/S',
        'Al decodificarse, sus instrucciones generan las mismas señales de control que las referidas a la memoria principal'],
        'Los puertos tienen su propio espacio y se usan instrucciones especiales (IN y OUT en Intel). En la E/S mapeada en memoria es al revés: los puertos son direcciones de memoria.', CU6),
    varias('Cuáles de las siguientes afirmaciones son ciertas respecto del concepto de interrupción:', [
        '*Es una forma de administrar las interfaces de E/S, junto con la consulta (polling) y el acceso directo a memoria',
        '*Mejora el desempeño del sistema con dispositivos que transfieren datos en formato de caracteres',
        '*Existen interrupciones de hardware, de los dispositivos externos, e interrupciones generadas por la ejecución de instrucciones de la CPU',
        '*Existen interrupciones de software como INT, INTO e INT 3', 'Mejora el desempeño del sistema con dispositivos que transfieren datos en bloques'],
        'Para bloques conviene el DMA: interrumpir por cada byte sería muy costoso.', CU6),
    varias('¿Cuáles de las siguientes señales están vinculadas al procesamiento de las interrupciones de hardware?', ['*INTA', 'RESET', 'INT', 'DMARQ', '*NMI', '*INTR', '*IRQ', 'INT3'],
           'IRQ son los pedidos de los dispositivos al controlador (8259); INTR es el pedido a la CPU, INTA su reconocimiento y NMI la no enmascarable. INT e INT 3 son instrucciones (software) y DMARQ es del DMA.', CU6),
    vf('Cuando la CPU acepta una interrupción de hardware, deja de ejecutar el programa actual y el puntero de instrucciones cambia su valor por la dirección de inicio de la subrutina de interrupción.', False,
       'Primero termina la instrucción en curso y guarda en la pila las banderas, CS e IP. La dirección de la subrutina sale de la tabla de vectores y se carga en CS:IP, no solo en el IP.', CU6),
    vf('El número de interrupción es un número binario generado por el controlador programable de interrupciones e interpretado por la CPU como una dirección de memoria.', False,
       'Es un índice en la tabla de vectores: la CPU va a la posición número × 4 a buscar la dirección (CS:IP) de la subrutina.', CU6),
    vf('Toda subrutina de interrupción termina con una instrucción especial que permite volver a la rutina principal. Su mnemónico es RET.', False,
       'Es IRET: además del IP, recupera CS y las banderas que se guardaron al entrar. RET es el retorno de un CALL.', CU6),
]))


# ───────────────────────── Glosario (la lamparita) ─────────────────────────
GLOSARIO = [
    dict(t='Base de un sistema', que='La cantidad de símbolos distintos: 2 en binario, 8 en octal, 10 en decimal, 16 en hexadecimal (0–9 y A–F).', re=r'\bbase\b', i=True),
    dict(t='Numeral', que='La forma escrita de una cantidad: un grupo ordenado de símbolos. 17 en decimal y 10001 en binario son numerales distintos de la misma cantidad.', re=r'numeral', i=True),
    dict(t='Complemento a dos', sig='complemento a la base', que='Forma de escribir los negativos: −x = 2ⁿ − x. Se obtiene invirtiendo los bits y sumando 1. Permite restar sumando.', re=r'complemento a (la base|dos)|C₂|C<sub>2', i=True),
    dict(t='Complemento a uno', sig='complemento a la base − 1', que='−x = (2ⁿ − 1) − x: invertir todos los bits. Tiene dos ceros, y al sumar, el acarreo final se suma al resultado.', re=r'complemento a (la base −|la base-|uno)|base − 1|C₁|C<sub>1', i=True),
    dict(t='Overflow', sig='desbordamiento', que='El resultado no entra en los n bits. En complemento a dos pasa al sumar dos números del mismo signo y obtener uno de signo contrario.', re=r'overflow|desbordamiento|\bOV\b', i=True),
    dict(t='BCD', sig='Binary Coded Decimal', que='Cada dígito decimal por separado en 4 bits. Natural (8-4-2-1), Aiken (2-4-2-1), exceso de tres (XS-3: dígito + 3).', re=r'BCD|Aiken|XS-?3|exceso de tres', i=True),
    dict(t='Código Gray', que='Código continuo: entre un valor y el siguiente cambia un solo bit. No es ponderado.', re=r'Gray', i=False),
    dict(t='Ponderado', que='Cada posición tiene un peso fijo y el valor es la suma de los pesos de los unos (como el BCD 8-4-2-1 o el Aiken 2-4-2-1).', re=r'ponderado', i=True),
    dict(t='ASCII y EBCDIC', que='Códigos alfanuméricos: ASCII de 7 bits (128 caracteres) y EBCDIC de 8 bits, de IBM.', re=r'ASCII|EBCDIC', i=False),
    dict(t='Paridad', que='Un bit extra para que la cantidad total de unos sea par (o impar). Detecta un error, pero no lo corrige.', re=r'paridad', i=True),
    dict(t='Código de Hamming', que='Agrega p bits de control (2ᵖ ≥ m + p + 1) para detectar y corregir un error de un bit.', re=r'Hamming|corregir un error', i=True),
    dict(t='IEEE 754', que='Formato de coma flotante. Simple precisión: 1 bit de signo, 8 de exponente en exceso de 127 y 23 de mantisa, con un 1 implícito antes de la coma.', re=r'IEEE|coma flotante|mantisa', i=True),
    dict(t='Normalizar', que='Correr la coma para que quede un solo 1 antes de ella (1,xxx · 2ᵉ): así se guardan más dígitos significativos.', re=r'normaliz', i=True),
    dict(t='Minitérmino', que='Producto con todas las variables (negadas o no): vale 1 en una sola fila de la tabla. La suma de los minitérminos con 1 es la forma canónica.', re=r'minit[ée]rmino|suma de productos|sumatoria|Σ', i=True),
    dict(t='Mapa de Karnaugh', que='La tabla de verdad acomodada de forma que las celdas vecinas difieren en una variable. Se agrupan unos (o ceros) de a 1, 2, 4, 8… para simplificar.', re=r'Karnaugh|mapa K', i=True),
    dict(t='NAND y NOR', que='Compuertas universales: con cualquiera de las dos se arma cualquier función. La suma de productos pasa a NAND-NAND; el producto de sumas, a NOR-NOR.', re=r'NAND|NOR\b', i=False),
    dict(t='Multiplexor', sig='MUX', que='2ⁿ entradas de datos, n de selección y una salida: deja pasar la entrada elegida. El demultiplexor hace lo inverso.', re=r'multiplexor|MUX', i=True),
    dict(t='Decodificador', que='n entradas y 2ⁿ salidas: activa solo la salida de la combinación de entrada (cada salida es un minitérmino). El codificador hace lo inverso.', re=r'decodificador|codificador', i=True),
    dict(t='Flip-flop', sig='biestable', que='Circuito que guarda un bit. RS, JK (00 mantiene, 01 → 0, 10 → 1, 11 invierte), D (copia la entrada) y T (con 1 invierte).', re=r'flip-?flop|biestable|latch', i=True),
    dict(t='Síncrono y asíncrono', que='Síncrono: cambia en los flancos de un reloj común. Asíncrono: cambia cuando cambian las entradas (o, en un bus, se sincroniza con señales de control).', re=r'sí?ncron', i=True),
    dict(t='Registro de desplazamiento', que='Flip-flops D en cadena: con cada pulso de reloj cada bit pasa al siguiente. Carga y salida en serie o en paralelo.', re=r'desplazamiento', i=True),
    dict(t='SRAM y DRAM', que='SRAM: un flip-flop por bit, rápida y cara (caché). DRAM: un transistor y un capacitor por bit, densa y barata, necesita refresco (memoria principal).', re=r'SRAM|DRAM|\bRAM\b', i=False),
    dict(t='ROM, PROM, EPROM, EEPROM y flash', que='No volátiles. ROM: grabada de fábrica. PROM: se programa una vez. EPROM: se borra con ultravioleta. EEPROM y flash: se borran eléctricamente.', re=r'ROM|[Ff]lash', i=False),
    dict(t='Tiempo de acceso y de ciclo', que='Acceso: desde que se pide el dato hasta que está en el bus. Ciclo: lo mínimo entre dos accesos seguidos.', re=r'tiempo de (acceso|ciclo)', i=True),
    dict(t='Caché', que='Memoria SRAM chica y rápida entre la CPU y la RAM. Guarda copias de lo más usado (localidad temporal y espacial). Niveles L1, L2 y L3.', re=r'cach[ée]|\bL[123]\b', i=True),
    dict(t='Von Neumann y Harvard', que='Von Neumann: una sola memoria y un bus para instrucciones y datos. Harvard: memorias y buses separados, para acceder a los dos a la vez.', re=r'Von Ne[uú]m|Harvard', i=True),
    dict(t='Buses', que='Datos (bidireccional: instrucciones y datos), direcciones (de la CPU a la memoria: dice qué posición) y control (lectura, escritura, reloj, interrupciones).', re=r'\bbus(es)?\b', i=True),
    dict(t='IP / PC e IR', que='IP o contador de programa: la dirección de la próxima instrucción. IR o registro de instrucción: la instrucción que se está decodificando.', re=r'\bIP\b|\bPC\b|\bIR\b|contador de programa|puntero de instrucci|registro de instrucci', i=False),
    dict(t='Registros del 8086', que='Generales AX, BX, CX, DX (con sus mitades AH/AL…); punteros e índices SI, DI, BP, SP; de segmento CS, DS, SS, ES; IP y banderas.', re=r'\b[ABCD]X\b|\b[ABCD][HL]\b|\b[CDSE]S\b|\b[SD]I\b|\bSP\b|\bBP\b', i=False),
    dict(t='Dirección efectiva', que='Dónde está el operando en memoria, según el modo de direccionamiento. En el 8086, la física es segmento × 16 + desplazamiento.', re=r'direcci[oó]n efectiva|direccionamiento', i=True),
    dict(t='Ciclo de instrucción', que='Búsqueda (IP al bus de direcciones, la instrucción al IR), decodificación, búsqueda de operandos, ejecución y escritura del resultado.', re=r'ciclo de instrucci|b[uú]squeda de la instrucci|decodificaci', i=True),
    dict(t='Pila', sig='stack', que='Zona de memoria LIFO apuntada por SS:SP. PUSH guarda, POP saca; CALL guarda el IP y RET lo recupera.', re=r'\bpila\b|stack|PUSH|CALL|\bRET\b', i=True),
    dict(t='Debug', que='Herramienta del DOS: A ensambla, U desensambla, D muestra la memoria, E la edita, R los registros, G ejecuta, T y P paso a paso, Q sale.', re=r'Debug', i=False),
    dict(t='Interrupción', que='Aviso que corta el programa: se guardan banderas, CS e IP, se busca la subrutina en la tabla de vectores (número × 4) y se vuelve con IRET.', re=r'interrupci|\bINT\b|IRET|IRQ|NMI', i=True),
    dict(t='DMA', sig='acceso directo a memoria', que='Un controlador mueve bloques entre el periférico y la memoria sin pasar por la CPU, que solo inicia y recibe el aviso final.', re=r'DMA|acceso directo a memoria', i=True),
    dict(t='Polling', sig='consulta o E/S programada', que='La CPU pregunta una y otra vez el estado del periférico y hace ella misma cada transferencia.', re=r'polling|pooling|consulta|programada', i=True),
    dict(t='Ancho de banda', sig='data rate', que='Información por segundo que pasa por un bus: ancho del bus de datos × transferencias por segundo (bytes/s).', re=r'ancho de banda', i=True),
]


# ───────────────────────── Quiz ─────────────────────────
def seccion(t, d, ps):
    return dict(titulo=t, descripcion=d, preguntas=ps)


def armar():
    p1 = [seccion(*s) for s in P1]
    p2 = [seccion(*s) for s in P2]
    base = dict(glosario=GLOSARIO)
    return {
        'aco-1er-parcial': dict(titulo='ACO · 1º parcial', descripcion='Sistemas numéricos, complementos, códigos, IEEE 754, álgebra de Boole y combinacionales: las preguntas de los cuestionarios del campus y de los parciales, con el porqué.', secciones=p1, **base),
        'aco-2do-parcial': dict(titulo='ACO · 2º parcial', descripcion='Secuenciales, memorias, arquitectura, instrucciones, ensamblador y E/S: las preguntas de los cuestionarios del campus y de los parciales, con el porqué.', secciones=p2, **base),
        'aco-final': dict(titulo='ACO · Final', descripcion='Las preguntas de los dos parciales juntas, para repasar toda la materia.', secciones=p1 + p2, **base),
    }


# ───────────────────────── PDF (formato de los otros bancos) ─────────────────────────
LETRAS = 'abcdefghijklmnop'


def sin_html(t):
    return html.unescape(re.sub(r'<[^>]+>', '', t))


def pregunta_html(p, n):
    if p.get('vf'): tipo = 'Verdadero o falso'
    else: tipo = {'varias': 'Varias respuestas', 'escribir': 'Completar'}.get(p['tipo'], 'Una respuesta')
    cuerpo = f'<div class="en">{p["en"]}</div>'
    if p.get('img'): cuerpo += f'<img class="fig" src="{p["img"]}" alt="">'
    if p['tipo'] == 'escribir':
        rc = 'La respuesta correcta es: ' + html.escape(p['resp'][0])
    else:
        varias_ = p['tipo'] == 'varias'
        cuerpo += f'<div class="sel">{"Seleccione una o más de una:" if varias_ else "Seleccione una:"}</div>'
        for i, (o, v) in enumerate(p['op']):
            marca = ('☑' if v else '☐') if varias_ else ('◉' if v else '○')
            letra = '' if p.get('vf') else f'{LETRAS[i]}. '
            cuerpo += f'<div class="op{" ok" if v else ""}"><span class="m">{marca}</span><span>{letra}{o}{" <span class=v>✓</span>" if v else ""}</span></div>'
        ok = [sin_html(o).strip().rstrip('.') or f'la opción {LETRAS[i]} (la figura marcada)' for i, (o, v) in enumerate(p['op']) if v]   # una opción que es solo una figura
        rc = html.escape(f'La respuesta correcta es: {ok[0]}' if len(ok) == 1 else 'Las respuestas correctas son: ' + '; '.join(ok))
    fuente = f'<div class="fte">{html.escape(p["fuente"])}</div>'
    return (f'<div class="q"><div class="lado"><b>Pregunta {n}</b><div class="tipo">{tipo}</div>{fuente}</div>'
            f'<div><div class="form">{cuerpo}</div><div class="rc">{rc}</div>'
            + (f'<div class="pq"><b class="t">Por qué:</b> {p["ex"]}</div>' if p['ex'] else '')
            + (f'<div class="ojo"><b>Ojo:</b> {p["mal"]}</div>' if p.get('mal') else '') + '</div></div>')


def documento(q, cual):
    import am1_final
    css = am1_final.CSS + """
    .lado .fte { font-size: 7pt; color: #475569; line-height: 1.3; }
    .qz-tabla table { border-collapse: collapse; margin: 4pt 0 6pt; font-size: 8.6pt; }
    .qz-tabla th, .qz-tabla td { border: 1px solid #94a3b8; padding: 1.5pt 5pt; text-align: center; }
    .qz-tabla th { background: #e2e8f0; }
    code { font-size: 8.6pt; }
    .op img, .en img:not(.fig) { display: block; max-width: 78%; max-height: 34mm; margin: 2pt 0 3pt; background: #fff; border: 1px solid #e2e8f0; border-radius: 4pt; }
    """
    todas = [p for s in q['secciones'] for p in s['preguntas']]
    campus = sum(1 for p in todas if p['fuente'] != PRAC)
    indice = ''.join(f'<div>{i} · {html.escape(s["titulo"])} <span style="color:#64748b">({len(s["preguntas"])})</span></div>' for i, s in enumerate(q['secciones'], 1))
    h = f"""<div class="cab"><small>Arquitectura de Computadoras · {cual}</small><h1>Banco de preguntas</h1>
      <p>Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué</p>
      <span class="chip">{len(todas)} preguntas</span><span class="chip">{campus} del campus y de parciales</span><span class="chip">{len(todas) - campus} de práctica</span></div>
    <div class="intro"><b class="t">Cómo usar este banco</b>
      <p>Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir. Al costado de cada una dice de dónde sale; las marcadas «Práctica» son ejercicios armados con el mismo estilo.</p>
      <p>Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.</p>
      <p class="tip">Tip: tapá las opciones en verde y respondé primero. Para practicar con corrección al instante, está el quiz en la página de la materia (pestaña Práctica).</p></div>
    <div class="indice"><b class="t">Temas</b>{indice}</div>"""
    n = 0
    for i, s in enumerate(q['secciones'], 1):
        h += f'<h2>{i} · {html.escape(s["titulo"])}</h2>'
        for p in s['preguntas']:
            n += 1
            h += pregunta_html(p, n)
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>', n


def chromium():
    c = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium')) if c and os.path.exists(c)), None)
    if not c:
        import glob
        c = next(iter(sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux/chrome'))), None)
    if not c: raise SystemExit('No encuentro Chromium (poné su ruta en la variable CHROMIUM).')
    return c


def html_a_pdf(doc, destino, pie, titulo):
    import pymupdf
    with tempfile.TemporaryDirectory() as tmp:
        # las figuras del quiz (quiz/img/...) se ven en el PDF con su ruta completa
        doc = doc.replace('src="quiz/', f'src="file://{RAIZ}/quiz/')
        h = os.path.join(tmp, 'doc.html'); open(h, 'w', encoding='utf-8').write(doc)
        crudo = os.path.join(tmp, 'doc.pdf')
        subprocess.run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
        d = pymupdf.open(crudo)
        for i, pag in enumerate(d):
            r = pag.rect
            pag.insert_text((40, r.height - 22), pie, fontsize=6.5, color=(.39, .45, .55))
            t = f'{i + 1} / {len(d)}'
            pag.insert_text((r.width - 40 - pymupdf.get_text_length(t, fontsize=6.5), r.height - 22), t, fontsize=6.5, color=(.39, .45, .55))
        d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        d.del_xml_metadata()
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        d.save(destino, garbage=4, deflate=True)
        return len(d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    comprobar()
    qs = armar()
    for nombre, q in qs.items():
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        total = sum(len(s['preguntas']) for s in q['secciones'])
        print(f'quiz/{nombre}.json', total, 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, carpeta in (('aco-1er-parcial', '1º parcial', 'p1'), ('aco-2do-parcial', '2º parcial', 'p2')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, carpeta, 'teorico', 'banco-de-preguntas.pdf')
            pags = html_a_pdf(doc, destino, f'Arquitectura de Computadoras · Banco de preguntas del {cual}', f'ACO · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    sys.path.insert(0, AQUI)
    main()
