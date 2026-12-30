#!/usr/bin/env python3
"""Bases de Datos (19), 3º parcial: los parciales teóricos de SQL de Gestión de Datos (2007 a 2013), en papel y resueltos a mano.
Son las hojas de la cátedra pasadas en limpio, una página por examen, todas en un solo PDF:
 - Parte teórica, segundo parcial, 16/06/2007 (portabilidad, composición externa con *=, subconsultas, supresión, concurrencia).
 - Parte teórica, segundo parcial, 14/06/2008 (CREATE TABLE, cerramiento, autocomposición externa, funciones de columna).
 - Evaluación parcial, teórico, 18/06/2011 (interbloqueo, DDL, vistas, UPDATE, restricciones, regla de procesamiento).
 - Evaluación parcial, 16/06/2012 (funciones de columna con y sin agrupar, características de SQL, compensación, INSERT…).
 - Evaluación parcial, teórico, 15/06/2013 (condiciones de búsqueda, composición, transacciones, referencia externa…).
 - Recuperatorio del 2do. parcial, teórico, 29/06/2013 (constraints, cerramiento, vistas actualizables, disparadores…).
 - 2º parcial GDA, teórico (dos temas sin fecha): composición externa, regla de procesamiento, vistas, transacciones.
Las respuestas van a mano debajo de cada pregunta (se contestan todas, aunque la hoja pida dejar una); las tablas para
completar, completadas a mano; abajo de la línea punteada, las cuentas de las funciones de columna.
Uso, desde la raíz:  python3 herramientas/quiz/bdd_teoricos.py
"""
import html, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bdd_papel as B                                       # noqa: E402
from bdd_papel import mano, sql                             # noqa: E402

DEST = os.path.join(B.MAT, 'p3', 'parciales', 'teoricos-sql-2007-2013-resueltos.pdf')
E = html.escape


# ───────────────────────── encabezados ─────────────────────────
def _esc(lineas, cl='uni'):
    return f'<div class="{cl}"><img src="{B.SP.escudo_uri()}"><div>' + '<br>'.join(lineas) + '</div></div>'


def cab_eval(sub, datos, nota_abajo=False):
    """la hoja «EVALUACIÓN PARCIAL» (2011 a 2013): escudo, título al centro y los datos a la derecha"""
    h = (f'<div class="tt"><div class="cabE">{_esc(("Universidad Tecnológica Nacional", "Facultad Regional Córdoba", "Ing. en Sistemas de Información"))}'
         f'<div class="tit"><div class="t1">EVALUACIÓN PARCIAL</div>{sub}</div><div class="datos">{datos}</div></div><hr class="g">')
    if nota_abajo:
        h += '<div class="nota2">Nota: ………. (……………………………)</div>'
    return h + '<div class="alu"><span>Apellido y Nombres: ………………………………………………………………</span><span>Legajo:……………………</span></div>'


def reglas(items, numeradas=False, titulo='Teórico 50%'):
    li = ''.join(f'<li>{t}</li>' for t in items)
    lista = f'<ol class="reg">{li}</ol>' if numeradas else f'<ul class="reg">{li}</ul>'
    return f'<div class="t50">{titulo}</div>{lista}'


REGLAS6 = ['De las 6 (seis) preguntas teóricas <b>debes responder sólo 5(cinco)</b>. Encierra con un círculo el número de la pregunta que no responderás.',
           'Si contestas todas las preguntas, el docente no corregirá la última <b>(número 6).</b>',
           'Las 5(cinco) preguntas a responder tienen igual puntaje.',
           'Responde con lapicera, porque no se aceptan respuestas en lápiz.']


def pie_eval(ciclo, hoja='1 de 1'):
    return (f'<div class="pieE"><div>Ciclo lectivo: {ciclo}<div class="f">F0025-W-201102</div></div><div>Hoja: {hoja}</div></div>')


def cab_gda():
    """«2º PARCIAL GDA - TEÓRICO» (los dos temas sin fecha, todo en Times)"""
    return ('<div class="tt tnr"><div class="cabG">' + _esc(('Universidad Tecnológica Nacional', 'Facultad Córdoba', 'Cátedra Gestión de Datos'), 'uniG')
            + '<div class="tG">2º PARCIAL GDA - TEÓRICO</div></div><hr class="g">'
            '<div class="aluG">Apellido y Nombres: ………………………………………………Legajo:…………. Profesor: ……………………</div>'
            '<div class="aluG">Curso:<span class="caja"></span></div>'
            '<p class="notaG"><b>Nota:</b> De las 5 (cinco) preguntas teóricas <b>debes contestar sólo 4 (cuatro)</b> y encierra con un círculo el número '
            'de la pregunta que no responderás. Si contestas todas las preguntas el docente no corregirá la pregunta 5.</p>'
            '<p class="t50G"><b>Teórico 50%</b> (las 4 preguntas a responder tienen igual puntaje)</p>')


def cab_pt(fecha):
    """«PARTE TEORICA - Segundo Parcial» (2007 y 2008)"""
    return ('<div class="tt"><div class="cabP">' + _esc(('Universidad Tecnológica Nacional', 'Facultad Córdoba', 'Cátedra Gestión de Datos'), 'uniP')
            + '<div class="cursoP">Curso:<div>3K……</div></div></div>'
            f'<div class="tP">PARTE TEORICA - Segundo Parcial – {fecha}</div>'
            '<div class="aluP">Apellido y Nombres: ………………………………………………Legajo:…………………Profesor…………………………</div>')


# ───────────────────────── lo impreso y lo escrito ─────────────────────────
def p(n, texto, *resp, sep='.'):
    return f'<div class="pq"><span class="n">{n}{sep}</span>{texto}</div>' + ''.join(f'<div class="rq">{r}</div>' for r in resp)


def tsql(t):
    return f'<pre class="tsql">{E(t.strip(chr(10)))}</pre>'


def tabla(enc, filas, der=(), cl='td', cap=None):
    h = f'<table class="{cl}">' + (f'<tr><th colspan="{len(enc)}">{cap}</th></tr>' if cap else '') + '<tr>' + ''.join(f'<th>{e}</th>' for e in enc) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td{" class=d" if i in der else ""}>{c}</td>' for i, c in enumerate(f)) + '</tr>'
    return h + '</table>'


def m(t):
    """lo escrito a mano adentro de una celda"""
    return f'<span class="mc">{t}</span>'


def grilla_res(enc, valores, rotulo=True):
    """la tabla «Escribir resultado» de la hoja, completada a mano"""
    h = f'<table class="res{"" if rotulo else " b"}"><tr>' + ('<th class="vac"></th>' if rotulo else '') + ''.join(f'<th>{e}</th>' for e in enc) + '</tr><tr>'
    h += ('<th class="rot">Escribir<br>resultado</th>' if rotulo else '') + ''.join(f'<td>{m(v)}</td>' for v in valores) + '</tr></table>'
    return h


def pasos(*ps):
    return mano(*[f'<b>{i}.</b> {t}' for i, t in enumerate(ps, 1)])


def dev(titulo, filas):
    return B.desarrollo(titulo, filas)


# respuestas que se repiten en varias hojas (cada hoja la tiene escrita entera)
def r_comp_ext(ej):
    return mano('Composición externa: une dos tablas y, además de las filas que tienen pareja, <b>conserva las filas que no la tienen</b> '
                'y completa con NULL las columnas de la otra tabla. La interna, en cambio, las pierde.',
                '• <b>Izquierda</b> (LEFT OUTER JOIN): todas las filas de la tabla de la izquierda.',
                '• <b>Derecha</b> (RIGHT OUTER JOIN): todas las filas de la tabla de la derecha.',
                '• <b>Completa</b> (FULL OUTER JOIN): todas las filas de las dos tablas.', ej)


def r_transaccion():
    return mano('<b>Transacción</b>: secuencia de una o más sentencias SQL que forman una unidad de trabajo: se ejecutan <b>todas o ninguna</b>. '
                'Empieza sola con la primera sentencia (o con START TRANSACTION) y termina con:',
                '• <b>COMMIT</b>: confirma; los cambios quedan permanentes y se ven en las demás transacciones.',
                '• <b>ROLLBACK</b>: deshace todos los cambios desde el inicio de la transacción.',
                '<b>Punto de guarda</b> (SAVEPOINT nombre): una marca intermedia dentro de la transacción. Con '
                '<b>ROLLBACK TO SAVEPOINT nombre</b> se deshace solo lo hecho después de la marca, sin perder lo anterior.')


def r_vista_actualizable():
    return mano('Según ANSI/ISO, una vista es actualizable si:',
                '• no tiene <b>DISTINCT</b> (no se eliminan filas repetidas);',
                '• el FROM tiene <b>una sola tabla</b>, y esa tabla es actualizable;',
                '• cada columna del SELECT es una <b>columna simple</b> de la tabla (sin expresiones ni funciones de columna);',
                '• el WHERE <b>no tiene subconsultas</b>;',
                '• no tiene <b>GROUP BY</b> ni <b>HAVING</b>.',
                'Así cada fila de la vista corresponde a una sola fila de la tabla base.')


def r_ddl():
    return mano('Las sentencias DDL definen la estructura de la base (se guardan en el catálogo):',
                '• <b>CREATE</b>: crea un objeto nuevo.',
                '• <b>ALTER</b>: cambia su definición (agregar o quitar columnas o restricciones).',
                '• <b>DROP</b>: lo elimina con su definición.',
                'Objetos: <b>tablas, vistas, índices, dominios</b>, también esquemas, aserciones y disparadores.')


def r_problemas_ri():
    return mano('• <b>Insertar una fila hija</b> con una clave foránea que no existe en la tabla padre.',
                '• <b>Actualizar la clave foránea</b> de una fila hija a un valor que no existe en la padre.',
                '• <b>Suprimir una fila padre</b> que tiene filas hijas: las hijas quedan huérfanas.',
                '• <b>Actualizar la clave primaria</b> de una fila padre con hijas: también quedan huérfanas.',
                'Los dos primeros el DBMS los rechaza; para los otros dos se fijan reglas (RESTRICT, CASCADE, SET NULL, SET DEFAULT).')


def r_cerramiento(def_=True):
    h = []
    if def_:
        h.append('<b>Cerramiento</b> (bloqueo): el DBMS bloquea los datos que usa una transacción para que otra no los cambie '
                 'hasta que la primera termine con COMMIT o ROLLBACK. Las demás esperan; así se evitan los problemas de concurrencia.')
    h += ['• <b>Tamaño del cerramiento</b>: qué se bloquea (base, tabla, página o fila). Más chico, más concurrencia pero más trabajo para el DBMS.',
          '• <b>Tiempo de espera</b> (timeout): cuánto espera una transacción por un dato bloqueado antes de recibir un error.']
    return mano(*h)


def r_concurrencia(n=3):
    items = ['• <b>Actualización perdida</b>: dos transacciones leen el mismo dato y graban; la segunda pisa lo que grabó la primera.',
             '• <b>Datos no comprometidos</b> (lectura sucia): una lee lo que otra cambió y todavía no confirmó; si la otra hace ROLLBACK, leyó algo que nunca existió.',
             '• <b>Datos inconsistentes</b>: una lee dos veces el mismo dato y obtiene valores distintos porque otra lo cambió en el medio.',
             '• <b>Inserción fantasma</b>: al repetir una consulta aparecen filas nuevas que insertó otra transacción.']
    return mano(*items[:n], 'Se evitan con transacciones y cerramiento (bloqueo) de los datos.')


# ───────────────────────── 16/06/2007 ─────────────────────────
def t2007():
    h = cab_pt('16/06/2007')
    h += ('<div class="t50P">Teórico 50%</div><div class="notasP">Notas:</div><ul class="regT"><li>Las 5 (cinco) preguntas a responder tienen igual puntaje.</li>'
          '<li>Responde con lapicera, porque no se aceptan respuestas en lápiz.</li></ul>')
    h += '<div class="tnr">'
    h += p('1', 'Existen ciertos aspectos que hacen que la portabilidad sea un mito. Comente porque <b><i>Códigos de error</i></b> y <b><i>Tablas de Sistema</i></b>, alimentan ese mito.',
           mano('• <b>Códigos de error</b>: el estándar no fijaba qué código devuelve cada error; cada DBMS tiene los suyos. Un programa que '
                'controla errores (SQLCODE) hay que cambiarlo al pasar a otro motor. SQL2 agregó SQLSTATE para unificarlos.',
                '• <b>Tablas de sistema</b> (catálogo): cada DBMS guarda la descripción de la base en tablas propias, con nombres y columnas distintos. '
                'Las consultas y herramientas que leen el catálogo no se pueden llevar de un motor a otro (SQL2 propuso INFORMATION_SCHEMA).'), sep='.-')
    h += p('2', 'Escribe el resultado que obtendrías al aplicar la siguiente consulta sobre las tablas Clientes y Pedidos.'
           + tsql('SELECT P.numped, P.Codcli, C.apellido, P.fecha\n FROM  Pedidos P, Clientes C\nWHERE P.CodCli * = C.CodCli')
           + '<div class="dos">' + tabla(['CodCli', 'Apellido'], [['47856', 'Barranco'], ['50123', 'Cestafe'], ['49327', 'Rennella'], ['49343', 'Iglesias'], ['49318', 'Juárez']],
                                      der=(0,), cap='Clientes C')
           + tabla(['NumPed', 'CodCli', 'Fecha'], [['4567', '49327', '23/04/2007'], ['4568', 'Null', '23/04/2007'], ['4569', 'Null', '25/04/2007'], ['4570', '49343', '26/04/2007']],
                   der=(0, 1, 2), cap='Pedidos P') + '</div>',
           mano('<b>*=</b> es la composición externa <b>izquierda</b>: salen todos los pedidos, aunque no tengan cliente.')
           + tabla(['numped', 'Codcli', 'apellido', 'fecha'], [[m('4567'), m('49327'), m('Rennella'), m('23/04/2007')], [m('4568'), m('Null'), m('Null'), m('23/04/2007')],
                                                              [m('4569'), m('Null'), m('Null'), m('25/04/2007')], [m('4570'), m('49343'), m('Iglesias'), m('26/04/2007')]], cl='tm'), sep='.-')
    h += p('3', 'Nombre las diferencias entre una subconsulta y una sentencia Select real.',
           mano('• La subconsulta devuelve <b>una sola columna</b> (salvo en EXISTS, donde da igual).',
                '• <b>No puede tener ORDER BY</b>: su resultado no se muestra, lo usa la consulta principal.',
                '• Puede usar <b>referencias externas</b>: columnas de las tablas de la consulta principal.',
                '• No puede ser la <b>UNION</b> de varios SELECT.',
                '• Va dentro de un WHERE o un HAVING, como parte de una condición de búsqueda.'), sep='.-')
    h += p('4', 'Nombre y describa las reglas de supresión. <mark>¿Cuál regla adoptará un motor si no se indica ninguna?</mark>',
           mano('Qué pasa con las filas hijas cuando se suprime la fila padre:',
                '• <b>RESTRICT</b>: no deja suprimir la padre mientras tenga hijas.',
                '• <b>CASCADE</b>: suprime también las filas hijas.',
                '• <b>SET NULL</b>: pone NULL en la clave foránea de las hijas.',
                '• <b>SET DEFAULT</b>: pone el valor por defecto en la clave foránea de las hijas.',
                'Si no se indica ninguna, el motor aplica <b>RESTRICT</b>.'), sep='.-')
    h += p('5', '¿Qué problemas se pueden presentar si no se manejan en forma adecuada las transacciones concurrentes? Nombre y describa 3(tres) problemas.',
           r_concurrencia(3), sep='.-')
    return h + '</div></div>'


# ───────────────────────── 14/06/2008 ─────────────────────────
def t2008():
    h = cab_pt('14/06/2008')
    h += ('<div class="t50P">Teórico 50%</div><div class="notasP ar">Nota:</div><ul class="regP">'
          '<li>De las 6 (seis) preguntas teóricas <b>debes responder sólo 5(cinco)</b> y encierra con un círculo el número de la pregunta que no responderás.</li>'
          '<li>Si contestas todas las preguntas, el docente no corregirá la última <b>(número 6).</b></li>'
          '<li>Las 5(cinco) preguntas a responder tienen igual puntaje...</li>'
          '<li>Responde con lapicera, porque no se aceptan respuestas en lápiz.</li></ul>')
    h += '<div class="tnr">'
    h += p('1', 'Hay una serie de especificaciones que se pueden hacer al crear una nueva tabla en una base de datos. Nombra y describe 4(cuatro) de ellas.',
           mano('• <b>Definición de columnas</b>: nombre, tipo de dato y si admite nulos (NOT NULL = dato requerido).',
                '• <b>Valor por defecto</b> (DEFAULT): el que toma la columna si el INSERT no la nombra.',
                '• <b>Clave primaria</b> (PRIMARY KEY): identifica cada fila; única y no nula.',
                '• <b>Clave foránea</b> (FOREIGN KEY … REFERENCES): con sus reglas de supresión y actualización.',
                '• También <b>UNIQUE</b> (otra clave candidata) y <b>CHECK</b> (condición que debe cumplir cada fila).'))
    h += p('2', 'Para evitar problemas de interbloqueo por transacciones concurrentes el DBA puede fijar una serie de parámetros de cerramiento. Nombra y describe 2 (dos) de ellos.',
           mano('• <b>Tamaño del cerramiento</b>: base, tabla, página o fila. Bloquear menos datos deja trabajar a más transacciones a la vez.',
                '• <b>Tiempo de espera</b> (timeout): pasado ese tiempo esperando un dato bloqueado, la sentencia falla y la transacción no queda trabada.',
                '(Otros: <b>número de cerramientos</b> que puede tener una transacción y <b>escalada</b>: cuando son muchos, pasa a bloquear la tabla entera.)'))
    h += p('3', 'Escribe el resultado que obtendrías al aplicar la siguiente consulta sobre la tabla Empleados, según el SQL estándar.'
           + tsql('SELECT E.Id, E.Apellido, E.Direccion, J.Apellido, J.Nombres\nFROM  Empleados E, Empleados J\nWHERE E.Id_jefe * = J.Id\nAND E.Direccion IS NOT NULL', )
           + '<div class="capT">EMPLEADOS</div>'
           + tabla(['Id', 'Apellido', 'Nombres', 'Direccion', 'Id_jefe'],
                   [['1562', 'Alvarez', 'Ana María', 'Av. Colón 1235', '1569'], ['1563', 'Comisso', 'José', 'Fructuoso Rivera 19', '1454'],
                    ['1552', 'López', 'Rubén Osvaldo', 'Av.Juan B.Justo 290', '1560'], ['1569', 'Bianchi', 'Rosa', 'Avellaneda 890', 'Null'],
                    ['1560', 'Roviralta', 'Marcelo', '27 de Abril 997', '1454'], ['1454', 'Alonso', 'Luis', 'Null', '1569']]),
           mano('Autocomposición externa izquierda (cada empleado con su jefe; Bianchi sale aunque no tenga). Alonso no sale: no tiene dirección.')
           + tabla(['E.Id', 'E.Apellido', 'E.Direccion', 'J.Apellido', 'J.Nombres'],
                   [[m('1562'), m('Alvarez'), m('Av. Colón 1235'), m('Bianchi'), m('Rosa')], [m('1563'), m('Comisso'), m('Fructuoso Rivera 19'), m('Alonso'), m('Luis')],
                    [m('1552'), m('López'), m('Av. Juan B. Justo 290'), m('Roviralta'), m('Marcelo')], [m('1569'), m('Bianchi'), m('Avellaneda 890'), m('Null'), m('Null')],
                    [m('1560'), m('Roviralta'), m('27 de Abril 997'), m('Alonso'), m('Luis')]], cl='tm'))
    h += p('4', 'Dada la siguiente tabla, con los valores allí indicados:'
           + tabla(['NumArt', 'Descripcion', 'StoMax', 'StoAct', 'StoMin', 'Precio'],
                   [['156023', 'Escritorio', 'Null', 'Null', '5', 'Null'], ['156038', 'Mesa', '15', 'Null', '3', 'Null'], ['145562', 'Silla AA', '40', 'Null', '10', 'Null'],
                    ['178562', 'Banco largo', '20', 'Null', '5', 'Null'], ['156001', 'Sillón', 'Null', 'Null', '1', 'Null'], ['145654', 'Banco Corto', '30', 'Null', '10', 'Null']],
                   der=(0, 2, 3, 4, 5))
           + '<p class="sub">Se pide que indiques los resultados después de aplicar las funciones mostradas en la siguiente tabla</p>'
           + grilla_res(['Count (*)', 'Sum(StoMax-StoMin)', 'Avg(StoAct)', 'Avg(StoMax)', 'Count(Precio)'], ['6', '77 <span class="atras">(sigue atrás)</span>', 'Null', '26,25', '0'], rotulo=False))
    h += p('5', 'Explica test de existencia y test cuantificados utilizados en subconsultas.',
           mano('• <b>Test de existencia</b> (EXISTS): es verdadero si la subconsulta devuelve <b>al menos una fila</b>; NOT EXISTS, si no devuelve ninguna. '
                'Importa si hay filas, no qué columnas (se suele poner SELECT *). Casi siempre lleva una referencia externa.',
                '• <b>Tests cuantificados</b>: comparan un valor con cada valor de la columna que devuelve la subconsulta.',
                '&nbsp;&nbsp;<b>ANY</b> (o SOME): verdadero si la comparación se cumple con <b>alguno</b>. <b>ALL</b>: si se cumple con <b>todos</b>.',
                '&nbsp;&nbsp;Ej.: precio > ALL (SELECT precio …) = mayor que todos.'))
    h += p('6', 'Cita el uso de las sentencias DDL en SQL e indica con que objetos puedes trabajar en esas sentencias.', r_ddl())
    h += '</div>'
    h += dev('Parte teórica · Segundo parcial · 14/06/2008', [
        ('4', '', mano('Las funciones de columna <b>ignoran los nulos</b>; COUNT(*) cuenta filas.',
                       '• Sum(StoMax − StoMin): si StoMax es Null la resta da Null y no se suma: (15−3) + (40−10) + (20−5) + (30−10) = 12 + 30 + 15 + 20 = <b>77</b>.',
                       '• Avg(StoMax) = (15 + 40 + 20 + 30) / 4 = 105 / 4 = <b>26,25</b> (se divide por los 4 valores no nulos, no por 6).',
                       '• Avg(StoAct): todos Null → <b>Null</b>.  • Count(Precio): todos Null → <b>0</b> (COUNT nunca da Null).'))])
    return h + '</div>'


# ───────────────────────── 18/06/2011 ─────────────────────────
def t2011():
    h = cab_eval('<div class="t2">Gestión de Datos</div><div class="t3">Teórico</div>',
                 'Puntos: ………….<br>Curso: …………….<br>Fecha: 18/06/2011<br>Docente: ……………………………………', nota_abajo=True)
    h += reglas(REGLAS6)
    h += '<div class="tnr">'
    h += p('1', 'Define el concepto de interbloqueo en transacciones con Bases de Datos e indica cómo puede reaccionar el DBMS ante dicha situación.',
           mano('<b>Interbloqueo</b> (deadlock): dos o más transacciones se esperan entre sí. A bloqueó el dato X y pide Y; B bloqueó Y y pide X. '
                'Ninguna puede seguir.',
                'El DBMS lo <b>detecta</b> (revisa periódicamente quién espera a quién), elige una transacción como <b>víctima</b>, le hace '
                '<b>ROLLBACK</b> y libera sus cerramientos; la otra continúa. Al programa de la víctima le devuelve un error para que la reintente.'))
    h += p('2', 'Nombra y explica el efecto de cada sentencia DDL en SQL, incluyendo cuatro tipos de objetos con los que se puede trabajar en esas sentencias.', r_ddl())
    h += p('3', '¿Qué es una vista? Indica tres ventajas de utilizarlas.',
           mano('<b>Vista</b>: una tabla virtual definida por una consulta que se guarda en el catálogo. No guarda datos: el DBMS ejecuta la consulta cada vez que se usa.',
                '• <b>Seguridad</b>: cada usuario ve solo las filas y columnas que le corresponden.',
                '• <b>Simplicidad</b>: una consulta de varias tablas se usa como si fuera una sola tabla.',
                '• <b>Aislamiento de cambios</b>: si cambia la tabla base, se ajusta la vista y los programas no cambian.'))
    h += p('4', 'Indica la sintaxis de la sentencia UPDATE, indicando las tres formas de utilizarla y el efecto de cada una.',
           sql('UPDATE tabla\nSET columna1 = expresión1 [, columna2 = expresión2 …]\n[WHERE condición]'),
           mano('• <b>Sin WHERE</b>: actualiza <b>todas</b> las filas de la tabla.',
                '• <b>Con búsqueda</b> (WHERE condición): solo las filas que cumplen la condición.',
                '• <b>Con subconsulta</b> en el WHERE: las filas que cumplen una condición sobre otra tabla. Ej.: WHERE CodCli IN (SELECT …).'))
    h += p('5', 'Nombra y describe cuatro restricciones de integridad que pueden definirse con SQL.',
           mano('• <b>Datos requeridos</b>: NOT NULL, la columna no puede quedar vacía.',
                '• <b>Comprobación de validez</b>: CHECK o dominios, los valores posibles (ej. nota BETWEEN 1 AND 10).',
                '• <b>Integridad de entidad</b>: PRIMARY KEY, única y no nula en cada fila.',
                '• <b>Integridad referencial</b>: FOREIGN KEY, el valor tiene que existir como clave primaria en la tabla referenciada.'))
    h += p('6', 'Describe la regla de procesamiento de la siguiente consulta:'
           + tsql('SELECT P.Codcli, C.Apellido, COUNT(P.CodCli)\nFROM  Pedidos P, Clientes C\nWHERE P.CodCli = C.CodCli\n   AND YEAR(P.Fecha)=2011\nGROUP BY P.CodCli, C.Apellido\nHAVING COUNT(P.CodCli) > 3\nORDER BY COUNT(P.CodCli)'),
           pasos('<b>FROM</b>: producto cartesiano de Pedidos y Clientes.',
                 '<b>WHERE</b>: quedan las filas en que el pedido es de ese cliente (P.CodCli = C.CodCli) y del año 2011.',
                 '<b>GROUP BY</b>: un grupo por cliente (CodCli y Apellido).',
                 '<b>HAVING</b>: quedan solo los grupos con más de 3 pedidos.',
                 '<b>SELECT</b>: una fila por grupo con el código, el apellido y la cantidad de pedidos.',
                 '<b>ORDER BY</b>: ordena por la cantidad de pedidos, de menor a mayor.'),
           mano('Resultado: los clientes con más de 3 pedidos en 2011 y cuántos hicieron.'))
    h += '</div>' + pie_eval('2011- Turno: Unificado', '2 de 2')
    return h + '</div>'


# ───────────────────────── 16/06/2012 ─────────────────────────
def t2012():
    h = cab_eval('<div class="t2">Gestión de Datos</div><div class="t3">Práctico</div>',
                 'Puntos: ………. (…………………)<br>Curso: ………. Fecha: 16/06/2012<br>Docente: ……………………………………')
    h += reglas(REGLAS6)
    h += '<div class="tnr">'
    h += p('1', 'Dada la siguiente tabla indica el resultado que devolvería cada función.'
           + tabla(['NroSuc', 'NroFac', 'CodCliente', 'NroVend', 'MontoTot', 'Observacion', 'FechaFac'],
                   [['0001', '00770956', 'M01', '5', '500.00', 'Null', '20/01/2004'], ['0001', '00770957', 'C02', '4', '100.00', 'Null', '20/01/2004'],
                    ['0002', '00003409', 'F11', '7', '200.00', 'Null', '30/01/2004'], ['0001', '00000123', 'M03', '5', '150.00', 'Null', '21/01/2004'],
                    ['0002', '00000782', 'G03', 'Null', '300.00', 'Null', '31/01/2004'], ['0001', '00770958', 'M01', '4', '120.00', 'Null', '21/01/2004'],
                    ['0002', '00000783', 'H08', '7', 'Null', 'Null', 'Null'], ['0001', '00770959', 'D09', '4', '300.00', 'Null', '21/01/2004']],
                   der=(3, 4, 5, 6), cl='td big')
           + grilla_res(['COUNT(NroVend)', 'COUNT(Observacion)', 'COUNT( DISTINCT NroSuc)', 'AVG(MontoTot)', 'COUNT( DISTINCT FechaFac)'],
                        ['7', '0', '2', '238,57', '4'])
           + grilla_res(['MIN(FechaFac)', 'AVG(Monto)<br><b>Agrupado por NroVend</b>', 'AVG(MontoTot)<br><b>Agrupado por fechaFac</b>', 'MAX(CodCliente)',
                         'SUM( MontoTotal)<br><b>Agrupado por CodCliente</b>'],
                        ['20/01/2004', '5 → 325<br>4 → 173,33<br>7 → 200<br>Null → 300', '20/01 → 300<br>30/01 → 200<br>21/01 → 190<br>31/01 → 300<br>Null → Null',
                         'M03', 'M01 → 620<br>C02 → 100<br>F11 → 200<br>M03 → 150<br>G03 → 300<br>H08 → Null<br>D09 → 300']),
           mano('<span class="atras">(sigue atrás)</span>'))
    h += p('2', 'Nombra y describe <mark>2 características de SQL</mark>, incluyendo su significado y <mark>3 funciones</mark> en las que colabora con el DBMS.',
           mano('SQL = Structured Query Language (lenguaje estructurado de consultas).',
                '• <b>No procedimental</b> (declarativo): se dice <b>qué</b> datos se quieren, no <b>cómo</b> buscarlos; el DBMS elige el camino.',
                '• <b>Estándar</b> ANSI/ISO: lo usan casi todos los DBMS, así que lo aprendido y los programas se pueden llevar de uno a otro.',
                'Funciones: <b>definición de datos</b> (DDL: crear tablas, vistas), <b>recuperación y manipulación</b> (SELECT, INSERT, UPDATE, DELETE) '
                'y <b>control de acceso</b> (GRANT, REVOKE). También compartición de datos (transacciones) e integridad.'))
    h += p('3', 'Nombra y describe <b>las reglas de compensación</b>, para mantener integridad, cuando se desea suprimir una Asignatura cuando existen Exámenes, de dicha materia, rendidos por Estudiantes.',
           mano('Exámenes tiene la FK cod_asignatura → Asignaturas. Al suprimir una asignatura con exámenes:',
                '• <b>RESTRICT</b>: no deja suprimirla mientras tenga exámenes (es la que se usa si no se indica otra).',
                '• <b>CASCADE</b>: suprime también todos sus exámenes.',
                '• <b>SET NULL</b>: los exámenes quedan con cod_asignatura NULL. No se puede si esa columna es parte de la PK de Exámenes.',
                '• <b>SET DEFAULT</b>: los exámenes pasan a la asignatura por defecto de la columna.'))
    h += p('4', 'Escribe la sintaxis de la instrucción INSERT e indica las posibilidades que ofrece, según la cantidad de filas a insertar, teniendo en cuenta el SQL estándar.',
           mano('• <b>Una fila</b>:'), sql("INSERT INTO tabla [(col1, col2, …)]\nVALUES (valor1, valor2, …)"),
           mano('• <b>Varias filas</b>, las que devuelva una consulta:'), sql('INSERT INTO tabla [(col1, col2, …)]\nSELECT …  FROM …  WHERE …'),
           mano('Si se omite la lista de columnas, van todas en el orden de la tabla; las que no se nombran quedan con NULL o su DEFAULT.'))
    h += p('5', '¿Cuándo se utiliza Composición Externa? Incluye un modelo de datos simple con la sentencia que muestre su finalidad (con WHERE o JOIN).',
           mano('Cuando hay que mostrar también las filas de una tabla que <b>no tienen pareja</b> en la otra; la composición interna las pierde.',
                'CLIENTES (<u>CodCli</u>, Apellido) &nbsp; PEDIDOS (<u>NumPed</u>, Fecha, CodCli FK)',
                'Todos los clientes con sus pedidos, también los que no compraron nada:'),
           sql('SELECT C.CodCli, C.Apellido, P.NumPed, P.Fecha\nFROM Clientes C LEFT JOIN Pedidos P\n     ON C.CodCli = P.CodCli'),
           mano('Con WHERE (sintaxis vieja): WHERE C.CodCli *= P.CodCli. Los clientes sin pedidos salen con NumPed y Fecha en NULL.'))
    h += p('6', 'Describe el test de existencia en SQL.',
           mano('<b>EXISTS</b> (subconsulta) es verdadero si la subconsulta devuelve <b>al menos una fila</b>, y falso si no devuelve ninguna '
                '(NOT EXISTS, al revés). No importa qué columnas devuelve, por eso se escribe SELECT *.',
                'Casi siempre la subconsulta tiene una <b>referencia externa</b> y se evalúa para cada fila de la consulta principal:'),
           sql('SELECT C.Apellido FROM Clientes C\nWHERE EXISTS (SELECT * FROM Pedidos P\n              WHERE P.CodCli = C.CodCli)'),
           mano('= los clientes que hicieron al menos un pedido.'))
    h += '</div>' + pie_eval('2012- Turno: Unificado')
    h += dev('Evaluación parcial · Gestión de Datos · 16/06/2012', [
        ('1', '', mano('Las funciones de columna <b>no cuentan los nulos</b>. Al agrupar, los Null forman un grupo aparte.',
                       '• AVG(MontoTot) = (500 + 100 + 200 + 150 + 300 + 120 + 300) / 7 = 1670 / 7 = <b>238,57</b> (la factura de H08 no tiene monto).',
                       '• Por NroVend: 5 → (500 + 150) / 2 = 325 · 4 → (100 + 120 + 300) / 3 = 173,33 · 7 → 200 (el otro es Null) · Null → 300.',
                       '• Por FechaFac: 20/01 → (500 + 100) / 2 = 300 · 21/01 → (150 + 120 + 300) / 3 = 190 · 30/01 → 200 · 31/01 → 300 · Null → Null.',
                       '• SUM por CodCliente: M01 → 500 + 120 = 620; H08 tiene un solo monto, Null, y SUM de nada es Null.',
                       '• MAX(CodCliente) compara texto: M03 > M01 > H08 > G03 > F11 > D09 > C02.'))])
    return h + '</div>'


# ───────────────────────── 15/06/2013 ─────────────────────────
def t2013():
    h = cab_eval('<div class="t2 b">Gestión de Datos</div><div class="t3">Teórico</div>',
                 'Nota: ………. (…………………)<br>Curso: 3K….. Fecha: 15/06/2013<br>Docente: ……………………………………')
    h += reglas(REGLAS6)
    h += '<div class="tnr">'
    h += p('1', 'Nombra todas las condiciones de búsqueda que conoces para Consultas Simples y explica <mark>3(tres)</mark> de ellas.',
           mano('Comparación, rango, pertenencia a conjunto, correspondencia con patrón y valor nulo (y se combinan con AND, OR, NOT).',
                '• <b>Comparación</b> (=, &lt;&gt;, &lt;, &lt;=, &gt;, &gt;=): compara el valor de una expresión con otro. Ej.: Precio &gt; 1000.',
                '• <b>Rango</b> (BETWEEN a AND b): el valor está entre a y b, con los extremos incluidos.',
                '• <b>Pertenencia a conjunto</b> (IN): el valor es uno de la lista. Ej.: CodSuc IN (1, 3, 7).',
                '• <b>Patrón</b> (LIKE): % = cualquier cadena, _ = un carácter. Ej.: Apellido LIKE \'SCH%\'.',
                '• <b>Valor nulo</b> (IS NULL / IS NOT NULL): con «= NULL» nunca da verdadero.'))
    h += p('2', 'Cuando para resolver una consulta necesito más de una tabla debo hacer la composición de las mismas... ¿Por qué se dice que SQL potencialmente puede perder información? ¿Qué propone SQL para solucionar esto? Describa las opciones disponibles.',
           mano('La composición interna solo devuelve las filas que tienen <b>pareja</b> en la otra tabla: un cliente sin pedidos, o un pedido con la FK en '
                'NULL, no aparece en el resultado. Esa información se pierde.',
                'SQL propone la <b>composición externa</b>, que conserva esas filas y completa con NULL:',
                '• <b>Izquierda</b> (LEFT JOIN): todas las filas de la tabla de la izquierda.',
                '• <b>Derecha</b> (RIGHT JOIN): todas las de la derecha.',
                '• <b>Completa</b> (FULL JOIN): todas las de las dos.'))
    h += p('3', 'Si no hay un manejo adecuado de las transacciones se producirían problemas. <mark>Ejemplifica uno</mark> de ellos y explica cuál debería ser la solución.',
           mano('<b>Actualización perdida</b>: el stock de un artículo es 10. El vendedor A lee 10 y el vendedor B lee 10. A vende 3 y graba 7; B vende 4 y graba 6. '
                'Quedó 6 y tendría que haber quedado 3: la venta de A se perdió.',
                '<b>Solución</b>: cada venta es una transacción y el DBMS usa <b>cerramiento</b> (bloqueo). A bloquea la fila al leerla; B espera hasta que A haga '
                'COMMIT, entonces lee 7 y graba 3.'))
    h += p('4', '¿Qué es una referencia externa? ¿En qué casos es obligatorio usarla? ¿Por qué?',
           mano('Es una columna de una tabla de la <b>consulta principal</b> que se usa dentro de una <b>subconsulta</b>. Hace que la subconsulta se '
                'evalúe de nuevo para cada fila de la principal (subconsulta correlacionada).',
                'Es obligatoria cuando la condición de la subconsulta depende de la fila de afuera, sobre todo en el <b>test de existencia</b>: '
                'sin ella, EXISTS daría lo mismo para todas las filas.'),
           sql('SELECT * FROM Clientes C\nWHERE EXISTS (SELECT * FROM Pedidos P\n              WHERE P.CodCli = C.CodCli)'))
    h += p('5', '¿Cuáles son los cambios con UPDATE que pueden corromper la integridad referencial? Describe las situaciones que pueden ocurrir.',
           mano('• <b>Actualizar la clave foránea de una fila hija</b> con un valor que no existe en la tabla padre: la fila queda apuntando a nada. '
                'El DBMS la rechaza.',
                '• <b>Actualizar la clave primaria de una fila padre</b> que tiene hijas: las hijas quedan huérfanas. Se resuelve con la regla de '
                'actualización: RESTRICT (no deja), CASCADE (cambia también la FK de las hijas), SET NULL o SET DEFAULT.'))
    h += p('6', 'Define el concepto de cerramiento y describe dos parámetros de cerramiento.', r_cerramiento())
    h += '</div>' + pie_eval('2013 Turno: Unificado')
    return h + '</div>'


# ───────────────────────── 29/06/2013 (recuperatorio) ─────────────────────────
def t2013r():
    h = cab_eval('<div class="t2 b">Gestión de Datos</div><div class="t3">Teórico</div><div class="t3">Recuperatorio del 2do. Parcial</div>',
                 'Nota: ………. (…………………)<br>Curso: 3K….. Fecha: 29/06/2013<br>Docente: ……………………………………')
    h += reglas(REGLAS6, numeradas=True)
    h += '<div class="tnr">'
    h += p('1', '¿Cuáles son las constraint que se pueden definir cuando se crea una tabla? Escribe la sintaxis de <mark>dos</mark> de ellas.',
           mano('NOT NULL, DEFAULT, <b>PRIMARY KEY</b>, <b>FOREIGN KEY</b> (REFERENCES), UNIQUE y CHECK.'),
           sql('CONSTRAINT pk_examenes PRIMARY KEY (legajo, cod_materia, fecha)\nCONSTRAINT fk_exa_alu FOREIGN KEY (legajo)\n    REFERENCES Alumnos (legajo) ON DELETE RESTRICT\nCONSTRAINT ck_nota CHECK (nota BETWEEN 1 AND 10)'))
    h += p('2', 'Nombra y describe los niveles de cerramiento que puede definir el DBA.',
           mano('Según cuánto se bloquea:',
                '• <b>Base de datos</b>: toda la base para una transacción. Simple, pero las demás esperan.',
                '• <b>Tabla</b>: la tabla que se usa.',
                '• <b>Página</b>: el bloque de disco que tiene las filas.',
                '• <b>Fila</b>: solo la fila que se lee o se cambia. Es el que más concurrencia permite y el que más cerramientos tiene que manejar.'))
    h += p('3', 'Según el estándar SQL, menciona las condiciones para que una vista sea actualizable.', r_vista_actualizable())
    h += p('4', '¿Qué es un disparador y cuáles son sus ventajas?',
           mano('<b>Disparador</b> (trigger): procedimiento guardado en la base y asociado a una tabla, que el DBMS ejecuta <b>solo</b> cuando hay un INSERT, '
                'UPDATE o DELETE sobre ella (antes o después).',
                'Ventajas: las reglas de negocio quedan en la base y valen para <b>todas</b> las aplicaciones; los programas son más simples; '
                'permite auditar cambios y mantener datos derivados (stock, totales) automáticamente.'))
    h += p('5', 'Indique la regla de procesamiento de la siguiente consulta SQL'
           + tsql('SELECT C.Cod, C.Nom, SUM (F.Total)\nFROM Cliente C, Factura F\nWHERE C.Cod = F.Cli\nAND year( F.Fec)=2012\nGROUP BY C.Cod, C.Nom\nHAVING COUNT(F.nro) > 10\nORDER BY 3'),
           pasos('<b>FROM</b>: producto cartesiano de Cliente y Factura.',
                 '<b>WHERE</b>: quedan las filas en que la factura es del cliente (C.Cod = F.Cli) y del año 2012.',
                 '<b>GROUP BY</b>: un grupo por cliente (Cod y Nom).',
                 '<b>HAVING</b>: quedan los grupos con más de 10 facturas.',
                 '<b>SELECT</b>: una fila por grupo con el código, el nombre y la suma de los totales.',
                 '<b>ORDER BY 3</b>: ordena por la tercera columna (la suma), de menor a mayor.'),
           mano('Resultado: los clientes con más de 10 facturas en 2012 y cuánto les facturaron.'))
    h += p('6', 'Dada la siguiente tabla, con los valores allí indicados:'
           + tabla(['Id_Articulo', 'Descripcion', 'StoMax', 'StoAct', 'StoMin', 'Precio'],
                   [['156023', 'Impresora', '10', 'Null', '5', 'Null'], ['156038', 'Toner', '15', '13', '3', 'Null'], ['145562', 'Memoria', 'Null', 'Null', '10', 'Null'],
                    ['178562', 'Pen Drive', '20', '18', '5', 'Null'], ['156001', 'Disco Fijo', '9', 'Null', '1', 'Null'], ['145654', 'Teclado', '30', '30', '10', 'Null']],
                   der=(0, 2, 3, 4, 5))
           + '<p class="sub">Se pide indicar los resultados en la siguiente tabla si aplicara las funciones mostradas:</p>'
           + grilla_res(['Count (Distinct StoMin)', 'Sum(StoMax-StoAct)', 'Avg(Precio)', 'Count(Precio)', 'Count(StoMax)'], ['4', '4 <span class="atras">(sigue atrás)</span>', 'Null', '0', '5'], rotulo=False))
    h += '</div>' + pie_eval('2013 Turno: Unificado')
    h += dev('Recuperatorio del 2do. parcial · Teórico · 29/06/2013', [
        ('6', '', mano('• Count(Distinct StoMin): valores distintos 5, 3, 10 y 1 → <b>4</b>.',
                       '• Sum(StoMax − StoAct): las filas con algún Null dan Null y no se suman: (15 − 13) + (20 − 18) + (30 − 30) = 2 + 2 + 0 = <b>4</b>.',
                       '• Avg(Precio): todos Null → <b>Null</b>.  • Count(Precio) → <b>0</b>.  • Count(StoMax): 6 filas, una Null → <b>5</b>.'))])
    return h + '</div>'


# ───────────────────────── 2º parcial GDA (dos temas sin fecha) ─────────────────────────
def gda_a():
    h = cab_gda()
    h += p('1', 'Define y clasifica la composición externa según el SQL estándar. Incluye un ejemplo con un caso de composición externa.',
           r_comp_ext('Ej.: las carreras con sus alumnos, también las carreras que todavía no tienen alumnos:'),
           sql('SELECT carr.descripcion, alu.legajo, alu.apellido\nFROM carreras carr LEFT OUTER JOIN alumnos alu\n     ON alu.codcarrera = carr.codigo'),
           mano('Las carreras sin alumnos salen con legajo y apellido en NULL.'))
    h += p('2', 'Explica la Regla de Procesamiento para la siguiente consulta.'
           + tsql('SELECT DISTINCT alu.legajo, alu.nombres, alu.apellido, carr.descripcion\nFROM alumnos alu, carreras carr\nWHERE alu.codcarrera = carr.codigo and\n        NOT EXISTS (SELECT * FROM examenes exa\n        WHERE exa.legajo = alu.legajo)\nORDER BY alu.apellido, alu.nombres;'),
           pasos('<b>FROM</b>: producto cartesiano de alumnos y carreras.',
                 '<b>WHERE</b>, fila por fila: queda si la carrera es la del alumno (alu.codcarrera = carr.codigo) y si la subconsulta, que se ejecuta '
                 'para cada fila con la referencia externa alu.legajo, <b>no devuelve ningún examen</b>.',
                 '<b>SELECT</b>: legajo, nombres, apellido y descripción de la carrera.',
                 '<b>DISTINCT</b>: elimina las filas repetidas.',
                 '<b>ORDER BY</b>: por apellido y, a igual apellido, por nombres, ascendente.'),
           mano('Resultado: los alumnos que nunca rindieron un examen, con su carrera, en orden alfabético.'))
    h += p('3', 'Nombra y explica las ventajas o beneficios que brinda el uso de las vistas.',
           mano('• <b>Seguridad</b>: cada usuario accede solo a las filas y columnas de su vista.',
                '• <b>Simplicidad de consultas</b>: una consulta de varias tablas se usa como una sola tabla.',
                '• <b>Estructura simplificada</b>: cada usuario ve la base de la forma que le resulta natural.',
                '• <b>Aislamiento de cambios</b>: si cambian las tablas base, la vista puede mantener la misma forma (independencia lógica).',
                '• <b>Integridad</b>: con WITH CHECK OPTION no deja insertar ni modificar filas que no cumplan la condición de la vista.'))
    h += p('4', 'Explica qué es una transacción y las sentencias que incluye el SQL estándar, incluyendo qué es un punto de guarda.', r_transaccion())
    h += p('5', 'Nombra y explica las definiciones que pueden hacerse en la creación de una tabla según el SQL estándar.',
           mano('• <b>Columnas</b>: nombre, tipo de dato, NOT NULL y valor por defecto (DEFAULT).',
                '• <b>Clave primaria</b> (PRIMARY KEY).',
                '• <b>Claves foráneas</b> (FOREIGN KEY … REFERENCES) con sus reglas de supresión y actualización.',
                '• <b>Unicidad</b> (UNIQUE) para las otras claves candidatas.',
                '• <b>Comprobación</b> (CHECK): la condición que debe cumplir cada fila.'),
           sql('CREATE TABLE examenes (\n  legajo INT NOT NULL,\n  fecha  DATE NOT NULL,\n  nota   INT CHECK (nota BETWEEN 1 AND 10),\n  PRIMARY KEY (legajo, fecha),\n  FOREIGN KEY (legajo) REFERENCES alumnos (legajo))'))
    return h + '<div class="nro">1</div></div>'


def gda_b():
    h = cab_gda()
    h += p('1', 'Explica la Regla de Procesamiento de la siguiente consulta:'
           + tsql('SELECT alu.legajo, alu.apellido, alu.nombres, AVG(exa.nota)\nFROM alumnos alu, examenes exa\nWHERE alu.legajo = exa.legajo\n        AND alu.legajo > 67000\nGROUP BY alu.legajo, alu.apellido, alu.nombres\nORDER BY alu.legajo;'),
           pasos('<b>FROM</b>: producto cartesiano de alumnos y examenes.',
                 '<b>WHERE</b>: quedan las filas en que el examen es del alumno (alu.legajo = exa.legajo) y el legajo es mayor que 67000.',
                 '<b>GROUP BY</b>: un grupo por alumno (legajo, apellido y nombres).',
                 '(no hay HAVING: quedan todos los grupos)',
                 '<b>SELECT</b>: una fila por grupo con legajo, apellido, nombres y el promedio de sus notas.',
                 '<b>ORDER BY</b>: por legajo, ascendente.'),
           mano('Resultado: el promedio de cada alumno con legajo mayor que 67000 que rindió al menos un examen.'))
    h += p('2', 'Nombra y describe los cuatro problemas de integridad referencial que pueden presentarse si una situación de actualización de datos no es correctamente controlada.',
           r_problemas_ri())
    h += p('3', 'Define y clasifica la composición externa según el SQL estándar. Incluye un ejemplo con un caso de composición externa.',
           r_comp_ext('Ej.: todos los alumnos y sus exámenes, también los que no rindieron:'),
           sql('SELECT alu.legajo, alu.apellido, exa.fecha, exa.nota\nFROM alumnos alu LEFT OUTER JOIN examenes exa\n     ON exa.legajo = alu.legajo'),
           mano('Los alumnos sin exámenes salen con fecha y nota en NULL.'))
    h += p('4', 'Nombra las condiciones que, según el estándar ANSI/ISO, debe cumplir una vista para poder ser actualizable.', r_vista_actualizable())
    h += p('5', 'Explica qué es una transacción y las sentencias que incluye el SQL estándar, incluyendo qué es un punto de guarda.', r_transaccion())
    return h + '</div>'


CSS_T = """
.tt { font-family: Carlito, Calibri, sans-serif; font-size: 11pt; line-height: 1.3; color: #111; }
.tt hr.g { border: none; border-top: 1pt solid #111; margin: 5pt 0 8pt; }
.tt .cabE { display: grid; grid-template-columns: 30% 40% 30%; align-items: start; }
.tt .uni { text-align: center; font-size: 6.2pt; line-height: 1.25; width: 120pt; }
.tt .uni img { width: 15pt; display: block; margin: 0 auto 2pt; }
.tt .cabE .tit { text-align: center; } .tt .cabE .t1 { font-size: 15pt; font-weight: 700; }
.tt .cabE .t2 { font-size: 11pt; } .tt .cabE .t2.b { font-weight: 700; } .tt .cabE .t3 { font-size: 10.4pt; }
.tt .cabE .datos { font-size: 9.8pt; line-height: 1.9; padding-left: 10pt; }
.tt .nota2 { text-align: right; font-size: 9.8pt; margin: -4pt 0 2pt; }
.tt .alu { display: flex; justify-content: space-between; font-size: 11.4pt; margin: 4pt 0 8pt; letter-spacing: .2pt; }
.tt .t50 { font-family: 'DejaVu Sans', Verdana, sans-serif; font-weight: 700; font-size: 10.4pt; margin: 4pt 0 0; }
.tt ul.reg, .tt ol.reg { font-family: 'DejaVu Sans', Verdana, sans-serif; font-size: 7.9pt; line-height: 1.25; margin: 1pt 0 6pt; padding-left: 22pt; }
.tt .pieE { display: flex; justify-content: space-between; align-items: flex-end; border-top: .8pt solid #111; margin: 16pt 0 0; padding-top: 6pt; font-size: 9pt; }
.tt .pieE .f { font-size: 5.6pt; } .tt .pieE > div:last-child { font-size: 10.4pt; }
.tt .tnr, .tt.tnr { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 11pt; }
.tt .pq { margin: 9pt 0 1pt; padding-left: 20pt; text-indent: -20pt; text-align: justify; line-height: 1.32; }
.tt .pq .n { display: inline-block; width: 20pt; text-indent: 0; }
.tt .pq table, .tt .pq pre, .tt .pq p, .tt .pq div { text-indent: 0; }
.tt .rq { margin-left: 18pt; } .tt .rq > table { margin: 2pt 0 4pt 4pt; }
.tt .rq .mano.sql { margin-left: 8pt; font-size: 12.6pt; }
.tt pre.tsql { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 10.6pt; line-height: 1.22; margin: 4pt 0 4pt 0; padding-left: 14pt; }
table.td { border-collapse: collapse; font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 10.2pt; line-height: 1.1; margin: 3pt 0; }
table.td th { border: .8pt solid #111; padding: 0 5pt; font-weight: 700; text-align: center; }
table.td td { border: .8pt solid #111; padding: 0 5pt; } table.td td.d { text-align: right; }
table.td.big { font-size: 11.6pt; } table.td.big th { text-align: left; }
.tt .dos { display: flex; gap: 60pt; align-items: flex-start; margin: 2pt 0 2pt 4pt; }
.tt .capT { font-weight: 700; font-size: 10.4pt; margin: 2pt 0 0; }
table.res { border-collapse: collapse; font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 7.8pt; line-height: 1.15; margin: 8pt 0 2pt; width: 100%; }
table.res th { border: .7pt solid #111; padding: 1pt 3pt; font-weight: 400; text-align: left; vertical-align: top; }
table.res th.vac { border-left: none; border-top: none; width: 52pt; } table.res th.rot { font-weight: 700; font-size: 9.4pt; width: 52pt; }
table.res.b th { font-weight: 700; font-size: 9.6pt; text-align: center; }
table.res td { border: .7pt solid #111; padding: 2pt 5pt; vertical-align: top; height: 34pt; }
.mc { font-family: Mano; color: #1d4ed8; font-size: 13pt; line-height: 1.12; }
.mc .atras, .mano .atras { font-size: 10.5pt; color: #475569; }
table.tm { border-collapse: collapse; margin: 3pt 0 4pt 4pt; }
table.tm th { font-family: 'Liberation Serif', serif; font-size: 9.6pt; border: .8pt solid rgba(29, 78, 216, .55); color: #1d4ed8; padding: 0 5pt; font-family: Mano; font-size: 12.5pt; }
table.tm td { border: .8pt solid rgba(29, 78, 216, .55); padding: 0 5pt; }
.tt p.sub { margin: 6pt 0 0; }
/* 2º parcial GDA */
.tt .cabG .uniG { font-size: 6.8pt; line-height: 1.2; text-align: center; width: 150pt; }
.tt .cabG .uniG img { width: 17pt; display: block; margin: 0 auto 1pt; }
.tt .tG { text-align: center; font-weight: 700; font-size: 12.6pt; margin: 0 0 0 60pt; }
.tt .aluG { font-size: 10.6pt; margin: 14pt 0 0; } .tt .aluG + .aluG { margin-top: 4pt; }
.tt .caja { display: inline-block; width: 38pt; height: 22pt; border: .8pt solid #111; vertical-align: middle; margin-left: 2pt; }
.tt .notaG { font-style: italic; text-align: justify; margin: 14pt 0 8pt; font-size: 10.6pt; } .tt .notaG b { font-style: italic; }
.tt .t50G { margin: 6pt 0 2pt; }
.tt .nro { text-align: right; font-size: 8pt; margin-top: 18pt; }
/* parte teórica 2007-2008 */
.tt .cabP { display: flex; justify-content: space-between; align-items: flex-start; font-family: Arimo, Arial, sans-serif; }
.tt .uniP { font-size: 8.4pt; line-height: 1.2; text-align: center; width: 150pt; } .tt .uniP img { width: 18pt; display: block; margin: 0 auto 1pt; }
.tt .cursoP { border: .8pt solid #111; width: 96pt; padding: 3pt 6pt 4pt; font-family: 'Liberation Serif', serif; font-weight: 700; font-size: 9.4pt; margin-top: 18pt; }
.tt .cursoP div { text-align: right; font-size: 12.5pt; }
.tt .tP { font-family: Arimo, Arial, sans-serif; font-weight: 700; font-size: 8.8pt; text-align: center; border-bottom: .8pt solid #111; padding-bottom: 1pt; margin: -6pt 0 14pt; }
.tt .aluP { font-family: Arimo, Arial, sans-serif; font-weight: 700; font-size: 9.6pt; margin: 0 0 14pt; }
.tt .t50P { font-family: Arimo, Arial, sans-serif; font-weight: 700; font-size: 8pt; }
.tt .notasP { font-family: 'Liberation Serif', serif; font-weight: 700; font-size: 10pt; } .tt .notasP.ar { font-family: Arimo, Arial, sans-serif; font-size: 9.4pt; }
.tt ul.regT { font-family: 'Liberation Serif', serif; font-size: 10pt; margin: 2pt 0 8pt; padding-left: 40pt; }
.tt ul.regP { font-family: 'DejaVu Sans', Verdana, sans-serif; font-size: 8pt; line-height: 1.3; margin: 1pt 0 8pt; padding-left: 26pt; }
"""


def main():
    B.CSS += CSS_T
    B.guardar([t2007(), t2008(), t2011(), t2012(), t2013(), t2013r(), gda_a(), gda_b()], DEST,
              'Parciales teóricos de SQL · Gestión de Datos 2007 a 2013 · resueltos')


if __name__ == '__main__':
    main()
