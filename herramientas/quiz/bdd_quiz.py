#!/usr/bin/env python3
"""Bases de Datos: los quiz de las formativas (1º, 2º y 3º parcial) y sus bancos en PDF.

Arma, desde una sola lista de preguntas:
- quiz/bdd-1er-parcial.json   DBMS, arquitectura ANSI/SPARC, almacenamiento e índices, distribuidas, modelo relacional y álgebra.
- quiz/bdd-2do-parcial.json   Normalización: formas normales y lectura de modelos (los modelos van pasados a tablas).
- quiz/bdd-3er-parcial.json   SQL: consultas simples, agrupamiento, subconsultas, funciones de agregado, DDL, vistas y triggers.
- material/bases-de-datos/pX/teorico/banco-de-preguntas.pdf (con --pdf): el banco de cada parcial.

De dónde sale: las revisiones de las formativas del aula virtual (DBMS, normalización y SQL, 2024 y 2025), la sumativa de
SQL del aula virtual (2024), el preguntero de formativas de años anteriores y las tablas de los parciales teóricos de SQL
(2008, 2012 y 2013). No se publican las capturas ni las revisiones: acá van transcriptas, una vez cada pregunta. Los modelos
de las preguntas de normalización van como tablas (PK a la izquierda, FK a la derecha). Las preguntas que dependen de una
imagen que no se ve bien no se incluyen; las que tienen una figura legible (modelos, tablas y
expresiones del álgebra) van con la figura rehecha como tabla o como texto. Cada respuesta se revisó con la teoría; cuando la clave del campus estaba mal (o la
respuesta marcada en la revisión era incorrecta), va la correcta.

Desde la raíz:
  python3 herramientas/quiz/bdd_quiz.py           (los tres quiz)
  python3 herramientas/quiz/bdd_quiz.py --pdf     (además, los tres bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, hashlib, json, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'bases-de-datos')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import varias, vf, escribir, PRAC  # noqa: E402

FD = '1º formativa DBMS · aula virtual 2025'
FN24 = '1º formativa · aula virtual 2024'
FN1 = '1º formativa de normalización · aula virtual 2025'
FN2 = '2º formativa de normalización (práctico) · aula virtual 2025'
PG = 'Formativas de años anteriores'
FL = '1º formativa SQL de laboratorio · aula virtual 2024'
FS2 = '2º formativa SQL · aula virtual 2025'
SUM = 'Sumativa SQL · aula virtual 2024'
T07, T08, T11, T12, T13, T13R = ('Parcial teórico de SQL · 16/06/2007', 'Parcial teórico de SQL · 14/06/2008', 'Parcial teórico de SQL · 18/06/2011',
                                'Parcial teórico de SQL · 16/06/2012', 'Parcial teórico de SQL · 15/06/2013', 'Recuperatorio teórico de SQL · 29/06/2013')


def una(en, ops, ex, f, **k):
    """Como aco.una, pero «Ninguna…», «Todas…» quedan al final y las opciones «Modelo A, B…» van en orden."""
    lim = [o.lstrip('*') for o in ops]
    if all(re.match(r'(El )?(Modelo [A-D]|Opción [A-E]$|Resultado [A-D]$|Verdadero|Falso)', o) or re.match(r'(Ning[uú]n|Todas|Todos)', o) for o in lim):
        orden = sorted(ops, key=lambda o: (bool(re.match(r'\*?(Ning[uú]n|Todas|Todos)', o)), o.lstrip('*')))
        return aco._q('una', en, orden, ex, f, **k)
    fijas = [o for o in ops if re.match(r'\*?(Ning[uú]n|Todas las|Todos los|Todas son)', o)]
    resto = [o for o in ops if o not in fijas]
    random.Random(hashlib.sha1(en.encode()).hexdigest()).shuffle(resto)
    return aco._q('una', en, resto + fijas, ex, f, **k)


def mod(*tablas, titulo=None):
    """Tablas de un modelo, una al lado de la otra. Cada atributo: '*' adelante = PK; '>' = FK (lo que sigue es la aclaración)."""
    h = (f'<p style="margin:8px 0 0"><b>{titulo}</b></p>' if titulo else '') + \
        '<div class="qz-tabla" style="display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start">'
    for nombre, attrs in tablas:
        h += f'<table><tr><th colspan="3">{nombre}</th></tr>'
        for a in attrs:
            pk = a.startswith('*'); a = a.lstrip('*')
            fk = ''
            if '>' in a: a, fk = a.split('>', 1); fk = fk or 'FK'
            h += f'<tr><td>{"PK" if pk else ""}</td><td style="text-align:left">{a}</td><td>{fk}</td></tr>'
        h += '</table>'
    return h + '</div>'


def sq(t):
    return '<pre>' + t.strip('\n') + '</pre>'


# ═══════════════════════════════ 1º PARCIAL ═══════════════════════════════
DBMS = [
    una('Los componentes de un sistema de bases de datos son (una sola opción):',
        ['Hardware - Red de comunicación - Sistema Operativo - Datos', 'Usuarios - Software - Datos - DBA', '*Hardware - Usuarios - Software - Datos', 'Hardware - Software - Datos'],
        'Son cuatro: hardware (donde se guardan y procesan los datos), software (el DBMS y las aplicaciones), datos (la base y el diccionario) y usuarios (DBA, diseñadores, programadores y usuarios finales). El DBA es un usuario más.', FD),
    varias('¿Cuáles son funciones del DBMS?',
           ['Diseñar el modelo de tablas', '*Control de la integridad de los datos', '*Control de transacciones', '*Definición de la base de datos', '*Control de la seguridad de la base de datos'],
           'El DBMS permite definir la base (DDL), manipularla, controlar las transacciones y la concurrencia, la integridad y la seguridad. Diseñar el modelo es trabajo del diseñador, no del DBMS.', FD),
    varias('Marcá las funciones del DBMS:',
           ['Permitir crear aplicaciones de cualquier tipo y lenguaje de programación.', '*Ofrecer posibilidad de respaldo y recuperación de los datos.', 'Acceder al disco para extraer los datos almacenados.',
            '*Restringir el acceso a usuarios no autorizados.', '*Permitir definir estructuras e integridad en la base de datos.'],
           'Respaldo y recuperación, seguridad (control de acceso) y definición de estructuras e integridad son funciones del DBMS. El acceso físico al disco lo hace el sistema operativo (el DBMS le pide páginas). Las aplicaciones se escriben con otras herramientas.', PG),
    varias('El DBMS es:',
           ['*Software que trabaja como backend en un sistema de BD.', '*Software que trabaja como interfaz entre el usuario y la base de datos.',
            'Software que accede al disco para realizar las operaciones de entrada/salida.', 'Un conjunto de aplicaciones para que el usuario final paramétrico escriba sus consultas.'],
           'El DBMS es el servidor (backend) y hace de intermediario entre los usuarios o las aplicaciones y los datos. La entrada/salida física la hace el sistema operativo; el usuario paramétrico no escribe consultas, usa aplicaciones ya hechas.', PG),
    varias('¿Cuáles son módulos del DBMS (según el esquema de componentes del DBMS)?',
           ['*Adm. de datos almacenados', 'Comandos Privilegiados', '*Optimizador de consultas', 'Catálogo de la base de datos', '*Compilador DDL', '*Subsistema de Control de Concurrencia', 'Compilador de Lenguaje Host'],
           'Son programas del DBMS el compilador DDL, el compilador de consultas y su optimizador, el administrador de datos almacenados y los subsistemas de concurrencia, respaldo y recuperación. Los comandos privilegiados son lo que escribe el DBA (una entrada), el catálogo son datos guardados y el compilador del lenguaje anfitrión es externo al DBMS.', FD),
    una('Señalá la tarea que realiza el Compilador DDL:',
        ['Usa algoritmos e índices correctos para mejorar performance', 'Puede reconfigurar y reordenar sentencias recibidas antes de ejecutarlas',
         '*Atiende, analiza y ejecuta las sentencias escritas por el DBA.', 'Recibe las sentencias de acceso a base de datos separadas de las correspondientes a un lenguaje de programación.'],
        'El compilador DDL procesa las definiciones de esquema que escribe el DBA y guarda las descripciones en el catálogo. Mejorar la performance y reordenar es del optimizador; separar las sentencias del lenguaje anfitrión es del precompilador.', PG),
    una('Señalá la tarea que realiza el Compilador de consultas:',
        ['Atiende, analiza y ejecuta las sentencias escritas por el DBA.', 'Reconfigura las sentencias DDL recibidas antes de ejecutarlas.',
         '*Analiza sintácticamente lo escrito por un usuario casual y los nombres de los elementos incluidos', 'Almacena los nombres de los archivos, nombres de campos, definiciones de seguridad y de integridad en el Diccionario de Datos.'],
        'El compilador de consultas recibe las consultas interactivas (del usuario casual), revisa la sintaxis y que existan las tablas y columnas nombradas, y las pasa a una forma interna.', PG),
    una('Seleccioná la tarea que corresponde al Optimizador de Consultas:',
        ['Almacena los nombres de los archivos, nombres de campos, definiciones de seguridad y de integridad en el Diccionario de Datos.', '*Puede reconfigurar y reordenar sentencias recibidas antes de ejecutarlas.',
         'Atiende, analiza y ejecuta las sentencias escritas por el DBA.', 'Analiza sintácticamente lo escrito por un usuario casual y los nombres de los objetos incluidos.'],
        'El optimizador reordena y combina operaciones, elige algoritmos e índices y arma el plan de ejecución más eficiente.', PG),
    varias('Señalá la información que se almacena en el diccionario de datos del sistema de base de datos:',
           ['*Nombres de todos los objetos definidos en cada base de datos.', '*Definición de tipo de dato y nombre de los atributos de una tabla.', '*Claves primarias y foráneas de las tablas creadas.',
            'Contenido de cada columna de una tabla.', 'Valor de una clave primaria.'],
           'El diccionario (catálogo) guarda metadatos: las definiciones de los objetos, sus atributos, tipos y restricciones. Los valores de las filas son datos, no metadatos.', PG),
    una('La naturaleza autodescriptiva de un sistema de bases de datos se logra por (opción única):',
        ['El procesamiento de transacciones multiusuario', 'La posibilidad de hacer consultas', '*La completa definición de la estructura de la base de datos y sus restricciones',
         'El aislamiento entre programas y datos', 'Ninguna de las opciones es correcta'],
        'La base guarda, además de los datos, su propia descripción (estructura y restricciones) en el catálogo. Eso la hace autodescriptiva.', PG),
    una('El usuario final paramétrico interactúa con el DBMS al:',
        ['escribir código de programación', 'hacer uso de sentencias DDL', '*utilizar los programas de aplicaciones que le corresponden', 'consultar el diccionario de datos', 'ninguna de las opciones'],
        'El usuario paramétrico (un cajero, un empleado de ventas) hace siempre las mismas operaciones con aplicaciones ya programadas (transacciones enlatadas).', PG),
    varias('El usuario DBA es quien:',
           ['Prueba los códigos ejecutables.', '*Define el esquema conceptual en el DBMS.', 'Interactúa con aplicaciones generadas por el programador de aplicaciones.', 'Diseña las estructuras de datos a utilizar.', '*Escribe sentencias DDL.'],
           'El DBA define los esquemas conceptual e interno con sentencias DDL, las restricciones, la seguridad y los procedimientos de respaldo. Probar programas es del programador; usar aplicaciones, del usuario final; elegir las estructuras es tarea del diseñador de la base.', PG),
    varias('Las desventajas de la redundancia son:',
           ['*Pérdida de espacio físico.', 'Mayor inseguridad para la BD.', '*Inconvenientes con las actualizaciones.', 'Menor disponibilidad de datos.', '*Posibles inconsistencias.'],
           'Guardar lo mismo en varios lugares ocupa más espacio, obliga a actualizar cada copia y, si una se olvida, los datos quedan inconsistentes.', PG),
    una('Cuando dos tablas se relacionan entre sí con múltiples asociaciones (muchos a muchos):',
        ['Las relaciones se definen en ambas tablas', '*Debe crearse otra tabla que relacione estas dos tablas', 'Deberá unirse las dos tablas en una única tabla', 'Ninguna opción es correcta'],
        'Una relación N a N se resuelve con una tabla intermedia cuya PK está formada por las PK de las dos tablas (que además son FK).', PG),
]

SUBLENG = [
    una('Elegí el tipo de instrucción que corresponde a la acción «agregar un nuevo estudiante»:', ['*DML', 'DCL', 'DDL', 'Ninguna de las opciones'],
        'Insertar filas (INSERT) es manipulación de datos: DML.', PG),
    una('Elegí el tipo de instrucción que corresponde a la acción «cambiar la dirección y teléfono de un cliente, por actualización de datos del mismo»:', ['DDL', 'DCL', '*DML', 'Ninguna de las opciones'],
        'Modificar valores de filas (UPDATE) es DML.', PG),
    una('Elegí el tipo de instrucción que corresponde a la acción «crear un índice para acelerar el acceso al archivo de exámenes»:', ['*DDL', 'DCL', 'DML', 'Ninguna de las opciones'],
        'CREATE INDEX define un objeto de la base: DDL.', PG),
    una('Elegí el tipo de instrucción que corresponde a la acción «agregar la restricción en la tabla Artículos: que stock de un artículo no puede ser menor a stock mínimo»:', ['*DDL', 'DCL', 'DML', 'Ninguna de las opciones'],
        'Es un ALTER TABLE … ADD CONSTRAINT … CHECK: cambia la definición de la tabla, DDL.', PG),
    varias('Marcá las acciones que corresponden al lenguaje DML:',
           ['Definir un atributo como PK.', '*Borrar un producto de la tabla porque ya no se comercializa.', '*Insertar un nuevo producto en la tabla.', 'Quitar una clave foránea de una tabla.', 'Cambiar derechos a un usuario.'],
           'DELETE e INSERT son DML. Definir o quitar una PK o una FK es DDL (ALTER TABLE). Los derechos son DCL (GRANT, REVOKE).', PG),
    una('¿A qué sublenguaje corresponde «Asignar el derecho de borrar datos al usuario JJGuzman»?', ['DML', '*DCL', 'DDL'],
        'GRANT DELETE ON … TO … es control de datos: DCL.', PG),
    una('¿A qué sublenguaje corresponde «Quitar la columna Observación de la tabla DetalleVentas»?', ['DML', 'DCL', '*DDL'],
        'ALTER TABLE DetalleVentas DROP COLUMN Observacion cambia la estructura: DDL. En cambio, «eliminar los artículos no vendidos en el último año» es un DELETE: DML.', PG),
]

ARQ = [
    una('La independencia física de datos es la posibilidad de (opción única):',
        ['*Cambiar el esquema interno sin modificar el esquema conceptual', 'Cambiar el esquema conceptual sin modificar los esquemas externos', 'Cambiar el esquema conceptual sin modificar los programas de aplicación',
         'Cambiar el esquema conceptual sin modificar los esquemas externos y los programas de aplicación', 'Ninguna de las opciones es correcta'],
        'Física: se cambia cómo se guardan los datos (archivos, índices) y el esquema conceptual no se entera. Lógica: se cambia el conceptual sin tocar los externos ni los programas.', PG),
    una('La independencia lógica de datos es la posibilidad de:',
        ['Cambiar el esquema conceptual sin modificar solo los esquemas externos', 'Cambiar el esquema conceptual sin modificar solo los programas de aplicación', 'Cambiar el esquema interno sin modificar el esquema conceptual',
         '*Cambiar el esquema conceptual sin modificar los esquemas externos y los programas de aplicación', 'Ninguna de las opciones es correcta'],
        'Es la definición de Elmasri: cambiar el esquema conceptual (agregar un atributo, una tabla) sin cambiar los esquemas externos ni los programas que se apoyan en ellos.', PG),
    una('La Independencia de datos se logra cuando (opción única):',
        ['Se puede cambiar de DBMS sin modificar los programas de aplicación', '*Se puede cambiar un esquema de nivel inferior, sin afectar el del nivel inmediato superior', 'Se logra controlar la integridad de datos en la base de datos',
         'Se pueden modificar los programas de aplicación sin afectar la base de datos', 'Ninguna de las opciones es correcta'],
        'En la arquitectura de tres niveles, cada nivel se puede cambiar sin afectar al de arriba: el interno sin tocar el conceptual (física) y el conceptual sin tocar los externos (lógica).', PG),
    una('El esquema conceptual es:',
        ['La arquitectura de la base de datos', '*Un esquema donde se definen las relaciones y sus restricciones', 'El esquema al que pueden acceder los usuarios finales',
         'El esquema que describe las rutas de acceso a la base de datos', 'El esquema que mapea las entidades con su ubicación física'],
        'El conceptual describe toda la base para la comunidad de usuarios: tablas, atributos, relaciones y restricciones, sin detalles físicos. Las rutas de acceso son del interno y lo que ve cada usuario, del externo.', PG),
    una('Señalá el esquema de la arquitectura ANSI/SPARC en el que se definen los índices de una tabla (una opción correcta):',
        ['Esquema conceptual', '*Esquema interno', 'Esquema externo', 'Ninguna de las opciones es correcta'],
        'Los índices son estructuras físicas de acceso: van en el esquema interno.', PG),
    una('Señalá el esquema de la arquitectura ANSI/SPARC en el que se define la vista de un gerente de la empresa donde está instalada una base de datos:',
        ['Esquema interno', '*Esquema externo', 'Esquema conceptual', 'Ninguna de las opciones es correcta'],
        'Cada grupo de usuarios ve la parte de la base que le interesa: es un esquema externo (una vista).', PG),
    una('Señalá el esquema de la arquitectura ANSI/SPARC en el que se define la estructura de una tabla, con sus atributos y restricciones:',
        ['Esquema externo', '*Esquema conceptual', 'Indistinto entre nivel interno y conceptual', 'Esquema interno', 'Ninguna de las opciones es correcta'],
        'Tablas, atributos y restricciones son del esquema conceptual.', PG),
    vf('¿El nivel interno en un DBMS es el encargado de vincular la definición de las bases de datos (tablas) y los datos almacenados (registros) con la forma específica que el SO almacena los datos físicamente?', True,
       'El nivel interno describe el almacenamiento físico: cómo las tablas y registros se guardan en archivos, bloques e índices del sistema operativo.', FD),
]

ALM = [
    vf('El almacenamiento principal es el encargado de persistir los datos para su posterior uso.', False,
       'El principal (memoria RAM, caché) es volátil: se pierde al cortar la energía. Los datos persisten en el secundario (discos).', FD),
    una('Es conveniente utilizar el almacenamiento terciario al (opción única):',
        ['Almacenar la base de datos.', 'Leer una página de disco y recuperar el registro.', '*Realizar un backup de la base de datos.', 'Ninguna de las opciones.'],
        'El terciario (cintas, discos ópticos) es lento y barato, fuera de línea: sirve para copias de seguridad y archivo histórico.', PG),
    una('Cuando hay una solicitud de lectura de datos del disco, ¿qué pedido recibe el DBMS de parte de las aplicaciones? (una opción correcta)',
        ['*Tablas y registros', 'Información', 'Páginas', 'Dirección de una página', 'Ninguna de las opciones es correcta'],
        'La cadena es: la aplicación le pide registros (de tablas) al DBMS; el DBMS le pide páginas al administrador de archivos del SO; este le pide al administrador de disco los bloques físicos.', PG),
    una('Cuando hay una solicitud de consultar datos de la base de datos, ¿qué pedido hace el DBMS al administrador de archivos del S.O.? (una opción correcta)',
        ['Tablas y registros', 'Información', '*Páginas', 'Dirección de una página', 'Ninguna de las opciones es correcta'],
        'El DBMS trabaja con páginas: le pide al administrador de archivos la página que contiene el registro.', PG),
    una('¿Qué componente del S.O. maneja la correspondencia entre páginas y localización física en el disco? (una opción correcta)',
        ['Administrador de archivos', 'DBMS', '*Administrador de disco', 'Aplicaciones', 'Ninguna de las opciones es correcta'],
        'El administrador de archivos pide la página; el administrador de disco sabe en qué cilindro, pista y bloque está.', PG),
    una('Señalá la conformación de la dirección física de un bloque en el disco (opción única):',
        ['Número de clúster + Número de cilindro + Número de bloque', 'Número de disco + Número de cilindro + Número de pista', 'Número de buffer + Número de cilindro + Número de bloque',
         '*Número de pista + Número de cilindro + Número de bloque', 'Ninguna de las opciones.'],
        'La dirección de hardware de un bloque es cilindro, pista (superficie) y número de bloque dentro de la pista.', PG),
    una('Indicá cuál opción es correcta respecto a los ficheros en un DBMS. Los ficheros pueden ser:',
        ['*Ficheros de registros ordenados, ficheros de registros desordenados y ficheros que utilizan técnicas de dispersión', 'Ficheros extendidos, ficheros no extendidos y ficheros que utilizan técnicas de dispersión',
         'De bloques extendidos, De bloques no extendidos. Ordenados. Desordenados.'],
        'Por la organización de los registros, los ficheros son desordenados (heap), ordenados por un campo o dispersos (hashing). Extendida o no extendida es cómo entran los registros en los bloques, otra cosa.', FD),
    vf('Un fichero con organización de bloque no extendida es aquel que aloja los registros completando totalmente el bloque, es decir no desperdicia espacio de almacenamiento.', False,
       'No extendida: un registro no puede quedar partido entre dos bloques, así que al final del bloque queda espacio sin usar. La extendida es la que aprovecha todo el bloque partiendo registros.', FD),
    vf('Los índices son estructuras auxiliares que ayudan a guardar los datos en el disco de manera eficiente reduciendo la cantidad de espacio ocupado por las tablas.', False,
       'Los índices aceleran la búsqueda de registros; no reducen el espacio, al contrario, ocupan espacio extra.', FD),
    una('Indicá cuál es la opción correcta respecto a la clasificación de los índices.',
        ['Índice Secundario, Índice Principal e Índice Extendido', 'Índice Multinivel e Índice Superior', 'Índice Principal, Índice Agrupado e Índice Hashing', '*Índice Principal, Índice Secundario e Índice Agrupado'],
        'Los índices de un nivel son principales (sobre el campo clave de orden del fichero), agrupados (sobre un campo de orden no clave) y secundarios (sobre cualquier otro campo). Con ellos se arman los multinivel.', FD),
    una('El índice Principal (opción única):',
        ['Posee una entrada al archivo índice por cada registro en el archivo de datos.', 'Se utiliza cuando el archivo de datos ya posee un índice generado por otro atributo.',
         '*Necesita que el archivo de datos esté ordenado y es escaso o no denso.', 'Tiene niveles de índices y toma al nivel anterior como conjunto ordenado.'],
        'El principal se arma sobre el campo clave por el que está ordenado el fichero y tiene una entrada por bloque (el primer registro de cada bloque): es no denso.', PG),
    una('¿Cuántos archivos índices principales puede haber para un archivo de datos ordenado?', ['*Uno', 'Dos', 'Los que quiera', 'Uno por atributo', 'Ninguna de las opciones'],
        'El fichero está ordenado físicamente por un solo campo: hay a lo sumo un índice principal (o uno agrupado). Secundarios puede haber varios.', PG),
    vf('Un fichero ordenado por un campo clave puede tener un índice principal y a la vez disponer de un índice secundario y otro agrupado.', False,
       'Principal y agrupado se arman sobre el campo de orden del fichero (clave o no clave): o uno o el otro. Lo que sí puede tener, además, son índices secundarios.', FD),
    una('En el índice secundario los campos que lo conforman son:',
        ['Valor de la clave primaria y tantos punteros como valores repetidos haya en el archivo', '*Valor de un campo clave o no clave y puntero a bloque o registro', 'Valor de la clave primaria del archivo y puntero al bloque',
         'Valor del campo por el que se ordenó el fichero de datos y el puntero a registro', 'Valor de un campo no clave y puntero a bloque'],
        'El secundario se arma sobre un campo que no es el de orden; ese campo puede ser clave o no clave. Cada entrada tiene el valor y un puntero (a bloque o a registro).', PG),
    una('El índice Multinivel (opción única):',
        ['*Tiene niveles y cada nivel es un índice del nivel anterior.', 'Es un índice denso en todos los niveles.', 'Se utiliza cuando el archivo de datos es muy pequeño.',
         'Posee una entrada al archivo índice por cada registro en el archivo de datos.', 'Ninguna de las opciones.'],
        'El primer nivel es un índice del fichero; el segundo, un índice (no denso) del primero, y así hasta que el último entra en un bloque.', PG),
    escribir('El archivo Estudiantes tiene 15000 registros y se genera un índice denso por Apellido y Nombres (bloques de 8 KB, registros de longitud fija de 212 bytes, organización no extendida). ¿Cuántas filas tiene el archivo índice?',
             ['15000', '15.000'], 'Denso = una entrada por cada registro del archivo de datos: 15000 filas. El tamaño del bloque sirve para calcular cuántos bloques ocupa, no cuántas filas tiene.', PG, ph='Cantidad de filas'),
]

DIST = [
    una('Si necesitáramos fragmentar verticalmente una relación, para una base de datos distribuida, ¿qué operación del álgebra relacional se debería usar? (opción única)',
        ['Unión', '*Proyección', 'División', 'Intersección', 'Selección'],
        'Vertical = se reparten columnas: proyección (cada fragmento lleva la PK). Horizontal = se reparten filas: selección.', PG),
    una('Marcá la operación del álgebra relacional que permitiría volver a armar una relación, de una base de datos distribuida, que está fragmentada verticalmente (opción única):',
        ['Selección', 'Proyección', 'Intersección', 'Unión', '*Reunión'],
        'Los fragmentos verticales se juntan por la PK que comparten: reunión (join). Los horizontales se juntan con unión.', PG),
    varias('En un entorno de bases de datos distribuidas, indicá cuáles afirmaciones son correctas:',
           ['El usuario debe indicar en qué localidad está el dato que desea actualizar', 'Todas las localidades cuentan con el mismo contenido de la base de datos',
            'Todas las localidades tienen que tener el mismo DBMS para poder funcionar', '*Cada localidad es en sí un sistema de bases de datos', '*Las localidades participan en transacciones locales y globales'],
           'Cada localidad tiene su propio sistema y puede hacer transacciones locales y participar de globales. Gracias a la transparencia, el usuario no indica la localidad; los contenidos pueden ser distintos y los DBMS también (sistemas heterogéneos).', PG),
    varias('En un entorno de bases de datos distribuidas, indicá cuáles afirmaciones son correctas (otra versión):',
           ['*Puede haber réplicas totales o parciales de los datos', 'Las localidades no cuentan con datos locales, sólo acceden a la base de datos central', '*No es necesario que todas las localidades posean el mismo DBMS',
            'Tener un diseño con replicación no implica tener más disponibilidad de los datos', 'Una localidad solo puede trabajar con los datos ubicados en la base de datos local'],
           'La replicación puede ser total o parcial y aumenta la disponibilidad. Los DBMS pueden ser distintos. Cada localidad tiene datos propios y puede acceder a los de las otras.', PG),
    varias('Indicá cuáles afirmaciones son correctas en un entorno de bases de datos distribuidas:',
           ['Todas las localidades tienen que tener el mismo diseño y réplica', 'La fragmentación vertical se hace con la operación del álgebra relacional: división', 'Los usuarios deben indicar de qué localidad necesitan los datos',
            '*Se necesita un DBMS para administrar la base de datos distribuida', '*Hay un costo adicional de la transferencia de la información entre las localidades'],
           'Hace falta un DBMS distribuido que coordine las localidades, y mover datos por la red tiene un costo. La fragmentación vertical es con proyección; el usuario no indica localidades.', PG),
    varias('En un entorno de bases de datos distribuidas, indicá cuáles afirmaciones son correctas (tercera versión):',
           ['*El DBMS debe administrar el diccionario de datos o catálogo del sistema', 'Los datos de todas las localidades deben estar replicados en las bases de datos de las demás localidades',
            '*El DBMS debe administrar las transacciones que se producen', 'El usuario final debe conocer la estructura de la base de datos para solicitar la información que necesita', 'Los usuarios deben saber en qué réplica se encuentra el dato que necesitan'],
           'El DBMS distribuido maneja el catálogo global (dónde está cada fragmento) y las transacciones distribuidas. No todo tiene que estar replicado, y el usuario no necesita saber dónde está cada dato.', PG),
]

REL = [
    una('Una Clave candidata es (opción única):',
        ['Un atributo o conjunto de ellos que permiten encontrar rápidamente determinada fila buscada.', '*Un atributo o conjunto de ellos que cumplen con las condiciones de minimalidad y unicidad.',
         'Un atributo o conjunto de ellos que permiten identificar a cada registro de una tabla y puede utilizarse como FK.', 'Un atributo que forma parte del conjunto de atributos de una tabla utilizados como PK.',
         'Un atributo o conjunto de ellos que permiten vincular una tabla con otra.'],
        'Clave candidata: identifica cada fila (unicidad) y no le sobra ningún atributo (minimalidad). De las candidatas se elige la PK.', PG),
    una('Se tiene la entidad Clientes con dos claves candidatas: por un lado los atributos Tipo y Nro de documento y por otro el atributo Código de cliente. ¿Cuál de las dos opciones es mínima?',
        ['*Ambas son mínimas.', 'Código de cliente porque es solo un atributo.', 'Tipo y Nro de documento porque no es clave artificial.', 'Ninguna opción es correcta.'],
        'Minimalidad no es «tener menos atributos»: es que no se pueda sacar ninguno sin perder la unicidad. Ni el tipo ni el número solos identifican al cliente, así que el par es mínimo; el código también.', PG),
    una('Considerando el enunciado «Todos los profesionales de la clínica son médicos. De todos ellos se conoce el tipo y número de documento. Todos los médicos cuentan con matrícula profesional. Todos los médicos tienen número de legajo.», ¿cuál de las afirmaciones es correcta?',
        ['*Tanto legajo, como tipo y número de documento, como matrícula, son claves candidatas.', 'Tanto legajo, como tipo y número de documento, como matrícula, son claves foráneas.',
         'Tanto legajo, como tipo y número de documento, como matrícula, son claves simultáneas.', 'Ninguna es correcta.'],
        'Cada una identifica a un médico y es mínima: las tres son candidatas. Se elige una como PK y las otras quedan como claves alternativas (UNIQUE).', FN24),
    vf('La clave primaria puede estar compuesta por un conjunto de atributos. Si este conjunto es muy grande, por ejemplo de más de 3 atributos, se puede registrar Nulo en alguno de los atributos que la componen para agilizar la carga de datos.', False,
       'Regla de integridad de entidad: ningún atributo de la PK puede ser nulo, sea simple o compuesta.', PG),
    vf('Puede haber una tabla donde la clave primaria esté formada por todos los atributos de ella.', True,
       'Pasa en tablas que solo relacionan (por ejemplo, ALUMNOS_X_MATERIA con legajo y código de materia): la combinación completa es la que identifica.', PG),
    una('La regla de integridad referencial dice que:',
        ['Las claves foráneas en parte pueden ser nulas', 'Las claves foráneas no pueden ser nulas', '*Si la clave foránea tiene un valor, este debe coincidir con un valor de la clave primaria en la relación referenciada',
         'La clave foránea debe referenciar a un atributo que es clave primaria de la relación referenciada', 'Ninguna de las otras opciones'],
        'La FK puede ser nula (si el negocio lo permite), pero si tiene valor ese valor tiene que existir como PK en la tabla referenciada.', PG),
    varias('Entre el conjunto de restricciones denominadas reglas de negocio se pueden citar:',
           ['*El valor del atributo nota en la facultad es numérico y asume valores entre 1 y 10', '*Definir que un cliente no puede comprar más de 10000 en cuenta corriente',
            'La clave primaria no puede aceptar valores nulos', 'Concordancia del valor de la clave foránea con la clave primaria en otra tabla'],
           'Las reglas de negocio (restricciones semánticas) dependen de cada organización: el rango de la nota, el límite de crédito. Que la PK no sea nula (integridad de entidad) y que la FK coincida con una PK (integridad referencial) valen para cualquier base relacional.', PG),
    varias('Entre el conjunto de restricciones denominadas reglas de negocio se pueden citar (otra versión):',
           ['*Restringir que el monto mínimo para una caja de ahorro sea 7000', 'Concordancia del valor de la clave foránea con clave primaria', '*Definir que la calificación de un cliente puede ser: Buena, Regular o Excelente',
            '*Definir que el stock de un artículo no puede ser menor que cero', 'Especificar que la clave primaria no puede ser repetida'],
           'Monto mínimo, valores posibles de la calificación y stock no negativo son decisiones del negocio. La concordancia FK-PK y la unicidad de la PK son reglas propias del modelo relacional.', PG),
    varias('Ejemplos de las reglas de negocio son:',
           ['*Determinar que sólo se vende a clientes registrados', 'Definir que ningún atributo de la clave primaria puede asumir valor nulo', 'Especificar que el valor de la clave foránea debe coincidir con un valor de clave primaria en otra tabla.',
            'Definir que la clave primaria puede ser nula', '*Especificar que nunca un empleado debe ganar más que el gerente general.'],
           'Vender solo a clientes registrados y el tope de sueldo son reglas de esa organización. Las de PK y FK son integridad de entidad y referencial; «la PK puede ser nula» directamente está mal.', PG),
    varias('¿Cuáles de los siguientes elementos de una base de datos pueden ser utilizados para asegurar restricciones semánticas o reglas de negocio?',
           ['Tabla', 'Vista', 'Índice', '*Aserción', '*Trigger'],
           'Las restricciones semánticas que no entran en la definición de una tabla se aseguran con aserciones (CREATE ASSERTION) y con disparadores (triggers).', PG),
    varias('Señalá las características o propiedades de las relaciones que encuentres entre las opciones:',
           ['Las relaciones pueden tener tuplas repetidas en situaciones especiales', 'Los atributos mantienen el orden de creación', 'En cada intersección de tupla y columna se encuentra una estructura de datos',
            '*Cada valor que conforma a una tupla es atómico', '*Las tuplas de una relación no poseen ordenamiento'],
           'Una relación es un conjunto: no tiene tuplas repetidas ni orden de tuplas (ni de atributos), y cada valor es atómico.', PG),
]

ALG = [
    una('Marcá cuál de las siguientes afirmaciones es correcta (una sola opción):',
        ['La selección se emplea para obtener de una relación un subconjunto de atributos', '*La selección se emplea para obtener un subconjunto de tuplas de una relación que cumplen con una o varias condiciones dadas',
         'La selección se emplea para obtener, de una relación, un subconjunto de tuplas que representan las tuplas en común con otra relación', 'La selección se emplea para obtener las tuplas duplicadas de una relación', 'Ninguna de las opciones es correcta.'],
        'Selección (σ) filtra filas por una condición. Elegir columnas es proyección (π); las tuplas en común son la intersección.', PG),
    una('Marcá cuál de las siguientes afirmaciones sobre la intersección es correcta (una sola opción):',
        ['La intersección es una operación binaria que devuelve como resultado una relación que contiene todas las tuplas de ambas relaciones, eliminando las duplicadas',
         'La intersección es una operación binaria que devuelve como resultado una relación que contiene las tuplas de la segunda relación que no están en la primera',
         'La intersección es una operación binaria que devuelve como resultado una relación que contiene las tuplas de la primera relación que no están en la segunda',
         '*La intersección es una operación binaria que devuelve como resultado una relación que contiene las tuplas en común de ambas relaciones', 'Ninguna de las opciones es correcta'],
        'Intersección: las tuplas que están en las dos (relaciones compatibles con la unión). Todas sin repetir es la unión; las de una que no están en la otra, la diferencia.', PG),
    una('Marcá cuál de las siguientes afirmaciones sobre la unión es correcta (una sola opción):',
        ['La unión es una operación binaria que devuelve como resultado una relación que contiene las tuplas de la primera relación que no están en la segunda.',
         '*La unión es una operación binaria que devuelve como resultado una relación que contiene todas las tuplas de ambas relaciones, eliminando las duplicadas',
         'La unión es una operación binaria que devuelve como resultado una relación que contiene las tuplas en común de ambas relaciones.',
         'La unión es una operación binaria que devuelve como resultado una relación que contiene las tuplas de la segunda relación que no están en la primera', 'Ninguna de las otras opciones es correcta'],
        'Unión: todas las tuplas de las dos relaciones (compatibles), sin repetidas.', PG),
    varias('El producto cartesiano es una operación binaria con las siguientes características:',
           ['Selecciona los atributos de una relación', '*No aplica condiciones para trabajar con las tuplas', 'Selecciona las tuplas que cumplen con condiciones determinadas',
            '*Devuelve todas las posibles combinaciones de tuplas.', 'Concatena solamente relaciones que son compatibles respecto a la Unión'],
           'El producto cartesiano combina cada tupla de una relación con cada tupla de la otra, sin condición y sin pedir compatibilidad.', PG),
    varias('¿Cuáles de las siguientes afirmaciones son características de la operación reunión o concatenación?',
           ['*Se utiliza para combinar dos tuplas por una condición indicada', 'Contiene solamente atributos no comunes entre las relaciones', 'Se utiliza para combinar tuplas con todas las combinaciones posibles',
            '*La relación entre dos tuplas se hace en base a atributos en común.', 'Se utiliza para eliminar filas duplicadas'],
           'La reunión combina tuplas de dos relaciones que cumplen una condición sobre atributos en común (es un producto cartesiano seguido de una selección). Todas las combinaciones es el producto cartesiano.', PG),
    una('La Reunión o Concatenación Natural (NATURAL JOIN) requiere para efectuarse que (una sola opción):',
        ['Los atributos tengan nombres distintos pero basados en el mismo dominio.', '*Los atributos involucrados deben tener el mismo nombre en ambas relaciones, según la definición estándar.',
         'Ambos deben existir pero con distinto nombre y dominio, según la definición estándar.', 'Los atributos sean complementarios entre sí.', 'Los atributos se encuentren en el mismo orden dentro de cada relación'],
        'La natural iguala los atributos que se llaman igual en las dos relaciones y deja una sola copia de cada uno.', PG),
    una('La reunión o concatenación externa es (una sola opción):',
        ['No es una operación válida del álgebra relacional', 'Es una operación que selecciona todas las combinaciones posibles entre las tuplas de ambas relaciones',
         'Es una operación del álgebra relacional que devuelve solamente las tuplas que no cumplen con el criterio de concatenación',
         '*Es una operación del álgebra relacional que devuelve las tuplas que cumplen con la condición y aquellas deseadas que no cumplen.', 'Ninguna de las opciones es correcta'],
        'La externa devuelve lo mismo que la interna más las tuplas de una (o de las dos) relaciones que no tienen pareja, completadas con nulos.', PG),
    varias('La reunión o concatenación externa se clasifica en:',
           ['*Reunión o Concatenación Externa Izquierda (LEFT JOIN) cuando devuelve las tuplas que cumplen el criterio y las tuplas de la relación de la izquierda que no cumplen con el criterio',
            'Reunión o Concatenación Externa Exclusiva (EXCLUSIVE JOIN), cuando devuelve solamente las tuplas que no cumplen con el criterio de concatenación',
            'Reunión o Concatenación Externa Inclusiva (INCLUSIVE JOIN) cuando devuelve las tuplas que se encuentran en ambas relaciones.',
            '*Reunión o Concatenación Externa Derecha (RIGHT JOIN) cuando devuelve las tuplas que cumplen el criterio y las tuplas de la relación de la derecha que no cumplen con el criterio',
            '*Reunión o Concatenación Externa Completa (FULL JOIN) cuando devuelve las tuplas que cumplen el criterio y las tuplas de ambas relaciones que no cumplen con el criterio.'],
           'Son tres: izquierda, derecha y completa. «Exclusiva» e «inclusiva» no existen.', PG),
    una('Señalá la opción correcta respecto a la operación que permite concatenar tuplas (una sola opción):',
        ['Reunión o concatenación con LEFT JOIN', 'Reunión o concatenación con RIGHT JOIN', 'Reunión o concatenación con EQUIJOIN', 'Reunión o concatenación con FULL JOIN', '*Todas las opciones son correctas'],
        'Todas son reuniones: la equirreunión (interna, con «=») y las externas izquierda, derecha y completa.', PG),
]

# ═══════════════════════════════ 2º PARCIAL ═══════════════════════════════
FN = [
    una('Señalá a qué forma normal pertenece el siguiente tramo de una definición: «…todos los dominios simples subyacentes de los atributos contienen valores atómicos y monovalentes.»',
        ['2FN', '4FN', '*1FN', 'FNBC', '3FN'], 'Atómicos y monovalentes (un solo valor por atributo, sin grupos repetitivos) es la 1FN.', PG),
    una('¿En cuál de los siguientes casos tiene sentido analizar si una relación cumple con la 2FN? (sólo una opción)',
        ['En ninguno de los casos tiene sentido el análisis.', 'Cuando la relación tiene más de una clave candidata.', 'Cuando la PK está compuesta solo por un atributo.',
         '*Cuando la PK está compuesta por más de un atributo.', 'Cuando las claves candidatas dependen transitivamente de la PK.'],
        'La 2FN pide que nada dependa de una parte de la PK. Si la PK tiene un solo atributo no hay partes: una tabla en 1FN con PK simple ya está en 2FN.', PG),
    una('¿En cuál de los siguientes casos tiene sentido analizar si una tabla cumple con la 3FN? (sólo una opción)',
        ['Cuando la PK está compuesta solo por un atributo, no importando si está en 2FN', 'Cuando está en 1FN y no en la 2FN', 'Cuando las claves primarias son múltiples',
         '*Cuando la tabla está en la 2FN', 'Cuando la tabla tiene más de una clave foránea.'],
        'Las formas normales se cumplen en orden: para estar en 3FN primero hay que estar en 2FN.', FN1),
    varias('¿Cuáles de las siguientes afirmaciones son correctas?',
           ['Una clave primaria compuesta podría aceptar valores Nulos en alguno de sus atributos siempre y cuando no haya otra Tupla con exactamente la misma combinación de datos.',
            'Una relación se encuentra en 2FN si la misma se encuentra en 1FN y además todos los atributos no clave dependen en forma parcial de la clave primaria.',
            'La clave primaria es un atributo o conjunto de atributos que sólo deben cumplir con la propiedad de unicidad.',
            '*Un atributo X define funcionalmente a otro atributo Y si para cada valor de X se encuentra un solo valor de Y.',
            '*Una relación se encuentra en 3FN si la misma se encuentra en 2FN y no existe dependencia funcional entre atributos no clave.'],
           'Ningún atributo de la PK puede ser nulo. En 2FN los no clave dependen en forma completa (no parcial) de la PK. La PK cumple unicidad y minimalidad. Las otras dos son las definiciones de dependencia funcional y de 3FN.', PG),
    varias('¿Cuáles de las siguientes afirmaciones NO son correctas?',
           ['Un atributo X define funcionalmente a otro atributo Y si para cada valor de X se encuentra un solo valor de Y.',
            '*Una clave primaria compuesta podría aceptar valores Nulos en alguno de sus atributos siempre y cuando no haya otra Tupla con exactamente la misma combinación de datos.',
            '*La clave primaria es un atributo o conjunto de atributos que sólo deben cumplir con la propiedad de unicidad.',
            'Una relación se encuentra en 3FN si la misma se encuentra en 2FN y no existe dependencia funcional entre atributos no clave.',
            '*Una relación se encuentra en 2FN si la misma se encuentra en 1FN y además todos los atributos no clave dependen en forma parcial de la clave primaria.'],
           'Es la pregunta anterior al revés: están mal la de los nulos en la PK, la de «solo unicidad» (falta minimalidad) y la de «dependen en forma parcial» (es completa).', PG),
    varias('Indicá cuáles de las siguientes afirmaciones son correctas para una dependencia funcional X → Y entre dos conjuntos de atributos X e Y de una relación R:',
           ['Ninguna es correcta.', '*Los valores del componente X de una tupla determinan los valores del componente Y.', '*Los componentes Y de una tupla están determinados por los componentes X.',
            'Los componentes X de una tupla están determinados por los componentes Y.', 'Si X → Y en R, esto supone que Y → X en R.'],
           'X → Y: a igual X, igual Y. La dependencia no es simétrica: legajo → nombre no implica nombre → legajo.', PG),
    varias('Las bases de datos relacionales se normalizan para:',
           ['*Evitar la redundancia de los datos', 'Deducir el número de atributos en la clave primaria.', 'Reducir la cantidad de Relaciones del modelo resultante.',
            '*Proteger la integridad de los datos', '*Evitar problemas de actualización de los datos en las tablas.'],
           'Normalizar elimina la redundancia y con ella las anomalías de inserción, modificación y borrado, que dañan la integridad. Normalmente aumenta la cantidad de tablas.', PG),
    vf('«El objetivo de la Segunda Forma Normal (2FN) es reducir la cantidad de atributos de una tabla, para que el motor de base de datos funcione más rápido y use menos memoria.»', False,
       'El objetivo es sacar las dependencias parciales de la PK (y con ellas la redundancia), no la velocidad ni la memoria.', PG),
]

# Modelos de las preguntas (los de las capturas, pasados a tablas)
EMP_JEFE = mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'fecha_ingreso', 'salario', 'legajo_jefe>FK a EMPLEADOS']))
LEER = [
    una('Considerando que el atributo legajo_jefe referencia al atributo legajo en la tabla Empleados, indicá qué situaciones permite registrar.' + EMP_JEFE,
        ['Cada jefe puede tener solo un empleado a su cargo.', 'Cada empleado puede tener más de un jefe en un momento dado.', '*Empleados con y sin jefe asignados.',
         'Una estructura matricial con varios jefes por empleado.', 'Ninguna es correcta.'],
        'legajo_jefe es una FK a la misma tabla y no es parte de la PK: cada empleado tiene a lo sumo un jefe (puede quedar nulo) y un mismo legajo puede repetirse como jefe de muchos.', FN24),
    una('Observá el modelo y seleccioná la opción correcta.' + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'legajo_jefe>FK'])),
        ['Permite registrar un empleado con muchos jefes.', '*Permite registrar un jefe con muchos empleados.'],
        'Cada fila (empleado) tiene un solo legajo_jefe; el mismo jefe puede aparecer en muchas filas.', FN1),
    vf('Teniendo en cuenta la regla de negocio «en una organización del tipo tradicional un empleado NO puede tener más de un jefe al mismo tiempo», ¿la tabla cumple con el requerimiento?'
       + mod(('EMPLEADO', ['*Leg_Empleado', 'Nombre_Empleado', 'Apellido_Empleado', 'Fecha_Nacimiento', 'Fecha_Ingreso', 'Leg_Jefe>FK'])), True,
       'Leg_Jefe es un solo atributo en la fila del empleado: no hay forma de cargarle dos jefes.', FN2),
    una('Dada la siguiente estructura de tabla, indicá qué otras tablas deben crearse en el modelo.'
        + mod(('Persona', ['*nroDoc', '*tipoDoc>FK', 'nombre', 'apellido', 'idProfesion>FK', 'idTurno>FK', 'nroDocJefe>FK a Persona', 'tipoDocJefe>FK a Persona'])),
        ['No son necesarias otras tablas', '*Profesiones y Turnos', 'Profesiones, Turnos y Jefes', 'Jefes'],
        'idProfesion e idTurno son FK: necesitan sus tablas. El jefe es otra persona, así que (nroDocJefe, tipoDocJefe) referencia a la misma tabla Persona: no hace falta una tabla Jefes.', FN24),
    vf('En la relación ALUMNOS, e-mail es la mejor clave primaria y se debe modificar el modelo.'
       + mod(('ALUMNOS', ['*nro_legajo', 'tipo_doc>FK', 'nro_doc', 'apellido', 'nombres', 'e_mail'])), False,
       'El e-mail puede cambiar o faltar; una PK tiene que ser estable y no nula. El legajo sirve como PK y el modelo no se tiene que cambiar por eso.', FN1),
    vf('En la relación EMPLEADOS la clave primaria es mínima.' + mod(('EMPLEADOS', ['*nroDoc', '*idTipoDoc>FK', 'apellido', 'nombre', 'legajo'])), True,
       'Ni el número ni el tipo de documento solos identifican a una persona; juntos sí, y no sobra ninguno: es mínima.', FN1),
    una('Dadas las siguientes tablas, seleccioná la opción correcta:' + mod(('ALUMNOS', ['*legajo', 'nombre', 'apellido', 'fecha_nac']), ('ASISTENCIAS', ['*legajo>FK', '*fecha_hora_ing', 'fecha_hora_egreso'])),
        ['En la tabla Asistencias, legajo puede ser nulo por ser clave foránea.', 'En la tabla Asistencias el legajo debe ser de un alumno existente y puede o no tener fecha_hora_ing.',
         '*En la tabla Asistencias el legajo debe ser de un alumno existente y debe tener fecha_hora_ing.', 'En la tabla Asistencias, fecha_hora_ing puede ser nulo hasta que se conozca la fecha-hora de ingreso.',
         'Ninguna de las otras opciones es correcta'],
        'legajo y fecha_hora_ing forman la PK: ninguno puede ser nulo. Además legajo es FK, así que tiene que existir en ALUMNOS.', FN24),
    una('¿En qué forma normal se encuentra la siguiente tabla de Asistencia de Empleados?'
        + mod(('Asistencias', ['*legajo', 'nombre', 'apellido', 'fechaNacimiento', 'fechaHoraIngreso', 'fechaHoraEgreso'])),
        ['*No aplica 1FN, tampoco 3FN, ni 2FN.', '1 FN', '2 FN', '3 FN', 'Ninguna es correcta.'],
        'Un empleado tiene muchas asistencias, así que legajo no puede ser la PK: se repetiría. Sin una PK válida no es una relación bien definida y no se puede hablar de ninguna forma normal.', FN1),
    varias('En una empresa donde los empleados hacen turnos rotativos se obtienen los siguientes registros de la tabla ASISTENCIAS (PK: Legajo y Fecha_Ingreso). Luego de revisar la salida de datos, indicá las afirmaciones correctas:'
           + aco.tabla([['Jose', 'Perez', '6781', '12/10/2019 9:00', '12/10/2019 18:00'], ['Juan', 'Echevarría', '6782', '12/10/2019 18:00', '13/10/2019 2:00'],
                        ['Miguel', 'Russo', '6790', '14/5/2019 9:00', '14/5/2019 18:00'], ['Jose', 'Perez', '6781', '14/5/2019 9:00', '14/5/2019 18:00'],
                        ['Luis', 'Ponce', '6741', '13/8/2019 14:00', '13/8/2019 20:00'], ['Miguel', 'Russo', '6790', '19/12/2019 9:00', '19/12/2019 18:00']],
                       ['Nombre', 'Apellido', 'Legajo (PK)', 'Fecha_Ingreso (PK)', 'Fecha_Egreso']),
           ['La tabla está en 2FN porque los atributos Nombre y Apellido no dependen en forma completa de la PK.', '*La tabla No está en 3FN ni tampoco en 2FN porque hay atributos que no dependen en forma completa de la PK.',
            'La PK no es única, para lograr que sea única debería incluir el atributo Fecha_Egreso como parte de la clave.', 'La tabla está en 3FN porque todos los atributos no clave dependen en forma directa de la PK completa o en parte.',
            '*La tabla no está en 3FN pero sí en 1FN porque todos sus atributos son atómicos.'],
           'Nombre y Apellido dependen solo de Legajo (una parte de la PK): dependencia parcial, no está en 2FN (ni en 3FN). Los valores son atómicos, así que sí está en 1FN. Legajo + Fecha_Ingreso ya es única.', FN24),
    una('¿Qué no se cumple o falta en esta entidad?' + mod(('FACTURAS', ['*nro_factura', '*numero_sucursal', 'nombre_sucursal', 'fecha_factura', 'id_cliente>FK'])),
        ['Falta el número de CUIT del cliente.', 'El id_cliente debería ser parte de la PK.', 'No se cumple 1FN.', 'No se cumple ninguna forma normal.', '*Ninguna es correcta.'],
        'Está en 1FN y el CUIT se obtiene por id_cliente. Lo que falla es la 2FN (nombre_sucursal depende solo de numero_sucursal), pero esa opción no está: ninguna es correcta.', FN1),
    una('¿Qué no se cumple o falta en esta entidad?' + mod(('CLIENTES', ['*cuit', 'apellido', 'nombre', 'calle', 'calle_nro', 'id_barrio>FK'])),
        ['*Ninguna respuesta es correcta.', 'No cumple 1FN.', 'No cumple 2FN.', 'Calle, calle_nro e id_barrio, debe integrar el atributo domicilio, con Fk a la entidad DOMICILIOS.', 'Todas son correctas'],
        'PK simple (cuit) y atributos atómicos que dependen solo de ella: está en 3FN. No hace falta una tabla de domicilios.', FN2),
    una('Considerando la siguiente tabla de Facturas, ¿cuál de las siguientes afirmaciones es falsa?'
        + mod(('FACTURAS', ['*tipoFactura', '*numeroFactura', '*fechaFacturacion', '*nroDoc>FK', '*tipoDoc>FK', 'precioALaFecha', 'idArticulo>FK', 'idCategoria>FK', 'cantidadArticulos'])),
        ['La clave primaria no es mínima.', '*Está normalizada en 3FN.', 'Ninguna es correcta'],
        'Tipo y número ya identifican la factura: sobran la fecha y el documento en la PK (no es mínima, eso es verdadero). Con el artículo adentro, cada factura tendría un solo artículo o se repetirían los datos: no está normalizada. La falsa es la de 3FN.', FN1),
    una('Considerando las siguientes tablas normalizadas en 3FN, indicá qué afirmación es correcta:'
        + mod(('FACTURAS', ['*NROFACTURA', 'FECHA', 'IDARTICULO>FK', 'CANTIDAD', 'IDCLIENTE>FK']), ('ARTICULOS', ['*IDARTICULO', 'DESCRIPCION', 'PRECIO'])),
        ['Una factura puede contener varios artículos y pertenecer a un cliente.', 'Una factura puede contener muchos artículos y pertenecer a varios clientes.',
         'Una factura puede contener un artículo y pertenecer a varios clientes.', '*Ninguna es correcta.'],
        'IDARTICULO e IDCLIENTE están en la fila de la factura (PK NROFACTURA): cada factura tiene un solo artículo y un solo cliente. Ninguna opción dice eso.', FN24),
    varias('¿Qué opciones describen el modelo de datos siguiente?'
           + mod(('FACTURAS', ['*NroFactura', 'Fecha', 'IdArticulo>FK', 'Cantidad', 'IdCliente>FK']), ('ARTICULOS', ['*IdArticulo', 'Descripcion']),
                 ('CLIENTES', ['*IdCliente', 'Apellido', 'Nombres']), ('HISTO_PRECIOS', ['*IdArticulo>FK', '*FechaDesde', 'Precio'])),
           ['Un cliente debe tener una factura al menos registrada para tener sus datos', 'Un precio histórico corresponde a uno o a varios productos',
            '*Una factura corresponde a un solo cliente y un cliente puede tener ninguna factura o varias facturas asociadas.',
            'Una factura contiene un solo artículo y el precio de venta del mismo no se puede obtener del histórico de precios.',
            '*Una factura contiene un solo artículo y el precio de venta del mismo se puede obtener del histórico de precios.'],
           'IdCliente está en la factura: un cliente por factura, y un cliente puede no tener facturas. El artículo también está en la factura (uno solo); su precio a la fecha sale de HISTO_PRECIOS buscando la FechaDesde vigente. Cada precio histórico es de un artículo.', FN1),
    una('Indicá cuál afirmación es correcta según estas relaciones.'
        + mod(('DETALLE_FACTURA', ['*tipo_factura>FK', '*nro_factura>FK', '*cod_producto>FK', 'precio_sin_iva_unitario(neto)', 'porcentaje_iva_aplicado', 'cantidad', 'sub_total']),
              ('PRODUCTO', ['*cod_producto', 'descripcion', 'precio_sin_iva', 'porcentaje_iva', 'fecha_ultima_actualizacion_precio', 'stock_minimo', 'stock_actual'])),
        ['*El porcentaje_iva_aplicado en una venta particular es igual al porcentaje_iva de la tabla Productos en el mismo instante (temporal) de la venta y el sub_total es calculable.',
         'El porcentaje_iva_aplicado en una venta particular refleja el porcentaje_iva de la tabla Productos a la fecha de la venta y el sub_total no es calculable.',
         'El porcentaje_iva_aplicado en una venta particular siempre coincide con el porcentaje_iva de la tabla Productos.', 'Ninguna es correcta.'],
        'Al vender se copia el porcentaje de IVA vigente en ese momento; después el del producto puede cambiar, así que no siempre coinciden. El sub_total se calcula con precio, IVA y cantidad.', FN2),
    una('Indicá cuál afirmación es correcta respecto al atributo fecha_ultima_actualizacion_precio.'
        + mod(('PRODUCTO', ['*cod_producto', 'descripcion', 'precio_sin_iva', 'porcentaje_iva', 'fecha_ultima_actualizacion_precio', 'stock_minimo', 'stock_actual'])),
        ['Nunca puede ser nulo o desconocido.', '*Puede ser nulo o desconocerse y si se conoce se puede actualizar todas las veces que sea necesario.', 'Permite conocer la evolución de precios del producto en el tiempo.',
         'No es posible registrar un producto nuevo si no se cuenta con el precio.', 'Ninguna es correcta.'],
        'No es parte de la PK, así que puede ser nulo (un producto recién cargado). Guarda solo la última fecha: se pisa en cada cambio y no da la evolución, que necesitaría una tabla histórica.', FN2),
    una('Indicá cuál afirmación es correcta sobre el historial de roles de un empleado.'
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'telefono']), ('HISTORIAL_LABORAL', ['*legajo>FK', '*cod_rol>FK', 'fecha_desde']), ('ROLES', ['*cod_rol', 'descripcion'])),
        ['Un empleado puede ocupar varias veces el mismo rol en diferentes períodos de tiempo.', 'Pueden existir roles sin empleados asignados pero cada empleado tiene asignado al menos un rol.',
         '*Si un empleado tiene asignado un rol se puede desconocer la fecha desde que se le otorgó ese rol.', 'No puede haber roles si no existen empleados con ese rol.', 'Ninguna es correcta.'],
        'La PK es (legajo, cod_rol): el mismo empleado no puede tener dos veces el mismo rol. fecha_desde no está en la PK, así que puede quedar nula. Nada obliga a que un empleado tenga rol.', FN2),
    una('Indicá cuál afirmación es correcta teniendo en cuenta el atributo salario.'
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'telefono']), ('HISTORIAL_LABORAL', ['*legajo>FK', '*cod_rol>FK', 'fecha_desde', 'salario']), ('ROLES', ['*cod_rol', 'descripcion', 'salario'])),
        ['El modelo no está en ninguna forma normal.', 'El modelo sólo está en 1FN, pero no en 2FN.', '*El modelo está en 3FN.', 'El modelo sólo está en 2FN, pero no en 3FN.', 'Ninguna de las otras opciones es correcta'],
        'El salario de ROLES es el actual del rol; el de HISTORIAL_LABORAL es el que cobró ese empleado en ese rol (puede ser otro). Son datos distintos y cada uno depende de toda su PK: 3FN.', FN2),
    una('Indicá qué afirmación es correcta (forma normal de las tablas):'
        + mod(('CLIENTES', ['*Nro_Cliente', 'Nombre_Razon_Social', 'Calle', 'Nro', 'Piso', 'Cod_Barrio>FK', 'Nombre_Barrio']), ('BARRIO', ['*Cod_Barrio', 'Cod_Ciudad>FK']),
              ('CIUDAD', ['*Cod_Ciudad', 'Nombre_Ciudad', 'Cod_Provincia>FK']), ('PROVINCIA', ['*Cod_Provincia', 'Nombre_Provincia'])),
        ['Todas las tablas se encuentran en 2FN.', '*La tabla clientes se encuentra en 2FN y el resto de las tablas en 3FN.', 'Todas las tablas se encuentran en 3FN.', 'Ninguna de las opciones es correcta.'],
        'En CLIENTES, Nombre_Barrio depende de Cod_Barrio, que no es clave: dependencia transitiva, queda en 2FN. Nombre_Barrio tendría que estar en BARRIO. Las otras tres están en 3FN.', FN2),
    una('¿En qué forma normal se encuentra la tabla siguiente?' + mod(('ARTICULOS', ['*idArticulo', '*idCategoria', 'nombre', 'descripcion', 'nombreCategoria', 'precioUnitario'])),
        ['La tabla se encuentra en 3FN.', 'La tabla está en 2FN pero no en 3FN.', 'La tabla se encuentra en 2FN.', '*La tabla está en 1FN.', 'Ninguna opción es correcta.'],
        'nombreCategoria depende solo de idCategoria, una parte de la PK: dependencia parcial. Está en 1FN pero no en 2FN.', FN2),
    una('Se almacena información sobre productos de computación, por ejemplo: impresora «Fast Multifunción», del modelo «XP-2101», que sólo es provisto por la marca «EPSON» ya que cada marca tiene sus propios modelos. Dadas las siguientes tablas, seleccioná la opción correcta:'
        + mod(('PRODUCTOS', ['*codProducto', 'nombre', 'idMarca>FK', 'idModelo>FK', 'fechaFabricacion']), ('MARCAS', ['*idMarca', 'marca']), ('MODELOS', ['*idModelo', 'modelo'])),
        ['El modelo se encuentra en 3FN.', '*El modelo se encuentra en 2FN.', 'El modelo se encuentra en 1FN.', 'Ninguna es correcta.'],
        'Cada modelo es de una sola marca: idModelo → idMarca. En PRODUCTOS, idMarca depende de la PK a través de idModelo (transitiva): está en 2FN, no en 3FN. idMarca tendría que ir en MODELOS.', FN2),
    vf('Teniendo en cuenta el requerimiento «una persona puede tener más de un teléfono de contacto», ¿es verdadero que las tablas modeladas NO cumplen con el requerimiento pedido?'
       + mod(('TELEFONOS', ['*Numero_Telefono', 'Tipo_Telefono']), ('PERSONAS', ['*DNI', 'Apellido', 'Nombre', 'Numero_Telefono>FK'])), True,
       'Numero_Telefono está en la fila de la persona: cada persona tiene un solo teléfono. Para varios hace falta una tabla intermedia (DNI, Numero_Telefono).', FN2),
    vf('Teniendo en cuenta los requerimientos «de los productos se registra un Código como PK, junto con un Nombre; cada producto tiene sólo un precio actual de venta; se desea conservar los precios de venta anteriores; los precios sólo pueden cambiar una vez al día», la tabla Historia_precios está completa en su definición.'
       + mod(('PRODUCTOS', ['*Codigo', 'Nombre', 'precio_actual']), ('HISTORIA_PRECIOS', ['*Codigo', '*Fecha', 'precio_venta'])), False,
       'La PK (Codigo, Fecha) está bien (un cambio por día), pero a Codigo le falta ser FK a PRODUCTOS: sin eso se podría cargar historia de un producto que no existe.', FN2),
    una('Esta porción de modelo relacional tiene algunos errores. ¿Cuál afirmación los define mejor?'
        + mod(('FACTURAS', ['*nro_factura', '*numero_sucursal>FK', 'fecha_factura', 'id_cliente>FK']), ('DETALLES_FACTURAS', ['*nro_factura', '*numero_sucursal>FK', '*id_articulo>FK', 'cantidad', 'precio']),
              ('NOTAS_PEDIDOS', ['*id_nota_pedido', 'fecha_nota_pedido', 'id_proveedor>FK']), ('DETALLE_NOTAS_PEDIDOS', ['*id_nota_pedido', '*id_articulo>FK', 'cantidad']),
              ('PROVEEDORES/CLIENTES', ['*codigo', 'razon_social', 'clasificador>FK']), ('ARTICULOS', ['*id_articulo', 'nombre_articulo', 'precio'])),
        ['Notas_Pedidos y Facturas deberían ser una única tabla.', 'Algunas Fk son necesarias sólo si se quiere realizar controles de integridad.',
         '*Las FK en la tabla Detalle_Facturas y Detalle_Nota_Pedidos no son precisas. Además falta la tabla referencia del atributo clasificador.',
         'Las FK en la tabla Detalle_Facturas no son precisas. Además id_proveedor no puede referenciar a código.', 'Ninguna es correcta.'],
        'En DETALLES_FACTURAS, (nro_factura, numero_sucursal) tiene que ser una sola FK compuesta a FACTURAS; en DETALLE_NOTAS_PEDIDOS falta la FK id_nota_pedido. clasificador es FK pero no hay tabla de clasificadores. id_proveedor sí puede referenciar a codigo.', FN2),
    una('Considerando la 3ra Forma Normal, ¿cuál de estas afirmaciones es correcta?'
        + mod(('PRODUCTOS', ['*ID', 'descripcion', 'precio_actual']), ('COMPRA', ['*NUMERO', 'fecha']), ('DETALLE_COMPRA', ['*NUMERO>FK', '*ID_PRODUCTO>FK', 'cantidad', 'precio_comprado'])),
        ['Se debe agregar el atributo «cantidad_comprada» en la tabla PRODUCTOS.', 'Se debe agregar el atributo «descripcion» en la tabla DETALLE_COMPRA, sin esto no podemos imprimir la descripción del producto comprado.',
         '*El atributo «precio_actual» en la tabla PRODUCTOS contiene el precio actual del producto mientras que el precio_comprado representa el precio que tuvo el producto en el momento en el cual se lo compró.', 'Ninguna es correcta.'],
        'No son redundantes: el precio actual cambia y el de la compra queda fijo. La descripción se obtiene por la FK (copiarla rompería la 3FN) y la cantidad es de cada compra.', FN24),
    una('Dado el siguiente modelo, seleccioná la afirmación que sea correcta:'
        + mod(('CLIENTES', ['*Tipo_doc', '*Nro_Doc', 'Apellido', 'Nombre', 'Telefono', 'Fecha_Alta']), ('MATERIALES', ['*Cod_Material', 'Nombre', 'Cod_Tipo_Material>FK']),
              ('COMPOSICION', ['*Cod_Material_Compuesto>FK', '*Cod_Material_Componente>FK', 'Cantidad']), ('TIPO_MATERIAL', ['*Cod_Tipo_Material', 'Descripcion'])),
        ['Los materiales que no tienen materiales que lo compongan también se registran en la tabla COMPOSICION.', 'La tabla COMPOSICION refleja una relación muchos a muchos entre tipos de material y materiales.',
         'Si un material no tiene tipo no puede componer a otro material.', '*La tabla COMPOSICION permite reflejar una estructura de materiales indicando qué materiales y en qué cantidad son necesarios para formar otro material.',
         'Ninguna de las otras opciones es correcta'],
        'COMPOSICION es una estructura de componentes: las dos FK van a MATERIALES (compuesto y componente) con la cantidad. Los materiales simples no aparecen como compuestos.', FN24),
    una('Una tienda de mascotas vende alimentos para animales; de cada uno registra código, marca, peso, tipo de mascota (gatos, perros, canarios…) y sabor (carne, pollo, pescado, mix…). Además vende alimentos mezclados (por ejemplo 50% sabor pollo, 40% carne y 10% mix), que también son alimentos a la venta, de los que se conoce qué alimentos los componen y en qué proporción. ¿Cuál modelo es correcto?'
        + mod(('ALIMENTOS', ['*Codigo', 'marca', 'peso', 'tipo_mascota>FK', 'sabor']), ('TIPO_MASCOTA', ['*tipo_mascota', 'Descripcion']),
              ('ALIMENTOS_MEZCLA', ['*Codigo_Alim_Mezcla>FK', '*Codigo_Alim_Componente>FK', 'Porcentaje_Composicion']), titulo='Modelo A')
        + mod(('ALIMENTOS', ['*Codigo', 'marca', 'peso', 'tipo_mascota>FK', 'sabor', 'Codigo_Alim_Componente>FK', 'Porcentaje_Alim_Componente']), ('TIPO_MASCOTA', ['*tipo_mascota', 'Descripcion']), titulo='Modelo B')
        + mod(('ALIMENTOS', ['*Codigo', 'marca', 'peso', 'tipo_mascota>FK', 'sabor', 'Codigo_Alim_Componente_1>FK', 'Codigo_Alim_Componente_2>FK', 'Porcentaje_Alim_Componente']), ('TIPO_MASCOTA', ['*tipo_mascota', 'Descripcion']), titulo='Modelo C'),
        ['*El Modelo A es el correcto.', 'El Modelo B es el correcto.', 'El Modelo C es el correcto.', 'Ningún modelo es correcto', 'Todos los modelos son correctos'],
        'Una mezcla tiene varios componentes, cada uno con su porcentaje: hace falta una estructura de componentes aparte (A). B admite un solo componente y C, dos, con un único porcentaje.', FN2),
    una('Una organización tiene departamentos con número único, nombre y un empleado que lo dirige en un momento. Se quiere registrar qué empleados dirigieron cada departamento y en qué período, pudiendo un empleado dirigir varias veces un departamento en distintas fechas (pero siempre uno a la vez). ¿Cuál modelo es correcto?'
        + mod(('EMPLEADOS', ['*legajo', 'nombre']), ('DEPARTAMENTOS', ['*numero_dto', 'nombre']), ('JEFES', ['*numero_dto>FK', '*legajo_empleado>FK', 'fecha_desde', 'fecha_hasta']), titulo='Modelo A')
        + mod(('EMPLEADOS', ['*legajo', 'nombre']), ('DEPARTAMENTOS', ['*numero_dto', 'nombre']), ('JEFES', ['*numero_dto>FK', '*fecha_desde', 'legajo_empleado>FK', 'fecha_hasta']), titulo='Modelo B')
        + mod(('EMPLEADOS', ['*legajo', 'nombre']), ('DEPARTAMENTOS', ['*numero_dto', 'nombre']), ('JEFES', ['*numero_dto>FK', '*legajo_empleado>FK', '*fecha_desde', 'fecha_hasta']), titulo='Modelo C')
        + mod(('EMPLEADOS', ['*legajo', 'nombre']), ('DEPARTAMENTOS', ['*numero_dto', 'nombre', 'legajo_empleado>FK', 'fecha_desde']), titulo='Modelo D'),
        ['Modelo A', '*Modelo B', 'Modelo C', 'Modelo D', 'Ninguno de los modelos es correcto.'],
        'B: PK (numero_dto, fecha_desde). En cada fecha de inicio el departamento tiene un solo director, y el mismo empleado puede volver en otra fecha. A no deja repetir al empleado; C deja dos directores con la misma fecha; D no guarda la historia.', FN2),
    una('En un sistema de ventas el cliente hace un pedido por cada producto, ya que cada producto es especial. Cada pedido debe tener un precio, cantidad del producto pedido y fecha. ¿Cuál modelo es correcto?'
        + mod(('PRODUCTOS', ['*id', 'descripcion', 'precio']), ('PEDIDO', ['*nro_pedido', 'fecha']), ('DETALLE_PEDIDO', ['*id_producto>FK', '*nro_pedido>FK', 'cantidad', 'precio']), titulo='Modelo A')
        + mod(('PRODUCTOS', ['*id', 'descripcion', 'precio', 'cantidad', 'nro_pedido>FK']), ('PEDIDO', ['*nro_pedido', 'fecha']), titulo='Modelo B')
        + mod(('PRODUCTOS', ['*id', 'descripcion', 'precio']), ('PEDIDO', ['*nro_pedido', 'id_producto>FK', 'cantidad']), titulo='Modelo C')
        + mod(('PRODUCTOS', ['*id', 'descripcion', 'precio']), ('PEDIDO', ['*nro_pedido', 'id_producto>FK', 'precio', 'fecha', 'cantidad']), titulo='Modelo D'),
        ['Modelo A', 'Modelo B', 'Modelo C', '*Modelo D', 'Ninguno de los modelos es correcto.'],
        'Un producto por pedido: el producto, su precio, la cantidad y la fecha van en la fila del pedido (D). A sirve para varios productos por pedido; B pone el pedido en el producto; C no guarda ni precio ni fecha.', FN2),
    una('Un pedido puede pasar por varios estados, corresponde a un solo cliente y el cliente puede tener varios pedidos. Seleccioná la respuesta correcta.'
        + mod(('PEDIDO', ['*nro_pedido', 'cod_cliente>FK', 'cod_estado>FK']), ('ESTADOS_x_PEDIDO', ['*cod_estado>FK', '*nro_pedido>FK', 'fecha_cambio_estado']), ('ESTADOS', ['*cod_estado', 'nombre']),
              ('CLIENTES', ['*cod_cliente', 'apellido', 'nombre']), titulo='Modelo A')
        + mod(('PEDIDO', ['*nro_pedido', 'cod_cliente>FK', 'cod_estado>FK']), ('ESTADOS_x_PEDIDO', ['*fecha_cambio_estado', 'nro_pedido>FK']), ('ESTADOS', ['*cod_estado', 'nombre']),
              ('CLIENTES', ['*cod_cliente', 'apellido', 'nombre']), titulo='Modelo B'),
        ['Ningún modelo resuelve el requerimiento.', 'Ambos modelos resuelven el requerimiento.', 'El modelo B resuelve el requerimiento mejor que el modelo A', '*Ninguna de las otras opciones es correcta'],
        'A resuelve: ESTADOS_x_PEDIDO guarda cada estado de cada pedido con su fecha, y el pedido tiene un cliente. B no: la PK es solo la fecha (dos pedidos no podrían cambiar de estado al mismo tiempo) y no dice a qué estado pasó. Como lo correcto es «solo A», ninguna de las otras opciones es correcta.', FN2),
    una('Seleccioná la respuesta correcta según los modelos A y B.'
        + mod(('PEDIDO', ['*id_pedido', 'fecha_pedido', 'cuit_proveedor>FK', 'id_obra>FK']), ('DETALLE PEDIDOS', ['*id_pedido>FK', '*cod_material>FK']), titulo='Modelo A')
        + mod(('PEDIDO', ['*id_pedido', 'fecha_pedido', 'cuit_proveedor>FK']), ('DETALLE PEDIDOS', ['*id_pedido>FK', '*cod_material>FK', '*id_obra>FK']), titulo='Modelo B'),
        ['El modelo A permite registrar un pedido de materiales para distintas obras.', '*El modelo B permite registrar en un pedido materiales para más de una obra.'],
        'En A la obra está en el pedido: todo el pedido es para una obra. En B está en cada renglón del detalle: un mismo pedido puede llevar materiales para distintas obras.', FN1),
    vf('Según las estructuras del modelo A y del modelo B: «El modelo A permite inscribir un alumno en un examen sin validar si cuenta con un registro en la tabla ALUMNOS_X_MATERIA».'
       + mod(('ALUMNOS_X_MATERIA', ['*legajo_alumno>FK', '*cod_materia>FK']), ('INSCRIPCION_EXAMEN', ['*cod_examen>FK', '*legajo_alumno>FK a ALUMNOS', '*cod_materia>FK a MATERIAS']), titulo='Modelo A')
       + mod(('ALUMNOS_X_MATERIA', ['*legajo_alumno>FK', '*cod_materia>FK']), ('INSCRIPCION_EXAMEN', ['*cod_examen>FK', '*legajo_alumno>FK (compuesta) a', '*cod_materia>ALUMNOS_X_MATERIA']), titulo='Modelo B'), True,
       'En A cada FK va por separado (alumno por un lado, materia por otro): se puede inscribir a alguien en una materia que no cursa. En B el par (legajo_alumno, cod_materia) es una FK compuesta a ALUMNOS_X_MATERIA y eso lo impide.', FN1),
    una('La organización del Mundial de Fútbol posee este modelo normalizado en 3FN. Indicá cuál de las siguientes afirmaciones es correcta:'
        + mod(('MUNDIAL', ['*Año', 'Ciudad_Sede']), ('PAISES_PARTICIPANTES', ['*Año>FK', '*Cod_Pais>FK']), ('JUGADORES', ['*Nro_Pasaporte', 'Nombre', 'Apellido', 'Fecha_Nacimiento', 'Cod_Posicion>FK', 'Cod_Pais>FK']),
              ('POSICION', ['*Cod_Posicion', 'Descrip']), ('JUGADORES_PARTICIPANTES', ['*Año>FK', '*Nro_Pasaporte>FK']), ('PAIS', ['*Cod_Pais', 'Nombre'])),
        ['Se podría evitar inconsistencia añadiendo el atributo «año» en la relación «jugadores» para conformar clave foránea a países participantes (año+cod_pais)', 'Cada año, un mundial sólo podrá tener una ciudad sede.',
         'Sólo se conocerá la posición que ocupa un jugador en el último mundial registrado.', 'La posición debería ser un atributo de la tabla JUGADORES_PARTICIPANTES, para que se pueda conocer la posición que ocupó cada jugador en cada mundial.',
         '*Todas las respuestas son correctas.'],
        'Hoy un jugador puede figurar en un mundial donde su país no participó (posible inconsistencia que se evita con una FK a PAISES_PARTICIPANTES). La sede está en MUNDIAL (una por año). La posición está en JUGADORES, así que se pisa: debería ir en JUGADORES_PARTICIPANTES. Todas son ciertas.', FN2),
    una('Dado el siguiente modelo, seleccioná el enunciado más adecuado:'
        + mod(('PACIENTES', ['*Legajo', 'Apellido', 'Nombre', 'Fecha_Nac', 'Calle', 'Numero']), ('REMEDIOS', ['*Id_Laboratorio>FK', '*Id_Remedio', 'Nombre', 'Tipo_Remedio>FK', 'Precio_Lista', 'Fecha_Alta']),
              ('COMPRAS', ['*Id_Farmacia>FK', '*Nro_Factura', 'Paciente>FK', 'Fecha_Factura']), ('DETALLE_COMPRAS', ['*Id_Farmacia>FK', '*Nro_Factura>FK', '*Id_Laboratorio>FK', '*Id_Remedio>FK', 'Cantidad', 'Precio']),
              ('LABORATORIOS', ['*Id_Lab', 'Razon_Social']), ('FARMACIAS', ['*Id_Farmacia', 'Nombre', 'Calle', 'Numero'])),
        ['*Un remedio sólo es provisto por un laboratorio. Cada remedio es de un solo tipo. El número de factura de compra es un correlativo por farmacia. Se debe saber qué paciente compró cada remedio. Cada laboratorio asigna precio de lista a cada uno de sus remedios.',
         'Un remedio puede ser provisto por más de un laboratorio. Cada remedio es de un solo tipo. El número de factura de compra es un correlativo por farmacia. Se debe saber qué paciente compró cada remedio. Cada laboratorio almacena solo el precio de venta de sus remedios.',
         'Un remedio puede ser provisto por más de un laboratorio. Cada remedio puede ser de varios tipos. El número de factura de compra no es un correlativo por farmacia. Se debe saber qué paciente compró cada remedio. Cada laboratorio almacena solo el precio de venta de sus remedios.',
         'Ninguna es correcta.'],
        'El remedio se identifica dentro de su laboratorio (PK Id_Laboratorio + Id_Remedio): cada remedio es de un laboratorio, con un tipo y su Precio_Lista. La factura se numera por farmacia (PK Id_Farmacia + Nro_Factura) y tiene el paciente.', FN2),
]

# ═══════════════════════════════ 3º PARCIAL ═══════════════════════════════
SIMPLES = [
    una('Completá la sentencia en la posición (completar), para que devuelva la cantidad de días desde que una moto fue lanzada al mercado, pero solo de las motos que hace más de 15 días que fueron lanzadas (la función que devuelve el día de la fecha es getdate()).'
        + sq('SELECT Modelo, Marca, Getdate()-Fecha_Lanzamiento as Antigüedad\nFROM Motos\nWHERE (completar);'),
        ['(Fecha_actual() – Fecha_Lanzamiento) > 5', '(Getdate()-Fecha_Lanzamiento) < 15', '*(Getdate()-Fecha_Lanzamiento) > 15', '(Diff(getdate(), Fecha_Lanzamiento) > 15'],
        'La condición repite la expresión del SELECT: el alias Antigüedad no se puede usar en el WHERE. Fecha_actual() y Diff() no existen en SQL Server.', FL),
    una("Listar los empleados que no tienen jefes asignados aún y cuyos apellidos son 'ALVAREZ' o 'BORGES'.",
        [sq("SELECT * FROM Empleados E\nWHERE E.Apellido IN ('ALVAREZ', 'BORGES')\n  AND E.Legajo_jefe IS NULL").replace('<pre>', '*<pre>'),
         sq("SELECT * FROM Empleados E\nWHERE E.Apellido = 'ALVAREZ' AND E.Apellido = 'BORGES'\n  AND E.Legajo_jefe IS NULL"),
         sq("SELECT * FROM Empleados E\nWHERE E.Apellido IN ('ALVAREZ', 'BORGES')\n  AND E.Legajo_jefe = NULL"),
         sq("SELECT * FROM Empleados E\nWHERE E.Apellido IN ('ALVAREZ', 'BORGES')\n  AND E.Legajo_jefe = 0"), 'Ninguna es correcta'],
        'Los nulos se preguntan con IS NULL (con «= NULL» no da verdadero nunca). Un apellido no puede ser ALVAREZ y BORGES a la vez: es IN (o OR).', FL),
    una("Listar todos los datos de los clientes cuyo apellido comienza con 'SCH' o contiene 'FEL'; no se conoce la ciudad y el valor de calle es 'San Juan', 'Belgrano' o 'Colón'.",
        [sq("SELECT *\nFROM CLIENTES\nWHERE Apellido LIKE '%FEL%'\n   OR Apellido LIKE 'SCH%'\n  AND Ciudad IS NULL\n  AND (Calle='San Juan' OR Calle='Belgrano' OR Calle='Colón')"),
         sq("SELECT *\nFROM CLIENTES\nWHERE Apellido LIKE '%FEL%'\n   OR Apellido LIKE 'SCH%'\n  AND Ciudad = NULL\n  AND (Calle='San Juan' OR Calle='Belgrano' OR Calle='Colón')"),
         sq("SELECT *\nFROM CLIENTES\nWHERE Calle IN ('San Juan','Belgrano','Colón')\n  AND (Apellido LIKE '%FEL%' OR Apellido LIKE 'SCH%')\n  AND Ciudad IS NULL").replace('<pre>', '*<pre>'),
         sq("SELECT *\nFROM CLIENTES\nWHERE Apellido LIKE '%FEL%'\n  AND Apellido LIKE 'SCH%'\n  AND Ciudad IS NOT NULL\n  AND Calle IN ('San Juan','Belgrano','Colón')"), 'Ninguna es correcta.'],
        'AND se evalúa antes que OR: sin paréntesis, «FEL OR (SCH AND ciudad AND calle)» trae todos los FEL sin filtrar. Hay que encerrar el OR de los apellidos entre paréntesis.', FL),
    una('¿Cuál de las siguientes frases completa correctamente la afirmación «Los Alias de tabla sirven para…»?',
        ['definir el título de la columna', 'definir la abreviatura del nombre de las tablas y son usados solamente en el from', '*identificar a qué tablas pertenecen las columnas', 'guardar las consultas en un archivo'],
        'El alias de tabla (FROM Clientes C) se usa en toda la consulta para calificar columnas (C.nombre), sobre todo cuando dos tablas tienen columnas con el mismo nombre. El título de la columna es el alias de columna.', FL),
    una("¿Qué resultado devuelve la siguiente consulta?" + sq("SELECT *\nFROM Clientes\nWHERE Apellido LIKE 'A%'\n  AND Apellido LIKE 'B%'\n  AND Calle LIKE 'Av.%'"),
        ["Todos los datos de clientes cuyo apellido comience con la letra 'A' o con la letra 'B', y además viven en calles que comiencen con 'Av.'.",
         "Todos los datos de clientes cuyo apellido comience con la letra 'A' y además viven en calles que comiencen con 'Av.'", '*No devuelve ninguna fila.', 'Devuelve todas las filas de la tabla Clientes.', 'Ninguna es correcta.'],
        "Un apellido no puede empezar con A y con B a la vez: la condición nunca es verdadera.", FL),
    una('¿Qué consulta resuelve el enunciado «Mostrar todos los datos de los empleados que cumplen años en el mes actual y que tienen jefe. Ordenar el resultado por el apellido del empleado alfabéticamente»?',
        [sq('SELECT *\nFROM EMPLEADOS E\nWHERE MONTH(FEC_NAC) = YEAR(GETDATE())\n  AND LEGAJO_JEFE IS NOT NULL\nORDER BY E.Apellido'),
         sq('SELECT *\nFROM EMPLEADOS E\nWHERE MONTH(FEC_NAC) = MONTH(GETDATE())\n  AND LEGAJO_JEFE IS NOT NULL'),
         sq('SELECT *\nFROM EMPLEADOS E\nWHERE MONTH(FEC_NAC) = MONTH(GETDATE())\n  AND LEGAJO_JEFE IS NOT NULL\nORDER BY E.Apellido').replace('<pre>', '*<pre>'),
         sq('SELECT *\nFROM EMPLEADOS E\nWHERE MONTH(FEC_NAC) = MONTH(GETDATE())\n  AND LEGAJO_JEFE IS NULL\nORDER BY E.Apellido')],
        'Mes contra mes (MONTH con MONTH), «tienen jefe» es IS NOT NULL y hace falta el ORDER BY.', FL),
    una('Mostrar número de ticket, tipo y número de documento del cliente que posee tickets realizados en el día de ayer por un monto menor o igual a 10.000 y no se conoce el vendedor que realizó la venta.',
        [sq('SELECT Nro_Ticket, Tipo_Doc_Cli, Nro_Doc_Cli\nFROM Ventas\nWHERE Fecha = getdate() - 1\n  AND Monto = 10000\n  AND Legajo_Vend IS NOT NULL'),
         sq('SELECT Nro_Ticket, Tipo_Doc_Cli, Nro_Doc_Cli\nFROM Ventas\nWHERE Fecha = getdate()\n  AND Monto = 10000\n  AND Legajo_Vend = NULL'),
         sq('SELECT Nro_Ticket, Tipo_Doc_Cli, Nro_Doc_Cli\nFROM Ventas\nWHERE Fecha = getdate() - 1\n  AND Monto <= 10000\n  AND Legajo_Vend IS NULL').replace('<pre>', '*<pre>'),
         sq('SELECT Nro_Ticket, Tipo_Doc_Cli, Nro_Doc_Cli\nFROM Ventas\nWHERE Fecha = getdate() - 1\n  AND Monto <= 10000\n  AND Legajo_Vend IS = NULL'), 'Ninguna es correcta'],
        'Ayer es getdate() − 1, «menor o igual» es <= y «no se conoce» es IS NULL («IS = NULL» es un error de sintaxis).', FL),
    una('Listar los Productos cuyo precio de lista supera los $1000, cuyo stock actual es menor al stock mínimo y que no requieren de recetas archivadas.',
        ["SELECT * FROM PRODUCTOS WHERE precio_lista >= 1000 AND stock_minimo < stock_actual AND receta_archivada ='S'",
         "SELECT * FROM PRODUCTOS WHERE precio_lista > 1000 AND stock_actual > stock_minimo AND receta_archivada ='N'",
         "SELECT * FROM PRODUCTOS WHERE precio_lista >= 1000 AND stock_actual > stock_minimo AND receta_archivada ='N'",
         "*SELECT * FROM PRODUCTOS WHERE precio_lista > 1000 AND stock_actual < stock_minimo AND receta_archivada ='N'", 'Ninguna es correcta.'],
        '«Supera» es > (no >=), «stock actual menor al mínimo» es stock_actual < stock_minimo y «no requiere receta» es \'N\'.', FL),
    una('Teniendo la siguiente sentencia SQL, seleccioná la opción que indica lo que devuelve la consulta:'
        + sq('SELECT * FROM MOTOS\nWHERE YEAR(fecha_lanzamiento)=2019\n  AND precio BETWEEN 15000 AND 30000\n  AND cod_segmento NOT IN (10,23,52)'),
        ['*Todos los datos de motos lanzadas en 2019 con precio desde 15.000 a 30.000 inclusive que no sean del segmento 10, 23 o 52', 'Todos los datos de motos lanzadas en 2019 con precio mayor a 15.000 y menor a 30.000',
         'Todos los datos de motos lanzadas en 2019 con precio entre 15.000 a 30.000 del segmento 10, 23 o 52', 'Todos los datos de motos lanzadas en 2019 con precio mayor a 15.000 y menor a 30.000 del segmento 10, 23 o 52'],
        'BETWEEN incluye los dos extremos y NOT IN excluye esos segmentos.', FL),
    una("Mostrar marca y modelo de las motos que no tienen definido aún el segmento al que pertenecen, cuya marca sea 'Kawasaki' y hayan sido lanzadas al mercado el año pasado.",
        [sq("SELECT Marca, Modelo\nFROM Motos\nWHERE Cod_Segmento IS NULL\n  AND Marca NOT LIKE 'Kawasaki %'\n  AND YEAR(Fecha_lanzamiento) = YEAR(GetDate()) - 1"),
         sq("SELECT Marca, Modelo\nFROM Motos\nWHERE Cod_segmento = NULL\n  AND marca = 'Kawasaki'\n  AND YEAR(Fecha_Lanzamiento) = YEAR(GetDate()) - 1"),
         sq("SELECT Marca, Modelo\nFROM Motos\nWHERE Cod_Segmento IS NOT NULL\n  AND Marca = 'Kawasaki'\n  AND YEAR(Fecha_lanzamiento) = YEAR(GetDate()) - 1"),
         sq("SELECT Marca, Modelo\nFROM Motos\nWHERE Cod_segmento IS NULL\n  AND Marca = 'Kawasaki'\n  AND YEAR(Fecha_lanzamiento) = YEAR(GetDate()) - 1").replace('<pre>', '*<pre>'), 'Ninguna es correcta'],
        'IS NULL para el segmento, igualdad para la marca y el año pasado es YEAR(GetDate()) − 1.', FL),
    varias('En una consulta con una sola tabla se puede incluir:', ['Composición externa.', 'Referencia externa.', '*Test de Rango', '*Funciones sumarias.', '*Agrupamiento.'],
           'Con una tabla se puede filtrar (BETWEEN es el test de rango), usar funciones de columna y agrupar. La composición externa necesita dos tablas y la referencia externa, una subconsulta que mire a la consulta de afuera.', SUM),
]

AGRUP = [
    una('Listar nombre y apellido, tipo y número de documento junto al total comprado del cliente que ha comprado por más de $300.000.',
        [sq('SELECT c.Nombre, c.Apellido, c.Tipo_doc, c.Nro_doc, SUM(v.Monto)\nFROM Clientes c JOIN Ventas v ON (c.Tipo_doc = v.Tipo_doc_cli AND c.Nro_doc = v.Nro_doc_cli)\nWHERE SUM(v.Monto) > 300000\nGROUP BY c.Nombre, c.Apellido, c.Tipo_doc, c.Nro_doc'),
         sq('SELECT c.*, SUM(v.Monto)\nFROM Clientes c JOIN Ventas v ON (c.Tipo_doc = v.Tipo_doc_cli AND c.Nro_doc = v.Nro_doc_cli)\nGROUP BY c.*\nHAVING SUM(v.Monto) > 300000'),
         sq('SELECT c.Nombre, c.Apellido, c.Tipo_doc, c.Nro_doc, SUM(v.Monto)\nFROM Clientes c JOIN Ventas v ON (c.Tipo_doc = v.Tipo_doc_cli AND c.Nro_doc = v.Nro_doc_cli)\nGROUP BY c.Nombre, c.Apellido, c.Tipo_doc, c.Nro_doc\nHAVING SUM(v.Monto) > 300000').replace('<pre>', '*<pre>'),
         'Ninguna es correcta.'],
        'Las funciones de columna no van en el WHERE (se filtra el grupo con HAVING) y GROUP BY c.* no existe: hay que nombrar las columnas.', FS2),
    una('Mostrar el nombre y apellido de los vendedores y el monto total vendido por cada uno en lo que va del año siempre y cuando ese monto supere los $100.000.',
        [sq('SELECT E.Nombre, E.Apellido, SUM(V.Monto)\nFROM VENTAS V, EMPLEADOS E\nWHERE V.Legajo_vend = E.Legajo\n  AND YEAR(V.Fecha) = YEAR(GetDate())\nGROUP BY E.Nombre, E.Apellido, V.*\nHAVING SUM(V.Monto) > 100000'),
         sq('SELECT E.Nombre, E.Apellido, SUM(V.Monto)\nFROM VENTAS V, EMPLEADOS E\nWHERE V.Legajo_vend = E.Legajo\n  AND YEAR(V.Fecha) = YEAR(GetDate())\nGROUP BY E.Legajo, E.Nombre, E.Apellido\nHAVING SUM(V.Monto) > 100000').replace('<pre>', '*<pre>'),
         sq('SELECT E.Nombre, E.Apellido, SUM(V.Monto)\nFROM VENTAS V, EMPLEADOS E\nWHERE V.Legajo_Vend = E.Legajo\n  AND YEAR(V.Fecha) = YEAR(GetDate())\nGROUP BY E.Legajo, E.Nombre\nHAVING SUM(V.Monto) > 100000'),
         sq('SELECT E.Nombre, E.Apellido, SUM(V.Monto)\nFROM VENTAS V, EMPLEADOS E\nWHERE V.Legajo_Vend = E.Legajo\n  AND YEAR(V.Fecha) = YEAR(GetDate())\nGROUP BY E.Legajo, E.Nombre, E.Apellido\nHAVING COUNT(V.Monto) > 100000'), 'Ninguna es correcta.'],
        'Se agrupa por el legajo (dos vendedores pueden llamarse igual) y por todas las columnas no agregadas del SELECT (falta Apellido en una). La condición es sobre la suma, no sobre la cantidad.', FS2),
    una('Mostrar todos los datos de los médicos que tienen más de 3 especialidades.',
        [sq('SELECT M.*\nFROM Medicos M\nWHERE EXISTS (SELECT ME.Matricula\n              FROM MedicoXEspecialidad ME\n              WHERE M.Matricula = ME.Matricula\n              GROUP BY ME.Matricula\n              HAVING Count(*) > 1)'),
         sq('SELECT M.*\nFROM Medicos M\nWHERE M.Matricula IN (SELECT ME.Matricula\n                      FROM MedicoXEspecialidad ME\n                      GROUP BY ME.Matricula\n                      HAVING Count(*) > 3)').replace('<pre>', '*<pre>'),
         sq('SELECT M.*\nFROM Medicos M\nWHERE M.Matricula IN (SELECT ME.Id_espec\n                      FROM MedicoXEspecialidad ME\n                      GROUP BY ME.Matricula\n                      HAVING Count(*) > 3)'),
         sq('SELECT M.*\nFROM Medicos M\nWHERE EXISTS (SELECT ME.Matricula\n              FROM MedicoXEspecialidad ME\n              WHERE M.Matricula = ME.Id_espec\n              GROUP BY ME.Matricula\n              HAVING Count(*) > 3)'), 'Ninguna es correcta.'],
        'La subconsulta devuelve las matrículas con más de 3 filas en MedicoXEspecialidad. Las otras cuentan más de 1, comparan la matrícula con el código de especialidad o correlacionan mal.', FS2),
    una('Se desea saber el id y la razón social del laboratorio con su cantidad de ventas total, del laboratorio que más ventas realizó en el corriente año.',
        [sq('SELECT L.id_laboratorio, L.razon_social, count(*) cantVentas\nFROM LABORATORIOS L JOIN PRODUCTOS P ON (L.id_laboratorio = P.id_laboratorio)\n     JOIN VENTAS V ON (P.id = V.id_producto)\nWHERE YEAR(V.Fecha_factura) = YEAR(getDate())\nHAVING COUNT(*) >= ALL (SELECT COUNT(*)\n                        FROM PRODUCTOS P JOIN VENTAS V ON (P.id = V.id_producto)\n                        WHERE YEAR(Fecha_factura) = YEAR(getDate()))'),
         sq('SELECT L.id_laboratorio, L.razon_social, count(*) cantVentas\nFROM LABORATORIOS L JOIN PRODUCTOS P ON (L.id_laboratorio = P.id_laboratorio)\n     JOIN VENTAS V ON (P.id = V.id_producto)\nWHERE YEAR(V.Fecha_factura) = YEAR(getDate())\nGROUP BY L.id_laboratorio, L.razon_social\nHAVING COUNT(*) >= ALL (SELECT COUNT(*)\n                        FROM PRODUCTOS P JOIN VENTAS V ON (P.id = V.id_producto)\n                        WHERE YEAR(Fecha_factura) = YEAR(getDate()))'),
         sq('SELECT L.id_laboratorio, L.razon_social, count(*) cantVentas\nFROM LABORATORIOS L JOIN PRODUCTOS P ON (L.id_laboratorio = P.id_laboratorio)\n     JOIN VENTAS V ON (P.id = V.id_producto)\nWHERE YEAR(V.Fecha_factura) = YEAR(getDate())\nHAVING COUNT(*) >= ALL (SELECT COUNT(*)\n                        FROM PRODUCTOS P JOIN VENTAS V ON (P.id = V.id_producto)\n                        WHERE YEAR(Fecha_factura) = YEAR(getDate())\n                        GROUP BY Id_laboratorio)'),
         sq('SELECT L.id_laboratorio, L.razon_social, count(*) cantVentas\nFROM LABORATORIOS L JOIN PRODUCTOS P ON (L.id_laboratorio = P.id_laboratorio)\n     JOIN VENTAS V ON (P.id = V.id_producto)\nWHERE YEAR(V.Fecha_factura) = YEAR(getDate())\nGROUP BY L.id_laboratorio, L.razon_social\nHAVING COUNT(*) >= ALL (SELECT COUNT(*)\n                        FROM PRODUCTOS P JOIN VENTAS V ON (P.id = V.id_producto)\n                        WHERE YEAR(Fecha_factura) = YEAR(getDate())\n                        GROUP BY P.Id_laboratorio)').replace('<pre>', '*<pre>'),
         'Ninguna es correcta.'],
        'Las dos consultas tienen que agrupar por laboratorio: la de afuera para contar las ventas de cada uno (sin GROUP BY, el SELECT con columnas no agregadas da error) y la de adentro para que >= ALL compare contra la cantidad de cada laboratorio, no contra el total.', FS2),
    una('¿Cuál es el resultado que retorna la siguiente consulta?'
        + sq('SELECT M.Marca, M.Modelo, COUNT(*)\nFROM MOTOS M JOIN VENTAS V ON (M.Modelo = V.Modelo AND M.Marca = V.Marca)\nWHERE YEAR(V.Fecha) = YEAR(getDate())\nGROUP BY M.Marca, M.Modelo\nHAVING COUNT(*) <= ALL (SELECT COUNT(*)\n                       FROM MOTOS M1 JOIN VENTAS V1 ON (M1.Modelo = V1.Modelo AND M1.Marca = V1.Marca)\n                       WHERE YEAR(V1.Fecha) = YEAR(getDate())\n                       GROUP BY M1.Marca, M1.Modelo)'),
        ['Marca y modelo de la moto más vendida por segmento en 2020.', 'Da error.', 'Marca y modelo de la moto más vendida por segmento en el corriente año.', '*Marca y modelo de la moto menos vendida en el corriente año.', 'Ninguna es correcta.'],
        '<= ALL se queda con el grupo cuya cantidad es menor o igual que la de todos: la moto menos vendida este año (entre las que tuvieron ventas). No hay segmentos en la consulta.', FS2),
]

TAB12 = aco.tabla([['0001', '00770956', 'M01', '5', '500.00', 'Null', '20/01/2004'], ['0001', '00770957', 'C02', '4', '100.00', 'Null', '20/01/2004'],
                   ['0002', '00003409', 'F11', '7', '200.00', 'Null', '30/01/2004'], ['0001', '00000123', 'M03', '5', '150.00', 'Null', '21/01/2004'],
                   ['0002', '00000782', 'G03', 'Null', '300.00', 'Null', '31/01/2004'], ['0001', '00770958', 'M01', '4', '120.00', 'Null', '21/01/2004'],
                   ['0002', '00000783', 'H08', '7', 'Null', 'Null', 'Null'], ['0001', '00770959', 'D09', '4', '300.00', 'Null', '21/01/2004']],
                  ['NroSuc', 'NroFac', 'CodCliente', 'NroVend', 'MontoTot', 'Observacion', 'FechaFac'])
TAB13 = aco.tabla([['156023', 'Impresora', '10', 'Null', '5', 'Null'], ['156038', 'Toner', '15', '13', '3', 'Null'], ['145562', 'Memoria', 'Null', 'Null', '10', 'Null'],
                   ['178562', 'Pen Drive', '20', '18', '5', 'Null'], ['156001', 'Disco Fijo', '9', 'Null', '1', 'Null'], ['145654', 'Teclado', '30', '30', '10', 'Null']],
                  ['Id_Articulo', 'Descripcion', 'StoMax', 'StoAct', 'StoMin', 'Precio'])
TAB08 = aco.tabla([['156023', 'Escritorio', 'Null', 'Null', '5', 'Null'], ['156038', 'Mesa', '15', 'Null', '3', 'Null'], ['145562', 'Silla AA', '40', 'Null', '10', 'Null'],
                   ['178562', 'Banco largo', '20', 'Null', '5', 'Null'], ['156001', 'Sillón', 'Null', 'Null', '1', 'Null'], ['145654', 'Banco Corto', '30', 'Null', '10', 'Null']],
                  ['NumArt', 'Descripcion', 'StoMax', 'StoAct', 'StoMin', 'Precio'])


def fx(func, tab, resp, ex, f):
    return escribir(f'Dada la tabla, ¿qué devuelve <b>{func}</b>?' + tab, resp, ex, f, ph='Resultado (Null si da nulo)')


FUNC = [
    fx('COUNT(NroVend)', TAB12, ['7'], 'COUNT(columna) no cuenta los nulos: 8 filas, una con NroVend nulo → 7.', T12),
    fx('COUNT(Observacion)', TAB12, ['0'], 'Todas las observaciones son nulas: COUNT da 0 (COUNT nunca devuelve nulo).', T12),
    fx('COUNT(DISTINCT NroSuc)', TAB12, ['2'], 'Valores distintos: 0001 y 0002.', T12),
    fx('AVG(MontoTot)', TAB12, ['238,57', '238.57', '238,5714', '238.5714', '238,571', '238.571'], 'AVG ignora el nulo: (500 + 100 + 200 + 150 + 300 + 120 + 300) / 7 = 1670 / 7 = 238,57.', T12),
    fx('COUNT(DISTINCT FechaFac)', TAB12, ['4'], 'Fechas distintas sin contar el nulo: 20/01, 21/01, 30/01 y 31/01.', T12),
    fx('MIN(FechaFac)', TAB12, ['20/01/2004', '2004-01-20', '20/1/2004'], 'La menor fecha (el nulo no participa).', T12),
    fx('MAX(CodCliente)', TAB12, ['M03'], 'En texto se compara carácter a carácter: M03 > M01 > H08 > … > C02.', T12),
    fx('COUNT(DISTINCT StoMin)', TAB13, ['4'], 'Valores distintos de StoMin: 5, 3, 10 y 1.', T13R),
    fx('SUM(StoMax - StoAct)', TAB13, ['4'], 'Si un operando es nulo, la resta da nulo y SUM la ignora: (15 − 13) + (20 − 18) + (30 − 30) = 4.', T13R),
    fx('AVG(Precio)', TAB13, ['Null', 'NULL', 'nulo'], 'Todos los precios son nulos: AVG (como SUM, MIN y MAX) devuelve nulo.', T13R),
    fx('COUNT(StoMax)', TAB13, ['5'], 'Seis filas, una con StoMax nulo → 5.', T13R),
    fx('COUNT(*)', TAB08, ['6'], 'COUNT(*) cuenta filas, tengan o no nulos.', T08),
    fx('SUM(StoMax - StoMin)', TAB08, ['77'], 'Sin las filas con StoMax nulo: (15 − 3) + (40 − 10) + (20 − 5) + (30 − 10) = 12 + 30 + 15 + 20 = 77.', T08),
    fx('AVG(StoMax)', TAB08, ['26,25', '26.25'], '(15 + 40 + 20 + 30) / 4 = 105 / 4 = 26,25: se divide por los valores no nulos, no por las 6 filas.', T08),
    fx('COUNT(Precio)', TAB08, ['0'], 'Todos nulos: 0.', T08),
]

DDL = [
    varias('Respecto a los triggers, seleccioná las afirmaciones que consideres correctas:',
           ['Ninguna de las opciones es correcta.', 'El programador puede controlar la actualización desde la aplicación.', 'Permite aumentar la complejidad de los programas de aplicaciones.',
            '*Su definición se almacena en el diccionario de datos.', '*Se puede programar que se ejecute automáticamente con cualquier sentencia DML.'],
           'El trigger se guarda en la base (en el catálogo) y lo dispara el DBMS ante un INSERT, UPDATE o DELETE: la regla queda en la base y los programas se simplifican, no se complican.', SUM),
    una('Una vez creado un trigger AFTER UPDATE sobre Empleados que, si cambió el salario, inserta en Auditoria_salarios una fila por cada fila de Deleted unida con Inserted, se ejecuta <code>UPDATE Empleados SET salario = salario * 1.2 WHERE id IN (500, 601)</code>. Hay mil empleados (id del 1 al 1000) con salario asignado. ¿Cuántas filas afectó el update y cuántas se insertaron en Auditoria_salarios?',
        ['*2 y 2', '2 y 1', '1000 y 2', '2 y 0'],
        'IN (500, 601) toca 2 filas. En SQL Server el trigger se dispara una vez por sentencia, pero Deleted e Inserted traen las 2 filas modificadas: el INSERT … SELECT inserta 2.', 'Evaluación SQL DML-DDL · 3K4 2024'),
    vf('Según el SQL estándar, toda vista se puede actualizar (INSERT, UPDATE, DELETE) sin importar cómo esté definida.', False,
       'Una vista es actualizable si sale de una sola tabla, sin DISTINCT, sin funciones de columna ni GROUP BY/HAVING, y con las columnas que no admiten nulos de la tabla base.', PRAC),
    vf('COUNT(*) y COUNT(columna) devuelven siempre lo mismo.', False, 'COUNT(*) cuenta filas; COUNT(columna) cuenta los valores no nulos de esa columna.', PRAC),
    vf('En una consulta con GROUP BY, toda columna del SELECT que no esté dentro de una función de columna tiene que figurar en el GROUP BY.', True,
       'Cada fila del resultado es un grupo: una columna suelta tiene que valer lo mismo en todo el grupo, y eso solo se garantiza si se agrupa por ella.', PRAC),
    una('¿En qué orden procesa el DBMS las cláusulas de una consulta (regla de procesamiento)?',
        ['*FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY', 'SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY', 'FROM → GROUP BY → WHERE → HAVING → ORDER BY → SELECT', 'WHERE → FROM → SELECT → GROUP BY → HAVING → ORDER BY'],
        'Primero arma el producto de las tablas del FROM, filtra filas con WHERE, forma los grupos, filtra grupos con HAVING, calcula las columnas del SELECT y por último ordena. Por eso un alias del SELECT no se puede usar en el WHERE.', PRAC),
]

# ─── Preguntas que en el aula virtual van con una figura: los modelos y las tablas, pasados a tablas ───
def rel(titulo, cab, filas):
    return f'<p style="margin:8px 0 0"><b>{titulo}</b></p>' + aco.tabla(filas, cab)


def j(c):
    return f' ⋈<sub>{c}</sub> '


WZY = mod(('W (datos de estudiantes)', ['Leg', 'Apellido', 'Nombres', 'Calle', 'Nro', 'Sexo', 'Dni']), ('Z (resultados de exámenes)', ['Leg', 'Codmat', 'Turno', 'Nota']),
          ('Y (datos de materias)', ['Codmat', 'Descrip']))
WZ_Y = f'((W{j("leg=leg")}Z){j("codmat=codmat")}Y)'
WY_Z = f'((W{j("leg=leg")}Y){j("codmat=codmat")}Z)'
SIGMA = lambda c: f'σ<sub>{c}</sub>'  # noqa: E731
PI = lambda c: f'π<sub>{c}</sub>'  # noqa: E731
ALUM_PROF = (rel('Alumnos (A)', ['Legajo', 'Apellido', 'Nombre'], [['10', 'Sosa', 'Carlos'], ['20', 'Avilla', 'Marina'], ['30', 'Tozzoni', 'Lucía']])
             + rel('Profesores (B)', ['Legajo', 'Apellido', 'Nombre'], [['10', 'Migueletes', 'Oscar'], ['20', 'Mauri', 'Camila'], ['30', 'Silvestre', 'Lorenzo']])
             + f'<p style="margin:8px 0 0">{PI("Legajo, Apellido")} ( {SIGMA("Legajo = 10 OR Legajo = 20")} ( A ∪ B ) )</p>'
             + rel('Resultado A', ['Legajo', 'Apellido'], [['10', 'Sosa'], ['20', 'Avilla'], ['10', 'Migueletes'], ['20', 'Mauri']])
             + rel('Resultado B', ['Legajo', 'Apellido'], [['10', 'Sosa'], ['20', 'Avilla'], ['30', 'Silvestre'], ['10', 'Migueletes'], ['20', 'Mauri'], ['30', 'Silvestre']])
             + rel('Resultado C', ['Legajo', 'Apellido'], [['20', 'Avilla'], ['30', 'Silvestre'], ['20', 'Mauri'], ['30', 'Silvestre']])
             + rel('Resultado D', ['Legajo', 'Apellido'], [['10', 'Sosa'], ['20', 'Avilla']]))
OPS_ALG = ['X ⋈ Y', f'{SIGMA("codigo = 5")} (Y)', f'{PI("codigo, nombre")} (X)', 'A ∪ B']

ALG += [
    una('Considerando las relaciones W, Z e Y, señalá la expresión del álgebra relacional que obtiene el legajo, apellido y nombres de los estudiantes que obtuvieron nota de 7 o más (una opción correcta).' + WZY,
        [f'*{PI("leg, apellido, nombres")} ({SIGMA("nota&gt;6")} {WZ_Y})', f'{PI("leg, apellido, nombres")} ({SIGMA("nota&gt;6")} {WY_Z})',
         f'{SIGMA("nota&gt;6")} ({PI("leg, apellido, nombres")} {WZ_Y})', f'{PI("leg, apellido, nombres")} ({SIGMA("nota&gt;6")} ((W × Y) × Z))',
         f'{SIGMA("nota&gt;6")} ({PI("leg, apellido, nombres")} ((W ∪ Y) ∪ Z))'],
        'La nota está en Z, que se une con W por leg; después se filtra (nota > 6) y al final se proyecta. Si se proyecta antes, la nota ya no está para filtrar. '
        'W no tiene codmat, así que no se une con Y por leg, y el producto o la unión no relacionan al alumno con su nota.', PG),
    una('Considerando las relaciones W, Z e Y, señalá la expresión del álgebra relacional que obtiene los legajos de los estudiantes que rindieron Gestión y Diseño (sólo una opción).' + WZY,
        [f'*{PI("leg")} ({SIGMA("descrip=&quot;Gestión&quot;")} {WZ_Y}) ∩ {PI("leg")} ({SIGMA("descrip=&quot;Diseño&quot;")} {WZ_Y})',
         f'{PI("leg")} (({SIGMA("descrip=&quot;Gestión&quot;")} {WZ_Y}) ∪ ({SIGMA("descrip=&quot;Diseño&quot;")} {WZ_Y}))',
         f'{PI("leg")} ({SIGMA("descrip=&quot;Gestión&quot; OR descrip=&quot;Diseño&quot;")} {WY_Z})',
         f'{PI("leg")} ({SIGMA("descrip=&quot;Gestión&quot; AND descrip=&quot;Diseño&quot;")} {WY_Z})',
         f'({SIGMA("descrip=&quot;Gestión&quot;")} {WY_Z}) ∩ ({SIGMA("descrip=&quot;Diseño&quot;")} {WY_Z})'],
        'Cada fila de examen es de una sola materia: con AND no sale ninguna, y con OR o con la unión salen los que rindieron una u otra. Se sacan los legajos de los que rindieron Gestión y los de '
        'los que rindieron Diseño, y se intersecan: quedan los que rindieron las dos. Se proyecta leg antes de intersecar, porque las filas completas de una y otra materia nunca son iguales.', PG),
    una('Dadas las relaciones Alumnos (A) y Profesores (B) y la operación indicada, ¿cuál es la relación resultante?' + ALUM_PROF,
        ['*Resultado A', 'Resultado B', 'Resultado C', 'Resultado D', 'Ninguna de las opciones es correcta'],
        'A ∪ B junta las seis filas (no hay repetidas); la selección deja las de legajo 10 o 20, que son cuatro (Sosa, Avilla, Migueletes y Mauri), y la proyección se queda con Legajo y Apellido. '
        'B no filtra, C toma los legajos 20 y 30, y D se olvida de las filas de Profesores.', PG),
    varias('Indicá cuáles de las siguientes operaciones del álgebra relacional son unarias (puede haber más de una correcta).',
           [('*' if '<sub>' in o else '') + o for o in OPS_ALG],
           'La selección y la proyección trabajan sobre una sola relación: son unarias. La reunión y la unión necesitan dos: son binarias.', PG),
    varias('Indicá cuáles de las siguientes operaciones del álgebra relacional son binarias (puede haber más de una correcta).',
           [('' if '<sub>' in o else '*') + o for o in OPS_ALG],
           'La reunión (X ⋈ Y) y la unión (A ∪ B) toman dos relaciones: son binarias. La selección y la proyección trabajan sobre una sola.', PG),
    varias('Marcá cuáles de las siguientes operaciones del álgebra relacional son unarias (puede haber más de una correcta):',
           ['*Proyección', '*Selección', 'Unión', 'Intersección', 'División'],
           'Proyección y selección se aplican a una relación. Unión, intersección y división combinan dos.', PG),
    varias('La operación A ∪ B es (puede haber más de una opción correcta):',
           ['Todas las opciones son correctas', '*Binaria', '*Conmutativa', 'Unaria', '*Asociativa'],
           'La unión toma dos relaciones (binaria); A ∪ B da lo mismo que B ∪ A (conmutativa) y (A ∪ B) ∪ C lo mismo que A ∪ (B ∪ C) (asociativa). No es unaria, así que «todas» no va.', PG),
    una(f'La expresión {PI("Apellido, Nombre")} ( X ∩ Y ) realiza una de las siguientes acciones (una sola opción):',
        ['Genera la intersección de los atributos de las relaciones X e Y', '*Proyecta los atributos Apellido y Nombre de la relación que resulta de la intersección de las relaciones X e Y',
         'Selecciona las tuplas de la relación que es resultado de la intersección de X e Y', 'Ninguna de las opciones es correcta',
         'Agrupa por los atributos Apellido y Nombre de la relación que resulta de la unión de las relaciones X e Y'],
        'Primero X ∩ Y (las tuplas que están en las dos) y después la proyección se queda con las columnas Apellido y Nombre. La proyección elige columnas: no selecciona filas ni agrupa.', PG),
]

REL += [
    una('En función de la entidad, seleccioná cuál afirmación no se cumple.' + mod(('PERSONAS', ['*tipo_documento>FK', '*nro_documento', 'telefono', 'fecha_nacimiento', 'telefono', 'apellido', 'nombre'])),
        ['El conjunto de atributos clave tiene una relación unívoca con el conjunto de atributos no claves.', 'Los atributos no tienen un orden establecido en la entidad.', 'Los atributos deben ser atómicos.',
         '*Los nombres de atributos deben ser únicos en la entidad.', 'La PK debe ser mínima.'],
        'El atributo telefono aparece dos veces: en una relación cada atributo tiene un nombre distinto. Lo demás se cumple: la PK (tipo y número de documento) es mínima y determina al resto.', PG),
]

PRODUCTO_PRECIO = ('PRODUCTO', ['*cod_producto', 'descripcion', 'precio_sin_iva', 'porcentaje_iva', 'fecha_ultima_actualizacion_precio', 'stock_minimo', 'stock_actual'])
EMPRESAS = lambda pk, depto: mod(('EMPRESAS', pk), ('EMPLEADOS', ['*LEGAJO', 'nombre']), ('DEPARTAMENTOS', depto + ['nombre', 'empleados_jefe>FK']), titulo=None)  # noqa: E731
LEG = ('LEGISLADORES', ['*ID', 'nombre', 'apellido', 'fecha_inicio'])
PROY = ('PROYECTOS', ['*ID', 'titulo', 'fecha_presentacion', 'id_legislador>FK'])
SES = ('SESIONES', ['*AÑO', '*NUMERO', 'fecha_sesion', 'id_presidente>FK'])

LEER += [
    vf('En este modelo, un empleado nunca podrá ser jefe de más de un empleado, es decir que no puede registrarse su legajo en el legajo_jefe de más de un empleado por ser ésta una clave foránea.'
       + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'legajo_jefe>FK'])), False,
       'Una FK no tiene que ser única: el mismo legajo puede aparecer como legajo_jefe en muchas filas. Así un jefe tiene muchos empleados, y cada empleado, un solo jefe.', PG),
    una('Dada la siguiente estructura de tabla, indicá la multiplicidad de la relación entre los jefes y sus empleados.'
        + mod(('Persona', ['*nroDoc', '*tipoDoc>FK', 'nombre', 'apellido', 'idProfesion>FK', 'idTurno>FK', 'nroDocJefe>FK a Persona', 'tipoDocJefe>FK a Persona'])),
        ['N-N', '*1-N', '1-1', 'Ninguna de las opciones es correcta.'],
        'Cada persona tiene un solo jefe (un par nroDocJefe, tipoDocJefe en su fila) y el mismo jefe puede repetirse en muchas filas: un jefe, muchos empleados.', PG),
    varias('Indicá las afirmaciones correctas según la siguiente estructura de datos:'
           + mod(('AFILIADOS', ['*tipo_doc', '*nro_doc', 'apellido', 'nombres']),
                 ('FAMILIARES', ['*tipo_doc_familiar', '*nro_doc_familiar', 'tipo_doc_afiliado>FK', 'nro_doc_afiliado>FK', 'id_parentesco', 'apellido', 'nombres'])),
           ['Todas son correctas.', '*Un afiliado puede tener más de un pariente.', 'Un mismo familiar puede estar registrado como pariente de dos o más afiliados.', '*Las estructuras se encuentran en tercera forma normal.'],
           'El familiar se identifica por su documento y tiene un solo afiliado en su fila: un afiliado puede tener muchos familiares, pero cada familiar es de un solo afiliado. '
           'Los atributos dependen solo de la PK completa: 3FN.', PG),
    una('Teniendo en cuenta los requerimientos «permitir listar el id de producto, el nombre, el precio y cómo se compone el producto; se debe poder vender un producto por separado o como parte de otro '
        'producto compuesto; saber en todo momento cómo están compuestos los productos a fabricar», indicá si las tablas modeladas en 3FN cumplen con los requerimientos.'
        + mod(('PRODUCTOS', ['*id_prod', 'nombre', 'precio']), ('COMPOSICION', ['*id_prod>FK', '*id_componente>FK', 'cantidad_componente'])),
        ['*Cumplen con los requerimientos.', 'No cumplen con los requerimientos.'],
        'COMPOSICION es una estructura de componentes: cada producto compuesto lista sus componentes (que también son PRODUCTOS) con la cantidad. Un producto simple se vende solo y además puede ser componente de otro.', PG),
    una('¿Qué no se cumple o falta en la entidad FACTURAS?' + mod(('FACTURAS', ['*nro_factura', '*numero_sucursal', 'nombre_sucursal', 'fecha_factura', 'id_cliente>FK'])),
        ['Falta el nombre y domicilio del cliente.', 'Falta el total_factura.', '*No se cumple 2FN.', 'No se cumple 1FN.', 'La PK no es mínima.', 'Faltan señalar FK.', 'No se cumple 3FN.'],
        'nombre_sucursal depende solo de numero_sucursal, una parte de la PK: dependencia parcial, así que no llega a 2FN. Está en 1FN; el nombre y el domicilio del cliente salen por id_cliente y el total se calcula con el detalle.', PG),
    una('Dada la siguiente tabla con información sobre los artículos ofrecidos a la venta por una empresa, ¿qué forma normal no se está respetando?'
        + mod(('Articulos', ['*idTipoArticulo>FK', '*idArticulo', 'nombre', 'descripcion', 'idMarca>FK', 'proveedor', 'telefono_proveedor'])),
        ['Se respetan todas las formas normales.', '*3FN', '2FN', 'No se respeta ninguna.', '1FN'],
        'telefono_proveedor depende de proveedor, que no es clave: dependencia transitiva. Lo demás depende de la PK completa (el artículo se numera dentro de su tipo): está en 2FN pero no en 3FN.', PG),
    una('Indicá cuál afirmación es correcta respecto al precio según esta relación:' + mod(PRODUCTO_PRECIO),
        ['Se puede consultar la variación histórica del precio de cada producto (precio en cualquier momento del tiempo), al tener la última actualización registrada.',
         '*Solo se puede saber el último precio de cada producto.', 'Todas las opciones son correctas.', 'Según el modelo relacional, se puede registrar más de un precio_sin_iva por producto.',
         'El precio se puede consultar siempre y cuando esté cargado el stock actual del producto.'],
        'Hay un solo precio_sin_iva por producto (una fila por cod_producto): al cambiarlo se pisa el anterior. La fecha de la última actualización dice cuándo cambió, no cuánto valía antes.', PG),
    una('Indicá cuál afirmación es correcta respecto al IVA según estas relaciones:'
        + mod(('DETALLE_FACTURA', ['*tipo_factura>FK', '*nro_factura>FK', '*cod_producto>FK', 'precio_sin_iva_unitario(neto)', 'porcentaje_iva_aplicado', 'cantidad', 'sub_total']), PRODUCTO_PRECIO),
        ['Es posible visualizar el porcentaje de IVA actual de cada producto.', 'Se puede discriminar el precio neto (sin IVA) de cada venta.',
         'Se puede consultar el porcentaje de IVA que se aplicó a un producto en una venta.', '*Todas las opciones son correctas.'],
        'PRODUCTO guarda el porcentaje_iva actual; DETALLE_FACTURA guarda, en cada renglón vendido, el precio neto unitario y el porcentaje de IVA que se aplicó en ese momento. Las tres cosas se pueden consultar.', PG),
    una('Indicá cuál afirmación es correcta respecto a los responsables de compra y de servicio técnico de cada producto.'
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'telefono']),
              ('PRODUCTO', ['*cod_producto', 'descripcion', 'precio_sin_iva', 'porcentaje_iva', 'legajo_responsable_compra>FK', 'legajo_responsable_servicio_tecnico>FK'])),
        ['El responsable de servicio técnico tiene que ser otro empleado distinto al responsable de compra.', 'Cada producto debe tener obligadamente los dos responsables conocidos: uno de compra y uno de servicio técnico.',
         'Los dos responsables (de compra y de servicio técnico) pueden no ser empleados.', 'Todas las opciones son correctas.', '*Ninguna de las opciones es correcta.'],
        'Las dos FK van a EMPLEADOS: si tienen valor, son empleados. Nada impide que sean el mismo legajo, y una FK que no es parte de la PK puede quedar nula: no son obligatorios.', PG),
    una('Una fábrica de pintura produce y comercializa varias líneas de pintura: Látex Interior y Látex Exterior. Las pinturas se identifican por su nombre y su línea, y tienen una descripción y un color. '
        'Hay pinturas de un solo color y pinturas de colores mezclados, que surgen de la composición en forma proporcional de más de una pintura; hay que registrar el porcentaje de la mezcla. '
        'Se proponen tres modelos en 3FN:'
        + mod(('PINTURAS', ['*Nombre_Pintura', '*Linea', 'Descripcion', 'color', 'Nombre_Pintura_Componente>FK', 'Linea_Pintura_Componente>FK']), titulo='Modelo A')
        + mod(('PINTURAS', ['*Nombre_Pintura', 'Linea', 'Descripcion', 'color']), ('PINTURAS_MEZCLADAS', ['*Nombre_Pintura_Mezclada>FK', '*Nombre_Pintura_Componente>FK']), titulo='Modelo B')
        + mod(('PINTURAS', ['*Nombre_Pintura', '*Linea', 'Descripcion', 'color']),
              ('PINTURAS_MEZCLADAS', ['*Nombre_Pintura_Mezclada>FK', '*Linea_Pintura_Mezclada>FK', '*Nombre_Pintura_Componente>FK', '*Linea_Pintura_Componente>FK', 'Porcentaje_Componente']), titulo='Modelo C'),
        ['El Modelo A y C son correctos.', 'El Modelo B y C son correctos.', 'El Modelo A es el correcto.', 'El Modelo B es el correcto.', '*El Modelo C es el correcto.'],
        'Solo C identifica la pintura por nombre y línea, permite que una mezcla tenga varias componentes y guarda el porcentaje. A admite una sola componente por pintura y no tiene porcentaje; '
        'B identifica la pintura solo por el nombre y tampoco guarda el porcentaje.', PG),
    varias('Seleccioná las opciones que describen a la siguiente estructura de datos:'
           + mod(('EQUIPOS', ['*Id_equipo', 'Nombre', 'Nro_doc>FK', 'Tipo_doc>FK']), ('CLIENTES', ['*Nro_doc', '*Tipo_doc', 'Nombre', 'Apellido', 'Telefono', 'Calle', 'Altura'])),
           ['*Un cliente puede tener ninguno, uno o más equipos.', '*Un equipo puede tener sólo un cliente.', 'Un equipo puede tener varios clientes.', 'Un cliente puede tener sólo un equipo.',
            'Ninguna de las opciones describe a la estructura.'],
           'El cliente está como FK en la fila del equipo: cada equipo tiene un solo cliente, y un mismo cliente puede repetirse en muchos equipos (o en ninguno).', PG),
    varias('Teniendo en cuenta el siguiente modelo, indicá cuáles de las siguientes afirmaciones son correctas:'
           + mod(('ALUMNOS', ['*tipodocu', '*nrodocu', 'apellido', 'nombres', 'Fec_nac', 'Sexo', 'calle', 'calle_nro']), ('MATERIAS', ['*id_materia', '*id_carrera>FK', 'descripcion', 'año', 'cuatrimestre']),
                 ('CURSAR', ['*id_materia>FK', '*id_carrera>FK', '*tipodocu>FK', '*nrodocu>FK', 'Fecha_inscrip']),
                 ('EXAMEN', ['*id_materia>FK', '*id_carrera>FK', '*tipodocu>FK', '*nrodocu>FK', '*fecha_exam', 'nota']),
                 ('INSCRCARRERA', ['*id>FK', '*tipodocu>FK', '*nrodocu>FK', 'fecha_insc']), ('CARRERAS', ['*id', 'titulo'])),
           ['*La misma materia puede ser dictada en varias carreras.', '*Los alumnos sólo pueden cursar las materias una sola vez.', 'Los alumnos sólo pueden rendir examen de una materia una sola vez al año.',
            '*Los alumnos se pueden inscribir en varias carreras.', 'Todas son correctas.'],
           'MATERIAS tiene PK (id_materia, id_carrera): el mismo id_materia puede estar en varias carreras. CURSAR no tiene fecha en la PK: cada alumno cursa cada materia una sola vez. '
           'EXAMEN sí tiene la fecha en la PK: puede rendir varias veces, también en el mismo año. INSCRCARRERA tiene la carrera en la PK: varias carreras por alumno.', PG),
    una('En la primera tabla se listan los posibles menús de un local de comidas rápidas; en la segunda, el detalle de cada plato. Seleccioná la opción adecuada para el diseño de la estructura de datos.'
        + aco.tabla([['1', 'Milanesa a caballo'], ['2', 'Milanesa napolitana clásica'], ['3', 'Papas fritas'], ['4', 'Milanesa de ternera'], ['5', 'Huevo frito'], ['6', 'Jamón'], ['7', 'Queso']], ['Código', 'Productos'])
        + aco.tabla([['1 - Milanesa a caballo', '4 - Milanesa de ternera', '1'], ['1 - Milanesa a caballo', '5 - Huevo frito', '1'], ['2 - Milanesa napolitana clásica', '4 - Milanesa de ternera', '1'],
                     ['2 - Milanesa napolitana clásica', '6 - Jamón', '1'], ['2 - Milanesa napolitana clásica', '7 - Queso', '1']], ['Producto', 'Ingrediente', 'Cantidad']),
        ['*Estructura de componentes', 'Ninguna opción es adecuada', 'Estructura padre con hijos múltiples', 'Estructura con autorreferencia', 'Estructura maestro detalle'],
        'Los ingredientes son productos de la misma tabla y cada plato se arma con varios de ellos en cierta cantidad: es una estructura de componentes (producto compuesto, producto componente y cantidad).', PG),
    una('En un grupo de empresas, cada una tiene razón social, domicilio y CUIT (clave única de identificación tributaria). Cada empresa tiene departamentos con nombres, que se pueden repetir entre las '
        'empresas del grupo, y un número de identificación, que también se repite entre las empresas. Un empleado es asignado para dirigir cada departamento en cada empresa. Los empleados tienen '
        'legajo único para todo el grupo. ¿Cuál modelo es el correcto?'
        + '<p style="margin:8px 0 0"><b>Modelo A</b></p>' + EMPRESAS(['*CUIT', 'razon_social', 'domicilio'], ['*EMPRESA_CUIT>FK', '*NUMERODEPTO'])
        + '<p style="margin:8px 0 0"><b>Modelo B</b></p>' + EMPRESAS(['*CUIT', '*RAZON_SOCIAL', 'domicilio'], ['*EMPRESA_CUIT>FK', '*RAZON_SOCIAL>FK', '*NUMERODEPTO'])
        + '<p style="margin:8px 0 0"><b>Modelo C</b></p>' + EMPRESAS(['*CUIT', '*RAZON_SOCIAL', '*DOMICILIO'], ['*EMPRESA_CUIT>FK', '*RAZON_SOCIAL>FK', '*DOMICILIO>FK', '*NUMERODEPTO'])
        + '<p style="margin:8px 0 0"><b>Modelo D</b></p>' + EMPRESAS(['*CUIT', 'razon_social', 'domicilio'], ['*EMPRESA_CUIT>FK']),
        ['*Modelo A', 'Modelo B', 'Modelo C', 'Modelo D', 'Ninguno es correcto.'],
        'El departamento se identifica por la empresa y su número (PK EMPRESA_CUIT + NUMERODEPTO) y el jefe es un empleado (FK). B y C meten la razón social (y el domicilio) en la PK de EMPRESAS, '
        'que ya no es mínima. D identifica el departamento solo por la empresa: cada empresa tendría un único departamento.', PG),
    una('Se desean registrar productos. Se conoce la descripción del producto, y el código de producto es un número secuencial dentro de una categoría. Seleccioná la opción correcta para la relación Productos.'
        + mod(('PRODUCTOS', ['*cod_producto', 'cod_categoria>FK']), titulo='Opción A') + mod(('CATEGORIAS', ['*codigo_categoria>FK', 'cod_producto']), titulo='Opción B')
        + mod(('PRODUCTOS', ['*cod_categoria>FK', '*cod_producto', 'descripcion']), titulo='Opción C') + mod(('PRODUCTOS', ['*cod_categoria>FK', '*cod_producto>FK', 'descripcion']), titulo='Opción D'),
        ['Opción A', 'Opción B', '*Opción C', 'Opción D', 'Ninguna es correcta.'],
        'Si el código se repite en cada categoría, el producto se identifica por la categoría y el código juntos: PK (cod_categoria, cod_producto), con cod_categoria FK a CATEGORIAS. '
        'A deja el código solo como PK, B arma otra tabla y D marca cod_producto como FK sin que apunte a ninguna tabla.', PG),
    una('Seleccioná el enunciado que mejor describe el siguiente modelo de datos:'
        + mod(('CONGRESOS', ['*Sigla', 'Nombre', 'Fecha_primer']), ('CONGRESOSXAÑO', ['*Sigla>FK', '*Fecha_inicio', 'Fecha_fin', 'Id_universidad>FK']), ('UNIVERSIDADES', ['*Id_Universidad', 'Nombre_univ'])),
        ['*Una red de universidades organiza Congresos de Informática. Los congresos se identifican por una sigla que no cambia con el tiempo; tienen un nombre y antigüedad. Cada congreso se realiza anualmente en una universidad y se registran fecha de inicio y fin.',
         'Una red de universidades organiza Congresos de Informática. Los congresos se identifican por una sigla y por un nombre que puede cambiar en el tiempo. Cada congreso se realiza anualmente y se registran la fecha de inicio junto con la universidad donde se realiza.',
         'Una red de universidades organiza Congresos de Informática. Los congresos se identifican por una sigla que no cambia con el tiempo; tienen un nombre y antigüedad. Cada congreso se realiza anualmente y se registran fecha de inicio, fin y las universidades donde se realiza.'],
        'La sigla es la PK de CONGRESOS (el nombre es un atributo más) y Fecha_primer da la antigüedad. Cada edición (sigla + fecha de inicio) tiene fecha de fin y una sola universidad, que es una FK en su fila.', PG),
    una('En la legislatura unicameral de la provincia es necesario registrar que a los proyectos los votan los legisladores en una sesión, determinada por un número correlativo dentro de cada año, y qué '
        'legislador presidía esa sesión. Los votos posibles son afirmativo, negativo y abstención; no se registra el voto cuando el legislador está ausente. ¿Cuál modelo es el correcto?'
        + mod(LEG, PROY, SES, ('VOTACION', ['*AÑO_SESION>FK', '*NUMERO_SESION>FK', '*ID_PROYECTO>FK', '*ID_LEGISLADOR>FK', 'voto']), titulo='Modelo A')
        + mod(LEG, ('PROYECTOS', ['*ID', 'titulo', 'fecha_presentacion']), SES, ('VOTACION', ['*AÑO_SESION>FK', '*NUMERO_SESION>FK', '*ID_PROYECTO>FK', 'id_legislador>FK', 'voto']), titulo='Modelo B')
        + mod(LEG, PROY, ('SESIONES', ['*NUMERO_SESION', 'fecha_sesion', 'id_presidente>FK']), ('VOTACION', ['*NUMERO_SESION>FK', '*ID_PROYECTO>FK', '*ID_LEGISLADOR>FK', 'voto']), titulo='Modelo C')
        + mod(LEG, ('PROYECTOS', ['*ID', 'titulo', 'fecha_presentacion', 'año>FK', 'voto']), SES, ('VOTACION', ['*ID_PROYECTO>FK', '*CANTIDAD_VOTOS', 'id_legislador>FK']), titulo='Modelo D'),
        ['*Modelo A', 'Modelo B', 'Modelo C', 'Modelo D', 'Ninguno de los modelos es correcto.'],
        'En A la sesión se identifica por año y número, con su presidente (FK), y VOTACION tiene una fila por sesión, proyecto y legislador con el voto (si está ausente, no hay fila). '
        'B deja al legislador fuera de la PK de VOTACION (un solo voto por proyecto y sesión), C numera las sesiones sin el año y D guarda una cantidad de votos en lugar del voto de cada legislador.', PG),
    una('Indicá cuál de las siguientes opciones de la relación EMPLEADOS es la indicada si se requiere consultar en cualquier momento la antigüedad y la edad de cada empleado.'
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'fecha_ingreso', 'antiguedad', 'fecha_nacimiento', 'edad']), titulo='Opción A')
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'fecha_ingreso', 'fecha_nacimiento', 'fecha_cumpleaños']), titulo='Opción B')
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'fecha_ingreso', 'fecha_nacimiento']), titulo='Opción C')
        + mod(('EMPLEADOS', ['*legajo', 'nombre', 'apellido', 'antiguedad', 'edad']), titulo='Opción D'),
        ['Opción A', 'Opción B', '*Opción C', 'Opción D'],
        'La antigüedad y la edad cambian con el tiempo: se guardan las fechas de ingreso y de nacimiento y se calculan al consultar. A además las guarda (datos derivados que quedan viejos), '
        'B repite el cumpleaños, que sale de la fecha de nacimiento, y D las guarda fijas.', PG),
    una('Se debe cumplir con el siguiente requerimiento: «más de un cliente puede registrar el mismo teléfono de contacto que otro cliente; por ejemplo, clientes que son familiares entre sí comparten '
        'teléfono». ¿Qué cambio debe hacerse en la estructura para cumplir con el requerimiento?'
        + mod(('CLIENTES', ['*id_cliente', 'apellido', 'nombre', 'e_mail']), ('TELEFONOS_CLIENTES', ['*nro_telefono', 'id_cliente>FK'])),
        ['*El id_cliente debería ser parte de la clave primaria en la relación TELEFONOS_CLIENTES.', 'Ninguna es correcta.',
         'Agregar una nueva relación «TELEFONOS_FAMILIARES» manteniendo las dos tablas existentes.', 'Ningún cambio, porque se pueden registrar varios teléfonos para un cliente.'],
        'Con PK nro_telefono cada teléfono aparece una sola vez, con un solo cliente. Con PK (nro_telefono, id_cliente) el mismo número puede estar en varias filas, una por cliente.', PG),
    una('Una concesionaria de la ciudad de Córdoba vende autos nuevos y usados. Los usados se identifican por su patente y se guardan color, número de chasis, número de motor, marca, modelo y año de '
        'fabricación. Como los autos nuevos aún no tienen patente, se los identifica por su número de motor y número de chasis en forma conjunta; también se registran marca, modelo, color y año de '
        'fabricación. Si los autos nuevos y los usados se guardan en la tabla AUTOS, ¿es correcto decir que el atributo PATENTE podría usarse como PK?'
        + mod(('AUTOS', ['Patente', 'Color', 'Numero_Chasis', 'Numero_Motor', 'Marca', 'Modelo', 'Año_Fabrica'])),
        ['*Incorrecto', 'Correcto'],
        'Los autos nuevos no tienen patente y una PK no puede ser nula. La que sirve para todos es (Numero_Motor, Numero_Chasis).', PG),
    una('Un profesional debe reflejar que un material está compuesto de otro material en una determinada proporción. Elegí la respuesta correcta.'
        + mod(('MATERIALES', ['*Identificador_Material', 'Descrip', 'Unidad_Medida>FK', 'Fecha_Ingreso_Deposito', 'Identificador_Material_Compuesto_1>FK', 'Porcentaje_Composicion_1',
                              'Identificador_Material_Compuesto_2>FK', 'Porcentaje_Composicion_2']), ('UNIDAD_MEDIDA', ['*Unidad_Medida', 'Descripcion'])),
        ['*El modelo no está en 3FN: presenta dependencia funcional transitiva.', 'Ninguna opción es correcta.', 'El modelo está en 3FN y sólo permite que un material esté compuesto por dos materiales.', 'El modelo está en 3FN.'],
        'Cada porcentaje es un dato de la composición (qué material lleva a cuál) y queda colgando del identificador del compuesto, que no es la PK: es la dependencia transitiva que marca la cátedra. '
        'Además repite el par compuesto y porcentaje en columnas (_1, _2): la composición va en otra tabla, con una fila por material y componente.', PG),
    una('¿Cuál de las siguientes tablas NO se encuentra en 3FN?'
        + mod(('CLIENTES', ['*Tipo_doc', '*Nro_Doc', 'Apellido', 'Nombre', 'Telefono', 'Fecha_Alta']), ('MATERIALES', ['*Cod_Material', 'Nombre', 'Unidad_Medida', 'Cod_Tipo_Material>FK']),
              ('COMPOSICION', ['*Cod_Material_Compuesto>FK', '*Cod_Material_Componente>FK', 'Cantidad']), ('TIPO_MATERIAL', ['*Cod_Tipo_Material', 'Descripcion'])),
        ['Las tablas MATERIALES, COMPOSICION y TIPO_MATERIAL NO se encuentran en 3FN.', 'Sólo la tabla COMPOSICION no se encuentra en 3FN.', 'Sólo la tabla MATERIALES no se encuentra en 3FN.',
         '*Todas las tablas se encuentran en 3FN.', 'Las tablas CLIENTES y MATERIALES no están en 3FN.'],
        'En cada tabla los atributos dependen de la PK completa y de nada más: la Cantidad de COMPOSICION depende del par compuesto y componente, y la descripción del tipo está en TIPO_MATERIAL, no en MATERIALES.', PG),
]


P1 = [('Sistema de base de datos y DBMS', 'Componentes, funciones y módulos del DBMS, diccionario, usuarios y DBA', DBMS),
      ('DDL, DML y DCL', 'A qué sublenguaje corresponde cada acción', SUBLENG),
      ('Arquitectura ANSI/SPARC', 'Esquemas externo, conceptual e interno e independencia de datos', ARQ),
      ('Almacenamiento e índices', 'Jerarquía de almacenamiento, ficheros, bloques e índices', ALM),
      ('Bases de datos distribuidas', 'Fragmentación, replicación y localidades', DIST),
      ('Modelo relacional e integridad', 'Claves, reglas de integridad, reglas de negocio y propiedades de las relaciones', REL),
      ('Álgebra relacional', 'Selección, proyección, unión, intersección, producto y reuniones', ALG)]
P2 = [('Formas normales', 'Definiciones de 1FN, 2FN, 3FN y dependencia funcional', FN),
      ('Leer y elegir modelos', 'Qué permite registrar un modelo, en qué forma normal está y cuál resuelve el enunciado', LEER)]
P3 = [('Consultas simples', 'Condiciones de búsqueda, nulos, LIKE, BETWEEN, IN y orden', SIMPLES),
      ('Agrupamiento y subconsultas', 'GROUP BY, HAVING, IN, EXISTS y ALL', AGRUP),
      ('Funciones de columna', 'Qué devuelven COUNT, SUM, AVG, MIN y MAX con nulos (tablas de los parciales teóricos)', FUNC),
      ('Triggers, vistas y regla de procesamiento', 'Lo teórico que se pregunta junto con las consultas', DDL)]


def armar():
    return {
        'bdd-1er-parcial': dict(titulo='Bases de Datos · 1º parcial (formativas)', descripcion='DBMS, arquitectura ANSI/SPARC, almacenamiento e índices, distribuidas, modelo relacional y álgebra: las preguntas de las formativas del aula virtual, con el porqué.',
                                secciones=[dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in P1]),
        'bdd-2do-parcial': dict(titulo='Bases de Datos · 2º parcial (normalización)', descripcion='Formas normales y lectura de modelos: las preguntas de las formativas de normalización, con los modelos pasados a tablas y el porqué.',
                                secciones=[dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in P2]),
        'bdd-3er-parcial': dict(titulo='Bases de Datos · 3º parcial (SQL)', descripcion='Consultas simples, agrupamiento, subconsultas, funciones de columna y triggers: las formativas de SQL y las tablas de los parciales teóricos, con el porqué.',
                                secciones=[dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in P3]),
    }


def documento(q, cual):
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Bases de Datos · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué', 'Las preguntas de las formativas del aula virtual, con la respuesta revisada y por qué')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de las formativas del aula virtual (2024 y 2025) y de formativas de años anteriores, agrupadas por tema y sin repetir. Los modelos de las capturas van pasados a tablas: PK a la izquierda y FK a la derecha.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con la teoría. Cuando la clave del campus estaba mal, o la respuesta marcada en la revisión era incorrecta, va la correcta.')
    doc = re.sub(r'<span class="chip">(\d+) del campus y de parciales</span>', r'<span class="chip">\1 de las formativas y los parciales</span>', doc)
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con el mismo estilo, sobre lo que piden los parciales teóricos.')
    doc = doc.replace('</style>', 'pre { font: 7.8pt/1.4 "DejaVu Sans Mono", monospace; background: #f1f5f9; border-radius: 4pt; padding: 4pt 6pt; margin: 3pt 0; white-space: pre-wrap; }\n'
                                  '.op pre { display: inline-block; vertical-align: top; margin: 0; }\n'
                                  '.qz-tabla th, .qz-tabla td { padding: .3pt 4pt !important; line-height: 1.25; font-size: 8pt; }\n</style>')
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
        for nombre, parte, cual in (('bdd-1er-parcial', 'p1', '1º parcial'), ('bdd-2do-parcial', 'p2', '2º parcial'), ('bdd-3er-parcial', 'p3', '3º parcial')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, parte, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Bases de Datos · Banco de preguntas · {cual}', f'Bases de Datos · Banco de preguntas · {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
