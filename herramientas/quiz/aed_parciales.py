#!/usr/bin/env python3
"""Algoritmos y Estructuras de Datos (6): los parciales «en papel».
  · Parcial 1 (Turno 4, 20/05/2023): se rindió en el aula virtual (un programa y las respuestas en casilleros). Va la
    hoja pasada en limpio, con las respuestas escritas a mano en cada casillero, y atrás el programa completo.
  · Parcial 3 (Turno 2, 16/09/2023): la hoja de la cátedra (herramientas/quiz/fuentes/aed/, sin metadatos) en blanco,
    la misma con las marcas a mano (ingles_papel.py + anotar.py) y atrás el proyecto de dos módulos.
Cada programa está en herramientas/quiz/aed_soluciones/ y se corre acá: los números de la hoja salen de esa corrida.
Salida: material/algoritmos-y-estructuras-de-datos/p1/parciales/… y p3/parciales/…
Necesita Chromium (el de Playwright) y pymupdf. Desde la raíz:  python3 herramientas/quiz/aed_parciales.py
"""
import html, io, os, runpy, sys, tempfile, contextlib

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ingles_papel as IP          # noqa: E402
import ssl_papel as SP             # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
SOL = os.path.join(AQUI, 'aed_soluciones')
MAT = os.path.join(RAIZ, 'material', 'algoritmos-y-estructuras-de-datos')
E = lambda s: html.escape(s, quote=False)


def correr(ruta, entrada=''):
    """corre un programa de aed_soluciones y devuelve lo que muestra"""
    sys.stdin = io.StringIO(entrada)
    out = io.StringIO()
    viejo = os.getcwd(); os.chdir(os.path.dirname(ruta)); sys.path.insert(0, os.path.dirname(ruta))
    try:
        with contextlib.redirect_stdout(out):
            runpy.run_path(ruta, run_name='__main__')
    finally:
        os.chdir(viejo); sys.path.pop(0); sys.stdin = sys.__stdin__
    return out.getvalue()


CSS = """
.enun { border: .7pt solid #000; padding: 6pt 8pt; margin: 4pt 0 8pt; font-size: 10.4pt; }
.enun p { margin: 0 0 4pt; } .enun ol { margin: 2pt 0 2pt 16pt; padding: 0; } .enun li { margin: 2pt 0; }
table.cons td.r { width: 33%; }
.caja { border: .8pt solid #555; border-radius: 2pt; min-height: 20pt; padding: 1pt 6pt; background: #fff; }
.caja .mano { margin: 0; font-size: 16pt; }
.ops div { margin: 2pt 0; } .ops .l { display: inline-block; width: 14pt; }
pre.cod { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.4pt; line-height: 1.32; margin: 4pt 0; white-space: pre-wrap; }
.salida { background: #f5f5f4; border: .6pt solid #999; padding: 4pt 7pt; }
.dev h3 { font-size: 10.5pt; margin: 8pt 0 2pt; }
"""


def cabecera(titulo, turno, fecha):
    return (f'<div class="cab"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>Ing. en Sistemas de Información</div>'
            f'<div class="tit"><div class="t1">{titulo}</div><div class="t2">ALGORITMOS Y ESTRUCTURAS DE DATOS</div><div class="t3">{turno}</div></div>'
            f'<div class="datos">Nota: ……… (………………)<br>Curso: 1K…… Fecha: {fecha}<br>Docente: ………………………</div></div>'
            '<div class="alu"><span>Apellido y Nombres: …………………………………………………………</span><span>Legajo: ………………</span></div>')


# ───────── Parcial 1 ─────────
def parcial1(tmp, chromium):
    prog = os.path.join(SOL, 'parcial1.py')
    salida = correr(prog)
    r = {}
    for linea in salida.splitlines():
        clave, _, valor = linea.rpartition(':')
        r[clave.strip()] = valor.strip()
    assert r['Control - suma de los números generados'] == '529572772', 'la sucesión no es la del enunciado'
    val = [r['1. Menores o iguales que -500'], r['Mayores que -500 y menores que 27000'], r['Mayores o iguales que 27000 y divisibles por 10'],
           r['2. Promedio entero de los > 0 divisibles por 7 o por 8'], r['3. Mayor de los negativos divisibles por 4'],
           r['4. Porcentaje entero de los menores que 5000']]
    assert val == ['1074', '14516', '965', '22575', '-20', '16'], val          # lo que dio por correcto el campus
    m = lambda t: f'<mark>{t}</mark>'
    enun = ('<div class="enun"><p>Desarrolle un programa completo en Python que permita generar una sucesión de '
            f'{m("25000 números enteros aleatorios")}, usando como semilla del generador al valor 7658 (es decir, <code>random.seed(7658)</code>). '
            'Los valores de cada uno de esos 25000 números deben estar entre −2500 y 45000 (incluidos ambos: DEBE usar <code>random.randint(-2500, 45000)</code> para generar cada uno).</p>'
            '<p>A modo de control, la suma de todos los números generados con ese mecanismo debe ser: <b>529572772</b>.</p>'
            '<p>A partir de esa sucesión, el programa debe:</p><ol>'
            f'<li>Determinar {m("cuántos")} eran menores o iguales que −500; cuántos eran mayores que −500 y menores que 27000, y cuántos eran mayores o iguales que 27000 pero además eran divisibles por 10.</li>'
            f'<li>Determinar el {m("promedio entero")} entre los números mayores a 0 y divisibles por 7 o por 8. Aclaración: NO se pide el promedio redondeado, sino truncado, sin decimales.</li>'
            f'<li>Determinar el {m("mayor")} entre todos los números generados que sean negativos divisibles por 4.</li>'
            f'<li>Determinar el {m("porcentaje entero")} que la cantidad de números menores que 5000 representa sobre la cantidad total de números. '
            'Aclaración: NO se pide el porcentaje redondeado, sino truncado. Haga primero la multiplicación que corresponda, y luego la división.</li></ol></div>')
    preguntas = [
        ('1', '3', 'Informe la cantidad de números menores o iguales que −500 (consigna 1).', val[0]),
        ('2', '3', 'Informe la cantidad de números mayores que −500 y menores que 27000 (consigna 1).', val[1]),
        ('3', '3', 'Informe la cantidad de números mayores o iguales que 27000 pero además divisibles por 10 (consigna 1).', val[2]),
        ('4', '3', 'Informe el promedio entero de los números mayores a 0 y divisibles por 7 o por 8 (consigna 2).', val[3]),
        ('5', '4', 'Informe el mayor de todos los números generados negativos divisibles por 4 (consigna 3).', val[4]),
        ('6', '4', 'Informe el porcentaje entero que la cantidad de números menores que 5000 representa en el total (consigna 4).', val[5]),
    ]
    filas = ''.join(f'<tr><td class="n">{n}</td><td class="pt">{pt}</td><td>{E(t)}</td><td class="r"><div class="caja"><div class="mano">{v}</div></div></td></tr>'
                    for n, pt, t, v in preguntas)
    ops = ['Si bien es muy pero muy poco probable, podría ocurrir que para algún valor de semilla usado en random.seed() no exista el mayor pedido.',
           'El mayor será siempre el número 54999.', 'Si el mayor existe, entonces nunca saldrá repetido.', 'Si el mayor existe, entonces siempre saldrá repetido.']
    lista = ''.join(f'<div><span class="l">{"<span class=circ>a.</span>" if i == 0 else chr(97 + i) + "."}</span>{E(o)}</div>' for i, o in enumerate(ops))
    filas += ('<tr><td class="n">7</td><td class="pt">1</td><td colspan="2">Suponga que se le pide un programa que, entre sus consignas, encuentre el '
              '<mark>mayor de los números impares</mark> de una secuencia de 15000 números generados al azar entre 1 y 55000. '
              f'¿Cuál de las siguientes es válida en relación a ese resultado?<div class="ops">{lista}</div>'
              '<div class="mano it">puede que no salga ningún impar → el mayor no existiría (por eso arranca en None)</div></td></tr>')
    filas += ('<tr><td class="n">8</td><td class="pt">—</td><td colspan="2">Suba a continuación el archivo con extensión .py con el código fuente del programa que ha desarrollado.'
              '<div class="mano it">parcial1.py <span class="atras">(sigue atrás)</span></div></td></tr>')
    hoja = (cabecera('Primera Evaluación Parcial', 'EN EL AULA VIRTUAL · TURNO 4', '20/05/2023') + enun +
            f'<table class="cons">{filas}</table><div class="pie2"><span>↑ La segunda columna indica el puntaje de cada pregunta.</span><span>Ciclo lectivo: 2023</span></div>')
    cod = open(prog, encoding='utf-8').read()
    dev = ('<div class="dev" style="break-before:page"><div class="devcab"><b>Desarrollo</b><span>Primera Evaluación Parcial · Turno 4 · 20/05/2023</span></div>'
           '<div class="filas"><div class="fila"><div class="n">8</div><div class="pt">—</div><div class="c">'
           '<h3 style="margin-top:0">parcial1.py</h3>'
           f'<pre class="cod">{E(cod)}</pre><h3>Lo que muestra al ejecutarlo</h3><pre class="cod salida">{E(salida)}</pre></div></div></div></div>')
    destino = os.path.join(MAT, 'p1', 'parciales', 'parcial-1-2023-turno-4-resuelto.pdf')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    crudo = os.path.join(tmp, 'p1.pdf')
    SP.a_pdf(hoja + dev, crudo, chromium, CSS)
    guardar(crudo, destino, 'AED · Parcial 1 · 2023 · Turno 4 (resuelto)')


# ───────── Parcial 3 ─────────
PLAN_P3 = [
    (0, 'resalta', 'al menos dos módulos', ''), (0, 'resalta', 'menú de opciones', ''), (0, 'resalta', '__name__', ''),
    (0, 'resalta', 'arreglo de objetos de tipo Ticket', ''), (0, 'resalta', 'ordenados por código de vuelo de menor a mayor', ''),
    (0, 'resalta', '20 acumuladores', ''), (0, 'resalta', 'detener en ese momento la búsqueda', ''),
    (0, 'der', 'combine ambas técnicas en la carga de un registro).', 'n validado (> 0); todo al azar: cargar()'),
    (0, 'der', 'línea (no más de una línea por ticket en la pantalla).', 'selección directa por código y filtro'),
    (0, 'der', 'más de un registro con el mismo código).', 'return en el primero; si no, None'),
    (0, 'abajo', 'incluyendo dos o más módulos.',
     '<b>ticket.py:</b> class Ticket, cargar(), ordenar_por_codigo(), acumular_por_pais(), buscar_pasajero() · '
     '<b>principal.py:</b> menú y una función por opción, con if __name__ == \'__main__\'.<br>'
     '<b>c)</b> ac = 20 * [0] → ac[t.pais − 1] += t.importe; se muestran los países con ac[i] &gt; t '
     '<span style="color:#475569">(el código, atrás)</span>', dict(w=500)),
]


def parcial3(tmp, chromium):
    import pymupdf
    carpeta = os.path.join(SOL, 'parcial3')
    # una prueba con datos fijos: que el menú ande de punta a punta (8 tickets al azar con semilla fija)
    import random
    random.seed(3)
    prueba = correr(os.path.join(carpeta, 'principal.py'), '1\n0\n8\n2\n250\n3\n1500000\n4\n123\n5\n')
    assert 'Se cargaron 8 tickets.' in prueba and 'No existe un ticket de ese pasajero.' in prueba, prueba
    src = pymupdf.open(os.path.join(AQUI, 'fuentes', 'aed', 'parcial-3-2023-t2.pdf'))
    por_hoja = IP.marcas(src, PLAN_P3)
    atras = [m['_atras'] for l_ in por_hoja.values() for m in l_ if '_atras' in m]
    if atras: raise SystemExit(f'no entra a mano: {atras}')
    anotada = os.path.join(tmp, 'p3-anotada.pdf')
    A.anotar_pdf(src, {n: [m for m in l_ if 'fijo' in m or 'm' in m or set(m) <= {'libres'}] for n, l_ in por_hoja.items()}, anotada, 'AED · Parcial 3 · 2023 · Turno 2')
    t = open(os.path.join(carpeta, 'ticket.py'), encoding='utf-8').read()
    p = open(os.path.join(carpeta, 'principal.py'), encoding='utf-8').read()
    dev = ('<div class="dev"><div class="devcab"><b>Desarrollo</b><span>Examen Parcial 3 · Turno 2 · 16/09/2023</span></div>'
           '<div class="filas">'
           f'<div class="fila"><div class="n">1</div><div class="pt">ticket.py</div><div class="c"><pre class="cod">{E(t)}</pre></div></div>'
           f'<div class="fila" style="break-before:page"><div class="n">2</div><div class="pt">principal.py</div><div class="c"><pre class="cod">{E(p)}</pre></div></div>'
           '</div></div>')
    crudo = os.path.join(tmp, 'p3-dev.pdf')
    SP.a_pdf(dev, crudo, chromium, CSS)
    out = pymupdf.open()
    out.insert_pdf(src); out.insert_pdf(pymupdf.open(anotada)); out.insert_pdf(pymupdf.open(crudo))
    destino = os.path.join(MAT, 'p3', 'parciales', 'parcial-3-2023-turno-2-resuelto.pdf')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    tmp_pdf = os.path.join(tmp, 'p3.pdf'); out.save(tmp_pdf)
    guardar(tmp_pdf, destino, 'AED · Parcial 3 · 2023 · Turno 2 (resuelto)')


def guardar(crudo, destino, titulo):
    import pymupdf
    d = pymupdf.open(crudo)
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    d.save(destino + '.tmp', garbage=4, deflate=True)
    n = len(d); d.close()
    os.replace(destino + '.tmp', destino)
    print(os.path.relpath(destino, RAIZ), n, 'hojas')


def main():
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        parcial1(tmp, chromium)
        parcial3(tmp, chromium)


if __name__ == '__main__':
    main()
