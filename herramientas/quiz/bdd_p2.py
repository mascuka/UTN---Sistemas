#!/usr/bin/env python3
"""Bases de Datos (19), 2º parcial (Normalización, U3): las sumativas en papel, resueltas a mano en 3FN.
 - Evaluación Sumativa 3K5 (29/04/2025): gestión de proyectos de una empresa constructora.
 - Evaluación Sumativa (05/2024): UTNFlix, plataforma de streaming.
 - Examen de Normalización (02/05/2023): aplicación financiera con criptomonedas.
La solución va en la hoja, como la pide la cátedra (nombre subrayado en mayúsculas, PK a la izquierda y FK a la derecha),
con una línea por cada decisión de clave que no sale sola del enunciado.
Uso, desde la raíz:  python3 herramientas/quiz/bdd_p2.py
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bdd_papel as B                                       # noqa: E402
from bdd_papel import mano, nf, nfs                         # noqa: E402

DEST = os.path.join(B.MAT, 'p2', 'parciales')


def cab(centro, der, nota_final=False):
    """hoja con el logo de la UTN: título al centro y los datos a la derecha"""
    d = (f'<div class="notaf">NOTA FINAL: <span></span></div>' if nota_final else '') + der
    return (f'<div class="bd"><div class="cabS">{B.logo_utn()}<div class="tit">{centro}</div><div class="datos">{d}</div></div><hr>'
            f'{B.alumnos(1)}')


def consigna(t, negrita=False):
    estilo = 'font-weight:700;font-style:normal' if negrita else ''
    return f'<ul class="cons"><li style="{estilo}">{t}</li></ul>'


PRES = ('<mark>Normalizar en 3ra. forma normal</mark>. <u>Presentación</u>: El nombre de tabla debe presentarse {orden}, la clave '
        'primaria (PK) a la izquierda del atributo y la clave foránea (FK) a la derecha del atributo.')


# ───────────────────────── Constructora · 29/04/2025 ─────────────────────────
def constructora():
    h = cab('<div class="t1" style="font-size:12pt">BASE DE DATOS<br>Evaluación Sumativa 3K5</div>', 'Fecha: &nbsp;29/04/2025', nota_final=True)
    h += consigna(PRES.format(orden='subrayado y en letra mayúscula'), negrita=True)
    h += ('<div class="tnr enun"><p><b>Gestión de Proyectos de una Empresa Constructora</b></p>'
          '<p class="s">Una empresa constructora desea gestionar sus proyectos (Construcciones). Para cada proyecto, se registra un '
          '<mark>identificador único correlativo por Ciudad</mark>, nombre del proyecto, dirección del proyecto, Código postal, Ciudad y '
          'Provincia, fecha de inicio prevista, fecha de fin prevista y el nombre del arquitecto responsable.</p>'
          '<p class="s">Cada proyecto utiliza diversos materiales, de los cuales se registra un <mark>código único por tipo de material</mark> '
          '(Áridos, Hierros y Metales, Estructuras, etc.), nombre del material, unidad de medida y los proveedores que suministran el material.</p>'
          '<p class="s">Tener en cuenta que hay materiales simples y compuestos, para aquellos que son compuestos es necesario almacenar '
          'que materiales lo componen y en qué proporción.</p>'
          '<p class="s">La empresa también gestiona sus proveedores. De cada proveedor se almacena su CUIT, nombre del proveedor, '
          'dirección y número de teléfono de contacto. Cada material es suministrado por uno o más proveedores, y se necesita registrar el '
          'precio unitario al que cada proveedor vende cada material, tener en cuenta que los precios pueden variar a lo largo del tiempo y '
          'es necesario llevar un <mark>registro de la variación histórica de precios</mark> por proveedor.</p>'
          '<p class="s">La empresa cuenta con empleados, sobre los mismos se almacenan los siguientes datos, nombre, apellido, tipo y número '
          'de documento, y su especialidad (ej: albañil, electricista, plomero, etc.). Cada empleado tiene un <mark>Jefe directo que es a su '
          'vez un empleado</mark> de la empresa. A cada proyecto se le asignan uno o varios empleados para realizar diferentes tareas. Para '
          'cada tarea, se registra un <mark>número correlativo por Proyecto</mark>, descripción, fecha de inicio estimada, fecha de fin '
          'estimada, fecha de inicio real, fecha de fin real y el empleado responsable de realizarla. Un mismo empleado puede estar asignado '
          'a múltiples proyectos y realizar varias tareas dentro de cada proyecto.</p></div>')
    h += nfs(nf('PROVINCIAS', 'PK:id_provincia', 'nombre'),
             nf('CIUDADES', 'PK:id_ciudad', 'nombre', 'id_provincia:FK'),
             nf('PROYECTOS', 'PK:id_ciudad:FK', 'PK:nro_proyecto', 'nombre', 'direccion', 'codigo_postal', 'fecha_inicio_prevista',
                'fecha_fin_prevista', 'tipo_doc_arquitecto:FK', 'nro_doc_arquitecto:FK'),
             nf('TIPOS_MATERIALES', 'PK:id_tipo_material', 'descripcion'),
             nf('UNIDADES_MEDIDA', 'PK:id_unidad', 'descripcion'),
             nf('MATERIALES', 'PK:id_tipo_material:FK', 'PK:cod_material', 'nombre', 'id_unidad:FK'),
             nf('MATERIALES_COMPUESTOS', 'PK:id_tipo_material:FK', 'PK:cod_material:FK', 'PK:id_tipo_material_comp:FK',
                'PK:cod_material_comp:FK', 'proporcion'),
             nf('MATERIALES_PROYECTOS', 'PK:id_ciudad:FK', 'PK:nro_proyecto:FK', 'PK:id_tipo_material:FK', 'PK:cod_material:FK'),
             nf('PROVEEDORES', 'PK:cuit', 'nombre', 'direccion', 'telefono'),
             nf('PRECIOS_PROVEEDORES', 'PK:cuit:FK', 'PK:id_tipo_material:FK', 'PK:cod_material:FK', 'PK:fecha_desde', 'precio_unitario'),
             nf('TIPOS_DOCUMENTO', 'PK:id_tipo_doc', 'descripcion'),
             nf('ESPECIALIDADES', 'PK:id_especialidad', 'descripcion'),
             nf('EMPLEADOS', 'PK:id_tipo_doc:FK', 'PK:nro_doc', 'nombre', 'apellido', 'id_especialidad:FK', 'tipo_doc_jefe:FK', 'nro_doc_jefe:FK'),
             nf('EMPLEADOS_PROYECTOS', 'PK:id_ciudad:FK', 'PK:nro_proyecto:FK', 'PK:id_tipo_doc:FK', 'PK:nro_doc:FK'),
             nf('TAREAS', 'PK:id_ciudad:FK', 'PK:nro_proyecto:FK', 'PK:nro_tarea', 'descripcion', 'fecha_inicio_estimada', 'fecha_fin_estimada',
                'fecha_inicio_real', 'fecha_fin_real', 'tipo_doc_responsable:FK', 'nro_doc_responsable:FK'))
    h += mano('• Correlativo por ciudad → la ciudad entra en la PK del proyecto; correlativo por proyecto → la PK de la tarea lleva la del proyecto.',
              '• El arquitecto es un empleado (FK a EMPLEADOS); el jefe, una auto referencia a EMPLEADOS.',
              '• Material compuesto: producto–componente, las dos FK a MATERIALES. La fecha en la PK guarda el historial de precios.')
    return h + '</div>'


# ───────────────────────── UTNFlix · 05/2024 ─────────────────────────
CAP = ('PK:cod_contenido:FK', 'PK:anio:FK', 'PK:nro_temporada:FK', 'PK:cod_capitulo:FK')


def utnflix():
    h = cab('<div class="t1" style="font-weight:700;font-size:12.5pt">Evaluación Sumativa</div><div class="t2" style="font-size:11.5pt">'
            'Bases de Datos<br>Diseño de Bases de Datos</div>', 'Nota: ………………<br>Curso: 3 K ___<br>Fecha: ___/5/2024<br>Docente JTP: ………………')
    h += consigna('<i>' + PRES.format(orden='en letras mayúsculas y subrayado') + '</i>')
    h += ('<div class="enun cal"><p><b>UTNFLix</b><br>Una nueva plataforma de Streaming está a punto de lanzarse al mercado y necesita contar con '
          'una base de datos normalizada en 3FN teniendo en cuenta los siguientes requerimientos.<br>'
          'Para acceder a la plataforma es necesario tener una <mark>suscripción por persona</mark> en donde se registran tipo y nro de documento, '
          'nombre, apellido, teléfono, Fecha de suscripción y nro de tarjeta de crédito desde donde se debitará el pago mensual del servicio.<br>'
          'Para cada suscripción existe al menos un usuario, el usuario cuenta con un <mark>nombre único por suscripción</mark>, una imagen que lo '
          'representa y la edad del usuario.<br>'
          'Los contenidos de la plataforma pueden ser series o películas, los contenidos son identificados por un Código de Contenido interno, '
          'cuentan con un Nombre, fecha de lanzamiento, y los géneros a los cuales pertenece, Cada contenido tiene un género principal, por '
          'ejemplo: Acción, Violencia, Futurista.<br>'
          'En el caso de las series las mismas tienen temporadas que son identificadas con un <mark>numero correlativo por año</mark> y cuentan '
          'con la fecha de lanzamiento de la misma, además cada temporada tiene capítulos los cuales se identifican con un <mark>número '
          'alfanumérico asociado a la temporada</mark> a la que corresponden, los capítulos tienen un Nombre y una duración. Como así también '
          'los nombres de los Directores y Guionistas de cada capítulo, pudiendo más de uno. De los Directores y Guionistas se registran sus '
          'tipo y nro de documento, nombre apellido y nacionalidad.<br>'
          'Además la plataforma maneja distintos idiomas para las traducciones y subtítulos pudiendo un <mark>capítulo tener varios idiomas '
          'para el audio y varios idiomas para los subtítulos</mark>.<br>'
          'Al momento de ver un contenido específico la plataforma puede hacer sugerencias de contenidos similares, es para eso que es necesario '
          'poder definir cuáles son los contenidos que pueden estar relacionados para ser sugeridos.</p></div>')
    h += nfs(nf('TIPOS_DOCUMENTO', 'PK:id_tipo_doc', 'descripcion'),
             nf('SUSCRIPCIONES', 'PK:id_tipo_doc:FK', 'PK:nro_doc', 'nombre', 'apellido', 'telefono', 'fecha_suscripcion', 'nro_tarjeta_credito'),
             nf('USUARIOS', 'PK:id_tipo_doc:FK', 'PK:nro_doc:FK', 'PK:nombre_usuario', 'imagen', 'fecha_nacimiento'),
             nf('GENEROS', 'PK:id_genero', 'descripcion'),
             nf('CONTENIDOS', 'PK:cod_contenido', 'tipo_contenido', 'nombre', 'fecha_lanzamiento', 'id_genero_principal:FK'),
             nf('GENEROS_CONTENIDOS', 'PK:cod_contenido:FK', 'PK:id_genero:FK'),
             nf('TEMPORADAS', 'PK:cod_contenido:FK', 'PK:anio', 'PK:nro_temporada', 'fecha_lanzamiento'),
             nf('CAPITULOS', 'PK:cod_contenido:FK', 'PK:anio:FK', 'PK:nro_temporada:FK', 'PK:cod_capitulo', 'nombre', 'duracion'),
             nf('NACIONALIDADES', 'PK:id_nacionalidad', 'descripcion'),
             nf('PERSONAS', 'PK:id_tipo_doc:FK', 'PK:nro_doc', 'nombre', 'apellido', 'id_nacionalidad:FK'),
             nf('DIRECTORES_CAPITULOS', *CAP, 'PK:id_tipo_doc:FK', 'PK:nro_doc:FK'),
             nf('GUIONISTAS_CAPITULOS', *CAP, 'PK:id_tipo_doc:FK', 'PK:nro_doc:FK'),
             nf('IDIOMAS', 'PK:id_idioma', 'nombre'),
             nf('IDIOMAS_AUDIO', *CAP, 'PK:id_idioma:FK'),
             nf('IDIOMAS_SUBTITULOS', *CAP, 'PK:id_idioma:FK'),
             nf('CONTENIDOS_RELACIONADOS', 'PK:cod_contenido:FK', 'PK:cod_contenido_relac:FK'))
    h += mano('• Nombre único por suscripción → la PK del usuario lleva la de la suscripción. Se guarda la fecha de nacimiento: la edad cambia sola.',
              '• Temporada correlativa por año → año en la PK; el capítulo hereda la PK de la temporada.',
              '• Directores y guionistas tienen la misma estructura → una sola tabla PERSONAS y una relación por rol.',
              '• Los idiomas de audio y de subtítulos son de cada capítulo; la sugerencia es una auto referencia de CONTENIDOS.')
    return h + '</div>'


# ───────────────────────── Criptomonedas · 02/05/2023 ─────────────────────────
def cripto():
    h = cab('<div class="t1" style="font-size:12pt">Examen</div><div class="t2" style="font-size:11.5pt">Bases de Datos<br>Normalización</div>',
            'Nota: ………………<br>Curso: ………………<br>Fecha: 02/Mayo/2023')
    h += consigna('<i>' + PRES.format(orden='en letras mayúsculas y subrayado') + '</i>')
    h += ('<div class="tnr enun"><p class="s">Una Aplicación Financiera permite realizar transacciones con criptomonedas y requiere una base de '
          'datos normalizada en tercera forma normal (3FN) para gestionar la información necesaria.</p>'
          '<p class="s">Los clientes se registran con su nombre, apellido, correo electrónico, <mark>uno o varios teléfonos</mark> de contacto, '
          'calle, número y documento de identidad. Al momento del alta, el sistema <mark>identifica a los clientes mediante su número de '
          'documento</mark>, registra la fecha de alta y una contraseña de acceso.</p>'
          '<p class="s">Para la administración de las diferentes criptomonedas disponibles, se registran los siguientes datos: su código de tres '
          'letras, nombre completo (ej: BTC: “Bitcoin”, ETH: “Ethereum”, SOL: “Solana”, etc.) y una breve descripción. Es necesario conocer '
          'todas las <mark>cotizaciones en dólares que tuvo cada criptomoneda por día y hora</mark>, así como la <mark>cotización diaria del dólar</mark> '
          'respecto a otras monedas como Pesos Argentinos, Euros, etc.</p>'
          '<p class="s">Cada cliente puede operar con múltiples criptomonedas y, para ello, necesita monederos virtuales, <mark>uno por cada '
          'criptomoneda</mark> que utiliza. Los monederos son identificados a través de un token (código único) y se registra la fecha de creación '
          'del monedero y un alias para facilitar su identificación por parte del cliente.</p>'
          '<p class="s">Un cliente puede comprar o vender criptomonedas y estas operaciones se realizan a través de transacciones. Las transacciones '
          'se identifican por un <mark>número único de transacción correlativo por cada cliente</mark>, la fecha y hora de la misma. En una misma '
          'transacción, un cliente puede comprar y/o vender varias criptomonedas por diferentes importes, que se imputan a sus monederos '
          'virtuales. Para ello, es necesario identificar en el detalle de las transacciones los monederos de origen y destino, tanto para '
          'compras como para las ventas, el tipo de operación (Compra o Venta), la cantidad de criptomonedas involucradas. Además, se deben '
          'registrar las comisiones aplicadas a cada operación y el método de pago utilizado para la compra de criptomonedas (tarjeta de '
          'crédito, transferencia bancaria, etc.).</p></div>')
    h += nfs(nf('CLIENTES', 'PK:nro_documento', 'nombre', 'apellido', 'correo_electronico', 'calle', 'numero', 'fecha_alta', 'contrasenia'),
             nf('TELEFONOS_CLIENTES', 'PK:nro_documento:FK', 'PK:telefono'),
             nf('CRIPTOMONEDAS', 'PK:cod_cripto', 'nombre', 'descripcion'),
             nf('COTIZACIONES_CRIPTO', 'PK:cod_cripto:FK', 'PK:fecha_hora', 'cotizacion_dolares'),
             nf('MONEDAS', 'PK:cod_moneda', 'nombre'),
             nf('COTIZACIONES_DOLAR', 'PK:cod_moneda:FK', 'PK:fecha', 'cotizacion'),
             nf('MONEDEROS', 'PK:token', 'nro_documento:FK', 'cod_cripto:FK', 'fecha_creacion', 'alias'),
             nf('TRANSACCIONES', 'PK:nro_documento:FK', 'PK:nro_transaccion', 'fecha_hora'),
             nf('TIPOS_OPERACION', 'PK:id_tipo_operacion', 'descripcion'),
             nf('METODOS_PAGO', 'PK:id_metodo_pago', 'descripcion'),
             nf('DETALLES_TRANSACCIONES', 'PK:nro_documento:FK', 'PK:nro_transaccion:FK', 'PK:nro_item', 'token_origen:FK', 'token_destino:FK',
                'id_tipo_operacion:FK', 'cantidad', 'importe', 'comision', 'id_metodo_pago:FK'))
    h += mano('• Los teléfonos se repiten → tabla aparte (1FN). La cotización del dólar es diaria: fecha sin hora.',
              '• Un monedero por cliente y criptomoneda: (nro_documento, cod_cripto) no se repite en MONEDEROS.',
              '• Transacción correlativa por cliente → el documento entra en su PK; el detalle hereda esa PK y suma el ítem.',
              '• Origen y destino son dos FK a MONEDEROS; el método de pago queda nulo en las ventas.')
    return h + '</div>'


CSS_P2 = """
.bd .notaf { border: .8pt solid #111; padding: 1pt 4pt; margin-bottom: 3pt; display: inline-block; font-size: 9pt; }
.bd .notaf span { display: inline-block; width: 60pt; border-bottom: .6pt solid #111; }
.bd ul.cons { margin: 8pt 0 8pt 18pt; padding: 0; font-family: Arimo, Arial, sans-serif; font-size: 10pt; }
.bd .enun.cal { font-size: 11.6pt; line-height: 1.5; }
.bd .tnr.enun p.s { text-indent: 36pt; line-height: 1.5; }
.bd .nfs { margin-top: 10pt; }
"""


def main():
    B.CSS += CSS_P2
    for nombre, fn, tit in [('sumativa-2025-04-29-constructora-resuelta', constructora, 'Evaluación Sumativa 3K5 · 29/04/2025 · Constructora · resuelta'),
                            ('sumativa-2024-05-utnflix-resuelta', utnflix, 'Evaluación Sumativa · 05/2024 · UTNFlix · resuelta'),
                            ('examen-2023-05-02-criptomonedas-resuelto', cripto, 'Examen de Normalización · 02/05/2023 · resuelto')]:
        B.guardar([fn()], os.path.join(DEST, nombre + '.pdf'), tit)


if __name__ == '__main__':
    main()
