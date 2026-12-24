#!/usr/bin/env python3
"""Algoritmos y Estructuras de Datos (6): parciales de otros años, «en papel» y resueltos.
  · 3º parcial 2022 (turno 3) y 4º parcial 2019 (turnos 1 y 3) y 2022 (turnos 1, 2 y 3).
  · 2º parcial 2023: de los cinco turnos quedaron los programas de la cátedra (fuentes/aed/guias-2023/Parciales 2023/),
    no las hojas; el PDF dice qué calcula cada resultado, el programa y lo que da con el entrada.txt de la cátedra.
La hoja de cada uno está pasada en limpio en herramientas/quiz/fuentes/aed/anteriores.json (el texto de la cátedra con su
formato: negrita, cursiva, rojo, subrayado; las erratas, corregidas). Encima va resuelta a mano (resaltador en lo que pide
cada ítem y una nota debajo) y atrás, el desarrollo: los dos módulos y una corrida con datos al azar de semilla fija.
Los programas están en herramientas/quiz/aed_soluciones/anteriores/ y se corren acá.
Salida: material/algoritmos-y-estructuras-de-datos/p3/parciales/… y p4/parciales/…
Desde la raíz:  python3 herramientas/quiz/aed_anteriores.py
"""
import builtins, contextlib, html, io, json, os, random, runpy, shutil, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A       # noqa: E402
import ssl_papel as SP   # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
SOL = os.path.join(AQUI, 'aed_soluciones', 'anteriores')
MAT = os.path.join(RAIZ, 'material', 'algoritmos-y-estructuras-de-datos')
HOJAS = json.load(open(os.path.join(AQUI, 'fuentes', 'aed', 'anteriores.json'), encoding='utf-8'))
E = lambda s: html.escape(s, quote=False)

# por examen: módulo del registro, resaltados, nota general, una nota por ítem del enunciado y la corrida de prueba
PLAN = {
    'p3-2022-t3': dict(
        parte='p3', archivo='parcial-3-2022-turno-3-resuelto', modulo='error', items='{}.', semilla=7,
        resalta=['menú de opciones', 'errores en un arreglo de registros', 'como mínimo dos módulos', 'entre 1000 y 5000',
                 'ordenados de menor a mayor por código de error', 'cantidad de errores mostrados', '24 contadores',
                 'la hora en la que se produjo la mayor cantidad de errores', 'detener la búsqueda'],
        general='error.py: class Error y sus funciones · principal.py: menú, una función por opción y if __name__ == \'__main__\'',
        notas=['n validado (&gt; 0) · generar_error(): todo al azar, código = randint(1000, 5000)',
               'ordenar_por_codigo() (selección directa) y después el filtro s1 &lt;= segundos &lt;= s2, contando',
               'conteo = 24 * [0] → conteo[e.hora] += 1 · hora_mayor() recorre el vector',
               'buscar(): return en el primero que coincide; si no hay, None'],
        entradas=['2', '1', '-3', '10', '2', '600', '2400', '3', '4', '2', 'Servicio caído', '4', '4', 'Timeout', '5']),
    'p4-2019-t1': dict(
        parte='p4', archivo='parcial-4-2019-turno-1-resuelto', modulo='medicamento', items='{}-', semilla=4,
        resalta=['un registro por línea.', 'cuyo tipo sea 0 o 1', 'menor a un valor', 'Mostrar el archivo creado en el punto 3',
                 'sea igual a', '25 * 10 = 250 contadores en una matriz de conteo', 'resultados diferentes de 0'],
        general='medicamento.py: class Medicamento y funciones · principal.py: el menú',
        notas=['add_in_order(): búsqueda binaria del lugar y v[pos:pos] = [med] · n &gt; 0, todo al azar',
               'for med in v: print(to_string(med))',
               'pickle.dump() de los de tipo en (0, 1) y precio &lt; x',
               'tam = getsize(fd) · while m.tell() &lt; tam: pickle.load(m)',
               'buscar_nombre(): return en el primero que coincide; si no, None',
               'mc = [[0] * 10 for f in range(25)] → mc[tipo][presentación] += 1'],
        entradas=['4', '1', '0', '12', '2', '3', '15000', '4', '5', 'Omeprazol', '5', 'Aspirina', '6', '7']),
    'p4-2019-t3': dict(
        parte='p4', archivo='parcial-4-2019-turno-3-resuelto', modulo='articulo', items='{}-', semilla=7,
        resalta=['un registro por línea.', 'mayor al precio promedio de todo el arreglo', 'Mostrar el archivo creado en el punto 3',
                 'sea igual a', '20 * 30 = 600 contadores en una matriz de conteo', 'resultados diferentes de 0'],
        general='articulo.py: class Articulo y funciones · principal.py: el menú',
        notas=['add_in_order(): búsqueda binaria del lugar y v[pos:pos] = [art] · n &gt; 0, todo al azar',
               'for art in v: print(to_string(art))',
               'primero el promedio de todo el arreglo; después pickle.dump() de los más caros',
               'tam = getsize(fd) · while m.tell() &lt; tam: pickle.load(m)',
               'buscar_nombre(): return en el primero que coincide; si no, None',
               'mc = [[0] * 30 for f in range(20)] → mc[país][tipo] += 1'],
        entradas=['1', '10', '2', '3', '4', '5', 'Pelota', '6', '7']),
    'p4-2022-t1': dict(
        parte='p4', archivo='parcial-4-2022-turno-1-resuelto', modulo='consumo', items='{}.', semilla=5,
        resalta=['se mantenga ordenado por', 'reemplazando el', 'monto total acumulado por hora del día y por tipo de consumo',
                 'entre las 0 y las 12 hs', 'realizados por el número de teléfono', 'cantidad de registros que se mostraron'],
        general='consumo.py: class Consumo, TIPOS y funciones · principal.py: menú y if __name__ == \'__main__\'',
        notas=['add_in_order() con búsqueda binaria por teléfono (cadena) · n &gt; 0, todo al azar',
               "TIPOS = ('SMS', 'Llamada', 'Uso de datos') → TIPOS[c.tipo − 1]",
               'ma = [[0] * 3 for f in range(24)] → ma[hora][tipo − 1] += monto · se muestran las horas 0 a 11',
               'pickle.dump() de los del teléfono t con tipo en (1, 2)',
               'while m.tell() &lt; tam: pickle.load(m), contando · al final, la cantidad'],
        entradas=['5', '1', '15', '2', '3', '4', '3511000010', '5', '6']),
    'p4-2022-t2': dict(
        parte='p4', archivo='parcial-4-2022-turno-2-resuelto', modulo='vehiculo', items='{}.', semilla=7,
        resalta=['ordenado por', 'reemplazando el', 'Opción ecológica!', 'vehículos medianos o grandes',
                 'costo promedio de alquiler'],
        general='vehiculo.py: class Vehiculo, TAMANIOS, MOTORES y funciones · principal.py: menú y __name__',
        notas=['add_in_order() con búsqueda binaria por identificador · n &gt; 0, todo al azar',
               'TAMANIOS[ve.tamanio − 1] y MOTORES[ve.motor] en to_string()',
               'buscar(): binaria (el arreglo ya está ordenado) · motor en (2, 3, 4) → «Opción ecológica!»',
               'pickle.dump() de los de tamaño 3 o 4',
               'while m.tell() &lt; tam: pickle.load(m) · suma y cuenta los de motor 3 → promedio'],
        entradas=['1', '10', '2', '3', '2182', '3', '0', '4', '5', '6']),
    'p4-2022-t3': dict(
        parte='p4', archivo='parcial-4-2022-turno-3-resuelto', modulo='estudiante', items='{}.', semilla=7,
        resalta=['se mantenga ordenado por', '“1KX”', 'cuántos alumnos rinden por curso y por aula', 'mayores o iguales a 545',
                 'al menos, 10 cuestionarios', 'promedio de cuestionarios aprobados'],
        general='estudiante.py: class Estudiante y funciones · principal.py: menú y __name__',
        notas=['add_in_order() con búsqueda binaria por legajo · n &gt; 0, todo al azar',
               "en to_string(): 'Curso: 1K' + str(e.curso)",
               'mc = [[0] * 16 for f in range(17)] → mc[curso − 1][aula − 540] += 1 · se muestran las columnas 5 a 15',
               'pickle.dump() de los que tienen cuestionarios &gt;= 10',
               'while m.tell() &lt; tam: pickle.load(m) · acumula y cuenta → promedio'],
        entradas=['1', '12', '2', '3', '4', '5', '6']),
}

CSS = """
@page { margin: 9mm 13mm 9mm; }
.hoja { font-size: 10.2pt; line-height: 1.24; min-height: 276mm; display: flex; flex-direction: column; }
.hcab { display: grid; grid-template-columns: 27% 46% 27%; align-items: end; margin-bottom: 5pt; }
.hcab .uni { text-align: center; font-size: 6.3pt; line-height: 1.25; color: #222; }
.hcab .uni img { width: 17pt; display: block; margin: 0 auto 2pt; }
.hcab .tt { text-align: center; } .hcab .t1 { font-size: 15.5pt; font-weight: 700; } .hcab .t2 { font-size: 14.5pt; margin-top: 2pt; }
.hcab .fe { text-align: right; font-size: 11.5pt; padding-bottom: 2pt; }
.hoja .turno { font-size: 13pt; margin: 6pt 0 4pt; }
.hoja h5 { font-family: Cambria, 'Times New Roman', serif; font-size: 12pt; margin: 6pt 0 2pt; font-weight: 700; }
.hoja .r { color: #e00000; } .hoja .a { color: #1f3fd6; }
.hoja p { margin: 0 0 4pt; text-align: justify; }
.hoja .it { display: grid; grid-template-columns: 17pt 1fr; margin: 0 0 3pt; }
.hoja .it > .nu { text-align: left; } .hoja .it > div { text-align: justify; min-width: 0; }
.hoja .it.cri { grid-template-columns: 18pt 1fr; margin-left: 16pt; font-size: 10.6pt; margin-bottom: 1pt; }
.hoja .it.cri .nu { font-weight: 700; font-size: 9.5pt; padding-top: 1pt; }
.hoja p.cri { margin-left: 16pt; font-size: 10.6pt; }
.hoja .mano.it, .hoja .mano.gen { display: block; margin: 0 0 1pt 2pt; font-size: 12.5pt; line-height: 1.05; }
.hpie { margin-top: auto; padding-top: 6pt; display: flex; justify-content: space-between; align-items: flex-end; font-size: 9.5pt; }
.hpie small { display: block; font-size: 5.5pt; }
pre.cod { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.1pt; line-height: 1.3; margin: 3pt 0; white-space: pre-wrap; }
.salida { background: #f5f5f4; border: .6pt solid #999; padding: 4pt 7pt; }
.dev h3 { font-size: 10.5pt; margin: 2pt 0 2pt; }
"""


def correr(carpeta, modulo, entradas, semilla):
    """corre principal.py en una carpeta temporal (por los .dat), mostrando lo que se tipea"""
    tmp = tempfile.mkdtemp()
    for a in os.listdir(carpeta):
        if a.endswith('.py'): shutil.copy(os.path.join(carpeta, a), tmp)
    datos = iter(entradas); out = io.StringIO()

    def inp(p=''):
        v = next(datos); print(p + v); return v
    viejo = os.getcwd(); os.chdir(tmp); sys.path.insert(0, tmp); orig = builtins.input; builtins.input = inp
    random.seed(semilla)
    try:
        with contextlib.redirect_stdout(out):
            runpy.run_path(os.path.join(tmp, 'principal.py'), run_name='__main__')
        assert next(datos, None) is None, 'sobraron entradas'
    finally:
        builtins.input = orig; os.chdir(viejo); sys.path.pop(0); sys.modules.pop(modulo, None); shutil.rmtree(tmp)
    s = out.getvalue()
    # el menú, una sola vez (las otras veces se ve solo la opción elegida)
    i = s.find('1. '); j = s.find('Opción:', i)
    menu = s[i:j]
    return s[:j] + s[j:].replace(menu, '').replace('\n\n\nOpción', '\n\nOpción').strip() + '\n'


def hoja(clave, x, plan):
    escudo = SP.escudo_uri()
    partes = [f'<div class="hcab"><div class="uni"><img src="{escudo}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
              f'Ing. en Sistemas de Información</div><div class="tt"><div class="t1">{x["titulo"]}</div><div class="t2">Algoritmos y Estructuras de Datos</div></div>'
              f'<div class="fe">Fecha: {x["fecha"]}</div></div>']
    usadas = set()
    marcar = lambda h: resaltar_y_contar(h, plan['resalta'], usadas)
    n_item, en_criterios, general_puesta = 0, False, False
    bloques = x['bloques']
    for k, b in enumerate(bloques):
        tipo, h = b[0], b[1]
        if tipo == 'turno':
            partes.append(f'<div class="turno">{h}</div>')
        elif tipo == 'h':
            en_criterios = 'Criterios' in h
            partes.append(f'<h5>{h}</h5>')
        elif tipo == 'p':
            cls = ' class="cri"' if en_criterios else ''
            partes.append(f'<p{cls}>{h if en_criterios else marcar(h)}</p>')
            sig = bloques[k + 1][0] if k + 1 < len(bloques) else ''
            if not general_puesta and not en_criterios and sig == 'h' and 'Consignas' in ''.join(bb[1] for bb in bloques[:k]):
                partes.append(f'<div class="mano gen">{plan["general"]}</div>'); general_puesta = True
            elif not general_puesta and not en_criterios and sig in ('li', 'let') and 'Consignas' not in ''.join(bb[1] for bb in bloques):
                partes.append(f'<div class="mano gen">{plan["general"]}</div>'); general_puesta = True
        elif tipo in ('li', 'let') and not en_criterios:
            n_item += 1
            etiqueta = plan['items'].format(b[2] if tipo == 'li' else b[2])
            partes.append(f'<div class="it"><span class="nu">{etiqueta}</span><div>{marcar(h)}'
                          f'<div class="mano it">{plan["notas"][n_item - 1]}</div></div></div>')
        elif tipo == 'let':
            partes.append(f'<div class="it cri"><span class="nu">{b[2]}.)</span><div>{h}</div></div>')
        elif tipo == 'bul':
            partes.append(f'<div class="it cri"><span class="nu">•</span><div>{h}</div></div>')
    faltan = [f for f in plan['resalta'] if f not in usadas]
    assert not faltan, (clave, faltan)
    assert n_item == len(plan['notas']), (clave, n_item)
    partes.append(f'<div class="hpie"><div>Ciclo lectivo: {x["ciclo"]}<small>F0026-W-201102</small></div><div>Hoja: 1 de 1</div></div>')
    return '<div class="hoja">' + ''.join(partes) + '</div>'


def resaltar_y_contar(h, frases, usadas):
    for f in frases:
        if f not in usadas and f in h:
            h = h.replace(f, f'<mark>{f}</mark>', 1); usadas.add(f)
    return h


def desarrollo(clave, x, plan, salida):
    carpeta = os.path.join(SOL, clave)
    reg = open(os.path.join(carpeta, plan['modulo'] + '.py'), encoding='utf-8').read()
    pri = open(os.path.join(carpeta, 'principal.py'), encoding='utf-8').read()
    turno = next(b[1] for b in x['bloques'] if b[0] == 'turno')
    turno = html.unescape(__import__('re').sub('<[^>]+>', '', turno)).strip()
    cab = f'{x["titulo"].title().replace("Examen", "Examen")} · {turno} · {x["fecha"]}'
    return ('<div class="dev"><div class="devcab"><b>Desarrollo</b><span>' + E(cab) + '</span></div><div class="filas">'
            f'<div class="fila"><div class="n">1</div><div class="pt">{plan["modulo"]}.py</div><div class="c"><pre class="cod">{E(reg)}</pre></div></div>'
            f'<div class="fila" style="break-before:page"><div class="n">2</div><div class="pt">principal.py</div><div class="c"><pre class="cod">{E(pri)}</pre></div></div>'
            f'<div class="fila" style="break-before:page"><div class="n">3</div><div class="pt">prueba</div><div class="c">'
            '<h3>Una corrida con datos al azar</h3>'
            f'<pre class="cod salida">{E(salida)}</pre></div></div></div></div>')


def armar(clave, ch, tmp):
    import pymupdf
    x, plan = HOJAS[clave], PLAN[clave]
    salida = correr(os.path.join(SOL, clave), plan['modulo'], plan['entradas'], plan['semilla'])
    h1 = os.path.join(tmp, clave + '-hoja.pdf'); h2 = os.path.join(tmp, clave + '-dev.pdf')
    SP.a_pdf(hoja(clave, x, plan), h1, ch, CSS)
    SP.a_pdf(desarrollo(clave, x, plan, salida), h2, ch, CSS)
    d1 = pymupdf.open(h1)
    assert len(d1) == 1, f'{clave}: la hoja ocupa {len(d1)} páginas'
    out = pymupdf.open(); out.insert_pdf(d1); out.insert_pdf(pymupdf.open(h2))
    turno = next(b[1] for b in x['bloques'] if b[0] == 'turno')
    titulo = f'AED · {x["titulo"].title()} · {x["fecha"]} · {html.unescape(__import__("re").sub("<[^>]+>", "", turno)).strip()} (resuelto)'
    out.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    out.del_xml_metadata()
    destino = os.path.join(MAT, plan['parte'], 'parciales', plan['archivo'] + '.pdf')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    out.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(out), 'hojas')


# ───────── 2º parcial 2023: los cinco turnos ─────────
P2 = os.path.join(AQUI, 'fuentes', 'aed', 'guias-2023', 'Parciales 2023', 'Parcial 2')
TURNOS_P2 = {
    1: ['Cantidad de palabras de exactamente 6 caracteres que tienen al menos un dígito y una o dos vocales.',
        'Promedio entero de caracteres de las palabras que tienen exactamente una «r» y al menos dos «e».',
        'Cantidad de palabras que empiezan y terminan con vocal, pero no con la misma vocal.',
        'Cantidad de palabras que contienen la expresión «fi» y además alguna «n» o alguna «t».'],
    2: ['Cantidad de palabras con un dígito en la segunda o en la tercera posición y al menos dos consonantes de la cuarta posición en adelante.',
        'Porcentaje entero de palabras que tienen alguna vocal y terminan con un dígito, sobre el total de palabras del texto.',
        'Cantidad de palabras de 4 o más caracteres cuyas tres primeras letras son vocales.',
        'Cantidad de palabras que contienen la expresión «de» y, después de ella, alguna «t».'],
    3: ['Cantidad de palabras con exactamente un dígito y todas las demás letras en minúscula.',
        'Longitud de la palabra más corta entre las que tienen algún dígito.',
        'Cantidad de palabras con exactamente dos «n» y alguna «a» entre las cuatro primeras posiciones.',
        'Cantidad de palabras que contienen la expresión «se» y terminan con una consonante.'],
    4: ['Cantidad de palabras con exactamente dos dígitos, en la segunda y en la cuarta posición, y todas las demás letras en mayúscula.',
        'Longitud de la palabra más corta entre las que empiezan con «t».',
        'Cantidad de palabras formadas solo por vocales que no sean la «u».',
        'Cantidad de palabras que contienen la expresión «di» pero no empiezan con «di».'],
    5: ['Cantidad de palabras de más de dos caracteres que empiezan con dos letras y siguen solo con dígitos pares.',
        'Longitud de la palabra más corta entre las que tienen más de tres caracteres.',
        'Porcentaje entero de palabras con más vocales que consonantes, sobre el total de palabras del texto.',
        'Cantidad de palabras que contienen la expresión «tu» y no tienen ninguna «b» ni dígitos pares.'],
}
CSS_P2 = """
@page { size: A4; margin: 15mm 15mm 16mm; }
body { font-family: Carlito, Calibri, 'DejaVu Sans', sans-serif; font-size: 10.8pt; line-height: 1.36; color: #111; margin: 0; }
h1 { font-size: 17pt; margin: 0 0 2pt; } .sub { color: #555; font-size: 10pt; margin-bottom: 10pt; border-bottom: .8pt solid #000; padding-bottom: 5pt; }
h2 { font-size: 13pt; margin: 0 0 4pt; color: #1e3a8a; break-before: page; } h3 { font-size: 11pt; margin: 8pt 0 3pt; }
p { margin: 0 0 5pt; } ol { margin: 2pt 0 6pt 16pt; padding: 0; } li { margin: 2pt 0; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 9pt; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 8pt; line-height: 1.28; background: #f8fafc; border: .6pt solid #cbd5e1; padding: 5pt 7pt; white-space: pre-wrap; margin: 3pt 0 8pt; }
pre.txt { background: #f5f5f4; border-color: #a8a29e; font-size: 8.4pt; }
table { border-collapse: collapse; margin: 4pt 0 8pt; font-size: 10pt; } td, th { border: .6pt solid #666; padding: 2pt 8pt; text-align: left; } th { background: #f1f5f9; }
"""


def p2_2023(ch, tmp):
    import pymupdf, re, subprocess
    texto = open(os.path.join(P2, 'entrada.txt'), encoding='utf-8').read()
    cuerpo = ['<h1>2º parcial 2023 · los cinco turnos</h1><div class="sub">Con la solución de la cátedra y lo que da cada una con su texto de prueba</div>',
              '<p>Es del mismo tipo que el 1º parcial: un programa que lee el texto del archivo <code>entrada.txt</code> (palabras separadas por un blanco, '
              'terminado en punto), lo procesa caracter por caracter, sin guardar las palabras, y muestra cuatro resultados para cargar. '
              'Cada turno pide cuatro cosas distintas sobre las palabras, con funciones para lo que se repite (es dígito, es vocal, el porcentaje…).</p>',
              '<p>De este parcial quedaron los programas de la cátedra pero no las hojas: lo que pide cada resultado se armó leyendo el programa.</p>',
              f'<h3>El texto de prueba (entrada.txt)</h3><pre class="txt">{E(texto)}</pre>']
    for t, pide in TURNOS_P2.items():
        prog = os.path.join(P2, f'turno{t}.py')
        viejo = os.getcwd(); os.chdir(P2)
        try:
            sal = subprocess.run([sys.executable, '-I', prog], capture_output=True, text=True, check=True).stdout
        finally:
            os.chdir(viejo)
        res = re.findall(r'resultado:\s*(.+)', sal)
        assert len(res) == 4, (t, sal)
        filas = ''.join(f'<tr><td>{i + 1}</td><td>{E(q)}</td><td><b>{E(r)}</b></td></tr>' for i, (q, r) in enumerate(zip(pide, res)))
        cuerpo.append(f'<h2>Turno {t}</h2><table><tr><th></th><th>Qué calcula</th><th>Con entrada.txt</th></tr>{filas}</table>'
                      f'<h3>turno{t}.py</h3><pre>{E(open(prog, encoding="utf-8").read())}</pre>')
    doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS_P2}</style></head><body>{"".join(cuerpo)}</body></html>'
    h = os.path.join(tmp, 'p2-2023.html'); open(h, 'w', encoding='utf-8').write(doc)
    crudo = os.path.join(tmp, 'p2-2023.pdf')
    subprocess.run([ch, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                    '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
    d = pymupdf.open(crudo)
    d.set_metadata({'title': 'AED · 2º parcial 2023 · los cinco turnos', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    destino = os.path.join(MAT, 'p2', 'parciales', 'parcial-2-2023-cinco-turnos.pdf')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    d.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(d), 'hojas')


if __name__ == '__main__':
    ch = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for clave in (sys.argv[1:] or list(PLAN) + ['p2-2023']):
            p2_2023(ch, tmp) if clave == 'p2-2023' else armar(clave, ch, tmp)
