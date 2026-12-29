#!/usr/bin/env python3
"""Paradigmas de Programación (14): los parciales, los casos de estudio y los TP «en papel», resueltos.

· Los parciales de 2024 se rindieron en el aula virtual (una sola pregunta con el enunciado y donde subir el archivo): se
  rehace la página como se ve ahí (sin los datos del intento ni la corrección), con las ideas escritas a mano debajo de
  cada consigna y el nombre del archivo en el cuadro para subirlo; atrás, el desarrollo.
    1º parcial 2024 · Turno 2 · Tema 2 (Juguetería, Smalltalk)
    2º parcial 2024 · Turno 2 · Tema B (calzado en Prolog y alfajores en Haskell)
    Recuperatorio del 2º parcial · 24/07/2024 (excursiones en Prolog y antigüedad de empleados en Haskell)
· Los casos de estudio, los modelos de 2º parcial y los TP son PDF de la cátedra (herramientas/quiz/fuentes/ppr/, sin
  metadatos, de ppr_material.py): la hoja en blanco, las hojas con consignas resueltas a mano (ingles_papel.py + anotar.py)
  y el desarrollo.
· El desarrollo muestra el código (en Prolog, solo las reglas: los hechos ya están en la hoja) y lo que responde al
  correrlo: las consultas de Prolog se corren acá con SWI-Prolog (ppr_consultar.pl) y las funciones de Haskell con GHC.
  Smalltalk (Pharo) no se puede correr acá: las clases salen de ppr_smalltalk.py y lo que muestra el Transcript está en
  ppr_smalltalk.TRANSCRIPT.
· Además arma los ZIP con el código de cada parte (los .st con su playground, los .pl y los .hs).
Necesita Chromium, pymupdf, swipl y ghc. Desde la raíz:  python3 herramientas/quiz/ppr_parciales.py
"""
import html, os, re, subprocess, sys, tempfile, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ingles_papel as IP          # noqa: E402
import ssl_papel as SP             # noqa: E402
import aed_parciales as AP         # noqa: E402
import ppr_smalltalk as ST         # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
SOL = os.path.join(AQUI, 'ppr_soluciones')
FUENTES = os.path.join(AQUI, 'fuentes', 'ppr')
MAT = os.path.join(RAIZ, 'material', 'paradigmas-de-programacion')
E = lambda s: html.escape(s, quote=False)


# ───────── correr el código ─────────
def prolog(nombre, consultas):
    """lo que responde SWI-Prolog a cada consulta, como en la consola (?- consulta. y las ligaduras)"""
    r = subprocess.run(['swipl', os.path.join(AQUI, 'ppr_consultar.pl'), '--', os.path.join(SOL, nombre)] + consultas,
                       capture_output=True, text=True, timeout=120, env=dict(os.environ, LANG='C.UTF-8'))
    if r.returncode or 'Warning' in r.stderr or 'ERROR' in r.stderr:
        raise SystemExit(f'{nombre}: {r.stderr}')
    return r.stdout.strip()


def haskell(nombre, expresiones):
    """lo que muestra GHC al evaluar cada expresión (Main> expresión y el resultado)"""
    args = ['ghc', '-v0', '-Wall', '-Werror', os.path.join(SOL, nombre)]
    for e in expresiones: args += ['-e', e]
    r = subprocess.run(args, capture_output=True, text=True, timeout=180)
    if r.returncode or r.stderr.strip():
        raise SystemExit(f'{nombre}: {r.stderr}')
    res = r.stdout.strip().split('\n')
    assert len(res) == len(expresiones), (nombre, res)
    return '\n'.join(f'Main> {e}\n{v}' for e, v in zip(expresiones, res))


def reglas(nombre):
    """el .pl sin los hechos del enunciado: desde lo primero que viene después del último hecho"""
    lineas = open(os.path.join(SOL, nombre), encoding='utf-8').read().split('\n')
    ult = max(i for i, l in enumerate(lineas) if re.match(r"^[a-zñáéíóú][\wñÑáéíóúÁÉÍÓÚ]*\(.*\)\.\s*$", l) and ':-' not in l)
    resto = lineas[ult + 1:]
    while resto and not resto[0].strip(): resto.pop(0)
    return '\n'.join(resto).rstrip() + '\n'


def codigo(nombre):
    return open(os.path.join(SOL, nombre), encoding='utf-8').read().rstrip() + '\n'


CSS = AP.CSS + AP.CSS_AV + """
pre.cod { font-size: 8.2pt; line-height: 1.3; }
pre.cod.salida { margin-top: 3pt; }
.dev h3 { font-size: 10.2pt; margin: 6pt 0 2pt; }
.dev h3:first-child { margin-top: 0; }
.stc { margin: 0 0 6pt; }
.stdef { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.4pt; background: #eef2f7; border-left: 2.5pt solid #64748b; padding: 2pt 6pt; margin: 6pt 0 2pt; break-after: avoid; }
.stdef span { color: #475569; }
pre.stm { margin: 2pt 0 4pt 10pt; break-inside: avoid; }
pre.stm b { color: #0f3b6b; }
.stnota { font-size: 9pt; color: #333; font-style: italic; margin: 4pt 0; }
.av .que { break-inside: auto; }
.av h2, .av h3, .av h4, .av p:has(+ table.tv), .av p:has(+ pre), .av p:has(+ .ej), .av p:has(+ .diag) { break-after: avoid; }
.dev { break-before: page; }
.av table.tv, .av pre.hechos, .av .diag, .av .ej, .av .subir { break-inside: avoid; }
.av h2 { font-size: 11.5pt; text-align: center; margin: 8pt 0 2pt; }
.av h3 { font-size: 10.2pt; margin: 8pt 0 3pt; }
.av h4 { font-size: 9.8pt; margin: 6pt 0 2pt; text-decoration: underline; }
.av table.tv { border-collapse: collapse; margin: 4pt 0 6pt; font-size: 8.6pt; }
.av table.tv td, .av table.tv th { border: .6pt solid #555; padding: 1.5pt 6pt; text-align: center; vertical-align: middle; }
.av table.tv th { background: #f2f2f2; font-weight: 700; }
.av pre.hechos { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; line-height: 1.3; background: #fafafa; border: .6pt solid #ccc; padding: 4pt 6pt; white-space: pre-wrap; margin: 3pt 0 6pt; }
.av .ej { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.2pt; line-height: 1.3; white-space: pre-wrap; margin: 2pt 0 4pt 14pt; color: #333; }
.av .mano.it { font-size: 13pt; margin: 3pt 0 6pt 6pt; }
.av .subir .tit { font-size: 8.6pt; color: #555; margin-bottom: 2pt; }
.av .diag { text-align: center; margin: 4pt 0 6pt; }
.av ul.cond { list-style: none; margin-left: 4pt; } .av ul.cond li::before { content: '·  '; }
"""


def info(n, pts):
    return f'<div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Puntúa como {pts}</div></div>'


def subir(ext, archivo):
    return (f'<div class="subir"><div class="tit">Archivo {E(ext)} (arrastrar y soltar o «Agregar…»)</div>'
            f'<div class="mano">{E(archivo)} <span class="atras">(sigue atrás)</span></div></div>')


def mano(t):
    return f'<div class="mano it">{t}</div>'


def tabla(cab, filas, ancho=None):
    h = f'<table class="tv"{f" style=width:{ancho}" if ancho else ""}><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'


def dev_html(titulo, filas):
    """la hoja de desarrollo: [(nº, puntaje, html)]"""
    return (f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{E(titulo)}</span></div><div class="filas">'
            + ''.join(f'<div class="fila"{" style=break-before:page" if k and salto else ""}><div class="n">{n}</div><div class="pt">{pt}</div><div class="c">{c}</div></div>'
                      for k, (n, pt, c, *op) in enumerate(filas) for salto in [bool(op and op[0])])
            + '</div></div>')


def bloque_pl(nombre, consultas, todo=False):
    cod = codigo(nombre) if todo else reglas(nombre)
    return (f'<h3>Programación lógica · {E(nombre)}{"" if todo else " (las reglas; los hechos son los del enunciado)"}</h3><pre class="cod">{E(cod)}</pre>'
            f'<h3>Consultas en SWI-Prolog</h3><pre class="cod salida">{E(prolog(nombre, consultas))}</pre>')


def bloque_hs(nombre, expresiones):
    return (f'<h3>Programación funcional · {E(nombre)}</h3><pre class="cod">{E(codigo(nombre))}</pre>'
            f'<h3>En GHCi</h3><pre class="cod salida">{E(haskell(nombre, expresiones))}</pre>')


def bloque_st(nombre):
    clases, pg, tr = ST.desarrollo_html(nombre)
    return (f'<h3>{E(nombre)}.st</h3>{clases}<h3>Playground</h3><pre class="cod">{E(pg)}</pre>'
            f'<h3>Transcript</h3><pre class="cod salida">{E(tr)}</pre>')


def guardar(crudo, destino, titulo):
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    AP.guardar(crudo, destino, titulo)


# ═════════════════════ parciales del aula virtual ═════════════════════
MIGA = '<div class="miga">Página Principal / Mis cursos / Paradigmas de Programación (2024) / Parciales / <span>{}</span></div>'

COND_P2 = [
    'Este parcial práctico consta de dos partes: programación lógica y programación funcional. Para cada paradigma se deberá desarrollar un programa, utilizando el correspondiente entorno.',
    'Para resolver las consignas correspondientes al paradigma lógico, se deberá generar un archivo con el nombre Legajo_ApellidoNombre.pl para definir los hechos y reglas, conforme se solicite en las consignas que se detallan más abajo.',
    'Para resolver las consignas correspondientes al paradigma funcional, se deberá generar un archivo con el nombre Legajo_ApellidoNombre.hs para formular las funciones que más abajo serán solicitadas.',
    'Es responsabilidad de cada {q} ir guardando periódicamente cada archivo solicitado, como así también del contenido de estos, teniendo la precaución de guardarlo en el disco D: para su posterior backup.',
    'En caso de que {la}máquina no funcione correctamente durante el transcurso de la evaluación, debe notificar de esta situación a cualquier docente de la mesa examinadora.',
    'En ningún caso debe reiniciar la máquina, ya que perderá la totalidad del examen.',
    'Es responsabilidad de cada estudiante {c} al momento de finalizar la evaluación, {t} sus archivos generados durante el examen.',
    'El tiempo previsto para la realización de este parcial es 1 hs 15 minutos.',
]


def diagrama_jugueteria():
    caja = lambda x, y, w, t, attrs: (f'<rect x="{x}" y="{y}" width="{w}" height="{22 + 13 * len(attrs)}" fill="#fff" stroke="#333"/>'
                                      f'<text x="{x + w / 2}" y="{y + 14}" text-anchor="middle" font-weight="700">{t}</text>'
                                      f'<line x1="{x}" y1="{y + 20}" x2="{x + w}" y2="{y + 20}" stroke="#333"/>'
                                      + ''.join(f'<text x="{x + 6}" y="{y + 32 + 13 * i}">{a}</text>' for i, a in enumerate(attrs)))
    return ('<div class="diag"><svg width="430" height="190" viewBox="0 0 430 190" font-family="DejaVu Sans, sans-serif" font-size="9">'
            + caja(10, 10, 110, 'Jugueteria', ['-nombre', '-colJuegos'])
            + caja(250, 10, 150, 'Juego', ['-codigo', '-nombre', '-costoBaseFabricacion'])
            + caja(170, 125, 110, 'DeTablero', ['-altura', '-ancho'])
            + caja(310, 125, 110, 'VideoGame', ['-genero', '-niveles'])
            + '<polygon points="120,30 130,25 140,30 130,35" fill="#fff" stroke="#333"/><line x1="140" y1="30" x2="250" y2="30" stroke="#333"/>'
              '<text x="236" y="26" font-size="8">*</text><text x="143" y="26" font-size="8">1</text>'
              '<polygon points="325,71 319,83 331,83" fill="#fff" stroke="#333"/><line x1="325" y1="83" x2="325" y2="104" stroke="#333"/>'
              '<line x1="225" y1="104" x2="365" y2="104" stroke="#333"/><line x1="225" y1="104" x2="225" y2="125" stroke="#333"/>'
              '<line x1="365" y1="104" x2="365" y2="125" stroke="#333"/></svg></div>')


def parcial1_2024(tmp, chromium):
    cond = ['El Sábado 27 de Abril en los horarios informados oportunamente, en el aula virtual de Moodle estará habilitada una actividad tipo cuestionario identificada como “Primer Parcial”. El estudiante deberá ingresar al cuestionario que consiste de una sola consigna, con el enunciado que deberá resolver.',
            'Una aclaración muy importante a tener en cuenta, si un estudiante desarrolla y entrega un programa que corresponde a un enunciado diferente al que le fue asignado, será reprobado.',
            'Una vez que se ha leído el enunciado, el estudiante deberá desarrollar un programa en Smalltalk de manera individual desde su equipo de trabajo, utilizando el entorno de programación Pharo. Se aconseja copiar el enunciado al comenzar, para tenerlo disponible en caso de algún fallo de conexión durante el transcurso del mismo.',
            'El código fuente del estudiante deberá ser nominado con su legajo y nombre, de la siguiente forma: Legajo_ApellidoNombre.st.',
            'La duración prevista para el parcial es de 1:15 hs, y comenzará en el horario asignado al curso correspondiente, aquel estudiante que ingrese pasado ese horario, tendrá el tiempo correspondiente a lo que reste para la hora final establecida en el horario del curso correspondiente.',
            'Al finalizar el desarrollo del programa, el estudiante deberá subir el archivo .st al cuestionario correspondiente al parcial.',
            'Es responsabilidad de cada estudiante ir guardando periódicamente su archivo de trabajo, como así también del contenido de los mismos.']
    playground = '''"variables genericas"
|claseDerivada1 claseDerivada2 claseContenedora|
"Reemplazar los nombres de las clases por los que les tocó en el enunciado"
claseContenedora := ClaseContenedora new initialize.
"Crear un objeto de tipo clase derivada"
claseDerivada1 := ClaseDerivada1 new initialize.
"Cargar los datos, reemplazar los nombres de los atributos por los que les tocó en el enunciado"
claseDerivada1 atributo1: valor; atributo2: valor; atributo3: valor.
"agregar el objeto a la clase contenedora"
claseContenedora add: claseDerivada1.
"Crear mas objetos y agregarlas a la contenedora si hace falta"
claseDerivada2 := ClaseDerivada2 new initialize.
claseDerivada2 atributo1: valor; atributo2: valor; atributo3: valor.
claseContenedora add: claseDerivada2.
"Reemplazar los nombres de las metodos por los que les tocó en el enunciado"
"Invocar a los metodos de la clase contenedora, en caso de colaboradores externos agregar los que se requieran"
Transcript show: String cr, (claseContenedora mensaje1) asString.
Transcript show: String cr, (claseContenedora mensaje2) asString.'''
    enun = ('<h3>Paradigmas de Programación<br>Primer Parcial</h3><h4>Objetivo</h4>'
            '<p>Evaluar al estudiante en la parte práctica de la unidad nro. 3, Paradigma Orientado a Objetos, de los siguientes temas: Clases, objetos, paso de mensajes, composición, herencia, polimorfismo y colecciones en Smalltalk.</p>'
            '<h4>Condiciones de trabajo:</h4><ul class="cond">' + ''.join(f'<li>{E(c)}</li>' for c in cond) + '</ul>'
            '<p><b>ACLARACION:</b> El estudiante durante el transcurso del examen, no podrá tener dos instancias de UV abiertas y no puede salir del cuestionario sin finalizarlo correctamente, ya que la evaluación quedará invalidada.</p>'
            '<h2>Primer Parcial<br>Paradigma de Programación<br>Tema 2</h2><h4>Enunciado:</h4>'
            '<p>Una juguetería requiere el desarrollo de un programa bajo el enfoque del Paradigma Orientado a Objetos con el propósito de conocer información referida a la gestión de sus ventas. Requiere informes específicamente para dos tipos de juegos: juegos de tablero y videos juegos en formato físico.</p>'
            '<p>Se detallan las clases identificadas para el dominio bajo estudio.</p>'
            '<p><b>Juguetería</b>: posee el nombre de la misma y los juegos que tiene a la venta (una colección dinámica).<br>'
            '<b>Juego</b>: código identificador, nombre del juego y costo base de fabricación.<br>'
            '<b>DeTablero</b>: clase hija de Juego que tiene los atributos propios como altura y ancho de la caja que contiene al juego.<br>'
            '<b>VideoGame</b>: clase hija de Juego que tiene los atributos propios como género (acción, deporte, etc.), cantidad de niveles.</p>'
            '<p>A continuación, se muestra el diagrama de relación de las clases:</p>' + diagrama_jugueteria() +
            '<h4>Requerimientos del parcial:</h4><p>Con lo expuesto anteriormente, usted deberá implementar:</p>'
            '<ol><li>Todas las clases del modelo presentado.</li><li>Los siguientes requerimientos de métodos:'
            '<ol type="i"><li>Para las clases Juego, DeTablero y VideoGame implementar los métodos: <i>initialize</i> y <i>Acceso y modificación</i>.</li>'
            '<li>Para la clase Juguetería implementar los métodos: <i>initialize</i> y <i>add:</i> que solo agregará un nuevo juego siempre y cuando el tamaño de la colección no supere los 1000 componentes y, siempre que sea instancia de la clase correcta.'
            + mano('(unJuego isKindOf: Juego) and: [colJuegos size &lt; 1000] → colJuegos add: unJuego') + '</li>'
            '<li>Definir e implementar los métodos <b>precioVenta</b> para los juegos de tablero y video game, que retornen el precio final de venta del juego según los siguientes criterios:'
            '<ol type="a"><li>Para los juegos de tablero, su precio de venta se obtiene a partir del costo base del juego multiplicado por la superficie de la caja. Sabiendo que la superficie de una caja es igual al producto de la altura de la caja por el ancho de la caja.</li>'
            '<li>Para los videos games, su precio de venta se obtiene a partir del costo base. Si el género es ‘Acción’ el costo base se multiplica por la cantidad de niveles del video game, caso contrario, el precio de venta es igual al doble del costo base.</li></ol>'
            + mano('Juego » precioVenta: subclassResponsibility · a) costo × (altura × ancho) · b) \'Acción\' → costo × niveles; si no, costo × 2') + '</li></ol></li>'
            '<li>En la clase Juguetería además se requiere la implementación de los siguientes métodos. Usar el/los mensajes de recorrido de colección más apropiado para resolver cada requerimiento solicitado:'
            '<ol type="a"><li><b>existeVideoGame:</b> debe retornar el nombre del primer video game donde la cantidad de niveles requerida sea menor a un valor pasado por parámetro. En caso de no encontrar ningún juego que cumpla con la condición especificada, retornar el mensaje: ‘Juego inexistente’.'
            + mano('detect: [:j | (j isKindOf: VideoGame) and: [j niveles &lt; v]] ifNone: [nil] → nil: \'Juego inexistente\'') + '</li>'
            '<li><b>juegosSugeridos:</b> debe retornar la cantidad de juegos cuyo precio de venta sea mayor a un valor pasado por parámetro y que el código sea impar (odd: mensaje para saber si un valor es impar).'
            + mano('(colJuegos select: [:j | j precioVenta &gt; v and: [j codigo odd]]) size') + '</li></ol></li></ol>'
            f'<h4>Playground Genérico</h4><pre class="hechos">{E(playground)}</pre>')
    pagina = ('<div class="av">' + MIGA.format('PRIMER PARCIAL Primer Cuatrimestre Turno 2') +
              '<h1>PRIMER PARCIAL Primer Cuatrimestre Turno 2</h1><div class="fecha">Aula virtual · sábado 27 de abril de 2024</div>'
              f'<div class="que">{info(1, "100,00")}<div class="cont">{enun}{subir(".st", "jugueteria.st")}</div></div></div>')
    dev = dev_html('Primer Parcial · Turno 2 · Tema 2 · 27/04/2024', [('1', '100', bloque_st('p1-2024-jugueteria'), True)])
    crudo = os.path.join(tmp, 'p1-2024.pdf')
    SP.a_pdf(pagina + dev, crudo, chromium, CSS)
    guardar(crudo, os.path.join(MAT, 'p1', 'parciales', 'parcial-2024-turno-2-jugueteria-resuelto.pdf'),
            'Paradigmas · 1º parcial 2024 · Turno 2 · Tema 2 (resuelto)')


def parcial2_2024_tema_b(tmp, chromium):
    cond = [c.format(q='alumno', la='', c='el contenido que quede guardado', t='en todos') for c in COND_P2]
    hechos = """% zapato(codigo_zapato, denominacion, stock, precio_unitario, codigo_material_fabricacion, %depositos_almacenamiento)
zapato('Z0001', 'Zapatillas deportivas', 500, 80, 1, ['Deposito1', 'Deposito2']).
zapato('Z0002', 'Zapatos de cuero', 300, 120, 2, ['Deposito3']).
zapato('Z0003', 'Sandalias', 450, 65, 1, ['Deposito2', 'Deposito3']).
zapato('Z0004', 'Botas de invierno', 200, 150, 3, ['Deposito1', 'Deposito3']).
% orden_produccion(codigo_orden_produccion, codigo_zapato, responsable, fecha_orden_produccion(dia, %mes, anio), cantidad_a_producir, cantidad_muebles_defectuosos)
orden_produccion('OP001', 'Z0002', 'Lopez Maria', fecha(15, 03, 2024), 100, 0).
orden_produccion('OP002', 'Z0003', 'Gomez Pedro', fecha(02, 04, 2024), 250, 15).
orden_produccion('OP003', 'Z0001', 'Diaz Ana', fecha(10, 05, 2024), 300, 5).
orden_produccion('OP004', 'Z0004', 'Perez Juan', fecha(22, 05, 2024), 120, 0).
% material(codigo_material_fabricacion, descripcion_material)
material(1, 'Cuero').
material(2, 'Tela').
material(3, 'Goma')."""
    assert all(l in codigo('p2-2024-tema-b.pl') for l in hechos.split('\n') if not l.startswith('%')), 'los hechos no son los del .pl'
    t1 = tabla(['Código<br>Zapato', 'Denominación', 'Stock', 'Precio<br>Unitario', 'Código<br>Material', 'Depósitos de Almacenaje'],
               [["'Z0001'", 'Zapatillas deportivas', 500, 80, 1, "['Depósito1', 'Depósito2']"], ["'Z0002'", 'Zapatos de cuero', 300, 120, 2, "['Depósito3']"],
                ["'Z0003'", 'Sandalias', 450, 65, 1, "['Depósito2', 'Depósito3']"], ["'Z0004'", 'Botas de invierno', 200, 150, 3, "['Depósito1', 'Depósito3']"]])
    t2 = ('<table class="tv"><tr><th rowspan="2">Código Orden<br>de Producción</th><th rowspan="2">Código<br>Zapato</th><th rowspan="2">Responsable</th>'
          '<th colspan="3">Fecha Orden de Producción</th><th rowspan="2">Cantidad a<br>producir</th><th rowspan="2">Cantidad de<br>zapatos con<br>defectos</th></tr>'
          '<tr><th>dia</th><th>mes</th><th>año</th></tr>'
          + ''.join(f'<tr>{"".join(f"<td>{c}</td>" for c in f)}</tr>' for f in [
              ["'OP001'", "'Z0002'", "'López María'", 15, '03', 2024, 100, 0], ["'OP002'", "'Z0003'", "'Gómez Pedro'", '02', '04', 2024, 250, 15],
              ["'OP003'", "'Z0001'", "'Díaz Ana'", 10, '05', 2024, 300, 5], ["'OP004'", "'Z0004'", "'Pérez Juan'", 22, '05', 2024, 120, 0]]) + '</table>')
    t3 = tabla(['Código<br>Material', 'Descripción<br>Material'], [[1, 'Cuero'], [2, 'Tela'], [3, 'Goma']])
    ta = tabla(['Código', 'Descripción', 'Peso en gramos por unidad [g].'], [['"MT"', '"maicena tradicional"', '250.0'], ['"TDL"', '"triple de dulce de leche con glasé"', '360.0'],
                                                                            ['"DDL"', '"doble de dulce de leche con cobertura"', '300.0'], ['"DM"', '"doble de membrillo con glasé"', '180.0']])
    ej1 = """regla1(CodZapato, DescZapato, Material, Stock, PreUnitario, PreFinal).
CodZapato = 'Z0001',
DescZapato = 'Zapatillas deportivas',
Material = 'Cuero',
Stock = 500,
PreUnitario = 80,
PreFinal = 40000;
CodZapato= 'Z0003',
DescZapato = 'Sandalias',
Material = 'Cuero',
Stock = 450,
PreUnitario = 65,
PreFinal = 29250 ;
false."""
    enun = ('<h3>Segundo Parcial de Paradigmas de Programación - TEMA B</h3><h4>Objetivo</h4>'
            '<p>Evaluar al estudiante en la parte práctica de las unidades nro. 4 y nro. 5 (Paradigma Lógico y Paradigma Funcional, respectivamente) a partir de la resolución que guarde en los archivos más abajo especificados, correspondientes a las consignas solicitadas para los ejercicios de cada paradigma.</p>'
            '<h4>Condiciones de trabajo:</h4><ul class="cond">' + ''.join(f'<li>{E(c)}</li>' for c in cond) + '</ul>'
            '<h2>Evaluación de Programación Lógica</h2>'
            '<p>Una empresa que se dedica a la producción de calzado necesita un programa en Prolog que le brinde información sobre las órdenes de producción que se han realizado en un determinado periodo. A continuación, se muestra algunas órdenes de producción, los datos de los zapatos que producen y el material usado en el proceso de fabricación.</p>'
            f'<p><b>Tabla 1: Zapatos</b></p>{t1}<p><b>Tabla 2: Órdenes de producción</b></p>{t2}<p><b>Tabla 3: Material de fabricación</b></p>{t3}'
            f'<p>A continuación, se presentan los hechos correspondientes a las tablas 1, 2 y 3:</p><pre class="hechos">{E(hechos)}</pre>'
            '<p><b>Su tarea:</b></p><p>A partir de los hechos ya definidos que representan todos los datos de las tablas 1, 2 y 3, usted deberá definir las reglas que permitan resolver lo siguiente:</p>'
            '<p>1) Conocer para todas las ordenes de producción de aquellos zapatos cuyo stock sea superior a las 300 unidades, los siguientes datos: código del zapato, denominación del zapato, descripción del material, precio unitario y precio total (se calcula como el producto entre el precio unitario y el stock). Predicado sugerido: regla1/6.</p>'
            f'<p>Ejemplo:</p><div class="ej">{E(ej1)}</div>'
            + mano('zapato(Cod, Den, Stock, PU, CodMat, _), Stock &gt; 300, orden_produccion(_, Cod, _, _, _, _), material(CodMat, Mat), PT is PU * Stock') +
            '<p>2) Generar una lista con todos los nombres de los zapatos cuyo material no sea Cuero y que estén almacenados en un determinado Depósito pasado como argumento. Predicado sugerido para esta regla: regla2/2.</p>'
            '<p>Ejemplo:</p><div class="ej">regla2(\'Deposito3\', Lista).\nLista = [\'Zapatos de cuero\', \'Botas de invierno\'].</div>'
            + mano('findall(Den, (zapato(_, Den, _, _, CM, Deps), material(CM, M), M \\== \'Cuero\', member(Dep, Deps)), Lista)') +
            '<h2>Evaluación de Programación Funcional</h2>'
            '<p>Una fábrica de alfajores del interior de la provincia de Córdoba se dedica a la producción artesanal de diferentes tipos alfajores a pequeña escala. A continuación, se muestra en la tabla 1: Tipos de alfajores, los siguientes datos: los códigos de cada uno, su descripción y el peso en gramos por unidad.</p>'
            f'<p><b>Tabla 1. Tipos de alfajores</b></p>{ta}'
            '<p><b>Su tarea:</b></p><p>Codificar en Haskell las siguientes funciones:</p>'
            '<p>1) Implementar una función que reciba como parámetro el código de un tipo de alfajor y retorne el peso en gramos por unidad correspondiente, según los datos de la tabla 1: Tipos de alfajores. En caso de recibirse un código de tipo de alfajor que no figure en la tabla, la función deberá devolver 0.0. Nombre sugerido de la función: funcion1. (15 puntos)</p>'
            '<p>Ejemplos:</p><div class="ej">Main> funcion1 "MT"\n250.0\nMain> funcion1 "TDL"\n360.0\nMain> funcion1 "DDL"\n300.0</div>'
            + mano('funcion1 :: String -&gt; Float · guardas: "MT" → 250.0 … | otherwise = 0.0') +
            '<p>2) Implementar una función que reciba 2 parámetros: una lista de precios, y un valor de referencia ref. La función deberá devolver una lista con los precios de la lista recibida como primer parámetro, tales que sean mayores o iguales al valor de referencia ref. Nombre sugerido de la función: funcion2. (15 puntos)</p>'
            '<p>Ejemplos:</p><div class="ej">Main> funcion2[1500.0,2500.0,2200.0,1500.0] 1000.0\n[1500.0,2500.0,2200.0,1500.0]\nMain> funcion2[1500.0,2500.0,2200.0,1500.0] 1800.0\n[2500.0,2200.0]\nMain> funcion2[1500.0,2500.0,2200.0,1500.0] 3000.0\n[]</div>'
            + mano('funcion2 precios ref = [p | p &lt;- precios, p &gt;= ref]') +
            '<p>3) Implementar una función que reciba 2 parámetros: una lista de códigos de tipos de alfajores y un valor de referencia tipo String correspondiente a un código de tipo de alfajor. La función deberá devolver la cantidad de códigos de tipos de alfajores de la lista recibida como primer parámetro tales que sean igual al valor de referencia String recibido como segundo parámetro. Utilizar recursividad. Nombre sugerido de la función: funcion3. (20 puntos)</p>'
            '<p>Ejemplos:</p><div class="ej">Main> funcion3["MT","MT","MT"] "MT"\n3\nMain> funcion3["MT","MT","MT"] "TDL"\n0\nMain> funcion3["MT","TDL","TDL"] "TDL"\n2</div>'
            + mano('funcion3 [] _ = 0 · (c:cs): si c == ref → 1 + funcion3 cs ref; si no, funcion3 cs ref') +
            '<p><b>Tabla de valoración de los ítems evaluados</b></p>'
            + tabla(['Ítems a Evaluar', 'Pje', 'Observaciones', 'Obtenido'], [[f'Implementación de la {x}.', p, '', ''] for x, p in
                    [('regla 1', 25), ('regla 2', 25), ('función 1', 15), ('función 2', 15), ('función 3', 20)]] + [['Total', 100, '', '']], '100%'))
    pagina = ('<div class="av">' + MIGA.format('SEGUNDO PARCIAL PRÁCTICO - Turno 2 - Primer cuatrimestre 2024') +
              '<h1>SEGUNDO PARCIAL PRÁCTICO - Turno 2 - Primer cuatrimestre 2024</h1><div class="fecha">Aula virtual · sábado 15 de junio de 2024</div>'
              f'<div class="que">{info(1, "100,00")}<div class="cont">{enun}{subir(".pl", "calzado.pl")}{subir(".hs", "alfajores.hs")}</div></div></div>')
    dev = dev_html('Segundo Parcial Práctico · Turno 2 · Tema B · 15/06/2024', [
        ('1', '50', bloque_pl('p2-2024-tema-b.pl', ['regla1(CodZapato, DescZapato, Material, Stock, PreUnitario, PreFinal)', "regla2('Deposito3', Lista)", "regla2('Deposito1', Lista)"]), True),
        ('2', '50', bloque_hs('p2-2024-tema-b.hs', ['funcion1 "MT"', 'funcion1 "TDL"', 'funcion1 "DDL"', 'funcion1 "XX"', 'funcion2 [1500.0,2500.0,2200.0,1500.0] 1000.0',
                                                            'funcion2 [1500.0,2500.0,2200.0,1500.0] 1800.0', 'funcion2 [1500.0,2500.0,2200.0,1500.0] 3000.0',
                                                            'funcion3 ["MT","MT","MT"] "MT"', 'funcion3 ["MT","MT","MT"] "TDL"', 'funcion3 ["MT","TDL","TDL"] "TDL"']))])
    crudo = os.path.join(tmp, 'p2-2024.pdf')
    SP.a_pdf(pagina + dev, crudo, chromium, CSS)
    guardar(crudo, os.path.join(MAT, 'p2', 'parciales', 'parcial-2024-turno-2-tema-b-resuelto.pdf'),
            'Paradigmas · 2º parcial 2024 · Turno 2 · Tema B (resuelto)')


def recuperatorio_2024(tmp, chromium):
    cond = [c.format(q='estudiante', la='la ', c='que el contenido quede guardado', t='con todos') for c in COND_P2]
    cond[0] = cond[0].replace('parcial práctico', 'parcial ')
    hechos = """%excursion(nro_excursion,dni_coordinador,fecha,servicios,cod_categoria_coordinador)
excursion(1,'20.000.000',fecha(1,5,2024),['A','B','C'],1).
excursion(2,'15.000.000',fecha(1,5,2024),['B','E'],1).
excursion(3,'8.000.000',fecha(2,5,2024),['A','B','C','D','E'],2).
excursion(4,'20.000.000',fecha(3,5,2024),['A'],1).
excursion(5,'12.000.000',fecha(3,5,2024),['C','D','E'],3).
excursion(6,'15.000.000',fecha(3,5,2024),['B','D'],1).
%coordinador(dni_coordinador,nombre,apellido)
coordinador('8.000.000','Emilia','Carbo').
coordinador('12.000.000','Dario','Luna').
coordinador('15.000.000','Mel','Asani').
coordinador('20.000.000','Alex','Pra').
%categoria(cod_categoria,desc_categoria)
categoria(1,'coordinador corporativo').
categoria(2,'coordinador internacional').
categoria(3,'coordinador de grupos')."""
    pl = codigo('p2-2024-recuperatorio.pl').replace(' ', '')
    assert all(l.replace(' ', '') in pl for l in hechos.split('\n') if not l.startswith('%')), 'los hechos no son los del .pl'
    t1 = ('<table class="tv"><tr><th rowspan="2">Nro. de<br>excursión</th><th rowspan="2">DNI del<br>coordinador</th><th colspan="3">Fecha excursión</th>'
          '<th rowspan="2">Listado de servicios<br>ofrecidos</th><th rowspan="2">Código categoria<br>coordinador</th></tr><tr><th>Día</th><th>Mes</th><th>Año</th></tr>'
          + ''.join(f'<tr>{"".join(f"<td>{c}</td>" for c in f)}</tr>' for f in [
              [1, "'20.000.000'", 1, 5, 2024, "['A', 'B', 'C']", 1], [2, "'15.000.000'", 1, 5, 2024, "['B', 'E']", 1],
              [3, "'8.000.000'", 2, 5, 2024, "['A', 'B', 'C', 'D', 'E']", 2], [4, "'20.000.000'", 3, 5, 2024, "['A']", 1],
              [5, "'12.000.000'", 3, 5, 2024, "['C', 'D', 'E']", 3], [6, "'15.000.000'", 3, 5, 2024, "['B', 'D']", 1]]) + '</table>')
    t2 = tabla(['DNI del<br>coordinador', 'Nombre', 'Apellido'], [["'8.000.000'", "'Emilia'", "'Carbo'"], ["'12.000.000'", "'Dario'", "'Luna'"],
                                                                 ["'15.000.000'", "'Mel'", "'Asani'"], ["'20.000.000'", "'Alex'", "'Pra'"]])
    t3 = tabla(['Código categoria<br>coordinador', 'Descripción categoría'], [[1, "'coordinador corporativo'"], [2, "'coordinador internacional'"], [3, "'coordinador de grupos'"]])
    ta = tabla(['Código antigüedad', 'Rango de años'], [[1, '1 y 5'], [2, '5 y 10'], [3, '&gt;  10']])
    ej1 = """regla1(Nro,Nom,Ape,DesCat).
Nro = 1
Nom = 'Alex',
Ape = 'Pra',
DesCat = 'coordinador corporativo';
Nro = 2
Nom = 'Mel',
Ape = 'Asani',
DesCat = 'coordinador corporativo';
Nro = 3
Nom = 'Emilia',
Ape = 'Carbo',
DesCat = 'coordinador internacional'."""
    enun = ('<h3>Recuperatorio Segundo Parcial de Paradigmas de Programación</h3><h4>Objetivo</h4>'
            '<p>Evaluar al estudiante en las unidades nro. 4 y nro. 5 (Paradigma Lógico y Paradigma Funcional, respectivamente) a partir de la resolución que guarde en los archivos más abajo especificados, correspondientes a las consignas solicitadas para los ejercicios de cada paradigma.</p>'
            '<h4>Condiciones de trabajo:</h4><ul class="cond">' + ''.join(f'<li>{E(c)}</li>' for c in cond) + '</ul>'
            '<h2>Evaluación de Programación Lógico</h2>'
            '<p>Una empresa turística que ofrece servicios de excursiones a distintos puntos del país necesita un programa en Prolog que brinde cierta información sobre las excursiones contratadas. Cada excursión está a cargo de un coordinador autorizado por la empresa. A continuación, se muestra en la tabla 1 que contiene los datos registrados de los paseos realizados.</p>'
            f'<p><b>Tabla 1: Excursiones realizadas</b></p>{t1}<p>La tabla 2 corresponde a los diferentes coordinadores.</p><p><b>Tabla 2: Coordinadores</b></p>{t2}'
            f'<p>La tabla 3 corresponde a las categorías de cada uno de los coordinadores que trabaja en la empresa.</p><p><b>Tabla 3: Categoria coordinador</b></p>{t3}'
            '<p><b>Su tarea:</b></p><p>A partir de los hechos que se detallan a continuación, que representan todos los datos de las tablas 1,2 y 3.</p>'
            f'<p><b>Hechos:</b></p><pre class="hechos">{E(hechos)}</pre>'
            '<p><b>Su tarea:</b></p><p>Usted deberá definir las reglas que permitan resolver lo siguiente:</p>'
            '<p>1) Conocer el número de excursión, nombre y apellido y la descripción de la categoría del coordinador para aquellas excursiones que se realizaron en los días 1 o 2 del mes 05 del corriente año. Predicado sugerido para esta regla: regla1/4. (25 puntos)</p>'
            f'<p>Ejemplo:</p><div class="ej">{E(ej1)}</div>'
            + mano('excursion(Nro, Dni, fecha(D, 5, 2024), _, Cat), (D =:= 1 ; D =:= 2), coordinador(Dni, Nom, Ape), categoria(Cat, DesCat)') +
            '<p>2) Generar una lista con los apellidos de aquellos coordinadores que hayan realizado alguna excursión cuya cantidad de servicios ofrecidos sea superior o igual 3. En la lista a generar no deberán figurar apellidos de coordinadores repetidos. Predicado sugerido para esta regla: regla2/1. (25 puntos)</p>'
            '<p>Ejemplo:</p><div class="ej">regla2(Lista).\nLista = [\'Pra\', \'Carbo\',\'Luna\'].</div>'
            + mano('findall(Ape, (excursion(_, Dni, _, S, _), length(S, N), N &gt;= 3, coordinador(Dni, _, Ape)), L), list_to_set(L, Lista)') +
            '<h2>Evaluación de Programación Funcional</h2>'
            '<p>Una empresa de desarrollo de software nos ha solicitado un programa que permita gestionar la información de sus empleados. A continuación, se muestra en la tabla 1: Códigos de antigüedad, los siguientes datos: código de antigüedad y el correspondiente rango de años.</p>'
            f'<p><b>Tabla 1: Códigos de antigüedad</b></p>{ta}'
            '<p>Su tarea, codificar en Haskell las siguientes funciones:</p>'
            '<p>1) Implementar una función que reciba como parámetro los años de trabajo de un empleado y retorne el código de antigüedad correspondiente, según la tabla anterior. En caso de recibirse una cantidad de años trabajados que no figure en la tabla, deberá devolver 0. Nombre sugerido de la función: funcion1. (15 puntos)</p>'
            '<p>Ejemplos:</p><div class="ej">Main>funcion1 7\n2\nMain>funcion1 0\n0</div>'
            + mano('guardas: 1 a 5 → 1 · 6 a 10 → 2 · más de 10 → 3 · otherwise → 0') +
            '<p>2) Implementar una función que reciba 2 parámetros: una lista de años trabajados y un valor de referencia p que debe ser pasado como argumento a la función. La función deberá devolver una lista que contenga los años que sean mayores al valor de referencia p. (15 puntos)</p>'
            '<p>Ejemplos:</p><div class="ej">Main> funcion2 [3, 7,11] 20\n[]\nMain> funcion2 [10,6] 20000\n[]</div>'
            + mano('funcion2 anios p = [a | a &lt;- anios, a &gt; p]') +
            '<p>3) Implementar una función que reciba como parámetro una lista de años trabajados por diferentes empleados. La función deberá devolver la sumatoria de los años que sean pares y superior a un valor x, que debe ser pasado como argumento a la función. Utilizar recursividad. Nombre sugerido de la función: funcion3. (20 puntos)</p>'
            '<p>Ejemplos:</p><div class="ej">Main> funcion3 [3,7,10] 2\n10\nMain>funcion3 [10, 12, 20] 10\n32</div>'
            + mano('funcion3 [] _ = 0 · (a:as): si even a &amp;&amp; a &gt; x → a + funcion3 as x; si no, funcion3 as x'))
    pagina = ('<div class="av">' + MIGA.format('RECUPERATORIO SEGUNDO PARCIAL PRÁCTICO') +
              '<h1>RECUPERATORIO SEGUNDO PARCIAL PRÁCTICO</h1><div class="fecha">Aula virtual · miércoles 24 de julio de 2024</div>'
              f'<div class="que">{info(1, "100,00")}<div class="cont">{enun}{subir(".hs", "empleados.hs")}{subir(".pl", "excursiones.pl")}</div></div></div>')
    dev = dev_html('Recuperatorio Segundo Parcial Práctico · 24/07/2024', [
        ('1', '50', bloque_pl('p2-2024-recuperatorio.pl', ['regla1(Nro, Nom, Ape, DesCat)', 'regla2(Lista)']), True),
        ('2', '50', bloque_hs('p2-2024-recuperatorio.hs', ['funcion1 7', 'funcion1 0', 'funcion1 3', 'funcion1 15', 'funcion2 [3, 7, 11] 20',
                                                                    'funcion2 [10, 6] 20000', 'funcion2 [3, 7, 11] 5', 'funcion3 [3, 7, 10] 2', 'funcion3 [10, 12, 20] 10']))])
    crudo = os.path.join(tmp, 'rec-2024.pdf')
    SP.a_pdf(pagina + dev, crudo, chromium, CSS)
    guardar(crudo, os.path.join(MAT, 'p2', 'parciales', 'recuperatorio-2024-resuelto.pdf'),
            'Paradigmas · Recuperatorio del 2º parcial 2024 (resuelto)')


# ═════════════════════ hojas de la cátedra anotadas ═════════════════════
# (hoja, tipo, ancla, texto a mano, {k: n.º de aparición})
HOJAS = {
    'p1-caso-1-examenes': dict(
        destino='p1/practico/caso-1-examenes-resuelto.pdf', titulo='Caso de estudio 1 · Exámenes (1º parcial 22/09/2018, Tema 2)',
        plan=[
            (1, 'resalta', 'puntajeAlumno:', ''),
            (1, 'der', 'el alumno (usar el método puntajeAlumno).', 'super asString, respuesta, evaluación, puntajeAlumno'),
            (1, 'der', '“Mal”: retorna cero.', 'evaluacionDocente asLowercase: acepta Bueno/Bien y Muy bueno/Muy bien'),
            (2, 'resalta', 'puntajeAlumno:', ''),
            (2, 'der', 'el alumno (usar el método puntajeAlumno).', 'super asString + cada opción'),
            (2, 'der', 'elegida por el alumno es cero), debe retornar cero.', '0 → 0 · bien → puntaje · mal → puntaje negated'),
            (2, 'resalta', 'porcentajeFinal', ''), (2, 'resalta', 'preguntasPorPuntaje', ''), (3, 'resalta', 'mostrarPreguntasChoice', ''),
            (3, 'der', 'indicada como correcta).', 'select: MultipleChoice no aprobadas'),
            (3, 'der', 'addPregunta que permite agregar una pregunta a la colección.', 'isKindOf: Pregunta'),
            (3, 'der', '5. El método 1 pedido en Examen.', 'Σ puntajeAlumno × 100 / Σ puntaje → 25.0'),
            (3, 'der', '6. El método 2 pedido en Examen.', 'select: [puntajeAlumno between: desde and: hasta]'),
            (3, 'der', '7. El método 3 pedido en Examen.', 'isEmpty → todas aprobadas; si no, asString de c/u'),
        ],
        filas=lambda: [('1 a 7', '100', bloque_st('p1-caso-1-examenes'))]),
    'p1-caso-3-aviones': dict(
        destino='p1/practico/caso-3-aviones-resuelto.pdf', titulo='Caso de estudio 3 · Flota de aviones (ejercicio tipo parcial)',
        plan=[
            (1, 'der', 'vuelo sean mayor que 0.', '(isKindOf: Avion) and: [horasVuelo > 0]'),
            (1, 'der', 'Turista.', 'vacío + equipaje + (primera + turista) × 55'),
            (1, 'der', 'vacío, el peso de la carga y el peso de la tripulación.', 'vacío + carga + tripulación'),
            (1, 'resalta', 'totalPeso', ''), (1, 'resalta', 'primerAvion', ''), (1, 'resalta', 'listadoAviones', ''),
            (1, 'der', 'primera.', 'select: Comercial con turista < primera → Σ pesoTotal = 11850'),
            (1, 'der', 'caso de no encontrarlo, retornar el código 0.', 'detect: … ifNone: [nil] → 2 · (40) → 0'),
            (1, 'der', 'codigo de menor a mayor.', 'select: between:and: → collect: codigo → asSortedCollection'),
        ],
        filas=lambda: [('1 a 3', '—', bloque_st('p1-caso-3-aviones'))]),
    'p2-caso-1': dict(
        destino='p2/practico/caso-1-instalaciones-resuelto.pdf', titulo='Caso de estudio 1 · Instalaciones de TV e Internet (ejercitación práctica)',
        plan=[
            (0, 'der', 'Nombre de la regla: regla1/1.', 'findall + list_to_set'),
            (0, 'der', 'Nombre de la regla: regla2/1.', 'once(pedido(_, _, DNI, _, _))'),
            (1, 'der', 'Predicado sugerido para esta regla: regla3/4.', 'servicios × 500 − % descuento del barrio'),
            (2, 'der', 'deberá retornar cero.', 'guardas por código: 3 %, 5 %, 7 %; si no, 0'),
            (2, 'der', 'extremos). Estos últimos deben ser pasados como argumentos a la función.', '[x | x <- lista, desde < x, x < hasta]'),
            (2, 'der', 'esperado sería:[ 2619, 3295, 2448]', '→ [2619, 2448] (3995 queda afuera)'),
            (2, 'der', 'usando recursividad en todas las funciones que Ud. considere necesario realizar.', 'cuantos × 100 / largo'),
        ],
        filas=lambda: [('1', '—', bloque_pl('p2-caso-1.pl', ['regla1(Barrios)', "regla2('20.000.000')", "regla2('40.000.000')", 'regla3(1, Ape, Nom, Importe)', 'regla3(4, Ape, Nom, Importe)'])),
                       ('2', '—', bloque_hs('p2-caso-1.hs', ['funcion1 1 1000', 'funcion1 3 1000', 'funcion1 9 1000', 'funcion2 2000 3500', 'funcion3 2000', 'funcion3 4000']), True)]),
    'p2-caso-2-2021': dict(
        destino='p2/practico/caso-2-cantina-resuelto.pdf', titulo='Caso de estudio 2 · Cantina de la escuela (repaso para el 2º parcial, 2021)',
        plan=[
            (1, 'der', 'regla1/2. (15 puntos)', 'importe_final(Nro, IF), IF >= Min, IF =< Max, !'),
            (1, 'der', 'regla2/6. (15 puntos)', 'pedido + oficina + recargo, IF is Imp × (1 + %/100)'),
            (1, 'der', 'Predicado sugerido para esta regla: regla3/2. (20 puntos)', 'findall + length > N + list_to_set'),
            (2, 'der', 'deberá retornar -1. (15 puntos)', 'E → 0 · D → 10 · TC → 25 · otro → −1'),
            (2, 'abajo', 'rango determinado por el mínimo y máximo recibos por parámetros, incluyendo ambos extremos.', '[i | i <- importes, i >= fromIntegral mn, i <= fromIntegral mx]'),
            (2, 'der', 'de cobro. Para resolver este punto debe definir una función recursiva. (20 puntos)', 'código inválido → 0'),
        ],
        filas=lambda: [('1', '50', bloque_pl('p2-caso-2-2021.pl', ['regla1(600, 700)', 'regla1(160, 190)', 'regla2(4, Oficina, Hora, Min, Cobro, Importe)', 'regla2(6, Oficina, Hora, Min, Cobro, Importe)', 'regla3(2, Oficinas)', 'regla3(3, Oficinas)'])),
                       ('2', '50', bloque_hs('p2-caso-2-2021.hs', ['funcion1 "TC"', 'funcion1 "X"', 'funcion2 [300,500,150,800,200,600] 200 600', 'funcion3 [300,500,150,800,200,600] "TC" 500', 'funcion3 [300,500,150,800,200,600] "X" 500']), True)]),
    'p2-modelo-2018-recuperatorio': dict(
        destino='p2/parciales/recuperatorio-2018-descargas-resuelto.pdf', titulo='Recuperatorio del 2º parcial · 04/07/2018 (descargas)',
        plan=[
            (2, 'der', 'del mes. Nombre de la regla: regla1/1. (15 puntos)', 'mismo mes y año que hoy/3'),
            (2, 'der', 'puntos)', 'findall + length'),
            (2, 'der', 'Nombre de la regla: regla3/1. (20 puntos)', 'descarga + archivo(_, _, libro)'),
            (2, 'der', 'cliente. Nombre de la función: punto1/1. (15 puntos)', 'guardas por rango'),
            (3, 'der', 'recursividad. Nombre de la función: punto2/1 (15 puntos)', 'punto1 x == 3 → 1 + …  (= 5)'),
            (3, 'der', 'función: punto3/3 (20 puntos)', '[x | x <- l, even x, x >= d, x <= h]'),
        ],
        filas=lambda: [('1', '50', bloque_pl('p2-modelo-2018-recuperatorio.pl', ['regla1(Nombre)', 'regla2(Cantidad)', 'regla3(2)', 'regla3(3)'])),
                       ('2', '50', bloque_hs('p2-modelo-2018-recuperatorio.hs', ['punto1 50', 'punto1 300', 'punto1 1200', 'punto2 descargas', 'punto3 descargas 200 600']), True)]),
    'p2-modelo-2021-envios': dict(
        destino='p2/parciales/parcial-2021-tema-2-1-envios-resuelto.pdf', titulo='2º parcial 2021 · Tema 2.1 (envíos a domicilio)',
        plan=[
            (3, 'der', 'regla: regla1/2. (15 puntos)', 'envío(_, _, fecha(D, M, _), _, \'Norte\'), !'),
            (4, 'der', 'regla2/6. (15 puntos)', 'tarifa_por_unidad(Zona, T), T >= Min'),
            (5, 'der', 'especificado anteriormente. Predicado sugerido para esta regla: regla3/2. (20 puntos)', 'findall(Imp, …)'),
            (5, 'der', 'no se encuentre especificada en la tabla 1, la función deberá retornar el valor 0. (15 puntos)', 'guardas'),
            (6, 'der', 'la zona especificada como segundo parámetro. (15 puntos)', 'c × funcion1 z >= ref'),
            (6, 'der', '(20 puntos)', 'recursiva: c >= ref → 1 + …'),
        ],
        filas=lambda: [('1', '50', bloque_pl('p2-modelo-2021-envios.pl', ['regla1(21, 5)', 'regla1(22, 5)', 'regla1(23, 5)', 'regla2(25, NroEnv, Nom, Ape, Zona, Tarifa)', 'regla2(40, NroEnv, Nom, Ape, Zona, Tarifa)',
                                                                             "regla3('20.000.000', Lista)", "regla3('14.000.000', Lista)"])),
                       ('2', '50', bloque_hs('p2-modelo-2021-envios.hs', ['funcion1 "Norte"', 'funcion1 "Este"', 'funcion2 [2,4,1] "Norte" 50', 'funcion2 [2,4,1] "Norte" 30', 'funcion2 [2,4,1] "Norte" 5',
                                                                                  'funcion3 [40,80,20] 50', 'funcion3 [40,80,20] 30', 'funcion3 [40,80,20] 5']), True)]),
    'p2-modelo-2022-cine': dict(
        destino='p2/parciales/parcial-2022-tema-2-1-cine-resuelto.pdf', titulo='2º parcial 2022 · Tema 2.1 (cine)',
        plan=[
            (4, 'der', 'sugerido para esta regla: regla1/2. (15 puntos)', 'función(_, P, fecha(25, 5, 2022), …), (P == P1 ; P == P2), !'),
            (4, 'abajo', 'completa de la sala correspondiente. Predicado sugerido para esta regla: regla2/3. (15 puntos)', 'función + película + sala'),
            (4, 'der', 'de la regla. Predicado sugerido para esta regla: regla3/2. (20 puntos)', 'findall + length(Butacas) >= N'),
            (5, 'der', 'especificado en la tabla 1, la función deberá retornar el valor 0. (15 puntos)', 'guardas'),
            (5, 'der', '(15 puntos)', '[funcion1 s × tarifa | s <- salas]'),
            (6, 'der', 'recursiva. (20 puntos)', 'funcion1 s >= valor → 1 + …'),
        ],
        filas=lambda: [('1', '50', bloque_pl('p2-modelo-2022-cine.pl', ['regla1(peli1, peli2)', 'regla1(peli3, peli4)', 'regla2(fun1, TituloPeli, DescripSala)', 'regla2(fun2, TituloPeli, DescripSala)',
                                                                           'regla3(5, Lista)', 'regla3(2, Lista)'])),
                       ('2', '50', bloque_hs('p2-modelo-2022-cine.hs', ['funcion1 "sal1"', 'funcion1 "sala"', 'funcion2 ["sal1","sal2","sal1","sal3"] 100', 'funcion2 ["sal1","sal2","sal1","sal3"] 50',
                                                                                'funcion3 ["sal1","sal2","sal1","sal3"] 20', 'funcion3 ["sal1","sal2","sal1","sal3"] 40', 'funcion3 ["sal1","sal2","sal1","sal3"] 50']), True)]),
    'tp1-objetos': dict(
        destino='tp/tp1-objetos-logistica-resuelto.pdf', titulo='Trabajo práctico 1 · Programación orientada a objetos (logística, 2024)',
        plan=[
            (1, 'resalta', 'costoTotalCarga', ''),
            (1, 'der', 'hoja de ruta y si su origen es diferente al destino.', 'isKindOf: HojaRuta and: [origen ~= destino]'),
            (1, 'der', 'existe otro envío para el mismo mes y año.', 'existeEnvioParaMes:anio: not'),
            (1, 'der', 'bulto que se transporta.', 'base + bultos × 250'),
            (1, 'der', 'valor fijo adicional de 1000 dólares por cada tonelada transportada.', '1 o 3: 40 % · 2: 1000 × ton'),
            (1, 'der', 'como colaborador externo.', 'select: destino → Σ costoTotalCarga'),
            (1, 'der', 'colaborador externo y menor o igual al segundo colaborador externo.', 'Aereo y between:and:'),
            (1, 'der', 'El listado deberá estar ordenado de mayor a menor por costo total de carga.', 'asSortedCollection: [a >= b]'),
            (1, 'der', 'colaboradores.', 'anySatisfy:'),
        ],
        filas=lambda: [('1 a 4', '100', bloque_st('tp1-objetos'))]),
    'tp2-funcional': dict(
        destino='tp/tp2-funcional-seguros-resuelto.pdf', titulo='Trabajo práctico 2 · Programación funcional (seguros, 2024)',
        plan=[
            (1, 'der', 'Resultado esperado: 300', '1 % de la valuación'),
            (3, 'der', 'Resultado esperado: True', 'km < 20'),
            (3, 'der', 'Resultado esperado: 5000', 'reusa es_0Km'),
            (4, 'der', 'Resultado esperado: -1', 'guardas; otro → −1'),
            (4, 'der', 'Resultado esperado: 600', 'base + póliza + 0 km'),
            (5, 'der', 'Resultado esperado: [2250, 1250, 1800, 1625, 4800]', 'largos distintos → []'),
            (5, 'der', 'Resultado esperado:  10250', 'recursiva; inválido → −1'),
            (6, 'der', 'Resultado esperado: ["XWZ456", "RED584"]', 'antigüedad > 20'),
            (7, 'der', 'al monto indicado por parámetro.', 'recursiva: precio > monto → 1 + …'),
            (8, 'der', 'antigüedad mayor a 20 años.', '[(p, a <= 20) | (p, a) <- l]'),
        ],
        filas=lambda: [('1 a 7', '100', bloque_hs('tp2-funcional.hs', [
            'precio_base_seguro 30000', 'precio_base_seguro (-35000)', 'monto_tipo_poliza 30000 "TB"', 'monto_tipo_poliza 30000 "TR"', 'es_0Km 15', 'es_0Km 250', 'monto_0Km 15',
            'porcentaje_comision "ven_03"', 'porcentaje_comision "ven_00"', 'precio_final_seguro 30000 "TB" 15', 'precio_final_seguro 30000 "TR" 250',
            'lista_comisiones [45000, 25000, 30000, 25000, 80000] ["ven_01", "ven_01", "ven_02", "ven_03", "ven_02"]', 'lista_comisiones [45000] ["ven_01", "ven_02"]',
            'comision_vendedor "ven_01" [45000, 25000, 30000, 25000, 80000]', 'comision_vendedor "pepe" [45000, 25000, 30000, 25000, 80000]',
            'lista_vehiculos_rechazados [("AD888GE", 6), ("XWZ456", 25), ("AA564PE", 9), ("RED584", 23), ("EDR894", 20)]',
            'cantidad_patentes [("AD888GE", 5360), ("XWZ456", 600), ("AA564PE", 12000)] 1000', 'lista_vehiculos [("AD888GE", 6), ("XWZ456", 25), ("EDR894", 20)]']))]),
    'tp3-logico': dict(
        destino='tp/tp3-logico-alfajores-resuelto.pdf', titulo='Trabajo práctico 3 · Programación lógica (alfajores, 2024)',
        plan=[
            (3, 'der', 'regla2/5.', 'ciclo + tipo_alfajor + regla1'),
            (3, 'der', 'regla1/2. Regla sugerida: regla3/0.', '(Extras == [] ; regla1 > 1500), !'),
            (3, 'der', 'sugerida: regla4/2.', 'kilos × precio por kg'),
            (4, 'der', 'deberá generar deberá tener 4 tuplas). Reutilizar la regla5/2. Regla sugerida: regla6/1.', 'findall'),
            (6, 'der', 'regla7/2.', 'findall: kilos > 200'),
            (6, 'der', 'Regla sugerida: regla8/2.', "member('D', Extras) + length"),
        ],
        filas=lambda: [('1 a 8', '100', bloque_pl('tp3-logico.pl', ['regla1(1, Unidades)', 'regla2(4, Desc, Dia, Mes, Unidades)', 'regla3', 'regla4(1, Importe)', "regla5('MT', Total)",
                                                                   'regla6(Lista)', "regla7('MT', Ciclos)", "regla8('TDL', Cantidad)"], todo=True))]),
}


def hoja_anotada(nombre, tmp, chromium):
    import pymupdf
    cfg = HOJAS[nombre]
    src = pymupdf.open(os.path.join(FUENTES, nombre + '.pdf'))
    out = pymupdf.open()
    out.insert_pdf(src)                                             # la hoja de la cátedra, en blanco
    if cfg['plan']:
        por_hoja = IP.marcas(src, cfg['plan'])
        for n, l_ in por_hoja.items():
            for m in l_:
                if '_atras' in m: print(f'  {nombre}: hoja {n + 1}: va «(sigue atrás)»: {m["_atras"]}')
        anotada = os.path.join(tmp, nombre + '-anotada.pdf')
        A.anotar_pdf(src, {n: [m for m in l_ if 'fijo' in m or 'm' in m or set(m) <= {'libres'}] for n, l_ in por_hoja.items()}, anotada, cfg['titulo'])
        an = pymupdf.open(anotada)
        for n in sorted(por_hoja):                                  # solo las hojas que tienen algo escrito a mano
            out.insert_pdf(an, from_page=n, to_page=n)
    dev = os.path.join(tmp, nombre + '-dev.pdf')
    SP.a_pdf(dev_html(cfg['titulo'], cfg['filas']()), dev, chromium, CSS)
    out.insert_pdf(pymupdf.open(dev))
    crudo = os.path.join(tmp, nombre + '.pdf'); out.save(crudo)
    guardar(crudo, os.path.join(MAT, cfg['destino']), 'Paradigmas · ' + cfg['titulo'] + ' (resuelto)')


# ═════════════════════ los ZIP con el código ═════════════════════
ZIPS = {
    'p1/practico/codigo-smalltalk-1er-parcial.zip': ['p1-2024-jugueteria.st', 'p1-2024-jugueteria-playground.txt', 'p1-caso-1-examenes.st', 'p1-caso-1-examenes-playground.txt',
                                                      'p1-caso-3-aviones.st', 'p1-caso-3-aviones-playground.txt'],
    'p2/practico/codigo-prolog-y-haskell-2do-parcial.zip': ['p2-2024-tema-b.pl', 'p2-2024-tema-b.hs', 'p2-2024-recuperatorio.pl', 'p2-2024-recuperatorio.hs',
                                                            'p2-caso-1.pl', 'p2-caso-1.hs', 'p2-caso-2-2021.pl', 'p2-caso-2-2021.hs',
                                                            'p2-modelo-2018-recuperatorio.pl', 'p2-modelo-2018-recuperatorio.hs', 'p2-modelo-2021-envios.pl',
                                                            'p2-modelo-2021-envios.hs', 'p2-modelo-2022-cine.pl', 'p2-modelo-2022-cine.hs'],
    'tp/codigo-tp.zip': ['tp1-objetos.st', 'tp1-objetos-playground.txt', 'tp2-funcional.hs', 'tp3-logico.pl'],
}


def zips():
    for dest, archivos in ZIPS.items():
        ruta = os.path.join(MAT, dest)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with zipfile.ZipFile(ruta, 'w', zipfile.ZIP_DEFLATED) as z:
            for a in archivos:
                info_ = zipfile.ZipInfo(a, date_time=(2024, 7, 1, 0, 0, 0))
                info_.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info_, open(os.path.join(SOL, a), 'rb').read())
        print(os.path.relpath(ruta, RAIZ), len(archivos), 'archivos')


def main():
    solo = sys.argv[1:]
    ST.escribir_todos()
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for f in (parcial1_2024, parcial2_2024_tema_b, recuperatorio_2024):
            if not solo or f.__name__ in solo: f(tmp, chromium)
        for nombre in HOJAS:
            if not solo or nombre in solo: hoja_anotada(nombre, tmp, chromium)
    if not solo or 'zips' in solo: zips()


if __name__ == '__main__':
    main()
