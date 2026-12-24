#!/usr/bin/env python3
"""Algoritmos y Estructuras de Datos (6): los parciales «en papel».
  · Parcial 1 (Turno 4, 20/05/2023): se rindió en el aula virtual (un programa y las respuestas en casilleros). Se rehace
    la página como se ve ahí (el enunciado con sus colores y cada pregunta con su cuadro de respuesta), con la respuesta
    escrita a mano en cada cuadro, y atrás el programa completo.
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
# Se rindió en el aula virtual: se rehace la página tal como se ve ahí (el bloque «Información» con el enunciado y sus colores,
# y cada pregunta en su recuadro con «Respuesta:» y el cuadro a completar), sin los datos del intento ni la corrección.
CSS_AV = """
.av { font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 9.6pt; line-height: 1.45; color: #1d2125; }
.av .miga { font-size: 8.6pt; color: #0f6cbf; margin: 0 0 6pt; } .av .miga span { color: #1d2125; }
.av h1 { font-size: 15pt; font-weight: 600; margin: 0 0 2pt; } .av .fecha { font-size: 8.8pt; color: #555; margin-bottom: 10pt; }
.av .r { color: #ff0000; } .av .a { color: #0000ff; }
.av .que { margin: 0 0 12pt; break-inside: avoid; }
.av .info { border: .8pt solid #dee2e6; border-radius: 3pt; padding: 4pt 6pt; font-size: 7.2pt; color: #1d2125; margin-bottom: 8pt; }
.av .info b { font-size: 11pt; } .av .info div { margin-top: 3pt; }
.av .cont { padding: 0 10pt; }
.av .cont.inf { padding: 0 10pt; }
.av p { margin: 0 0 5pt; text-align: justify; } .av ol { margin: 2pt 0 4pt 16pt; padding: 0; } .av ul { margin: 2pt 0 5pt 14pt; padding: 0; } .av li { margin: 2pt 0; text-align: justify; }
.av .resp { display: flex; align-items: center; gap: 8pt; margin-top: 7pt; }
.av .caja { width: 150pt; height: 22pt; border: .8pt solid #8f959e; border-radius: 3pt; background: #fff; position: relative; }
.av .caja .mano { position: absolute; left: 8pt; top: 1pt; margin: 0; font-size: 17pt; line-height: 1; }
.av .opc { margin: 6pt 0 0; } .av .opc div { display: grid; grid-template-columns: 16pt 14pt 1fr; align-items: start; margin: 3pt 0; }
.av .radio { width: 9pt; height: 9pt; border: .8pt solid #6a737b; border-radius: 50%; margin-top: 2.5pt; position: relative; }
.av .radio.si::after { content: ''; position: absolute; left: 1.6pt; top: 1.6pt; width: 5.8pt; height: 5.8pt; border-radius: 50%; background: #1d4ed8; }
.av .subir { border: 1pt dashed #8f959e; border-radius: 3pt; padding: 8pt 10pt; margin-top: 7pt; background: #fff; }
.av .subir .mano { margin: 0; font-size: 15pt; }
.av .mano.it { margin: 6pt 0 0 2pt; font-size: 13.5pt; }
"""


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
    enun = ('<p>Desarrolle un programa completo en Python que permita generar una sucesión de <span class="r"><i>25000 números enteros aleatorios</i>, '
            '<i>usando como semilla del generador al <b>valor 7658</b> (es decir, <b>random.seed(7658)</b>)</i></span>. Los valores de cada uno de esos '
            '25000 números deben estar <span class="a"><i>entre -2500 y 45000 (incluidos ambos - <b>DEBE</b> usar <b>random.randint(-2500, 45000)</b> '
            'para generar cada uno de estos números)</i></span>.</p>'
            '<p class="r">A modo de elemento de control, y para que cada estudiante sepa si la secuencia que está generando es la correcta, indicamos aquí '
            'cuánto debe valer la suma de todos los números generados con el mecanismo indicado:</p>'
            '<ul><li class="r">Suma de todos los números generados: 529572772</li></ul>'
            '<p>A partir de esa sucesión, el programa debe:</p><ol>'
            '<li>Determinar <i class="r">cuántos</i> eran menores o iguales que -500; <i class="r">cuántos</i> eran mayores que -500 y menores que 27000, '
            'y <i class="r">cuántos</i> eran mayores o iguales que 27000 pero además eran divisibles por 10.</li>'
            '<li>Determinar el <i class="r">promedio</i> <i>entero</i> entre los números <i class="r">mayores a 0 y divisibles por 7 <b><u>o</u></b> por 8</i>. '
            'Aclaración: NO se pide el promedio redondeado, sino truncado, sin decimales.</li>'
            '<li>Determinar el <i class="r">mayor</i> entre todos los números generados que sean <i class="r">negativos divisibles por 4</i>.</li>'
            '<li>Determinar el <i class="r">porcentaje entero</i> que la cantidad de <i class="r">números menores que 5000</i> representa sobre la cantidad '
            'total de números. Aclaración: NO se pide el porcentaje redondeado, sino truncado, sin decimales. <i>Observación: en el cálculo de este '
            'porcentaje, haga primero la multiplicación que corresponda, y luego la división</i>.</li></ol>')
    preguntas = [
        (3, 'Informe aquí la cantidad de números <span class="r">menores o iguales que -500</span> pedida en la primera consigna del enunciado:'),
        (3, 'Informe aquí la cantidad de números <span class="r">mayores que -500 y menores que 27000</span> pedida en la primera consigna del enunciado:'),
        (3, 'Informe aquí la cantidad de números <span class="r">mayores o iguales que 27000 pero además divisibles por 10</span> pedida en la primera consigna del enunciado:'),
        (3, 'Informe aquí <span class="r">el promedio entero de los números <i>mayores a 0 y divisibles por 7 <b><u>o</u></b> por 8</i></span> pedida en la segunda consigna del enunciado:'),
        (4, 'Informe aquí <span class="r">el mayor de todos los números generados <i>negativos divisibles por 4</i></span> pedido en la tercera consigna del enunciado:'),
        (4, 'Informe aquí <span class="r">el <u>porcentaje entero</u> que la cantidad de números <i>menores que 5000</i> representa en el total de números</span>, pedido en la cuarta consigna del enunciado:'),
    ]
    info = lambda n, pts: (f'<div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Puntúa como {pts}</div></div>' if pts is not None else
                           f'<div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Sin calificar</div></div>')
    bloques = [f'<div class="que"><div class="info">Información</div><div class="cont inf">{enun}</div></div>']
    for k, ((pts, txt), v) in enumerate(zip(preguntas, val), 1):
        bloques.append(f'<div class="que">{info(k, pts)}<div class="cont"><p>{txt}</p>'
                       f'<div class="resp">Respuesta: <div class="caja"><div class="mano">{v}</div></div></div></div></div>')
    ops = ['Si bien es muy pero muy poco probable, podría ocurrir que para algún valor de semilla usado en random.seed() no exista el mayor pedido.',
           'El mayor será siempre el número 54999.', 'Si el mayor existe, entonces nunca saldrá repetido.', 'Si el mayor existe, entonces siempre saldrá repetido.']
    lista = ''.join(f'<div><span class="radio{" si" if i == 0 else ""}"></span><span>{"<span class=circ>a.</span>" if i == 0 else chr(97 + i) + "."}</span><span>{E(o)}</span></div>'
                    for i, o in enumerate(ops))
    bloques.append(f'<div class="que">{info(7, 1)}<div class="cont"><p>Suponga que se le ha pedido que desarrolle un programa que entre sus consignas solicite '
                   'encontrar el <i class="a">mayor</i> entre todos los números de una secuencia que <i class="a">sean impares</i>. Suponga también que la secuencia '
                   'consta de 15000 números y se genera aleatoriamente con valores entre 1 y 55000.</p>'
                   '<p>¿Cuál de las siguientes <i class="a">es válida</i> en relación a ese resultado, en el contexto de este supuesto?</p>'
                   f'<div class="opc">{lista}</div>'
                   '<div class="mano it">puede que no salga ningún impar → el mayor no existiría (por eso arranca en None)</div></div></div>')
    bloques.append(f'<div class="que">{info(8, None)}<div class="cont"><p>Suba a continuación el archivo con extensión <b class="r">.py</b> con el código fuente '
                   'del programa que ha desarrollado.</p><div class="subir"><div class="mano">parcial1.py <span class="atras">(sigue atrás)</span></div></div></div></div>')
    pagina = ('<div class="av"><div class="miga">Página Principal / Mis cursos / AED (2023) / Ficha 09 / <span>Parcial 1 [Turno 4]</span></div>'
              '<h1>Parcial 1 [Turno 4]</h1><div class="fecha">Aula virtual · sábado 20 de mayo de 2023</div>' + ''.join(bloques) + '</div>')
    cod = open(prog, encoding='utf-8').read()
    dev = ('<div class="dev" style="break-before:page"><div class="devcab"><b>Desarrollo</b><span>Parcial 1 [Turno 4] · 20/05/2023</span></div>'
           '<div class="filas"><div class="fila"><div class="n">8</div><div class="pt">—</div><div class="c">'
           '<h3 style="margin-top:0">parcial1.py</h3>'
           f'<pre class="cod">{E(cod)}</pre><h3>Lo que muestra al ejecutarlo</h3><pre class="cod salida">{E(salida)}</pre></div></div></div></div>')
    destino = os.path.join(MAT, 'p1', 'parciales', 'parcial-1-2023-turno-4-resuelto.pdf')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    crudo = os.path.join(tmp, 'p1.pdf')
    SP.a_pdf(pagina + dev, crudo, chromium, CSS + CSS_AV)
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
