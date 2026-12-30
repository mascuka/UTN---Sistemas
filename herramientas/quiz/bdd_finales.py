#!/usr/bin/env python3
"""Bases de Datos (19), Final: los exámenes finales prácticos (Gestión de Datos, examen final unificado) en papel,
resueltos a mano. Cada uno tiene una sección de Normalización (3FN, como en el 2º parcial) y una de SQL (como en el 3º).
 - 06/12/2018: institución de donaciones · equipos, proyectos y tareas.
 - 20/02/2020: Unión Internacional de Ciclismo · venta de celulares.
 - 04/02/2021 (versión larga; la corta es la misma sin facturas ni precios): Transporte «El naftero» · inscripciones y finales.
 - Ciclo 2024: organización de festivales · facturas y formas de pago.
 - Taller de chapa y pintura · materiales, lotes y facturas (foto sin encabezado).
Uso, desde la raíz:  python3 herramientas/quiz/bdd_finales.py
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bdd_papel as B                                       # noqa: E402
import bdd_p3 as P3                                         # noqa: E402
from bdd_papel import mano, sql, nf, nfs                    # noqa: E402
from bdd_p3 import grilla, punto                            # noqa: E402

DEST = os.path.join(B.MAT, 'final', 'parciales')


def cab(fecha, nota_final=True, sangria=''):
    nota = '<div class="notaF">NOTA FINAL:</div>' if nota_final else ''
    return (f'<div class="bd fin"><div class="cabF">{B.logo_utn()}<div class="tit">GESTIÓN DE DATOS<br>Examen Final<br>Práctico</div>'
            f'<div class="datos">{nota}Práctico: …… (………………)<br>Teórico: &nbsp;…… (………………)<br><small>Fecha: &nbsp;{fecha}</small></div></div>'
            f'<div class="alus1">Apellido y Nombres: ……………………………………………………………Legajo: ……………………</div><hr>')


def seccion(nombre, texto, negro=True):
    s = f'<span class="secN">{nombre}</span>' if negro else f'<b>{nombre}</b>'
    return f'<ul class="sec"><li>{s} {texto}</li></ul>'


PRES = ('Normalizar en 3ra. forma normal. <u>Presentación</u>: El nombre de tabla debe presentarse subrayado y en {letras}, la clave '
        'primaria (PK) a la izquierda del atributo y {la}clave foránea (FK) a la derecha del atributo.')
SQL_C = 'Escribir las sentencias SQL para cumplir con cada punto, teniendo en cuenta las siguientes tablas.'
AVISO = '<div class="aviso">El estudiante debe utilizar funciones de un mismo producto en toda la resolución.</div>'


def distribucion(extra=''):
    return ('<div class="dist"><b>Distribución del puntaje:</b><ul><li>50% Sección Normalización y 50% Sección SQL.</li>'
            '<li>Para aprobar el práctico deberá obtener un mínimo de 30% en cada sección del examen.</li>'
            f'<li>El 30% en Normalización: significa tener correctas todas las tablas del núcleo del problema y por lo menos 50% de las demás.{extra}</li>'
            '<li>El 30% en SQL surge de la suma de los puntos por ítem (ver puntaje).</li></ul></div>')


def pie(ciclo):
    return f'<div class="pieF"><span>Ciclo lectivo: {ciclo} – Examen Final Unificado<br><small>F0025-W-201102</small></span><span>Hoja: &nbsp;1/1</span></div>'


def enun(*parrafos):
    return '<div class="enun cal">' + ''.join(f'<p>{p}</p>' for p in parrafos) + '</div>'


# ───────────────────────── 06/12/2018 · donaciones ─────────────────────────
def final_2018():
    h = cab('06/12/2018')
    h += seccion('Sección Normalización (50%):', PRES.format(letras='letras mayúsculas', la=''))
    h += enun('Una institución de esta provincia reúne donaciones de todo tipo de bienes, de donantes voluntarios que son visitados en campañas '
              'de promoción de las donaciones.',
              'Las personas con necesidades completan una ficha de solicitud, donde indican el tipo de donaciones requeridas, número de personas '
              'que integran el grupo familiar, unidad de medida y cantidad de lo solicitado. <mark>Cada solicitud se numera correlativamente por '
              'solicitante</mark>. Es necesario también registrar: CUIL (puede ser nulo), apellido, nombres, tipo y número de documento, calle y '
              'número del domicilio, sexo, edad y el motivo del requerimiento (tipificado como: “Carencia”, “Inundación”, “Incendio”, “Robo”, etc.).',
              'Los donantes pueden ser de dos tipos: personas u organizaciones. Cuando los donantes son personas se registra tipo y número de '
              'documento, apellido, nombre, edad, sexo, razón social, calle y número. Cuando se trata de una organización se requiere el CUIT. Se '
              'cuenta con un <mark>código único secuencial por tipo de donante</mark>.',
              'Las donaciones deben contener el legajo del empleado que intervino, la fecha y hora de entrega. También se conoce tipo de donación '
              '(“Dinero”, “Muebles”, “Ropa”, “Alimentos”, etc.) y su estado durante el proceso de admisión (“Ingresado”, “Revisado”, “Validado”, '
              '“Rechazado”, etc.).',
              'Las donaciones pueden recibirse en varias dependencias de la Institución. Estas dependencias se identifican con un número '
              'correlativo y se almacena: dirección, teléfono y datos del encargado. Las donaciones pueden relacionarse a una campaña que tiene un '
              'período de realización. Estas campañas tienen una identificación única, un rango de fecha en las que se realizan, nombre y un lema '
              'relacionado.',
              'De los empleados de la institución se registra: dependencia a la que pertenece, legajo, apellido, nombres, fecha de ingreso y se '
              'desea reflejar la <mark>estructura jerárquica</mark> de la institución.')
    h += nfs(nf('TIPOS_DOCUMENTO', 'PK:id_tipo_doc', 'descripcion'),
             nf('MOTIVOS', 'PK:id_motivo', 'descripcion'),
             nf('SOLICITANTES', 'PK:id_tipo_doc:FK', 'PK:nro_doc', 'cuil', 'apellido', 'nombres', 'calle', 'numero', 'sexo', 'edad'),
             nf('SOLICITUDES', 'PK:id_tipo_doc:FK', 'PK:nro_doc:FK', 'PK:nro_solicitud', 'cant_grupo_familiar', 'id_motivo:FK'),
             nf('TIPOS_DONACION', 'PK:id_tipo_donacion', 'descripcion'),
             nf('UNIDADES_MEDIDA', 'PK:id_unidad', 'descripcion'),
             nf('DETALLES_SOLICITUD', 'PK:id_tipo_doc:FK', 'PK:nro_doc:FK', 'PK:nro_solicitud:FK', 'PK:id_tipo_donacion:FK', 'id_unidad:FK', 'cantidad'),
             nf('TIPOS_DONANTE', 'PK:id_tipo_donante', 'descripcion'),
             nf('DONANTES', 'PK:id_tipo_donante:FK', 'PK:cod_donante', 'cuit', 'id_tipo_doc:FK', 'nro_doc', 'apellido', 'nombre', 'edad', 'sexo',
                'razon_social', 'calle', 'numero'),
             nf('ESTADOS', 'PK:id_estado', 'descripcion'),
             nf('CAMPANIAS', 'PK:id_campania', 'nombre', 'lema', 'fecha_desde', 'fecha_hasta'),
             nf('DEPENDENCIAS', 'PK:nro_dependencia', 'direccion', 'telefono', 'legajo_encargado:FK'),
             nf('EMPLEADOS', 'PK:legajo', 'apellido', 'nombres', 'fecha_ingreso', 'nro_dependencia:FK', 'legajo_jefe:FK'),
             nf('DONACIONES', 'PK:nro_donacion', 'id_tipo_donante:FK', 'cod_donante:FK', 'legajo:FK', 'fecha_hora_entrega', 'id_tipo_donacion:FK',
                'id_estado:FK', 'nro_dependencia:FK', 'id_campania:FK'))
    h += mano('• Correlativo por solicitante → la PK de la solicitud lleva la del solicitante; lo pedido va en el detalle.',
              '• Código secuencial por tipo de donante → (tipo, código). Los datos de persona quedan nulos en las organizaciones.',
              '• Estructura jerárquica: legajo_jefe, auto referencia a EMPLEADOS. El encargado de la dependencia es un empleado.')
    h += seccion('Sección SQL (50%):', SQL_C)
    h += grilla([('Equipos', ['PK:ID', 'Nombre', 'FecAlta', 'DNIResponsable:FK', 'ID_Proyecto:FK']),
                 ('Integrantes', ['PK:DNI', 'Apellido', 'Nombres', 'FecNacimiento']),
                 ('Proyectos', ['PK:ID', 'Nombre', 'FechaInicio']), ('Puestos', ['PK:ID_Puesto', 'Descripcion', 'Valor_Hora'])],
                [('IntegrantesXEquipo', ['PK:ID_Equipo:FK', '[DNI:FK', 'FechaDesde', 'FechaHasta', 'ID_Puesto:FK']),
                 ('Etapas', ['PK:ID_Etapa', 'ID_Equipo:FK', 'NombreEtapa', 'FechaInicioEtapa', 'FechaFinEtapa']),
                 ('Tareas', ['PK:ID_Tarea', 'ID_Etapa:FK', 'DNI:FK', 'FechaTrabajo', 'Horas'])])
    h += punto(1, '<b>15%</b>', 'Mostrar DNI, apellido y nombres de los integrantes, ID de proyecto y cantidad total de horas aplicadas este mes por '
               'proyecto, sólo si el mismo <mark>superó la cantidad total de horas en el mes anterior</mark> en el mismo proyecto. Ordenar por '
               'cantidad total descendentemente.', sql('''
SELECT I.DNI, I.Apellido, I.Nombres, EQ.ID_Proyecto, SUM(T.Horas) AS Total
FROM Integrantes I JOIN Tareas T ON T.DNI = I.DNI
     JOIN Etapas ET ON ET.ID_Etapa = T.ID_Etapa
     JOIN Equipos EQ ON EQ.ID = ET.ID_Equipo
WHERE YEAR(T.FechaTrabajo) = YEAR(GETDATE()) AND MONTH(T.FechaTrabajo) = MONTH(GETDATE())
GROUP BY I.DNI, I.Apellido, I.Nombres, EQ.ID_Proyecto
HAVING SUM(T.Horas) > (SELECT SUM(T2.Horas)
                       FROM Tareas T2 JOIN Etapas E2 ON E2.ID_Etapa = T2.ID_Etapa
                            JOIN Equipos Q2 ON Q2.ID = E2.ID_Equipo
                       WHERE T2.DNI = I.DNI AND Q2.ID_Proyecto = EQ.ID_Proyecto
                         AND YEAR(T2.FechaTrabajo) = YEAR(DATEADD(MONTH, -1, GETDATE()))
                         AND MONTH(T2.FechaTrabajo) = MONTH(DATEADD(MONTH, -1, GETDATE())))
ORDER BY 5 DESC'''))
    h += punto(2, '<b>10%</b>', 'Listar los ID de los equipos cuyos integrantes han registrado tareas entre el 1/05/2018 y el 30/05/2018 inclusive '
               'y que <mark>no hayan reportado tareas</mark> desde el día 01/09/2018 hasta la fecha de hoy inclusive.', sql('''
SELECT DISTINCT ET.ID_Equipo
FROM Etapas ET JOIN Tareas T ON T.ID_Etapa = ET.ID_Etapa
WHERE T.FechaTrabajo BETWEEN '2018-05-01' AND '2018-05-30'
  AND ET.ID_Equipo NOT IN (SELECT E2.ID_Equipo
                           FROM Etapas E2 JOIN Tareas T2 ON T2.ID_Etapa = E2.ID_Etapa
                           WHERE T2.FechaTrabajo BETWEEN '2018-09-01' AND GETDATE())'''))
    h += punto(3, '<b>10%</b>', 'Listar el ID del equipo, el apellido y nombre del responsable, junto con los apellidos y nombres de los integrantes, '
               'pero sólo de los equipos que tengan <mark>más de 20 integrantes</mark>.', sql('''
SELECT EQ.ID, R.Apellido AS Ape_Resp, R.Nombres AS Nom_Resp, I.Apellido, I.Nombres
FROM Equipos EQ JOIN Integrantes R ON R.DNI = EQ.DNIResponsable
     JOIN IntegrantesXEquipo IE ON IE.ID_Equipo = EQ.ID
     JOIN Integrantes I ON I.DNI = IE.DNI
WHERE EQ.ID IN (SELECT ID_Equipo
                FROM IntegrantesXEquipo
                GROUP BY ID_Equipo
                HAVING COUNT(DISTINCT DNI) > 20)'''))
    h += punto(1, '<b>5%</b>', 'Mostrar el nombre del equipo, junto con el nombre y apellido de sus integrantes que llevan rendidas tareas entre el '
               '01/12/2017 y el 31/01/2018. Ordenar por nombre del equipo alfabéticamente.', sql('''
SELECT DISTINCT EQ.Nombre, I.Nombres, I.Apellido
FROM Equipos EQ JOIN Etapas ET ON ET.ID_Equipo = EQ.ID
     JOIN Tareas T ON T.ID_Etapa = ET.ID_Etapa
     JOIN Integrantes I ON I.DNI = T.DNI
WHERE T.FechaTrabajo BETWEEN '2017-12-01' AND '2018-01-31'
ORDER BY EQ.Nombre'''))
    h += punto(4, '<b>5%</b>', 'Listar todos los datos de los puestos cuya descripción <mark>comienza con la frase “DIV.” y termina con la letra “R” o '
               'la letra “N”</mark>, con valor hora entre 400 y 600 inclusive. Ordenar por valor hora descendente y descripción alfabética.', sql('''
SELECT *
FROM Puestos
WHERE (Descripcion LIKE 'DIV.%R' OR Descripcion LIKE 'DIV.%N')
  AND Valor_Hora BETWEEN 400 AND 600
ORDER BY Valor_Hora DESC, Descripcion ASC'''))
    h += punto(5, '<b>5%</b>', '<ol type="a" class="ab"><li>Crear la tabla IntegrantesXEquipo. La fecha desde debe ser la <mark>fecha actual</mark> y '
               'el puesto <mark>debe conocerse</mark>.' + sql('''
CREATE TABLE IntegrantesXEquipo (
  ID_Equipo   INT NOT NULL,
  DNI         INT NOT NULL,
  FechaDesde  DATE DEFAULT GETDATE(),
  FechaHasta  DATE,
  ID_Puesto   INT NOT NULL,
  CONSTRAINT pk_ixe PRIMARY KEY (ID_Equipo, DNI),
  CONSTRAINT fk_ixe_equipos FOREIGN KEY (ID_Equipo) REFERENCES Equipos (ID),
  CONSTRAINT fk_ixe_integrantes FOREIGN KEY (DNI) REFERENCES Integrantes (DNI),
  CONSTRAINT fk_ixe_puestos FOREIGN KEY (ID_Puesto) REFERENCES Puestos (ID_Puesto)
)''') + '</li><li>Actualizar el integrante con el DNI número 18222333, modificando su nombre por “Nestor”.' + sql('''
UPDATE Integrantes
SET Nombres = 'Nestor'
WHERE DNI = 18222333''') + '</li></ol>')
    h += AVISO + distribucion() + pie('2018')
    return h + '</div>'


# ───────────────────────── 20/02/2020 · ciclismo ─────────────────────────
def final_2020():
    h = cab('20/02/2020')
    h += seccion('Sección Normalización (50%):', PRES.format(letras='letra mayúscula', la='la '), negro=False)
    h += ('<div class="enun cal"><p class="tt">UIC</p>' + ''.join(f'<p>{p}</p>' for p in (
        'La Unión Internacional de Ciclismo -UIC- es una institución que organiza competencias oficiales de ciclismo alrededor del mundo.',
        'La UIC ha solicitado el modelado de datos para gestionar y controlar sus carreras.',
        'Cada carrera se realiza en diferentes ciudades del mundo, debiendo poseer un título, ciudad y país donde se realiza, fecha de realización, '
        'nivel de complejidad tipificado y categorías. <mark>Cada categoría en una carrera posee distancia y cupo</mark> de corredores.',
        'Por ejemplo: “Río Pinto 2020” se realiza el 02/05/2020, en La Cumbre, Argentina. Para la categoría “DAMAS Elite” la distancia es 57 Km y '
        'cupo de 100 participantes, mientras que para “HOMBRES Master” 82 km y cupo de 450 participantes. Cada carrera otorga <mark>puntaje oficial '
        'para cada posición en cada categoría</mark>. Continuando con el ejemplo “Río Pinto 2020”, en categoría “DAMAS Elite” otorga 10 puntos al '
        'primero, 5 al segundo y 3 al tercero. Para “HOMBRES Master” sólo otorga 20 puntos al primero.',
        'Para cada carrera en la que participa un ciclista, se necesita saber el tiempo total en que la realizó, en qué posición terminó y cuántos '
        'puntos sumó.',
        'Cada categoría tiene un nombre, una distancia mínima y una máxima permitida, género, edad mínima y máxima permitida. Eso debe respetarse en '
        'cualquier edición.',
        'Los ciclistas se identifican por su <mark>número de pasaporte, que es único por cada país</mark>. Es importante saber nombres, apellido, país '
        'de origen, altura y peso actual con fecha de última medición (no hace falta historial). Se desea conocer el <mark>historial de a que '
        'categoría perteneció</mark> y pertenece actualmente. Por último, quién es su entrenador actual, de los entrenadores se tiene los mismos '
        'datos que los atletas.')) + '</div>')
    h += nfs(nf('PAISES', 'PK:id_pais', 'nombre'),
             nf('CIUDADES', 'PK:id_ciudad', 'nombre', 'id_pais:FK'),
             nf('NIVELES_COMPLEJIDAD', 'PK:id_nivel', 'descripcion'),
             nf('GENEROS', 'PK:id_genero', 'descripcion'),
             nf('CATEGORIAS', 'PK:id_categoria', 'nombre', 'distancia_min', 'distancia_max', 'id_genero:FK', 'edad_min', 'edad_max'),
             nf('CARRERAS', 'PK:id_carrera', 'titulo', 'id_ciudad:FK', 'fecha', 'id_nivel:FK'),
             nf('CATEGORIAS_CARRERAS', 'PK:id_carrera:FK', 'PK:id_categoria:FK', 'distancia', 'cupo'),
             nf('PUNTAJES', 'PK:id_carrera:FK', 'PK:id_categoria:FK', 'PK:posicion', 'puntos'),
             nf('PERSONAS', 'PK:id_pais:FK', 'PK:nro_pasaporte', 'nombres', 'apellido', 'altura', 'peso', 'fecha_ult_medicion',
                'id_pais_entrenador:FK', 'pasaporte_entrenador:FK'),
             nf('CATEGORIAS_CICLISTAS', 'PK:id_pais:FK', 'PK:nro_pasaporte:FK', 'PK:id_categoria:FK', 'PK:fecha_desde', 'fecha_hasta'),
             nf('PARTICIPACIONES', 'PK:id_carrera:FK', 'PK:id_pais:FK', 'PK:nro_pasaporte:FK', 'id_categoria:FK', 'tiempo_total', 'posicion'))
    h += mano('• Pasaporte único por país → PK (país, pasaporte). Ciclistas y entrenadores tienen los mismos datos: una sola tabla con auto referencia.',
              '• Los puntos que suma salen de PUNTAJES con (carrera, categoría, posición): guardarlos en PARTICIPACIONES rompe la 3FN.',
              '• Categoría actual = la de fecha_hasta nula en CATEGORIAS_CICLISTAS.')
    h += seccion('Sección SQL (50%):', SQL_C, negro=False)
    h += grilla([('CELULARES', ['PK:Modelo', '[Marca:FK', 'CodSegmento:FK', 'Precio', 'FechaLanzamiento']),
                 ('ACCESORIOxCELULAR', ['PK:Modelo:FK', '[Marca:|', '[Cod_Accesorio:FK', 'Destacado (S/N)']),
                 ('VENDEDORES', ['PK:Legajo', 'Nombre', 'Apellido', 'FechaNac']),
                 ('VENTAS', ['PK:NroTicket', 'Modelo:FK', 'Marca:|', 'CodForm_Pago:FK', 'LegVend:FK', 'Fecha'])],
                [('MARCAS', ['PK:Cod', 'Nombre']), ('FORMAS_PAGO', ['PK:Cod', 'Descrip']), ('ACCESORIOS', ['PK:Cod', 'Nombre', 'Precio']),
                 ('SEGMENTOS', ['PK:Cod', 'Descrip'])])
    h += punto(1, '<b>15%</b>', 'Mostrar la descripción de cada segmento de celulares y el nombre de la <mark>marca de celular más vendida para cada '
               'segmento</mark> durante el último trimestre del año pasado..', sql('''
SELECT S.Descrip, M.Nombre
FROM SEGMENTOS S JOIN CELULARES C ON C.CodSegmento = S.Cod
     JOIN VENTAS V ON V.Modelo = C.Modelo AND V.Marca = C.Marca
     JOIN MARCAS M ON M.Cod = C.Marca
WHERE YEAR(V.Fecha) = YEAR(GETDATE()) - 1 AND MONTH(V.Fecha) BETWEEN 10 AND 12
GROUP BY S.Cod, S.Descrip, M.Cod, M.Nombre
HAVING COUNT(*) >= ALL (SELECT COUNT(*)
                        FROM CELULARES C2 JOIN VENTAS V2 ON V2.Modelo = C2.Modelo
                                                        AND V2.Marca = C2.Marca
                        WHERE C2.CodSegmento = S.Cod
                          AND YEAR(V2.Fecha) = YEAR(GETDATE()) - 1
                          AND MONTH(V2.Fecha) BETWEEN 10 AND 12
                        GROUP BY C2.Marca)'''))
    h += punto(2, '<b>10%</b>', 'Listar apellido y nombre de los vendedores que vendieron con la forma de pago “Ahora 12” durante diciembre del año '
               'pasado, pero <mark>no vendieron en \'Efectivo\'</mark> en el mismo período. Ordenar alfabéticamente por apellido y nombre.', sql('''
SELECT VE.Apellido, VE.Nombre
FROM VENDEDORES VE
WHERE VE.Legajo IN (SELECT V.LegVend
                    FROM VENTAS V JOIN FORMAS_PAGO F ON F.Cod = V.CodForm_Pago
                    WHERE F.Descrip = 'Ahora 12'
                      AND YEAR(V.Fecha) = YEAR(GETDATE()) - 1 AND MONTH(V.Fecha) = 12)
  AND VE.Legajo NOT IN (SELECT V.LegVend
                        FROM VENTAS V JOIN FORMAS_PAGO F ON F.Cod = V.CodForm_Pago
                        WHERE F.Descrip = 'Efectivo'
                          AND YEAR(V.Fecha) = YEAR(GETDATE()) - 1 AND MONTH(V.Fecha) = 12)
ORDER BY VE.Apellido, VE.Nombre'''))
    h += punto(3, '<b>10%</b>', 'Mostrar legajo, nombre, apellido, mes y cantidad de ventas de cada vendedor por mes durante el año 2018. Considerar '
               'sólo los celulares de la marca ‘Apple’, con <mark>más de 20 ventas por vendedor por mes</mark>. Ordenar por cantidad de ventas de '
               'mayor a menor.', sql('''
SELECT VE.Legajo, VE.Nombre, VE.Apellido, MONTH(V.Fecha) AS Mes, COUNT(*) AS Ventas
FROM VENDEDORES VE JOIN VENTAS V ON V.LegVend = VE.Legajo
     JOIN MARCAS M ON M.Cod = V.Marca
WHERE YEAR(V.Fecha) = 2018 AND M.Nombre = 'Apple'
GROUP BY VE.Legajo, VE.Nombre, VE.Apellido, MONTH(V.Fecha)
HAVING COUNT(*) > 20
ORDER BY 5 DESC'''))
    h += punto(4, '<b>5%</b>', 'Listar el modelo de los celulares de la marca “Samsung” y nombre de todos sus accesorios que sean <mark>destacados</mark>, '
               'con fecha de lanzamiento al mercado en el presente año y segmento “smartphone”.', sql('''
SELECT C.Modelo, A.Nombre
FROM CELULARES C JOIN MARCAS M ON M.Cod = C.Marca
     JOIN SEGMENTOS S ON S.Cod = C.CodSegmento
     JOIN ACCESORIOxCELULAR AC ON AC.Modelo = C.Modelo AND AC.Marca = C.Marca
     JOIN ACCESORIOS A ON A.Cod = AC.Cod_Accesorio
WHERE M.Nombre = 'Samsung'
  AND S.Descrip = 'smartphone'
  AND AC.Destacado = 'S'
  AND YEAR(C.FechaLanzamiento) = YEAR(GETDATE())'''))
    h += punto(5, '<b>5%</b>', 'Mostrar código, nombre y precio de los accesorios que contengan la palabra “auricular” en el nombre y cuyo precio esté '
               'comprendido en un rango de 999 y 3500 pesos <mark>inclusive</mark>.', sql('''
SELECT Cod, Nombre, Precio
FROM ACCESORIOS
WHERE Nombre LIKE '%auricular%'
  AND Precio BETWEEN 999 AND 3500'''))
    h += punto(6, '<b>5%</b>', '<ol type="a" class="ab"><li>Crear la tabla ACCESORIOxCELULAR, teniendo en cuenta que destacado puede asumir '
               '<mark>solo los valores \'S\' o \'N\'</mark> y que el código de accesorio siempre se debe conocer.' + sql('''
CREATE TABLE ACCESORIOxCELULAR (
  Modelo         VARCHAR(30) NOT NULL,
  Marca          INT NOT NULL,
  Cod_Accesorio  INT NOT NULL,
  Destacado      CHAR(1),
  CONSTRAINT pk_axc PRIMARY KEY (Modelo, Marca, Cod_Accesorio),
  CONSTRAINT fk_axc_celulares FOREIGN KEY (Modelo, Marca) REFERENCES CELULARES (Modelo, Marca),
  CONSTRAINT fk_axc_accesorios FOREIGN KEY (Cod_Accesorio) REFERENCES ACCESORIOS (Cod),
  CONSTRAINT ck_axc_destacado CHECK (Destacado IN ('S', 'N'))
)''') + '</li><li>Incrementar en un 35% el precio de los celulares del código de segmento 3 <mark>o</mark> cuando su costo actual sea menor a 8000.'
               + sql('''
UPDATE CELULARES
SET Precio = Precio * 1.35
WHERE CodSegmento = 3 OR Precio < 8000''') + '</li></ol>')
    h += AVISO + distribucion() + pie('2019')
    return h + '</div>'


# ───────────────────────── 04/02/2021 · El naftero ─────────────────────────
def final_2021():
    h = cab('04/02/2021')
    h += seccion('Sección Normalización (50%):', PRES.format(letras='letras mayúsculas', la=''))
    h += ('<div class="enun cal"><p class="tt">Transporte “El naftero”</p>' + ''.join(f'<p>{p}</p>' for p in (
        'Se necesita que una empresa transportadora de combustibles implemente un sistema para controlar sus gestiones. Se le pide desarrollar la '
        'estructura de datos normalizada a 3FN, contemplando las siguientes características:',
        'De los camiones con que se realiza el reparto se conoce patente, modelo, marca, fecha de inicio de actividad, los choferes que lo manejan '
        '(varios) y la distribución del tanque de combustibles.',
        'Un tanque puede estar dividido en <mark>varios compartimentos</mark> donde cada uno tiene un volumen de capacidad y un tipo de combustible '
        'autorizado. Por ejemplo, un camión tiene un tanque de 4 compartimentos: el 1º tiene 4000 litros de nafta súper, el 2º 8000 litros de gas '
        'oíl, el 3º tiene 4000 litros de nafta premium y el 4º tiene 1000 litros de querosén). Cada camión puede poseer una distribución de '
        'compartimentos igual o distinta en su tanque del resto de los camiones.',
        'De los choferes se cuenta con CUIL, apellido y nombre, edad, fecha de inicio de actividad, domicilio (calle, número de la calle, barrio, '
        'ciudad), <mark>teléfonos y tipo de cada uno de ellos</mark> (“propio”, “laboral”, “familiar”, “vecino”).',
        'Cuando un camión sale a entregar combustible lleva una guía (documento de trabajo). La guía tiene un número único, fecha de trabajo, '
        'choferes, orden y nómina de clientes que se surtirá junto a la cantidad y tipo de combustible a descargar en cada cliente.',
        'A cada cliente se le extiende una factura por cada suministro realizado con los siguientes datos: fecha, número de factura, número de '
        'cliente, número de guía, cantidad real de combustible descargado y total facturado.',
        'Se desea tener registrado el <mark>precio unitario de cada combustible a lo largo del tiempo</mark>.')) + '</div>')
    h += nfs(nf('MARCAS', 'PK:id_marca', 'nombre'),
             nf('MODELOS', 'PK:id_modelo', 'nombre', 'id_marca:FK'),
             nf('CAMIONES', 'PK:patente', 'id_modelo:FK', 'fecha_inicio_actividad'),
             nf('TIPOS_COMBUSTIBLE', 'PK:id_combustible', 'descripcion'),
             nf('COMPARTIMENTOS', 'PK:patente:FK', 'PK:nro_compartimento', 'capacidad_litros', 'id_combustible:FK'),
             nf('CIUDADES', 'PK:id_ciudad', 'nombre'),
             nf('BARRIOS', 'PK:id_barrio', 'nombre', 'id_ciudad:FK'),
             nf('CHOFERES', 'PK:cuil', 'apellido', 'nombre', 'edad', 'fecha_inicio_actividad', 'calle', 'numero', 'id_barrio:FK'),
             nf('TIPOS_TELEFONO', 'PK:id_tipo_tel', 'descripcion'),
             nf('TELEFONOS_CHOFERES', 'PK:cuil:FK', 'PK:telefono', 'id_tipo_tel:FK'),
             nf('CHOFERES_CAMIONES', 'PK:patente:FK', 'PK:cuil:FK'),
             nf('CLIENTES', 'PK:nro_cliente', 'nombre'),
             nf('GUIAS', 'PK:nro_guia', 'fecha_trabajo', 'patente:FK'),
             nf('CHOFERES_GUIAS', 'PK:nro_guia:FK', 'PK:cuil:FK'),
             nf('GUIAS_CLIENTES', 'PK:nro_guia:FK', 'PK:nro_cliente:FK', 'orden'),
             nf('DESCARGAS', 'PK:nro_guia:FK', 'PK:nro_cliente:FK', 'PK:id_combustible:FK', 'cantidad'),
             nf('FACTURAS', 'PK:nro_factura', 'fecha', 'nro_guia:FK', 'nro_cliente:FK', 'id_combustible:FK', 'cantidad_real', 'total'),
             nf('PRECIOS_COMBUSTIBLE', 'PK:id_combustible:FK', 'PK:fecha_desde', 'precio_unitario'))
    h += mano('• El compartimento se numera dentro de cada camión → PK (patente, nro).',
              '• El orden depende solo de (guía, cliente): va en GUIAS_CLIENTES; la cantidad por combustible, en DESCARGAS. '
              'La factura apunta al suministro (FK a DESCARGAS).',
              '• Historial de precios → la fecha entra en la PK.')
    h += seccion('Sección SQL (50%):', SQL_C)
    h += grilla([('ESTUDIANTES', ['PK:legajo', 'apellido', 'nombres', 'id_carrera:FK']),
                 ('MATERIAS_X_CARRERAS', ['PK:id_carrera:FK', '[id_materia:FK', 'año', 'semestre']),
                 ('MATERIAS_INSCRIPTAS_CURSAR', ['PK:legajo:FK', '[id_carrera:FK', '[id_materia:|', '[fecha_inscripcion', 'fecha_estado',
                                                 'estado_materia:FK'])],
                [('EXAMENES_FINALES', ['PK:legajo:FK', '[id_carrera:FK', '[id_materia:|', '[fecha_examen', 'nota_examen', 'ausente']),
                 ('MATERIAS', ['PK:id_materia', 'nombre_materia']),
                 ('ESTADOS_MATERIAS_CURSAR', ['PK:id_estado_materia', 'nombre_destado'])],
                [('CARRERAS', ['PK:id_carrera', 'nombre_carrera'])])
    h += punto(1, '<b>15%</b>', 'Mostrar nombre de la carrera, nombre de la materia y cantidad de estudiantes que no aprobaron el examen final del mes '
               'de diciembre del año anterior, sólo para la <mark>materia que más cantidad de estudiantes reprobados tiene</mark>. Se aprueba con nota '
               '6 o superior.', sql('''
SELECT C.nombre_carrera, M.nombre_materia, COUNT(DISTINCT E.legajo) AS reprobados
FROM EXAMENES_FINALES E JOIN CARRERAS C ON C.id_carrera = E.id_carrera
     JOIN MATERIAS M ON M.id_materia = E.id_materia
WHERE E.nota_examen < 6
  AND YEAR(E.fecha_examen) = YEAR(GETDATE()) - 1 AND MONTH(E.fecha_examen) = 12
GROUP BY C.id_carrera, C.nombre_carrera, M.id_materia, M.nombre_materia
HAVING COUNT(DISTINCT E.legajo) >= ALL
       (SELECT COUNT(DISTINCT E2.legajo)
        FROM EXAMENES_FINALES E2
        WHERE E2.nota_examen < 6
          AND YEAR(E2.fecha_examen) = YEAR(GETDATE()) - 1 AND MONTH(E2.fecha_examen) = 12
        GROUP BY E2.id_carrera, E2.id_materia)'''))
    h += punto(2, '<b>10%</b>', 'Mostrar todos los datos de los estudiantes que se inscribieron a cursar la materia “Gestión de Datos” de la carrera '
               '“Ingeniería en Sistemas de Información”, para el corriente año, que <mark>nunca se inscribieron</mark> en la materia “Comunicaciones” '
               'de la misma carrera.', sql('''
SELECT ES.*
FROM ESTUDIANTES ES
WHERE ES.legajo IN (SELECT I.legajo
                    FROM MATERIAS_INSCRIPTAS_CURSAR I JOIN MATERIAS M ON M.id_materia = I.id_materia
                         JOIN CARRERAS C ON C.id_carrera = I.id_carrera
                    WHERE M.nombre_materia = 'Gestión de Datos'
                      AND C.nombre_carrera = 'Ingeniería en Sistemas de Información'
                      AND YEAR(I.fecha_inscripcion) = YEAR(GETDATE()))
  AND ES.legajo NOT IN (SELECT I.legajo
                    FROM MATERIAS_INSCRIPTAS_CURSAR I JOIN MATERIAS M ON M.id_materia = I.id_materia
                         JOIN CARRERAS C ON C.id_carrera = I.id_carrera
                    WHERE M.nombre_materia = 'Comunicaciones'
                      AND C.nombre_carrera = 'Ingeniería en Sistemas de Información')'''))
    h += punto(3, '<b>5%</b>', '<ol type="a" class="ab"><li>Actualizar el valor de nota examen a 7, en la tabla Examenes_Finales, para el legajo 56698, '
               'carrera con id 15 y materia con id 200, para las fechas de examen del día de hoy.' + sql('''
UPDATE EXAMENES_FINALES
SET nota_examen = 7
WHERE legajo = 56698 AND id_carrera = 15 AND id_materia = 200
  AND CAST(fecha_examen AS DATE) = CAST(GETDATE() AS DATE)''') +
               '</li><li>Crear la tabla Examenes_Finales considerando que la fecha_examen debe ser <mark>anterior o igual a la fecha de hoy</mark>, la '
               'nota_examen <mark>no puede ser nula</mark> y ausente solo debe permitir <mark>“S” o “N”</mark>.' + sql('''
CREATE TABLE EXAMENES_FINALES (
  legajo        INT NOT NULL,
  id_carrera    INT NOT NULL,
  id_materia    INT NOT NULL,
  fecha_examen  DATE NOT NULL,
  nota_examen   INT NOT NULL,
  ausente       CHAR(1),
  CONSTRAINT pk_examenes PRIMARY KEY (legajo, id_carrera, id_materia, fecha_examen),
  CONSTRAINT fk_ex_estudiantes FOREIGN KEY (legajo) REFERENCES ESTUDIANTES (legajo),
  CONSTRAINT fk_ex_mxc FOREIGN KEY (id_carrera, id_materia)
             REFERENCES MATERIAS_X_CARRERAS (id_carrera, id_materia),
  CONSTRAINT ck_ex_fecha CHECK (fecha_examen <= GETDATE()),
  CONSTRAINT ck_ex_ausente CHECK (ausente IN ('S', 'N'))
)''') + '</li></ol>')
    h += punto(4, '<b>5%</b>', 'Listar todos los datos del examen final cuya fecha_examen esté entre 1/1/2019 y 1/3/2019 inclusive <mark>o</mark> '
               '1/6/2019 y 15/6/2019 inclusive, para los exámenes de la carrera con id 1, 2 o 3, cuya nota sea igual o superior a 8. Ordenar por '
               'legajo en forma descendente.', sql('''
SELECT *
FROM EXAMENES_FINALES
WHERE (fecha_examen BETWEEN '2019-01-01' AND '2019-03-01'
       OR fecha_examen BETWEEN '2019-06-01' AND '2019-06-15')
  AND id_carrera IN (1, 2, 3)
  AND nota_examen >= 8
ORDER BY legajo DESC'''))
    h += punto(5, '<b>5%</b>', 'Mostrar todos los datos de los estudiantes, nombre de la carrera y nombre de las materias a las que se inscribieron '
               'durante el presente año.', sql('''
SELECT ES.*, C.nombre_carrera, M.nombre_materia
FROM ESTUDIANTES ES JOIN MATERIAS_INSCRIPTAS_CURSAR I ON I.legajo = ES.legajo
     JOIN CARRERAS C ON C.id_carrera = I.id_carrera
     JOIN MATERIAS M ON M.id_materia = I.id_materia
WHERE YEAR(I.fecha_inscripcion) = YEAR(GETDATE())'''))
    h += punto(6, '<b>10%</b>', 'Listar legajo, apellido y nombre de los estudiantes, el año de cursado y la cantidad de materias cursadas para cada '
               'año. Considerar alumnos que cursaron a partir del año 2015, <mark>al menos 5 materias por año</mark>. Ordenar por legajo ascendente y '
               'año descendente.', sql('''
SELECT ES.legajo, ES.apellido, ES.nombres, YEAR(I.fecha_inscripcion) AS anio,
       COUNT(DISTINCT I.id_materia) AS materias
FROM ESTUDIANTES ES JOIN MATERIAS_INSCRIPTAS_CURSAR I ON I.legajo = ES.legajo
WHERE YEAR(I.fecha_inscripcion) >= 2015
GROUP BY ES.legajo, ES.apellido, ES.nombres, YEAR(I.fecha_inscripcion)
HAVING COUNT(DISTINCT I.id_materia) >= 5
ORDER BY ES.legajo ASC, 4 DESC'''))
    h += AVISO + distribucion(' No incluir la declaración de clave primaria y claves foráneas significa pérdida de puntos.') + pie('2020')
    return h + '</div>'


# ───────────────────────── ciclo 2024 · festivales ─────────────────────────
def final_festivales():
    h = cab('……/……/……')
    h += seccion('Sección Normalización (50%):', PRES.format(letras='letra mayúscula', la='la '), negro=False)
    h += ('<div class="enun ari">' + ''.join(f'<p class="s">{p}</p>' for p in (
        'Una empresa dedicada a la organización de eventos musicales (Festivales) necesita una base de datos para gestionar la información de sus '
        'eventos, artistas, escenarios y venta de entradas.',
        'La empresa coordina varios eventos al año, los eventos se caracterizan por un <mark>identificador único por año</mark>, nombre del evento, '
        'fecha y hora de inicio y de fin. Un evento se lleva a cabo en una única locación, de las cuales se debe registrar una identificación, por '
        'un nombre único, y se registra su descripción, capacidad, dirección, ciudad y país.',
        'Cada Locación cuenta con uno o más escenarios, identificados por un <mark>número correlativo por Locación</mark>, además cuentan con un nombre.',
        'Los artistas se identifican por su nombre artístico, se debe tener el género musical principal, país de origen y saber si actúan como '
        'banda o como solistas (Si/No).',
        'Para poder armar la grilla de horarios y presentaciones es necesario poder saber los días y horarios en que cada artista se presentará, '
        'como así también en qué escenario lo hará. Por ejemplo: En el Evento Cosquín Rock, a realizarse en el aeródromo de Santa María de Punilla, '
        'la banda Ciro y Los Persas el día 25 de Agosto, a las 16:00 hs. en el escenario 2 – Rock alternativo.',
        'Las entradas para los eventos se venden con un código QR, que identifica a cada entrada, incluyendo información sobre el tipo de entrada '
        '(general, VIP, campo, etc.), precio y fecha de validez (desde y hasta). Las entradas son nominales, es decir que cada una está asociada a '
        'una sola persona con número y tipo de documento, nombre, apellido, dirección y medio de pago (tarjeta de crédito o débito, marca de '
        'tarjeta y número de tarjeta).',
        'Para poder coordinar el evento la empresa cuenta con empleados, de los cuales se registra: número de legajo, nombre, apellido, fecha de '
        'nacimiento, quien es su jefe (otro empleado) y el <mark>Rol que cumple en el evento</mark>. Los roles pueden ser generales, es decir que '
        'son para la realización del evento en general o específicos para algún escenario determinado, como por ejemplo los preparadores de '
        'instrumentos que están destinados a escenarios específicos (pueden ser más de un escenario), en ese caso hay que registrar a qué '
        'escenarios está destinado el empleado durante el evento.')) + '</div>')
    h += nfs(nf('PAISES', 'PK:id_pais', 'nombre'),
             nf('CIUDADES', 'PK:id_ciudad', 'nombre', 'id_pais:FK'),
             nf('LOCACIONES', 'PK:id_locacion', 'nombre', 'descripcion', 'capacidad', 'direccion', 'id_ciudad:FK'),
             nf('ESCENARIOS', 'PK:id_locacion:FK', 'PK:nro_escenario', 'nombre'),
             nf('EVENTOS', 'PK:anio', 'PK:nro_evento', 'nombre', 'fecha_hora_inicio', 'fecha_hora_fin', 'id_locacion:FK'),
             nf('GENEROS_MUSICALES', 'PK:id_genero', 'descripcion'),
             nf('ARTISTAS', 'PK:nombre_artistico', 'id_genero:FK', 'id_pais:FK', 'es_banda'),
             nf('PRESENTACIONES', 'PK:anio:FK', 'PK:nro_evento:FK', 'PK:nombre_artistico:FK', 'PK:fecha_hora', 'id_locacion:FK', 'nro_escenario:FK'),
             nf('TIPOS_ENTRADA', 'PK:id_tipo_entrada', 'descripcion'),
             nf('TIPOS_DOCUMENTO', 'PK:id_tipo_doc', 'descripcion'),
             nf('ESPECTADORES', 'PK:id_tipo_doc:FK', 'PK:nro_doc', 'nombre', 'apellido', 'direccion'),
             nf('MEDIOS_PAGO', 'PK:id_medio', 'descripcion'),
             nf('MARCAS_TARJETA', 'PK:id_marca', 'nombre'),
             nf('ENTRADAS', 'PK:codigo_qr', 'anio:FK', 'nro_evento:FK', 'id_tipo_entrada:FK', 'precio', 'valida_desde', 'valida_hasta',
                'id_tipo_doc:FK', 'nro_doc:FK', 'id_medio:FK', 'id_marca:FK', 'nro_tarjeta'),
             nf('ROLES', 'PK:id_rol', 'descripcion', 'es_general'),
             nf('EMPLEADOS', 'PK:legajo', 'nombre', 'apellido', 'fecha_nacimiento', 'legajo_jefe:FK'),
             nf('EMPLEADOS_EVENTOS', 'PK:legajo:FK', 'PK:anio:FK', 'PK:nro_evento:FK', 'id_rol:FK'),
             nf('EMPLEADOS_ESCENARIOS', 'PK:legajo:FK', 'PK:anio:FK', 'PK:nro_evento:FK', 'PK:id_locacion:FK', 'PK:nro_escenario:FK'))
    h += mano('• Identificador por año → PK (año, nro). Escenario correlativo por locación → PK (locación, nro).',
              '• El rol es por evento (EMPLEADOS_EVENTOS); si es específico, los escenarios van en EMPLEADOS_ESCENARIOS.',
              '• La entrada es nominal: el espectador (tipo y nro de documento) es FK; sus datos no se repiten en cada entrada.')
    h += seccion('Sección SQL (50%):', 'Escribir las sentencias SQL, teniendo en cuenta las siguientes tablas:', negro=False)
    h += grilla([('FACTURAS', ['PK:nro_factura', '[tipo_factura:FK', 'fecha', 'nro_cliente:FK', 'legajo_empleado:FK']),
                 ('DETALLES_FACTURAS', ['PK:nro_factura:FK', '[tipo_factura:|', '[id_producto:FK', 'cantidad', 'precio_unitario']),
                 ('PRODUCTOS', ['PK:id_producto', 'descripcion', 'precio_lista', 'tipos_producto:FK']),
                 ('EMPLEADOS', ['PK:legajo_empleado', 'apellido', 'nombre', 'calle', 'nro_calle', 'id_barrio', 'legajo_jefe:FK'])],
                [('TIPOS_FACTURAS', ['PK:id_tipo_factura', 'nombre_tipo_factura']),
                 ('FORMA_PAGOS_FACTURAS', ['PK:nro_factura:FK', '[tipo_factura:|', '[id_forma_pago:FK', 'cantidad', 'monto', 'fecha_forma_pago']),
                 ('CLIENTES', ['PK:nro_cliente', 'apellido', 'nombre', 'calle', 'nro_calle', 'id_barrio:FK']),
                 ('TIPOS_PRODUCTOS', ['PK:id_tipo_producto', 'nombre_tipo_producto'])],
                [('FORMAS_PAGO', ['PK:id_forma_pago', 'nombre_forma_pago'])])
    h += punto(1, '<b>15%</b>', 'Mostrar el nombre del o de los <mark>productos más vendidos</mark> en lo que va del mes actual. Mostrar el resultado en '
               'forma alfabéticamente inversa.', sql('''
SELECT P.descripcion
FROM PRODUCTOS P JOIN DETALLES_FACTURAS D ON D.id_producto = P.id_producto
     JOIN FACTURAS F ON F.nro_factura = D.nro_factura AND F.tipo_factura = D.tipo_factura
WHERE YEAR(F.fecha) = YEAR(GETDATE()) AND MONTH(F.fecha) = MONTH(GETDATE())
GROUP BY P.id_producto, P.descripcion
HAVING SUM(D.cantidad) >= ALL (SELECT SUM(D2.cantidad)
                               FROM DETALLES_FACTURAS D2 JOIN FACTURAS F2
                                    ON F2.nro_factura = D2.nro_factura
                                   AND F2.tipo_factura = D2.tipo_factura
                               WHERE YEAR(F2.fecha) = YEAR(GETDATE())
                                 AND MONTH(F2.fecha) = MONTH(GETDATE())
                               GROUP BY D2.id_producto)
ORDER BY P.descripcion DESC'''))
    h += punto(2, '<b>10%</b>', 'Mostrar todos los datos de las facturas, incluyendo el importe total, de aquellas facturas que fueron realizadas en el '
               'primer trimestre del presente año, cuyo <mark>importe total supere los $500.000</mark>.', sql('''
SELECT F.nro_factura, F.tipo_factura, F.fecha, F.nro_cliente, F.legajo_empleado,
       SUM(D.cantidad * D.precio_unitario) AS importe_total
FROM FACTURAS F JOIN DETALLES_FACTURAS D ON D.nro_factura = F.nro_factura
                                        AND D.tipo_factura = F.tipo_factura
WHERE YEAR(F.fecha) = YEAR(GETDATE()) AND MONTH(F.fecha) BETWEEN 1 AND 3
GROUP BY F.nro_factura, F.tipo_factura, F.fecha, F.nro_cliente, F.legajo_empleado
HAVING SUM(D.cantidad * D.precio_unitario) > 500000'''))
    h += punto(3, '<b>5%</b>', 'Obtener todos los datos de los productos de los que <mark>se desconoce su precio o que su precio es menor a 1000</mark> y '
               'cuya descripción termine con la palabra “repuesto” en minúscula.', sql('''
SELECT *
FROM PRODUCTOS
WHERE (precio_lista IS NULL OR precio_lista < 1000)
  AND descripcion LIKE '%repuesto\''''))
    h += punto(4, '<b>5%</b>', 'Mostrar apellido y nombre del cliente, apellido y nombre del vendedor y nombre de las formas de pago usadas en las '
               'facturas del <mark>mes pasado</mark>.', sql('''
SELECT C.apellido, C.nombre, E.apellido AS ape_vendedor, E.nombre AS nom_vendedor,
       FP.nombre_forma_pago
FROM FACTURAS F JOIN CLIENTES C ON C.nro_cliente = F.nro_cliente
     JOIN EMPLEADOS E ON E.legajo_empleado = F.legajo_empleado
     JOIN FORMA_PAGOS_FACTURAS X ON X.nro_factura = F.nro_factura
                                AND X.tipo_factura = F.tipo_factura
     JOIN FORMAS_PAGO FP ON FP.id_forma_pago = X.id_forma_pago
WHERE YEAR(F.fecha) = YEAR(DATEADD(MONTH, -1, GETDATE()))
  AND MONTH(F.fecha) = MONTH(DATEADD(MONTH, -1, GETDATE()))'''))
    h += punto(5, '<b>10%</b>', 'Mostrar el identificador, descripción y precio de los productos que fueron vendidos en el presente año con alguna de '
               'las siguientes formas de pago: “Contado” o “Tarjeta” pero <mark>no fueron vendidos el año pasado</mark> con la forma de pago '
               '“Tarjeta”.', sql('''
SELECT P.id_producto, P.descripcion, P.precio_lista
FROM PRODUCTOS P
WHERE P.id_producto IN
      (SELECT D.id_producto
       FROM DETALLES_FACTURAS D
            JOIN FORMA_PAGOS_FACTURAS X ON X.nro_factura = D.nro_factura
                                       AND X.tipo_factura = D.tipo_factura
            JOIN FORMAS_PAGO FP ON FP.id_forma_pago = X.id_forma_pago
            JOIN FACTURAS F ON F.nro_factura = D.nro_factura AND F.tipo_factura = D.tipo_factura
       WHERE YEAR(F.fecha) = YEAR(GETDATE())
         AND FP.nombre_forma_pago IN ('Contado', 'Tarjeta'))
  AND P.id_producto NOT IN
      (SELECT D.id_producto
       FROM DETALLES_FACTURAS D
            JOIN FORMA_PAGOS_FACTURAS X ON X.nro_factura = D.nro_factura
                                       AND X.tipo_factura = D.tipo_factura
            JOIN FORMAS_PAGO FP ON FP.id_forma_pago = X.id_forma_pago
            JOIN FACTURAS F ON F.nro_factura = D.nro_factura AND F.tipo_factura = D.tipo_factura
       WHERE YEAR(F.fecha) = YEAR(GETDATE()) - 1
         AND FP.nombre_forma_pago = 'Tarjeta')'''))
    h += punto(6, '<b>5%</b>', 'Crear la Tabla DETALLES_FACTURAS, asegurando que la cantidad y precio unitario <mark>nunca puedan ser 0 ni '
               'desconocidos</mark>. (Asumir que las tablas FACTURAS y PRODUCTOS ya se encuentran creadas).', sql('''
CREATE TABLE DETALLES_FACTURAS (
  nro_factura      INT NOT NULL,
  tipo_factura     INT NOT NULL,
  id_producto      INT NOT NULL,
  cantidad         INT NOT NULL,
  precio_unitario  DECIMAL(12,2) NOT NULL,
  CONSTRAINT pk_detalles PRIMARY KEY (nro_factura, tipo_factura, id_producto),
  CONSTRAINT fk_det_facturas FOREIGN KEY (nro_factura, tipo_factura)
             REFERENCES FACTURAS (nro_factura, tipo_factura),
  CONSTRAINT fk_det_productos FOREIGN KEY (id_producto) REFERENCES PRODUCTOS (id_producto),
  CONSTRAINT ck_det_cantidad CHECK (cantidad > 0),
  CONSTRAINT ck_det_precio CHECK (precio_unitario > 0)
)'''))
    h += pie('2024')
    return h + '</div>'


# ───────────────────────── taller de chapa y pintura ─────────────────────────
def final_taller():
    h = cab('……/……/……')
    h += seccion('Sección Normalización:', PRES.format(letras='letra mayúscula', la='la '), negro=False)
    h += ('<div class="enun ari"><p class="tt">Taller de Chapa y Pintura</p>' + ''.join(f'<p>{p}</p>' for p in (
        'El taller de chapa y pintura realiza reparaciones y pintado de vehículos particulares y también a empresas. Para ello, lleva un registro de '
        'los clientes (particulares y empresas) a los que se identifica con su CUIL. Además, se registra nombre, domicilio (calle, número, barrio, '
        'ciudad y código postal), forma de pago (cuenta corriente, contado, etc.) y fecha de inicio como cliente. Los clientes pueden tener '
        'múltiples autos a los que se les realizan trabajos. De los autos se registran: patente, marca, modelo, año y color, además del cliente al '
        'que pertenece. Un vehículo pertenece a un solo cliente.',
        'De los empleados se lleva su legajo, CUIL, apellido y nombre, fecha de nacimiento y <mark>teléfonos</mark>. Cada empleado tiene un '
        'supervisor asignado y solo se necesita conocer al supervisor actual.',
        'A los autos se le puede realizar pintado de piezas y/o cambio de partes. Todas las tareas a realizar están definidas en una tabla de '
        'trabajos disponibles e incluyen un código identificador, la marca y modelo del vehículo, una descripción y el precio del mismo. Se desea '
        'llevar un <mark>histórico de los precios de las tareas</mark> a lo largo del tiempo. Además, se lleva un registro de repuestos a utilizar '
        'detallando: código de producto, marca y modelo del vehículo, año desde y año hasta, precio de costo, precio de venta y stock. A los '
        'clientes se les confeccionan presupuestos de trabajos, los cuales incluyen: un <mark>identificador secuencial por cliente</mark>, empleado '
        'que lo confeccionó, la fecha, la patente del vehículo, listado de tareas y repuestos a reemplazar.')) + '</div>')
    h += nfs(nf('FORMAS_PAGO', 'PK:id_forma_pago', 'descripcion'),
             nf('CIUDADES', 'PK:id_ciudad', 'nombre', 'codigo_postal'),
             nf('BARRIOS', 'PK:id_barrio', 'nombre', 'id_ciudad:FK'),
             nf('CLIENTES', 'PK:cuil', 'nombre', 'calle', 'numero', 'id_barrio:FK', 'id_forma_pago:FK', 'fecha_inicio'),
             nf('MARCAS', 'PK:id_marca', 'nombre'),
             nf('MODELOS', 'PK:id_marca:FK', 'PK:id_modelo', 'nombre'),
             nf('VEHICULOS', 'PK:patente', 'id_marca:FK', 'id_modelo:FK', 'anio', 'color', 'cuil:FK'),
             nf('EMPLEADOS', 'PK:legajo', 'cuil', 'apellido', 'nombre', 'fecha_nacimiento', 'legajo_supervisor:FK'),
             nf('TELEFONOS_EMPLEADOS', 'PK:legajo:FK', 'PK:telefono'),
             nf('TRABAJOS', 'PK:cod_trabajo', 'id_marca:FK', 'id_modelo:FK', 'descripcion'),
             nf('PRECIOS_TRABAJOS', 'PK:cod_trabajo:FK', 'PK:fecha_desde', 'precio'),
             nf('REPUESTOS', 'PK:cod_producto', 'id_marca:FK', 'id_modelo:FK', 'anio_desde', 'anio_hasta', 'precio_costo', 'precio_venta', 'stock'),
             nf('PRESUPUESTOS', 'PK:cuil:FK', 'PK:nro_presupuesto', 'legajo:FK', 'fecha', 'patente:FK'),
             nf('PRESUPUESTOS_TRABAJOS', 'PK:cuil:FK', 'PK:nro_presupuesto:FK', 'PK:cod_trabajo:FK'),
             nf('PRESUPUESTOS_REPUESTOS', 'PK:cuil:FK', 'PK:nro_presupuesto:FK', 'PK:cod_producto:FK', 'cantidad'))
    h += mano('• Secuencial por cliente → la PK del presupuesto lleva el CUIL; tareas y repuestos van en tablas de detalle.',
              '• Supervisor actual: auto referencia en EMPLEADOS (sin historial). Precio de las tareas con historial: fecha en la PK.')
    h += seccion('Sección SQL:', SQL_C, negro=False)
    h += '<div class="serif">' + grilla(
        [('CLIENTES', ['PK:Tipo_Doc', '[Nro_Doc', 'Apellido', 'Telefono', 'Calle', 'CalleNro', 'Fecha_Alta']),
         ('MATERIALES', ['PK:Cod_Material', 'Nombre', 'Unidad_Medida:FK']),
         ('DETALLE_FACTURA', ['PK:Tipo_Factura', '[Nro_Factura', '[Fecha_Lote:FK', 'Cantidad_Vendida']),
         ('TIPO_MATERIAL', ['PK:Cod_Tipo_Material', 'Descripcion'])],
        [('COMPOSICION', ['PK:Cod_Material_Compuesto:FK', '[Cod_Material_Componente:FK', 'Cantidad']),
         ('LOTE', ['PK:Fecha_Lote', 'Cod_Material:FK', 'Cantidad_Fabricada', 'Costo_Produccion', 'Precio_Venta']),
         ('FACTURA', ['PK:Tipo_Factura', '[Nro_Factura', 'Tipo_Doc:FK', 'Nro_Doc:|', 'Fecha_Fac']),
         ('UNIDADES', ['PK:Cod_Unidad', 'Descripcion'])]) + '</div>'
    h += punto(1, '<b>15%</b>', 'Mostrar para cada mes del 2023, el código de material, nombre del material y la cantidad total vendida del <mark>más '
               'vendido en ese mes</mark>.', sql('''
SELECT MONTH(F.Fecha_Fac) AS Mes, M.Cod_Material, M.Nombre, SUM(D.Cantidad_Vendida) AS Total
FROM FACTURA F JOIN DETALLE_FACTURA D ON D.Tipo_Factura = F.Tipo_Factura
                                     AND D.Nro_Factura = F.Nro_Factura
     JOIN LOTE L ON L.Fecha_Lote = D.Fecha_Lote
     JOIN MATERIALES M ON M.Cod_Material = L.Cod_Material
WHERE YEAR(F.Fecha_Fac) = 2023
GROUP BY MONTH(F.Fecha_Fac), M.Cod_Material, M.Nombre
HAVING SUM(D.Cantidad_Vendida) >= ALL
       (SELECT SUM(D2.Cantidad_Vendida)
        FROM FACTURA F2 JOIN DETALLE_FACTURA D2 ON D2.Tipo_Factura = F2.Tipo_Factura
                                               AND D2.Nro_Factura = F2.Nro_Factura
             JOIN LOTE L2 ON L2.Fecha_Lote = D2.Fecha_Lote
        WHERE YEAR(F2.Fecha_Fac) = 2023
          AND MONTH(F2.Fecha_Fac) = MONTH(F.Fecha_Fac)
        GROUP BY L2.Cod_Material)
ORDER BY 1'''))
    h += punto(2, '<b>5%</b>', '<ol type="a" class="ab"><li>Crear la tabla Factura, considerando que tipo y número de documento <mark>no pueden ser '
               'nulos</mark> y la fecha de la factura debe ser <mark>menor o igual a la fecha actual</mark>.' + sql('''
CREATE TABLE FACTURA (
  Tipo_Factura  CHAR(1) NOT NULL,
  Nro_Factura   INT NOT NULL,
  Tipo_Doc      INT NOT NULL,
  Nro_Doc       INT NOT NULL,
  Fecha_Fac     DATE,
  CONSTRAINT pk_factura PRIMARY KEY (Tipo_Factura, Nro_Factura),
  CONSTRAINT fk_factura_clientes FOREIGN KEY (Tipo_Doc, Nro_Doc)
             REFERENCES CLIENTES (Tipo_Doc, Nro_Doc),
  CONSTRAINT ck_factura_fecha CHECK (Fecha_Fac <= GETDATE())
)''') + '</li><li>Borrar todos los clientes (no tenga en cuenta restricciones de FK) con fecha de alta en el año 2024 y que el número de la calle '
               'esté entre 1000 y 2000 inclusive.' + sql('''
DELETE FROM CLIENTES
WHERE YEAR(Fecha_Alta) = 2024
  AND CalleNro BETWEEN 1000 AND 2000''') + '</li></ol>')
    h += punto(3, '<b>5%</b>', 'Listar código y nombre de material junto con la unidad de medida de todos los productos que <mark>contienen “des”</mark> '
               'en su nombre y que el código de unidad de medida sea (“A”, “B”, “K” o “M”).', sql('''
SELECT M.Cod_Material, M.Nombre, U.Descripcion AS Unidad
FROM MATERIALES M JOIN UNIDADES U ON U.Cod_Unidad = M.Unidad_Medida
WHERE M.Nombre LIKE '%des%'
  AND M.Unidad_Medida IN ('A', 'B', 'K', 'M')'''))
    h += punto(4, '<b>5%</b>', 'Listar todos los clientes (tipo y número de documento, apellido y teléfono), junto a la fecha de compra, número de lote, '
               'código de material y descripción del mismo, de las facturas del <mark>tipo “A” del año 2020</mark>. Ordenar por tipo y número de '
               'documento ascendente y fecha de compra descendente.', sql('''
SELECT C.Tipo_Doc, C.Nro_Doc, C.Apellido, C.Telefono, F.Fecha_Fac,
       D.Fecha_Lote, L.Cod_Material, M.Nombre
FROM CLIENTES C JOIN FACTURA F ON F.Tipo_Doc = C.Tipo_Doc AND F.Nro_Doc = C.Nro_Doc
     JOIN DETALLE_FACTURA D ON D.Tipo_Factura = F.Tipo_Factura
                           AND D.Nro_Factura = F.Nro_Factura
     JOIN LOTE L ON L.Fecha_Lote = D.Fecha_Lote
     JOIN MATERIALES M ON M.Cod_Material = L.Cod_Material
WHERE F.Tipo_Factura = 'A' AND YEAR(F.Fecha_Fac) = 2020
ORDER BY C.Tipo_Doc, C.Nro_Doc, F.Fecha_Fac DESC'''))
    h += punto(5, '<b>10%</b>', 'Mostrar el tipo y nro. de documento, apellido y fecha de alta de los clientes junto con la cantidad comprada de cada '
               'material en el año 2022 pero solo de aquellos productos del que se compraron <mark>en total más de 200 unidades</mark>.', sql('''
SELECT C.Tipo_Doc, C.Nro_Doc, C.Apellido, C.Fecha_Alta, L.Cod_Material,
       SUM(D.Cantidad_Vendida) AS Cantidad
FROM CLIENTES C JOIN FACTURA F ON F.Tipo_Doc = C.Tipo_Doc AND F.Nro_Doc = C.Nro_Doc
     JOIN DETALLE_FACTURA D ON D.Tipo_Factura = F.Tipo_Factura
                           AND D.Nro_Factura = F.Nro_Factura
     JOIN LOTE L ON L.Fecha_Lote = D.Fecha_Lote
WHERE YEAR(F.Fecha_Fac) = 2022
  AND L.Cod_Material IN (SELECT L2.Cod_Material
                         FROM FACTURA F2 JOIN DETALLE_FACTURA D2
                              ON D2.Tipo_Factura = F2.Tipo_Factura
                             AND D2.Nro_Factura = F2.Nro_Factura
                              JOIN LOTE L2 ON L2.Fecha_Lote = D2.Fecha_Lote
                         WHERE YEAR(F2.Fecha_Fac) = 2022
                         GROUP BY L2.Cod_Material
                         HAVING SUM(D2.Cantidad_Vendida) > 200)
GROUP BY C.Tipo_Doc, C.Nro_Doc, C.Apellido, C.Fecha_Alta, L.Cod_Material'''))
    h += punto(6, '<b>10%</b>', 'Mostrar el código, nombre y descripción de la unidad de medida de los materiales que <mark>son compuestos y que no se '
               'han vendido</mark> durante el año 2024. Listar ordenado por nombre en forma ascendente.', sql('''
SELECT M.Cod_Material, M.Nombre, U.Descripcion
FROM MATERIALES M JOIN UNIDADES U ON U.Cod_Unidad = M.Unidad_Medida
WHERE M.Cod_Material IN (SELECT Cod_Material_Compuesto FROM COMPOSICION)
  AND M.Cod_Material NOT IN (SELECT L.Cod_Material
                             FROM LOTE L JOIN DETALLE_FACTURA D ON D.Fecha_Lote = L.Fecha_Lote
                                  JOIN FACTURA F ON F.Tipo_Factura = D.Tipo_Factura
                                                AND F.Nro_Factura = D.Nro_Factura
                             WHERE YEAR(F.Fecha_Fac) = 2024)
ORDER BY M.Nombre ASC'''))
    h += '<div class="avisoS">En SQL debe utilizar funciones de un mismo producto en toda la resolución.</div>'
    return h + '</div>'


CSS_F = """
.bd .cabF { display: grid; grid-template-columns: 34% 33% 33%; align-items: center; }
.bd .cabF .tit { text-align: center; font-family: Arimo, Arial, sans-serif; font-weight: 700; font-size: 13.5pt; line-height: 1.25; }
.bd .cabF .datos { font-size: 10pt; line-height: 1.55; } .bd .cabF small { font-size: 8.6pt; }
.bd .notaF { border: .8pt solid #111; padding: 1pt 4pt; font-size: 8.6pt; width: 120pt; margin-bottom: 2pt; }
.bd .alus1 { font-family: Arimo, Arial, sans-serif; font-size: 11pt; margin: 6pt 0 0; }
.bd ul.sec { margin: 6pt 0 4pt 14pt; padding: 0; font-family: Arimo, Arial, sans-serif; font-size: 9.8pt; text-align: justify; }
.bd .secN { background: #111; color: #fff; font-weight: 700; text-decoration: underline; padding: 0 2pt; }
.bd .enun.cal { font-family: Carlito, Calibri, sans-serif; font-size: 11pt; line-height: 1.22; } .bd .enun.cal p { margin: 0; }
.bd .enun.ari { font-family: Arimo, Arial, sans-serif; font-size: 9.8pt; line-height: 1.3; } .bd .enun.ari p { margin: 0 0 1pt; }
.bd .enun p.s { text-indent: 28pt; } .bd .enun p.tt { font-weight: 700; font-size: 1.05em; }
.bd .qs ol.ab { margin: 2pt 0 0; padding-left: 16pt; text-indent: 0; }
.bd .qs .mano.sql { margin-left: 0; }
.bd .aviso { width: 75%; margin: 14pt auto 0; font-family: Arimo, Arial, sans-serif; }
.bd .avisoS { text-align: center; font-weight: 700; font-style: italic; font-family: Arimo, Arial, sans-serif; font-size: 9.6pt; margin: 12pt 0 4pt; }
.bd .dist { font-family: Arimo, Arial, sans-serif; font-size: 7.6pt; margin: 12pt 0 0; } .bd .dist ul { margin: 1pt 0 0 12pt; padding: 0; }
.bd .pieF { display: flex; justify-content: space-between; font-family: Carlito, Calibri, sans-serif; font-size: 9.6pt; border-top: .6pt solid #333;
  margin: 14pt 0 14pt; padding-top: 3pt; } .bd .pieF small { font-size: 6pt; }
.serif table.gr { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 9pt; }
"""


def main():
    B.CSS += P3.CSS_P3 + CSS_F
    for nombre, fn, tit in [('final-2018-12-06-donaciones-resuelto', final_2018, 'Final práctico · 06/12/2018 · resuelto'),
                            ('final-2020-02-20-ciclismo-resuelto', final_2020, 'Final práctico · 20/02/2020 · resuelto'),
                            ('final-2021-02-04-naftero-resuelto', final_2021, 'Final práctico · 04/02/2021 · resuelto'),
                            ('final-2024-festivales-resuelto', final_festivales, 'Final práctico · ciclo 2024 · festivales · resuelto'),
                            ('final-taller-chapa-pintura-resuelto', final_taller, 'Final práctico · taller de chapa y pintura · resuelto')]:
        B.guardar([fn()], os.path.join(DEST, nombre + '.pdf'), tit)


if __name__ == '__main__':
    main()
