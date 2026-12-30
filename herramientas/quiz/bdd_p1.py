#!/usr/bin/env python3
"""Bases de Datos (19), 1º parcial (DBMS: U1 y U2): las sumativas en papel, resueltas a mano.
 - Evaluación Sumativa 1 (03/04/2024): índice principal y secundario sobre la relación Alumnos, DBMS y sus funciones,
   componentes, bases distribuidas y almacenamiento físico.
 - Evaluación Sumativa 2 (17/04/2024): operadores tradicionales del álgebra y dos consultas en álgebra relacional.
 - Evaluación Sumativa A (06/05/2023): opción de álgebra, índices secundarios, funciones del DBA, sublenguajes,
   diseño de una base distribuida para la UTN e integridad referencial.
Los índices se calculan acá (orden por legajo, bloques de 3 registros y el índice denso por documento).
Uso, desde la raíz:  python3 herramientas/quiz/bdd_p1.py
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bdd_papel as B                                       # noqa: E402
from bdd_papel import q, mano, g, ATRAS, esq, esqs, esq_lista, ops, tdat, desarrollo, pie   # noqa: E402

DEST = os.path.join(B.MAT, 'p1', 'parciales')

# ───────────────────────── Sumativa 1 · 03/04/2024 ─────────────────────────
ALUMNOS = [(35863, 'Paz', 'Javier', 5000, 32354162), (57265, 'Rennella', 'Gabriel', 5240, 30165234),
           (45874, 'Buffa', 'Germán', 5000, 35769452), (54290, 'Acosta', 'Gabriela', 5100, 34856954),
           (30152, 'Iglesias', 'Cristina', 5240, 25468756), (42546, 'Barranco', 'Enrique', 5000, 31456874),
           (43251, 'Juárez', 'Eugenia', 5000, 30756365), (21254, 'Meyer', 'Alejandro', 5000, 19478966),
           (40568, 'Argüello', 'Máximo', 5000, 32458785), (41523, 'Zukauskas', 'Eduardo', 5000, 27894563),
           (38652, 'De Simone', 'Alejandro', 5125, 31954462), (55512, 'Tomaselli', 'José', 5425, 20564128),
           (50510, 'Ompré', 'Enrique', 5014, 34520321), (58458, 'Zanetti', 'Pablo', 5000, 35458789)]
POR_PAG = 3


def indices():
    ordenado = sorted(ALUMNOS)                                      # el índice principal pide el fichero ordenado por Legajo
    bloques = [ordenado[i:i + POR_PAG] for i in range(0, len(ordenado), POR_PAG)]
    bloque_de = {a[0]: k + 1 for k, b in enumerate(bloques) for a in b}
    principal = [(b[0][0], k + 1) for k, b in enumerate(bloques)]  # registro ancla de cada bloque
    secundario = sorted((a[4], bloque_de[a[0]]) for a in ALUMNOS)  # denso: una entrada por registro
    assert len(bloques) == 5 and len(secundario) == 14
    return bloques, principal, secundario


def sumativa_1():
    bloques, principal, secundario = indices()
    filas_b = [[(a[0], a[1], a[2]) for a in b] for b in bloques]
    anclas = ', '.join(f'{v}→B{b}' for v, b in principal)
    h = B.cab_sumativa('EVALUACIÓN SUMATIVA 1', 'Gestión de Datos', 'Teórico/Práctico', '3K4', '03/04/2024')
    h += '<div class="tnr">Relación Alumnos</div>' + tdat(['Legajo', 'Apellido', 'Nombres', 'CodPos', 'Documento'], ALUMNOS, der=(0, 3, 4))
    h += '<div class="tnr" style="margin-top:8pt">'
    h += q('1.', 'Dada la relación Alumnos y sabiendo que en cada página se pueden almacenar 3 registros, se pide hacer el '
           '<mark>índice Principal</mark> para la misma, por el atributo <b>Legajo</b> y un <mark>índice secundario</mark> por <b>Documento</b>.',
           mano('14 registros ÷ 3 por página → 5 bloques (el último con 2).',
                'Índice principal: el fichero tiene que estar ordenado físicamente por Legajo. Es escaso: una entrada por bloque, '
                f'con el legajo del registro ancla y el puntero al bloque: {anclas}.',
                'Índice secundario por Documento: denso, 14 entradas (una por registro) ordenadas por documento, cada una con el '
                'puntero a su bloque.' + ATRAS))
    h += q('2.', '¿Qué es un DBMS? Nombrar y explicar brevemente las funciones del mismo.',
           mano('Es el motor de base de datos: una colección de programas de propósito general que permite crear y mantener las '
                'bases de datos y que las aplicaciones interactúen con ellas. Es la interfaz entre los usuarios y los datos y oculta cómo se implementan.',
                '• <b>Definición (DDL)</b>: crea las estructuras y guarda su descripción en el diccionario de datos.',
                '• <b>Manipulación (DML)</b>: consultar, insertar, modificar y borrar datos.',
                '• <b>Seguridad (DCL)</b>: usuarios, permisos y perfiles.',
                '• <b>Integridad</b>: hace cumplir las reglas (claves primarias, foráneas, dominios).',
                '• <b>Respaldo y recuperación</b>: copias de seguridad y vuelta a un estado consistente después de una falla.',
                '• <b>Transacciones y concurrencia</b>: varios usuarios a la vez sin que los datos queden inconsistentes.'))
    h += q('3.', 'Nombrar los componentes de un DBMS',
           mano('• Compilador DDL (guarda los esquemas en el catálogo) • Compilador de consultas • Optimizador de consultas',
                '• Precompilador DML • Compilador DML • Procesador de BD en tiempo de ejecución (runtime)',
                '• Subsistema de control de concurrencia (y de respaldo y recuperación) • Administrador de datos almacenados',
                '• Catálogo o diccionario de datos'))
    h += q('4.', 'Explicar las <mark>ventajas y desventajas</mark> de implementar un sistema de bases de datos distribuidas.',
           mano('<b>Ventajas</b>: transparencia para el usuario (de red, de replicación y de fragmentación); más fiabilidad y '
                'disponibilidad (si cae un sitio, los demás siguen); mejor rendimiento (cada sitio usa sus datos y las consultas se '
                'ejecutan en paralelo); expansión más sencilla (se agregan sitios, datos y procesadores).',
                '<b>Desventajas</b>: el DDBMS es más complejo (consultas, transacciones, réplicas y catálogo distribuidos); costo de '
                'transferir datos por la red; el control de concurrencia y la consistencia son más difíciles; hay que manejar fallos de '
                'sitios y de enlaces; confirmar una actualización en varios sitios; interbloqueos entre sitios; la seguridad es más difícil.'))
    h += q('5.', 'Nombrar y explicar cómo se almacenan físicamente los datos.',
           mano('<b>Primario</b> (memoria: rápida, chica y volátil), <b>secundario</b> (disco, en línea: donde vive la BD) y '
                '<b>terciario</b> (cintas y discos ópticos, fuera de línea: respaldos).',
                'En el disco los datos van en <b>bloques o páginas</b> (la unidad que se transfiere entre disco y memoria); los '
                'registros se agrupan en <b>ficheros</b>, que se organizan como:',
                '• <b>Desordenados (heap)</b>: se agrega al final; insertar es rápido y buscar es lineal, bloque a bloque.',
                '• <b>Ordenados</b> por un campo clave: búsqueda binaria; insertar y borrar es costoso (desbordamiento).',
                '• <b>Dispersión (hash)</b>: h(K) = K mod M da el bloque; ideal para buscar por igualdad.',
                'Encima se arman <b>índices</b>, estructuras auxiliares más chicas que aceleran el acceso.'))
    h += '</div></div>'
    campos = ('Legajo', 'Apellido', 'Nombres')
    fig_p = B.svg_indice(principal, filas_b, 'Índice principal (Legajo)', 'Fichero de datos ordenado por Legajo', campos,
                         ancho=520, ws=(52, 80, 72), wi=118, xd=230)
    fig_s = B.svg_indice(secundario, filas_b, 'Índice secundario (Documento)', 'Fichero de datos (el mismo)', campos,
                         ancho=520, ws=(52, 80, 72), wi=128, xd=230)
    h += desarrollo('Evaluación Sumativa 1 · 03/04/2024', [
        ('1', '', '<div class="rot">a) Índice principal: una entrada por bloque (registro ancla)</div>' + f'<div class="fig">{fig_p}</div>'
         + '<div class="rot">b) Índice secundario por Documento: una entrada por registro</div>' + f'<div class="fig">{fig_s}</div>')])
    return h


# ───────────────────────── Sumativa 2 · 17/04/2024 ─────────────────────────
def P(sub): return f'{g("π")}<sub>{sub}</sub>'
def S(sub): return f'{g("σ")}<sub>{sub}</sub>'
def J(sub=''): return f'{g("⋈")}<sub>{sub}</sub>' if sub else g('⋈')


def sumativa_2():
    h = B.cab_sumativa('EVALUACIÓN SUMATIVA 2', 'Base de Datos', 'Teórico/Práctico', '3K4', '17/04/2024')
    rel = ''.join(f'<table class="rel"><tr><th>{t}</th></tr>' + ''.join(f'<tr><td>{a}</td></tr>' for a in at) + '</table>'
                  for t, at in [('Cliente', ['Codcli', 'Apellido', 'Nombre', 'NroDoc']), ('Articulo', ['NroArt', 'Descrip', 'Precio', 'StoAct']),
                                ('Factura', ['NroFac', 'Codcli', 'Fechafac', 'MontoTotal']), ('Detalle', ['NroFac', 'NroArt', 'Cantidad', 'PrecioVta'])])
    h += ('<div class="ar"><p style="font-size:13pt;font-weight:700;margin:8pt 0 6pt">Utilizando las siguiente relaciones:</p>'
          f'<div class="rels">{rel}</div><p style="font-size:12.5pt;font-weight:700;margin:8pt 0 10pt">Resolver los siguientes puntos:</p>')
    h += q('1.', 'Nombrar y describir los <mark>operadores tradicionales</mark> del álgebra relacional.',
           mano(f'• <b>Unión</b> (R {g("∪")} S): las tuplas que están en R, en S o en las dos, sin repetir.',
                f'• <b>Intersección</b> (R {g("∩")} S): las tuplas que están en las dos.',
                f'• <b>Diferencia</b> (R {g("−")} S): las tuplas de R que no están en S.',
                'Estas tres piden relaciones compatibles (mismo grado y mismos dominios, columna a columna).',
                f'• <b>Producto cartesiano</b> (R {g("×")} S): cada tupla de R concatenada con cada tupla de S '
                '(el grado es la suma y la cardinalidad, el producto).'))
    h += q('2.', 'Escribe la expresión de Álgebra Relacional que permita obtener el <mark>nombre, apellido y número de documento</mark> '
           'de los clientes que <mark>no compraron “Tornillos”</mark> en el mes de <mark>Agosto de 2022</mark>.',
           mano('Primero los que sí compraron tornillos en agosto de 2022 y después se restan de todos los clientes:',
                f'T ← {P("Codcli")} ( {S("Descrip = ‘Tornillos’")}(Articulo) {J("NroArt")} Detalle {J("NroFac")} '
                f'{S("Fechafac ≥ 01/08/2022 ∧ Fechafac ≤ 31/08/2022")}(Factura) )',
                f'R ← {P("Nombre, Apellido, NroDoc")} ( Cliente {J("Codcli")} ( {P("Codcli")}(Cliente) {g("−")} T ) )'))
    h += q('3.', 'Escribe la expresión de Álgebra Relacional que permita obtener el <mark>nombre, apellido de los clientes, artículo y la '
           'cantidad</mark> comprada de cada artículo, tomando en cuenta solamente las compras del mes de <mark>Enero de 2023</mark>.',
           mano(f'{P("Nombre, Apellido, Descrip, Cantidad")} ( Cliente {J("Cliente.Codcli = Factura.Codcli")} '
                f'{S("Fechafac ≥ 01/01/2023 ∧ Fechafac ≤ 31/01/2023")}(Factura)',
                f'&emsp;&emsp;{J("Factura.NroFac = Detalle.NroFac")} Detalle {J("Detalle.NroArt = Articulo.NroArt")} Articulo )'))
    return h + '</div></div>'


# ───────────────────────── Sumativa A · 06/05/2023 ─────────────────────────
ISI = '“Ingeniería en Sistemas de Información”'


def sumativa_a():
    h = B.cab_utn('EVALUACIÓN SUMATIVA', 'Bases de Datos', '06/05/2023')
    h += ('<div class="ar" style="font-size:11.4pt"><p style="margin:6pt 0 2pt">De las <b>6 (seis)</b> consignas <b>debes responder sólo 5(cinco)</b> y '
          'señala con un círculo en el número de la consigna que no responderás.<br>Si contestas todas las preguntas, el docente no corregirá la '
          'última <b>(número 6)</b>.</p><ul style="margin:0 0 6pt 22pt;padding:0"><li>Las 5(cinco) preguntas a responder tienen igual puntaje…</li>'
          '<li>Responde con lapicera, porque no se aceptan respuestas en lápiz.</li></ul>')
    tablas = esqs(esq_lista('Estudiantes', 'Leg', 'Nombre', 'Apellido', 'FechaIngreso'),
                  esq_lista('Materias', 'Cod', 'NombreMateria', 'Descripcion', 'NivelDeMateria', 'CodCarrera'),
                  esq_lista('Carreras', 'Cod', 'NombreCarrera'), esq_lista('Cursadas', 'Legajo', 'CodMateria', 'AñoInscripcion'))
    opciones = ops(
        ('A', f'{P("Leg, Apellido, FechaIngreso")} ({S("NombreCarrera = " + ISI + " AND NivelDeMateria=3")} (Carreras {J("Cod=CodCarrera")} '
              f'Materias {J("Cod=CodMateria")} Cursadas {J("Legajo=Leg")} Estudiantes))'),
        ('B', f'{P("Leg, Apellido, FechaIngreso")} ({S("NombreCarrera = " + ISI + " AND NivelDeMateria=3 AND AñoInscripcion = 2023")} '
              f'(Carreras {J("Cod=CodCarrera")} Materias {J("Legajo=Leg")} Cursadas {J()} {P("Nombre, Apellido, FechaIngreso")} (Estudiantes)))'),
        ('C', f'{P("Leg, Apellido, FechaIngreso")} (Estudiantes {J()} {S("nombreCarrera = " + ISI)} (Carreras) {J("Cod=CodCarrera")} '
              f'({S("NivelDeMateria=4")}(Materias)) {J("AñoInscripcion=2023")} (Cursadas))'),
        ('*D', f'{P("Leg, Apellido, FechaIngreso")} ((Estudiantes {J("Leg=Legajo")} ({S("AñoInscripcion=2023")} Cursadas)) {J("CodMateria=Cod")} '
               f'({S("NivelDeMateria=3")} (Materias)) {J("CodCarrera=Cod")} ({S("NombreCarrera = " + ISI)} (Carreras)))'),
        ('E', f'{P("Leg, Apellido, FechaIngreso")} (Estudiantes {J()} {S("NombreCarrera = " + ISI)} (Carreras)) {J("CodCarrera=CodCarrera")} '
              f'({S("NivelDeMateria=3")} (Materias) {J()} {S("AñoInscripcion = 2023")} (Cursadas)))'))
    h += q('1.', 'Según las relaciones siguientes:', tablas,
           '<p>Indica con un círculo en la opción, de las expresiones de álgebra relacional propuestas, que resuelve esta necesidad: '
           '“Obtener el <mark>legajo, apellido y fecha de ingreso</mark> de estudiantes de la carrera <mark>Ingeniería en Sistemas de Información</mark> '
           'que se inscribieron a cursar materias de <mark>3er. Nivel</mark> en el <mark>corriente año</mark>.”</p>', opciones,
           mano('D: filtra el año 2023, el 3er nivel y la carrera, y une cada tabla por su clave (Leg=Legajo, CodMateria=Cod, CodCarrera=Cod).',
                'A no filtra el año; B une Cursadas con Estudiantes sin Leg (lo sacó la proyección); C pide nivel 4; '
                'C y E unen Estudiantes con Carreras sin ninguna condición que las relacione.'))
    h += pie('Ciclo lectivo: 2023 –Evaluación Sumativa A', 'Hoja: 1/2') + '</div>'
    h += B.cab_utn('EVALUACIÓN SUMATIVA', 'Bases de Datos', '06/05/2023', alumno=False)[len('<div class="bd">'):]
    h += '<div class="ar" style="font-size:11.4pt">'
    h += q('2.', 'Describe características de los <mark>Índices Secundarios</mark>. Muestra un ejemplo de un Índice Secundario cuando se realiza '
           'por un atributo que es <mark>clave candidata</mark> en alguna de las tablas especificadas en el punto 6.',
           mano('• Se arman sobre un fichero que ya tiene su organización (y su índice principal).',
                '• Se hacen por una clave candidata (valores únicos) o por un campo no clave con valores repetidos.',
                '• Puede haber muchos por fichero; dan un orden “lógico” sin mover los registros.',
                '• El fichero índice tiene 2 columnas: el campo de indexación y el puntero al bloque o al registro.',
                '• Por clave candidata es <b>denso</b>: una entrada por cada registro, ordenadas por ese campo.',
                'Ejemplo: Nombre en CARACTERISTICAS (no hay dos características con el mismo nombre). El fichero está ordenado por Cod y '
                'el índice por Nombre, con una entrada por característica.' + ATRAS))
    h += q('3.', 'Nombra <mark>5 (cinco) funciones del DBA</mark> y explica el significado e importancia de 2 (dos) de ellas.',
           mano('1. Define las estructuras lógicas de la BD (esquema conceptual, con DDL).',
                '2. Define las estructuras físicas de almacenamiento y los métodos de acceso (índices).',
                '3. Especifica los perfiles de usuario y la seguridad (permisos con GRANT y REVOKE).',
                '4. Implementa las reglas de integridad.',
                '5. Define los métodos de respaldo y recuperación, y monitorea el rendimiento.',
                '<b>Seguridad</b>: cada usuario ve y cambia solo lo que le corresponde; protege los datos confidenciales y evita cambios indebidos.',
                '<b>Respaldo y recuperación</b>: ante una falla (de disco, un error o un ataque) se vuelve a un estado consistente sin perder los '
                'datos, que son el activo más valioso de la organización.'))
    sub = [('Ampliar la dimensión del atributo Legajo de 5 a 6 caracteres, en la tabla Empleados', 'DDL'),
           ('Permitir consultar la tabla Artículos al usuario Joaquín Gómez', 'DCL'),
           ('Modificar el descuento que se puede hacer a cada cliente de Zona Sur', 'DML'),
           ('Modificar el tipo de dato numérico del atributo NroDocumento a tipo carácter', 'DDL'),
           ('Eliminar el índice ApeClientes asociado a la tabla Clientes', 'DDL')]
    h += q('4.', 'Completa, en cada acción, el tipo de <mark>sublenguaje</mark> al que corresponde:',
           ''.join(f'<p>{t} <span class="raya">&nbsp;<span class="mano lin" style="display:inline;margin:0">{r}</span>&nbsp;</span></p>' for t, r in sub))
    h += q('5.', 'Se pide que diseñes una base de datos distribuida para UTN. Como sabrás, UTN cuenta hoy con 30 Facultades Regionales y 1 sede '
           'central. Se pide tener los datos de las entidades: Docentes, Estudiantes, Carreras, Materias y Estudiantes por Materia (con nota y '
           'estado de esa materia para cada estudiante).<br>Debes indicar como se distribuyen las tablas, indicando el diseño implementado en '
           'cada nodo y aclarando por lo menos para FRC (réplica o fragmentación y tipo de ellas), para cumplir los requisitos que se indican:'
           '<ul style="margin:1pt 0 2pt 18pt;padding:0"><li>Cada Facultad pueda contar con datos de sus docentes y estudiantes, e inscribir a estudiantes '
           'en las materias. Esto lo deben poder hacer aún con la comunicación cortada con las demás sedes.</li><li>En la sede central se cargan '
           'las carreras y materias.</li><li>En la sede central se liquidan los sueldos de docentes de todas las Facultades.</li><li>La sede central '
           'necesita controlar datos de estudiantes, con sus materias, notas y estados.</li><li>Cada facultad debe tener datos de sus docentes y el '
           'sueldo de cada uno.</li><li>La sede central debe poseer acceso a todos los datos aún con nodos fuera de servicio.</li></ul>',
           mano('<b>Cada facultad (FRC y las otras 29)</b>: DOCENTES, ESTUDIANTES y ESTUDIANTES_X_MATERIA de esa facultad, con '
                '<b>fragmentación horizontal</b> por facultad (en FRC: σ Facultad = ‘FRC’), y CARRERAS y MATERIAS con <b>réplica</b> de la '
                'sede central, para inscribir aunque se corte la comunicación.',
                '<b>Sede central</b>: carga CARRERAS y MATERIAS (copia principal) y tiene una <b>réplica total</b> de los fragmentos de las 30 '
                'facultades, para liquidar sueldos, controlar notas y estados y no depender de que los nodos estén en servicio.' + ATRAS))
    motos = esqs(esq('MOTOS', 'PK:Modelo', 'PK:Marca', 'Cod_Segmento:FK', 'Precio', 'Fecha_Lanzamiento'),
                 esq('VENTAS', 'PK:Nro_Ticket', 'Modelo:FK', 'Marca:FK', 'Monto', 'Legajo_vend:FK', 'Fecha', 'Tipo_doc_cli:FK', 'Nro_doc_cli:FK'),
                 esq('EMPLEADOS', 'PK:Legajo', 'Nombre', 'Apellido', 'Fec_nac', 'Legajo_jefe:FK'),
                 esq('CARACTERISTICAS', 'PK:Cod', 'Nombre'), esq('SEGMENTOS', 'PK:Cod', 'Descrip'),
                 esq('CLIENTES', 'PK:Tipo_doc', 'PK:Nro_doc', 'Apellido', 'Nombres', 'Calle', 'Nro_calle'),
                 esq('CARACTxMOTO', 'PK:Modelo:FK', 'PK:Marca:FK', 'PK:Cod_caracteristica:FK', 'Valor'))
    h += q('6.', 'Considerando la estructura detallada, indica posibles intentos de <mark>violaciones de la regla de integridad referencial</mark> '
           'en la tabla VENTAS y justifica cada caso.',
           '<div class="estr"><div class="estrt">ESTRUCTURA SISTEMA VENTAS DE MOTOS</div>' + motos + '</div>',
           mano('VENTAS tiene tres claves foráneas: (Modelo, Marca) → MOTOS, Legajo_vend → EMPLEADOS y (Tipo_doc_cli, Nro_doc_cli) → CLIENTES.',
                '• Insertar una venta con un Modelo y Marca que no están en MOTOS: se vendería una moto que no existe.',
                '• Insertar o modificar una venta con un Legajo_vend que no está en EMPLEADOS: vendedor inexistente.',
                '• Insertar o modificar una venta con un Tipo_doc_cli y Nro_doc_cli que no están en CLIENTES: cliente inexistente.',
                '• Borrar o cambiar la clave de una moto, un empleado o un cliente que tiene ventas: quedarían ventas huérfanas. '
                'El DBMS lo rechaza (restringir) o, si se definió, borra o actualiza en cascada o pone nulo.'))
    h += pie('Ciclo lectivo: 2023 –Evaluación Sumativa A', 'Hoja: 2/2') + '</div></div>'
    # desarrollo
    dat = [[(1, 'Cilindrada'), (2, 'Potencia')], [(3, 'Peso'), (4, 'Frenos ABS')], [(5, 'Arranque eléctrico'), (6, 'Tanque')]]
    ent = sorted([(n, k + 1) for k, b in enumerate(dat) for _, n in b])
    fig2 = B.svg_indice(ent, dat, 'Índice por Nombre', 'CARACTERISTICAS (ordenado por Cod)', ('Cod', 'Nombre'),
                        ancho=470, ws=(40, 130), wi=176, xd=262)
    dis = B.tmano(['Nodo', 'Tabla', 'Diseño', 'Para qué'], [
        ['FRC (y cada facultad)', 'DOCENTES_FRC = σ<sub>Facultad=‘FRC’</sub>(DOCENTES)', 'fragmento horizontal (con el sueldo)', 'sus docentes y el sueldo de cada uno'],
        ['', 'ESTUDIANTES_FRC = σ<sub>Facultad=‘FRC’</sub>(ESTUDIANTES)', 'fragmento horizontal', 'sus estudiantes, sin depender de la red'],
        ['', 'ESTUDIANTES_X_MATERIA_FRC', 'fragmento horizontal derivado (las inscripciones de sus estudiantes, con nota y estado)', 'inscribir con la comunicación cortada'],
        ['', 'CARRERAS, MATERIAS', 'réplica de la sede central (se leen, no se cargan)', 'inscribir con la comunicación cortada'],
        ['Sede central', 'CARRERAS, MATERIAS', 'copia principal: se cargan acá y se replican', 'cargar carreras y materias'],
        ['', 'DOCENTES (los 30 fragmentos)', 'réplica total', 'liquidar los sueldos de todas las facultades'],
        ['', 'ESTUDIANTES y ESTUDIANTES_X_MATERIA (los 30)', 'réplica total', 'controlar materias, notas y estados; acceso aun con nodos caídos']])
    h += desarrollo('Evaluación Sumativa A · 06/05/2023', [
        ('2', '', '<div class="rot">Índice secundario denso por Nombre (clave candidata de CARACTERISTICAS)</div>' + f'<div class="fig">{fig2}</div>'),
        ('5', '', '<div class="rot">Distribución de las tablas</div>' + dis)])
    return h


CSS_P1 = """
.bd .rels { display: flex; gap: 26pt; margin-left: 50pt; }
table.rel { border-collapse: collapse; font-size: 12.5pt; line-height: 1.18; } table.rel th { text-align: left; font-weight: 700; } table.rel td { padding: 0; }
.bd .raya { display: inline-block; min-width: 50pt; border-bottom: .8pt solid #111; text-align: center; }
.bd .estr { border: .8pt solid #111; display: inline-block; text-indent: 0; margin: 3pt 0; }
.bd .estrt { background: #111; color: #fff; font-weight: 700; text-align: center; font-size: 11pt; }
.bd .estr .esqs { margin: 4pt; }
"""


def main():
    B.CSS += CSS_P1
    for nombre, fn, tit in [('sumativa-2024-04-03-resuelta', sumativa_1, 'Evaluación Sumativa 1 · 03/04/2024 · resuelta'),
                            ('sumativa-2024-04-17-algebra-resuelta', sumativa_2, 'Evaluación Sumativa 2 · 17/04/2024 · resuelta'),
                            ('sumativa-2023-05-06-resuelta', sumativa_a, 'Evaluación Sumativa A · 06/05/2023 · resuelta')]:
        B.guardar([fn()], os.path.join(DEST, nombre + '.pdf'), tit)


if __name__ == '__main__':
    main()
