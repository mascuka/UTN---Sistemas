#!/usr/bin/env python3
"""Bases de Datos (19), 3º parcial (SQL, U4): los exámenes en papel, resueltos a mano.
 - Evaluación parcial práctica 25/06/2016 (farmacias y remedios).
 - Simulacro de segundo parcial 2017 (productos y facturas).
 - Evaluación parcial práctica 23/06/2018 (órdenes de servicio).
 - Evaluación Sumativa Grupo 1 (sql) del aula virtual, 15/06/2024: la página como se ve en el campus, con las preguntas
   de los dos intentos (salen al azar de un banco), sin los datos del intento ni la corrección.
 - Evaluación SQL DML-DDL 3K4 (2024): tablas con restricciones, vista, procedimiento y trigger.
Las sentencias van escritas a mano debajo de cada punto; donde la resolución de la cátedra tenía errores (alias sin
definir, juntas incompletas, YEAR(GETDATE()-1) en lugar de YEAR(GETDATE())-1) va directamente la correcta.
Uso, desde la raíz:  python3 herramientas/quiz/bdd_p3.py
"""
import html, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bdd_papel as B                                       # noqa: E402
from bdd_papel import mano, sql, nf, nfs                    # noqa: E402

DEST = os.path.join(B.MAT, 'p3', 'parciales')
E = html.escape


# ───────────────────────── piezas de las hojas de SQL ─────────────────────────
def _at(spec):
    """'PK:Id:FK' · 'Nro:|' (sigue la FK compuesta) · '[Nro' (sigue la PK compuesta)"""
    p = spec.split(':'); pk = p[0] == 'PK'; fk = p[-1] == 'FK'; barra_d = fk or p[-1] == '|'
    nom = [x for x in p if x not in ('PK', 'FK', '|')][0]
    barra_i = pk or nom.startswith('[')
    nom = nom.lstrip('[')
    cl = ' '.join(c for c, si in (('izq', barra_i), ('der', barra_d)) if si)
    return (f'<tr><td class="k">{"PK" if pk else ""}</td><td class="a {cl}">{nom}</td>'
            f'<td class="k">{"FK" if fk else ""}</td></tr>')


def grilla(*filas):
    """las tablas del modelo impresas en una grilla, como en la hoja: [(nombre, [atributos]), …] por renglón"""
    n = max(len(f) for f in filas)
    h = '<table class="gr">'
    for f in filas:
        h += '<tr>' + ''.join(f'<th>{nom}</th>' for nom, _ in f) + '<td class="vac"></td>' * (n - len(f)) + '</tr><tr>'
        h += ''.join(f'<td class="cel"><table class="at">{"".join(_at(a) for a in ats)}</table></td>' for _, ats in f)
        h += '<td class="vac"></td>' * (n - len(f)) + '</tr>'
    return h + '</table>'


def punto(n, pct, texto, *resp):
    return f'<div class="qs"><span class="n">{n})</span> {pct} {texto}</div>' + ''.join(resp)


def cab_simulacro():
    return ('<div class="bd ar"><div class="cabSim"><div></div><div class="tit"><div class="t1">GESTIÓN DE DATOS</div>'
            '<div>PARTE PRÁCTICA<br>SIMULACRO DE SEGUNDO PARCIAL</div></div>'
            '<div class="datos">Puntos: ………….. Curso: <span class="caja"></span><br>Fecha:<br>Docente: …………………………………..</div></div><hr>'
            + B.alumnos(1))


CONSIGNA = '<p class="ar cons">Escribir las sentencias SQL para cumplir con cada punto, teniendo en cuenta las siguientes tablas.</p>'


# ───────────────────────── 25/06/2016 · farmacias ─────────────────────────
def parcial_2016():
    h = B.cab_parcial('Gestión de Datos', 'Práctico', ' 25/06/2016') + B.alumnos(1) + CONSIGNA
    h += grilla([('PACIENTES', ['PK:Legajo', 'Apellido', 'Nombre', 'Fecha_Nac', 'Calle', 'Numero', 'Id_Barrio:FK']),
                 ('REMEDIOS', ['PK:Id_Laboratorio:FK', '[Id_Remedio:|', 'Nombre', 'Tipo_Remedio:FK', 'Precio_Lista', 'Fecha_Alta']),
                 ('COMPRAS', ['PK:Id_Farmacia:FK', '[Nro_Factura', 'Paciente:FK', 'Fecha_Factura']),
                 ('DETALLE_COMPRAS', ['PK:Id_Farmacia:FK', '[Nro_Factura:|', 'Id_Laboratorio:FK', 'Id_Remedio:|', 'Cantidad', 'Precio']),
                 ('LABORATORIOS', ['PK:Id_Lab', 'Razon_Social'])],
                [('FARMACIAS', ['PK:Id_Farmacia', 'Denominacion', 'Calle', 'Numero', 'Id_Barrio:FK']),
                 ('TIPOS_REMEDIOS', ['PK:Id_Tipo', 'Descripcion']),
                 ('BARRIOS', ['PK:Id', 'Nombre', 'Id_Localidad:FK']),
                 ('LOCALIDADES', ['PK:Id', 'Nombre'])])
    h += punto(1, '5%', 'Incrementar los precios en un 10% para los remedios de los <mark>laboratorios 10 o 18</mark>, que hayan sido dados '
               'de alta en el corriente año con precio de lista entre 70 y 700.', sql('''
UPDATE REMEDIOS
SET Precio_Lista = Precio_Lista * 1.1
WHERE Id_Laboratorio IN (10, 18)
  AND YEAR(Fecha_Alta) = YEAR(GETDATE())
  AND Precio_Lista BETWEEN 70 AND 700'''))
    h += punto(2, '10%', 'Listar los remedios que fueron comprados en farmacias del barrio “Centro” pero <mark>nunca fueron comprados</mark> en '
               'farmacias del barrio “Nueva Córdoba”.', sql('''
SELECT R.Id_Laboratorio, R.Id_Remedio, R.Nombre
FROM REMEDIOS R
WHERE EXISTS (SELECT 1
              FROM DETALLE_COMPRAS D JOIN FARMACIAS F ON D.Id_Farmacia = F.Id_Farmacia
                   JOIN BARRIOS B ON F.Id_Barrio = B.Id
              WHERE B.Nombre = 'Centro'
                AND D.Id_Laboratorio = R.Id_Laboratorio AND D.Id_Remedio = R.Id_Remedio)
  AND NOT EXISTS (SELECT 1
              FROM DETALLE_COMPRAS D JOIN FARMACIAS F ON D.Id_Farmacia = F.Id_Farmacia
                   JOIN BARRIOS B ON F.Id_Barrio = B.Id
              WHERE B.Nombre = 'Nueva Córdoba'
                AND D.Id_Laboratorio = R.Id_Laboratorio AND D.Id_Remedio = R.Id_Remedio)'''))
    h += punto(3, '5%', 'Listar las farmacias de la localidad de “Córdoba” o “Villa Allende” cuyos nombres <mark>comiencen con la palabra '
               '“Farma” y finalicen con “central”</mark>. Mostrar nombre de la farmacia, calle, número, nombre del barrio y nombre de localidad. '
               'Ordenar este listado alfabéticamente por Localidad, Barrio y Calle.', sql('''
SELECT F.Denominacion, F.Calle, F.Numero, B.Nombre AS Barrio, L.Nombre AS Localidad
FROM FARMACIAS F JOIN BARRIOS B ON F.Id_Barrio = B.Id
     JOIN LOCALIDADES L ON B.Id_Localidad = L.Id
WHERE L.Nombre IN ('Córdoba', 'Villa Allende')
  AND F.Denominacion LIKE 'Farma%central'
ORDER BY L.Nombre, B.Nombre, F.Calle'''))
    h += punto(4, '10%', 'Listar legajo, nombre y apellido del paciente que <mark>mayor importe en dinero</mark> ha gastado en remedios el año pasado.', sql('''
SELECT P.Legajo, P.Nombre, P.Apellido
FROM PACIENTES P JOIN COMPRAS C ON C.Paciente = P.Legajo
     JOIN DETALLE_COMPRAS D ON D.Id_Farmacia = C.Id_Farmacia
                           AND D.Nro_Factura = C.Nro_Factura
WHERE YEAR(C.Fecha_Factura) = YEAR(GETDATE()) - 1
GROUP BY P.Legajo, P.Nombre, P.Apellido
HAVING SUM(D.Cantidad * D.Precio) >= ALL
       (SELECT SUM(D2.Cantidad * D2.Precio)
        FROM COMPRAS C2 JOIN DETALLE_COMPRAS D2 ON D2.Id_Farmacia = C2.Id_Farmacia
                                               AND D2.Nro_Factura = C2.Nro_Factura
        WHERE YEAR(C2.Fecha_Factura) = YEAR(GETDATE()) - 1
        GROUP BY C2.Paciente)'''))
    h += punto(5, '10%', 'Mostrar id de laboratorio, razón social del laboratorio, id del remedio, nombre del remedio y cantidad total de '
               'unidades compradas en el primer trimestre del presente año, pero sólo de aquellos remedios que <mark>superen las 10.000 '
               'unidades</mark> compradas.', sql('''
SELECT L.Id_Lab, L.Razon_Social, R.Id_Remedio, R.Nombre, SUM(D.Cantidad) AS Total
FROM LABORATORIOS L JOIN REMEDIOS R ON R.Id_Laboratorio = L.Id_Lab
     JOIN DETALLE_COMPRAS D ON D.Id_Laboratorio = R.Id_Laboratorio
                           AND D.Id_Remedio = R.Id_Remedio
     JOIN COMPRAS C ON C.Id_Farmacia = D.Id_Farmacia AND C.Nro_Factura = D.Nro_Factura
WHERE YEAR(C.Fecha_Factura) = YEAR(GETDATE())
  AND MONTH(C.Fecha_Factura) BETWEEN 1 AND 3
GROUP BY L.Id_Lab, L.Razon_Social, R.Id_Remedio, R.Nombre
HAVING SUM(D.Cantidad) > 10000'''))
    h += punto(6, '10%', 'Listar id, nombre y precio de lista de los remedios del laboratorio “Bago” <mark>cuyo tipo se desconoce</mark>, vendido '
               'en los meses de Junio, Julio y Agosto de los años 2012 y 2013. Cuidar de <mark>no repetir</mark> los nombres de los remedios. '
               'Ordenar por nombre ascendente y precio descendente.', sql('''
SELECT DISTINCT R.Id_Remedio, R.Nombre, R.Precio_Lista
FROM REMEDIOS R JOIN LABORATORIOS L ON R.Id_Laboratorio = L.Id_Lab
     JOIN DETALLE_COMPRAS D ON D.Id_Laboratorio = R.Id_Laboratorio
                           AND D.Id_Remedio = R.Id_Remedio
     JOIN COMPRAS C ON C.Id_Farmacia = D.Id_Farmacia AND C.Nro_Factura = D.Nro_Factura
WHERE L.Razon_Social = 'Bago'
  AND R.Tipo_Remedio IS NULL
  AND YEAR(C.Fecha_Factura) IN (2012, 2013)
  AND MONTH(C.Fecha_Factura) IN (6, 7, 8)
ORDER BY R.Nombre ASC, R.Precio_Lista DESC'''))
    h += ('<div class="aviso2">El estudiante debe utilizar funciones de un mismo producto en toda la resolución.<br>'
          'No utilizar funciones que no pertenezcan al SQL Standard enseñado en la Cátedra.</div>')
    h += B.pie('Ciclo lectivo: 2016 - Turno: 2do Parcial &nbsp; F0025-W-201102')
    return h + '</div>'


# ───────────────────────── 2017 · simulacro (productos y facturas) ─────────────────────────
def simulacro_2017():
    h = cab_simulacro() + CONSIGNA
    h += grilla([('PRODUCTOS', ['PK:Id_Marca:FK', '[Id_Producto', 'Nombre', 'Id_Rubro:FK', 'Precio_Lista', 'Fecha_Alta']),
                 ('FACTURAS', ['PK:Tipo_Factura:FK', '[Nro_Factura', 'Leg_Vendedor:FK', 'Fecha_Factura']),
                 ('DETALLE', ['PK:Tipo_Factura:FK', '[Nro_Factura:|', '[Id_Marca:FK', '[Id_Producto:|', 'Cantidad', 'Precio_Venta']),
                 ('EMPLEADOS', ['PK:Legajo', 'Apellido', 'Nombre', 'Fecha_Ingr', 'Calle', 'Numero', 'Id_Barrio:FK'])],
                [('MARCA', ['PK:Id_Marca', 'Descripcion']), ('RUBROS', ['PK:Id_Rubro', 'Descripcion']),
                 ('BARRIOS', ['PK:Id_Barrio', 'Descripcion']), ('TIPOFACTURA', ['PK:Tipo', 'Descripcion'])])
    h += punto(1, '10%', 'Listar todos los datos de los productos, junto con la descripción de su marca y de su rubro, de aquellos productos del '
               'rubro “Lácteos” o “Limpieza”, cuyos nombres comiencen con las letras “Pack”, tengan precio de lista superior a $90 y su '
               '<mark>fecha de alta sea conocida</mark>. Ordenar el listado por nombre de producto en orden alfabético o creciente.', sql('''
SELECT P.*, M.Descripcion AS Marca, R.Descripcion AS Rubro
FROM PRODUCTOS P JOIN MARCA M ON P.Id_Marca = M.Id_Marca
     JOIN RUBROS R ON P.Id_Rubro = R.Id_Rubro
WHERE R.Descripcion IN ('Lácteos', 'Limpieza')
  AND P.Nombre LIKE 'Pack%'
  AND P.Precio_Lista > 90
  AND P.Fecha_Alta IS NOT NULL
ORDER BY P.Nombre'''))
    h += punto(2, '10%', 'Mostrar legajo, nombre y apellido de los empleados vendedores cuyo <mark>total facturado en 2017 sea mayor a su total '
               'facturado en el año 2016</mark>.', sql('''
SELECT E.Legajo, E.Nombre, E.Apellido
FROM EMPLEADOS E JOIN FACTURAS F ON F.Leg_Vendedor = E.Legajo
     JOIN DETALLE D ON D.Tipo_Factura = F.Tipo_Factura AND D.Nro_Factura = F.Nro_Factura
WHERE YEAR(F.Fecha_Factura) = 2017
GROUP BY E.Legajo, E.Nombre, E.Apellido
HAVING SUM(D.Precio_Venta * D.Cantidad) >
       (SELECT SUM(D2.Precio_Venta * D2.Cantidad)
        FROM FACTURAS F2 JOIN DETALLE D2 ON D2.Tipo_Factura = F2.Tipo_Factura
                                        AND D2.Nro_Factura = F2.Nro_Factura
        WHERE F2.Leg_Vendedor = E.Legajo          -- referencia externa: el mismo vendedor
          AND YEAR(F2.Fecha_Factura) = 2016)'''))
    h += punto(3, '5%', 'Reducir en un 5% los precios para los productos de las marcas 1001 y 1002, considerando los rubros entre el 855 y 955 '
               '<mark>inclusive</mark>.', sql('''
UPDATE PRODUCTOS
SET Precio_Lista = Precio_Lista * 0.95
WHERE Id_Marca IN (1001, 1002)
  AND Id_Rubro BETWEEN 855 AND 955'''))
    h += punto(4, '10%', 'Listar legajo, nombre y apellido de los empleados vendedores que <mark>nunca</mark> han realizado facturas para productos '
               'de la marca 2001.', sql('''
SELECT E.Legajo, E.Nombre, E.Apellido
FROM EMPLEADOS E
WHERE E.Legajo IN (SELECT Leg_Vendedor FROM FACTURAS)        -- es vendedor
  AND NOT EXISTS (SELECT 1
                  FROM FACTURAS F JOIN DETALLE D ON D.Tipo_Factura = F.Tipo_Factura
                                                AND D.Nro_Factura = F.Nro_Factura
                  WHERE D.Id_Marca = 2001
                    AND F.Leg_Vendedor = E.Legajo)'''))
    h += punto(5, '5%', 'Listar el id y descripción de los rubros con <mark>ventas superiores a $10.000</mark> en el mes de marzo de 2017.', sql('''
SELECT R.Id_Rubro, R.Descripcion
FROM RUBROS R JOIN PRODUCTOS P ON P.Id_Rubro = R.Id_Rubro
     JOIN DETALLE D ON D.Id_Marca = P.Id_Marca AND D.Id_Producto = P.Id_Producto
     JOIN FACTURAS F ON F.Tipo_Factura = D.Tipo_Factura AND F.Nro_Factura = D.Nro_Factura
WHERE YEAR(F.Fecha_Factura) = 2017 AND MONTH(F.Fecha_Factura) = 3
GROUP BY R.Id_Rubro, R.Descripcion
HAVING SUM(D.Precio_Venta * D.Cantidad) > 10000'''))
    h += punto(6, '10%', 'Crear la tabla PRODUCTOS, considerando que el precio de lista <mark>no debe aceptar números negativos</mark> y que el '
               'nombre <mark>debe tener valor</mark>.', sql('''
CREATE TABLE PRODUCTOS (
  Id_Marca      INT NOT NULL,
  Id_Producto   INT NOT NULL,
  Nombre        VARCHAR(50) NOT NULL,
  Id_Rubro      INT,
  Precio_Lista  DECIMAL(10,2),
  Fecha_Alta    DATETIME,
  CONSTRAINT pk_productos PRIMARY KEY (Id_Marca, Id_Producto),
  CONSTRAINT fk_productos_marca FOREIGN KEY (Id_Marca) REFERENCES MARCA (Id_Marca),
  CONSTRAINT fk_productos_rubro FOREIGN KEY (Id_Rubro) REFERENCES RUBROS (Id_Rubro),
  CONSTRAINT ck_productos_precio CHECK (Precio_Lista >= 0)
)'''))
    return h + '</div>'


# ───────────────────────── 23/06/2018 · órdenes de servicio ─────────────────────────
def parcial_2018():
    h = B.cab_parcial('Gestión de Datos', 'Práctico', ' 23/06/2018', escudo=False) + B.alumnos(1) + CONSIGNA
    h += grilla([('CLIENTES', ['PK:Id_Cliente', 'Apellido', 'Nombre', 'Fecha_Alta', 'Calle', 'Numero', 'Id_Barrio:FK']),
                 ('ORDEN_SERVICIO', ['PK:Id_Cliente:FK', '[Nro_OrdenServicio', 'Fecha_Orden']),
                 ('DETALLE_ORDEN', ['PK:Id_Cliente:FK', '[Nro_OrdenServicio:|', '[Id_Proveedor:FK', '[Id_Servicio:|', 'Cantidad', 'Precio']),
                 ('SERVICIOS', ['PK:Id_Proveedor:FK', '[Id_Servicio', 'Nombre', 'Id_Tipo_Servicio:FK', 'Precio_Lista', 'Fecha_Alta'])],
                [('PROVEEDORES', ['PK:Id_Proveedor', 'Denominacion', 'Calle', 'Numero', 'Id_Barrio:FK']),
                 ('BARRIOS', ['PK:Id', 'Nombre', 'Id_Localidad:FK']), ('LOCALIDADES', ['PK:Id', 'Nombre']),
                 ('TIPOS_SERVICIOS', ['PK:Id_Tipo_Servicio', 'Descripcion'])])
    h += punto(1, '5%', 'Cambiar el nombre de la calle a “Av. Colón”, para los clientes que hayan sido <mark>dados de alta en el corriente año</mark> '
               'y que actualmente están registrados con calle “Colón”.', sql('''
UPDATE CLIENTES
SET Calle = 'Av. Colón'
WHERE YEAR(Fecha_Alta) = YEAR(GETDATE())
  AND Calle = 'Colón\''''))
    h += punto(2, '5%', 'Listar denominación del proveedor, junto con su calle y número, para aquellos cuya denominación <mark>finalice con las '
               'letras “S.A.”</mark> y su id de barrio <mark>no sea desconocido</mark>. Ordenar alfabéticamente por denominación y calle.', sql('''
SELECT Denominacion, Calle, Numero
FROM PROVEEDORES
WHERE Denominacion LIKE '%S.A.'
  AND Id_Barrio IS NOT NULL
ORDER BY Denominacion, Calle'''))
    h += punto(3, '10%', 'Listar id de proveedor, denominación, id de servicio, nombre de servicio, tipo de servicio y descripción de tipo de '
               'servicio, para los servicios de los proveedores con domicilio en las calles “Colón”, “Sucre” o “9 de Julio” y precio de lista '
               '<mark>entre 500 y 1000</mark>.', sql('''
SELECT P.Id_Proveedor, P.Denominacion, S.Id_Servicio, S.Nombre,
       S.Id_Tipo_Servicio, T.Descripcion
FROM PROVEEDORES P JOIN SERVICIOS S ON S.Id_Proveedor = P.Id_Proveedor
     JOIN TIPOS_SERVICIOS T ON T.Id_Tipo_Servicio = S.Id_Tipo_Servicio
WHERE P.Calle IN ('Colón', 'Sucre', '9 de Julio')
  AND S.Precio_Lista BETWEEN 500 AND 1000'''))
    h += punto(4, '10%', 'Mostrar todos los datos de los servicios, junto con la cantidad total utilizada en órdenes de servicio efectuadas entre '
               'los años 2003 y 2016 inclusive, sólo cuando esa <mark>cantidad total sea superior a 1.000</mark>.', sql('''
SELECT S.Id_Proveedor, S.Id_Servicio, S.Nombre, S.Id_Tipo_Servicio,
       S.Precio_Lista, S.Fecha_Alta, SUM(D.Cantidad) AS Cantidad_Total
FROM SERVICIOS S JOIN DETALLE_ORDEN D ON D.Id_Proveedor = S.Id_Proveedor
                                     AND D.Id_Servicio = S.Id_Servicio
     JOIN ORDEN_SERVICIO O ON O.Id_Cliente = D.Id_Cliente
                          AND O.Nro_OrdenServicio = D.Nro_OrdenServicio
WHERE YEAR(O.Fecha_Orden) BETWEEN 2003 AND 2016
GROUP BY S.Id_Proveedor, S.Id_Servicio, S.Nombre, S.Id_Tipo_Servicio,
         S.Precio_Lista, S.Fecha_Alta
HAVING SUM(D.Cantidad) > 1000'''))
    h += punto(5, '10%', 'Listar todos los datos de proveedores que proveen servicios dados de alta en el presente año, pero que <mark>no proveen '
               'servicios dados de alta el año pasado</mark>.', sql('''
SELECT P.*
FROM PROVEEDORES P
WHERE P.Id_Proveedor IN (SELECT S.Id_Proveedor
                         FROM SERVICIOS S
                         WHERE YEAR(S.Fecha_Alta) = YEAR(GETDATE()))
  AND P.Id_Proveedor NOT IN (SELECT S.Id_Proveedor
                             FROM SERVICIOS S
                             WHERE YEAR(S.Fecha_Alta) = YEAR(GETDATE()) - 1)'''))
    h += punto(6, '10%', 'Mostrar id, apellido y nombre del cliente que ha tenido la <mark>mayor cantidad de órdenes</mark> de servicio en el '
               'corriente año.', sql('''
SELECT C.Id_Cliente, C.Apellido, C.Nombre
FROM CLIENTES C JOIN ORDEN_SERVICIO O ON O.Id_Cliente = C.Id_Cliente
WHERE YEAR(O.Fecha_Orden) = YEAR(GETDATE())
GROUP BY C.Id_Cliente, C.Apellido, C.Nombre
HAVING COUNT(*) >= ALL (SELECT COUNT(*)
                        FROM ORDEN_SERVICIO O2
                        WHERE YEAR(O2.Fecha_Orden) = YEAR(GETDATE())
                        GROUP BY O2.Id_Cliente)'''))
    h += B.pie('Ciclo lectivo: 2018 - Turno: 2do Parcial &nbsp; F0025-W-201102')
    return h + '</div>'


# ───────────────────────── 15/06/2024 · aula virtual ─────────────────────────
TRIGGER_EXAMENES = '''CREATE TRIGGER trg_upd_examenes
ON Examenes
AFTER INSERT, UPDATE
AS
IF UPDATE(nota)
BEGIN
INSERT INTO Examenes_auditoria (fecha_modificacion, usuario, carrera, materia, fecha_examen, nota, nota_anterior)
VALUES (
SELECT
GETDATE() AS fecha_modificacion,
USER_NAME() AS usuario,
I.carrera AS carrera,
I.materia AS materia,
I.fecha_examen AS fecha_examen,
I.nota as nota,
CASE WHEN D.examenID IS NULL THEN null ELSE D.nota END AS nota_anterior
FROM Deleted D
FULL OUTER JOIN Inserted I D.id_examen = I.id_examen
)
END'''


def _info(n, pts):
    return f'<div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Puntúa como {pts}</div></div>'


def _ed(cuerpo):
    """el editor de texto del campus con lo escrito adentro"""
    return f'<div class="ed"><div class="bar"><i>A</i> <b>B</b> <i>I</i> ≡ ⋮</div>{cuerpo}</div>'


def _multi(ops, correctas, intro='Seleccione una o más de una:'):
    h = f'<div class="opc"><div class="sel">{intro}</div>'
    for i, o in enumerate(ops):
        si = i in correctas
        h += f'<div><span class="chk{" si" if si else ""}"></span><span>{chr(97 + i)}.</span><span>{o}</span></div>'
    return h + '</div>'


def sumativa_aula():
    q = []
    lin = '<span class="rel">..............................................................<span class="mano">{}</span></span>'
    ventas = ('CREATE TABLE  Ventas\n(\n  id_farmacia    INT,\n  nro_factura     INT,\n  fecha_factura  DATETIME,\n  tipo_doc_cli    INT,\n'
              '  nro_doc_cli     INT,\n  total              DECIMAL(10,2),\n  legajo_vend  INT       NOT NULL,\n  '
              + lin.format('CONSTRAINT pk_ventas PRIMARY KEY (id_farmacia, nro_factura)') + ',\n  '
              + lin.format('CONSTRAINT fk_ventas_emp FOREIGN KEY (legajo_vend) REFERENCES Empleados (legajo)') + ',\n  '
              + lin.format('CONSTRAINT ck_fecha_vta CHECK (fecha_factura &gt;= GETDATE())') + '\n)')
    q.append(('10,00', '<p>Escribe las definición de la clave primaria y una de las claves foráneas señaladas, pero además escribe la '
              'restricción de que <mark>la fecha de la factura nunca sea menor que la fecha del día</mark>.</p>'
              f'<pre class="cod">{ventas}</pre>'))
    q.append(('15,00', '<p>Obtener todos los datos de los empleados de los que <mark>se desconoce el jefe</mark>, poseen salario mayor a $500.000 y '
              'la fecha de ingreso fue entre el 1ro de enero del 2023 y el 31 de agosto de 2023.<br>Ordenar los resultados por el apellido '
              'ascendente y por nombre descendente.</p>' + _ed(sql('''
SELECT *
FROM empleados
WHERE id_jefe IS NULL
  AND salario > 500000
  AND fecha_ingreso BETWEEN '2023-01-01' AND '2023-08-31'
ORDER BY apellido ASC, nombre DESC'''))))
    q.append(('15,00', '<p>Mostrar el nombre del producto, ciudad y el id del jefe del almacén, para todos los productos cuya cantidad en '
              'stock esté <mark>por debajo del punto de repedido</mark>.</p>' + _ed(sql('''
SELECT P.nombre, A.ciudad, A.id_jefe
FROM producto P JOIN inventario I ON P.id = I.id_producto
     JOIN almacenes A ON I.id_almacenes = A.id
WHERE I.cant_en_stock < I.punto_repedido'''))))
    q.append(('10,00', '<p>Respecto a los triggers, selecciona las afirmaciones que consideres correctas:<br>(Puede haber más de una afirmación '
              'correcta pero las marcas incorrectas restan puntos proporcionales)</p>' +
              _multi(['Ninguna de las opciones es correcta.', 'El programador puede controlar la actualización desde la aplicación.',
                      'Permite aumentar la complejidad de los programas de aplicaciones.', 'Su definición se almacena en el diccionario de datos..',
                      'Se puede programar que se ejecute automáticamente con cualquier sentencia DML.'], {3, 4})))
    q.append(('10,00', '<p>En una consulta con una sola tabla se puede incluir:<br>(Puede haber más de una opción correcta. Las marcas incorrectas '
              'restan puntaje proporcional)</p>' +
              _multi(['Composición externa.', 'Referencia externa.', 'Test de Rango', 'Funciones sumarias.', 'Agrupamiento.'], {2, 3, 4})))
    q.append(('15,00', '<p>Obtener el pais de residencia y el nombre de los clientes que realizaron pedidos de productos cuyo precio sea '
              '<mark>mayor al promedio de los precios de todos los productos</mark>. Además, mostrar el nombre del empleado encargado de la venta '
              'para cada cliente . Solo se deben considerar los pedidos realizados por empleados que tengan un sueldo mayor al promedio de '
              'sueldos de todos los empleados de la empresa. El resultado se debe ordenar por el pais de residencia</p>' + _ed(sql('''
SELECT DISTINCT C.pais, C.nombre, E.nombre AS vendedor
FROM clientes C JOIN pedido P ON P.id_cliente = C.id
     JOIN empleados E ON P.ventas_rep_id = E.id
     JOIN item I ON I.ord_id = P.id
     JOIN producto PR ON PR.id = I.id_producto
WHERE PR.precio_sugerido > (SELECT AVG(precio_sugerido) FROM producto)
  AND E.salario > (SELECT AVG(salario) FROM empleados)
ORDER BY C.pais'''))))
    q.append(('15,00', '<p>Mostrar nombre de la Ciudad y la cantidad de productos que hay en stock en las ciudades de Seattle y San Pablo, '
              'siempre y cuando esa <mark>cantidad de productos en stock supere los 2000</mark> productos.</p>' + _ed(sql('''
SELECT A.ciudad, SUM(I.cant_en_stock) AS en_stock
FROM almacenes A JOIN inventario I ON A.id = I.id_almacenes
WHERE A.ciudad IN ('Seattle', 'San Pablo')
GROUP BY A.ciudad
HAVING SUM(I.cant_en_stock) > 2000'''))))
    q.append(('10,00', f'<pre class="cod">{E(TRIGGER_EXAMENES)}</pre>'
              '<p><mark>Describir o explicar cuál es el efecto del siguiente trigger</mark>, no línea a línea sino el efecto, y debido a qué '
              'comando SQL se ejecuta el mismo.</p><p>Descripción de las funciones utilizadas:<br>GETDATE() -&gt; esta función devuelve la fecha '
              'y hora del sistema.<br>USER_NAME() -&gt; esta función devuelve el usuario conectado a la base de datos.<br>CASE WHEN &lt;condición '
              'booleana&gt; THEN &lt;valor retornado cuando la conción es verdadera&gt; ELSE &lt;valor retornado cuando la condición es falsa&gt; END</p>'
              + _ed(mano('Se dispara con un INSERT o un UPDATE sobre Examenes. Si la sentencia toca la columna nota (un INSERT '
                         'siempre la toca), agrega en Examenes_auditoria una fila por cada examen afectado: fecha y hora, usuario '
                         'conectado, carrera, materia, fecha del examen, la nota nueva (Inserted) y la anterior (Deleted), que queda '
                         'en NULL cuando es un INSERT. Es una auditoría: registra quién cargó o cambió cada nota, cuándo y qué valía antes.'))))
    q.append(('15,00', '<p>Listar el id, nombre y promedio de sueldo del departamento que <mark>mayor promedio de sueldo</mark> tenga comparado con '
              'los restantes departamentos.</p>' + _ed(sql('''
SELECT D.id, D.nombre, AVG(E.salario) AS promedio
FROM depto D JOIN empleados E ON D.id = E.depto_id
GROUP BY D.id, D.nombre
HAVING AVG(E.salario) >= ALL (SELECT AVG(E1.salario)
                              FROM empleados E1
                              GROUP BY E1.depto_id)'''))))
    q.append(('15,00', '<p>Obtener todos los datos de los Empleados cuyos salarios estén comprendidos entre $450.000 y $750.000, la fecha de '
              'ingreso sea <mark>superior al 1ro de enero de 2020</mark>, que el apellido comience con “M” y que <mark>no posea asignado</mark> un '
              'porcentaje de comisión.<br>Ordenar los resultados por el apellido ascendente y por nombre descendente.</p>' + _ed(sql('''
SELECT *
FROM empleados
WHERE salario BETWEEN 450000 AND 750000
  AND fecha_ingreso > '2020-01-01'
  AND apellido LIKE 'M%'
  AND porcent_comision IS NULL
ORDER BY apellido ASC, nombre DESC'''))))
    q.append(('15,00', '<p>Listar el id de cada producto, junto con el <mark>precio mínimo con el que fue pedido</mark> durante el mes de Agosto de '
              '1992. Mostrar sólo los que tengan precio mínimo de $100 o más.<br>Ordenar por el precio mínimo de menor a mayor.</p>' + _ed(sql('''
SELECT I.id_producto, MIN(I.precio) AS precio_minimo
FROM item I JOIN pedido P ON I.ord_id = P.id
WHERE YEAR(P.fecha_pedido) = 1992 AND MONTH(P.fecha_pedido) = 8
GROUP BY I.id_producto
HAVING MIN(I.precio) >= 100
ORDER BY MIN(I.precio) ASC'''))))
    bloques = ''.join(f'<div class="que">{_info(k, pts)}<div class="cont">{c}</div></div>' for k, (pts, c) in enumerate(q, 1))
    pagina = ('<div class="av"><div class="miga">Página Principal / Mis cursos / 2024-K-303 / 10 de junio - 16 de junio / '
              '<span>Evalución Sumativa Grupo 1 (sql)</span></div><h1>Evalución Sumativa Grupo 1 (sql)</h1>'
              '<div class="fecha">Aula virtual · sábado 15 de junio de 2024</div>' + bloques + '</div>')
    modelo = nfs(nf('empleados', 'PK:id', 'nombre', 'apellido', 'id_usuario', 'fecha_ingreso', 'comentarios', 'id_jefe:FK', 'titulo:FK',
                    'depto_id:FK', 'salario', 'porcent_comision'),
                 nf('depto', 'PK:id', 'nombre', 'id_region:FK'),
                 nf('clientes', 'PK:id', 'nombre', 'telefono', 'direccion', 'ciudad', 'estado', 'pais', 'cod_postal', 'calificacion_CREDITO',
                    'id_vendedor:FK', 'id_region:FK', 'comentarios'),
                 nf('pedido', 'PK:id', 'id_cliente:FK', 'fecha_pedido', 'fecha_enviado', 'ventas_rep_id:FK', 'total', 'tipo_pago', 'pedido_completo'),
                 nf('item', 'PK:ord_id:FK', 'PK:item_id', 'id_producto:FK', 'precio', 'cantidad', 'cantidad_enviada'),
                 nf('producto', 'PK:id', 'nombre', 'descripc_corta', 'texto_largo_id:FK', 'imagen_id:FK', 'precio_sugerido', 'unidades'),
                 nf('inventario', 'PK:id_producto:FK', 'PK:id_almacenes:FK', 'cant_en_stock', 'punto_repedido', 'max_en_stock',
                    'explic_de_no_stock', 'fecha_de_restock'),
                 nf('almacenes', 'PK:id', 'region_id:FK', 'direccion', 'ciudad', 'estado', 'pais', 'cod_postal', 'telefono', 'id_jefe:FK'))
    dev = B.desarrollo('Evalución Sumativa Grupo 1 (sql) · 15/06/2024',
                       [('—', '—', '<div class="rot">Modelo del laboratorio: las tablas que usan las consultas</div>' + modelo)])
    return pagina + dev


# ───────────────────────── 2024 · DML-DDL 3K4 ─────────────────────────
def _tabla_ddl(nombre, filas):
    h = (f'<div class="tddl"><div class="tn">Tabla: <b>{nombre}</b></div><table><tr><th class="cl">Clave</th><th class="nn">Not Null</th>'
         '<th class="cl">Atributo</th><th>Tipo</th><th>Tamaño</th><th>Descripción</th></tr>')
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '<tr>' + '<td>&nbsp;</td>' * 6 + '</tr></table></div>'


def dml_ddl_2024():
    integ = '<div class="integ"><b>Integrantes</b>' + ('<div><span>Legajo:</span><span>Nombre:</span><span>Legajo:</span><span>Nombre:</span></div>' * 3) + '</div>'
    h = ('<div class="bd ar ddl"><div class="cabD"><div class="u3">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
         'Departamento de Ing. en Sistemas de Información</div>'
         f'<div class="esc"><img src="{B.SP.escudo_uri()}"></div><div class="d3">Bases de Datos<br>2024<br>Evaluación SQL: DML-DDL 3K4</div></div>'
         f'<hr>{integ}<hr>')
    h += ('<div class="qs"><span class="n">1.</span> Crear las siguientes tablas con las restricciones necesarias, teniendo en cuenta que cuando se '
          'actualice una clave foránea debe hacerse en <b><mark>Cascada</mark></b> y cuando se borre debe <b><mark>Restringirse</mark></b> si tiene hijos</div>')
    h += _tabla_ddl('Empleados', [('Pk', '*', 'CDNI', 'Numérico', '8', 'Nro Documento'), ('', '* / UNIQUE', 'CNOM', 'Carácter', '30', 'Nombre'),
                                  ('', '', 'CDIR', 'Carácter', '30', 'Dirección'), ('', '', 'CSUELDO', 'Numérico', '12,2', 'Sueldo'),
                                  ('', '', 'CFECNAC', 'Date', '', 'Fecha de Nacimiento')])
    h += _tabla_ddl('Hijos', [('Pk', '*', 'HDNI', 'Numérico', '8', 'DNI Hijo'), ('', '*', 'HNOM', 'Carácter', '30', 'Descripción'),
                              ('Fk', '', 'HDNIPADRE', 'Numérico', '8', 'DNI Padre')])
    h += sql('''
CREATE TABLE Empleados (
  CDNI     NUMERIC(8)    NOT NULL,
  CNOM     VARCHAR(30)   NOT NULL,
  CDIR     VARCHAR(30),
  CSUELDO  NUMERIC(12,2),
  CFECNAC  DATE,
  CONSTRAINT pk_empleados PRIMARY KEY (CDNI),
  CONSTRAINT uq_empleados_nom UNIQUE (CNOM)
)
CREATE TABLE Hijos (
  HDNI       NUMERIC(8)   NOT NULL,
  HNOM       VARCHAR(30)  NOT NULL,
  HDNIPADRE  NUMERIC(8),
  CONSTRAINT pk_hijos PRIMARY KEY (HDNI),
  CONSTRAINT fk_hijos_empleados FOREIGN KEY (HDNIPADRE) REFERENCES Empleados (CDNI)
     ON UPDATE CASCADE
     ON DELETE NO ACTION          -- restringe: no deja borrar un padre con hijos
)''')
    h += ('<div class="qs"><span class="n">2.</span> Crear una vista que contenga<ul class="vi"><li>Dni Padre</li><li>Nombre Padre</li>'
          '<li>Dni Hijo</li><li>Nombre Hijo</li></ul></div>')
    h += sql('''
CREATE VIEW v_padres_hijos AS
SELECT E.CDNI AS dni_padre, E.CNOM AS nombre_padre,
       H.HDNI AS dni_hijo, H.HNOM AS nombre_hijo
FROM Empleados E JOIN Hijos H ON H.HDNIPADRE = E.CDNI''')
    h += ('<div class="qs"><span class="n">3.</span> Crear un procedimiento almacenado para actualizar el sueldo en un porcentaje que se pase por '
          'parámetro al procedimiento para todos los <mark>nacidos antes del 1-1-2000 y con más de 2 hijos</mark>.</div>')
    h += sql('''
CREATE PROCEDURE sp_aumentar_sueldo @porcentaje DECIMAL(5,2)
AS
UPDATE Empleados
SET CSUELDO = CSUELDO * (1 + @porcentaje / 100)
WHERE CFECNAC < '2000-01-01'
  AND CDNI IN (SELECT HDNIPADRE
               FROM Hijos
               GROUP BY HDNIPADRE
               HAVING COUNT(*) > 2)''')
    h += ('<div class="qs"><span class="n">4.</span> Expliquen cuál es el <mark>efecto</mark> y qué <mark>dispara</mark> la ejecución del siguiente '
          'trigger:</div><pre class="trg">CREATE TRIGGER tr_empleados_modificados\nON Empleados\nAFTER UPDATE\nAS\n      IF UPDATE(salario)\n'
          '            BEGIN\n            INSERT INTO Auditoria_salarios\n            (fecha_modificacion, usuario_modificacion, salario_antiguo, '
          'salario_nuevo)\n            SELECT GETDATE(), SUSER_SNAME(), D.salario, I.salario\n            FROM Deleted D\n'
          '                      INNER JOIN Inserted I ON D.id_empleado = I.id_empleado\n            END</pre>'
          '<div class="cons2">Consideren que:<ol type="a"><li>La función de sistema SUSER_SNAME() retorna el nombre del usuario la conexión actual.'
          '<div class="ref"><i>Ref &nbsp; SUSER_SNAME():</i> &nbsp; <i>https://learn.microsoft.com/en-us/sql/t-sql/functions/suser-sname-transact-sql</i></div></li>'
          '<li>La función UPDATE() utilizada dentro del triggers toma de parámetro una columna y retorna true o false acorde si se modificó o no.'
          '<div class="ref"><i>Ref &nbsp; UPDATE():</i> &nbsp; <i>https://learn.microsoft.com/en-us/sql/t-sql/functions/update-trigger-functions-transact-sql</i></div>'
          '</li></ol></div>')
    h += mano('Lo dispara un UPDATE sobre Empleados (una vez por sentencia). Si la sentencia cambia la columna salario, '
              'inserta en Auditoria_salarios una fila por cada empleado modificado con la fecha y hora, el usuario de la '
              'conexión, el salario anterior (Deleted) y el nuevo (Inserted). Queda el historial de cambios de sueldo.')
    h += ('<div class="qs"><span class="n">5.</span> Una vez creado el trigger, que el área de calidad aprobase porque funciona correctamente, un '
          'desarrollador ejecuta la siguiente sentencia:</div><div class="upd">UPDATE Empleados SET salario = salario * 1.2 WHERE id IN (500,601)</div>'
          '<div class="qs" style="padding-left:12pt;text-indent:0">Considerando que existen mil empleados, con id desde el 1 al 1000 y que tienen '
          'salario asignado, indiquen:<ol type="a" class="ab"><li>¿A cuántas filas afectó ese update?'
          + mano('2 filas (los id 500 y 601 existen)') + '</li><li>¿Cuántas filas se insertaron en Auditoria_salarios?'
          + mano('2 filas: el trigger corre una vez y Deleted e Inserted tienen las 2 filas modificadas.') + '</li></ol></div>')
    return h + '</div>'


CSS_P3 = """
.bd.ar { font-family: Arimo, Arial, sans-serif; font-size: 10.2pt; }
.bd .cons { margin: 6pt 0 4pt; font-size: 10pt; }
table.gr { border-collapse: collapse; width: 100%; font-family: Arimo, Arial, sans-serif; font-size: 8.4pt; line-height: 1.22; margin: 2pt 0 10pt; }
table.gr th { border: .8pt solid #111; font-weight: 700; padding: 0 3pt; text-align: center; }
table.gr td.cel { border: .8pt solid #111; vertical-align: top; padding: 1pt 2pt 3pt; }
table.gr td.vac { border: none; }
table.at { border-collapse: collapse; } table.at td { padding: 0 2pt; white-space: nowrap; }
table.at td.k { width: 13pt; font-size: 8pt; } table.at td.a.izq { border-left: 1.4pt solid #111; } table.at td.a.der { border-right: 1.4pt solid #111; }
.bd .qs { font-family: Arimo, Arial, sans-serif; font-size: 10pt; margin: 9pt 0 2pt; padding-left: 14pt; text-indent: -14pt; text-align: justify; }
.bd .qs .n { font-weight: 700; display: inline-block; width: 14pt; text-indent: 0; }
.bd .mano.sql { margin-left: 14pt; font-size: 12.6pt; }
.bd .aviso2 { font-family: Arimo, Arial, sans-serif; font-size: 9.6pt; margin: 14pt 0 0; }
.bd .cabSim { display: grid; grid-template-columns: 18% 50% 32%; align-items: center; }
.bd .cabSim .tit { text-align: center; font-size: 10.4pt; } .bd .cabSim .t1 { font-size: 15pt; font-weight: 700; font-family: Carlito, Calibri, sans-serif; }
.bd .cabSim .datos { font-size: 9.6pt; line-height: 1.6; } .bd .cabSim .caja { display: inline-block; width: 60pt; height: 26pt; border: .8pt solid #111; vertical-align: top; }
/* aula virtual */
.av { font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 9.6pt; line-height: 1.45; color: #1d2125; }
.av .miga { font-size: 8.6pt; color: #0f6cbf; margin: 0 0 6pt; } .av .miga span { color: #1d2125; }
.av h1 { font-size: 15pt; font-weight: 600; margin: 0 0 2pt; } .av .fecha { font-size: 8.8pt; color: #555; margin-bottom: 10pt; }
.av .que { margin: 0 0 12pt; break-inside: avoid; }
.av .info { border: .8pt solid #dee2e6; border-radius: 3pt; padding: 4pt 6pt; font-size: 7.2pt; color: #1d2125; margin-bottom: 8pt; width: 90pt; }
.av .info b { font-size: 11pt; } .av .info div { margin-top: 3pt; }
.av .cont { padding: 0 10pt; } .av p { margin: 0 0 5pt; text-align: justify; }
.av pre.cod { font-family: 'Liberation Mono', 'DejaVu Sans Mono', monospace; font-size: 8.2pt; line-height: 1.5; margin: 2pt 0 6pt; white-space: pre-wrap; }
.av .rel { position: relative; display: inline-block; padding-top: 10pt; line-height: 1.3; } .av .rel .mano { position: absolute; left: 4pt; top: -1pt; margin: 0; font-size: 12.5pt; white-space: nowrap; transform: none; }
.av .ed { border: .8pt solid #8f959e; border-radius: 3pt; background: #fff; margin-top: 6pt; padding: 0 8pt 6pt; }
.av .ed .bar { border-bottom: .6pt solid #dee2e6; background: #f8f9fa; margin: 0 -8pt 4pt; padding: 1pt 8pt; font-size: 8pt; color: #6a737b; letter-spacing: 3pt; }
.av .ed .mano { margin: 2pt 0 0 0; } .av .ed .mano.sql { margin-left: 0; font-size: 12.6pt; }
.av .opc { margin: 6pt 0 0; } .av .opc .sel { margin-bottom: 3pt; }
.av .opc > div:not(.sel) { display: grid; grid-template-columns: 16pt 14pt 1fr; align-items: start; margin: 3pt 0; }
.av .chk { width: 9pt; height: 9pt; border: .8pt solid #6a737b; border-radius: 1.5pt; margin-top: 2.5pt; position: relative; }
.av .chk.si::after { content: 'X'; position: absolute; left: .5pt; top: -7pt; font-family: Mano; color: #1d4ed8; font-size: 15pt; font-weight: 700; }
/* DML-DDL 2024 */
.ddl .cabD { display: grid; grid-template-columns: 40% 20% 40%; align-items: end; font-family: 'Liberation Serif', 'Times New Roman', serif; }
.ddl .u3 { font-size: 6.6pt; line-height: 1.2; } .ddl .esc { text-align: center; } .ddl .esc img { width: 20pt; }
.ddl .d3 { text-align: right; font-size: 7.4pt; line-height: 1.25; }
.ddl .integ { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 9pt; } .ddl .integ b { font-size: 10pt; }
.ddl .integ div { display: grid; grid-template-columns: 14% 36% 14% 36%; margin: 1pt 0; }
.ddl .tddl { margin: 6pt 0 2pt 14pt; } .ddl .tddl .tn { font-size: 9.4pt; }
.ddl .tddl table { border-collapse: collapse; border: 1.6pt solid #111; font-size: 9.2pt; line-height: 1.1; }
.ddl .tddl th { border: .8pt solid #111; padding: 0 4pt; text-align: center; vertical-align: top; height: 26pt; }
.ddl .tddl th.cl { font-family: 'Liberation Serif', serif; font-size: 11pt; vertical-align: bottom; text-align: left; width: 70pt; }
.ddl .tddl th.nn { width: 82pt; } .ddl .tddl td { border: .8pt solid #111; padding: 0 3pt; min-width: 34pt; }
.ddl ul.vi { margin: 1pt 0 0 34pt; padding: 0; text-indent: 0; } .ddl ol { text-indent: 0; }
.ddl pre.trg { font-family: Arimo, Arial, sans-serif; font-size: 7.8pt; line-height: 1.2; margin: 4pt 0 4pt 24pt; }
.ddl .cons2 { font-size: 9.6pt; margin: 4pt 0 0 30pt; } .ddl .cons2 ol { margin: 0; padding-left: 16pt; }
.ddl .ref { font-size: 8.8pt; margin-left: 18pt; }
.ddl .upd { font-size: 8.4pt; margin: 6pt 0 6pt 18pt; }
.ddl ol.ab { margin: 2pt 0 0; padding-left: 16pt; } .ddl ol.ab .mano { margin: 1pt 0 4pt 4pt; }
"""


def main():
    B.CSS += CSS_P3
    for nombre, fn, tit in [('parcial-2016-06-25-farmacias-resuelto', parcial_2016, 'Evaluación parcial práctica · 25/06/2016 · resuelta'),
                            ('simulacro-2017-productos-resuelto', simulacro_2017, 'Simulacro de segundo parcial · 2017 · resuelto'),
                            ('parcial-2018-06-23-servicios-resuelto', parcial_2018, 'Evaluación parcial práctica · 23/06/2018 · resuelta'),
                            ('sumativa-2024-06-15-aula-virtual-resuelta', sumativa_aula, 'Evaluación Sumativa Grupo 1 (sql) · 15/06/2024 · resuelta'),
                            ('evaluacion-2024-dml-ddl-resuelta', dml_ddl_2024, 'Evaluación SQL DML-DDL 3K4 · 2024 · resuelta')]:
        B.guardar([fn()], os.path.join(DEST, nombre + '.pdf'), tit)


if __name__ == '__main__':
    main()
